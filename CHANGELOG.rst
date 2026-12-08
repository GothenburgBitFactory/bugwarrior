Unreleased
----------

Highlights
==========
- Deprecation of the --interactive flag. All invocations are now interactive. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1204)
- Service API 2.0. Services implementing the 1.0 API no longer work. See https://bugwarrior.readthedocs.io/en/stable/other-services/api.html#changelog. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1209, https://github.com/GothenburgBitFactory/bugwarrior/pull/1226, https://github.com/GothenburgBitFactory/bugwarrior/pull/1236)
- A field template which cannot produce a valid value for its field now reports a configuration error naming the template and the field, instead of writing the rendered string to the record. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1226)
- Field templates can no longer read the data that a service computed outside of the task, such as ``{{ type }}`` or ``{{ namespace }}`` on GitHub and GitLab. Templates can read the task fields and the UDAs, as documented. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1236/)

Dependency Updates
==================
- Replaced lockfile with filelock. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1217)
- Drop python-3.10 support. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1220)
- Drop tomli. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1220)

Service-Specific Changes
========================
- linear: Support for pagination if there are more than 50 issues and mapping of entry, priority, and due fields. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1196, https://github.com/GothenburgBitFactory/bugwarrior/pull/1198, https://github.com/GothenburgBitFactory/bugwarrior/pull/1200)
- azuredevops: A work item with no priority now leaves ``adopriority`` empty. It was previously filled from ``default_priority``, which wrote "M" or "H" into a UDA declared numeric. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1226)
- bugzilla: ``bugzillaneedinfo`` and ``bugzillaassignedon`` are now always written to the record. They were previously left out when empty, so a date written on an earlier run stayed there after the flag was gone. It is now cleared. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1226)
- jira: ``jiracreatedts`` is no longer declared. It has never been populated. The creation timestamp goes to the ``entry`` core attribute. To record it in a UDA, use ``extra_fields = jiracreatedts:created`` and declare the UDA in Taskwarrior as you would for any other extra field. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1226)
- logseq: Annotations now follow the ``annotation_comments``, ``annotation_length``, ``annotation_newlines`` and ``annotation_links`` options, like the other services. Empty lines are no longer written as annotations. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1236/)
- logseq: ``logseqdone`` is no longer declared. It has never been populated. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1226)
- redmine: spent and estimated hours are converted to a duration directly, instead of running ``task calc`` once per issue. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1226)

Bug Fixes
=========
- trello: Fixed annotations leaking between cards in the same list. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1226)

2.1.0
-----

Big thanks to new contributor Laurent Tramoy who set the agenda and implemented the most substantial improvements for this release!

Dependency Updates
==================

- Support python-3.14 by migrating our pydantic models from v1 to v2 api. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1155)
- Drop importlib-metadata. This was actually an undeclared dependency in 2.0.0 so this fixes a packaging bug. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1177)
- Drop pytz. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1164)
- Drop tomli for all but python-3.10 (https://github.com/GothenburgBitFactory/bugwarrior/pull/1157)

Bug Fixes
=========

- Fix --flavor feature. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1172)
- jira: Fix non-cloud services, which were broken in 2.0.0. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1171)
- todoist: Removed typing_extensions import, which was not in project dependencies. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1155)

New Services
============
- Added ClickUp Service. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1161)

2.0.0
-----

Bugwarrior has a new home! The bugwarrior repository has been graciously transferred by @ralphbean, the original author, to the @GothenburgBitFactory organization which also maintains Taskwarrior.

*NOTE: In addition to these changes there are a number of new validation warnings and errors that should be minded when upgrading.*

New and Removed Services
========================

