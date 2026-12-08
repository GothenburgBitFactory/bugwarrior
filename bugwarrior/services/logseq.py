from collections.abc import Iterator
from datetime import datetime
import logging
import re
import sys
import typing
from typing import Any

from pydantic import Field
import requests

from bugwarrior import config
from bugwarrior.annotations import Annotations
from bugwarrior.description import Description
from bugwarrior.services import Client, Service
from bugwarrior.task import Date, Status, String, Task, Udas

log = logging.getLogger(__name__)


class LogseqConfig(config.ServiceConfig):
    service: typing.Literal["logseq"]
    KEYRING_SERVICE = "http://{host}:{port}"
    host: str = "localhost"
    port: int = 12315
    token: str
    task_state: config.ConfigList = [
        "DOING",
        "TODO",
        "NOW",
        "LATER",
        "IN-PROGRESS",
        "WAIT",
        "WAITING",
        # states DONE and CANCELED/CANCELLED are skipped by default
    ]
    char_open_link: str = "【"
    char_close_link: str = "】"
    char_open_bracket: str = "〈"
    char_close_bracket: str = "〉"
    inline_links: bool = True
    import_labels_as_tags: bool = False
    label_template: str = "{{label}}"

    only_if_assigned: config.UnsupportedOption[str] = ""
    also_unassigned: config.UnsupportedOption[bool] = False


class LogseqClient(Client):
    def __init__(self, host: str, port: int, token: str, filter: str) -> None:
        self.host = host
        self.port = port
        self.token = token
        self.filter = filter

        self.headers = {
            "Authorization": "Bearer " + self.token,
            "content-type": "application/json; charset=utf-8",
        }

    def _datascript_query(self, query: str) -> Any:
        try:
            response = requests.post(
                f"http://{self.host}:{self.port}/api",
                headers=self.headers,
                json={"method": "logseq.DB.datascriptQuery", "args": [query]},
            )
            return self.json_response(response)
        except requests.exceptions.ConnectionError as ce:
            log.fatal("Unable to connect to Logseq HTTP APIs server. %s", ce)
            sys.exit(1)

    def _get_current_graph(self) -> dict[str, Any]:
        try:
            response = requests.post(
                f"http://{self.host}:{self.port}/api",
                headers=self.headers,
                json={"method": "logseq.getCurrentGraph", "args": []},
            )
            return self.json_response(response)
        except requests.exceptions.ConnectionError as ce:
            log.fatal("Unable to connect to Logseq HTTP APIs server. %s", ce)
            sys.exit(1)

    def get_graph_name(self) -> str | None:
        graph = self._get_current_graph()
        return graph["name"] if graph else None

    def get_page(self, page_id: int) -> dict[str, Any]:
        try:
            response = requests.post(
                f"http://{self.host}:{self.port}/api",
                headers=self.headers,
                json={"method": "logseq.getPage", "args": [page_id]},
            )
            return self.json_response(response)
        except requests.exceptions.ConnectionError as ce:
            log.fatal("Unable to connect to Logseq HTTP APIs server. %s", ce)
            sys.exit(1)

    def get_issues(self) -> Any:
        query = f"""
            [:find (pull ?b [*])
                :where [?b :block/marker ?marker]
                [(contains? #{{{self.filter}}} ?marker)]
            ]
        """
        result = self._datascript_query(query)
        if "error" in result:
            log.fatal(
                "Error querying Logseq: %s using query %s", result["error"], query
            )
            sys.exit(1)
        return result


class LogseqUdas(Udas):
    """Service-specific UDAs contributed by Logseq."""

    PREFIX = "logseq"
    UNIQUE_KEY = ("id", "uuid")

    id: String = Field(title="Logseq ID")
    uuid: String = Field(title="Logseq UUID")
    state: String = Field(title="Logseq State")
    title: String = Field(title="Logseq Title")
    uri: String = Field(title="Logseq URI")
    scheduled: Date = Field(title="Logseq Scheduled")
    deadline: Date = Field(title="Logseq Deadline")
    page: String = Field(title="Logseq Page")


