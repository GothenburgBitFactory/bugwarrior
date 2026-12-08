import pytest
import responses

from bugwarrior.annotations import Annotations
from bugwarrior.services.bitbucket import BitbucketService

from .base import format_task, to_task_data

SERVICE_CLASS = BitbucketService

SERVICE_CONFIG = {
    "service": "bitbucket",
    "username": "somename",
    "key": "something",
    "secret": "something else",
}


@pytest.fixture
def record():
    return {
        "priority": "trivial",
        "id": 100,
        "title": "Some Title",
        "url": "http://hello-there.com/",
        "project": "Something",
        "annotations": Annotations(comments=[(None, "One")]),
    }


class TestBitbucketIssue:
    @pytest.fixture
    def service(self, make_service):
        with responses.mock:
            responses.post(
                "https://bitbucket.org/site/oauth2/access_token",
                json={"access_token": "sometoken", "refresh_token": "anothertoken"},
            )
            return make_service()

    def test_to_taskwarrior(self, service, record):
        expected_output = {
            "description": "(bw)Is#100 - Some Title .. http://hello-there.com/",
            "project": record["project"],
            "priority": service.PRIORITY_MAP[record["priority"]],
            "annotations": ["One"],
            "bitbucketurl": record["url"],
            "bitbucketid": record["id"],
            "bitbuckettitle": record["title"],
            "tags": [],
        }
        actual_output = to_task_data(service, record)

        assert actual_output == expected_output

    @responses.activate
    def test_issues(self, service):
        responses.get(
            "https://api.bitbucket.org/2.0/repositories/somename/",
            json={"values": [{"full_name": "somename/somerepo", "has_issues": True}]},
        )

        responses.get(
            "https://api.bitbucket.org/2.0/repositories/somename/somerepo/issues/",
            json={
                "values": [
                    {
                        "title": "Some Bug",
                        "status": "open",
                        "links": {"html": {"href": "example.com"}},
                        "id": 1,
                    }
                ]
            },
        )

        responses.get(
            "https://api.bitbucket.org/2.0/repositories/somename/somerepo/pullrequests/",
            json={
                "values": [
                    {
                        "title": "Some Feature",
                        "state": "open",
                        "links": {"html": {"href": "example.com"}},
                        "id": 1,
                    }
                ]
            },
        )

        responses.get(
            "https://api.bitbucket.org/2.0/repositories/somename/somerepo/pullrequests/1/comments",
            json={
                "values": [
                    {
                        "user": {"username": "nobody"},
                        "content": {"raw": "Some comment."},
                    }
                ]
            },
        )

        issue, pr = (i for i in service.issues())

        expected_issue = {
            "annotations": ["@nobody - Some comment."],
            "tags": [],
            "bitbucketid": 1,
            "bitbuckettitle": "Some Bug",
            "bitbucketurl": "example.com",
            "description": "(bw)Is#1 - Some Bug .. example.com",
            "priority": "M",
            "project": "somerepo",
        }

        assert format_task(service, issue) == expected_issue

        expected_pr = {
            "annotations": ["@nobody - Some comment."],
            "tags": [],
            "bitbucketid": 1,
            "bitbuckettitle": "Some Feature",
            "bitbucketurl": "https://bitbucket.org/",
            "description": "(bw)Is#1 - Some Feature .. https://bitbucket.org/",
            "priority": "M",
            "project": "somerepo",
        }

        assert format_task(service, pr) == expected_pr

    def test_get_owner(self, service):
        issue = {"title": "Foobar", "assignee": {"username": "tintin"}}
        assert service.get_owner(("foo", issue)) == "tintin"

    def test_get_owner_none(self, service):
        issue = {"title": "Foobar", "assignee": None}
        assert service.get_owner(("foo", issue)) is None

    @responses.activate
    def test_fetch_issues_pagination(self, service):
        responses.get(
            "https://api.bitbucket.org/2.0/repositories/somename/somerepo/issues/",
            json={
                "values": [
                    {
                        "title": "Some Bug",
                        "status": "open",
                        "links": {"html": {"href": "example.com"}},
                        "id": 1,
                    }
                ],
                "next": "https://api.bitbucket.org/2.0/repositories/somename/somerepo/issues/?page=2",
            },
        )
        responses.get(
            "https://api.bitbucket.org/2.0/repositories/somename/somerepo/issues/?page=2",
            json={
                "values": [
                    {
                        "title": "Some Other Bug",
                        "status": "open",
                        "links": {"html": {"href": "example.com"}},
                        "id": 2,
                    }
                ]
            },
        )
        issues = list(service.fetch_issues("somename/somerepo"))
        expected = [
            (
                "somename/somerepo",
                {
                    "title": "Some Bug",
                    "status": "open",
                    "links": {"html": {"href": "example.com"}},
                    "id": 1,
                },
            ),
            (
                "somename/somerepo",
                {
                    "title": "Some Other Bug",
                    "status": "open",
                    "links": {"html": {"href": "example.com"}},
                    "id": 2,
                },
            ),
        ]
        assert issues == expected
