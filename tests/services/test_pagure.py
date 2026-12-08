import datetime

import pytest
import responses

from bugwarrior.annotations import Annotations
from bugwarrior.services.pagure import PagureService

from .base import format_task, to_task_data

SERVICE_CLASS = PagureService

SERVICE_CONFIG = {"service": "pagure", "base_url": "https://pagure.io", "repo": "repo"}


@pytest.fixture
def record():
    return {
        "html_url": "https://pagure.io/repo/issue/1",
        "repo": "repo",
        "title": "Hello World",
        "id": 1,
        "date_created": "0",
        "tags": ["Bug", "Needs Work"],
        "comments": [],
        "type": "issue",
        "project_name": "repo",
        "annotations": Annotations(),
    }


class TestPagureIssue:
    def test_to_taskwarrior(self, service, record):
        expected = {
            "description": "(bw)Is#1 - Hello World .. https://pagure.io/repo/issue/1",
            "annotations": [],
            "priority": "M",
            "project": "repo",
            "tags": [],
            "pagureurl": "https://pagure.io/repo/issue/1",
            "pagurerepo": "repo",
            "paguretype": "issue",
            "paguretitle": "Hello World",
            "pagureid": 1,
            "paguredatecreated": datetime.datetime(1970, 1, 1, tzinfo=datetime.UTC),
        }
        assert to_task_data(service, record) == expected

    @responses.activate
    def test_issues(self, service):
        responses.get(
            "https://pagure.io/api/0/repo/issues",
            json={
                "issues": [
                    {
                        "id": 1,
                        "title": "Hello World",
                        "date_created": "0",
                        "tags": ["Bug", "Needs Work"],
                        "comments": [],
                    }
                ]
            },
        )
        responses.get(
            "https://pagure.io/api/0/repo/pull-requests", json={"requests": []}
        )

        task = next(service.issues())

        expected = {
            "annotations": [],
            "description": "(bw)Is#1 - Hello World .. https://pagure.io/repo/issue/1",
            "priority": "M",
            "project": "repo",
            "tags": [],
            "pagureurl": "https://pagure.io/repo/issue/1",
            "pagurerepo": "repo",
            "paguretype": "issue",
            "paguretitle": "Hello World",
            "pagureid": 1,
            "paguredatecreated": datetime.datetime(1970, 1, 1, tzinfo=datetime.UTC),
        }
        assert format_task(service, task) == expected

    def test_get_tags_from_labels_uses_legacy_tag_options(
        self, caplog, make_service, record
    ):
        service = make_service(import_tags=True, tag_template="pg_{{label}}")

        assert service.get_tags(record) == ["pg_Bug", "pg_Needs_Work"]
        assert (
            "import_tags is deprecated in favor of import_labels_as_tags" in caplog.text
        )
        assert "tag_template is deprecated in favor of label_template" in caplog.text

    def test_refine_record_does_not_apply_legacy_tag_template_as_field_template(
        self, make_service, record
    ):
        service = make_service(import_tags=True, tag_template="pg_{{label}}")

        assert service.config.templates == {}
        assert service.get_task_for_record(record).tags == ["pg_Bug", "pg_Needs_Work"]
