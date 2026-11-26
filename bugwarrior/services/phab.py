from collections.abc import Iterator
import logging
import typing
from typing import Any

import phabricator
import pydantic
from pydantic import Field

from bugwarrior import config
from bugwarrior.services import Service
from bugwarrior.task import String, Task, Udas

log = logging.getLogger(__name__)


class PhabricatorConfig(config.ServiceConfig):
    service: typing.Literal["phabricator"]
    KEYRING_SERVICE = "phabricator://{keyring_host}"

    user_phids: config.ConfigList = []
    project_phids: config.ConfigList = []
    host: pydantic.AnyUrl | None = None
    ignore_cc: bool | None = None
    ignore_author: bool | None = None
    ignore_owner: bool = False
    ignore_reviewers: bool = False

    # XXX Override common service configuration
    only_if_assigned: bool = False

    also_unassigned: config.UnsupportedOption[bool] = False

    @pydantic.computed_field
    @property
    def keyring_host(self) -> str:
        return str(self.host) if self.host else ""


class PhabricatorUdas(Udas):
    """Service-specific UDAs contributed by Phabricator."""

    PREFIX = "phabricator"
    UNIQUE_KEY = ("url",)

    title: String = Field(title="Phabricator Title")
    url: String = Field(title="Phabricator URL")
    type: String = Field(title="Phabricator Type")
    id: String = Field(title="Phabricator Object")


class PhabricatorTask(Task):
    udas: PhabricatorUdas


