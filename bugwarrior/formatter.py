"""
Task formatter
--------------
"""

from typing import Any

from jinja2 import Template
from pydantic import ValidationError

from bugwarrior.annotations import Annotations
from bugwarrior.config.schema import MainSectionConfig, ServiceConfig
from bugwarrior.config.validation import raise_template_error
from bugwarrior.description import Description
from bugwarrior.task import FormattedTask, Task
from bugwarrior.urls import get_processed_url


class TaskFormatter:
    """Turn the tasks of one service into the data written to Taskwarrior.

    A service builds plain tasks and never sees this class. Bugwarrior formats
    every task that the service yields with the general configuration and the
    templates of the service, so each service respects them the same way.
    """

    def __init__(
        self, main_config: MainSectionConfig, service_config: ServiceConfig
    ) -> None:
        self.main_config = main_config
        self.service_config = service_config

    def description(self, description: Description) -> str:
        """Return the text of a description, as written to Taskwarrior."""
        config = self.main_config
        url = get_processed_url(config, description.url) if config.inline_links else ""
        length = config.description_length
        title = description.title
        return "(bw){}#{} - {}{}{}".format(
            description.kind,
            description.number,
            title[:length] if length else title,
            " .. " if url else "",
            url,
        )

    def annotations(self, annotations: Annotations) -> list[str]:
        """Return the annotations of a task, as written to Taskwarrior."""
        config = self.main_config
        final = []
        if annotations.url and config.annotation_links:
            final.append(get_processed_url(config, annotations.url))
        if config.annotation_comments:
            for author, message in annotations.comments:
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

    def format_task(self, task: Task) -> FormattedTask:
        """Return the task as written to Taskwarrior, with the user's templates.

        A field template replaces what the service mapped, and added tags are
        appended. A template can use the formatted fields of the task. The task
        itself is left unchanged.
        """
        fields: dict[str, Any] = {
            name: getattr(task, name)
            for name in task.model_fields_set
            if name not in ("description", "annotations", "udas")
        }
        if task.description is not None:
            fields["description"] = self.description(task.description)
        if "annotations" in task.model_fields_set:
            fields["annotations"] = self.annotations(task.annotations)
        formatted = FormattedTask(udas=task.udas.model_copy(), **fields)

        context = {
            **formatted.to_task_data(),
            # to_task_data leaves out the fields the service never set, so a
            # service which assigns no tags emits no "tags". Add the list back,
            # so that every template can use "tags".
            "tags": formatted.tags,
        }
        for field, template in self.service_config.templates.items():
            value = Template(template).render(context)
            try:
                setattr(formatted, field, value)
            except ValidationError as e:
                raise_template_error(
                    self.service_config.target, field, template, value, e
                )

        added_tags = [
            tag
            for tag_template in self.service_config.add_tags
            if (tag := Template(tag_template).render(context))
        ]
        # Assign so that to_task_data includes the configured tags.
        formatted.tags = [*formatted.tags, *added_tags]
        return formatted
