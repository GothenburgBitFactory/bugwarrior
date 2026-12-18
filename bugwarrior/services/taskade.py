from collections.abc import Iterator
import logging
import typing
from typing import Any

from pydantic import Field
import requests
from requests.adapters import HTTPAdapter
from urllib3.util import Retry

from bugwarrior import config
from bugwarrior.services import Client, Issue, Service
from bugwarrior.task import String, Task, Udas

log = logging.getLogger(__name__)


class TaskadeConfig(config.ServiceConfig):
    service: typing.Literal["taskade"]
    KEYRING_SERVICE = "taskade://"
    token: str
    project_ids: config.ConfigList

    only_if_assigned: config.UnsupportedOption[str] = ""
    also_unassigned: config.UnsupportedOption[bool] = False


class TaskadeClient(Client):
    """Abstraction of the Taskade REST API v1"""

    API_URL = "https://www.taskade.com/api/v1"

    def __init__(self, token: str) -> None:
        self.session = requests.Session()
        self.session.headers["Authorization"] = f"Bearer {token}"
        # Over its rate limit, the API answers 429 with a Retry-After header.
        retry = Retry(total=3, status_forcelist=[429], raise_on_status=False)
        self.session.mount("https://", HTTPAdapter(max_retries=retry))

    def _get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        return self.json_response(self.session.get(self.API_URL + path, params=params))

    def get_project(self, project_id: str) -> dict[str, Any]:
        return self._get(f"/projects/{project_id}")["item"]

    def get_tasks(self, project_id: str) -> Iterator[dict[str, Any]]:
        params: dict[str, Any] = {"limit": 1000}
        while True:
            page = self._get(f"/projects/{project_id}/tasks", params)
            yield from page["items"]
            if not page["hasMore"]:
                return
            params["after"] = page["nextCursor"]


class TaskadeUdas(Udas):
    """Service-specific UDAs contributed by Taskade."""

    PREFIX = "taskade"
    # A copied project keeps the task ids of the original.
    UNIQUE_KEY = ("projectid", "id")

    id: String = Field(title="Taskade Task ID")
    title: String = Field(title="Taskade Title")
    parentid: String = Field(title="Taskade Parent ID")
    projectid: String = Field(title="Taskade Project ID")
    url: String = Field(title="Taskade Project URL")


class TaskadeTask(Task):
    udas: TaskadeUdas


class TaskadeIssue(Issue):
    def to_taskwarrior(self) -> TaskadeTask:
        return TaskadeTask(
            project=self.extra["project"],
            priority=self.config.default_priority,
            annotations=self.extra.get("annotations", []),
            udas=TaskadeUdas(
                id=self.record["id"],
                title=self.record.get("text"),
                parentid=self.record.get("parentId"),
                projectid=self.extra["projectid"],
                url=self.extra["url"],
            ),
        )

    def get_default_description(self) -> str:
        return self.build_default_description(
            title=self.record.get("text", ""), url=self.extra["url"], cls="task"
        )


class TaskadeService(Service):
    API_VERSION = 2.0
    ISSUE_CLASS = TaskadeIssue
    TASK_SCHEMA = TaskadeTask
    CONFIG_SCHEMA = TaskadeConfig

    def __init__(
        self, config: TaskadeConfig, main_config: config.MainSectionConfig
    ) -> None:
        super().__init__(config, main_config)
        self.client = TaskadeClient(token=self.get_secret("token"))

    def issues(self) -> Iterator[Task]:
        for project_id in self.config.project_ids:
            project = self.client.get_project(project_id)
            url = f"https://www.taskade.com/d/{project_id}"
            extra = {
                "project": project.get("name"),
                "projectid": project_id,
                "url": url,
                "annotations": self.build_annotations([], url),
            }
            for task in self.client.get_tasks(project_id):
                # The first item is the project title, which has no parent.
                if "parentId" not in task or task.get("completed"):
                    continue
                yield self.get_task_for_record(task, extra)
