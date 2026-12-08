"""
Annotations API
---------------
"""

from pydantic import BaseModel, ConfigDict


class Annotations(BaseModel):
    """The comments of a task, which bugwarrior formats into annotations.

    A service builds one for each task. Bugwarrior then formats it with the
    general configuration in "TaskFormatter", so every service respects
    "annotation_links", "annotation_comments", "annotation_newlines" and
    "annotation_length".
    """

    model_config = ConfigDict(extra="forbid")

    #: (author, message) pairs from the service. An author of None marks a note
    #: that has no author. Bugwarrior writes that note without the
    #: "@author - " prefix.
    comments: list[tuple[str | None, str]] = []
    #: URL to the task on the service, written before the comments when
    #: "annotation_links" is set.
    url: str | None = None
