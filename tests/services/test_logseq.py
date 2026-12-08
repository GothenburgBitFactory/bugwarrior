import datetime
from unittest import mock

import pytest

from bugwarrior.services.logseq import LogseqClient, LogseqService

from .base import to_taskwarrior

SERVICE_CLASS = LogseqService

SERVICE_CONFIG = {
    "service": "logseq",
    "host": "localhost",
    "port": 12315,
    "token": "TESTTOKEN",
}

BASE_URI = "logseq://graph/Test?block-id="


@pytest.fixture
def record():
    return {
        "properties": {
            "id": "67dae9ea-8e4d-4ad1-91dc-72aacc72a802",
            "duration": '{"TODO":[0,1699562197346]}',
        },
        "priority": "C",
        "properties-order": ["duration", "id"],
        "parent": {"id": 7083},
        "id": 7146,
        "uuid": "66699a83-3ee0-4edc-81c6-a24c9b80bec6",
        "path-refs": [
            {"id": 4},
            {"id": 10},
            {"id": 555},
            {"id": 559},
            {"id": 568},
            {"id": 1777},
            {"id": 7070},
        ],
        "content": (
            "DOING [#C] Do something http://example.com/page#NotATag `#code`"
            " #[[Test tag one]] #[[TestTagTwo]] #TestTagThree\n"
            "SCHEDULED: <2025-07-01 Tue>\n"
            "DEADLINE: <2025-07-31 Thu>\n"
            "id:: 67dae9ea-8e4d-4ad1-91dc-72aacc72a802\n"
            ":LOGBOOK:\n"
            "CLOCK: [2025-06-03 Tue 13:56:47]--[2025-06-03 Tue 13:56:49] =>  00:00:02\n"
            ":END:"
        ),
        "properties-text-values": {
            "duration": '{"TODO":[0,1699562197346]}',
            "id": "67dae9ea-8e4d-4ad1-91dc-72aacc72a802",
        },
        "marker": "DOING",
        "page": {"id": 7070},
        "left": {"id": 7109},
        "format": "markdown",
        "refs": [{"id": 4}, {"id": 10}, {"id": 555}, {"id": 568}],
    }


@pytest.fixture
def added_fields():
    """Return the fields that issues() adds to each Logseq block."""
    return {"graph": "Test", "page_title": "TestPageTitle"}


@pytest.fixture
def page():
    return {
        "updatedAt": 1751385600000,
        "journalDay": 20250701,
        "createdAt": 1751371200000,
        "id": 19,
        "name": "jul 1st, 2025",
        "uuid": "6692f0c1-f610-40e3-840f-ba763627de40",
        "journal?": True,
        "originalName": "Jul 1st, 2025",
        "file": {"id": 25},
        "format": "markdown",
    }


