import pytest

from bugwarrior.config.validation import TemplateError
from bugwarrior.description import Description
from bugwarrior.formatter import TaskFormatter

from .base import DumbService, DumbTask, DumbUdas
from .services.base import get_mock_service

DEFAULT_TITLE = "Construct Library on Terminus"
DEFAULT_DESCRIPTION = f"(bw)Is# - {DEFAULT_TITLE}"


@pytest.fixture
def task():
    return DumbTask(
        project="end_of_empire",
        priority="H",
        description=Description(title=DEFAULT_TITLE),
        udas=DumbUdas(url="http://example.com", type="issue"),
    )


@pytest.fixture
def expected():
    return {
        "project": "end_of_empire",
        "priority": "H",
        "description": DEFAULT_DESCRIPTION,
        "tags": [],
        "dumburl": "http://example.com",
        "dumbtype": "issue",
    }


@pytest.fixture
def synchronize(task):
    """
    Return a callable formatting the task with the given templates applied.

    The task is fixed, so that each test only sees what the templates changed.
    """

    def run(templates=None, add_tags=None):
        overrides = {
            f"{field}_template": template
            for field, template in (templates or {}).items()
        }
        if add_tags:
            overrides["add_tags"] = add_tags

        service = get_mock_service(DumbService, overrides)
        formatter = TaskFormatter(service.main_config, service.config)
        return formatter.format_task(task).to_task_data()

    return run


class TestTemplates:
    def test_default_taskwarrior_record(self, synchronize, expected):
        assert synchronize() == expected

    def test_override_description(self, synchronize, expected):
        actual = synchronize({"description": "{{ priority }} - {{ description }}"})

        expected["description"] = f"H - {DEFAULT_DESCRIPTION}"
        assert actual == expected

    def test_override_project(self, synchronize, expected):
        actual = synchronize({"project": "wat_{{ project|upper }}"})

        expected["project"] = "wat_END_OF_EMPIRE"
        assert actual == expected

    def test_tag_templates(self, synchronize, expected):
        actual = synchronize(add_tags=["one", "{{ project }}"])

        expected["tags"] = ["one", "end_of_empire"]
        assert actual == expected


class TestInvalidTemplates:
    """
    A template which cannot produce a valid value is a configuration error.

    A template always renders a string, so a template aimed at a field which
    holds anything else can never work. The error names the template and the
    field, rather than showing the raw pydantic message.
    """

    def test_value_outside_the_field_type_is_reported(self, synchronize):
        with pytest.raises(TemplateError) as excinfo:
            synchronize({"priority": "X"})

        message = str(excinfo.value)
        assert "priority_template = X" in message
        assert "rendered 'X'" in message
        # the target is named, so a user with several services knows which
        assert message.startswith("[unspecified]")

    def test_list_field_is_reported(self, synchronize):
        with pytest.raises(TemplateError, match="tags_template"):
            synchronize({"tags": "one"})
