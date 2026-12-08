import abc
import pathlib
from pathlib import Path
import re
import unittest.mock

from pydantic import ValidationError
from pydantic_core import PydanticSerializationError
import pytest

from bugwarrior import services
from bugwarrior.description import Description

from .base import DumbService, DumbTask, DumbUdas, make_service
from .services.base import get_mock_service

LONG_MESSAGE = """\
Some message that is over 100 characters. This message is so long it's
going to fill up your floppy disk taskwarrior backup. Actually it's not
that long.""".replace("\n", " ")


def check_architecture(
    klass: abc.ABCMeta, allowed_references: dict[str, int] | None = None
):
    """
    Bidirectional communication between the base classes and their children
    has been a source of complication as changes to any part of the
    circular data flow can create unpredictable side-effects. Data goes one
    way: Service calls Issue, and Issue never calls Service.

    Here, we cheaply count how many times each abstract method is named in
    the base module. Only the call which maps a record to a task is allowed;
    any other one means the data could flow both ways again.
    """
    base = Path(services.__file__).read_text()
    allowed_references = allowed_references or {}

    for method in klass.__abstractmethods__:
        references = re.findall(rf"{method}\(", base)
        assert len(references) == allowed_references.get(method, 1), references


class TestService:
    def test_architecture(self):
        check_architecture(services.Service, allowed_references={"to_taskwarrior": 2})

    def test_build_annotations_default(self):
        service = get_mock_service(DumbService)

        annotations = service.build_annotations(
            (("some_author", LONG_MESSAGE),), "example.com"
        )
        assert annotations == [
            "@some_author - Some message that is over 100 characters. Thi..."
        ]

    def test_build_annotations_limited(self):
        service = get_mock_service(
            DumbService, general_overrides={"annotation_length": "20"}
        )

        annotations = service.build_annotations(
            (("some_author", LONG_MESSAGE),), "example.com"
        )
        assert annotations == ["@some_author - Some message that is..."]

    def test_build_annotations_limitless(self):
        service = get_mock_service(
            DumbService, general_overrides={"annotation_length": None}
        )

        annotations = service.build_annotations(
            (("some_author", LONG_MESSAGE),), "example.com"
        )
        assert annotations == [f"@some_author - {LONG_MESSAGE}"]

    def test_build_annotations_without_author(self):
        service = get_mock_service(DumbService)

        annotations = service.build_annotations(
            ((None, "A note"), ("", "Unattributed comment"))
        )
        assert annotations == ["A note"]

    def test_api_incompatibility_error(self):
        with (
            unittest.mock.patch.object(
                DumbService, "API_VERSION", new=services.LATEST_API_VERSION + 1
            ),
            pytest.raises(ValueError, match="Incompatible Service"),
        ):
            get_mock_service(DumbService)

    def test_api_latest_version(self):
        basedir = pathlib.Path(__file__).parent.parent
        with open(basedir / "bugwarrior/docs/other-services/api.rst", "r") as f:
            header = f.readline().strip("\n")
            match = re.fullmatch(r"Python API v(?P<version>[0-9]+\.[0-9]+)", header)
            latest_documented = float(match.groupdict()["version"])

        assert latest_documented == services.LATEST_API_VERSION


class TestDefaultDescription:
    def test_description_default(self):
        service = make_service()

        task = service.get_task_for_record({"title": LONG_MESSAGE})
        assert (
            task.description.rendered == "(bw)Is# - Some message that is over 100 chara"
        )

    def test_description_limited(self):
        service = make_service(general_overrides={"description_length": "20"})

        task = service.get_task_for_record({"title": LONG_MESSAGE})
        assert task.description.rendered == "(bw)Is# - Some message that is"

    def test_description_limitless(self):
        service = make_service(general_overrides={"description_length": None})

        task = service.get_task_for_record({"title": LONG_MESSAGE})
        assert task.description.rendered == f"(bw)Is# - {LONG_MESSAGE}"

    def test_description_is_dumped_as_text(self):
        service = make_service()

        task = service.get_task_for_record({"title": "Fix it", "number": 7})
        assert task.to_task_data()["description"] == "(bw)Is#7 - Fix it"

    def test_description_needs_the_configuration(self):
        with pytest.raises(PydanticSerializationError, match="general configuration"):
            DumbTask(
                description=Description(title="Fix it"),
                udas=DumbUdas(url="https://example.com", type="issue"),
            ).to_task_data()

    def test_description_rejects_text(self):
        with pytest.raises(ValidationError):
            DumbTask(
                description="(bw)Is# - Fix it",
                udas=DumbUdas(url="https://example.com", type="issue"),
            )

    def test_get_tags_from_labels_normalization(self):
        service = make_service(config_overrides={"import_labels_as_tags": True})

        assert service.get_tags_from_labels({}, ["needs work"]) == ["needs_work"]