class TestLogseqIssue:
    @pytest.fixture
    def service(self, make_service):
        service = make_service()
        service.client = mock.MagicMock(spec=LogseqClient)
        return service

    def test_to_taskwarrior(self, service, record, added_fields):
        expected = {
            "description": "(bw)#7146 - Do something http://example.com/pag .. logseq://graph/Test?block-id=66699a83-3ee0-4edc-81c6-a24c9b80bec6",
            "annotations": [],
            "due": datetime.datetime(year=2025, month=7, day=31),
            "scheduled": datetime.datetime(year=2025, month=7, day=1),
            "wait": None,
            "status": "pending",
            "priority": "L",
            "project": added_fields["graph"],
            "tags": [],
            "logseqid": str(record["id"]),
            "logsequuid": record["uuid"],
            "logseqstate": record["marker"],
            "logseqtitle": "Do something http://example.com/page#NotATag `#code`"
            + " #【Test tag one】 #【TestTagTwo】 #TestTagThree",
            "logsequri": BASE_URI + record["uuid"],
            "logseqscheduled": datetime.datetime(year=2025, month=7, day=1),
            "logseqdeadline": datetime.datetime(year=2025, month=7, day=31),
            "logseqpage": "TestPageTitle",
        }

        actual = to_taskwarrior(service, record | added_fields).to_task_data()

        assert actual == expected

    def test_to_taskwarrior_float_id(self, service, record, added_fields):
        # Logseq may return the block id as a float (7146.0), which would
        # otherwise be stored as the string "7146.000000" and break the
        # unique key across syncs.
        record["id"] = float(record["id"])
        actual = to_taskwarrior(service, record | added_fields)

        assert actual.udas.id == "7146"

    def test_to_taskwarrior_with_tags(self, make_service, record, added_fields):
        overrides = {"import_labels_as_tags": "True"}
        service = make_service(**overrides)
        actual = to_taskwarrior(service, record | added_fields).to_task_data()
        assert actual["tags"] == ["Testtagone", "TestTagTwo", "TestTagThree"]

    def test_to_taskwarrior_todo(self, service, record, added_fields):
        record["content"] = "TODO test task in todo state\n"
        record["marker"] = "TODO"
        actual = to_taskwarrior(service, record | added_fields).to_task_data()
        assert actual["status"] == "pending"

    def test_to_taskwarrior_annotations(self, service, record, added_fields):
        record["content"] = (
            "TODO test task with notes\n"
            "A short note\n"
            "\n"
            "A note that is longer than the annotation length of the configuration"
        )
        record["marker"] = "TODO"
        actual = to_taskwarrior(service, record | added_fields).to_task_data()
        assert actual["annotations"] == [
            "A short note",
            "A note that is longer than the annotation len...",
        ]

    def test_to_taskwarrior_waiting(self, service, record, added_fields):
        record["content"] = "WAITING test task in waiting state\n"
        record["marker"] = "WAITING"
        actual = to_taskwarrior(service, record | added_fields).to_task_data()
        assert actual["status"] == "pending"
        assert actual["wait"] == LogseqService.SOMEDAY

    def test_to_taskwarrior_dates_with_time(self, service, record, added_fields):
        record["content"] = (
            "DOING test schedule and deadline dates with times\n"
            "SCHEDULED: <2025-07-01 Tue 12:30>\n"
            "DEADLINE: <2025-07-31 Thu 12:30>"
        )

        actual = to_taskwarrior(service, record | added_fields).to_task_data()

        scheduled = datetime.datetime(year=2025, month=7, day=1, hour=12, minute=30)
        deadline = datetime.datetime(year=2025, month=7, day=31, hour=12, minute=30)
        assert actual["scheduled"] == scheduled
        assert actual["due"] == deadline
        assert actual["logseqscheduled"] == scheduled
        assert actual["logseqdeadline"] == deadline

    def test_to_taskwarrior_dates_with_repeat(self, service, record, added_fields):
        record["content"] = (
            "DOING test schedule and deadline dates with times\n"
            "SCHEDULED: <2025-07-01 Tue 12:30 .+1d>\n"
            "DEADLINE: <2025-07-31 Thu .+1d>"
        )

        actual = to_taskwarrior(service, record | added_fields).to_task_data()

        scheduled = datetime.datetime(year=2025, month=7, day=1, hour=12, minute=30)
        deadline = datetime.datetime(year=2025, month=7, day=31)
        assert actual["scheduled"] == scheduled
        assert actual["due"] == deadline
        assert actual["logseqscheduled"] == scheduled
        assert actual["logseqdeadline"] == deadline

    def test_issues(self, service, record, added_fields, page):
        service.client.get_graph_name.return_value = added_fields["graph"]
        service.client.get_issues.return_value = [[record]]
        service.client.get_page.return_value = page
        task = next(service.issues())

        expected = {
            "annotations": [],
            "description": f"(bw)#{record['id']}"
            + " - Do something http://example.com/pag"
            + " .. "
            + BASE_URI
            + record["uuid"],
            "due": datetime.datetime(year=2025, month=7, day=31),
            "scheduled": datetime.datetime(year=2025, month=7, day=1),
            "wait": None,
            "status": "pending",
            "priority": "L",
            "project": added_fields["graph"],
            "tags": [],
            "logseqid": str(record["id"]),
            "logsequuid": record["uuid"],
            "logseqstate": record["marker"],
            "logseqtitle": "Do something http://example.com/page#NotATag `#code`"
            + " #【Test tag one】 #【TestTagTwo】 #TestTagThree",
            "logsequri": BASE_URI + record["uuid"],
            "logseqscheduled": datetime.datetime(year=2025, month=7, day=1),
            "logseqdeadline": datetime.datetime(year=2025, month=7, day=31),
            "logseqpage": "Jul 1st, 2025",
        }

        assert task.to_task_data() == expected
