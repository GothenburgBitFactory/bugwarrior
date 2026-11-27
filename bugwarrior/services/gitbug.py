from collections.abc import Iterator
import logging
import os
import signal
import subprocess
import sys
from typing import Any, Literal, Self

from pydantic import Field
import requests

from bugwarrior import config
from bugwarrior.services import (
    Client,
    Service,
    build_annotations,
    build_default_description,
)
from bugwarrior.task import String, Task, Udas

log = logging.getLogger(__name__)


class GitBugConfig(config.ServiceConfig):
    service: Literal["gitbug"]
    KEYRING_SERVICE = "gitbug://{path}"

    path: config.ExpandedPath

    import_labels_as_tags: bool = False
    label_template: str = "{{label}}"
    port: int = 43915

    only_if_assigned: config.UnsupportedOption[str] = ""
    also_unassigned: config.UnsupportedOption[bool] = False


class Webui:
    def __init__(self, path: str, port: int) -> None:
        self.path = path
        self.port = port

    def __enter__(self) -> Self:
        popen_kwargs: dict[str, Any] = {}
        if sys.platform == "win32":
            popen_kwargs["creationflags"] = subprocess.CREATE_NEW_PROCESS_GROUP
        else:
            popen_kwargs["start_new_session"] = True
        self.webui = subprocess.Popen(
            ["git", "bug", "webui", "--no-open", f"--port={self.port}"],
            stderr=subprocess.PIPE,
            cwd=self.path,
            text=True,
            **popen_kwargs,
        )

        # Give server a chance to spin up and make sure it's still running.
        try:
            _, errs = self.webui.communicate(timeout=0.5)
        except subprocess.TimeoutExpired:
            pass
        else:
            log.critical(errs.strip())
            sys.exit(1)

        return self

    def __exit__(self, *exc: object) -> Literal[False]:
        if self.webui.returncode is None:
            if sys.platform == "win32":
                os.kill(self.webui.pid, signal.SIGTERM)
            else:
                os.killpg(os.getpgid(self.webui.pid), signal.SIGTERM)

        return False


class GitBugClient(Client):
    def __init__(self, path: str, port: int, annotation_comments: bool) -> None:
        self.path = path
        self.port = port
        self.annotation_comments = annotation_comments

    def _query_graphql(self, query: str) -> dict[str, Any]:
        with Webui(self.path, self.port):
            response = requests.post(
                f"http://127.0.0.1:{self.port}/graphql", json={"query": query}
            )
        return self.json_response(response)["data"]

    def get_issues(self) -> list[dict[str, Any]]:
        return self._query_graphql(
            '{{ repository {{ allBugs(query: "status:open") {{ nodes {{ {} }} }} }} }}'.format(
                " ".join(
                    [
                        "author { name }",
                        (
                            "comments"
                            + ("(first: 1) " if not self.annotation_comments else "")
                            + " { nodes { author { name } message } }"
                        ),
                        "createdAt",
                        "id",
                        "labels { name }status",
                        "title",
                    ]
                )
            )
        )["repository"]["allBugs"]["nodes"]


class GitBugUdas(Udas):
    """Service-specific UDAs contributed by git-bug."""

    PREFIX = "gitbug"
    UNIQUE_KEY = ("id",)

    author: String = Field(title="Gitbug Issue Author")
    id: String = Field(title="Gitbug UUID")
    state: String = Field(title="Gitbug state")
    title: String = Field(title="Gitbug Title")


class GitBugTask(Task):
    udas: GitBugUdas


class GitBugService(Service):
    API_VERSION = 2.0
    TASK_SCHEMA = GitBugTask
    CONFIG_SCHEMA = GitBugConfig

    def __init__(
        self, config: GitBugConfig, main_config: config.MainSectionConfig
    ) -> None:
        super().__init__(config, main_config)

        self.client = GitBugClient(
            path=self.config.path,
            port=self.config.port,
            annotation_comments=self.main_config.annotation_comments,
        )

    def issues(self) -> Iterator[Task]:
        for issue in self.client.get_issues():
            comments = issue.pop("comments")
            issue["description"] = comments["nodes"].pop(0)["message"]

            if self.main_config.annotation_comments:
                annotations = (
                    (comment["author"]["name"], comment["message"])
                    for comment in comments["nodes"]
                )
                issue["annotations"] = build_annotations(self.main_config, annotations)

            yield self.get_task_for_record(issue)

    def to_taskwarrior(self, record: dict[str, Any]) -> GitBugTask:
        return GitBugTask(
            project=self.config.target,
            priority=self.config.default_priority,
            annotations=record.get("annotations", []),
            tags=self.get_tags(record),
            entry=record.get("createdAt"),
            udas=GitBugUdas(
                author=record["author"]["name"],
                id=record["id"],
                state=record["status"],
                title=record["title"],
            ),
        )

    def get_tags(self, record: dict[str, Any]) -> list[str]:
        return self.get_tags_from_labels(
            record, [label["name"] for label in record["labels"]]
        )

    def get_default_description(self, record: dict[str, Any]) -> str:
        return build_default_description(
            self.main_config, title=record["title"], cls="bug"
        )