- Added Azure Devops service. (https://github.com/ralphbean/bugwarrior/pull/808)
- Added Git-Bug service. (https://github.com/ralphbean/bugwarrior/pull/934)
- Added Kanboard service. (https://github.com/ralphbean/bugwarrior/pull/794)
- Added Linear service. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1106)
- Added Logseq service. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1052)
- Added Nextcloud Deck service. (https://github.com/ralphbean/bugwarrior/pull/954)
- Added Todoist service. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1101)
- Removed Megaplan service. (https://github.com/ralphbean/bugwarrior/pull/844)
- Removed ActiveCollab, ActiveCollab2, Teamlab, and VersionOne services. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1102)

Major Changes
=============

- Top-level bugwarrior command. (https://github.com/ralphbean/bugwarrior/pull/882)
- Enhanced configuration validation. (https://github.com/ralphbean/bugwarrior/pull/849)
- TOML configuration. (https://github.com/ralphbean/bugwarrior/issues/873)
- Survive service failure. (https://github.com/ralphbean/bugwarrior/pull/825)
- Stable service API. (Third party service support.) (many PR's over the course of years)

Minor Changes
=============

- configuration: Disable interpolation. (https://github.com/GothenburgBitFactory/bugwarrior/pull/1140)
- configuration: Add per-service static_fields option. (https://github.com/GothenburgBitFactory/bugwarrior/pull/908)
- notifications: Add applescript backend. (https://github.com/ralphbean/bugwarrior/pull/948)

Service-Specific Changes
========================

- bitbucket: Remove basic auth and update oauth2 workflow. (https://github.com/ralphbean/bugwarrior/pull/888)
- github: Pull issues by URL. *experimental* (https://github.com/ralphbean/bugwarrior/pull/898)
- gitlab: Merge requests and todo's will respect default_priority setting rather than being set to 'H'. (https://github.com/ralphbean/bugwarrior/pull/816)
- gitlab: Added distinct default priorities for issues, merge requests, and todo's. (https://github.com/ralphbean/bugwarrior/pull/816)
- gitlab: Query support. (https://github.com/ralphbean/bugwarrior/pull/876)
- gitlab: Exclude archived projects by default. (https://github.com/ralphbean/bugwarrior/pull/938)
- jira: Personal Access Token (PAT) authentication support. (https://github.com/ralphbean/bugwarrior/pull/853)
- redmine: Query support. (https://github.com/ralphbean/bugwarrior/pull/886)
- youtrack: Replace password with token. (https://github.com/ralphbean/bugwarrior/pull/982)

1.7.0
-----

Pull Requests

- (@jspricke)       #610, Ignore closed sprints for due date
  https://github.com/ralphbean/bugwarrior/pull/610
- (@ssbarnea)       #618, Fix tests on py27 due to configparser
  https://github.com/ralphbean/bugwarrior/pull/618
- (@pawamoy)        #621, Complete tasks with end value, add state and closed UDAs to GitHub
  https://github.com/ralphbean/bugwarrior/pull/621
- (@jspricke)       #630, Add Debian BTS to the Readme
  https://github.com/ralphbean/bugwarrior/pull/630
- (@mattcen)        #629, Add support for Trello due dates
  https://github.com/ralphbean/bugwarrior/pull/629
- (@Fongshway)      #633, [JIRA] Add status and issue type UDAs
  https://github.com/ralphbean/bugwarrior/pull/633
- (@ssbarnea)       #497, Unpin futures to avoid dependency conflicts
  https://github.com/ralphbean/bugwarrior/pull/497
- (@gustavoheinz)   #646, Fix config exceptions
  https://github.com/ralphbean/bugwarrior/pull/646
- (@mathiashls)     #648, optionally set bug to "started" when assigned
  https://github.com/ralphbean/bugwarrior/pull/648
- (@ralphbean)      #647, Update python3 versions.
  https://github.com/ralphbean/bugwarrior/pull/647
- (@danihodovic)    #642, Add the ability to exclude Github pull-requests
  https://github.com/ralphbean/bugwarrior/pull/642
- (@gustavoheinz)   #649, Update gitlab project requests
  https://github.com/ralphbean/bugwarrior/pull/649
- (@mathiashls)     #650, Reduce redundant code in services/gitlab.py
  https://github.com/ralphbean/bugwarrior/pull/650
- (@ralphbean)      #651, Use explicit due date from jira, if set.
  https://github.com/ralphbean/bugwarrior/pull/651
- (@stashlukj)      #645, jira: split priority.name for lookup
  https://github.com/ralphbean/bugwarrior/pull/645
- (@cure)           #657, Do not abort with ValueError when default_permission is blank
  https://github.com/ralphbean/bugwarrior/pull/657
- (@ralphbean)      #653, GitHub: Only query for user repos if an include_repos list is not specified
  https://github.com/ralphbean/bugwarrior/pull/653
- (@ralphbean)      #654, De-duplicate issues before first write to taskwarrior.
  https://github.com/ralphbean/bugwarrior/pull/654

Commits

- 18b6e5232 Unpin futures to avoid dependency conflicts
  https://github.com/ralphbean/bugwarrior/commit/18b6e5232
- b512100d5 Fix UDA fields table in gmail
  https://github.com/ralphbean/bugwarrior/commit/b512100d5
- b949cbb01 Ignore closed sprints for due date
  https://github.com/ralphbean/bugwarrior/commit/b949cbb01
- 5f9fc143d Support Phabricator installations without Maniphest installed
  https://github.com/ralphbean/bugwarrior/commit/5f9fc143d
- eea91cabf Remove unused `projects` dictionary
  https://github.com/ralphbean/bugwarrior/commit/eea91cabf
- dc614824a Make include_repos work the way the documentation suggests (#605)
  https://github.com/ralphbean/bugwarrior/commit/dc614824a
- 3e28b11f7 Fix tests on py27 due to configparser
  https://github.com/ralphbean/bugwarrior/commit/3e28b11f7
- 41ee8405a Add state and closedon UDAs to GitHub service
  https://github.com/ralphbean/bugwarrior/commit/41ee8405a
- b8a2e9a47 Mark new and updated tasks as completed if end date
  https://github.com/ralphbean/bugwarrior/commit/b8a2e9a47
- e9ab77786 Update tests for new GitHub closedon and state UDAs
  https://github.com/ralphbean/bugwarrior/commit/e9ab77786
- 4c5cedf94 Make tests coherent
  https://github.com/ralphbean/bugwarrior/commit/4c5cedf94
- efce86574 Add UDAs in documentation
  https://github.com/ralphbean/bugwarrior/commit/efce86574
- 9297ba717 Add test to expose sprint parsing bug
  https://github.com/ralphbean/bugwarrior/commit/9297ba717
- 1471b7f45 Fix for jira sprint parsing bug
  https://github.com/ralphbean/bugwarrior/commit/1471b7f45
- 4a3805373 Handle paths absolutes or with envvars for logging
  https://github.com/ralphbean/bugwarrior/commit/4a3805373
- 30e0fb2f9 Log exceptions during command execution with their backtrace
  https://github.com/ralphbean/bugwarrior/commit/30e0fb2f9
- abaa17936 Add support for Trello due dates
  https://github.com/ralphbean/bugwarrior/commit/abaa17936
- 5a2c6810d fix tests
  https://github.com/ralphbean/bugwarrior/commit/5a2c6810d
- 641842ef5 Add Debian BTS to the Readme
  https://github.com/ralphbean/bugwarrior/commit/641842ef5
- 726afa652 [JIRA] Add status and issue type UDAs
  https://github.com/ralphbean/bugwarrior/commit/726afa652
- 779bf8dd8 Add the ability to exclude Github pull-requests
  https://github.com/ralphbean/bugwarrior/commit/779bf8dd8
- 28879506b jira: split priority.name for lookup
  https://github.com/ralphbean/bugwarrior/commit/28879506b
- bf468543d Check if taskrc file exists before trying to load config
  https://github.com/ralphbean/bugwarrior/commit/bf468543d
- 05c5e2eb2 Raise proper exception when trying to handle data_path on config
  https://github.com/ralphbean/bugwarrior/commit/05c5e2eb2
- 52bdd8ae2 optionally set bug to "started" when assigned
  https://github.com/ralphbean/bugwarrior/commit/52bdd8ae2
- ccc371e15 code simplification based on PR feedback
  https://github.com/ralphbean/bugwarrior/commit/ccc371e15
- 0c139f34c gitlab: make the gitlabnumber UDA a string (fixes #552)
  https://github.com/ralphbean/bugwarrior/commit/0c139f34c
- 7a0b2959c Fix tests and docs for #557.
  https://github.com/ralphbean/bugwarrior/commit/7a0b2959c
- ce4beba12 Update python3 versions.
  https://github.com/ralphbean/bugwarrior/commit/ce4beba12
- 94a724b8a Update gitlab service to correct project request
  https://github.com/ralphbean/bugwarrior/commit/94a724b8a
- 4dccbed38 Fix when request single project for include_repos
  https://github.com/ralphbean/bugwarrior/commit/4dccbed38
- 6fc90d8cf Gitlab request projects in simple mode
  https://github.com/ralphbean/bugwarrior/commit/6fc90d8cf
- ec2024150 Fix default_priority option
  https://github.com/ralphbean/bugwarrior/commit/ec2024150
- 58c3b4edb Revert "Make pull requests a top priority."
  https://github.com/ralphbean/bugwarrior/commit/58c3b4edb
- ba93fabdd Don't hardcode priority for trello cards
  https://github.com/ralphbean/bugwarrior/commit/ba93fabdd
- 5af3b30a1 Set default priority in trello test.
  https://github.com/ralphbean/bugwarrior/commit/5af3b30a1
- 8fdb37826 Gitlab config membership filter
  https://github.com/ralphbean/bugwarrior/commit/8fdb37826
- d3d4e59e6 Gitlab config owner filter
  https://github.com/ralphbean/bugwarrior/commit/d3d4e59e6
- c01b977bf Fix gitlab test
  https://github.com/ralphbean/bugwarrior/commit/c01b977bf
- ec1128c41 Support ignoring some fields in Phabricator
  https://github.com/ralphbean/bugwarrior/commit/ec1128c41
- 64f0c2880 Merge branch 'ignore_stuff' into develop
  https://github.com/ralphbean/bugwarrior/commit/64f0c2880
- ffe11e743 Add a log message to help debug keyring password errors
  https://github.com/ralphbean/bugwarrior/commit/ffe11e743
- 0465f09ec services/gitlab.py: Refactor redundant code to _get_issue_objs()
  https://github.com/ralphbean/bugwarrior/commit/0465f09ec
- 92d60802f JIRA: Use explicit due date, if set.
  https://github.com/ralphbean/bugwarrior/commit/92d60802f
- 6397b2bb8 Refactor logic to return None if no valid sprint found.
  https://github.com/ralphbean/bugwarrior/commit/6397b2bb8
- 9f340b128 Redmine description is optional.
  https://github.com/ralphbean/bugwarrior/commit/9f340b128
- f69bbed8a Make newline stripping in annotations configurable.
  https://github.com/ralphbean/bugwarrior/commit/f69bbed8a
- 41664dc0f GitHub: Only query for user repos if an include_repos list is not specified.
  https://github.com/ralphbean/bugwarrior/commit/41664dc0f
- e322d4e42 An initial flake8 config.
  https://github.com/ralphbean/bugwarrior/commit/e322d4e42
- 7aad5253d PEP8: youtrack service.
  https://github.com/ralphbean/bugwarrior/commit/7aad5253d
- ca3d416c0 PEP8: jira cleanup.
  https://github.com/ralphbean/bugwarrior/commit/ca3d416c0
- 8a56c4b14 PEP8: taiga cleanup.
  https://github.com/ralphbean/bugwarrior/commit/8a56c4b14
- e874eece7 Adding initial teamworks projects support
  https://github.com/ralphbean/bugwarrior/commit/e874eece7
- 8118d8dcf Correcting name, adding dates, adding priority
  https://github.com/ralphbean/bugwarrior/commit/8118d8dcf
- 026be2439 Removing start, adding tests
  https://github.com/ralphbean/bugwarrior/commit/026be2439
- 2a88cb0fa Fixing project id, adding docs
  https://github.com/ralphbean/bugwarrior/commit/2a88cb0fa
- 244208db8 Doc edits, fixing return value
  https://github.com/ralphbean/bugwarrior/commit/244208db8
- 7fba706a4 Do not abort with ValueError when default_permission is blank
  https://github.com/ralphbean/bugwarrior/commit/7fba706a4
- ff3352785 Move this up a bit.
  https://github.com/ralphbean/bugwarrior/commit/ff3352785
- 28e6b178c Apply mock during instantiation.
  https://github.com/ralphbean/bugwarrior/commit/28e6b178c
- 12f214656 De-duplicate issues before first write to taskwarrior.
  https://github.com/ralphbean/bugwarrior/commit/12f214656

1.6.0
-----

Pull Requests

- #536, Merge pull request #536 from mikem23/bugzilla-flags
  https://github.com/ralphbean/bugwarrior/pull/536
- #582, Merge pull request #582 from westurner/patch-1
  https://github.com/ralphbean/bugwarrior/pull/582
- #585, Merge pull request #585 from chikei/gitlabv4
  https://github.com/ralphbean/bugwarrior/pull/585

Commits

- b41f814af Pagure API now requires a parameter.
  https://github.com/ralphbean/bugwarrior/commit/b41f814af
- 41280d6eb Add path attribute to BugwarriorData class so services can store data files.
  https://github.com/ralphbean/bugwarrior/commit/41280d6eb
- 8b987734b GMail service for bugwarrior
  https://github.com/ralphbean/bugwarrior/commit/8b987734b
- f914c1358 Add documentation for gmail service.
  https://github.com/ralphbean/bugwarrior/commit/f914c1358
- ddc60f6ee Wrap gmail authentication in a multiprocessing Lock.
  https://github.com/ralphbean/bugwarrior/commit/ddc60f6ee
- 51eaa4049 Gmail oauth flow shouldn't attempt to parse the command line.
  https://github.com/ralphbean/bugwarrior/commit/51eaa4049
- 9c5cf1025 github: prefix project name with org name
  https://github.com/ralphbean/bugwarrior/commit/9c5cf1025
- f91afba4b github: fix involves: query
  https://github.com/ralphbean/bugwarrior/commit/f91afba4b
- 39762c669 Update docs for common service configuration options
  https://github.com/ralphbean/bugwarrior/commit/39762c669
- 510e454ad Validate all common service configuration options
  https://github.com/ralphbean/bugwarrior/commit/510e454ad
- 3642b02bf services/__init__: Refactor handling of defaults (#493)
  https://github.com/ralphbean/bugwarrior/commit/3642b02bf
- 7b935b8d9 Use aslist everywhere when parsing list config options.
  https://github.com/ralphbean/bugwarrior/commit/7b935b8d9
- b2f7463a9 Update test for db handling of multiple static fields.
  https://github.com/ralphbean/bugwarrior/commit/b2f7463a9
- 89d6deddc Also include tasks for taiga (#499)
  https://github.com/ralphbean/bugwarrior/commit/89d6deddc
- 1d5b2af43 Globally exclude __pycache__ and py[co] from sdist
  https://github.com/ralphbean/bugwarrior/commit/1d5b2af43
- 992d35804 Update tests to support responses-0.6.
  https://github.com/ralphbean/bugwarrior/commit/992d35804
- c1f7fc57b add fallback way for annotation on gerrit service
  https://github.com/ralphbean/bugwarrior/commit/c1f7fc57b
- 65a957a30 adds namespace to gitlab uda
  https://github.com/ralphbean/bugwarrior/commit/65a957a30
- c5ed53be6 gitlab: filter repositories by regex
  https://github.com/ralphbean/bugwarrior/commit/c5ed53be6
- 05eb98ab7 doc: rework section Common Service Configuration Options
  https://github.com/ralphbean/bugwarrior/commit/05eb98ab7
- be408d291 Add python3.6 to the test matrix.
  https://github.com/ralphbean/bugwarrior/commit/be408d291
- fca71c87f Modify drop static field logic to prevent KeyError
  https://github.com/ralphbean/bugwarrior/commit/fca71c87f
- 370cad3ce Prepend Bitbucket project name to Taskwarrior project
  https://github.com/ralphbean/bugwarrior/commit/370cad3ce
- f84187139 Prepend Gitlab namespace path to Taskwarrior project
  https://github.com/ralphbean/bugwarrior/commit/f84187139
- 6c8788360 TypeError: not enough arguments for format string
  https://github.com/ralphbean/bugwarrior/commit/6c8788360
- 38e175a5f Remove dbus-python from keyring dependencies.
  https://github.com/ralphbean/bugwarrior/commit/38e175a5f
- 614f021f5 Work around bugzilla flags issue
  https://github.com/ralphbean/bugwarrior/commit/614f021f5
- c87044c1f Use comma instead of space separated list for [service].add_tags in example configuration
  https://github.com/ralphbean/bugwarrior/commit/c87044c1f
- 8ac1927c5 Update installation docs.
  https://github.com/ralphbean/bugwarrior/commit/8ac1927c5
- 55ab7ea31 Use get_password to evaluate API key
  https://github.com/ralphbean/bugwarrior/commit/55ab7ea31
- afa28123a Preserve existing environment variables when calling task
  https://github.com/ralphbean/bugwarrior/commit/afa28123a
- dc30b38db config.py/get_data_path: Copy our environment before changing
  https://github.com/ralphbean/bugwarrior/commit/dc30b38db
- 1fbdc7c62 config.py: Don't try to remove empty TASKDATA env variables
  https://github.com/ralphbean/bugwarrior/commit/1fbdc7c62
- fe5da905b test_config.py: Test TASKDATA is not set, rather than setting it empty
  https://github.com/ralphbean/bugwarrior/commit/fe5da905b
- 7fda40572 Phabricator: mention Maniphest, how to create .arcrc
  https://github.com/ralphbean/bugwarrior/commit/7fda40572
- bfbcc3a36 Store GMail labels in a new gmaillabels UDA (#555)
  https://github.com/ralphbean/bugwarrior/commit/bfbcc3a36
- 0724da884 Gitlab Weight UDA
  https://github.com/ralphbean/bugwarrior/commit/0724da884
- a132cbf9f Convert Jira time to UTC and strip microseconds (Closes: #450)
  https://github.com/ralphbean/bugwarrior/commit/a132cbf9f
- 8403cb817 Add support for annotation_links in Debian BTS
  https://github.com/ralphbean/bugwarrior/commit/8403cb817
- 6d04fc2cf Add phabricator.host option to enable multiple instances
  https://github.com/ralphbean/bugwarrior/commit/6d04fc2cf
- f49fbf63d Phabricator: Fix maniphest.query parameter projectPHIDs
  https://github.com/ralphbean/bugwarrior/commit/f49fbf63d
- 903f782a1 Phabricator: Fix "local variable 'issue' referenced before assignment" for diffs
  https://github.com/ralphbean/bugwarrior/commit/903f782a1
- a06d3712a Phabricator: Catch KeyErrors when fetching issues and diffs
  https://github.com/ralphbean/bugwarrior/commit/a06d3712a
- eddc690bb Phabricator: Fix comparing with projects/repositories
  https://github.com/ralphbean/bugwarrior/commit/eddc690bb
- 58da68f60 Phabricator: Use priorities of issues
  https://github.com/ralphbean/bugwarrior/commit/58da68f60
- 776a917e8 JiraIssue: set issue due to sprint endDate (#549)
  https://github.com/ralphbean/bugwarrior/commit/776a917e8
- 9dad3c180 Remove unnecessary conditional (#572)
  https://github.com/ralphbean/bugwarrior/commit/9dad3c180
- 2ff724d10 [phabricator] Connect to phabricator without Differential (#576)
  https://github.com/ralphbean/bugwarrior/commit/2ff724d10
- ee5c46f88 DOC: services/gmail.rst: Add newlines after .. code:
  https://github.com/ralphbean/bugwarrior/commit/ee5c46f88
- 4b02f4a62 gitlab: migrate to APIv4
  https://github.com/ralphbean/bugwarrior/commit/4b02f4a62
- 37269a2e9 gitlab WIP status is True or False. Use asbool to convert from string to numeric
  https://github.com/ralphbean/bugwarrior/commit/37269a2e9
- e831d80c3 added testcase for wip flip
  https://github.com/ralphbean/bugwarrior/commit/e831d80c3
- 3a6de6f9c Moved data definition to setUp method
  https://github.com/ralphbean/bugwarrior/commit/3a6de6f9c
- 2664b5669 redmine: add fetch_ssl configuration option
  https://github.com/ralphbean/bugwarrior/commit/2664b5669
- e8c15289c gitlab: uses created at date as entry date
  https://github.com/ralphbean/bugwarrior/commit/e8c15289c
- 104325271 github: uses created at date as entry date
  https://github.com/ralphbean/bugwarrior/commit/104325271
- d48f735ce gitlab: fetch annotations only if necessary
  https://github.com/ralphbean/bugwarrior/commit/d48f735ce
- 1bc853026 gitlab: uses due date as taskwarrior due date
  https://github.com/ralphbean/bugwarrior/commit/1bc853026
- 7df339e67 build list for multiple taiga tags (#594)
  https://github.com/ralphbean/bugwarrior/commit/7df339e67
- c9abd1a2d gitlab: fixes tests
  https://github.com/ralphbean/bugwarrior/commit/c9abd1a2d
- cc1cb7a33 github: adds namespace uda (#587)
  https://github.com/ralphbean/bugwarrior/commit/cc1cb7a33
- da9221ea6 set allow_no_value=True so that it doesn't break on Python 3.7
  https://github.com/ralphbean/bugwarrior/commit/da9221ea6

1.5.1
-----

Resolve merge inconsistency with master branch.

1.5.0
-----

Pull Requests

-                   #292, Merge pull request #292 from ryneeverett/debug-flag
  https://github.com/ralphbean/bugwarrior/pull/292
-                   #293, Merge pull request #293 from ryneeverett/purge-unittest2
  https://github.com/ralphbean/bugwarrior/pull/293
-                   #298, Merge pull request #298 from ryneeverett/redmine-auth
  https://github.com/ralphbean/bugwarrior/pull/298
-                   #299, Merge pull request #299 from ryneeverett/purge-urllib2
  https://github.com/ralphbean/bugwarrior/pull/299
-                   #301, Merge pull request #301 from ralphbean/feature/taiga
  https://github.com/ralphbean/bugwarrior/pull/301
-                   #300, Merge pull request #300 from ryneeverett/service-client-base
  https://github.com/ralphbean/bugwarrior/pull/300
-                   #302, Merge pull request #302 from ryneeverett/cleanup-include
  https://github.com/ralphbean/bugwarrior/pull/302
-                   #303, Merge pull request #303 from ryansb/performance/fetch-comments
  https://github.com/ralphbean/bugwarrior/pull/303
-                   #306, Merge pull request #306 from ralphbean/feature/bugfixes
  https://github.com/ralphbean/bugwarrior/pull/306
-                   #305, Merge pull request #305 from ralphbean/feature/gerrit
  https://github.com/ralphbean/bugwarrior/pull/305
-                   #307, Merge pull request #307 from ralphbean/feature/include-bugfixes
  https://github.com/ralphbean/bugwarrior/pull/307
-                   #294, Merge pull request #294 from ryneeverett/responses-tests
  https://github.com/ralphbean/bugwarrior/pull/294
-                   #308, Merge pull request #308 from ryneeverett/simplify_json_response
  https://github.com/ralphbean/bugwarrior/pull/308
-                   #309, Merge pull request #309 from ryneeverett/refactor-gihubutils-serviceclient
  https://github.com/ralphbean/bugwarrior/pull/309
-                   #312, Merge pull request #312 from ryneeverett/docs-contributing-pull-request
  https://github.com/ralphbean/bugwarrior/pull/312
-                   #313, Merge pull request #313 from gdetrez/bitbucket-fixes
  https://github.com/ralphbean/bugwarrior/pull/313
-                   #318, Merge pull request #318 from gdetrez/typo
  https://github.com/ralphbean/bugwarrior/pull/318
-                   #317, Merge pull request #317 from ryneeverett/more-contributing-docs
  https://github.com/ralphbean/bugwarrior/pull/317
-                   #316, Merge pull request #316 from ryneeverett/bitbucket-refactor
  https://github.com/ralphbean/bugwarrior/pull/316
-                   #321, Merge pull request #321 from ryneeverett/readthedocs.io
  https://github.com/ralphbean/bugwarrior/pull/321
-                   #320, Merge pull request #320 from gdetrez/issue314
  https://github.com/ralphbean/bugwarrior/pull/320
-                   #322, Merge pull request #322 from relrod/patch-1
  https://github.com/ralphbean/bugwarrior/pull/322
-                   #324, Merge pull request #324 from ryneeverett/fix-github-private-repos
  https://github.com/ralphbean/bugwarrior/pull/324
-                   #325, Merge pull request #325 from joshainglis/improve-jira-integration
  https://github.com/ralphbean/bugwarrior/pull/325
-                   #328, Merge pull request #328 from jwilk/spelling
  https://github.com/ralphbean/bugwarrior/pull/328
-                   #329, Merge pull request #329 from jwilk/missing-import
  https://github.com/ralphbean/bugwarrior/pull/329
-                   #332, Merge pull request #332 from ralphbean/feature/http-sessions
  https://github.com/ralphbean/bugwarrior/pull/332
-                   #331, Merge pull request #331 from ralphbean/feature/kill-twiggy
  https://github.com/ralphbean/bugwarrior/pull/331
-                   #337, Merge pull request #337 from ralphbean/feature/fix-die
  https://github.com/ralphbean/bugwarrior/pull/337
-                   #338, Merge pull request #338 from irl/feature/trac/store-component
  https://github.com/ralphbean/bugwarrior/pull/338
-                   #340, Merge pull request #340 from irl/feature/trac/store-component
  https://github.com/ralphbean/bugwarrior/pull/340
-                   #341, Merge pull request #341 from irl/feature/trac/store-component
  https://github.com/ralphbean/bugwarrior/pull/341
-                   #346, Merge pull request #346 from ralphbean/feature/user-agent
  https://github.com/ralphbean/bugwarrior/pull/346
-                   #344, Merge pull request #344 from ralphbean/feature/docs-authors
  https://github.com/ralphbean/bugwarrior/pull/344
-                   #1, Merge pull request #1 from ryneeverett/debianbts-mock
  https://github.com/ralphbean/bugwarrior/pull/1
-                   #2, Merge pull request #2 from ryneeverett/ioerror-no-config-ryne
  https://github.com/ralphbean/bugwarrior/pull/2
-                   #348, Merge pull request #348 from irl/feature/debianbts
  https://github.com/ralphbean/bugwarrior/pull/348
-                   #359, Merge pull request #359 from jwilk/spelling
  https://github.com/ralphbean/bugwarrior/pull/359
-                   #3, Merge pull request #3 from ryneeverett/ioerror-no-config-ryne
  https://github.com/ralphbean/bugwarrior/pull/3
-                   #373, Merge pull request #373 from gdetrez/unicode-fix
  https://github.com/ralphbean/bugwarrior/pull/373
-                   #372, Merge pull request #372 from gdetrez/github-milestone
  https://github.com/ralphbean/bugwarrior/pull/372
-                   #371, Merge pull request #371 from gdetrez/gitlab-repos
  https://github.com/ralphbean/bugwarrior/pull/371
-                   #357, Merge pull request #357 from irl/fix/ioerror-no-config
  https://github.com/ralphbean/bugwarrior/pull/357
-                   #362, Merge pull request #362 from mathstuf/gitlab-todos
  https://github.com/ralphbean/bugwarrior/pull/362
-                   #370, Merge pull request #370 from gdetrez/bugwarriorrc
  https://github.com/ralphbean/bugwarrior/pull/370
-                   #319, Merge pull request #319 from gdetrez/trello
  https://github.com/ralphbean/bugwarrior/pull/319
-                   #378, Merge pull request #378 from irl/task/reject-config-udd
  https://github.com/ralphbean/bugwarrior/pull/378
-                   #381, Merge pull request #381 from ralphbean/feature/jira-sprints
  https://github.com/ralphbean/bugwarrior/pull/381
-                   #389, Merge pull request #389 from beav/377
  https://github.com/ralphbean/bugwarrior/pull/389
-                   #382, Merge pull request #382 from ryneeverett/improve-travis-coverage
  https://github.com/ralphbean/bugwarrior/pull/382
-                   #383, Merge pull request #383 from gdetrez/doc-pass
  https://github.com/ralphbean/bugwarrior/pull/383
-                   #386, Merge pull request #386 from gdetrez/issue/376
  https://github.com/ralphbean/bugwarrior/pull/386
-                   #364, Merge pull request #364 from ryneeverett/taskdata-dir-ryne
  https://github.com/ralphbean/bugwarrior/pull/364
-                   #397, Merge pull request #397 from mathstuf/gitlab-all-todos
  https://github.com/ralphbean/bugwarrior/pull/397
-                   #399, Merge pull request #399 from mathstuf/filter-involved-issues
  https://github.com/ralphbean/bugwarrior/pull/399
-                   #408, Merge pull request #408 from bowlofeggs/docs-systemd_timer
  https://github.com/ralphbean/bugwarrior/pull/408
-                   #384, Merge pull request #384 from ryneeverett/test-db-module
  https://github.com/ralphbean/bugwarrior/pull/384
-                   #401, Merge pull request #401 from stbenjam/githubuser-uda
  https://github.com/ralphbean/bugwarrior/pull/401
-                   #403, Merge pull request #403 from beav/only_if_author
  https://github.com/ralphbean/bugwarrior/pull/403
-                   #416, Merge pull request #416 from ralphbean/feature/unhappy-future
  https://github.com/ralphbean/bugwarrior/pull/416
-                   #421, Merge pull request #421 from gdetrez/github-token-oracle
  https://github.com/ralphbean/bugwarrior/pull/421
-                   #424, Merge pull request #424 from ryneeverett/keyring-optional
  https://github.com/ralphbean/bugwarrior/pull/424
-                   #428, Merge pull request #428 from lubomir/jira-kerberos
  https://github.com/ralphbean/bugwarrior/pull/428
-                   #430, Merge pull request #430 from ralphbean/feature/secure-by-default
  https://github.com/ralphbean/bugwarrior/pull/430
-                   #431, Merge pull request #431 from lubomir/pickle-error
  https://github.com/ralphbean/bugwarrior/pull/431
-                   #434, Merge pull request #434 from lyarwood/develop
  https://github.com/ralphbean/bugwarrior/pull/434
-                   #435, Merge pull request #435 from ralphbean/feature/jira-urls
  https://github.com/ralphbean/bugwarrior/pull/435
-                   #395, Merge pull request #395 from kostajh/redmine-improvements
  https://github.com/ralphbean/bugwarrior/pull/395
-                   #439, Merge pull request #439 from wookietreiber/develop
  https://github.com/ralphbean/bugwarrior/pull/439
-                   #440, Merge pull request #440 from ralphbean/pesky-jira
  https://github.com/ralphbean/bugwarrior/pull/440
-                   #452, Merge pull request #452 from djmitche/issue423
  https://github.com/ralphbean/bugwarrior/pull/452
-                   #422, Merge pull request #422 from gdetrez/360-enterprize-github-support
  https://github.com/ralphbean/bugwarrior/pull/422
-                   #437, Merge pull request #437 from ryneeverett/getint-None
  https://github.com/ralphbean/bugwarrior/pull/437
-                   #456, Merge pull request #456 from ralphbean/feature/remove-pynotify
  https://github.com/ralphbean/bugwarrior/pull/456
-                   #464, Merge pull request #464 from ssbarnea/develop
  https://github.com/ralphbean/bugwarrior/pull/464
-                   #468, Merge pull request #468 from nblock/dev/bugzilla-uda
  https://github.com/ralphbean/bugwarrior/pull/468
-                   #476, Merge pull request #476 from Fongshway/issue/450
  https://github.com/ralphbean/bugwarrior/pull/476

Commits

- 69bd63659 Replace development config with --debug flag.
  https://github.com/ralphbean/bugwarrior/commit/69bd63659
- e0931eafc Purge unittest2 now that we only test in 2.7+.
  https://github.com/ralphbean/bugwarrior/commit/e0931eafc
- e55371e39 #295: Proof of concept.
  https://github.com/ralphbean/bugwarrior/commit/e55371e39
- 18baef532 Fix get_keyring_service, add docs, and style.
  https://github.com/ralphbean/bugwarrior/commit/18baef532
- 5969ed2fb Replace remaining urrlib2 usage with requests.
  https://github.com/ralphbean/bugwarrior/commit/5969ed2fb
- 4150569ae Switch redmine from urllib2 to requests.
  https://github.com/ralphbean/bugwarrior/commit/4150569ae
- fd66b5d8b A service for pulling issues from a taiga instance.
  https://github.com/ralphbean/bugwarrior/commit/fd66b5d8b
- 76409b411 Clean up IssueService.include
  https://github.com/ralphbean/bugwarrior/commit/76409b411
- 28a6e2bab Give config_get_password a default argument for login.
  https://github.com/ralphbean/bugwarrior/commit/28a6e2bab
- 0febb90b4 Simplify taiga headers.
  https://github.com/ralphbean/bugwarrior/commit/0febb90b4
- 567bf72b2 This is actually numeric.
  https://github.com/ralphbean/bugwarrior/commit/567bf72b2
- 3e4cbf716 Add a test_to_taskwarrior test case for taiga.
  https://github.com/ralphbean/bugwarrior/commit/3e4cbf716
- 4a42012bd Add ServiceClient base class.
  https://github.com/ralphbean/bugwarrior/commit/4a42012bd
- 8b663eb33 Fetch github comments only when they will be used
  https://github.com/ralphbean/bugwarrior/commit/8b663eb33
- ece326830 Fix a bug from #303.
  https://github.com/ralphbean/bugwarrior/commit/ece326830
- 81e8d74d0 Fix a bug from #302, when values are absent from the config.
  https://github.com/ralphbean/bugwarrior/commit/81e8d74d0
- 3d3fcf2bb A gerrit service.. and only a gerrit service.
  https://github.com/ralphbean/bugwarrior/commit/3d3fcf2bb
- ea7f08f98 Explain this slice.
  https://github.com/ralphbean/bugwarrior/commit/ea7f08f98
- 41f88170c Add an explanatory comment.
  https://github.com/ralphbean/bugwarrior/commit/41f88170c
- 82b75f52d This is not a bool.
  https://github.com/ralphbean/bugwarrior/commit/82b75f52d
- f99909433 Complain when users specify old config values.
  https://github.com/ralphbean/bugwarrior/commit/f99909433
- 6b3a8109f Add responses and test Bitbucket issues.
  https://github.com/ralphbean/bugwarrior/commit/6b3a8109f
- 6c487d742 Test github issues.
  https://github.com/ralphbean/bugwarrior/commit/6c487d742
- 399597c3a Test gitlab issues.
  https://github.com/ralphbean/bugwarrior/commit/399597c3a
- ff6b06056 Test jira issues.
  https://github.com/ralphbean/bugwarrior/commit/ff6b06056
- 355f3365c Test activecollab issues.
  https://github.com/ralphbean/bugwarrior/commit/355f3365c
- 4084ab965 Test activecollab2 issues and fix bugs.
  https://github.com/ralphbean/bugwarrior/commit/4084ab965
- b222c991f Test bugzilla issues.
  https://github.com/ralphbean/bugwarrior/commit/b222c991f
- d375a2aba Test gerrit issues.
  https://github.com/ralphbean/bugwarrior/commit/d375a2aba
- 228febfb2 Run assertEqual against record dict.
  https://github.com/ralphbean/bugwarrior/commit/228febfb2
- 0ee936712 Test megaplan issues.
  https://github.com/ralphbean/bugwarrior/commit/0ee936712
- 52c3ca2e5 Test redmine issues.
  https://github.com/ralphbean/bugwarrior/commit/52c3ca2e5
- 85ebb829c Fix taiga ServiceClient.json_response TypeError.
  https://github.com/ralphbean/bugwarrior/commit/85ebb829c
- 6dfb913f9 Test taiga issues.
  https://github.com/ralphbean/bugwarrior/commit/6dfb913f9
- 6953f96be Test teamlab issues.
  https://github.com/ralphbean/bugwarrior/commit/6953f96be
- 9a87148ab Test trac issues.
  https://github.com/ralphbean/bugwarrior/commit/9a87148ab
- 2b75ce4a7 Add AbstractServiceTest base class.
  https://github.com/ralphbean/bugwarrior/commit/2b75ce4a7
- 5cad26267 Add ServiceTest.add_response method.
  https://github.com/ralphbean/bugwarrior/commit/5cad26267
- 38a79c8ac Simplify SerivceClient.json_response interface.
  https://github.com/ralphbean/bugwarrior/commit/38a79c8ac
- bd7d866ab Refactor githubutils into a ServiceClient.
  https://github.com/ralphbean/bugwarrior/commit/bd7d866ab
- 4ca49a7df Add a docstring to ServiceClient.
  https://github.com/ralphbean/bugwarrior/commit/4ca49a7df
- acda8d3e4 Move GithubClient to github.py.
  https://github.com/ralphbean/bugwarrior/commit/acda8d3e4
- ecad1b175 Add pull request documentation.
  https://github.com/ralphbean/bugwarrior/commit/ecad1b175
- c6704f4e9 Bitbucket: Paginate through object collection returned by API call
  https://github.com/ralphbean/bugwarrior/commit/c6704f4e9
- b32bb03ad Bitbucket: Fix `only_if_assigned` with API 2.0
  https://github.com/ralphbean/bugwarrior/commit/b32bb03ad
- d796bc83c Bitbucket: add tests for the pagination and assignee
  https://github.com/ralphbean/bugwarrior/commit/d796bc83c
- 7253b61b7 Return a list instead of an iterator in `fetch_issues`
  https://github.com/ralphbean/bugwarrior/commit/7253b61b7
- e8a1fad91 Generate bitbucket's requests kwargs in __init__.
  https://github.com/ralphbean/bugwarrior/commit/e8a1fad91
- 2dc28f9de Eliminate one of the data fetching methods.
  https://github.com/ralphbean/bugwarrior/commit/2dc28f9de
- 231333190 Encourage work in progress PR's.
  https://github.com/ralphbean/bugwarrior/commit/231333190
- af6b7f05a Point to CONTRIBUTING.md to constributing docs.
  https://github.com/ralphbean/bugwarrior/commit/af6b7f05a
- 542a7fc2a Fix typo in option name 'inline_links' in docs
  https://github.com/ralphbean/bugwarrior/commit/542a7fc2a
- 032ee5128 Enable syntax coloring for configuration examples
  https://github.com/ralphbean/bugwarrior/commit/032ee5128
- cc88528e8 Revert "Point to CONTRIBUTING.md to constributing docs."
  https://github.com/ralphbean/bugwarrior/commit/cc88528e8
- 1810f05f2 Github: add an option to skip user issues
  https://github.com/ralphbean/bugwarrior/commit/1810f05f2
- b6dbd9671 Update docs link to readthedocs.io.
  https://github.com/ralphbean/bugwarrior/commit/b6dbd9671
- cdef5e7b8 Use https for da.gd :)
  https://github.com/ralphbean/bugwarrior/commit/cdef5e7b8
- b0cee49d5 Include github private repos (take 2). Fix #282.
  https://github.com/ralphbean/bugwarrior/commit/b0cee49d5
- 10cc232c7 Improve JIRA integration
  https://github.com/ralphbean/bugwarrior/commit/10cc232c7
- 68ec0798a Fix typos.
  https://github.com/ralphbean/bugwarrior/commit/68ec0798a
- 2b936e01a Add missing import.
  https://github.com/ralphbean/bugwarrior/commit/2b936e01a
- 2e1419dc2 Kill twiggy.
  https://github.com/ralphbean/bugwarrior/commit/2e1419dc2
- 24f1de44c Use requests "sessions".
  https://github.com/ralphbean/bugwarrior/commit/24f1de44c
- 48bcea1db Fix messed up logging in die().
  https://github.com/ralphbean/bugwarrior/commit/48bcea1db
- f393d2f4c Store Trac component in UDA for Trac service
  https://github.com/ralphbean/bugwarrior/commit/f393d2f4c
- 511b1f534 Update Sphinx docs to reflect new traccomponent UDA
  https://github.com/ralphbean/bugwarrior/commit/511b1f534
- fae7e710e Update Trac tests to include component UDA
  https://github.com/ralphbean/bugwarrior/commit/fae7e710e
- 2d3f7f6ef Add full docs authors list to the man page.
  https://github.com/ralphbean/bugwarrior/commit/2d3f7f6ef
- 7439ad815 Modify headers instead of overwriting.
  https://github.com/ralphbean/bugwarrior/commit/7439ad815
- 5cdb0d137 Make Jira installation example in docs ZSH compatible (#349)
  https://github.com/ralphbean/bugwarrior/commit/5cdb0d137
- d116513c4 Skip activecollab tests if pandoc is not installed (#351)
  https://github.com/ralphbean/bugwarrior/commit/d116513c4
- 037673212 Add help text to bugwarrior-pull's --debug flag. (#352)
  https://github.com/ralphbean/bugwarrior/commit/037673212
- 5be94b753 Make bitbucketid numeric. (#353)
  https://github.com/ralphbean/bugwarrior/commit/5be94b753
- f4f1fc193 Initial Debian BTS support
  https://github.com/ralphbean/bugwarrior/commit/f4f1fc193
- 162f7fe8d Use requests not urllib{,2}
  https://github.com/ralphbean/bugwarrior/commit/162f7fe8d
- 80e757382 Use asbool in place of local bool parsing
  https://github.com/ralphbean/bugwarrior/commit/80e757382
- dff2e7772 Add debianbts as a dependency for the bts service
  https://github.com/ralphbean/bugwarrior/commit/dff2e7772
- df71ee28e Add tests for BTS service
  https://github.com/ralphbean/bugwarrior/commit/df71ee28e
- 539d70918 travis: pip install PySimpleSOAP before installing everything else.
  https://github.com/ralphbean/bugwarrior/commit/539d70918
- c0427c9fb Updates to the docs for BTS service
  https://github.com/ralphbean/bugwarrior/commit/c0427c9fb
- 3a82edb9d Adds Iain R. Learmonth to the contributors list in the README
  https://github.com/ralphbean/bugwarrior/commit/3a82edb9d
- 34f998b21 Removes debianbts library as an attribute from the BTS service class
  https://github.com/ralphbean/bugwarrior/commit/34f998b21
- e81ac423a Fixes documentation for BTS module, email -> bts.email
  https://github.com/ralphbean/bugwarrior/commit/e81ac423a
- 00fc7f508 Adds useful validation of the configuration for the BTS service
  https://github.com/ralphbean/bugwarrior/commit/00fc7f508
- 87dbd3aa6 Allow to ignore tasks marked as pending in the BTS
  https://github.com/ralphbean/bugwarrior/commit/87dbd3aa6
- 1f15f947f PEP8 fixes for new BTS service
  https://github.com/ralphbean/bugwarrior/commit/1f15f947f
- 5cc1e64f6 Use mock for monkeypatching.
  https://github.com/ralphbean/bugwarrior/commit/5cc1e64f6
- a3c67890b Catch IOError when loading config, useful message
  https://github.com/ralphbean/bugwarrior/commit/a3c67890b
- 8d2783bee Don't ignore exit return code when thrown in pull
  https://github.com/ralphbean/bugwarrior/commit/8d2783bee
- 088a0d5fd DRY up ioerror exception handling.
  https://github.com/ralphbean/bugwarrior/commit/088a0d5fd
- 0eee37341 Eliminate unnecessary exception handling.
  https://github.com/ralphbean/bugwarrior/commit/0eee37341
- 2f76cf9da Set up logging in _try_load_config.
  https://github.com/ralphbean/bugwarrior/commit/2f76cf9da
- 112d63045 Fix typos
  https://github.com/ralphbean/bugwarrior/commit/112d63045
- 5c42553db Fix bugwarrior-uda TypeError.
  https://github.com/ralphbean/bugwarrior/commit/5c42553db
- 8e8dec87f Log exception type and reason but not traceback.
  https://github.com/ralphbean/bugwarrior/commit/8e8dec87f
- 6405e1ad3 gitlab: expose duedates
  https://github.com/ralphbean/bugwarrior/commit/6405e1ad3
- f065c3a2c gitlab: update up and downvotes for issues
  https://github.com/ralphbean/bugwarrior/commit/f065c3a2c
- a68d11a69 bitbucket: update docs
  https://github.com/ralphbean/bugwarrior/commit/a68d11a69
- 9486d7daa gitlab: return {} for API failures
  https://github.com/ralphbean/bugwarrior/commit/9486d7daa
- bcdb48c22 gitlab: implement support for todo items
  https://github.com/ralphbean/bugwarrior/commit/bcdb48c22
- 98118d837 gitlab: catch HTTP errors more accurately
  https://github.com/ralphbean/bugwarrior/commit/98118d837
- 912a579f2 Only filter todos if "include_all_todos" is False.
  https://github.com/ralphbean/bugwarrior/commit/912a579f2
- 2d283e3f2 Minimize duplication in to_taskwarrior.
  https://github.com/ralphbean/bugwarrior/commit/2d283e3f2
- 28335a203 Starting on a trello backend
  https://github.com/ralphbean/bugwarrior/commit/28335a203
- 5cc12e275 Add TrelloIssue and TrelloService class
  https://github.com/ralphbean/bugwarrior/commit/5cc12e275
- 6695b04d0 Add option to import trello labels as tags
  https://github.com/ralphbean/bugwarrior/commit/6695b04d0
- 4307026ee Update documentation
  https://github.com/ralphbean/bugwarrior/commit/4307026ee
- a5eddd696 Clean the code a bit
  https://github.com/ralphbean/bugwarrior/commit/a5eddd696
- 6b34822b1 Trello: Refactor service to add card filtering
  https://github.com/ralphbean/bugwarrior/commit/6b34822b1
- d386e13ef Trello: Don't change label case by default
  https://github.com/ralphbean/bugwarrior/commit/d386e13ef
- bcde60297 Trello: Add URL screenshot to the doc
  https://github.com/ralphbean/bugwarrior/commit/bcde60297
- e07c025b5 Fix some unicode problems
  https://github.com/ralphbean/bugwarrior/commit/e07c025b5
- c202739f0 Trello: Use json_response
  https://github.com/ralphbean/bugwarrior/commit/c202739f0
- 766c3cc3a Trello: Replace config_get_list by a function aslist
  https://github.com/ralphbean/bugwarrior/commit/766c3cc3a
- 01ca30418 Use the new 'aslist' function in other service
  https://github.com/ralphbean/bugwarrior/commit/01ca30418
- 7ab59b3e5 Trello: Allow multiple boards in a block
  https://github.com/ralphbean/bugwarrior/commit/7ab59b3e5
- 6a9bb00da Trello: Add test for method issues()
  https://github.com/ralphbean/bugwarrior/commit/6a9bb00da
- 2cf320d93 Trello: Update and extend documentation
  https://github.com/ralphbean/bugwarrior/commit/2cf320d93
- a35343879 Trello: Change option name to only_if_assigned
  https://github.com/ralphbean/bugwarrior/commit/a35343879
- ac2996dfa Remove documetation for trello.only_if_assigned
  https://github.com/ralphbean/bugwarrior/commit/ac2996dfa
- 90802d0c8 Trello: Implement common option "also_unassigned"
  https://github.com/ralphbean/bugwarrior/commit/90802d0c8
- a5adcbc71 Use ServiceClient in trello service
  https://github.com/ralphbean/bugwarrior/commit/a5adcbc71
- cd7125fb0 Add support for environment variable $BUGWARRIORRC
  https://github.com/ralphbean/bugwarrior/commit/cd7125fb0
- f1eb43bf2 Add comment fetching to trello service
  https://github.com/ralphbean/bugwarrior/commit/f1eb43bf2
- 3e47a474c Saving and restoring environment in tests
  https://github.com/ralphbean/bugwarrior/commit/3e47a474c
- 28def751a Fix gitlab include/exclude repos
  https://github.com/ralphbean/bugwarrior/commit/28def751a
- 321f79f8f Use milestone title instead of id for githubmilestone
  https://github.com/ralphbean/bugwarrior/commit/321f79f8f
- 6872ab8c3 Fix some problems with unicode
  https://github.com/ralphbean/bugwarrior/commit/6872ab8c3
- 6816ebb3c Fix typos
  https://github.com/ralphbean/bugwarrior/commit/6816ebb3c
- 4e12ad597 Change RC file priorities
  https://github.com/ralphbean/bugwarrior/commit/4e12ad597
- c4da18737 Add documentation about config file
  https://github.com/ralphbean/bugwarrior/commit/c4da18737
- 4a7da3d6a Add trello to the README
  https://github.com/ralphbean/bugwarrior/commit/4a7da3d6a
- 1c8fa7c6a bts: Reject configuration if UDD options specified but UDD not used
  https://github.com/ralphbean/bugwarrior/commit/1c8fa7c6a
- 9199e9aae Get data location from taskwarrior.
  https://github.com/ralphbean/bugwarrior/commit/9199e9aae
- 122a694ce docs: refer to taskrc as a file, not a path
  https://github.com/ralphbean/bugwarrior/commit/122a694ce
- f0fcbcb4a Anchor data location search pattern.
  https://github.com/ralphbean/bugwarrior/commit/f0fcbcb4a
- 34ccf04f4 If data location cannot be found, raise exception.
  https://github.com/ralphbean/bugwarrior/commit/34ccf04f4
- 6c1f9c259 Set up a taskrc and data directory for tests.
  https://github.com/ralphbean/bugwarrior/commit/6c1f9c259
- a1815929b os.mkdir does not return the path.
  https://github.com/ralphbean/bugwarrior/commit/a1815929b
- 5ba5c88a0 Upgrade taskwarrior 2.3.0 -> 2.4.4.
  https://github.com/ralphbean/bugwarrior/commit/5ba5c88a0
- 088f68b97 Import JIRA sprint names as labels.
  https://github.com/ralphbean/bugwarrior/commit/088f68b97
- 74fbce77a Guard against non-iterable NoneType here.
  https://github.com/ralphbean/bugwarrior/commit/74fbce77a
- de3f13a71 Make the option name more similar to another nearby, similar option.
  https://github.com/ralphbean/bugwarrior/commit/de3f13a71
- a21a62189 Make sure to initialize this.
  https://github.com/ralphbean/bugwarrior/commit/a21a62189
- fba32cfa2 Add PATH to environment.
  https://github.com/ralphbean/bugwarrior/commit/fba32cfa2
- bcec847c8 Reuse config setup/teardown.
  https://github.com/ralphbean/bugwarrior/commit/bcec847c8
- 50ffaa0f2 Fresh config for every test unit.
  https://github.com/ralphbean/bugwarrior/commit/50ffaa0f2
- 201750e7e Set data file mode to 0600 and test BugwarriorData.
  https://github.com/ralphbean/bugwarrior/commit/201750e7e
- 67e8f3642 Switch from statement coverage to branch coverage.
  https://github.com/ralphbean/bugwarrior/commit/67e8f3642
- f2982ee24 Improve @oracle documentation
  https://github.com/ralphbean/bugwarrior/commit/f2982ee24
- 76f7f616b Switch from coveralls -> codecov.
  https://github.com/ralphbean/bugwarrior/commit/76f7f616b
- 109499264 Fix unicode issues in notifications
  https://github.com/ralphbean/bugwarrior/commit/109499264
- a266278b9 Supress warning when using gobject notifications
  https://github.com/ralphbean/bugwarrior/commit/a266278b9
- b2ca93d8e Handle multiple kinds of sprint fields.
  https://github.com/ralphbean/bugwarrior/commit/b2ca93d8e
- 9997f188d Only query for open github PRs (#377)
  https://github.com/ralphbean/bugwarrior/commit/9997f188d
- d5b3e07fa Test config.get_data_path.
  https://github.com/ralphbean/bugwarrior/commit/d5b3e07fa
- f8c8c0342 Remove unused function.
  https://github.com/ralphbean/bugwarrior/commit/f8c8c0342
- 6a3b34b2f More tests for db.merge_left.
  https://github.com/ralphbean/bugwarrior/commit/6a3b34b2f
- f7a1cbb4d Don't re-implement for/else control flow.
  https://github.com/ralphbean/bugwarrior/commit/f7a1cbb4d
- 6a1ff739e Test db.synchronize.
  https://github.com/ralphbean/bugwarrior/commit/6a1ff739e
- d74946ded Test db.get_defined_udas_as_strings.
  https://github.com/ralphbean/bugwarrior/commit/d74946ded
- 431c958af redmine: import first 100 issues instead 25
  https://github.com/ralphbean/bugwarrior/commit/431c958af
- 643b318dc Fix redmine test.
  https://github.com/ralphbean/bugwarrior/commit/643b318dc
- fb41c63cf gitlab: match types when including all todo items
  https://github.com/ralphbean/bugwarrior/commit/fb41c63cf
- b11bc154f gitlab: ignore the id
  https://github.com/ralphbean/bugwarrior/commit/b11bc154f
- 757de15e6 github: refactor filtering based on the repo name
  https://github.com/ralphbean/bugwarrior/commit/757de15e6
- 08378614b github: filter out involved issues by repo
  https://github.com/ralphbean/bugwarrior/commit/08378614b
- 14ee268a8 github: simpler repo name parsing
  https://github.com/ralphbean/bugwarrior/commit/14ee268a8
- df374f120 github: also filter assigned issues
  https://github.com/ralphbean/bugwarrior/commit/df374f120
- ecd8309c0 Add a github UDA for user field
  https://github.com/ralphbean/bugwarrior/commit/ecd8309c0
- f78b9e5fb Filter gitlab requests by author
  https://github.com/ralphbean/bugwarrior/commit/f78b9e5fb
- f766dda0f Document how to use systemd timers to run bugwarrior-pull.
  https://github.com/ralphbean/bugwarrior/commit/f766dda0f
- cff7427b6 Add documentation for static_fields config (#407)
  https://github.com/ralphbean/bugwarrior/commit/cff7427b6
- 267f0129e add tox support to test both py27 and py34
  https://github.com/ralphbean/bugwarrior/commit/267f0129e
- 2f7ca55f9 use XDG_CACHE_HOME if available
  https://github.com/ralphbean/bugwarrior/commit/2f7ca55f9
- 88808e49b futurize bugwarrior: add support for python3
  https://github.com/ralphbean/bugwarrior/commit/88808e49b
- 8e52e136e fixes a compatibility problem in Issue.__str__ and friends
  https://github.com/ralphbean/bugwarrior/commit/8e52e136e
- f84d83afb depends on pyac>=0.1.5 for python3 support
  https://github.com/ralphbean/bugwarrior/commit/f84d83afb
- 9bb049b2f depends on python-debianbts>=2.6.1 for improved ssl support on py34
  https://github.com/ralphbean/bugwarrior/commit/9bb049b2f
- 3abe0720a Remove unrequired list coercion.
  https://github.com/ralphbean/bugwarrior/commit/3abe0720a
- 36cd992af Remove functools32 and lru_cache usage.
  https://github.com/ralphbean/bugwarrior/commit/36cd992af
- 9d909affb In python3, octals must begin with "0o".
  https://github.com/ralphbean/bugwarrior/commit/9d909affb
- 3f0f36923 In python3, query param order is unpredictable.
  https://github.com/ralphbean/bugwarrior/commit/3f0f36923
- 16f34794d Python3 compatibility for recent code additions.
  https://github.com/ralphbean/bugwarrior/commit/16f34794d
- 67f0458a6 Skip megaplan tests in python3.
  https://github.com/ralphbean/bugwarrior/commit/67f0458a6
- fc48a15a4 Add python3 to travis matrix.
  https://github.com/ralphbean/bugwarrior/commit/fc48a15a4
- 9d3d689f8 Add python3 to classifiers.
  https://github.com/ralphbean/bugwarrior/commit/9d3d689f8
- 8132b9658 Add requirement section in the documentation
  https://github.com/ralphbean/bugwarrior/commit/8132b9658
- f52e7788c Set highlight to console in contributing docs
  https://github.com/ralphbean/bugwarrior/commit/f52e7788c
- 371fb0b4c Add an FAQ
  https://github.com/ralphbean/bugwarrior/commit/371fb0b4c
- 877bbdd7a Taskwarrior expects tags to not have spaces, otherwise you cannot query with them.
  https://github.com/ralphbean/bugwarrior/commit/877bbdd7a
- 4e4fea19c Merge branch 'feature/jira-sprints' into develop
  https://github.com/ralphbean/bugwarrior/commit/4e4fea19c
- 2e3beeb16 Merge branch 'develop' of github.com:ralphbean/bugwarrior into develop
  https://github.com/ralphbean/bugwarrior/commit/2e3beeb16
- 9d8eb35b4 Typofix.
  https://github.com/ralphbean/bugwarrior/commit/9d8eb35b4
- 83c13b0e8 Trailing comma.
  https://github.com/ralphbean/bugwarrior/commit/83c13b0e8
- 16c4cae28 Avoid installing a version of future.
  https://github.com/ralphbean/bugwarrior/commit/16c4cae28
- 48d91a76b Update our required version of `six`.
  https://github.com/ralphbean/bugwarrior/commit/48d91a76b
- 9e49220f0 With future, we are expected to use py3 import aliases.
  https://github.com/ralphbean/bugwarrior/commit/9e49220f0
- 10d391889 Update the db test with a change from another PR.
  https://github.com/ralphbean/bugwarrior/commit/10d391889
- 66357380b Use a dependable sorting order when comparing.
  https://github.com/ralphbean/bugwarrior/commit/66357380b
- a0b923bf9 Use a different dbm cache file for different python versions.
  https://github.com/ralphbean/bugwarrior/commit/a0b923bf9
- ff9b56319 Test py35 with tox as well.
  https://github.com/ralphbean/bugwarrior/commit/ff9b56319
- 9a806e23f Exposition.
  https://github.com/ralphbean/bugwarrior/commit/9a806e23f
- 43ea5ba0d Check for errors from the taiga API and surface them.
  https://github.com/ralphbean/bugwarrior/commit/43ea5ba0d
- 122e1a3ac Fix @oracle:eval with Github and python 3
  https://github.com/ralphbean/bugwarrior/commit/122e1a3ac
- 01ae4f580 Put the BugwarriorData instance in the config object
  https://github.com/ralphbean/bugwarrior/commit/01ae4f580
- efec9fcf0 Support passing issue_limit in the config
  https://github.com/ralphbean/bugwarrior/commit/efec9fcf0
- fa6fe1240 Map due_date
  https://github.com/ralphbean/bugwarrior/commit/fa6fe1240
- 2fbc89c13 Add description field, convert ID to numeric
  https://github.com/ralphbean/bugwarrior/commit/2fbc89c13
- cd4eae1c8 Add more core fields
  https://github.com/ralphbean/bugwarrior/commit/cd4eae1c8
- f033927b7 Remove unneeded user_id, add Assigned To field
  https://github.com/ralphbean/bugwarrior/commit/f033927b7
- 52e38dd99 Make keyring dependency optional. Resolve #343.
  https://github.com/ralphbean/bugwarrior/commit/52e38dd99
- ca03f8db4 Better date/time handling for created, updated, due
  https://github.com/ralphbean/bugwarrior/commit/ca03f8db4
- 47837358f Adjust variable name for consistency
  https://github.com/ralphbean/bugwarrior/commit/47837358f
- 7968a93c1 Add some TODOs
  https://github.com/ralphbean/bugwarrior/commit/7968a93c1
- ab0929644 More date handling fixes, use task calc for estimated hours
  https://github.com/ralphbean/bugwarrior/commit/ab0929644
- 959f998a4 Specify a more realistic limit in the docs
  https://github.com/ralphbean/bugwarrior/commit/959f998a4
- b899e8349 Also use task calc on spent_hours
  https://github.com/ralphbean/bugwarrior/commit/b899e8349
- 1581ed709 Make project name alphanumeric and lowercase
  https://github.com/ralphbean/bugwarrior/commit/1581ed709
- 574542563 Add support for YouTrack issue tracker.
  https://github.com/ralphbean/bugwarrior/commit/574542563
- 3325a0460 Standardize docs for `.verify_ssl` service option in supported issue trackers.
  https://github.com/ralphbean/bugwarrior/commit/3325a0460
- fc3693ee3 Work on tests
  https://github.com/ralphbean/bugwarrior/commit/fc3693ee3
- 516961b05 Improved formatting of project names
  https://github.com/ralphbean/bugwarrior/commit/516961b05
- 71e2f1fda Add kerberos authentication to JiraService
  https://github.com/ralphbean/bugwarrior/commit/71e2f1fda
- 69e63154e Update redmine tests.
  https://github.com/ralphbean/bugwarrior/commit/69e63154e
- c9e07229f redmine: Respect only_if_assigned configuration.          self.issue_limit = issue_limit
  https://github.com/ralphbean/bugwarrior/commit/c9e07229f
- 7ba172536 redmine: Create redmineduedate UDA.
  https://github.com/ralphbean/bugwarrior/commit/7ba172536
- 580db8712 We should verify by default here.
  https://github.com/ralphbean/bugwarrior/commit/580db8712
- 7c1fae2d9 Remove unpickleable attributes from exception
  https://github.com/ralphbean/bugwarrior/commit/7c1fae2d9
- 517e7021b Make sure e.request is not None before removing hooks (#433)
  https://github.com/ralphbean/bugwarrior/commit/517e7021b
- 7e0cf8e28 Include the issue url for jira tasks even if there are no annotations.
  https://github.com/ralphbean/bugwarrior/commit/7e0cf8e28
- fb10cf294 gerrit: Track the branch and topic used by each change
  https://github.com/ralphbean/bugwarrior/commit/fb10cf294
- 6acb4695a Pesky None.
  https://github.com/ralphbean/bugwarrior/commit/6acb4695a
- 834d56844 Allow unlimited description and annotation lengths
  https://github.com/ralphbean/bugwarrior/commit/834d56844
- 1498ea1cf fixes typo in documentation
  https://github.com/ralphbean/bugwarrior/commit/1498ea1cf
- 87e679a81 Test against different python-jira versions.
  https://github.com/ralphbean/bugwarrior/commit/87e679a81
- 135c840e1 Fix JIRA test failure on the latest python-jira.
  https://github.com/ralphbean/bugwarrior/commit/135c840e1
- f71ebba55 Pesky gerrit.
  https://github.com/ralphbean/bugwarrior/commit/f71ebba55
- c822ec1be Test annotation and description builders.
  https://github.com/ralphbean/bugwarrior/commit/c822ec1be
- 9e190c646 Implement `github.query` for the github service
  https://github.com/ralphbean/bugwarrior/commit/9e190c646
- 087bb7f3e py3 compatibility
  https://github.com/ralphbean/bugwarrior/commit/087bb7f3e
- 0f2cae217 Implement involved_issues as default query.
  https://github.com/ralphbean/bugwarrior/commit/0f2cae217
- 94492b9c8 Add github.include_user_repos config option.
  https://github.com/ralphbean/bugwarrior/commit/94492b9c8
- 37465a53f update README to suggest how to disable pre-defined queries
  https://github.com/ralphbean/bugwarrior/commit/37465a53f
- 75884833b Support enterprize github
  https://github.com/ralphbean/bugwarrior/commit/75884833b
- d634d2ef4 Interpret trac.no_xmlrpc as a bool.
  https://github.com/ralphbean/bugwarrior/commit/d634d2ef4
- b1470e71d Remove pynotify notifications.
  https://github.com/ralphbean/bugwarrior/commit/b1470e71d
- 3ad97f445 Simplify, as per review.
  https://github.com/ralphbean/bugwarrior/commit/3ad97f445
- a5653d308 Warn about the misleading 404 error code from github.
  https://github.com/ralphbean/bugwarrior/commit/a5653d308
- 95abdc644 Modify tests to reproduce #350.
  https://github.com/ralphbean/bugwarrior/commit/95abdc644
- 8aeda4593 Cosmetic formatting.
  https://github.com/ralphbean/bugwarrior/commit/8aeda4593
- 0517a4a88 Decode all byte strings from utf8 before any db actions.
  https://github.com/ralphbean/bugwarrior/commit/0517a4a88
- f07b53983 Break out ServiceConfig from IssueService.
  https://github.com/ralphbean/bugwarrior/commit/f07b53983
- 9a7bba3c9 Rename config_get_password -> get_password.
  https://github.com/ralphbean/bugwarrior/commit/9a7bba3c9
- fb8d3ae27 Roll service_config.get_default into .get method.
  https://github.com/ralphbean/bugwarrior/commit/fb8d3ae27
- 44c01a507 Test ServiceConfig.
  https://github.com/ralphbean/bugwarrior/commit/44c01a507
- 57e755fc3 ServiceConfig.has -> ServiceConfig.__contains__
  https://github.com/ralphbean/bugwarrior/commit/57e755fc3
- 351fee08a Fix bug introduced in #458.
  https://github.com/ralphbean/bugwarrior/commit/351fee08a
- c06280ad6 Make trac and bugzilla packages optional. Fix #460
  https://github.com/ralphbean/bugwarrior/commit/c06280ad6
- 0c937969c Added authentication method detection to gerrit
  https://github.com/ralphbean/bugwarrior/commit/0c937969c
- 21f46eabf add support for api keys
  https://github.com/ralphbean/bugwarrior/commit/21f46eabf
- 318db0161 The required version for python-bugzilla is 2.1.0
  https://github.com/ralphbean/bugwarrior/commit/318db0161
- faf9d4c57 Fix gerrit tests.
  https://github.com/ralphbean/bugwarrior/commit/faf9d4c57
- 2170254d4 Force list to get keys of differential reviewers
  https://github.com/ralphbean/bugwarrior/commit/2170254d4
- 83bf9539e Use service prefix for field templates
  https://github.com/ralphbean/bugwarrior/commit/83bf9539e
- 571092542 Add product and component as UDA for bugzilla
  https://github.com/ralphbean/bugwarrior/commit/571092542
- 7b1a9502d Issue #450 fix for JIRA entry datetime comparison
  https://github.com/ralphbean/bugwarrior/commit/7b1a9502d
- 4fc43422e Remove unused import
  https://github.com/ralphbean/bugwarrior/commit/4fc43422e

1.4.0
-----

Pull Requests

- (@gdetrez)        #253, Update instructions to get a github token
  https://github.com/ralphbean/bugwarrior/pull/253
- (@muxync)         #260, Ignore microseconds for gitlab
  https://github.com/ralphbean/bugwarrior/pull/260
- (@muxync)         #258, Add gitlab.host to example Gitlab target
  https://github.com/ralphbean/bugwarrior/pull/258
- (@sayanchowdhury) #255, Fix documentation for pagure
  https://github.com/ralphbean/bugwarrior/pull/255
- (@muxync)         #261, add verify_ssl option to gitlab service
  https://github.com/ralphbean/bugwarrior/pull/261
- (@gdetrez)        #266, Add missing test dependencies
  https://github.com/ralphbean/bugwarrior/pull/266
- (@gdetrez)        #265, Fix some subtle option parsing problems:
  https://github.com/ralphbean/bugwarrior/pull/265
- (@gdetrez)        #264, Fix the broken tests
  https://github.com/ralphbean/bugwarrior/pull/264
- (@bexelbie)       #269, Add information about Fedora Package
  https://github.com/ralphbean/bugwarrior/pull/269
- (@ryneeverett)    #273, Minimal CI and documentation fixes.
  https://github.com/ralphbean/bugwarrior/pull/273
- (@ryneeverett)    #274, Use TASKRC environmental variable when assigned.
  https://github.com/ralphbean/bugwarrior/pull/274
- (@ryneeverett)    #275, bitbucket.login is a required setting
  https://github.com/ralphbean/bugwarrior/pull/275
- (@ryneeverett)    #277, Add --interactive flag to bugwarrior-pull.
  https://github.com/ralphbean/bugwarrior/pull/277
- (@ryneeverett)    #281, Bitbucket closed status
  https://github.com/ralphbean/bugwarrior/pull/281
- (@ryneeverett)    #276, bitbucket: More v2 API. Progress on #129.
  https://github.com/ralphbean/bugwarrior/pull/276
- (@gdetrez)        #285, Password oracle improvements
  https://github.com/ralphbean/bugwarrior/pull/285
- (@johl)           #286, Avoid time out with Phabricator installations with huge userbase
  https://github.com/ralphbean/bugwarrior/pull/286
- (@gdetrez)        #287, Move some test dependencies to install dependencies
  https://github.com/ralphbean/bugwarrior/pull/287
- (@ryneeverett)    #290, Add Coveralls coverage testing to CI.
  https://github.com/ralphbean/bugwarrior/pull/290
- (@ryneeverett)    #289, Fix nosetests.
  https://github.com/ralphbean/bugwarrior/pull/289
- (@ryneeverett)    #288, Fix bitbucket undocumented API change.
  https://github.com/ralphbean/bugwarrior/pull/288
- (@ryneeverett)    #280, Bitbucket OAuth. Resolve #201.
  https://github.com/ralphbean/bugwarrior/pull/280
- (@ryneeverett)    #291, Fix #254 "Edit on Github" documentation links.
  https://github.com/ralphbean/bugwarrior/pull/291

Commits

- c79d7e1c8 Update instructions to get a github token
  https://github.com/ralphbean/bugwarrior/commit/c79d7e1c8
- 43aa33755 Fix documentation for pagure
  https://github.com/ralphbean/bugwarrior/commit/43aa33755
- 812300ac5 add gitlab.host to example Gitlab target
  https://github.com/ralphbean/bugwarrior/commit/812300ac5
- 20ef13da0 ignore microseconds for gitlab to prevent issue updates on every bugwarrior-pull
  https://github.com/ralphbean/bugwarrior/commit/20ef13da0
- a67e7eebc add verify_ssl option to gitlab service
  https://github.com/ralphbean/bugwarrior/commit/a67e7eebc
- f3b9eba04 Fix the broken tests
  https://github.com/ralphbean/bugwarrior/commit/f3b9eba04
- a86e6e392 Add missing test dependencies
  https://github.com/ralphbean/bugwarrior/commit/a86e6e392
- 7d90c1925 Fix some subtle option parsing problems:
  https://github.com/ralphbean/bugwarrior/commit/7d90c1925
- aa91974e8 Handle pagure repos with disabled trackers.
  https://github.com/ralphbean/bugwarrior/commit/aa91974e8
- a6462057b Merge branch 'develop' of github.com:ralphbean/bugwarrior into develop
  https://github.com/ralphbean/bugwarrior/commit/a6462057b
- 8bf4b4cf7 Add information about Fedora Package
  https://github.com/ralphbean/bugwarrior/commit/8bf4b4cf7
- 96435cd57 Fix test command documentation.
  https://github.com/ralphbean/bugwarrior/commit/96435cd57
- 00c660924 Drop python 2.6 support to fix travis build.
  https://github.com/ralphbean/bugwarrior/commit/00c660924
- f1cfad268 Use TASKRC environmental variable when assigned.
  https://github.com/ralphbean/bugwarrior/commit/f1cfad268
- 69362e312 Fix docs typo.
  https://github.com/ralphbean/bugwarrior/commit/69362e312
- d8a82d2b8 Document description_length option.
  https://github.com/ralphbean/bugwarrior/commit/d8a82d2b8
- f48f489fc bitbucket.login is a required setting
  https://github.com/ralphbean/bugwarrior/commit/f48f489fc
- b8032db9d Add --interactive flag to bugwarrior-pull.
  https://github.com/ralphbean/bugwarrior/commit/b8032db9d
- a0e4b74cb Bitbucket: add 'closed' status.
  https://github.com/ralphbean/bugwarrior/commit/a0e4b74cb
- 1b5b71496 bitbucket: More v2 API. Progress on #129.
  https://github.com/ralphbean/bugwarrior/commit/1b5b71496
- 0b91ff2d9 Fix using @oracle with gitlab
  https://github.com/ralphbean/bugwarrior/commit/0b91ff2d9
- 544dae6fa Improve feedback using @oracle:eval
  https://github.com/ralphbean/bugwarrior/commit/544dae6fa
- cfd85ab08 Extract method config_get_password
  https://github.com/ralphbean/bugwarrior/commit/cfd85ab08
- 4903451aa Push exception raising
  https://github.com/ralphbean/bugwarrior/commit/4903451aa
- bf6b3ad7f Fix hang when a service die
  https://github.com/ralphbean/bugwarrior/commit/bf6b3ad7f
- ca19b58c8 Suppress stack trace for SystemExit and RuntimeError
  https://github.com/ralphbean/bugwarrior/commit/ca19b58c8
- bd4e33434 If self.shown_user_phids or self.shown_project_phids is set, restrict API calls to user_phids or project_phids to avoid time out with Phabricator installations with huge userbase.
  https://github.com/ralphbean/bugwarrior/commit/bd4e33434
- a48f01cf3 Fix bitbucket test
  https://github.com/ralphbean/bugwarrior/commit/a48f01cf3
- a65a26af6 Refactor the get_keyring_service method in gitlab
  https://github.com/ralphbean/bugwarrior/commit/a65a26af6
- 8516f968c Call self.get_keyring_service in IssueService.config_get_password
  https://github.com/ralphbean/bugwarrior/commit/8516f968c
- 8cf8950de Move some test dependencies to install dependencies
  https://github.com/ralphbean/bugwarrior/commit/8cf8950de
- 022713932 Add jira, megaplan and activecollab deps as extras
  https://github.com/ralphbean/bugwarrior/commit/022713932
- fad124f6f Upgrade the pip version on travis
  https://github.com/ralphbean/bugwarrior/commit/fad124f6f
- 0e6a153ad Update install documentation
  https://github.com/ralphbean/bugwarrior/commit/0e6a153ad
- 4c04c0c1a Remove unused dependency pycurl
  https://github.com/ralphbean/bugwarrior/commit/4c04c0c1a
- ef1935c03 Clarified documentation for Phabricator.
  https://github.com/ralphbean/bugwarrior/commit/ef1935c03
- d02d507fd Fix bitbucket undocumented API change.
  https://github.com/ralphbean/bugwarrior/commit/d02d507fd
- a03db792c Add extras back to tests_require.
  https://github.com/ralphbean/bugwarrior/commit/a03db792c
- 623a02a25 Add Coveralls coverage testing to CI.
  https://github.com/ralphbean/bugwarrior/commit/623a02a25
- a6fa41d68 Bitbucket OAuth. Resolve #201.
  https://github.com/ralphbean/bugwarrior/commit/a6fa41d68
- e2dfc826f Data store improvements.
  https://github.com/ralphbean/bugwarrior/commit/e2dfc826f
- 65895fbd2 Fix #254 "Edit on Github" documentation links.
  https://github.com/ralphbean/bugwarrior/commit/65895fbd2

1.3.0
-----

Pull Requests

- (@ralphbean)      #241, Turn legacy_matching off by default.
  https://github.com/ralphbean/bugwarrior/pull/241
- (@ralphbean)      #242, Comment out this section header.
  https://github.com/ralphbean/bugwarrior/pull/242
- (@mathstuf)       #246, Better json info in errors
  https://github.com/ralphbean/bugwarrior/pull/246
- (@mathstuf)       #247, Reformat changelog
  https://github.com/ralphbean/bugwarrior/pull/247
- (@mathstuf)       #248, Fix gitlab tests
  https://github.com/ralphbean/bugwarrior/pull/248
- (@mathstuf)       #249, Rhbz handle open needinfo
  https://github.com/ralphbean/bugwarrior/pull/249
- (@mathstuf)       #251, Gitlab disabled features
  https://github.com/ralphbean/bugwarrior/pull/251
- (@ralphbean)      #252, Support for pagure.io.
  https://github.com/ralphbean/bugwarrior/pull/252
- (@puiterwijk)     #245, Use setuptools entry points instead of DeferredImport
  https://github.com/ralphbean/bugwarrior/pull/245

Commits

- 220228d55 Turn legacy_matching off by default.
  https://github.com/ralphbean/bugwarrior/commit/220228d55
- edd2938c5 Comment out this section header.
  https://github.com/ralphbean/bugwarrior/commit/edd2938c5
- 2f3645bad githubutils: use the json_res for the exception info
  https://github.com/ralphbean/bugwarrior/commit/2f3645bad
- a34d66bd8 changelog: fix formatting
  https://github.com/ralphbean/bugwarrior/commit/a34d66bd8
- 3b0663b75 gitlab: expect author and assignee
  https://github.com/ralphbean/bugwarrior/commit/3b0663b75
- 3106350c3 bz: handle open-ended needinfo requests
  https://github.com/ralphbean/bugwarrior/commit/3106350c3
- 095ac8bc1 gitlab: use the proper json result
  https://github.com/ralphbean/bugwarrior/commit/095ac8bc1
- 11ddf04bc gitlab: handle projects with disable MRs or issues
  https://github.com/ralphbean/bugwarrior/commit/11ddf04bc
- 4d5f61b1d gitlab: handle reopened issues and MRs
  https://github.com/ralphbean/bugwarrior/commit/4d5f61b1d
- 9958d6662 Support for pagure.io.
  https://github.com/ralphbean/bugwarrior/commit/9958d6662
- 49abe33f5 Make that a timezone-aware object.
  https://github.com/ralphbean/bugwarrior/commit/49abe33f5
- 0750259ae Use setuptools entry points instead of DeferredImport
  https://github.com/ralphbean/bugwarrior/commit/0750259ae
- 285f9b1ba Add pagure to the README.
  https://github.com/ralphbean/bugwarrior/commit/285f9b1ba
- 93f0d6e8b Remove old changelog header.
  https://github.com/ralphbean/bugwarrior/commit/93f0d6e8b
1.2.0
-----

Lots of updates from various contributors:

- Enable setuptools test command `d38fad025 <https://github.com/ralphbean/bugwarrior/commit/d38fad0256ff76129630cf0c636690e6654c153a>`_
- Merge pull request #222 from koobs/patch-2 `7f9cdce9c <https://github.com/ralphbean/bugwarrior/commit/7f9cdce9cf893bb14bbc917d775010ffb575d7dd>`_
- Added only_if_assigned to gitlab `0f6fea7fc <https://github.com/ralphbean/bugwarrior/commit/0f6fea7fc7d57af6faf7193fc30f36be020f3f3b>`_
- Merge pull request #224 from qwertos/feature-gitlab_only_assigned `156b5a908 <https://github.com/ralphbean/bugwarrior/commit/156b5a908f2a2d16b514a6f5c0bcb3bb812d34b4>`_
- Add a taskwarrior UDA for bugzilla status `2be150f6a <https://github.com/ralphbean/bugwarrior/commit/2be150f6a9e72f7ce9765158eb90b92cba811338>`_
- Make BZ bug statuses configurable `ac30a2241 <https://github.com/ralphbean/bugwarrior/commit/ac30a2241af5fedc4b4c7e382f82511fe1535d2d>`_
- Ooops, add status field to tests `6411e4803 <https://github.com/ralphbean/bugwarrior/commit/6411e48038d25369b9494e36d121d1472265133c>`_
- Merge pull request #226 from ryansb/feature/moarBugzillaStatus `90c81db1b <https://github.com/ralphbean/bugwarrior/commit/90c81db1b12d1adf22b0d7545ca63734103e9375>`_
- [notifications] only_on_new_tasks option `b4a67ebfd <https://github.com/ralphbean/bugwarrior/commit/b4a67ebfd7e1c31ccc51bdd01cf76ef95c765df0>`_
- Merge pull request #228 from devenv/only_on_new_tasks `89ef3d746 <https://github.com/ralphbean/bugwarrior/commit/89ef3d746ed354338486f2bc865cb25a5f9da2fe>`_
- jira estimate UDA `2317a0516 <https://github.com/ralphbean/bugwarrior/commit/2317a0516d3d680291d205b7badaeb78e5ec1799>`_
- Merge pull request #227 from devenv/jira_est `06adc5b16 <https://github.com/ralphbean/bugwarrior/commit/06adc5b166be618641283dff2b85e07cd6d91bb0>`_
- Include an option to disable HTTPS for GitLab. `616a389d7 <https://github.com/ralphbean/bugwarrior/commit/616a389d75900b407ad813739c8ba0eb27e07fff>`_
- Support needinfo bugs where you are not CC/assignee/reporter `8ef53be9f <https://github.com/ralphbean/bugwarrior/commit/8ef53be9f4edc8ba0f9c06135fb98886d049a852>`_
- gitlab: work around gitlab pagination bug `4caaa28ed <https://github.com/ralphbean/bugwarrior/commit/4caaa28edccb5ae1c8f4f83d83594afa3c6d8cb6>`_
- gitlab: add uda for work-in-progress flag `fe940c268 <https://github.com/ralphbean/bugwarrior/commit/fe940c2686632e79acef382fd72b721b2bf5659f>`_
- githubutils: allow getting a key from the result `28e37218c <https://github.com/ralphbean/bugwarrior/commit/28e37218cbccc45c00b77694ab6e4ffb94330013>`_
- github: add involved_issues option `67b93eb6e <https://github.com/ralphbean/bugwarrior/commit/67b93eb6e34d404574ea0c7a91601bbe45d4cb1e>`_
- gitlab: bail on empty or False results `62008a22d <https://github.com/ralphbean/bugwarrior/commit/62008a22d9d9528d5642aa00e7f8c969967c833c>`_
- Only import active Gitlab issues and merge requests `5890fe9ad <https://github.com/ralphbean/bugwarrior/commit/5890fe9ad3dc6a373e4e1ad097219de2d25534f8>`_
- Merge pull request #231 from ryansb/feature/needinfos `6722d2b96 <https://github.com/ralphbean/bugwarrior/commit/6722d2b96be217db035e7ecad9ebef104deee164>`_
- Merge pull request #233 from mathstuf/gitlab-work-in-progress-flag `c4bbd955d <https://github.com/ralphbean/bugwarrior/commit/c4bbd955d9ffcc0026985c88242ce178b3b0df1b>`_
- Merge pull request #234 from mathstuf/github-involved-issues `6ff7cfc7d <https://github.com/ralphbean/bugwarrior/commit/6ff7cfc7d0792583cca8dd093cfe996fc11b4f14>`_
- Merge pull request #235 from LordGaav/feature/close-gitlab-issues `0664bd02c <https://github.com/ralphbean/bugwarrior/commit/0664bd02cc9754f308a39f0fbcc938161fb6f134>`_
- Merge pull request #232 from mathstuf/handle-broken-gitlab-pagination `1677807bf <https://github.com/ralphbean/bugwarrior/commit/1677807bffb182d0654f61d84d0548507fbb47e5>`_
- Add Gitlab's assignee and author field to tasks `b7dd5c3e2 <https://github.com/ralphbean/bugwarrior/commit/b7dd5c3e2b2f775870a33b8ccacf1c0ef66ba413>`_
- Add documentation on UDA fields `c88209063 <https://github.com/ralphbean/bugwarrior/commit/c88209063475d236123a4f95533a0ef7d169606d>`_
- Add config option `8c2c8c0c9 <https://github.com/ralphbean/bugwarrior/commit/8c2c8c0c9f5866b6629d6be0bb14fdbc2767e69b>`_
- ewwwww, trailing whitespace `c48348fbb <https://github.com/ralphbean/bugwarrior/commit/c48348fbb0f7baf378a04ff2a7bd5c49d6fca576>`_
- Make comment annotation configurable `1667619bf <https://github.com/ralphbean/bugwarrior/commit/1667619bf8d099efbf4b8f509544ade28417254b>`_
- Clarify annotating by inverting conditional for `annotation_comments` `31c3ecdd3 <https://github.com/ralphbean/bugwarrior/commit/31c3ecdd3162714d6675a5d22a09dda6bc745a88>`_
- Merge pull request #237 from ryansb/feature/noAnnotations `1887d7095 <https://github.com/ralphbean/bugwarrior/commit/1887d7095187ba2100706830ae2f9a9fa9b58555>`_
- Merge pull request #236 from LordGaav/feature/gitlab-author-assignee-field `f84eca72f <https://github.com/ralphbean/bugwarrior/commit/f84eca72f6bdde9c480d56c72bf7c47a335a9e57>`_
- Document use_https for gitlab. `5d95424f6 <https://github.com/ralphbean/bugwarrior/commit/5d95424f6f0c09bf0e54683ac1fa0c52ca2a3d11>`_
- Merge branch 'https-or-http' into develop `f3b63baf1 <https://github.com/ralphbean/bugwarrior/commit/f3b63baf1298f64d95d6f39656520b4261150edd>`_

1.1.4
-----

- Alter default JIRA query to handle situations in which instances do not use the column names we are expecting. `34d99341e <https://github.com/ralphbean/bugwarrior/commit/34d99341e463cbdedd2ed12493c885c3ec771eec>`_
- Merge pull request #213 from coddingtonbear/generalize_jira_query `9ef8f17e3 <https://github.com/ralphbean/bugwarrior/commit/9ef8f17e37105cbc10bb79fc9191b5a3da25de19>`_
- It's a gerund! `5189ef81d <https://github.com/ralphbean/bugwarrior/commit/5189ef81db1d389ecf32e464e13c9fa53c440b9f>`_
- gitlab: handle pagination `3067b32bc <https://github.com/ralphbean/bugwarrior/commit/3067b32bc341008f8a4fab553cb2a115ae2cec01>`_
- gitlab: fix documentation typo `a2f1e87c9 <https://github.com/ralphbean/bugwarrior/commit/a2f1e87c96ac40b8237bc630aeb3d445ec69b437>`_
- gitlab: add a state entry `7790450a3 <https://github.com/ralphbean/bugwarrior/commit/7790450a3cc2eb042325b21f8f3e30eaa2e4a6f0>`_
- gitlab: fill in milestone and update/create time `a37eff259 <https://github.com/ralphbean/bugwarrior/commit/a37eff2596804e0028a1510468e22e7938b5c08f>`_
- Merge pull request #214 from mathstuf/gitlab-pagination `befe0ed46 <https://github.com/ralphbean/bugwarrior/commit/befe0ed4666934c4cbdf97e2910c2fee514f36aa>`_
- Phabricator service is not called phabricator, but phab `df96e346b <https://github.com/ralphbean/bugwarrior/commit/df96e346b70dbc38e65aec68b687da181583d3b6>`_
- Phabricator service: Adding option to filter on users and projects `584b28fc3 <https://github.com/ralphbean/bugwarrior/commit/584b28fc3f8fafa6ec2ade3680ee7602dd9b50d1>`_
- Unified filtering handling `29714c432 <https://github.com/ralphbean/bugwarrior/commit/29714c432e7600b8708a89830acb40870ac534c4>`_
- Fixing a slightly-out-of-date gitlab test. `7174361ab <https://github.com/ralphbean/bugwarrior/commit/7174361ab3bd51ba5e4959dc7d7209cabfa9d1c7>`_
- Adding the documentation for phabricator filtering options. `15a6a43a0 <https://github.com/ralphbean/bugwarrior/commit/15a6a43a0249dc3441e18a7f8aae401839f1478d>`_
- Fix link to remove the browser warning of invalid certificate `77f84855b <https://github.com/ralphbean/bugwarrior/commit/77f84855b09da5af213c1ae7638d61a4d9ba34c2>`_
- Merge pull request #218 from jonan/develop `07ef02dbd <https://github.com/ralphbean/bugwarrior/commit/07ef02dbd7c15026e59780dc743a554b5abf8d59>`_
- Merge pull request #216 from ivan-cukic/develop `1f1f4f00e <https://github.com/ralphbean/bugwarrior/commit/1f1f4f00e72af4bc734690737d4ef0c9a0ebfd5c>`_
- Add tests to MANIFEST.in `a4d643234 <https://github.com/ralphbean/bugwarrior/commit/a4d6432343cdcf1862b87a6d5ea381c8fa9e45c8>`_
- Merge pull request #221 from koobs/patch-1 `42d320a05 <https://github.com/ralphbean/bugwarrior/commit/42d320a0581fe6d7f6cd79cab5460433fac70c1b>`_

1.1.3
-----

- Bugfix for legacy_matching. `b973e925b <https://github.com/ralphbean/bugwarrior/commit/b973e925bdda8da35b5090ff82212ba4a3a8190c>`_

1.1.2
-----

- Make merging in annotations to the task db optional. `52468ac5c <https://github.com/ralphbean/bugwarrior/commit/52468ac5ca2a18aca23fc5fb7733cc9caa6dadfe>`_
- Merge pull request #207 from ralphbean/feature/optional-annotations `9b65f6cf4 <https://github.com/ralphbean/bugwarrior/commit/9b65f6cf47b23852647c0963875c3c7f949d11d9>`_
- Fixup notification error with bad encoding `2348b8ac5 <https://github.com/ralphbean/bugwarrior/commit/2348b8ac5001f1deb83d6400f5dfba2587ed55a0>`_
- Merge pull request #208 from metal3d/develop `e7928d343 <https://github.com/ralphbean/bugwarrior/commit/e7928d343f3d954152f1eb18d79c13335d4b7da5>`_

1.1.1
-----

- Fixes a couple minor typos in service classpaths listed in DeferredImportingDict. `7844a0beb <https://github.com/ralphbean/bugwarrior/commit/7844a0beb0bce92009338327fe3a7c8cc4c78196>`_
- Merge pull request #206 from coddingtonbear/fix_service_classpath `d50486ee6 <https://github.com/ralphbean/bugwarrior/commit/d50486ee6cb7cf2abc68a92bf0fc5247fb58ee51>`_

1.1.0
-----

- Rudimentary support for VersionOne. `c774952e9 <https://github.com/ralphbean/bugwarrior/commit/c774952e9cb189f37ca29629604ec5a150d6b7c5>`_
- Adding working VersionOne implementation.  Fixes #149. `1ee7a01e7 <https://github.com/ralphbean/bugwarrior/commit/1ee7a01e7e30bdb907da28a7c7ff839dab2f1d90>`_
- Collect the OID, too, just in case it might be needed for future API operations. `c0e7c88d3 <https://github.com/ralphbean/bugwarrior/commit/c0e7c88d37c1e3be063d13fb3de21f81b2dcc6d9>`_
- Add story number and priority fields. `a98fb97bf <https://github.com/ralphbean/bugwarrior/commit/a98fb97bf232d6e2e558382534e624a9243ea3b1>`_
- Follow the same pattern as the redmine importer for what to name the project name configuration option. `f5f9ef067 <https://github.com/ralphbean/bugwarrior/commit/f5f9ef067de332ffc1e27339bc4922039ef79016>`_
- Adding documentation for new VersionOnes service. `894bfec02 <https://github.com/ralphbean/bugwarrior/commit/894bfec022ecfe65e73f1745965564832373151d>`_
- Assemble keyring URL in get_keyring_service method; allow blank passwords to be entered. `709bd7036 <https://github.com/ralphbean/bugwarrior/commit/709bd7036cc57ef5fc0567048f0b0f901585b0c2>`_
- There's no reason for this to be a set rather than just a normal tuple. `a43c28386 <https://github.com/ralphbean/bugwarrior/commit/a43c283865cb4935fdedf55ab5c671ee0f95f750>`_
- Merge pull request #150 from coddingtonbear/add_version_one `8297f18d7 <https://github.com/ralphbean/bugwarrior/commit/8297f18d75a039b2fd3254a2430460975c8f2694>`_
- Further limit which tasks are returned to only actionable items. `6e8333e0a <https://github.com/ralphbean/bugwarrior/commit/6e8333e0ac410fa183fa5d1d40b6f826afab07ef>`_
- Merge pull request #152 from coddingtonbear/versionone_tweaks `4da7f2208 <https://github.com/ralphbean/bugwarrior/commit/4da7f2208f481e5e9a6d35c8be810ac141af67e8>`_
- Adding VersionOne link to readme. `4a0ad1779 <https://github.com/ralphbean/bugwarrior/commit/4a0ad1779b947c94fada45b632c7986798581eca>`_
- Merge pull request #153 from coddingtonbear/versionone_in_readme `b4f757f2c <https://github.com/ralphbean/bugwarrior/commit/b4f757f2c3928abc99c507752d0e2ce8fd4b2ab2>`_
- Handle debugging in odd case where uuid doesn't return a task. `b987c9859 <https://github.com/ralphbean/bugwarrior/commit/b987c985994f7daac3849b5b55b717a234b31c7b>`_
- Messy... `0f11061e4 <https://github.com/ralphbean/bugwarrior/commit/0f11061e4c26298137bd66a4a5eb980397cbbfec>`_
- Extract priorities from redmine responses appropriately. `6dccc13c7 <https://github.com/ralphbean/bugwarrior/commit/6dccc13c780dfbdae536a3d35795e70e0073dc43>`_
- Use priority Name instead of id. `89b0195fc <https://github.com/ralphbean/bugwarrior/commit/89b0195fcbd164139e3344728a448c749202041b>`_
- Add a test for new redmine behavior and fix another bug. `4a3960256 <https://github.com/ralphbean/bugwarrior/commit/4a39602563285d7d1a37e6126c5279df3e303ba7>`_
- Merge pull request #155 from ralphbean/feature/redmine-priorities `2a8c1d889 <https://github.com/ralphbean/bugwarrior/commit/2a8c1d889401290e769f691a7c80d3c9023c41cc>`_
- Add a github repo UDA. `d136b9894 <https://github.com/ralphbean/bugwarrior/commit/d136b98945071b2e42f9d5bb3187916be34352b8>`_
- Allow trac scheme to be configurable. `e932b20d6 <https://github.com/ralphbean/bugwarrior/commit/e932b20d661c43c92b64095e5c91e81d9b72cf6a>`_
- Mention the new githubrepo UDA in the docs. `51ac27931 <https://github.com/ralphbean/bugwarrior/commit/51ac27931fc8a139004b49772fe25a19e42221b6>`_
- Add bugzilla bug id as a UDA. `a3dc9aebc <https://github.com/ralphbean/bugwarrior/commit/a3dc9aebc122a691ef3a0772a99e10ef96c10a15>`_
- Document the ignore_cc option. `d74788b50 <https://github.com/ralphbean/bugwarrior/commit/d74788b50153f66a771d3c74286339714067ad52>`_
- Merge pull request #164 from ralphbean/feature/bz-filter `d0e608394 <https://github.com/ralphbean/bugwarrior/commit/d0e608394749d7d514b546e9d8e14eec9e89486b>`_
- Numeric, for sure. `ea50d7107 <https://github.com/ralphbean/bugwarrior/commit/ea50d710787cc75225187db03dc3b5b07d820bc0>`_
- Merge pull request #163 from ralphbean/feature/bz-id-uda `c56ae0bbd <https://github.com/ralphbean/bugwarrior/commit/c56ae0bbdee9fee3e09e0c936ba454d559b8aa19>`_
- Merge pull request #162 from ralphbean/feature/trac-scheme `0e65c59c6 <https://github.com/ralphbean/bugwarrior/commit/0e65c59c608275acd48626c278692a67e56a8793>`_
- Merge pull request #161 from ralphbean/feature/github-updates `7dc3a69e4 <https://github.com/ralphbean/bugwarrior/commit/7dc3a69e43ab1fba32f1e098992b472f8cb14fb4>`_
- Normalize github labels to fit tag syntax `bc04158c1 <https://github.com/ralphbean/bugwarrior/commit/bc04158c1919ccb82041959c2410b7aa410f1a58>`_
- add test `177d69be6 <https://github.com/ralphbean/bugwarrior/commit/177d69be6ec19023422bf167f2c1835c56d184fb>`_
- trac: use CSV downloads if TracXmlRpc is not available `5bc5a768f <https://github.com/ralphbean/bugwarrior/commit/5bc5a768f57e4aac9f0adf4cd8e2715c393a5c08>`_
- Clarify that filtering doesn't work for Bugzilla `f3f800118 <https://github.com/ralphbean/bugwarrior/commit/f3f800118aed84774c40806fec8b536636fce0ff>`_
- Merge pull request #168 from djmitche/bz-docs-fix `c3627304f <https://github.com/ralphbean/bugwarrior/commit/c3627304f1942685d6f389258e20897a16f01efe>`_
- Merge pull request #166 from djmitche/normalize-github-tags `84a084550 <https://github.com/ralphbean/bugwarrior/commit/84a084550ec5933e01c8c6b610b950ca34fa87f1>`_
- Merge pull request #167 from djmitche/trac-csv `8a696a8a2 <https://github.com/ralphbean/bugwarrior/commit/8a696a8a294011c6f8802cd19c88b1176efe9bca>`_
- Only use github issues `821a864dc <https://github.com/ralphbean/bugwarrior/commit/821a864dcdd2ff35fc5383cb41690ece5f0aefc6>`_
- add test `b5b76d5db <https://github.com/ralphbean/bugwarrior/commit/b5b76d5db4fed7ffb43ad70b6ccdf0b8ec9164d1>`_
- remove non-functional optparse usage `51f06c89f <https://github.com/ralphbean/bugwarrior/commit/51f06c89f5a104371e3b95d661b25721ebc6cab6>`_
- VersionOne: Adds support for timebox data and due dates. `2b0609bed <https://github.com/ralphbean/bugwarrior/commit/2b0609bedf9e4b70e1add171c8952e8e28f33433>`_
- Add a --dry-run option `ae66d6ae8 <https://github.com/ralphbean/bugwarrior/commit/ae66d6ae806b12f2b4ddb6fa3a9f68ac4e2e3d73>`_
- Merge pull request #170 from djmitche/issue148 `fe1e1557e <https://github.com/ralphbean/bugwarrior/commit/fe1e1557e954fb951a676736c7bb876077968349>`_
- Allow users to specify a Bugzilla query URL `014f5b60a <https://github.com/ralphbean/bugwarrior/commit/014f5b60a4669b420147f4374f1dfd96e59c4b44>`_
- Merge pull request #172 from djmitche/issue160 `c050b6553 <https://github.com/ralphbean/bugwarrior/commit/c050b6553177dc4cd6ce160bfc4052b73bf74fd0>`_
- Merge pull request #169 from coddingtonbear/add_versionone_timebox_and_due_date `c328c2503 <https://github.com/ralphbean/bugwarrior/commit/c328c2503d2bfc0f493abbc0b845fe797bb067e4>`_
- Better handling for due dates for VersionOne tasks. `cafd926f2 <https://github.com/ralphbean/bugwarrior/commit/cafd926f22268580493efbe19dfb47b631ee9eeb>`_
- Merge pull request #173 from coddingtonbear/add_timezone_support_to_versionone `fb0c8f832 <https://github.com/ralphbean/bugwarrior/commit/fb0c8f8322987ad9e4b30a7d1e30f82c8cfa9de5>`_
- Adding minimal documentation regarding what external packages are required for each service. `0cb81a124 <https://github.com/ralphbean/bugwarrior/commit/0cb81a1240ae67f55e53b9b616513167d29b54bf>`_
- Merge branch 'normalize-github-tags' of git://github.com/djmitche/bugwarrior into develop `634601f7d <https://github.com/ralphbean/bugwarrior/commit/634601f7d42aa8376f00a0ff14f56203cdb7e160>`_
- Fix labels-as-tags test. `85d9a6822 <https://github.com/ralphbean/bugwarrior/commit/85d9a6822b0641b7c36666a7dbd7a2e8550090dd>`_
- Merge pull request #175 from coddingtonbear/add_external_requirements `28c27d006 <https://github.com/ralphbean/bugwarrior/commit/28c27d006cae300283db2fba3026d7b24ea11ff4>`_
- Use os.makedirs for directory creation. `15e537c28 <https://github.com/ralphbean/bugwarrior/commit/15e537c28bb6b180be94991611813265f2b214a6>`_
- Add an option to disable SSL verification for Jira `37354467e <https://github.com/ralphbean/bugwarrior/commit/37354467efc897a09aadf0367ffb29177126856c>`_
- Add doc about jira.verify_ssl `ec8b773a6 <https://github.com/ralphbean/bugwarrior/commit/ec8b773a65c1e6090b2a6b51865a75f73a45cebe>`_
- Merge pull request #179 from mavant/feature/ssl-verify-flag `df19eda63 <https://github.com/ralphbean/bugwarrior/commit/df19eda6329d0a50de9cd5d9eb4edf991426ca50>`_
- Merge pull request #178 from mavant/develop `dbef39509 <https://github.com/ralphbean/bugwarrior/commit/dbef395092f44061687a5b51cdf413a1b5bc96df>`_
- Adding handling for NoneDeref instances returned by VersionOne. `0d0d9bc4d <https://github.com/ralphbean/bugwarrior/commit/0d0d9bc4d1fb29a9fdee3c21f27891ea7e2a9291>`_
- Merge pull request #180 from coddingtonbear/handle_v1_nonederef `e3a959988 <https://github.com/ralphbean/bugwarrior/commit/e3a959988891092b097a9a1b488beafc2e706e84>`_
- Fix 'not empty' filter for string-type UDAs, #181 `e7f2328fc <https://github.com/ralphbean/bugwarrior/commit/e7f2328fc5bee574b6fc51120e1e5026042f5e54>`_
- Merge pull request #182 from bmbove/empty-filter-fix `765b90759 <https://github.com/ralphbean/bugwarrior/commit/765b907595e4f8ffea4185a2a5da04acea5bcb3a>`_
- Show a message to the user in the event that we were unable to perform the operation. `4b0184b6f <https://github.com/ralphbean/bugwarrior/commit/4b0184b6fc6158792c045a3c5750e277e7e1283e>`_
- Merge pull request #183 from coddingtonbear/show_errors_when_unable_to_add `e407d6e85 <https://github.com/ralphbean/bugwarrior/commit/e407d6e8546c77027d947ea2937763af1115bc3f>`_
- Adding a new 'bugwarrior-uda' command that will print a list of UDAs to the console directly. `054e5045c <https://github.com/ralphbean/bugwarrior/commit/054e5045cc58e642731c9a7eefe9a7542eef370c>`_
- Adding a note about how to export UDAs. `64ad46544 <https://github.com/ralphbean/bugwarrior/commit/64ad465449fdd37066cad465c68f85bbcf3e270f>`_
- Also add markers so users will find it easier to know which UDAs were generated by Bugwarrior. `c5f97314c <https://github.com/ralphbean/bugwarrior/commit/c5f97314cdf9ba327a1160f8706541acdfe384a2>`_
- Merge pull request #184 from coddingtonbear/add_uda_export_command `462794241 <https://github.com/ralphbean/bugwarrior/commit/462794241c9ce85a28a1f25fd364d20099dd03bb>`_
- Hack to let task-2.4.x search for url UDAs. `ae3db7d94 <https://github.com/ralphbean/bugwarrior/commit/ae3db7d941d338f9f49b68db57a50af384106768>`_
- Merge pull request #185 from ralphbean/feature/url-hack `a59743514 <https://github.com/ralphbean/bugwarrior/commit/a597435147ad9b0616afc135de3d8e09bb16bf5d>`_
- Typofix. `a9d273637 <https://github.com/ralphbean/bugwarrior/commit/a9d273637c23ff2d0fe23713b1b9e0411e49fae6>`_
- Merge branch 'feature/url-hack' into develop `c01f68359 <https://github.com/ralphbean/bugwarrior/commit/c01f683590d790d60d872138a9919c884d2ff802>`_
- fixed docs for Jira, requirements `7664e1264 <https://github.com/ralphbean/bugwarrior/commit/7664e12645e70b9392b666f36e9ac074c74d0898>`_
- config: add support for XDG paths `feda0993d <https://github.com/ralphbean/bugwarrior/commit/feda0993d852ccb450c4d59312159bb6bf2a311b>`_
- docs: update references to .bugwarriorrc `07148bce5 <https://github.com/ralphbean/bugwarrior/commit/07148bce5cafdf6d69225e71eb14c7c8ce86f16a>`_
- Mention nosetests in the contributing docs. `c1d54e908 <https://github.com/ralphbean/bugwarrior/commit/c1d54e908f82bfe3e719cabfa778252f13e1f645>`_
- README: use https where possible `2f8d2b26c <https://github.com/ralphbean/bugwarrior/commit/2f8d2b26c321ccbe4cfe5840b67c447a2738cedd>`_
- docs: fix a typo `4e94081f0 <https://github.com/ralphbean/bugwarrior/commit/4e94081f04dbbb417cbe30781f9cf285a048fd73>`_
- gitlab: add initial gitlab support `23c1d2491 <https://github.com/ralphbean/bugwarrior/commit/23c1d2491b6441c57c4aea9231089da2db1dfbfb>`_
- gitlab: add docs `4d2dedf5b <https://github.com/ralphbean/bugwarrior/commit/4d2dedf5b43693c085b16f67538f6b536fa98fb8>`_
- gitlab: add tests `8215127cf <https://github.com/ralphbean/bugwarrior/commit/8215127cf626c598889984551461219d866ec6d9>`_
- config: add --flavor option `6af8b6f0f <https://github.com/ralphbean/bugwarrior/commit/6af8b6f0f2c75b720693bfc018d530032506b49f>`_
- Merge pull request #192 from mathstuf/configuration-option `063d03d27 <https://github.com/ralphbean/bugwarrior/commit/063d03d276c027d19137e4f0d45d89dd905578ce>`_
- Merge pull request #190 from mathstuf/xdg-support `ce5b8ffda <https://github.com/ralphbean/bugwarrior/commit/ce5b8ffdaa33ecfee782b71f4f9a3d6cf6bcf23d>`_
- Merge pull request #191 from mathstuf/gitlab-support `ed9af7ff5 <https://github.com/ralphbean/bugwarrior/commit/ed9af7ff599c7a2e5e95846d962d8d52cb094b9a>`_
- config: give a meaningful error message for empty targets `7d910ff29 <https://github.com/ralphbean/bugwarrior/commit/7d910ff2983b81d605a34292275248165571dd47>`_
- gitlab: remove 'username' configuration `060e9da15 <https://github.com/ralphbean/bugwarrior/commit/060e9da15480ba32a0cc6236b114a3815df310c2>`_
- removed requirements, fixed typo `62520981d <https://github.com/ralphbean/bugwarrior/commit/62520981d1bb25b06eb1326ba0179722b8d9fde9>`_
- gitlab: verify SSL certs `52473d6e5 <https://github.com/ralphbean/bugwarrior/commit/52473d6e55adbed613624fc38a54f2e627e4ed3b>`_
- Merge pull request #194 from mathstuf/gitlab-username `b5275da70 <https://github.com/ralphbean/bugwarrior/commit/b5275da70a0c3b82ac5e9c366a6cd355181e4157>`_
- Merge pull request #195 from mathstuf/gitlab-verify-ssl `0e5fd2ff8 <https://github.com/ralphbean/bugwarrior/commit/0e5fd2ff80891748b9d4163f42c3d96eb1222849>`_
- Merge pull request #187 from fradeve/FDV_fix_jira_docs `35ad25fe3 <https://github.com/ralphbean/bugwarrior/commit/35ad25fe35d73ded52280bcf9c6c262d220d7ad2>`_
- Merge pull request #193 from mathstuf/empty-targets `d170615d3 <https://github.com/ralphbean/bugwarrior/commit/d170615d3b26e3e488e0dd36e9e66a3d80e5709c>`_
- targets: ignore notifications section as well `49d95f9eb <https://github.com/ralphbean/bugwarrior/commit/49d95f9eb68a60567811660bf20642aa56d2eda0>`_
- db: fix missing argument `4c7e84e1b <https://github.com/ralphbean/bugwarrior/commit/4c7e84e1bdf79e43cb8402085edb3c8c3d7cc20e>`_
- Merge pull request #196 from mathstuf/ignore-notifications `2ce32161c <https://github.com/ralphbean/bugwarrior/commit/2ce32161cb197ec24386dcb4a1a61281506cca64>`_
- Merge pull request #197 from mathstuf/fix-missing-argument `0e9d0c6a5 <https://github.com/ralphbean/bugwarrior/commit/0e9d0c6a5cba177762073fd7dde8d5c22799222d>`_
- github: add support for OAuth2 authentication `7f96476ca <https://github.com/ralphbean/bugwarrior/commit/7f96476ca72ff84c3ec8650f508b30eea5d9d5f4>`_
- bitbucket: allow filtering repos `74b9ded52 <https://github.com/ralphbean/bugwarrior/commit/74b9ded52ff325cda990d7972a30c29d6610e4b0>`_
- bitbucket: fix url logic `4a327ab3f <https://github.com/ralphbean/bugwarrior/commit/4a327ab3f9eb1697b55e3aae25300a09f505b6fb>`_
- bitbucket: support fetching pull requests `970e20bf7 <https://github.com/ralphbean/bugwarrior/commit/970e20bf75d73a59739ed78615456a6417f022fa>`_
- bitbucket: prefer https `8725635b0 <https://github.com/ralphbean/bugwarrior/commit/8725635b09aefc81b749f5ba4064b99bea384d36>`_
- Merge pull request #199 from mathstuf/github-oauth `3e02be4e3 <https://github.com/ralphbean/bugwarrior/commit/3e02be4e349be14782133182edaf998b8e36da12>`_
- Merge pull request #200 from mathstuf/bitbucket-filter-repo `408421ec2 <https://github.com/ralphbean/bugwarrior/commit/408421ec2c520481bf09c3e3cdb73f12eb549032>`_
- Defer importing services until they are needed. `63d1a8365 <https://github.com/ralphbean/bugwarrior/commit/63d1a8365c50519842c90eb7ecfbb26b95722cc8>`_
- Add some tests for importability. `c07481093 <https://github.com/ralphbean/bugwarrior/commit/c074810932bce68fc1cb98d0df430f61b8c68c9b>`_
- Merge pull request #203 from ralphbean/feature/dynamic-services `09105b029 <https://github.com/ralphbean/bugwarrior/commit/09105b029f503ae2f71c22539c7bd4c2648596a0>`_
- (trac) Fix misquote of "@" character. `bc1d0421b <https://github.com/ralphbean/bugwarrior/commit/bc1d0421b9d6623f9a18ff28077e005d85d3c358>`_
- (trac) support both xmlrpc and the other way. `0365275fd <https://github.com/ralphbean/bugwarrior/commit/0365275fdb437568b563000484ebb9e72018154d>`_
- It's a shame that twiggy doesn't handle encodings gracefully.  Bad choice of a logging lib, @ralphbean. `e3442f517 <https://github.com/ralphbean/bugwarrior/commit/e3442f517cd27679f0caa981915f842557a2808d>`_
- Add uuid for debuggery. `671be26a1 <https://github.com/ralphbean/bugwarrior/commit/671be26a110c4d86c83421ee3cdea5204eded71a>`_

1.0.2
-----

- Fix dep typo. `bd53a4c73 <https://github.com/ralphbean/bugwarrior/commit/bd53a4c738f52cd5b85bbdfff77112db99712610>`_

1.0.1
-----

- Elaborate on github.username and github.login. `06dfee567 <https://github.com/ralphbean/bugwarrior/commit/06dfee567e05b625be8dc9014df00b4b914e0e9e>`_
- This definitely requires taskw.  Fixes 146. `7cf09804b <https://github.com/ralphbean/bugwarrior/commit/7cf09804b43cc16d2bb77dc7419afafb41e9937b>`_
- Setup logging before we check the config. `bce65c0c8 <https://github.com/ralphbean/bugwarrior/commit/bce65c0c806cff9b9c88eed08fd7e8591c23ebb9>`_
- Reorganize the way docs are shipped.. `027f05c63 <https://github.com/ralphbean/bugwarrior/commit/027f05c6349c29ccb0ec06d51a7dd8641e04be7b>`_

1.0.0
-----

- Clock how long each target takes. `4a580b722 <https://github.com/ralphbean/bugwarrior/commit/4a580b722f7d5c9b8970071de038ab50a840c625>`_
- Pull requests should honour include and exclude filters too `129fd40c3 <https://github.com/ralphbean/bugwarrior/commit/129fd40c340f729ebf5ad88ec8c4bb59c9138d84>`_
- Off by one `b67cdccf2 <https://github.com/ralphbean/bugwarrior/commit/b67cdccf2d97cab94bc2ca5af5839215da064b24>`_
- style(github): cleanup `fb3dbb422 <https://github.com/ralphbean/bugwarrior/commit/fb3dbb422616c3af4be83a7d096824fe8e189b5e>`_
- Merge pull request #91 from do3cc/repo_filter_for_prs `ab1a44354 <https://github.com/ralphbean/bugwarrior/commit/ab1a4435498aa478b3b2f4db39f8af29cace144d>`_
- Significant bugwarrior refactor. `182c0ddcd <https://github.com/ralphbean/bugwarrior/commit/182c0ddcd4fc630a242d5cb0d1fc122f3b2ce1a9>`_
- Testing and cleanup of bugwarrior refactor. `cde5c2e4d <https://github.com/ralphbean/bugwarrior/commit/cde5c2e4d07d8d89abbd29a055c397446e514911>`_
- Adding tests. `09685d671 <https://github.com/ralphbean/bugwarrior/commit/09685d6714764e10fff1ed4808ce9b68ab119462>`_
- Re-adding URL shortening via Bit.ly. `179a4c4f5 <https://github.com/ralphbean/bugwarrior/commit/179a4c4f5f8397043374400fcc2fab2af0ce72c7>`_
- Fixing two PEP-8 failures. `2a2f4f858 <https://github.com/ralphbean/bugwarrior/commit/2a2f4f858613e6098976dc408d99b6978e46aa50>`_
- Updating a slightly out-of-date line in the readme. `5d6af8f18 <https://github.com/ralphbean/bugwarrior/commit/5d6af8f18a4cff14f5e547ad11e22c3e5ed1b972>`_
- Don't declare tasks different if the user has modified the priority locally. `0596653b7 <https://github.com/ralphbean/bugwarrior/commit/0596653b7d3706544a6879ce1021d295c96092ab>`_
- Careful for the default locale here... \ó/ `bbf5e29b2 <https://github.com/ralphbean/bugwarrior/commit/bbf5e29b27ad5c49cc20ee8cec3a5939a1b6a381>`_
- Strip links when doing legacy comparisons. `e29f5c612 <https://github.com/ralphbean/bugwarrior/commit/e29f5c612006a936084db1f47e8eb6d617528cab>`_
- Pass along details of the MultipleMatches exception. `b64169bd9 <https://github.com/ralphbean/bugwarrior/commit/b64169bd954843d4a7f532f6acd1ecae0acc2bfb>`_
- Proceed along happily if taskwarrior shellout fails at something. `595b77850 <https://github.com/ralphbean/bugwarrior/commit/595b7785052eba5dec734c8c4d7426f069800ffc>`_
- Misc fixes to the bugzilla service. `48eb4c4ed <https://github.com/ralphbean/bugwarrior/commit/48eb4c4ed8f4767a2eefd140b8341ff74b64c577>`_
- Misc fixes to the trac service. `fd18dd656 <https://github.com/ralphbean/bugwarrior/commit/fd18dd65698cf26c2cbf8093f061e55a4143bb18>`_
- Bugfix. `44ed534a6 <https://github.com/ralphbean/bugwarrior/commit/44ed534a6cad6796b55dc6c4b23957c5a43f0dc8>`_
- Removing EXPERIMENTAL.rst. `d52327f0c <https://github.com/ralphbean/bugwarrior/commit/d52327f0ca27094cf90eed66c0f21a27bf240363>`_
- Adding a couple clarification docstrings. `6df94a864 <https://github.com/ralphbean/bugwarrior/commit/6df94a8643105f02a6755d4f4196c19c206220f4>`_
- Let's actually explain how this works. `0dfd5cdb0 <https://github.com/ralphbean/bugwarrior/commit/0dfd5cdb0967ee4bfbd80a014f95b3b7bc4e5945>`_
- Adding myself to contributors list. `af6585053 <https://github.com/ralphbean/bugwarrior/commit/af6585053ede20bd62453af973d1c97f5d7f5481>`_
- Converting from str to six.text_type. `b442d9691 <https://github.com/ralphbean/bugwarrior/commit/b442d9691d1ab903364ccc5619dd2ff4d4095e4d>`_
- Fixing error handling such that processing is aborted if there is a single failure. `c96ef590e <https://github.com/ralphbean/bugwarrior/commit/c96ef590e398756bd21ad51319bc70db3247200b>`_
- Improve logging during task-db manipulation. `eb53716b0 <https://github.com/ralphbean/bugwarrior/commit/eb53716b03898aa8774597cc209e8188dfddb5ca>`_
- Improve bitbucket error message. `8059b11a4 <https://github.com/ralphbean/bugwarrior/commit/8059b11a4602791a989ae64095cafc66fc9ddfd7>`_
- Typofix. `57462968b <https://github.com/ralphbean/bugwarrior/commit/57462968b8d5ad0cd5f2c22d5ee0122da91037db>`_
- Check specifically for pending and waiting tasks. `324de2944 <https://github.com/ralphbean/bugwarrior/commit/324de2944a41868e3ae5cc157510b92a241a11f0>`_
- Only remove existing uuids if they are found. `2b09d2f35 <https://github.com/ralphbean/bugwarrior/commit/2b09d2f357835e3a89591768a532f2fccb9796fc>`_
- Log a little more here. `371622be1 <https://github.com/ralphbean/bugwarrior/commit/371622be1c6b69c148ddd524700b1e1b10cfc589>`_
- Update UDAS documentation to properly describe the data structure in use. `23882caf3 <https://github.com/ralphbean/bugwarrior/commit/23882caf3228d0158724b061499b703236211076>`_
- Change service-defined UDAs message to not imply necessity. `cf78e6884 <https://github.com/ralphbean/bugwarrior/commit/cf78e6884683f9ea9b9998c44994295b88ea7d16>`_
- Confining myself to 80 chars. `c5408d938 <https://github.com/ralphbean/bugwarrior/commit/c5408d938f85e1fc665cc0cb5b83c461a09e21c7>`_
- Restrict description matches during check for managed tasks to tasks that are not completed; move managed task gathering into a separate function. `a1c17a6a2 <https://github.com/ralphbean/bugwarrior/commit/a1c17a6a29f9336cc70c18f1b159f19c5e85bb59>`_
- Read config file in as unicode to allow one to specify tags containing non-ascii characters. `2b2b6823c <https://github.com/ralphbean/bugwarrior/commit/2b2b6823c5720b6639dce38de59512e2dafb88fc>`_
- Adding option allowing one to specify tags that will be automaically added to all incoming issues of this type. `7e78f7506 <https://github.com/ralphbean/bugwarrior/commit/7e78f7506183770fda9bfb54ed75d97db9b871fe>`_
- Updating and fixing documentation. `79b322036 <https://github.com/ralphbean/bugwarrior/commit/79b322036574ba016b4db61037317b5010f3e1d6>`_
- Adding option allowing one to import github labels as tags. `1f2cbf8f6 <https://github.com/ralphbean/bugwarrior/commit/1f2cbf8f699f2feb30bc80810daa8654f83fc6ce>`_
- Merge pull request #93 from coddingtonbear/refactor_bugwarrior `8d0dd7ac1 <https://github.com/ralphbean/bugwarrior/commit/8d0dd7ac19aa463514a079a3e8a7596412893d28>`_
- Merge pull request #94 from coddingtonbear/add_tags_option `64e6b26fe <https://github.com/ralphbean/bugwarrior/commit/64e6b26fea2fe03d64b74245f7c8e4cff472fc2e>`_
- Merge pull request #95 from coddingtonbear/add_github_labels `b83864c22 <https://github.com/ralphbean/bugwarrior/commit/b83864c228cb670789410faff1c10a43ce132433>`_
- Avoid false positive in tasks_differ. `3b5be9a72 <https://github.com/ralphbean/bugwarrior/commit/3b5be9a727733d00d496f519051a078484ea7ba3>`_
- Include just the description here. `e03fe0b23 <https://github.com/ralphbean/bugwarrior/commit/e03fe0b236f12438ba89f83a823517af6f317583>`_
- Support multiple UNIQUE_KEYs per service. `fdfecbf86 <https://github.com/ralphbean/bugwarrior/commit/fdfecbf8634e4e26ab73fb99a0b97ef33635fce2>`_
- Use the TYPE as a second unique key for github issues. `cccbe7da3 <https://github.com/ralphbean/bugwarrior/commit/cccbe7da3265d76e6a59a62498f9cc9fee560f9e>`_
- Stop duplicating github pull requests. `3abdc9d2a <https://github.com/ralphbean/bugwarrior/commit/3abdc9d2af3f3fc92f61607d8e594104df899070>`_
- Break out and fix "merge_annotations" `466cfa2df <https://github.com/ralphbean/bugwarrior/commit/466cfa2df4d03dfd3af303679fb42f488680ba0f>`_
- Initial refactoring of ActiveCollab3 integration `dc18c30b9 <https://github.com/ralphbean/bugwarrior/commit/dc18c30b9d6b4b7f1c6eadab8610e0d7fe8e1891>`_
- Rename ActiveCollab3 to ActiveCollab `143f68513 <https://github.com/ralphbean/bugwarrior/commit/143f685138b71bc718abed715cad1dd6a6960b52>`_
- Resolve merge `ee02377df <https://github.com/ralphbean/bugwarrior/commit/ee02377dfb7865b8d971597922a0fd3b8ff4621c>`_
- More search and replace `0bb531388 <https://github.com/ralphbean/bugwarrior/commit/0bb531388f79df963735c562fb98993651e1e395>`_
- Clean up due dates, permalinks, misc `aabb28e3c <https://github.com/ralphbean/bugwarrior/commit/aabb28e3c7fc3c81bb96fbd4a593a2e8cc8a6dfb>`_
- Store the parent task id for subtasks `8590e4a82 <https://github.com/ralphbean/bugwarrior/commit/8590e4a82d6816708486740836a492e91f50fa1a>`_
- Merge pull request #96 from kostajh/refactor_bugwarrior_ac3 `833f7c5c4 <https://github.com/ralphbean/bugwarrior/commit/833f7c5c4863a1433ff7a64fb29ca4eb2ffb4e0b>`_
- Start up a new hacking doc. `9a2b8da28 <https://github.com/ralphbean/bugwarrior/commit/9a2b8da28cad39ca9625c0f3e76320f930f7f52d>`_
- Ignore eggs. `0784be364 <https://github.com/ralphbean/bugwarrior/commit/0784be3645cff99db4709de84b0ca43b7c2f56f4>`_
- Add a phabricator service. `74072bda2 <https://github.com/ralphbean/bugwarrior/commit/74072bda24f1fe4ae6055e34ff80ab2417d8c22e>`_
- Initial work on adding a pre_import hook `4a1304a43 <https://github.com/ralphbean/bugwarrior/commit/4a1304a4342c5e0afc173ffa33f23d9eedfa1840>`_
- Merge pull request #99 from kostajh/hooks `17f4f5ff1 <https://github.com/ralphbean/bugwarrior/commit/17f4f5ff1019fdf9eafe028acdef6fb0c5deca6f>`_
- Use FOREIGN_ID for task matching instead of PERMALINK `3ec1e206e <https://github.com/ralphbean/bugwarrior/commit/3ec1e206edfe9af6049f0e266d21fe6de00dbfbd>`_
- Initial work on Travis CI `a5e6f4224 <https://github.com/ralphbean/bugwarrior/commit/a5e6f4224850c8824fb7a2d8c40d063830449edd>`_
- Remove IRC for now `4fa9a503d <https://github.com/ralphbean/bugwarrior/commit/4fa9a503d3470d0d6399b77eed07cebbd78ec9eb>`_
- Install some modules `a1736bf04 <https://github.com/ralphbean/bugwarrior/commit/a1736bf04333c616acb9d82caffae13e07d07469>`_
- Fix jira-python reference `85710f6ea <https://github.com/ralphbean/bugwarrior/commit/85710f6eaae65eb0fa0c43cf64fcf5b133a78cfe>`_
- Merge pull request #101 from kostajh/develop `102fb6073 <https://github.com/ralphbean/bugwarrior/commit/102fb60735d618c06967dc242aa1dc4141208cf1>`_
- Merge pull request #102 from kostajh/travis `dd785d39f <https://github.com/ralphbean/bugwarrior/commit/dd785d39f43b8aea56c768de2d6d550d8e0bccde>`_
- Only use this identifier. `8812b94bb <https://github.com/ralphbean/bugwarrior/commit/8812b94bb0ede6f9b7d35071182f1f3698f2ba86>`_
- Add irc notifications to travis config. `c0073bf62 <https://github.com/ralphbean/bugwarrior/commit/c0073bf62b78c70f556186f74670b84a6e064da5>`_
- Fix failing test for activecollab `41cc4580a <https://github.com/ralphbean/bugwarrior/commit/41cc4580a010a98c6fdfeddcd59fcde31be121ec>`_
- Merge branch 'develop' of https://github.com/ralphbean/bugwarrior into activecollab-test `878a5af3c <https://github.com/ralphbean/bugwarrior/commit/878a5af3c35f6fd0f48315a70d6517a9508f98db>`_
- Merge pull request #103 from kostajh/activecollab-test `ee2b4e2f3 <https://github.com/ralphbean/bugwarrior/commit/ee2b4e2f3840f3716d7b29931b63e502bc05668c>`_
- Fix identification of matching tasks by UDA. `f01159934 <https://github.com/ralphbean/bugwarrior/commit/f011599349f1634714a6b877e3fc5ffacf6c14ff>`_
- PEP-8/style fixes. `307069f5c <https://github.com/ralphbean/bugwarrior/commit/307069f5c619ef514ecfd6ec8363e8d97d660d7f>`_
- Merge pull request #104 from coddingtonbear/fix_local_uuid_matching_keys `968b02747 <https://github.com/ralphbean/bugwarrior/commit/968b027474122746ef9648df7ebb9a5e62c01c65>`_
- Merge pull request #105 from coddingtonbear/fix_pep8_errors `9eb3f6d10 <https://github.com/ralphbean/bugwarrior/commit/9eb3f6d10c77275f5106251bf800f1f1dc56242b>`_
- Gather a couple of additional fields from github while we're up there. `13db46fae <https://github.com/ralphbean/bugwarrior/commit/13db46fae37a698fc5a982bd073dbfa00b1482c7>`_
- Merge pull request #106 from coddingtonbear/github_description `496f881e9 <https://github.com/ralphbean/bugwarrior/commit/496f881e97b9ebd17323ae43e690487f3f92416e>`_
- Handle JIRA priority slightly more gracefully. `277a8850a <https://github.com/ralphbean/bugwarrior/commit/277a8850a3656b170799116aaea241b2f18041d2>`_
- Merge pull request #108 from coddingtonbear/handle_jira_priority_more_gracefully `3008ce157 <https://github.com/ralphbean/bugwarrior/commit/3008ce157b059102ffc19df58606382c7c1123f1>`_
- Adding JIRA's 'description' field to stored task data. `715a7dfc0 <https://github.com/ralphbean/bugwarrior/commit/715a7dfc0726f5e34de78307bebab4ba39b67fa4>`_
- Fixing ability to pull-in annotations; updating readme. `1be6dc037 <https://github.com/ralphbean/bugwarrior/commit/1be6dc03750c80c79f09df00fd72ad5b7330b851>`_
- Merge pull request #109 from coddingtonbear/jira_enhancements `0aa464a50 <https://github.com/ralphbean/bugwarrior/commit/0aa464a5033acaf2b07038277787640f0498cfe3>`_
- Use the pyac library for calling ActiveCollab. Tests need work. `3eda81dc2 <https://github.com/ralphbean/bugwarrior/commit/3eda81dc2eeda46a101cdeb21b9bc43041bf16bb>`_
- Convert body text to markdown `db3f6dff7 <https://github.com/ralphbean/bugwarrior/commit/db3f6dff72345c0a6c760ab6e0e670e5301be22d>`_
- Pull comments from tasks in as annotations. (work in progress) `875bc4ab1 <https://github.com/ralphbean/bugwarrior/commit/875bc4ab1c26852e612b02c07cbc30cd6dcd032d>`_
- Implement get_annotations(). Try to fix tests. `cd95e1da4 <https://github.com/ralphbean/bugwarrior/commit/cd95e1da46c72bb7da66b581afb8274287cb11e0>`_
- Install required python modules `4c2aafea9 <https://github.com/ralphbean/bugwarrior/commit/4c2aafea969e637fab1c38f66c3ab7271da1decf>`_
- Fix test case for pypandoc conversion. Pass annotations to TW for test. `129037c88 <https://github.com/ralphbean/bugwarrior/commit/129037c88b2944780a7178d0ce88c2a14eea0381>`_
- PEP8 `79488f4a8 <https://github.com/ralphbean/bugwarrior/commit/79488f4a8a4d42572852687e6964cf359b25f002>`_
- Kill off dep information if present. `44421dc93 <https://github.com/ralphbean/bugwarrior/commit/44421dc93d851c59fa4a08923d39951a4140e297>`_
- Move from bitly over to da.gd.  It is free software. `383b55cac <https://github.com/ralphbean/bugwarrior/commit/383b55cac63aa44f0c88e278b29e4ed252067191>`_
- Install pandoc `be94dbb89 <https://github.com/ralphbean/bugwarrior/commit/be94dbb89a6a1f64d5c389525e0bfd04b52570ac>`_
- Update jira python module `5fd48177c <https://github.com/ralphbean/bugwarrior/commit/5fd48177c5ec8989d5a7b0b931a1d9695c600f73>`_
- Install latest stable of taskwarrior `689ed3d01 <https://github.com/ralphbean/bugwarrior/commit/689ed3d01e997b5b56ff539d1a96660360b38e4f>`_
- Install libuuid `a3f650ef3 <https://github.com/ralphbean/bugwarrior/commit/a3f650ef38d3391780f21f21d13705d8b052fbbe>`_
- Wrong packagename, try uuid-dev `697d1a1b0 <https://github.com/ralphbean/bugwarrior/commit/697d1a1b0c524357c0b031dfae112e961d2b8ca6>`_
- cd back to build dir. `daaf5d3bd <https://github.com/ralphbean/bugwarrior/commit/daaf5d3bda2cdc86665befc7625dc05efb84dc36>`_
- Add in the Travis CI status images `be19334e6 <https://github.com/ralphbean/bugwarrior/commit/be19334e65b48802e308daafbf7ba3c2e724ace1>`_
- Hmm, let's fix that table. `d46affcff <https://github.com/ralphbean/bugwarrior/commit/d46affcffec9e0c3aab1dafb02f9206e437539ed>`_
- Try to sanitize strings before logging here.  Twiggy freaks out in some cases. `883b3abbf <https://github.com/ralphbean/bugwarrior/commit/883b3abbfdeb882e35a6b3671d95ba70a4ccfaf3>`_
- Github's API sometimes returns a troublesome dict here. `21a08f09b <https://github.com/ralphbean/bugwarrior/commit/21a08f09b3b17af7c1975ec1e851cba0140c9400>`_
- A little more debugging. `945099b9f <https://github.com/ralphbean/bugwarrior/commit/945099b9f9f0fec04605d1a119066bd1308ed299>`_
- Handle some conversion cases to minimize erroneous "diffs" `89a82ebc0 <https://github.com/ralphbean/bugwarrior/commit/89a82ebc0cb075b782504b4b3f1028c49f5b9b4c>`_
- Sometimes, also, this is None. `15f678ea0 <https://github.com/ralphbean/bugwarrior/commit/15f678ea019dc8e66ba09c6da62163d562cc1c63>`_
- Fixing various test failures that are all my fault. `f844a1f3a <https://github.com/ralphbean/bugwarrior/commit/f844a1f3a51c5472889589e8ad5a3145b29f3fe7>`_
- Also gather issues directly-assigned to a user, regardless of whether the originating repository is owned by the user. `c62dbc0e2 <https://github.com/ralphbean/bugwarrior/commit/c62dbc0e27f3eafd3b2ed8c210cb5c42d68f0596>`_
- Add a development mode flag. `8187b5776 <https://github.com/ralphbean/bugwarrior/commit/8187b5776cdb3b09bfba317eee772f95073335b1>`_
- Use a PID lockfile to prevent multiple bugwarrior processes from running simultaneously on the same repository.  Fixes #112. `c4de7f030 <https://github.com/ralphbean/bugwarrior/commit/c4de7f030671932a8a2ab461fbc147e3bbc46005>`_
- Updating an inaccurate docstring. `fe54aa088 <https://github.com/ralphbean/bugwarrior/commit/fe54aa088426803116b7ec74a01f75afe557d274>`_
- Merge pull request #116 from coddingtonbear/issue_112 `a9519a8b8 <https://github.com/ralphbean/bugwarrior/commit/a9519a8b8f6e6ff3382aad7300cb218db0d9a5ac>`_
- Merge pull request #115 from coddingtonbear/add_development_mode_flag `7a4dd8d0e <https://github.com/ralphbean/bugwarrior/commit/7a4dd8d0e798f544f27b1914ce3c0bc2fe92f9cd>`_
- Merge pull request #114 from coddingtonbear/gather_directly_assigned_issues `286e92a46 <https://github.com/ralphbean/bugwarrior/commit/286e92a469d4112c624157c35f5649b5054f0b2c>`_
- Merge pull request #113 from coddingtonbear/fix_tests_apr `4d698561a <https://github.com/ralphbean/bugwarrior/commit/4d698561ad4d33acd28b4d87a72522e21119bbfc>`_
- Merge pull request #111 from kostajh/activecollab-enhancements `26d8380e8 <https://github.com/ralphbean/bugwarrior/commit/26d8380e83b254e6cefbac74422ee14120de5f00>`_
- Older versions of lockfile don't support timeout in the context manager.. unfortunately.  :( `9cbf0e5e4 <https://github.com/ralphbean/bugwarrior/commit/9cbf0e5e433971f8d3d4f398b0fbd5c613596ac0>`_
- Make activecollab optional (mostly due to the pandoc dep). `f3166d378 <https://github.com/ralphbean/bugwarrior/commit/f3166d378f4aa9286838dc7ee182084bccad84d5>`_
- Add new UDA handling; use task object journaling instead of checking for changes manually. `71e0bea70 <https://github.com/ralphbean/bugwarrior/commit/71e0bea705f3a1f83234d36fe14ae0cbc3d05392>`_
- Removing now-unncessary function for finding task changes. `f6d64b66b <https://github.com/ralphbean/bugwarrior/commit/f6d64b66bd0c948a6c238fd0de08f38cbc169410>`_
- Always add timezone information to parsed datetimes; allow one to specify a default timezone. `ba2899335 <https://github.com/ralphbean/bugwarrior/commit/ba2899335cd182c759f800ec865a73b9451f218b>`_
- Do not attempt to use task methods for new tasks. `3817537df <https://github.com/ralphbean/bugwarrior/commit/3817537dfe2850571ba7b28340630fff6d0de716>`_
- Make sure that an array exists always. `4f03bb43c <https://github.com/ralphbean/bugwarrior/commit/4f03bb43c87624ca3a418156768e3db7071334f4>`_
- Adding arbitrary timezone information to test datetimes. `595f4544e <https://github.com/ralphbean/bugwarrior/commit/595f4544ecb2ed6ab3264effc8c3ff4ec1a72517>`_
- Adding timezone information to github test. `5e158c9f7 <https://github.com/ralphbean/bugwarrior/commit/5e158c9f76d087af543c627c1c14ea7cbc7c8a18>`_
- Convert incoming annotations to strings. `a3acc1da4 <https://github.com/ralphbean/bugwarrior/commit/a3acc1da4a6cf36acfe70650aa6883f2c2251c1f>`_
- Merge pull request #119 from coddingtonbear/always_timezones_always `a4a745c38 <https://github.com/ralphbean/bugwarrior/commit/a4a745c383ff37c5b61fd240c68ee2eefb4f7ba7>`_
- Merge remote-tracking branch 'upstream/develop' into bugwarrior_marshalling `367801ea5 <https://github.com/ralphbean/bugwarrior/commit/367801ea50502defebb624fa87a046a7de775d69>`_
- Report which fields have changed when updating a task. `8d19b6edc <https://github.com/ralphbean/bugwarrior/commit/8d19b6edcc7c43803014f41d2bfdd9ee322cb5d6>`_
- Github milestones are integers. `525add3bd <https://github.com/ralphbean/bugwarrior/commit/525add3bdc4fc09985cd2ecde1ce09be2e445c1c>`_
- And so it begins. `841698744 <https://github.com/ralphbean/bugwarrior/commit/84169874484c51a00e321647289d8b5b2a57a825>`_
- Create sphinx (read-the-docs compatible) docs for Bugwarrior. `e981cc2cb <https://github.com/ralphbean/bugwarrior/commit/e981cc2cbea5a33586bd80bf5cd46a4390be5299>`_
- Merge pull request #120 from coddingtonbear/hor_em_akhet `8ce1c0227 <https://github.com/ralphbean/bugwarrior/commit/8ce1c0227f0f9a440eeee498786c3dc7713e667f>`_
- Link to rtfd. `61f9070a2 <https://github.com/ralphbean/bugwarrior/commit/61f9070a2b04900536c00c6404875b3d7bac281f>`_
- Link common configuration options explicitly. `0e13c4bed <https://github.com/ralphbean/bugwarrior/commit/0e13c4bede618e9feaaf70ace2e8098a4d3b9707>`_
- Merge pull request #121 from coddingtonbear/make_common_options_explicit `7047c354b <https://github.com/ralphbean/bugwarrior/commit/7047c354baba6e7db3764c6da9e16e6566d23583>`_
- Merge branch 'develop' into bugwarrior_marshalling `2c811b88c <https://github.com/ralphbean/bugwarrior/commit/2c811b88c1131e5c0dea662f24342b464d27f775>`_
- Generalize field templating logic to allow overriding the generated value of any field. `baf15abd9 <https://github.com/ralphbean/bugwarrior/commit/baf15abd9be1a90bbd5f202ba5f58418a51f5cf6>`_
- Updating documentation to link to field templates rather than description templates. `ffad15b9b <https://github.com/ralphbean/bugwarrior/commit/ffad15b9b9507b3b242fe93fd7104041de4fe587>`_
- ActiveCollab Service: Make dates timezone aware, and default to US/Eastern. If users request a change we can add this as a config option `de34d36e9 <https://github.com/ralphbean/bugwarrior/commit/de34d36e9bff968a9e37dbd83d81639542245221>`_
- Merge pull request #124 from kostajh/develop `572faf9fa <https://github.com/ralphbean/bugwarrior/commit/572faf9fa643e99e1eb0ba1acbdd2c64db665378>`_
- Merge pull request #122 from coddingtonbear/generalize_template_handling `259c75ed4 <https://github.com/ralphbean/bugwarrior/commit/259c75ed4b46e1c96963018959a560be3e5622e6>`_
- Add new UDA handling; use task object journaling instead of checking for changes manually. `5ff726337 <https://github.com/ralphbean/bugwarrior/commit/5ff726337340c79ba1dc3ee3c19eb58d7d6fe3e2>`_
- Removing now-unncessary function for finding task changes. `cf2502559 <https://github.com/ralphbean/bugwarrior/commit/cf25025591a755c2ab0ce43421240bb895de0e09>`_
- Do not attempt to use task methods for new tasks. `f7765ef7c <https://github.com/ralphbean/bugwarrior/commit/f7765ef7cc5faac86d3ce2d25daa60d87e14611e>`_
- Make sure that an array exists always. `fbbaa2661 <https://github.com/ralphbean/bugwarrior/commit/fbbaa26610aca2a5e7207cb632b381fe3fb52d3d>`_
- Convert incoming annotations to strings. `82c36e994 <https://github.com/ralphbean/bugwarrior/commit/82c36e9948beb0ac8e1bf268428dd54e7195b0c1>`_
- Report which fields have changed when updating a task. `f8d3b2599 <https://github.com/ralphbean/bugwarrior/commit/f8d3b259927891901a3149392df6475577b8aa04>`_
- Github milestones are integers. `eb2247af7 <https://github.com/ralphbean/bugwarrior/commit/eb2247af71ee62c742a94e897d737c187374a000>`_
- Nope.  That's numeric... `021e59dac <https://github.com/ralphbean/bugwarrior/commit/021e59dac8c15fd9afe8da742b2640df3014dcc2>`_
- Merge pull request #118 from coddingtonbear/bugwarrior_marshalling `92fdb5de1 <https://github.com/ralphbean/bugwarrior/commit/92fdb5de10bb212fbae3e90ead899c4824866ab2>`_
- Allow one to specify tags using templates, too. `62f3f0581 <https://github.com/ralphbean/bugwarrior/commit/62f3f0581f03db9ee343860ea46ac0675770dab9>`_
- Fixes a broken activecollab test. `cc7ed66ac <https://github.com/ralphbean/bugwarrior/commit/cc7ed66ac548d77c0c31e259b9984e2ead128c59>`_
- Merge pull request #127 from coddingtonbear/fix_activecollab_test `d3c4e7d98 <https://github.com/ralphbean/bugwarrior/commit/d3c4e7d986477d981bd3ddc8da0699732d9cd3d0>`_
- Merge pull request #126 from coddingtonbear/tag_templates `12e37342a <https://github.com/ralphbean/bugwarrior/commit/12e37342a2ea3a9ca3a582d6beca39ecf99578b7>`_
- Add a failing test for db.merge_left. `c50fce5b8 <https://github.com/ralphbean/bugwarrior/commit/c50fce5b85ba4424cf162bd6efdef02e99e50bf8>`_
- Static fields. `14dbcff0e <https://github.com/ralphbean/bugwarrior/commit/14dbcff0e2ee4cd439439d9c0cea8c4ab88f7829>`_
- WIP `502f2789a <https://github.com/ralphbean/bugwarrior/commit/502f2789abbc15fd0efa4cb9660f0ae1ef069055>`_
- Update docs and test `e3a4af4c0 <https://github.com/ralphbean/bugwarrior/commit/e3a4af4c012172a32a9755d08aa0a023fcdb433a>`_
- Project ID is a string `b964e4679 <https://github.com/ralphbean/bugwarrior/commit/b964e46799ba0a41a0dab7a14a2b54d84130a30c>`_
- Use six `b5db5d0bb <https://github.com/ralphbean/bugwarrior/commit/b5db5d0bbdc00897de21e58903371ef088e916ff>`_
- Set issue Label as a UDA rather than a task. Remove unnecessary use of six.text_type(). Set created on as a date, not a string. And fix the tests! `96182a4d9 <https://github.com/ralphbean/bugwarrior/commit/96182a4d97d18fec415d09c94b7bdf2fb1766ce0>`_
- Merge pull request #128 from kostajh/activecollab-refactor `1e5489468 <https://github.com/ralphbean/bugwarrior/commit/1e5489468577d37b757e68d648246e0c6cedfdee>`_
- Make pull requests a top priority. `79b7d3194 <https://github.com/ralphbean/bugwarrior/commit/79b7d31942bd7da3018844956d46f118f9c51ef7>`_
- Suppress stderr. `416f52e24 <https://github.com/ralphbean/bugwarrior/commit/416f52e2428956a6b940e65a1e25f2326b209d03>`_
- Make tasktools.org an example for JIRA.  Fixes #107. `9ca33e0a8 <https://github.com/ralphbean/bugwarrior/commit/9ca33e0a8d2b4a037f9ce64e79fad523ae32385a>`_
- fix issue with missing longdesc `458e9b460 <https://github.com/ralphbean/bugwarrior/commit/458e9b460bdd2802677a363161ca67a024951d29>`_
- Merge pull request #133 from mvcisback/longdesc `c235822be <https://github.com/ralphbean/bugwarrior/commit/c235822be52efcaac01c4ad46cf882f2f5e924ce>`_
- optionally ignore cc'd bugs `95fca9595 <https://github.com/ralphbean/bugwarrior/commit/95fca95953289430206f8d1b2f670355510c8696>`_
- Merge pull request #134 from mvcisback/no_cc `c7fdf2b39 <https://github.com/ralphbean/bugwarrior/commit/c7fdf2b398f02c429d7091a78b6e5c84b8042148>`_
- New inline_links option. `de0071048 <https://github.com/ralphbean/bugwarrior/commit/de00710483d4e616eae3ef452763ff23d2c17e7b>`_
- Sleep so we can take it easy on gpg-agent. `a531f3ae5 <https://github.com/ralphbean/bugwarrior/commit/a531f3ae58c44888708476c7543f9c3308d11fc4>`_
- Include a message indicating how many pull requests were found. `1373df691 <https://github.com/ralphbean/bugwarrior/commit/1373df69173dc3190ac211f6675de76f2b96e51d>`_
- Conditionally filter pull requests, too, if github.filter_pull_requests is true. `469d14dfa <https://github.com/ralphbean/bugwarrior/commit/469d14dfaedcfbfb64e62f30a93da113ab9abe1a>`_
- Adding documentation of the 'github.filter_pull_requests' option. `6b5a03b38 <https://github.com/ralphbean/bugwarrior/commit/6b5a03b3817cccf8d1a00bf2fea479c8ac59e24b>`_
- Cleaning up log messages to be slightly more consistent. `cf5489ad2 <https://github.com/ralphbean/bugwarrior/commit/cf5489ad2e043b64f050fb9846ece654cb250571>`_
- Removing unnecessary whitespace. `4ac7b7fbb <https://github.com/ralphbean/bugwarrior/commit/4ac7b7fbb2e41478cc828ccd7c7f3c73a14f8dfc>`_
- Properly link to the 'Common Configuration Options' reference. `d4e320688 <https://github.com/ralphbean/bugwarrior/commit/d4e3206880f1bcb60071ea8d07f3ba6c6cf8e817>`_
- Merge pull request #137 from coddingtonbear/github_filterable_pull_requests `7c72431f1 <https://github.com/ralphbean/bugwarrior/commit/7c72431f10c17d76794728f6aabbcde376a21eff>`_
- Make trac.py url quote the username/password `f52bf411e <https://github.com/ralphbean/bugwarrior/commit/f52bf411ebd3e5aea818c4b982cb48d1844bfc72>`_
- Merge pull request #138 from puiterwijk/feature/complex-passwords `44201a97a <https://github.com/ralphbean/bugwarrior/commit/44201a97ac2f1c3bfd052e76837888eb20aff9ca>`_
- Allow explicit configuration setting for disabling/enabling Issue URL annotations. `f8358a61d <https://github.com/ralphbean/bugwarrior/commit/f8358a61d9b20c8b515791608f58233ecd717e1b>`_
- Fixing JIRA issue gathering. `d2a4dd346 <https://github.com/ralphbean/bugwarrior/commit/d2a4dd34611807fc07dcee569891e3b493f1a20e>`_
- Shortening one of the lines to satisfy Pep8Bot. `7a5a02c75 <https://github.com/ralphbean/bugwarrior/commit/7a5a02c754d3fb3823d03c12112b916aabed1eff>`_
- Merge pull request #139 from coddingtonbear/inline_annotation_links_fix `1410fff72 <https://github.com/ralphbean/bugwarrior/commit/1410fff72972c2c3c0335a5fc90559960f851c22>`_
- Adding functionality allowing one to update extra post-object-creation. `e91636fd4 <https://github.com/ralphbean/bugwarrior/commit/e91636fd4407ab91f7ee0e3b6c7046a84c318cc8>`_
- Only create JiraIssue instance once. `2a9f1b8fa <https://github.com/ralphbean/bugwarrior/commit/2a9f1b8fae6013e914d951854d46c514dedddc09>`_
- Only create ActivecollabIssue instance once. `3ef7e3f5b <https://github.com/ralphbean/bugwarrior/commit/3ef7e3f5b3dfbe7fc65497b76b5aab1d8fc7f210>`_
- Only create BitbucketIssue instance once. `e63745500 <https://github.com/ralphbean/bugwarrior/commit/e63745500d13b8c50064ec37934d60258c9b456b>`_
- Only create BugzillaIssue instance once. `8c572587c <https://github.com/ralphbean/bugwarrior/commit/8c572587cd2dd0716cdb00bf1ef5bef120eda049>`_
- Only create GithubIssue instance once. `2ca1ec0ed <https://github.com/ralphbean/bugwarrior/commit/2ca1ec0edfb533874e1911c397b35aaf47a4e525>`_
- Only create TracIssue instance once. `61ed88f76 <https://github.com/ralphbean/bugwarrior/commit/61ed88f76e2314631f372256ec80d18b72a48e86>`_
- Merge pull request #140 from coddingtonbear/inline_annotation_links_fix_single_create `e6d78175a <https://github.com/ralphbean/bugwarrior/commit/e6d78175a0b6f19c8314e6f8944446e3b90dfb82>`_
- More prominently document these options. `bfdb3975b <https://github.com/ralphbean/bugwarrior/commit/bfdb3975beda26566ab7fe141d7c6446fb2d6908>`_
- Fix incorrect logic. `93fc03fef <https://github.com/ralphbean/bugwarrior/commit/93fc03fefcbeb793bc6df8f6bb3c1c25d99a8ead>`_
- Fix a typo in the github docs `87c10db6a <https://github.com/ralphbean/bugwarrior/commit/87c10db6acd5984398d2e5a04bd767436ba4e9b7>`_
- Merge pull request #142 from lmacken/develop `2bbc92fd8 <https://github.com/ralphbean/bugwarrior/commit/2bbc92fd82ede52170c6bc06365991741e0e1570>`_
- Add a bugwarrior-vault command. `7f1c31798 <https://github.com/ralphbean/bugwarrior/commit/7f1c3179815750b9ec317a0ae4589db3e22d10ce>`_
- Merge pull request #143 from ralphbean/feature/vault `c97e512c6 <https://github.com/ralphbean/bugwarrior/commit/c97e512c6abc93e20b30ec8962f4ee98d0544b91>`_

0.7.0
-----

- Add some hacking instructions for @teranex. `340a5e2ea <https://github.com/ralphbean/bugwarrior/commit/340a5e2ea3bc87ef99f0afa006b5ea898205c1ad>`_
- Add support for include_repos `265683b78 <https://github.com/ralphbean/bugwarrior/commit/265683b780f2831b4181f8b2bf3788fd3cc3d61c>`_
- Merge pull request #88 from pypingou/develop `c7703c4f6 <https://github.com/ralphbean/bugwarrior/commit/c7703c4f6244b7c153b68ef204eb6f1fdce914a6>`_
- Add @oracle:eval:<command> option to get the password from an external command `47d3cf189 <https://github.com/ralphbean/bugwarrior/commit/47d3cf189c339a86f210057fb815d512506a3475>`_
- Merge pull request #89 from puiterwijk/add-oracle-eval `d47f90d78 <https://github.com/ralphbean/bugwarrior/commit/d47f90d78253b8009f76dd9fe65509c88dc248b7>`_
- Use new taskw lingo. `bf1ea4ff1 <https://github.com/ralphbean/bugwarrior/commit/bf1ea4ff1ca557f56e0796cc4dee247caada87fa>`_
- Handle a bunch of contingencies for python-bugzilla>=0.9.0 `ee4df9935 <https://github.com/ralphbean/bugwarrior/commit/ee4df99353e79f2224bab266f8cbd676445f186d>`_
- Conditionalize jira inclusion. `423040cea <https://github.com/ralphbean/bugwarrior/commit/423040ceac540d476eaebf83d308f4cf0376fccd>`_
- Merge pull request #90 from ralphbean/feature/new-taskw `ce574868d <https://github.com/ralphbean/bugwarrior/commit/ce574868df09c16b70da4bc93079bcf9ed4bed84>`_
- Knock out jira-python by default for now. `b4f8112a2 <https://github.com/ralphbean/bugwarrior/commit/b4f8112a282aece5f9a4042cb6dd9fb3107def18>`_

0.6.3
-----

- Another tweak for #85. `b732b4f47 <https://github.com/ralphbean/bugwarrior/commit/b732b4f47616bd9f281a72c91bf8f17b2aaf04b1>`_

0.6.2
-----

- Issue #82: Implement mechanism for asking the user or a keyring for passwords (see: bugwarrior.config:get_service_password()). `ad0c1729d <https://github.com/ralphbean/bugwarrior/commit/ad0c1729d5e6a8d5ff5e2efe08651b8d4fa4e260>`_
- Issue #82 related: Cleanup some debug statements. `7f98990cd <https://github.com/ralphbean/bugwarrior/commit/7f98990cd4fa36c791dda61802ef065785626d56>`_
- Issue #82 related: Some pep8 cleanup. `d915515a1 <https://github.com/ralphbean/bugwarrior/commit/d915515a1459045123b342cd1e197f33eb651a38>`_
- Issue #82 related: Add example description for password lookup strategies. `2cb57e752 <https://github.com/ralphbean/bugwarrior/commit/2cb57e7528d7d336247ebcf68f69cec29c13b6c9>`_
- Merge pull request #83 from jenisys/feature/ask_password `d2a7f6695 <https://github.com/ralphbean/bugwarrior/commit/d2a7f669589e769a814a075f7bb29db4cc2f0772>`_
- Bitbucket with authorization and on requests `1b74cc0a9 <https://github.com/ralphbean/bugwarrior/commit/1b74cc0a9a3c0f9ec8e8e1495bd054c09a983abd>`_
- Bitbucket - password asking logic `c388c6b89 <https://github.com/ralphbean/bugwarrior/commit/c388c6b895051d49a0cd48f5e5bb8e40f7e5b690>`_
- Reformat by pep8 `5b2556247 <https://github.com/ralphbean/bugwarrior/commit/5b2556247ffd288e7e6c313f0827808b45349ff2>`_
- Merge pull request #84 from paulrzcz/develop `f25be82a0 <https://github.com/ralphbean/bugwarrior/commit/f25be82a05bd66318b3c296dda63c7ffc5d30258>`_
- Make bitbucket authn optional. `84a0c51b6 <https://github.com/ralphbean/bugwarrior/commit/84a0c51b68eca7df5f91125298d32c38de121ae7>`_
- Try to support older bugzilla instances. `474e61eb8 <https://github.com/ralphbean/bugwarrior/commit/474e61eb8d2204855f6496b0bfa56f0e1aede3b4>`_
- Update only_if_assigned github logic for #85. `86a0dd6c2 <https://github.com/ralphbean/bugwarrior/commit/86a0dd6c2cbb112c76d1c8c92907ff6ff69d0c79>`_

0.6.1
-----

- Make the jira service version 4 compatible `9d8347655 <https://github.com/ralphbean/bugwarrior/commit/9d83476556737f31e1689d4379ef9c6ddfe36e16>`_
- Fixes for backward compatibility `e144f5b02 <https://github.com/ralphbean/bugwarrior/commit/e144f5b02c3c73b398884154b21779ce0dc29e48>`_
- Make the multiprocessing option really optional. `3eb477c0f <https://github.com/ralphbean/bugwarrior/commit/3eb477c0f7a5e990e66877b32fd52c1ddfe34cda>`_
- Merge pull request #68 from nikolavp/jira4-fixes `9c000d8b7 <https://github.com/ralphbean/bugwarrior/commit/9c000d8b7167c56a6d98231a7f8d66e2b477c13b>`_
- Support filtering by repo for github.  Fixes #72. `5a116e1d2 <https://github.com/ralphbean/bugwarrior/commit/5a116e1d25c5dcf3b6f79fc46de4b37b87557b04>`_
- Use permalink for subtasks if provided `22e639197 <https://github.com/ralphbean/bugwarrior/commit/22e6391972207ef695d3482447b1274a1198a400>`_
- Merge pull request #73 from kostajh/develop `72a851472 <https://github.com/ralphbean/bugwarrior/commit/72a8514725582e2227b9d8f057eb779553ca071b>`_
- Make the annotation and description length configurable. `5dc896661 <https://github.com/ralphbean/bugwarrior/commit/5dc896661a9a4f8f8703ab71eaac3b882b8c43ef>`_
- Set default description and annotation lengths `9f3c5c7dd <https://github.com/ralphbean/bugwarrior/commit/9f3c5c7dde67af2301ff9eb0065bca4f8eacfb5e>`_
- Merge pull request #76 from lmacken/feature/longer `8feb6903f <https://github.com/ralphbean/bugwarrior/commit/8feb6903f33f5b500665309c894ff9ced48fdb57>`_
- Fix ticket inclusion logic for #79. `263da5657 <https://github.com/ralphbean/bugwarrior/commit/263da5657b51edce62d9a823d108236161da8654>`_

0.6.0
-----

- First run at multiprocessing.  Awesome. `59f89be81 <https://github.com/ralphbean/bugwarrior/commit/59f89be81a5bcaffd1989db7b73d713efc4d828c>`_
- Config and logging for multiprocessing. `cf7fbe9a5 <https://github.com/ralphbean/bugwarrior/commit/cf7fbe9a5c8f72dce03ec0af6259cf2421237674>`_
- Misc cleanup. `1a11898d8 <https://github.com/ralphbean/bugwarrior/commit/1a11898d82f728a96b161b0ec580f7f418cf5c23>`_
- Handle worker failure more explicitly. `2a80de244 <https://github.com/ralphbean/bugwarrior/commit/2a80de244d45c7dcd3d3b99e3481b98bf357b85f>`_
- Merge pull request #49 from ralphbean/feature/multiprocessing `3d0c8f456 <https://github.com/ralphbean/bugwarrior/commit/3d0c8f4564ef1485b6f4e70d662fd195e4b4567b>`_
- Can now define prefix to be added to project name of pulled Jira tasks `34400d761 <https://github.com/ralphbean/bugwarrior/commit/34400d761247cb5487a29f72b9125ff4bb204aa2>`_
- First pass at adding ActiveCollab3 service `251a92472 <https://github.com/ralphbean/bugwarrior/commit/251a92472aabeab758445170b7f35c44316986fa>`_
- Add notes to README `5633ca1ad <https://github.com/ralphbean/bugwarrior/commit/5633ca1ad76bf4d31df884d4c1153675e1b4d0a6>`_
- Merge pull request #50 from ubuntudroid/develop `6e08dd36f <https://github.com/ralphbean/bugwarrior/commit/6e08dd36f695055aca69e97bb8bda090bb81d934>`_
- Get the bugzilla service working again after recent API changes (#53) `506de20dc <https://github.com/ralphbean/bugwarrior/commit/506de20dc7500ffa14ceb00640b81944bdfeae91>`_
- Merge pull request #54 from lmacken/develop `eedb0f8a9 <https://github.com/ralphbean/bugwarrior/commit/eedb0f8a99937d4c3201dde2acc36593c0656966>`_
- Remove some debug statements `00b6f788b <https://github.com/ralphbean/bugwarrior/commit/00b6f788bfaf5d2258ea24f23efcafa4326a0eff>`_
- Merge pull request #56 from kostajh/activecollab3 `2e6fabc8d <https://github.com/ralphbean/bugwarrior/commit/2e6fabc8df9d3cc5dabaa98b31ceb6dd941596f8>`_
- Try using dogpile.cache to stop bitly api crises. `afbab3607 <https://github.com/ralphbean/bugwarrior/commit/afbab360793364391f5e988f1fd1728adcaf1f79>`_
- More verbose debugging. `125cbaeac <https://github.com/ralphbean/bugwarrior/commit/125cbaeac5fd8d7ff4ff32d4279b2fed48115a7b>`_
- Merge branch 'develop' into feature/cache-for-bitly `f965e1b45 <https://github.com/ralphbean/bugwarrior/commit/f965e1b45957ca9ddb8d02d38a139cf852004a9e>`_
- Some pep8. `314c16229 <https://github.com/ralphbean/bugwarrior/commit/314c16229a071e0ee257c4155a9aeffcdef0bd00>`_
- Finished pep8 pass. `8326b85c9 <https://github.com/ralphbean/bugwarrior/commit/8326b85c91db031f9df898608efbba76266d9b61>`_
- First pass at adding notifications. `8b258b39e <https://github.com/ralphbean/bugwarrior/commit/8b258b39eb501aff58fe36e9e13ea67eaa267ca6>`_
- Strip illegal(?) characters from message `740e4314d <https://github.com/ralphbean/bugwarrior/commit/740e4314d91a169a9c04cbd68344bf282a25b6ec>`_
- Merge pull request #58 from ralphbean/feature/cache-for-bitly `003438184 <https://github.com/ralphbean/bugwarrior/commit/003438184f51252af886ccaa1644bc322f641bf6>`_
- Merge pull request #57 from ralphbean/feature/pep8 `3700fbec5 <https://github.com/ralphbean/bugwarrior/commit/3700fbec5512616a4d54b989d44f4e2e53cf4670>`_
- Handle empty comments from bz. `f8ef9736c <https://github.com/ralphbean/bugwarrior/commit/f8ef9736c11e185538fe2ad5e40261952110e29c>`_
- Backwards compatibility for bugzilla annotations `1c05d2bff <https://github.com/ralphbean/bugwarrior/commit/1c05d2bff267834a814b28d9f2f1ff414e4cf334>`_
- Refactor, use growlnotify `7a0d0975f <https://github.com/ralphbean/bugwarrior/commit/7a0d0975f84c60e5ddf92c0ccd89e39a171ab411>`_
- Allow for configuring stickiness of notifications `16182e82b <https://github.com/ralphbean/bugwarrior/commit/16182e82b87ae9aefe68cbd8ed277066a8598e0d>`_
- Update readme `8d714dd92 <https://github.com/ralphbean/bugwarrior/commit/8d714dd926893907d966de0166fab3fb38949b84>`_
- Cleanup some unused imports `cc6b0f376 <https://github.com/ralphbean/bugwarrior/commit/cc6b0f376f953a7a5e42186777aa5fdc639f98fc>`_
- Change binary to "backend" `03128dda8 <https://github.com/ralphbean/bugwarrior/commit/03128dda8a66f6decb9ff0f1e0b2509745dc7593>`_
- Merge pull request #59 from kostajh/notifications `953adfe6c <https://github.com/ralphbean/bugwarrior/commit/953adfe6cf38564137cd8d0b8d8e4a1c6d48f1c3>`_
- pynotify notifications for Linux. `4513b0711 <https://github.com/ralphbean/bugwarrior/commit/4513b07117682db00078e64432f59f34b909bdad>`_
- Typofix. `3a37cde64 <https://github.com/ralphbean/bugwarrior/commit/3a37cde64d68679623fa20ce4f1ae3fb026ec167>`_
- Some bugfixes to #59. `2eaa69313 <https://github.com/ralphbean/bugwarrior/commit/2eaa69313cb5151fd07577525c4fe99fc571bf0e>`_
- Added a third "gobject" notification backend. `a7a51ae9c <https://github.com/ralphbean/bugwarrior/commit/a7a51ae9c2349d26d586b19f2ef3f6cbb2851e4c>`_
- Merge pull request #60 from ralphbean/feature/pynotify `f0f9b600f <https://github.com/ralphbean/bugwarrior/commit/f0f9b600fc6af800d923c9c9bbfe6e7dfebecea8>`_
- More notification bugfixes. `47edf0e55 <https://github.com/ralphbean/bugwarrior/commit/47edf0e552668a6621ebbbc23dc0a5867deab6f9>`_
- Mention how to use notifications under cron.  Fixes #61. `febc2128c <https://github.com/ralphbean/bugwarrior/commit/febc2128ce99974f898ef351bfeb1585a94320cb>`_
- Use project slug instead of full name, makes typing project name in TW simpler `83e45a8cd <https://github.com/ralphbean/bugwarrior/commit/83e45a8cd7d454053ab17b5c540e74f09b631dd6>`_
- PEP8. `fb9b7dfc6 <https://github.com/ralphbean/bugwarrior/commit/fb9b7dfc69d5e961cec3a716cb9a66d9a9745ada>`_
- Fixes for AC3 `a720374fb <https://github.com/ralphbean/bugwarrior/commit/a720374fb88ef0240fae6cf16987108cca92fc86>`_
- Merge branch 'develop' into active-collab3-fixes `b677b5970 <https://github.com/ralphbean/bugwarrior/commit/b677b5970f20499a55c9ff1a069afa577beed452>`_
- Merge pull request #65 from kostajh/active-collab3-fixes `306b62344 <https://github.com/ralphbean/bugwarrior/commit/306b6234408569b077ac1de4979fdc7a0abba6c1>`_
- Initial work on task merge approach `897f869b0 <https://github.com/ralphbean/bugwarrior/commit/897f869b0325bdc898fe9e2d27c77080b7dcf13a>`_
- Load correct config before merge `c4f8341b0 <https://github.com/ralphbean/bugwarrior/commit/c4f8341b09337eb1fd18c3ff93d8803e7ad5b8db>`_
- Set project name to project slug `aac7afb9b <https://github.com/ralphbean/bugwarrior/commit/aac7afb9b2f6c04f6a0f4b2759ea168d13f06c4f>`_
- Cleanup `af3599801 <https://github.com/ralphbean/bugwarrior/commit/af35998012a787619e3a1142055228aec0be0fc8>`_
- Merge branch 'develop' into task-merge `069f10c4b <https://github.com/ralphbean/bugwarrior/commit/069f10c4b1e57aff7a84a3a3584abed7674a9ea3>`_
- Ignore annotations for task updates. Call task_done in users primary TW database when completing a task, as task merge wont get them. `56bbdd388 <https://github.com/ralphbean/bugwarrior/commit/56bbdd3881b352ee68d42fce435826057729ca68>`_
- Delete completed tasks from Bugwarrior DB. This allows for assigning/reassigning tasks. `aa111cec9 <https://github.com/ralphbean/bugwarrior/commit/aa111cec94f57467caf377d708ed840b7447c234>`_
- Do not need to load only pending tasks since we are marking BW database tasks as completed at the end of each sync `903a67228 <https://github.com/ralphbean/bugwarrior/commit/903a67228a6deb8776b2020a340ec8ea48f742a1>`_
- Remove pprint `6010caa6b <https://github.com/ralphbean/bugwarrior/commit/6010caa6bceafa0856bdca9c3c8ca0b87ac40cfa>`_
- Remove slashes from project slug `ba6dce557 <https://github.com/ralphbean/bugwarrior/commit/ba6dce5577920f4916336a45fafb9b7d434d7ca6>`_
- Merge branch 'develop' into task-merge `fbb7941ee <https://github.com/ralphbean/bugwarrior/commit/fbb7941eeca2fdb1c071f82aa1fe40ba623c0913>`_
- Merge pull request #66 from kostajh/develop `d011e555f <https://github.com/ralphbean/bugwarrior/commit/d011e555fd6ed116dcf0cd54a352a12b0c24f255>`_
- Merge branch 'task-merge' of git://github.com/kostajh/bugwarrior into task-merge `3a2cd196d <https://github.com/ralphbean/bugwarrior/commit/3a2cd196d54537e1e6a13b5db30b40e44faad6b4>`_
- Crucial. `5d831bec1 <https://github.com/ralphbean/bugwarrior/commit/5d831bec1c7a7c4cfa758fac633472ac861fa6f5>`_
- Be still more careful with the way we load options. `3aa3bce81 <https://github.com/ralphbean/bugwarrior/commit/3aa3bce81bf95ba8d5e832ea925dea31c5876c77>`_
- PEP8 pass. `91e92ad77 <https://github.com/ralphbean/bugwarrior/commit/91e92ad774c2e38023c9eebe0548f292517854d1>`_
- Github supports ticket assignment these days.  Fixes #29. `3950146a0 <https://github.com/ralphbean/bugwarrior/commit/3950146a02e7f6f7d962f3f6d6f635154a8a4f83>`_
- Add notes on using Bugwarrior in experimental mode `b9122a1ca <https://github.com/ralphbean/bugwarrior/commit/b9122a1cafeb306cd74aebc4a89f629bdbb98ea7>`_
- Fix link to taskw `21e115ac1 <https://github.com/ralphbean/bugwarrior/commit/21e115ac1099e4d0e57b3248b4ea488b29d8b570>`_
- Merge pull request #69 from kostajh/develop `72bd6faf2 <https://github.com/ralphbean/bugwarrior/commit/72bd6faf2fb658a0dece620db6d126e2bc29dc83>`_
- Update AUTHORS section of the README re @kostajh. `a300aad8d <https://github.com/ralphbean/bugwarrior/commit/a300aad8db817edaf7b98a5186c7f89d863a09f0>`_
- Be more careful with this header dict. `6287a4235 <https://github.com/ralphbean/bugwarrior/commit/6287a4235247e8945c38d9658e9ac36d3a278917>`_
- Loosen version constraint on python-requests. `0f8b3690c <https://github.com/ralphbean/bugwarrior/commit/0f8b3690c5449ac96b0b3683c1f28a48d9b14506>`_
- Merge pull request #71 from ralphbean/feature/modern-requests `67fadc63d <https://github.com/ralphbean/bugwarrior/commit/67fadc63dec8df603d53f6a90b29eeeff6b78d67>`_

0.5.8
-----

- Typofix in docs. `f725ad5f9 <https://github.com/ralphbean/bugwarrior/commit/f725ad5f912bfbd85a904592b4bcf777f69889d2>`_
- Merge remote-tracking branch 'upstream/develop' into develop `9a21b33a1 <https://github.com/ralphbean/bugwarrior/commit/9a21b33a15b550c22926b3673a856ebf86ad09c3>`_
- First pass at adding priority and due date support for AC service `9e40f56f4 <https://github.com/ralphbean/bugwarrior/commit/9e40f56f41a96a90c578b90330e6f80e2d05ba35>`_
- Fix due dates and priority `3fb653258 <https://github.com/ralphbean/bugwarrior/commit/3fb653258fe2e35590ed818369dfd6b33f8dccdf>`_
- Add debug statements `30496b785 <https://github.com/ralphbean/bugwarrior/commit/30496b7850c98dc731db9447e4862050350139e1>`_
- More debug statements `38b2c832f <https://github.com/ralphbean/bugwarrior/commit/38b2c832f04f626628edeee842d6ab5008467fa7>`_
- Check if priority is set before assigning to issue `7d566463f <https://github.com/ralphbean/bugwarrior/commit/7d566463fd2e598090ea56c94e68a906fdaf92b5>`_
- Add due info only if it is present in the issue `382e8ec29 <https://github.com/ralphbean/bugwarrior/commit/382e8ec2903487471bc086b3c6956153cd1f3fec>`_
- Merge pull request #44 from kostajh/priority-and-due-activecollab `22ce01be1 <https://github.com/ralphbean/bugwarrior/commit/22ce01be1ae6a8830d22ff4a6b2c3553392cf56e>`_
- User defined JQL queries for Jira services `24b996753 <https://github.com/ralphbean/bugwarrior/commit/24b99675391ee82d02307f6c4cf6fdee26796f77>`_
- Support older python-requests.  Relates to #46. `929991954 <https://github.com/ralphbean/bugwarrior/commit/929991954c4662f0984eba781f058b0e152eda61>`_
- Pin requests<=0.14.2.  Fixes #46. `1a71117ce <https://github.com/ralphbean/bugwarrior/commit/1a71117ceb56dc3ba379a0ba947004c83002d79c>`_
- Add default for jira.query `64e18b7fb <https://github.com/ralphbean/bugwarrior/commit/64e18b7fb8dda2f4a57db697fb00c3a1849c2713>`_
- More elegant setting of jira query variable `f4f164e7c <https://github.com/ralphbean/bugwarrior/commit/f4f164e7ccfc160e30ebd881265c773888416814>`_
- Merge pull request #47 from ubuntudroid/develop `df71d745c <https://github.com/ralphbean/bugwarrior/commit/df71d745cdc958db48f95ae993f645f2df1c192a>`_

0.5.7
-----

- Added list of contributors to the bottom of the README. `726a91986 <https://github.com/ralphbean/bugwarrior/commit/726a919863744ca765871ddef5979feb77df97e2>`_
- minor: correction to annotation format `6d5fedad0 <https://github.com/ralphbean/bugwarrior/commit/6d5fedad0667f646040770adb15f66e49caab340>`_
- Merge pull request #37 from tychoish/jira-patch-1 `7e7361aa5 <https://github.com/ralphbean/bugwarrior/commit/7e7361aa5b72369801b536e9f85cb5706af28a98>`_
- Added notes about format for the .isues() method.  #39 `737d2ea82 <https://github.com/ralphbean/bugwarrior/commit/737d2ea82f0e0423c58aefd3aebcff8344345a6e>`_
- First pass at activecollab2 integration `94d5cff9c <https://github.com/ralphbean/bugwarrior/commit/94d5cff9c05cf49d685df2c5f048060da43475a7>`_
- Reformat task description, add code for stripping html `b152c3eba <https://github.com/ralphbean/bugwarrior/commit/b152c3ebae2235b91855e8462415ff7635b73c1a>`_
- Only add permalink as annotation. Comments are not useful. `78ce70cb9 <https://github.com/ralphbean/bugwarrior/commit/78ce70cb958a9a10e2a81ae1dfaf61f04707e037>`_
- Cleanup formatting. `d117667ab <https://github.com/ralphbean/bugwarrior/commit/d117667abbe144450c5ccca5ec19f7697f7f0bf2>`_
- Handle cases where user tasks data isn't returned `18494dc1e <https://github.com/ralphbean/bugwarrior/commit/18494dc1ebabacff75eff893123de993d3900680>`_
- Log task count for debugging `ae0396b8c <https://github.com/ralphbean/bugwarrior/commit/ae0396b8ceef891a73ecaa752699471c5c712454>`_
- Debug formatting. `5e2a34716 <https://github.com/ralphbean/bugwarrior/commit/5e2a34716afd9ab20586b2093ecc5d349ca7d58b>`_
- Add notes to README `06b8d0cad <https://github.com/ralphbean/bugwarrior/commit/06b8d0cadf8f92caa3124852b3532a68b877a7c8>`_
- Add more info on configuring service `0ac46e26b <https://github.com/ralphbean/bugwarrior/commit/0ac46e26bc908af0f81c10993770c552a9122a7b>`_
- Add notes on API usage, minor code cleanup `a041bc16f <https://github.com/ralphbean/bugwarrior/commit/a041bc16f0e3348816d9c1f13d00f33e01fd12b4>`_
- Add note about api compatibility `925a638b1 <https://github.com/ralphbean/bugwarrior/commit/925a638b10de9a24a203b462915e13ca46c06e73>`_
- Merge pull request #41 from kostajh/active-collab `1175c4dc3 <https://github.com/ralphbean/bugwarrior/commit/1175c4dc3f74de7a4a34fd8765ff08cbdd6bbe0c>`_

0.5.6
-----

- support for jira to complete #32 `4d2e6bf53 <https://github.com/ralphbean/bugwarrior/commit/4d2e6bf530b08cc6fd1995f2fbe54a41223a2b7e>`_
- minor: tweak query `d61083c38 <https://github.com/ralphbean/bugwarrior/commit/d61083c382bff2566ad9fe8e4e6788c0d0fa32fb>`_
- jira: correcting link and tightening display `a390609e3 <https://github.com/ralphbean/bugwarrior/commit/a390609e366bb64f3a21e25f13b066e6695da069>`_
- jira: adding docs and example config information to readme `5d3e70a3b <https://github.com/ralphbean/bugwarrior/commit/5d3e70a3bd5ea17715128382d63ed31c67d88f1f>`_
- Merge pull request #36 from tychoish/jira-service `e51bed803 <https://github.com/ralphbean/bugwarrior/commit/e51bed80357866875fc15759adedb3d2b40f8752>`_
- README tweaks. `364883c17 <https://github.com/ralphbean/bugwarrior/commit/364883c174290df7678c41bae8398f5cd9a73129>`_

0.5.5
-----

- Support for TeamLab `c81999adc <https://github.com/ralphbean/bugwarrior/commit/c81999adceb279572c0146f908b7beff3329a4fd>`_
- Support for RedMine `39aeb8b09 <https://github.com/ralphbean/bugwarrior/commit/39aeb8b098c7785b919d34d5cac64f76b70c0858>`_
- Merge pull request #34 from umonkey/develop `fe1915c85 <https://github.com/ralphbean/bugwarrior/commit/fe1915c85dcd7b2e81fa32a2b5986c91c5b6914c>`_
- Death to pygithub3. `18fc9c59e <https://github.com/ralphbean/bugwarrior/commit/18fc9c59ec2243616a14d2ecdff537310ca2655c>`_
- Protect against bitbucket repos that have no issues.  For #35 `c7b739956 <https://github.com/ralphbean/bugwarrior/commit/c7b73995641ccc7424a53140ff656501614d9193>`_
- Bugzilla comments as annotations.  Fixes #27. `5126b6a99 <https://github.com/ralphbean/bugwarrior/commit/5126b6a9904f3657515eecb952876ad1ebbed9fb>`_

0.5.4
-----

- Support for megaplan.ru `392b8c9a6 <https://github.com/ralphbean/bugwarrior/commit/392b8c9a6f202cff37b3ff463f019cf26cd14052>`_
- Support for Unicode in issue descriptions `125564ece <https://github.com/ralphbean/bugwarrior/commit/125564ece3e648d0cae0332d57a17ee71938ec41>`_
- Updated README.rst to include megaplan support `01fe88a7c <https://github.com/ralphbean/bugwarrior/commit/01fe88a7c4c56fe86bb6525a8a458d9be34c48ad>`_
- Re-import deleted tasks `15e568a84 <https://github.com/ralphbean/bugwarrior/commit/15e568a842aa156274205a4829859cb34ce9838b>`_
- Fixed bad links to megaplan issue pages `4117bd8ca <https://github.com/ralphbean/bugwarrior/commit/4117bd8ca1c254395a41877cfcbd30b05d72bdb1>`_
- Merge pull request #33 from umonkey/develop `c35f5a2c9 <https://github.com/ralphbean/bugwarrior/commit/c35f5a2c96aae019baa62ce97113c0e504179815>`_
