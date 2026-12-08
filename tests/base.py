import contextlib
import typing
import unittest.mock

from pydantic import Field

from bugwarrior import config, services
from bugwarrior.annotations import Annotations
from bugwarrior.collect import get_service_instances
from bugwarrior.config import validation
from bugwarrior.config.load import format_config
from bugwarrior.description import Description
from bugwarrior.task import String, Task, Udas

from .services.base import get_mock_service


def text_description(text: str) -> Description:
    """Return a description that renders as the given text.

    A test which builds a task by hand uses it to skip the formatting, the way
    a description_template does.
    """
    description = Description()
    description._override = text
    return description


class DumbConfig(config.ServiceConfig):
    service: typing.Literal["test"] = "test"
    KEYRING_SERVICE = "test://"

    import_labels_as_tags: bool = False
    label_template: str = "{{label}}"


class DumbUdas(Udas):
    PREFIX = "dumb"
    UNIQUE_KEY = ("url",)

    url: String = Field(title="Dumb URL")
    type: String = Field(title="Dumb Type")


class DumbTask(Task):
    udas: DumbUdas


class DumbService(services.Service):
    API_VERSION = services.LATEST_API_VERSION
    TASK_SCHEMA = DumbTask
    CONFIG_SCHEMA = DumbConfig

    def issues(self):
        raise NotImplementedError

    def to_taskwarrior(self, record):
        udas_model = self.TASK_SCHEMA.get_udas_model()
        description = Description(
            title=record.get("title", ""),
            url=record.get("url", ""),
            number=record.get("number", ""),
        )
        return self.TASK_SCHEMA(
            description=description,
            project=record.get("project"),
            priority=self.config.default_priority,
            annotations=Annotations(
                comments=record.get("comments", []), url=record.get("url")
            ),
            tags=self.get_tags_from_labels(record, record.get("labels", [])),
            udas=udas_model.model_validate(
                {"url": record.get("url", ""), "type": record.get("type", "issue")}
            ),
        )


def make_service(general_overrides=None, config_overrides=None):
    return get_mock_service(
        DumbService, config_overrides, general_overrides=general_overrides
    )


#: Modules that import get_service by name and must be patched together so the
#: fake service resolves consistently across config loading, collection, and db.
_GET_SERVICE_MODULES = (
    "bugwarrior.config.schema",
    "bugwarrior.config.validation",
    "bugwarrior.config",
    "bugwarrior.db",
    "bugwarrior.collect",
)


@contextlib.contextmanager
def register_services(mapping=None):
    """
    Make fake services resolvable via get_service for the duration of a block.

    Patches get_service in every module that imports it so that orchestration
    code (config loading, collection, db) resolves the given name-to-class
    mapping instead of the real entry points. Defaults to mapping the "test"
    service to DumbService.
    """
    mapping = mapping or {"test": DumbService}

    def fake_get_service(name):
        try:
            return mapping[name]
        except KeyError:
            raise ValueError(
                f"Configured service '{name}' not found. "
                "Is it installed? Or misspelled?"
            )

    with contextlib.ExitStack() as stack:
        for module in _GET_SERVICE_MODULES:
            stack.enter_context(
                unittest.mock.patch(f"{module}.get_service", fake_get_service)
            )
        yield


def validate(config) -> validation.Config:
    formatted_config = format_config(config)
    return validation.validate_config(formatted_config, "general", "configpath")


def get_validated_service(config):
    return get_service_instances(validate(config))[0]
