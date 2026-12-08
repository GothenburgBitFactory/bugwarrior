"""
Description API
---------------
"""

from pydantic import BaseModel, ConfigDict, PrivateAttr, model_serializer

from bugwarrior.config.schema import MainSectionConfig
from bugwarrior.urls import get_processed_url


class Description(BaseModel):
    """The parts of a task description, which bugwarrior formats.

    A service builds one in "to_taskwarrior". Bugwarrior then formats it with
    the general configuration, so every service respects "description_length",
    "inline_links" and "shorten".
    """

    model_config = ConfigDict(extra="forbid")

    #: Short description of the task.
    title: str = ""
    #: URL to the task on the service.
    url: str = ""
    #: Number associated with the task on the service.
    number: str | int = ""
    #: Short label for the type of task, written before the number, such as
    #: "Is" for an issue, "PR" for a pull request, or "" for a plain task.
    kind: str = "Is"

    # Set by Service.get_task_for_record, never by a service.
    _main_config: MainSectionConfig | None = PrivateAttr(default=None)
    # Set when the user's description_template replaces the description.
    _override: str | None = PrivateAttr(default=None)

    @property
    def rendered(self) -> str:
        """Return the description that bugwarrior writes to Taskwarrior."""
        if self._override is not None:
            return self._override
        config = self._main_config
        if config is None:
            raise RuntimeError(
                "A Description needs the general configuration before it is "
                "rendered. Service.get_task_for_record provides it."
            )
        url = get_processed_url(config, self.url) if config.inline_links else ""
        length = config.description_length
        return "(bw){}#{} - {}{}{}".format(
            self.kind,
            self.number,
            self.title[:length] if length else self.title,
            " .. " if url else "",
            url,
        )

    @model_serializer
    def serialize(self) -> str:
        return self.rendered
