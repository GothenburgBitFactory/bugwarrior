from collections.abc import Iterator
import logging
import typing
from typing import Any

from pydantic import Field
import requests

from bugwarrior import config
from bugwarrior.services import Client, Service
from bugwarrior.task import Numeric, String, Task, Udas

log = logging.getLogger(__name__)


class TeamworkConfig(config.ServiceConfig):
    service: typing.Literal["teamwork_projects"]
    KEYRING_SERVICE = "teamwork_projects://{host}"
    host: config.StrippedTrailingSlashUrl
    token: str

    only_if_assigned: config.UnsupportedOption[str] = ""
    also_unassigned: config.UnsupportedOption[bool] = False


class TeamworkClient(Client):
    def __init__(self, host: str, token: str) -> None:
        self.host = host
        self.token = token

    def get(self, endpoint: str) -> dict[str, Any]:
        response = requests.get(f"{self.host}/{endpoint}", auth=(self.token, ""))
        return self.json_response(response)


class TeamworkUdas(Udas):
    """Service-specific UDAs contributed by Teamwork Projects."""

    PREFIX = "teamwork_"
    UNIQUE_KEY = ("url",)

    url: String = Field(title="Teamwork Url")
    title: String = Field(title="Teamwork Title")
    description_long: String = Field(title="Teamwork Description Long")
    project_id: Numeric = Field(title="Teamwork Project ID")
    status: String = Field(title="Teamwork Status")
    id: Numeric = Field(title="Teamwork Task ID")


class TeamworkTask(Task):
    udas: TeamworkUdas


class TeamworkService(Service):
    API_VERSION = 2.0
    TASK_SCHEMA = TeamworkTask
    CONFIG_SCHEMA = TeamworkConfig

    PRIORITY_MAP = {"low": "L", "medium": "M", "high": "H"}

    def __init__(
        self, config: TeamworkConfig, main_config: config.MainSectionConfig
    ) -> None:
        super().__init__(config, main_config)
        self.client = TeamworkClient(self.config.host, self.config.token)
        user = self.client.get("authenticate.json")
        self.user_id = user["account"]["userId"]
        self.name = user["account"]["firstname"] + " " + user["account"]["lastname"]

    def get_comments(self, issue: dict[str, Any]) -> list[str]:
        if self.main_config.annotation_comments and issue.get("comments-count", 0) > 0:
            endpoint = f"tasks/{issue['id']}/comments.json"
            comments = self.client.get(endpoint)
            comment_list = []
            for comment in comments["comments"]:
                author = "{first} {last}".format(
                    first=comment["author-firstname"], last=comment["author-lastname"]
                )
                text = comment["body"]
                comment_list.append((author, text))
            return self.build_annotations(comment_list, None)
        return []

    def issues(self) -> Iterator[Task]:
        response = self.client.get("tasks.json")
        for issue in response["todo-items"]:
            # Determine if issue is need by if following comments, changes or assigned
            if (
                issue["userFollowingComments"]
                or issue["userFollowingChanges"]
                or (self.user_id in issue.get("responsible-party-ids", ""))
            ):
                extra = {
                    "host": self.config.host,
                    "annotations": self.get_comments(issue),
                }
                yield self.get_task_for_record(issue, extra)

    def get_task_url(self, record: dict[str, Any], extra: dict[str, Any]) -> str:
        return extra["host"] + "/#/tasks/" + str(record["id"])

    def get_default_description(
        self, record: dict[str, Any], extra: dict[str, Any]
    ) -> str:
        return self.build_default_description(
            title=record["content"],
            url=self.get_task_url(record, extra),
            number=record["id"],
        )

    def to_taskwarrior(
        self, record: dict[str, Any], extra: dict[str, Any]
    ) -> TeamworkTask:
        modified = record.get("last-changed-on")
        is_open = str(record["status"]) in ["reopened", "new"]

        return TeamworkTask(
            project=record["project-name"],
            priority=self.get_priority(record),
            due=record.get("due-date"),
            entry=record.get("created-on"),
            end=None if is_open else modified,
            modified=modified,
            annotations=extra.get("annotations", []),
            udas=TeamworkUdas(
                url=self.get_task_url(record, extra),
                title=record.get("content", ""),
                description_long=record.get("description", ""),
                project_id=record["project-id"],
                status="Open" if is_open else "Closed",
                id=record["id"],
            ),
        )
