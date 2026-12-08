"""
Description API
---------------
"""

from pydantic import BaseModel, ConfigDict


class Description(BaseModel):
    """The parts of a task description, which bugwarrior formats.

    A service builds one for each task. Bugwarrior then formats it with the
    general configuration in "TaskFormatter", so every service respects
    "description_length", "inline_links" and "shorten".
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
