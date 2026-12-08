from bugwarrior.config import schema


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


def to_taskwarrior(service, record):
    """Map a record with "to_taskwarrior", and give the task the config.

    Service.get_task_for_record gives the description and the annotations the
    general configuration that they need to render. A test of "to_taskwarrior"
    skips that method, so this helper does the same step.
    """
    task = service.to_taskwarrior(record)
    if task.description is not None:
        task.description._main_config = service.main_config
    task.annotations._main_config = service.main_config
    return task
