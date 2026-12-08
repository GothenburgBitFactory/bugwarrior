import pytest

from bugwarrior.annotations import Annotations
from bugwarrior.services.trac import TracService

from .base import format_task, to_task_data

SERVICE_CLASS = TracService

SERVICE_CONFIG = {
    "service": "trac",
    "base_uri": "ljlkajsdfl.com",
    "username": "something",
    "password": "somepwd",
}


@pytest.fixture
def record():
    return {
        "url": "http://some/url.com/",
        "summary": "Some Summary",
        "number": 204,
        "priority": "critical",
        "component": "testcomponent",
    }


class FakeTracTicket:
    @staticmethod
    def changeLog(issuenumber):
        return []


class FakeTracServer:
    ticket = FakeTracTicket()


class FakeTracLib:
    server = FakeTracServer()

    def __init__(self, record):
        self.record = record

    @staticmethod
    def query_tickets(query):
        return ["something"]

    def get_ticket(self, ticket):
        return (1, None, None, self.record)


class TestTracIssue:
    @pytest.fixture
    def service(self, record, make_service):
        service = make_service()
        service.trac = FakeTracLib(record)
        return service

    def test_to_taskwarrior(self, service, record):
        record["annotations"] = Annotations(comments=[(None, "alpha"), (None, "beta")])
        record["project_name"] = "some project"
        expected_output = {
            "description": "(bw)Is#204 - Some Summary .. http://some/url.com/",
            "project": record["project_name"],
            "priority": service.PRIORITY_MAP[record["priority"]],
            "annotations": ["alpha", "beta"],
            "tracurl": record["url"],
            "tracsummary": record["summary"],
            "tracnumber": record["number"],
            "traccomponent": record["component"],
            "tags": [],
        }
        actual_output = to_task_data(service, record)

        assert actual_output == expected_output

    def test_issues(self, service):
        task = next(service.issues())

        expected = {
            "annotations": [],
            "tags": [],
            "description": "(bw)Is#1 - Some Summary .. https://ljlkajsdfl.com/ticket/1",
            "priority": "H",
            "project": "unspecified",
            "tracnumber": 1,
            "tracsummary": "Some Summary",
            "tracurl": "https://ljlkajsdfl.com/ticket/1",
            "traccomponent": "testcomponent",
        }

        assert format_task(service, task) == expected
