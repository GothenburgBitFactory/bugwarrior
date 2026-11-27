from collections.abc import Iterator
import logging
import typing
from typing import Any

from pydantic import Field
import requests

from bugwarrior import config
from bugwarrior.services import (
    CACHE_REGION as cache,
    Client,
    Service,
    build_annotations,
    build_default_description,
)
from bugwarrior.task import Numeric, String, Task, Udas

log = logging.getLogger(__name__)


class TaigaConfig(config.ServiceConfig):
    service: typing.Literal["taiga"]
    KEYRING_SERVICE = "taiga://{base_uri}"
    base_uri: config.StrippedTrailingSlashUrl
    auth_token: str

    include_tasks: bool = False
    label_template: str = "{{label}}"

    only_if_assigned: config.UnsupportedOption[str] = ""
    also_unassigned: config.UnsupportedOption[bool] = False


class TaigaUdas(Udas):
    """Service-specific UDAs contributed by Taiga."""

    PREFIX = "taiga"
    UNIQUE_KEY = ("url",)

    summary: String = Field(title="Taiga Summary")
    url: String = Field(title="Taiga URL")
    id: Numeric = Field(title="Taiga Issue ID")


class TaigaTask(Task):
    udas: TaigaUdas


class TaigaService(Service):
    API_VERSION = 2.0
    TASK_SCHEMA = TaigaTask
    CONFIG_SCHEMA = TaigaConfig

    def __init__(
        self, config: TaigaConfig, main_config: config.MainSectionConfig
    ) -> None:
        super().__init__(config, main_config)
        self.auth_token = self.get_secret("auth_token")
        self.session = requests.session()
        self.session.headers.update(
            {"Accept": "application/json", "Authorization": f"Bearer {self.auth_token}"}
        )

    def _issues(
        self, userid: int, task_type: str, task_type_plural: str, task_type_short: str
    ) -> Iterator[Task]:
        log.debug(f"Getting {task_type_plural}")

        response = self.session.get(
            self.config.base_uri + "/api/v1/" + task_type_plural,
            params={"assigned_to": userid, "status__is_closed": "false"},
        )
        tasks = response.json()

        for task in tasks:
            project = self.get_project(task["project"])
            # The raw task already has a "project" key with the project id.
            task["project_slug"] = project["slug"]
            task["annotations"] = self.annotations(
                task, project, task_type, task_type_short
            )
            task["url"] = self.build_url(task, project, task_type_short)
            yield self.get_task_for_record(task)

    def issues(self) -> Iterator[Task]:
        url = self.config.base_uri + "/api/v1/users/me"
        me = self.session.get(url)
        data = me.json()

        # Check for errors and bail if we failed.
        if "_error_message" in data:
            raise RuntimeError("{_error_type} {_error_message}".format(**data))

        # Otherwise, proceed.
        userid = data["id"]

        yield from self._issues(userid, "userstory", "userstories", "us")

        if self.config.include_tasks:
            yield from self._issues(userid, "task", "tasks", "task")

    @cache.cache_on_arguments()
    def get_project(self, project_id: int) -> dict[str, Any]:
        url = f"{self.config.base_uri}/api/v1/projects/{project_id}"
        return Client.json_response(self.session.get(url))

    def build_url(
        self, task: dict[str, Any], project: dict[str, Any], task_type: str
    ) -> str:
        return (
            f"{self.config.base_uri}/project/{project['slug']}/{task_type}/"
            f"{task['ref']}"
        )

    def annotations(
        self,
        task: dict[str, Any],
        project: dict[str, Any],
        task_type: str,
        task_type_short: str,
    ) -> list[str]:
        url = f"{self.config.base_uri}/api/v1/history/{task_type}/{task['id']}"
        response = self.session.get(url)
        history = response.json()
        return build_annotations(
            self.main_config,
            (
                (item["user"]["username"], item["comment"])
                for item in history
                if item["comment"]
            ),
            self.build_url(task, project, task_type_short),
        )

    def to_taskwarrior(self, record: dict[str, Any]) -> TaigaTask:
        return TaigaTask(
            project=record["project_slug"],
            annotations=record["annotations"],
            priority=self.config.default_priority,
            tags=self.get_tags(record),
            due=record.get("due_date"),
            udas=TaigaUdas(
                summary=record["subject"], url=record["url"], id=record["ref"]
            ),
        )

    def get_tags(self, record: dict[str, Any]) -> list[str]:
        return [x if isinstance(x, str) else x[0] for x in record["tags"]]

    def get_default_description(self, record: dict[str, Any]) -> str:
        return build_default_description(
            self.main_config,
            title=record["subject"],
            url=record["url"],
            number=record["ref"],
            cls="issue",
        )
