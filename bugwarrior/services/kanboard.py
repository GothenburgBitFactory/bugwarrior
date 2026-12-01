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
from bugwarrior.services import Service, build_annotations, build_default_description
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
        password = self.config.get_secret("password", self.config.username)
        self.client = Client(
            f"{self.config.url}/jsonrpc.php", self.config.username, password
        )
        default_query = f"status:open assignee:{self.config.username}"
        self.query = self.config.query or default_query

    def annotations(self, task: dict[str, Any], url: str) -> list[str]:
        comments = []
        if int(task.get("nb_comments", 0)):
            comments = self.client.get_all_comments(task_id=task["id"])
        return build_annotations(
            self.main_config, ((c["name"], c["comment"]) for c in comments), url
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
        description = build_default_description(
            self.main_config,
            title=self.get_task_title(record),
            url=self.get_url(record),
            number=self.get_task_id(record),
        )
        priority = self.PRIORITY_MAP.get(
            record.get("priority"), self.config.default_priority
        )
        return KanboardTask(
            description=description,
            project=self.get_project(record),
            priority=priority,
            annotations=self.get_annotations(record),
            tags=self.get_tags(record),
            due=self.get_due(record),
            entry=self.get_entry(record),
            udas=KanboardUdas(
                taskid=self.get_task_id(record),
                tasktitle=self.get_task_title(record),
                taskdescription=self.get_task_description(record),
                projectid=self.get_project_id(record),
                projectname=self.get_project_name(record),
                url=self.get_url(record),
            ),
        )

    def get_task_id(self, record: dict[str, Any]) -> int:
        return int(record["id"])

    def get_task_title(self, record: dict[str, Any]) -> str:
        return record["title"]

    def get_task_description(self, record: dict[str, Any]) -> str:
        return record["description"]

    def get_project_id(self, record: dict[str, Any]) -> int:
        return int(record["project_id"])

    def get_project_name(self, record: dict[str, Any]) -> str:
        return record["project_name"]

    def get_project(self, record: dict[str, Any]) -> str:
        value = self.get_project_name(record)
        value = re.sub(r"[^a-zA-Z0-9]", "_", value)
        return value.strip("_")

    def get_url(self, record: dict[str, Any]) -> str:
        return record["url"]

    def get_tags(self, record: dict[str, Any]) -> list[str]:
        return record.get("tags", [])

    def get_due(self, record: dict[str, Any]) -> datetime.datetime | None:
        return self._convert_timestamp_from_field(record, "date_due")

    def get_entry(self, record: dict[str, Any]) -> datetime.datetime | None:
        return self._convert_timestamp_from_field(record, "date_creation")

    def get_annotations(self, record: dict[str, Any]) -> list[str]:
        return record.get("annotations", [])

    def _convert_timestamp_from_field(
        self, record: dict[str, Any], field: str
    ) -> datetime.datetime | None:
        timestamp = int(record.get(field, 0))
        if timestamp:
            return datetime.datetime.fromtimestamp(timestamp, tz=datetime.UTC)
