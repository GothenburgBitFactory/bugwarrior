from pydantic import ValidationError
import pytest

from bugwarrior.annotations import Annotations
from bugwarrior.description import Description
from bugwarrior.formatter import TaskFormatter

from .base import DumbService, DumbTask, DumbUdas
from .services.base import get_mock_service

LONG_MESSAGE = """\
Some message that is over 100 characters. This message is so long it's
going to fill up your floppy disk taskwarrior backup. Actually it's not
that long.""".replace("\n", " ")


def make_formatter(**general_overrides):
    service = get_mock_service(DumbService, general_overrides=general_overrides)
    return TaskFormatter(service.main_config, service.config)


def make_task(**fields):
    return DumbTask(udas=DumbUdas(url="https://example.com", type="issue"), **fields)


class TestDescription:
    def test_default(self):
        description = Description(title=LONG_MESSAGE)
        assert (
            make_formatter().description(description)
            == "(bw)Is# - Some message that is over 100 chara"
        )

    def test_limited(self):
        formatter = make_formatter(description_length="20")
        assert (
            formatter.description(Description(title=LONG_MESSAGE))
            == "(bw)Is# - Some message that is"
        )

    def test_limitless(self):
        formatter = make_formatter(description_length=None)
        assert (
            formatter.description(Description(title=LONG_MESSAGE))
            == f"(bw)Is# - {LONG_MESSAGE}"
        )

    def test_inline_link(self):
        description = Description(title="Fix it", url="https://example.com/7")
        assert (
            make_formatter().description(description)
            == "(bw)Is# - Fix it .. https://example.com/7"
        )

    def test_task_rejects_text(self):
        with pytest.raises(ValidationError):
            make_task(description="(bw)Is# - Fix it")


class TestAnnotations:
    def test_default(self):
        annotations = Annotations(comments=[("some_author", LONG_MESSAGE)])
        assert make_formatter().annotations(annotations) == [
            "@some_author - Some message that is over 100 characters. Thi..."
        ]

    def test_limited(self):
        formatter = make_formatter(annotation_length="20")
        annotations = Annotations(comments=[("some_author", LONG_MESSAGE)])
        assert formatter.annotations(annotations) == [
            "@some_author - Some message that is..."
        ]

    def test_limitless(self):
        formatter = make_formatter(annotation_length=None)
        annotations = Annotations(comments=[("some_author", LONG_MESSAGE)])
        assert formatter.annotations(annotations) == [f"@some_author - {LONG_MESSAGE}"]

    def test_without_author(self):
        annotations = Annotations(
            comments=[(None, "A note"), ("", "Unattributed comment")]
        )
        assert make_formatter().annotations(annotations) == ["A note"]

    def test_with_link(self):
        formatter = make_formatter(annotation_links="true")
        annotations = Annotations(
            comments=[("me", "Hello")], url="https://example.com/1"
        )
        assert formatter.annotations(annotations) == [
            "https://example.com/1",
            "@me - Hello",
        ]


class TestToTaskData:
    def test_formats_description_and_annotations(self):
        task = make_task(
            description=Description(title="Fix it", number=7),
            annotations=Annotations(comments=[("me", "Hello")]),
        )
        data = make_formatter().format_task(task).to_task_data()

        assert data["description"] == "(bw)Is#7 - Fix it"
        assert data["annotations"] == ["@me - Hello"]

    def test_leaves_the_task_unchanged(self):
        task = make_task(description=Description(title="Fix it"))
        service = get_mock_service(
            DumbService, {"project_template": "templated", "add_tags": ["added"]}
        )
        TaskFormatter(service.main_config, service.config).format_task(task)

        assert task.project is None
        assert task.tags == []
