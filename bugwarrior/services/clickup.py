from collections.abc import Generator, Iterator
import datetime
import logging
import typing

from pydantic import Field
import requests

from bugwarrior import config
from bugwarrior.services import Client, Issue, Service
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


class ClickupIssue(Issue):
    PRIORITY_MAP = {"urgent": "H", "high": "M", "normal": "L", "low": ""}

    def get_priority(self) -> config.Priority:
        # ClickUp returns the priority as an object, or null when unset.
        priority = self.record.get("priority") or {}
        return self.PRIORITY_MAP.get(
            priority.get("priority"), self.config.default_priority
        )

    def to_taskwarrior(self) -> ClickupTask:
        if not self.record["project"]["hidden"]:
            project = self.record["project"]["name"]
        else:
            project = None

        return ClickupTask(
            project=project,
            priority=self.get_priority(),
            due=self.parse_timestamp(self.record["due_date"]),
            entry=self.parse_timestamp(self.record["date_created"]),
            udas=ClickupUdas(
                id=self.record["id"],
                description=self.record["description"],
                status=self.record["status"]["status"],
                updated=self.parse_timestamp(self.record["date_updated"]),
                creator=self.record["creator"]["username"],
                url=self.record["url"],
                listname=self.record["list"]["name"],
                project=self.record["project"]["id"],
                folder=self.record["folder"]["id"],
                space=self.record["space"]["id"],
                name=self.record["name"],
            ),
        )

    def get_default_description(self) -> str:
        return self.build_default_description(
            title=self.record["name"], url=self.record["url"]
        )

    @staticmethod
    def parse_timestamp(milliseconds_unix: str | None) -> datetime.datetime | None:
        if milliseconds_unix is None:
            return None

        seconds_unix = float(milliseconds_unix) // 1e3
        return datetime.datetime.fromtimestamp(seconds_unix, tz=datetime.UTC)


class ClickupService(Service):
    API_VERSION = 2.0
    ISSUE_CLASS = ClickupIssue
    TASK_SCHEMA = ClickupTask
    CONFIG_SCHEMA = ClickupConfig

    def __init__(
        self, config: ClickupConfig, main_config: config.MainSectionConfig
    ) -> None:
        super().__init__(config, main_config)
        self.client = ClickupClient(token=self.get_secret("token"))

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
