from collections.abc import Generator, Iterator
import datetime
import logging
import typing
from typing import Any

from pydantic import Field
import requests

from bugwarrior import config
from bugwarrior.services import Client, Service, build_default_description
from bugwarrior.task import Date, String, Task, Udas

log = logging.getLogger(__name__)


class ClickupConfig(config.ServiceConfig):
    service: typing.Literal["clickup"]
    KEYRING_SERVICE = "clickup://"
    token: str
    team_id: int


class ClickupClient(Client):
    """Abstraction of Clickup API v2"""

    def __init__(self, token: str) -> None:
        self.token = token

    @staticmethod
    def _get_url_for_tasks(team_id: int, page: int = 0) -> str:
        base_url = "https://api.clickup.com/api/v2/"
        query = f"include_closed=false&page={page}"
        return f"{base_url}team/{team_id}/task?{query}"

    def get_tasks_for_team(self, team_id: int) -> Generator[dict, None, None]:
        headers = {"Authorization": self.token}

        page = 0
        while True:
            response = requests.get(
                self._get_url_for_tasks(team_id, page), headers=headers
            )
            json = self.json_response(response)
            yield from json["tasks"]

            if json["last_page"]:
                break

            # Next page
            page += 1


class ClickupUdas(Udas):
    """Service-specific UDAs contributed by Clickup."""

    PREFIX = "clickup"
    UNIQUE_KEY = ("id",)

    id: String = Field(title="Clickup id")
    description: String = Field(title="Clickup Description")
    status: String = Field(title="Clickup Status Title")
    updated: Date = Field(title="Clickup Updated")
    creator: String = Field(title="Clickup Creator")
    url: String = Field(title="Clickup URL")
    listname: String = Field(title="Clickup List name")
    project: String = Field(title="Clickup Project id")
    folder: String = Field(title="Clickup Folder id")
    space: String = Field(title="Clickup Space id")
    name: String = Field(title="Clickup Title")


class ClickupTask(Task):
    udas: ClickupUdas


class ClickupService(Service):
    API_VERSION = 2.0
    TASK_SCHEMA = ClickupTask
    CONFIG_SCHEMA = ClickupConfig

    PRIORITY_MAP: dict[str, config.Priority] = {
        "urgent": "H",
        "high": "M",
        "normal": "L",
        "low": "",
    }

    def __init__(
        self, config: ClickupConfig, main_config: config.MainSectionConfig
    ) -> None:
        super().__init__(config, main_config)
        self.client = ClickupClient(token=self.config.get_secret("token"))

    def is_assigned(self, issue: dict) -> bool:
        if not self.config.only_if_assigned:
            return True

        if self.config.also_unassigned and len(issue["assignees"]) == 0:
            return True

        for assignee in issue["assignees"]:
            if assignee["username"] == self.config.only_if_assigned:
                return True

        return False

    def issues(self) -> Iterator[Task]:
        for task in self.client.get_tasks_for_team(self.config.team_id):
            if self.is_assigned(task):
                yield self.get_task_for_record(task)

    def to_taskwarrior(self, record: dict[str, Any]) -> ClickupTask:
        if not record["project"]["hidden"]:
            project = record["project"]["name"]
        else:
            project = None

        description = build_default_description(
            self.main_config, title=record["name"], url=record["url"]
        )
        priority = self.PRIORITY_MAP.get(
            record.get("priority"), self.config.default_priority
        )
        return ClickupTask(
            description=description,
            project=project,
            priority=priority,
            due=self.parse_timestamp(record["due_date"]),
            entry=self.parse_timestamp(record["date_created"]),
            udas=ClickupUdas(
                id=record["id"],
                description=record["description"],
                status=record["status"]["status"],
                updated=self.parse_timestamp(record["date_updated"]),
                creator=record["creator"]["username"],
                url=record["url"],
                listname=record["list"]["name"],
                project=record["project"]["id"],
                folder=record["folder"]["id"],
                space=record["space"]["id"],
                name=record["name"],
            ),
        )

    @staticmethod
    def parse_timestamp(milliseconds_unix: str | None) -> datetime.datetime | None:
        if milliseconds_unix is None:
            return None

        seconds_unix = float(milliseconds_unix) // 1e3
        return datetime.datetime.fromtimestamp(seconds_unix, tz=datetime.UTC)
