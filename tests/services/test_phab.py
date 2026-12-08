import pytest

from bugwarrior.annotations import Annotations
from bugwarrior.services.phab import PhabricatorService

from .base import to_taskwarrior

SERVICE_CLASS = PhabricatorService

SERVICE_CONFIG = {"service": "phabricator", "host": "https://phabricator.example.com"}


@pytest.fixture
def record():
    return {
        "id": 42,
        "uri": "https://phabricator.example.com/arbitrary_username/project/issues/3",
        "title": "A phine phabricator issue",
        "project": "PHROJECT",
        "type": "issue",
        "annotations": Annotations(),
    }


class TestPhabricatorIssue:
    def test_to_taskwarrior(self, service, record):
        service.import_labels_as_tags = True

        expected_output = {
            "description": "(bw)Is#3 - A phine phabricator issue .. https://phabricator.example.com/arbitrary_username/project/issues/3",
            "phabricatorurl": record["uri"],
            "phabricatortype": record["type"],
            "phabricatortitle": record["title"],
            "phabricatorid": "3",
            "project": "PHROJECT",
            "priority": "M",
            "annotations": [],
        }
        actual_output = to_taskwarrior(service, record).to_task_data()

        assert actual_output == expected_output

    @pytest.mark.skip(reason="The phabricator library is hard to mock.")
    def test_issues(self):
        pass