class PhabricatorService(Service):
    API_VERSION = 2.0
    TASK_SCHEMA = PhabricatorTask
    CONFIG_SCHEMA = PhabricatorConfig

    PRIORITY_MAP: dict[str, config.Priority | None] = {
        "Needs Triage": None,
        "Unbreak Now!": "H",
        "High": "H",
        "Normal": "M",
        "Low": "L",
        "Wishlist": "L",
    }

    def __init__(
        self, config: PhabricatorConfig, main_config: config.MainSectionConfig
    ) -> None:
        super().__init__(config, main_config)

        # These read login credentials from ~/.arcrc
        if self.config.host:
            self.api = phabricator.Phabricator(host=self.config.host)
        else:
            self.api = phabricator.Phabricator()

        self.ignore_cc = (
            self.config.ignore_cc
            if self.config.ignore_cc is not None
            else self.config.only_if_assigned
        )
        self.ignore_author = (
            self.config.ignore_author
            if self.config.ignore_author is not None
            else self.config.only_if_assigned
        )

    def tasks(self) -> Iterator[Task]:
        # If self.config.user_phids or self.config.project_phids is set,
        # retrict API calls to user_phids or project_phids to avoid time out
        # with Phabricator installations with huge userbase.
        try:
            if self.config.user_phids or self.config.project_phids:
                if self.config.user_phids:
                    tasks_owner = self.api.maniphest.query(
                        status="status-open", ownerPHIDs=self.config.user_phids
                    )
                    tasks_cc = self.api.maniphest.query(
                        status="status-open", ccPHIDs=self.config.user_phids
                    )
                    tasks_author = self.api.maniphest.query(
                        status="status-open", authorPHIDs=self.config.user_phids
                    )
                    tasks = (
                        list(tasks_owner.items())
                        + list(tasks_cc.items())
                        + list(tasks_author.items())
                    )
                    # Delete duplicates
                    seen = set()
                    unique_tasks = []
                    for item in tasks:
                        item_id = str(item[1])
                        if item_id in seen:
                            continue
                        seen.add(item_id)
                        unique_tasks.append(item)
                    tasks = unique_tasks
                if self.config.project_phids:
                    tasks = self.api.maniphest.query(
                        status="status-open", projectPHIDs=self.config.project_phids
                    )
                    tasks = tasks.items()
            else:
                tasks = self.api.maniphest.query(status="status-open")
                tasks = tasks.items()
        except phabricator.APIError as err:
            log.warning(f"Could not read tasks from Maniphest: {err}")
            return

        log.info(f"Found {len(tasks)} tasks")

        for phid, task in tasks:
            project = self.config.target  # a sensible default

            this_task_matches = False

            if not self.config.user_phids and not self.config.project_phids:
                this_task_matches = True

            if self.config.user_phids:
                # Checking whether authorPHID, ccPHIDs, ownerPHID
                # are intersecting with self.config.user_phids
                task_relevant_to = set()
                if not self.ignore_cc:
                    task_relevant_to.update(task["ccPHIDs"])
                if not self.config.ignore_owner:
                    task_relevant_to.add(task["ownerPHID"])
                if not self.ignore_author:
                    task_relevant_to.add(task["authorPHID"])
                if len(task_relevant_to.intersection(self.config.user_phids)) > 0:
                    this_task_matches = True

            if self.config.project_phids:
                # Checking whether projectPHIDs
                # is intersecting with self.config.project_phids
                task_relevant_to = set(task["projectPHIDs"])
                if len(task_relevant_to.intersection(self.config.project_phids)) > 0:
                    this_task_matches = True

            if not this_task_matches:
                continue

            extra = {
                "project": project,
                "type": "issue",
                # 'annotations': self.annotations(phid, issue)
            }

            yield self.get_task_for_record(task, extra)

    def revisions(self) -> Iterator[Task]:
        try:
            diffs = self.api.differential.query(status="status-open")
        except phabricator.APIError as err:
            log.warning(f"Could not read revisions from Differential: {err}")
            return

        diffs = list(diffs)

        log.info(f"Found {len(diffs)} differentials")

        for diff in diffs:
            project = self.config.target  # a sensible default

            this_diff_matches = False

            if not self.config.user_phids and not self.config.project_phids:
                this_diff_matches = True

            if self.config.user_phids:
                # Checking whether authorPHID, ccPHIDs, reviewers
                # are intersecting with self.config.user_phids
                diff_relevant_to = set()
                if not self.config.ignore_reviewers:
                    diff_relevant_to.update(list(diff["reviewers"]))
                if not self.ignore_cc:
                    diff_relevant_to.update(diff["ccs"])
                if not self.ignore_author:
                    diff_relevant_to.add(diff["authorPHID"])
                if len(diff_relevant_to.intersection(self.config.user_phids)) > 0:
                    this_diff_matches = True

            if self.config.project_phids:
                # Checking whether projectPHIDs
                # is intersecting with self.config.project_phids
                phabricator_projects = []
                try:
                    phabricator_projects = diff["phabricator:projects"]
                except KeyError:
                    pass

                diff_relevant_to = set(phabricator_projects + [diff["repositoryPHID"]])
                if len(diff_relevant_to.intersection(self.config.project_phids)) > 0:
                    this_diff_matches = True

            if not this_diff_matches:
                continue

            extra = {
                "project": project,
                "type": "pull_request",
                # 'annotations': self.annotations(phid, issue)
            }
            yield self.get_task_for_record(diff, extra)

    def issues(self) -> Iterator[Task]:
        yield from self.tasks()
        yield from self.revisions()

    def to_taskwarrior(
        self, record: dict[str, Any], extra: dict[str, Any]
    ) -> PhabricatorTask:
        return PhabricatorTask(
            project=extra["project"],
            priority=self.priority(record),
            annotations=extra.get("annotations", []),
            udas=PhabricatorUdas(
                title=record["title"],
                url=record["uri"],
                type=extra["type"],
                id=record["uri"].split("/")[-1],
            ),
        )

    def get_default_description(
        self, record: dict[str, Any], extra: dict[str, Any]
    ) -> str:
        return self.build_default_description(
            title=record["title"],
            url=record["uri"],
            number=record["uri"].split("/")[-1],
            cls=extra["type"],
        )

    def priority(self, record: dict[str, Any]) -> config.Priority:
        return (
            self.PRIORITY_MAP.get(record.get("priority", ""))
            or self.config.default_priority
        )
