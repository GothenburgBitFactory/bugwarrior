Taskade
=======

You can import tasks from `Taskade <https://www.taskade.com/>`_ projects using
the ``taskade`` service name.

Example Service
---------------

Here's an example of a Taskade target:

.. config::

    [my_issue_tracker]
    service = taskade
    taskade.token = tskdp_mytoken
    taskade.project_ids = 1a2b3c4d5e6f7g8h,9i0j1k2l3m4n5o6p

The above example is the minimum required to import tasks from Taskade.
You can also feel free to use any of the configuration options described in
:ref:`common_configuration_options` or described in `Service Features`_ below.

The ``token`` is a personal access token. You can create one in Taskade under
Settings > API.

The ``project_ids`` are the projects to import tasks from. The ID of a project
is the last part of its URL: ``https://www.taskade.com/d/<project id>``.

Service Features
----------------

Each open task of the listed projects is imported, subtasks included. Completed
tasks are not imported. The Taskwarrior ``project`` is the name of the Taskade
project.

The ``only_if_assigned`` and ``also_unassigned`` options are not supported.

Provided UDA Fields
-------------------

.. udas:: bugwarrior.services.taskade.TaskadeUdas
