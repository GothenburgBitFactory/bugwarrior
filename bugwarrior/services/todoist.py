from collections.abc import Iterator
from dataclasses import asdict
from datetime import datetime, time
import logging
import typing
from typing import Any

from pydantic import Field
from todoist_api_python.api import TodoistAPI
from todoist_api_python.models import Task as ApiTask

from bugwarrior import config
from bugwarrior.services import (
    Client,
    Service,
    build_annotations,
    build_default_description,
)
from bugwarrior.task import Date, String, Task, Udas

log = logging.getLogger(__name__)


class TodoistConfig(config.ServiceConfig):
    service: typing.Literal["todoist"]
    KEYRING_SERVICE = "todoist://"
    token: str
    filter: str = "(view all)"
    import_labels_as_tags: bool = False
    label_template: str = "{{label}}"
    char_open_bracket: str = "〈"
    char_close_bracket: str = "〉"


class TodoistClient(Client):
    def __init__(self, token: str, filter: str) -> None:
        self._api = TodoistAPI(token)
        self.filter = filter

    @classmethod
    def task_to_dict(cls, task: ApiTask) -> dict[str, Any]:
        record = asdict(task)
        # add data items for additional properties
        record["is_completed"] = task.is_completed
        record["url"] = task.url
        return record

    def get_projects(self) -> list[Any]:
        all_projects = []
        projects_iter = self._api.get_projects()
        for projects in projects_iter:
            all_projects.extend(projects)
        return all_projects

    def get_sections(self) -> list[Any]:
        all_sections = []
        sections_iter = self._api.get_sections()
        for sections in sections_iter:
            all_sections.extend(sections)
        return all_sections

    def get_users(self, project_id: Any) -> list[Any]:
        all_users = []
        users_iter = self._api.get_collaborators(project_id)
        for users in users_iter:
            all_users.extend(users)
        return all_users

    def get_issues(self) -> Iterator[dict[str, Any]]:
        tasks_iter = self._api.filter_tasks(query=self.filter)
        for tasks in tasks_iter:
            for task in tasks:
                record = self.task_to_dict(task)
                yield record

    def get_comments(self, task_id: str) -> list[Any]:
        all_comments = []
        comments_iter = self._api.get_comments(task_id=task_id)
        for comments in comments_iter:
            all_comments.extend(comments)
        return all_comments


class TodoistUdas(Udas):
    """Service-specific UDAs contributed by Todoist."""

    PREFIX = "todoist"
    UNIQUE_KEY = ("id",)

    id: String = Field(title="Todoist ID")
    content: String = Field(title="Todoist Content")
    description: String = Field(title="Todoist Description")
    due: Date = Field(title="Todoist Due Date")
    deadline: Date = Field(title="Todoist Deadline Date")
    duration: String = Field(title="Todoist Duration")
    section: String = Field(title="Todoist Section")
    assignee: String = Field(title="Todoist Assignee")
    assigner: String = Field(title="Todoist Assigner")
    url: String = Field(title="Todoist URL")
    parentid: String = Field(title="Todoist Parent ID")


class TodoistTask(Task):
    udas: TodoistUdas


