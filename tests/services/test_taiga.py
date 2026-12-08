from datetime import UTC, datetime

import pytest
import responses

from bugwarrior.annotations import Annotations
from bugwarrior.services.taiga import TaigaService

from .base import format_task, to_task_data

SERVICE_CLASS = TaigaService

DUE = datetime(2026, 5, 18, tzinfo=UTC)

SERVICE_CONFIG = {"service": "taiga", "base_uri": "https://one", "auth_token": "two"}


@pytest.fixture
def record():
    return {
        "id": 400,
        "project": 4,
        "ref": 40,
        "subject": "this is a title",
        "tags": ["single", ["bugwarrior", None], ["task", "#c0ffee"]],
        "due_date": "2026-05-18",
    }


class TestTaigaIssue:
    def test_to_taskwarrior(self, service, record):
        record["project_slug"] = "awesome"
        record["annotations"] = Annotations()
        record["url"] = "this is a url"

        actual = to_task_data(service, record)
        expected = {
            "description": "(bw)Is#40 - this is a title .. this is a url",
            "annotations": [],
            "priority": "M",
            "project": "awesome",
            "tags": ["single", "bugwarrior", "task"],
            "taigaid": 40,
            "taigasummary": "this is a title",
            "taigaurl": "this is a url",
            "due": DUE,
        }

        assert actual == expected

    @responses.activate
    def test_issues(self, service, record):
        userid = 1

        responses.get("https://one/api/v1/users/me", json={"id": userid})

        responses.get(
            f"https://one/api/v1/userstories?status__is_closed=false&assigned_to={userid}",
            json=[record],
        )

        responses.get(
            "https://one/api/v1/projects/{}".format(record["project"]),
            json={"slug": "something"},
        )

        responses.get(
            "https://one/api/v1/history/userstory/{}".format(record["id"]),
            json=[{"user": {"username": "you"}, "comment": "Blah blah blah!"}],
        )

        task = next(service.issues())

        expected = {
            "annotations": ["@you - Blah blah blah!"],
            "description": "(bw)Is#40 - this is a title .. https://one/project/something/us/40",
            "priority": "M",
            "project": "something",
            "tags": ["single", "bugwarrior", "task"],
            "taigaid": 40,
            "taigasummary": "this is a title",
            "taigaurl": "https://one/project/something/us/40",
            "due": DUE,
        }

        assert format_task(service, task) == expected
