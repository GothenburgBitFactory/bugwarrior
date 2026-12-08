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

.. automodule:: bugwarrior.annotations
   :members:
   :exclude-members: __init__,model_config,serialize
   :member-order: bysource

.. automodule:: bugwarrior.description
   :members:
   :exclude-members: __init__,model_config,serialize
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
- A service declares each UDA as a field of a ``Udas`` subclass. The UDA type
  is derived from the field's annotation and its label from the field's title.
  ``Udas.UNIQUE_KEY`` names the UDA fields identifying a task.
- A date field accepts the service's raw string and parses it, adding UTC when
  the string carries no timezone.
- Added ``Service.TASK_SCHEMA``, naming the ``Task`` subclass a service maps to.
- Added ``Service.get_task_for_record(record)``, which maps a record to a
  ``Task``. Bugwarrior applies the user's templates to each task that
  ``Service.issues()`` yields. ``Service.issues()`` now yields
  those tasks rather than ``Issue`` objects.
- Removed the type parameter from ``Service``. Subclasses declare
  ``class MyService(Service)`` rather than ``class MyService(Service[MyIssue])``.
- Removed ``Service.get_keyring_service(config)``. Service configurations should
  define ``KEYRING_SERVICE`` instead.
- Added ``ServiceConfig.KEYRING_SERVICE`` as a format string for generating the
  keyring service identifier from service configuration fields.
- Added ``Service.render_tags_from_labels(record, labels)`` for rendering
  taskwarrior tags from service labels with ``label_template``.
- Removed the ``Issue`` class, ``Service.ISSUE_CLASS`` and
  ``Service.get_issue_for_record``. A service now maps each record itself in
  ``Service.to_taskwarrior(record)``, which returns a ``Task``. The helpers of
  ``Issue`` moved to ``Service``.
- ``Task.description`` is a ``bugwarrior.description.Description``, built from
  the title, url, number and kind of the task. Bugwarrior formats it with the
  general configuration. A ``Task`` does not accept a plain string. Removed
  ``Service.get_default_description`` and ``Service.build_default_description``.
- ``Task.annotations`` is a ``bugwarrior.annotations.Annotations``, built from
  (author, message) pairs and the url of the task. An author of ``None`` marks
  a note that has no author, which is written without the ``@author -``
  prefix. Bugwarrior formats the annotations with the general configuration.
  Removed ``Service.build_annotations``.
