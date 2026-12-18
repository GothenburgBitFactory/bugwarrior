import pytest
import responses

from bugwarrior.services.taskade import TaskadeClient, TaskadeService

from ..base import validate
from .base import get_mock_service

API_URL = "https://www.taskade.com/api/v1"

SERVICE_CLASS = TaskadeService

SERVICE_CONFIG = {
    "service": "taskade",
    "token": "arbitrary_token",
    "project_ids": "arbitraryproject",
}


@pytest.fixture
def record():
    return {
        "id": "arbitrary-task",
        "text": "Arbitrary task",
        "parentId": "arbitrary-title",
        "completed": False,
    }


@pytest.fixture
def extra():
    return {
        "project": "Arbitrary Project",
        "projectid": "arbitraryproject",
        "url": "https://www.taskade.com/d/arbitraryproject",
    }


class TestTaskadeClient:
    @responses.activate
    def test_get_tasks_paginates(self):
        responses.get(
            f"{API_URL}/projects/arbitraryproject/tasks",
            match=[responses.matchers.query_param_matcher({"limit": "1000"})],
            json={
                "ok": True,
                "items": [{"id": "a", "text": "A", "completed": False}],
                "hasMore": True,
                "nextCursor": "a",
            },
        )
        responses.get(
            f"{API_URL}/projects/arbitraryproject/tasks",
            match=[
                responses.matchers.query_param_matcher({"limit": "1000", "after": "a"})
            ],
            json={
                "ok": True,
                "items": [{"id": "b", "text": "B", "completed": False}],
                "hasMore": False,
                "nextCursor": None,
            },
        )

        client = TaskadeClient("arbitrary_token")
        tasks = list(client.get_tasks("arbitraryproject"))

        assert [task["id"] for task in tasks] == ["a", "b"]
        assert all(
            call.request.headers["Authorization"] == "Bearer arbitrary_token"
            for call in responses.calls
        )

    @responses.activate
    def test_retries_after_rate_limit(self):
        url = f"{API_URL}/projects/arbitraryproject"
        responses.get(url, status=429, headers={"Retry-After": "0"})
        responses.get(url, json={"ok": True, "item": {"id": "arbitraryproject"}})

        client = TaskadeClient("arbitrary_token")

        assert client.get_project("arbitraryproject") == {"id": "arbitraryproject"}
        assert len(responses.calls) == 2


class TestTaskadeService:
    def test_keyring_service(self):
        conf = validate(
            {"general": {"targets": ["myservice"]}, "myservice": SERVICE_CONFIG}
        ).service_configs[0]
        assert conf.keyring_service == "taskade://"

    def test_to_taskwarrior(self, service, record, extra):
        issue = service.get_issue_for_record(record, extra)

        expected = {
            "project": "Arbitrary Project",
            "priority": "M",
            "annotations": [],
            "taskadeid": "arbitrary-task",
            "taskadetitle": "Arbitrary task",
            "taskadeparentid": "arbitrary-title",
            "taskadeprojectid": "arbitraryproject",
            "taskadeurl": "https://www.taskade.com/d/arbitraryproject",
        }

        assert issue.to_taskwarrior().to_task_data() == expected

    @responses.activate
    def test_issues(self, service, record):
        responses.get(
            f"{API_URL}/projects/arbitraryproject",
            json={
                "ok": True,
                "item": {
                    "id": "arbitraryproject",
                    "name": "Arbitrary Project",
                    "completed": False,
                },
            },
        )
        responses.get(
            f"{API_URL}/projects/arbitraryproject/tasks",
            json={
                "ok": True,
                "items": [
                    {
                        "id": "arbitrary-title",
                        "text": "Arbitrary Project",
                        "completed": False,
                    },
                    record,
                    {
                        "id": "arbitrary-subtask",
                        "text": "Arbitrary subtask",
                        "parentId": "arbitrary-task",
                        "completed": False,
                    },
                    {
                        "id": "arbitrary-done",
                        "text": "Arbitrary completed task",
                        "parentId": "arbitrary-title",
                        "completed": True,
                    },
                ],
                "hasMore": False,
                "nextCursor": None,
            },
        )

        tasks = [task.to_task_data() for task in service.issues()]

        assert [task["taskadeid"] for task in tasks] == [
            "arbitrary-task",
            "arbitrary-subtask",
        ]
        assert tasks[0] == {
            "project": "Arbitrary Project",
            "priority": "M",
            "annotations": [],
            "tags": [],
            "description": (
                "(bw)# - Arbitrary task .. https://www.taskade.com/d/arbitraryproject"
            ),
            "taskadeid": "arbitrary-task",
            "taskadetitle": "Arbitrary task",
            "taskadeparentid": "arbitrary-title",
            "taskadeprojectid": "arbitraryproject",
            "taskadeurl": "https://www.taskade.com/d/arbitraryproject",
        }

    @responses.activate
    def test_issues_annotation_links(self, record):
        service = get_mock_service(
            TaskadeService, SERVICE_CONFIG, general_overrides={"annotation_links": True}
        )
        responses.get(
            f"{API_URL}/projects/arbitraryproject",
            json={"ok": True, "item": {"id": "arbitraryproject", "name": "P"}},
        )
        responses.get(
            f"{API_URL}/projects/arbitraryproject/tasks",
            json={"ok": True, "items": [record], "hasMore": False, "nextCursor": None},
        )

        task = next(service.issues())

        assert task.annotations == ["https://www.taskade.com/d/arbitraryproject"]
