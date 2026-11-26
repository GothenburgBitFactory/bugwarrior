from collections.abc import Iterator
import logging
import typing
from typing import Any

from pydantic import (
    AliasChoices,
    Field,
    computed_field,
    field_validator,
    model_validator,
)
import requests
import urllib3

from bugwarrior import config
from bugwarrior.services import Client, Service
from bugwarrior.task import String, Task, Udas

log = logging.getLogger(__name__)


class YoutrackConfig(config.ServiceConfig):
    service: typing.Literal["youtrack"]
    KEYRING_SERVICE = "youtrack://{login}@{host}"
    host: config.NoSchemeUrl
    login: str
    token: str

    anonymous: bool = False
    port: int | None = None
    use_https: bool = True
    verify_ssl: bool = True
    incloud_instance: bool = False
    query: str = "for:me #Unresolved"
    query_limit: int = 100
    import_labels_as_tags: bool = Field(
        True, validation_alias=AliasChoices("import_labels_as_tags", "import_tags")
    )
    label_template: str = Field(
        "{{label|lower}}",
        validation_alias=AliasChoices("label_template", "tag_template"),
    )

    only_if_assigned: config.UnsupportedOption[str] = ""
    also_unassigned: config.UnsupportedOption[bool] = False

    @model_validator(mode="before")
    @classmethod
    def deprecate_legacy_tag_options(cls, values: Any) -> Any:
        if not isinstance(values, dict):
            return values

        if "import_tags" in values:
            log.warning("import_tags is deprecated in favor of import_labels_as_tags")
        if "tag_template" in values:
            log.warning("tag_template is deprecated in favor of label_template")

        template = values.get("label_template", values.get("tag_template"))
        if isinstance(template, str) and "tag" in template:
            log.warning(
                "The 'tag' variable in YouTrack label templates is deprecated "
                "in favor of 'label'."
            )

        return values

    @field_validator("label_template", mode="after")
    @classmethod
    def migrate_legacy_tag_template(cls, value: str) -> str:
        return value.replace("tag", "label")

    @computed_field
    @property
    def base_url(self) -> str:
        if self.use_https:
            scheme = "https"
            port = 443
        else:
            scheme = "http"
            port = 80
        port = self.port or port
        base_url = f"{scheme}://{self.host}:{port}"
        if self.incloud_instance:
            base_url += "/youtrack"
        return base_url


class YoutrackUdas(Udas):
    """Service-specific UDAs contributed by YouTrack."""

    PREFIX = "youtrack"
    UNIQUE_KEY = ("url",)

    issue: String = Field(title="YouTrack Issue")
    summary: String = Field(title="YouTrack Summary")
    url: String = Field(title="YouTrack URL")
    project: String = Field(title="YouTrack Project")
    number: String = Field(title="YouTrack Project Issue Number")


class YoutrackTask(Task):
    udas: YoutrackUdas


class YoutrackService(Service):
    API_VERSION = 2.0
    TASK_SCHEMA = YoutrackTask
    CONFIG_SCHEMA = YoutrackConfig

    PRIORITY_MAP: dict[str, config.Priority] = {}

    def __init__(
        self, config: YoutrackConfig, main_config: config.MainSectionConfig
    ) -> None:
        super().__init__(config, main_config)

        self.rest_url = self.config.base_url + "/api"

        self.session = requests.Session()
        self.session.headers["Accept"] = "application/json"
        if not self.config.verify_ssl:
            urllib3.disable_warnings()
            self.session.verify = False

        token = self.get_secret("token", self.config.login)
        self.session.headers["Authorization"] = f"Bearer {token}"

    def issues(self) -> Iterator[Task]:
        params = {
            "query": self.config.query,
            "max": self.config.query_limit,
            "fields": "id,summary,project(shortName),numberInProject,tags(name)",
        }
        resp = self.session.get(self.rest_url + "/issues", params=params)
        issues = Client.json_response(resp)
        log.debug(" Found %i total.", len(issues))

        for issue in issues:
            yield self.get_task_for_record(issue)

    def to_taskwarrior(
        self, record: dict[str, Any], extra: dict[str, Any]
    ) -> YoutrackTask:
        number = self.get_number_in_project(record)
        return YoutrackTask(
            project=self.get_project(record),
            priority=self.get_priority(record),
            tags=self.get_tags(record),
            udas=YoutrackUdas(
                issue=self.get_issue(record),
                summary=self.get_issue_summary(record),
                url=self.get_issue_url(record),
                project=self.get_project(record),
                # numberInProject is an integer, but this UDA has always been
                # declared as a string. Changing the type would break user taskrcs.
                number=None if number is None else str(number),
            ),
        )

    def get_issue(self, record: dict[str, Any]) -> str:
        return (
            (self.get_project(record) or "")
            + "-"
            + str(self.get_number_in_project(record))
        )

    def get_issue_summary(self, record: dict[str, Any]) -> str | None:
        return record.get("summary")

    def get_issue_url(self, record: dict[str, Any]) -> str:
        return f"{self.config.base_url}/issue/{self.get_issue(record)}"

    def get_project(self, record: dict[str, Any]) -> str | None:
        return record.get("project", {}).get("shortName")

    def get_number_in_project(self, record: dict[str, Any]) -> int | None:
        return record.get("numberInProject")

    def get_default_description(
        self, record: dict[str, Any], extra: dict[str, Any]
    ) -> str:
        return self.build_default_description(
            title=self.get_issue_summary(record) or "",
            url=self.get_issue_url(record),
            number=self.get_issue(record),
            cls="issue",
        )

    def get_tags(self, record: dict[str, Any]) -> list[str]:
        return self.get_tags_from_labels(
            record, [tag["name"] for tag in record.get("tags", [])]
        )