class TodoistService(Service):
    API_VERSION = 2.0
    TASK_SCHEMA = TodoistTask
    CONFIG_SCHEMA = TodoistConfig

    PRIORITY_MAP: dict[int, config.Priority | None] = {4: "H", 3: "M", 2: "L", 1: None}

    def __init__(
        self, config: TodoistConfig, main_config: config.MainSectionConfig
    ) -> None:
        super().__init__(config, main_config)
        self.token = self.config.get_secret("token")

        # apply additional filters
        filter = self.config.filter
        if self.config.only_if_assigned:
            # fetch personal tasks (!shared)
            personal = "!shared"
            # fetch assigned tasks in shared projects (shared & assigned)
            shared_assigned = f"| shared & assigned to: {self.config.only_if_assigned}"
            # fetch unassigned tasks in shared projects (shared & !assigned)
            unassigned = "| shared & !assigned" if self.config.also_unassigned else ""
            filter += f" & ({personal} {shared_assigned} {unassigned})"

        log.info(f"Using Todoist filter: {filter}")

        self.client = TodoistClient(token=self.token, filter=filter)

    def annotations(
        self, user_index: dict[Any, str], issue: dict[str, Any]
    ) -> list[str]:
        comments = (
            self.client.get_comments(issue["id"])
            if self.main_config.annotation_comments
            else []
        )
        return build_annotations(
            self.main_config,
            [
                (user_index.get(comment.poster_id) or "", comment.content)
                for comment in comments
            ],
            issue["url"],
        )

    def issues(self) -> Iterator[Task]:
        project_index = {
            project.id: project.name for project in self.client.get_projects()
        }
        section_index = {
            section.id: section.name for section in self.client.get_sections()
        }
        user_index = {
            user.id: f"{user.name} <{user.email}>"
            for project in project_index
            for user in self.client.get_users(project)
        }

        for issue in self.client.get_issues():
            issue["project"] = project_index.get(issue["project_id"])
            issue["section"] = section_index.get(issue["section_id"])
            issue["assignee"] = user_index.get(issue["assignee_id"])
            issue["assigner"] = user_index.get(issue["assigner_id"])
            # The raw task already has a "duration" key, so use another name.
            issue["duration_text"] = (
                f"{issue['duration']['amount']} {issue['duration']['unit']}"
                if issue["duration"]
                else None
            )
            issue["annotations"] = self.annotations(user_index, issue)
            yield self.get_task_for_record(issue)

    # replace characters that cause escaping issues like [] and "
    # this is a workaround for https://github.com/ralphbean/taskw/issues/172
    def _unescape_content(self, content: str) -> str:
        return (
            content.replace('"', "'")  # prevent &dquote; in task details
            .replace("[", self.config.char_open_bracket)  # prevent &open; and &close;
            .replace("]", self.config.char_close_bracket)
        )

    def to_taskwarrior(self, record: dict[str, Any]) -> TodoistTask:
        default_time = time(0, 0, 0)
        # adjust timezone to use local time for "floating" dates
        if record["due"]:
            # The Todoist due date could be a `date` or `datetime`
            if isinstance(record["due"]["date"], datetime):
                if record["due"]["timezone"]:
                    todoist_due = record["due"]["date"]
                else:
                    # if no timezone set is set remove tzinfo
                    # otherwixe it will be treated as UTC by default
                    todoist_due = record["due"]["date"].replace(tzinfo=None)
            else:
                # the due is just a `date` with no time or timezone.
                todoist_due = datetime.combine(
                    record["due"]["date"], default_time, tzinfo=None
                )
        else:
            todoist_due = None

        # deadline if set is only a date with no time or timezone.
        todoist_deadline = (
            datetime.combine(record["deadline"]["date"], default_time, tzinfo=None)
            if record["deadline"]
            else None
        )

        description = build_default_description(
            self.main_config,
            title=self._unescape_content(record["content"]),
            url=record["url"],
            number=record["id"],
            cls="subtask" if record["parent_id"] else "task",
        )
        priority = self.PRIORITY_MAP.get(
            record.get("priority"), self.config.default_priority
        )
        return TodoistTask(
            description=description,
            project=record["project"],
            priority=priority,
            annotations=record.get("annotations", []),
            tags=(
                self.get_tags_from_labels(record, record["labels"])
                if record["labels"]
                else []
            ),
            scheduled=None,
            due=todoist_due,
            status="completed" if record["is_completed"] else "pending",
            entry=record["created_at"],
            udas=TodoistUdas(
                id=record["id"],
                content=self._unescape_content(record["content"]),
                description=self._unescape_content(record["description"]),
                due=todoist_due,
                deadline=todoist_deadline,
                duration=record["duration_text"],
                assignee=record["assignee"],
                assigner=record["assigner"],
                section=record["section"],
                url=record["url"],
                parentid=record["parent_id"],
            ),
        )
