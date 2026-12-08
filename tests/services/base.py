from bugwarrior.config import schema
from bugwarrior.formatter import TaskFormatter


def get_mock_service(
    service_class, service_config=None, *, section="unspecified", general_overrides=None
):
    options = {
        "general": {"targets": [section]},
        section: {**(service_config or {}), "target": section},
    }
    if general_overrides:
        options["general"].update(general_overrides)

    validated_config = service_class.CONFIG_SCHEMA(**options[section])
    main_config = schema.MainSectionConfig(**options["general"])

    return service_class(validated_config, main_config)


def to_task_data(service, record):
    """Map a record with "to_taskwarrior", and return the formatted task data.

    Bugwarrior formats every task that a service yields with TaskFormatter. A
    test of "to_taskwarrior" does the same step, so it checks the data that
    bugwarrior writes to Taskwarrior.
    """
    return format_task(service, service.to_taskwarrior(record))


def format_task(service, task):
    """Return the data that bugwarrior writes to Taskwarrior for a task."""
    formatter = TaskFormatter(service.main_config, service.config)
    return formatter.format_task(task).to_task_data()