class LogseqTask(Task):
    udas: LogseqUdas


class LogseqService(Service):
    API_VERSION = 2.0
    TASK_SCHEMA = LogseqTask
    CONFIG_SCHEMA = LogseqConfig

    # Local 2038-01-18, with time 00:00:00.
    # A date far away, with semantically meaningful to GTD users.
    # see https://taskwarrior.org/docs/dates/
    SOMEDAY = datetime(2038, 1, 18)

    # map A B C priority to H M L
    PRIORITY_MAP: dict[str, config.Priority] = {"A": "H", "B": "M", "C": "L"}

    # `pending` is the defuault state. Taskwarrior will dynamcily change task to `waiting`
    # state if wait date is set to a future date.
    STATE_MAP: dict[str, Status] = {
        "IN-PROGRESS": "pending",
        "DOING": "pending",
        "TODO": "pending",
        "NOW": "pending",
        "LATER": "pending",
        "WAIT": "pending",
        "WAITING": "pending",
        "DONE": "completed",
        "CANCELED": "deleted",
        "CANCELLED": "deleted",
    }

    def __init__(
        self, config: LogseqConfig, main_config: config.MainSectionConfig
    ) -> None:
        super().__init__(config, main_config)
        self.token = self.get_secret("token")
        filter = '"' + '" "'.join(self.config.task_state) + '"'
        self.client = LogseqClient(
            host=self.config.host,
            port=self.config.port,
            token=self.token,
            filter=filter,
        )

    def issues(self) -> Iterator[Task]:
        graph_name = self.client.get_graph_name()
        for issue in self.client.get_issues():
            parent_page = self.client.get_page(issue[0]["parent"]["id"])
            issue[0]["graph"] = graph_name
            issue[0]["page_title"] = (
                parent_page["originalName"] if parent_page else None
            )
            yield self.get_task_for_record(issue[0])

    # replace characters that cause escaping issues like [] and "
    # this is a workaround for https://github.com/ralphbean/taskw/issues/172
    def _unescape_content(self, content: str) -> str:
        return (
            content.replace('"', "'")  # prevent &dquote; in task details
            .replace(
                "[[", self.config.char_open_link
            )  # alternate brackets for linked items
            .replace("]]", self.config.char_close_link)
            .replace("[", self.config.char_open_bracket)  # prevent &open; and &close;
            .replace("]", self.config.char_close_bracket)
        )

    # remove brackets and spaces to compress display format of mutli work tags
    # e.g from #[[Multi Word]] to #MultiWord
    def _compress_tag_format(self, tag: str) -> str:
        return (
            tag.replace(self.config.char_open_link, "")
            .replace(" ", "")
            .replace(self.config.char_close_link, "")
        )

    # get an optimized and formatted title
    def get_formatted_title(self, record: dict[str, Any]) -> str:
        # use first line only and remove state and priority
        first_line = (
            record["content"]
            .split("\n")[0]  # only use first line
            .split(self.get_logseq_state(record) + " ")[1]  # remove state marker
            .replace("[#A] ", "")  # remove priority markers
            .replace("[#B] ", "")
            .replace("[#C] ", "")
        )
        return self._unescape_content(first_line)

    # get a list of tags from the task content
    def get_tags_from_content(self, record: dict[str, Any]) -> list[str]:
        # pattern match for #[[multi word]] tags and #single word tags
        # but ignore any non-tag use of the # character in URLs
        # like http://example.com/page#test or in `#code`
        # Regex Pattern: (?<=\s)(#【.*?】|#\S+)
        # Note that this is processed after the content is unescaped,
        # so we use the char_open_link and char_close_link
        tags = re.findall(
            r"(?<=\s)"
            + "(#"
            + self.config.char_open_link
            + r".*?"
            + self.config.char_close_link
            + r"|#\S+"
            + ")",
            self.get_formatted_title(record),
        )
        # compress format to single words and strip leading `#`
        tags = [self._compress_tag_format(t).lstrip("#") for t in tags]
        return tags

    # get a list of annotations from the content
    def get_annotations_from_content(
        self, content: str
    ) -> tuple[list[str], datetime | None, datetime | None]:
        annotations = []
        scheduled_date = None
        deadline_date = None
        in_logbook = False
        for line in content.split("\n"):
            # Ignore things which are only useful within Logseq
            if in_logbook:
                if line.startswith(":END:"):
                    in_logbook = False

                continue

            if line.startswith(":LOGBOOK:"):
                in_logbook = True
                continue

            if line.startswith("id::"):
                continue

            # handle special annotations
            if line.startswith("SCHEDULED: "):
                scheduled_date = self.get_scheduled_date(line)
            elif line.startswith("DEADLINE: "):
                deadline_date = self.get_scheduled_date(line)
            else:
                annotations.append(self._unescape_content(line))
        annotations.pop(0)  # remove first line
        return annotations, scheduled_date, deadline_date

    def get_url(self, record: dict[str, Any]) -> str:
        return f"logseq://graph/{record['graph']}?block-id={record['uuid']}"

    def get_logseq_state(self, record: dict[str, Any]) -> str:
        return record["marker"]

    def get_scheduled_date(self, scheduled: str) -> datetime | None:
        # format is <YYYY-MO-DD DAY HH:MM .+1d>
        # e.g. <2024-06-20 Thu 10:55 .+1d>
        date_split = (
            scheduled.replace("DEADLINE: <", "")
            .replace("SCHEDULED: <", "")
            .replace(">", "")
            .strip()
            .split(" ")
        )
        if (
            len(date_split) == 2
            or len(date_split) == 3
            and (date_split[2][0] in ("+", "."))
        ):  # <date day>
            date = date_split[0]
            date_format = "%Y-%m-%d"
        elif len(date_split) == 3 or len(date_split) == 4:  # <date day time>
            date = date_split[0] + " " + date_split[2]
            date_format = "%Y-%m-%d %H:%M"
        else:
            log.warning(f"Could not determine date format from {scheduled}")
            return None

        try:
            return datetime.strptime(date, date_format)
        except ValueError:
            log.warning(f"Could not parse date {date} from {scheduled}")
        return None

    def _is_waiting(self, record: dict[str, Any]) -> bool:
        return self.get_logseq_state(record) in ["WAIT", "WAITING"]

    def to_taskwarrior(self, record: dict[str, Any]) -> LogseqTask:
        annotations, scheduled_date, deadline_date = self.get_annotations_from_content(
            record["content"]
        )
        wait_date = min(
            [d for d in [scheduled_date, deadline_date, self.SOMEDAY] if d is not None]
        )
        description = Description(
            title=self.get_formatted_title(record),
            url=self.get_url(record) if self.config.inline_links else "",
            number=record["id"],
            kind="",
        )
        return LogseqTask(
            description=description,
            project=record["graph"],
            priority=self.get_priority(record.get("priority")),
            annotations=Annotations(
                comments=[(None, line) for line in annotations],
                url=self.get_url(record),
            ),
            tags=self.get_tags_from_labels(record, self.get_tags_from_content(record)),
            due=deadline_date,
            scheduled=scheduled_date,
            wait=wait_date if self._is_waiting(record) else None,
            status=self.STATE_MAP[self.get_logseq_state(record)],
            udas=LogseqUdas(
                # Logseq can return the block id as a float (7146.0).
                # The UDA holds a string, so round-trip through int.
                id=str(int(record["id"])),
                uuid=record["uuid"],
                state=record["marker"],
                title=self.get_formatted_title(record),
                uri=self.get_url(record),
                scheduled=scheduled_date,
                deadline=deadline_date,
                page=record["page_title"],
            ),
        )
