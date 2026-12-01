Python API v2.0
===============

The interfaces documented here are considered stable. All other interfaces
should be considered private to bugwarrior and are subject to change without
warning, release notes, or semantic version bumping.

.. automodule:: bugwarrior.services
   :members:
   :exclude-members: __init__,model_config
   :member-order: bysource

.. automodule:: bugwarrior.task
   :members:
   :exclude-members: __init__,model_config,to_task_data,serialize,
                     get_udas_model,get_unique_key,unique_identifier,
                     validate_unique_key,coerce_datetime
   :member-order: bysource

.. automodule:: bugwarrior.config
   :members:
   :exclude-members: __init__,compute_templates,model_config
   :imported-members:
   :member-order: bysource

Changelog
---------

v2.0
~~~~

- Added the ``bugwarrior.task`` module, holding the ``Task`` and ``Udas`` models
  a service maps its records onto.
- Changed ``Issue.to_taskwarrior()`` to return a ``Task`` rather than a
  dictionary.
- Removed ``Issue.UDAS`` and ``Issue.UNIQUE_KEY``. A service now declares each
  UDA as a field of a ``Udas`` subclass, whose ``UNIQUE_KEY`` names the UDA
  fields identifying a task. The UDA type is derived from the field's
  annotation and its label from the field's title.
- Added ``Service.TASK_SCHEMA``, naming the ``Task`` subclass a service maps to.
- Added ``Service.get_task_for_record(record)``, which maps a record to a
  ``Task`` and applies the user's templates. ``Service.issues()`` now yields
  those tasks rather than ``Issue`` objects.
- Removed the type parameter from ``Service``. Subclasses declare
  ``class MyService(Service)`` rather than ``class MyService(Service[MyIssue])``.
- Removed ``Issue.parse_date(date)``. A date field accepts the service's raw
  string and parses it, adding UTC when the string carries no timezone.
- Removed ``Service.get_keyring_service(config)``. Service configurations should
  define ``KEYRING_SERVICE`` instead.
- Added ``ServiceConfig.KEYRING_SERVICE`` as a format string for generating the
  keyring service identifier from service configuration fields.
- Added ``Service.render_tags_from_labels(record, labels)`` for rendering
  taskwarrior tags from service labels with ``label_template``.
- Removed the ``Issue`` class, ``Service.ISSUE_CLASS`` and
  ``Service.get_issue_for_record``. A service now maps a record itself:
  ``to_taskwarrior`` and ``get_tags_from_labels`` moved from ``Issue`` to
  ``Service``. The methods
  which read the record now take it as their first argument.
- Removed the ``extra`` argument. A service which computes data that is not
  part of the record adds it to the record before calling
  ``get_task_for_record``.
- Moved ``build_default_description`` and ``build_annotations`` out of the
  service classes into module-level functions of ``bugwarrior.services``. Both
  take the general configuration as their first argument, so a service calls
  ``build_annotations(self.main_config, annotations, url)``.
- Removed ``Issue.get_default_description``. ``to_taskwarrior`` sets the
  ``description`` of the task itself, usually with ``build_default_description``.
- Moved ``Service.get_secret(key, login)`` to
  ``ServiceConfig.get_secret(key, login)``. A service calls
  ``self.config.get_secret("token")``.
- Removed ``Issue.PRIORITY_MAP`` and ``Issue.get_priority``. A service which
  maps priorities declares its own ``PRIORITY_MAP`` and looks the value up
  itself: ``self.PRIORITY_MAP.get(value, self.config.default_priority)``.
