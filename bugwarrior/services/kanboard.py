from collections.abc import Iterator
import datetime
import logging
import re
import typing
from typing import Any
from urllib.parse import urlparse

from kanboard import Client
from pydantic import Field, computed_field

from bugwarrior import config
from bugwarrior.annotations import Annotations
from bugwarrior.description import Description
from bugwarrior.services import Service
from bugwarrior.task import Numeric, String, Task, Udas

log = logging.getLogger(__name__)


class KanboardConfig(config.ServiceConfig):
    service: typing.Literal["kanboard"]
    KEYRING_SERVICE = "kanboard://{username}@{url_netloc}"
    url: config.StrippedTrailingSlashUrl
    username: str
    password: str

    query: str = ""

    only_if_assigned: config.UnsupportedOption[str] = ""
    also_unassigned: config.UnsupportedOption[bool] = False

    @computed_field
    @property
    def url_netloc(self) -> str:
        return urlparse(self.url).netloc


class KanboardUdas(Udas):
    """Service-specific UDAs contributed by Kanboard."""

    PREFIX = "kanboard"
    UNIQUE_KEY = ("taskid",)

    taskid: Numeric = Field(title="Kanboard Task ID")
    tasktitle: String = Field(title="Kanboard Task Title")
    taskdescription: String = Field(title="Kanboard Task Description")
    projectid: Numeric = Field(title="Kanboard Project ID")
    projectname: String = Field(title="Kanboard Project Name")
    url: String = Field(title="Kanboard URL")


class KanboardTask(Task):
    udas: KanboardUdas


class KanboardService(Service):
    API_VERSION = 2.0
    TASK_SCHEMA = KanboardTask
    CONFIG_SCHEMA = KanboardConfig

    PRIORITY_MAP: dict[str, config.Priority | None] = {
        "0": None,
        "1": "L",
        "2": "M",
        "3": "H",
    }

    def __init__(
        self, config: KanboardConfig, main_config: config.MainSectionConfig
    ) -> None:
        super().__init__(config, main_config)
        password = self.get_secret("password", self.config.username)
        self.client = Client(
            f"{self.config.url}/jsonrpc.php", self.config.username, password
        )
        default_query = f"status:open assignee:{self.config.username}"
        self.query = self.config.query or default_query

    def annotations(self, task: dict[str, Any], url: str) -> Annotations:
        comments = []
        if int(task.get("nb_comments", 0)):
            comments = self.client.get_all_comments(task_id=task["id"])
        return Annotations(
            comments=((c["name"], c["comment"]) for c in comments), url=url
        )

    def issues(self) -> Iterator[Task]:
        # The API provides only a per-project search. Retrieve the list of
        # projects first and query each project in turn.
        projects = self.client.get_my_projects_list()
        tasks = []
        for project_id, project_name in projects.items():
            log.debug(
                "Search for tasks in project %r using query %r",
                project_name,
                self.query,
            )
            params = {"project_id": project_id, "query": self.query}
            response = self.client.search_tasks(**params)
            log.debug("Found %d task(s) in project %r", len(response), project_name)
            tasks.extend(response)

        for task in tasks:
            task_id = task["id"]

            # Resolve a task's URL.
            response = self.client.get_task(task_id=task_id)
            task["url"] = response["url"]

            # Resolve a task's tags.
            response = self.client.get_task_tags(task_id=task_id)
            task["tags"] = [v for v in response.values()]

            # Resolve a task's comments.
            task["annotations"] = self.annotations(task, task["url"])

            yield self.get_task_for_record(task)

    def to_taskwarrior(self, record: dict[str, Any]) -> KanboardTask:
        task_id = int(record["id"])
        project_name = record["project_name"]
        description = Description(
            title=record["title"], url=record["url"], number=task_id
        )
        return KanboardTask(
            description=description,
            project=re.sub(r"[^a-zA-Z0-9]", "_", project_name).strip("_"),
            priority=self.get_priority(record.get("priority")),
            annotations=record.get("annotations", Annotations()),
            tags=record.get("tags", []),
            due=_parse_timestamp(record.get("date_due", 0)),
            entry=_parse_timestamp(record.get("date_creation", 0)),
            udas=KanboardUdas(
                taskid=task_id,
                tasktitle=record["title"],
                taskdescription=record["description"],
                projectid=int(record["project_id"]),
                projectname=project_name,
                url=record["url"],
            ),
        )


def _parse_timestamp(timestamp: str | int) -> datetime.datetime | None:
    """Convert a Kanboard timestamp to a datetime, or None when it is 0."""
    if seconds := int(timestamp):
        return datetime.datetime.fromtimestamp(seconds, tz=datetime.UTC)
    return None
