import pytest
import responses

from bugwarrior.services.youtrack import YoutrackService

from ..base import validate
from .base import format_task, to_task_data

SERVICE_CLASS = YoutrackService

SERVICE_CONFIG = {
    "service": "youtrack",
    "host": "youtrack.example.com",
    "login": "arbitrary_login",
    "token": "arbitrary_token",
    "anonymous": True,
}


@pytest.fixture
def record():
    return {
        "id": "2-1",
        "$type": "Issue",
        "numberInProject": 1,
        "summary": "Hello World",
        "project": {"shortName": "TEST", "$type": "Project"},
        "tags": [
            {"$type": "IssueTag", "name": "bug"},
            {"$type": "IssueTag", "name": "New Feature"},
        ],
    }


class TestYoutrackService:
    @pytest.fixture
    def config(self):
        return {
            "general": {"targets": ["myservice"]},
            "myservice": {"service": "youtrack", "login": "foobar", "token": "XXXXXX"},
        }

    def test_keyring_service(self, config):
        config["myservice"]["host"] = "youtrack.example.com"
        service_config = validate(config).service_configs[0]
        assert (
            service_config.keyring_service == "youtrack://foobar@youtrack.example.com"
        )


class TestYoutrackIssue:
    def test_get_tags_from_labels_uses_legacy_tag_options(
        self, caplog, make_service, record
    ):
        service = make_service(import_tags=True, tag_template="yt_{{tag|lower}}")

        assert service.config.label_template == "yt_{{label|lower}}"
        assert service.get_tags(record) == ["yt_bug", "yt_new_feature"]
        assert (
            "import_tags is deprecated in favor of import_labels_as_tags" in caplog.text
        )
        assert "tag_template is deprecated in favor of label_template" in caplog.text
        assert (
            "The 'tag' variable in YouTrack label templates is deprecated in favor of 'label'."
            in caplog.text
        )

    def test_refine_record_does_not_apply_legacy_tag_template_as_field_template(
        self, make_service, record
    ):
        service = make_service(import_tags=True, tag_template="yt_{{tag|lower}}")

        assert service.config.templates == {}
        assert service.get_task_for_record(record).tags == ["yt_bug", "yt_new_feature"]

    def test_to_taskwarrior(self, service, record):
        service.import_tags = True

        expected_output = {
            "description": "(bw)Is#TEST-1 - Hello World .. https://youtrack.example.com:443/issue/TEST-1",
            "project": "TEST",
            "priority": service.config.default_priority,
            "tags": ["bug", "new_feature"],
            "youtrackissue": "TEST-1",
            "youtracksummary": "Hello World",
            "youtrackurl": "https://youtrack.example.com:443/issue/TEST-1",
            "youtrackproject": "TEST",
            "youtracknumber": "1",
        }
        actual_output = to_task_data(service, record)

        assert actual_output == expected_output

    @responses.activate
    def test_issues(self, service, record):
        responses.get(
            "https://youtrack.example.com:443/api/issues?query=for%3Ame+%23Unresolved&max=100&fields=id,summary,project(shortName),numberInProject,tags(name)",
            json=[record],
        )

        task = next(service.issues())

        expected = {
            "description": "(bw)Is#TEST-1 - Hello World .. https://youtrack.example.com:443/issue/TEST-1",
            "project": "TEST",
            "priority": service.config.default_priority,
            "tags": ["bug", "new_feature"],
            "youtrackissue": "TEST-1",
            "youtracksummary": "Hello World",
            "youtrackurl": "https://youtrack.example.com:443/issue/TEST-1",
            "youtrackproject": "TEST",
            "youtracknumber": "1",
        }

        assert format_task(service, task) == expected
