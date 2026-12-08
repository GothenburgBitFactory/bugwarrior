"""
Annotations API
---------------
"""

from pydantic import BaseModel, ConfigDict, PrivateAttr, model_serializer

from bugwarrior.config.schema import MainSectionConfig
from bugwarrior.urls import get_processed_url


class Annotations(BaseModel):
    """The comments of a task, which bugwarrior formats into annotations.

    A service builds one in "to_taskwarrior". Bugwarrior then formats it with
    the general configuration, so every service respects "annotation_links",
    "annotation_comments", "annotation_newlines" and "annotation_length".
    """

    model_config = ConfigDict(extra="forbid")

    #: (author, message) pairs from the service. An author of None marks a note
    #: that has no author. Bugwarrior writes that note without the
    #: "@author - " prefix.
    comments: list[tuple[str | None, str]] = []
    #: URL to the task on the service, written before the comments when
    #: "annotation_links" is set.
    url: str | None = None

    # Set by Service.get_task_for_record, never by a service.
    _main_config: MainSectionConfig | None = PrivateAttr(default=None)

    @property
    def rendered(self) -> list[str]:
        """Return the annotations that bugwarrior writes to Taskwarrior."""
        config = self._main_config
        if config is None:
            raise RuntimeError(
                "Annotations need the general configuration before they are "
                "rendered. Service.get_task_for_record provides it."
            )
        final = []
        if self.url and config.annotation_links:
            final.append(get_processed_url(config, self.url))
        if config.annotation_comments:
            for author, message in self.comments:
                message = message.strip()
                # An empty author is a comment that the service could not
                # attribute, and bugwarrior has always left those out.
                if not message or author == "":
                    continue

                if not config.annotation_newlines:
                    message = message.replace("\n", "").replace("\r", "")

                length = config.annotation_length
                if length:
                    message = "{}{}".format(
                        message[:length], "..." if len(message) > length else ""
                    )
                final.append(message if author is None else f"@{author} - {message}")
        return final

    @model_serializer
    def serialize(self) -> list[str]:
        return self.rendered
