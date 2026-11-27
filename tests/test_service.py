import abc
import pathlib
from pathlib import Path
import re
import unittest.mock

import pytest

from bugwarrior import services

from .base import DumbService, make_service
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
        check_architecture(
            services.Service,
            allowed_references={"to_taskwarrior": 2, "get_default_description": 2},
        )

    def test_build_annotations_default(self):
        service = get_mock_service(DumbService)

        annotations = services.build_annotations(
            service.main_config, (("some_author", LONG_MESSAGE),), "example.com"
        )
        assert annotations == [
            "@some_author - Some message that is over 100 characters. Thi..."
        ]

    def test_build_annotations_limited(self):
        service = get_mock_service(
            DumbService, general_overrides={"annotation_length": "20"}
        )

        annotations = services.build_annotations(
            service.main_config, (("some_author", LONG_MESSAGE),), "example.com"
        )
        assert annotations == ["@some_author - Some message that is..."]

    def test_build_annotations_limitless(self):
        service = get_mock_service(
            DumbService, general_overrides={"annotation_length": None}
        )

        annotations = services.build_annotations(
            service.main_config, (("some_author", LONG_MESSAGE),), "example.com"
        )
        assert annotations == [f"@some_author - {LONG_MESSAGE}"]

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
    def test_build_default_description_default(self):
        service = make_service()

        description = services.build_default_description(
            service.main_config, LONG_MESSAGE
        )
        assert description == "(bw)Is# - Some message that is over 100 chara"

    def test_build_default_description_limited(self):
        service = make_service(general_overrides={"description_length": "20"})

        description = services.build_default_description(
            service.main_config, LONG_MESSAGE
        )
        assert description == "(bw)Is# - Some message that is"

    def test_build_default_description_limitless(self):
        service = make_service(general_overrides={"description_length": None})

        description = services.build_default_description(
            service.main_config, LONG_MESSAGE
        )
        assert description == f"(bw)Is# - {LONG_MESSAGE}"

    def test_get_tags_from_labels_normalization(self):
        service = make_service(config_overrides={"import_labels_as_tags": True})

        assert service.get_tags_from_labels({}, ["needs work"]) == ["needs_work"]
