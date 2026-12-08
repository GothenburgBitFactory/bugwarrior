from datetime import UTC, date, datetime, timedelta

import pytest
import responses

from bugwarrior.annotations import Annotations
from bugwarrior.services.gitlab import GitlabClient, GitlabService

from ..base import get_validated_service, validate
from .base import to_taskwarrior

CREATED = (datetime.now(UTC) - timedelta(hours=1)).replace(microsecond=0)
UPDATED = datetime.now(UTC).replace(microsecond=0)
DUEDATE = datetime.combine(date.today(), datetime.min.time(), tzinfo=UTC)


@pytest.fixture
def issue():
    return {
        "id": 42,
        "iid": 3,
        "project_id": 8,
        "title": "Add user settings",
        "description": "",
        "labels": ["feature"],
        "milestone": {
            "id": 1,
            "title": "v1.0",
            "description": "",
            "due_date": DUEDATE.date().isoformat(),
            "state": "closed",
            "updated_at": "2012-07-04T13:42:48Z",
            "created_at": "2012-07-04T13:42:48Z",
        },
        "assignee": {
            "id": 2,
            "username": "jack_smith",
            "email": "jack@example.com",
            "name": "Jack Smith",
            "state": "active",
            "created_at": "2012-05-23T08:01:01Z",
        },
        "assignees": [
            {
                "id": 2,
                "username": "jack_smith",
                "email": "jack@example.com",
                "name": "Jack Smith",
                "state": "active",
                "created_at": "2012-05-23T08:01:01Z",
            }
        ],
        "author": {
            "id": 1,
            "username": "john_smith",
            "email": "john@example.com",
            "name": "John Smith",
            "state": "active",
            "created_at": "2012-05-23T08:00:58Z",
        },
        "state": "opened",
        "updated_at": UPDATED.isoformat(),
        "created_at": CREATED.isoformat(),
        "weight": 3,
        "work_in_progress": True,
    }


@pytest.fixture
def issue_record(issue):
    return {
        **issue,
        "issue_url": "https://my-git.org/arbitrary_username/project/issues/3",
        "project_name": "project",
        "namespace": "arbitrary_namespace",
        "record_type": "issue",
        "annotations": Annotations(),
        "truncated_description": "",
    }


@pytest.fixture
def todo():
    return {
        "id": 42,
        "project": {
            "id": 2,
            "name": "project",
            "name_with_namespace": "arbitrary_namespace / project",
            "path": "project",
            "path_with_namespace": "arbitrary_namespace/project",
        },
        "author": {
            "id": 1,
            "username": "john_smith",
            "email": "john@example.com",
            "name": "John Smith",
            "state": "active",
            "created_at": "2012-05-23T08:00:58Z",
        },
        "action_name": "marked",
        "target_type": "Issue",
        "target": {
            "id": 42,
            "iid": 3,
            "project_id": 8,
            "title": "Add user settings",
            "description": "",
            "labels": ["feature"],
            "milestone": {
                "id": 1,
                "title": "v1.0",
                "description": "",
                "due_date": DUEDATE.date().isoformat(),
                "state": "closed",
                "updated_at": "2012-07-04T13:42:48Z",
                "created_at": "2012-07-04T13:42:48Z",
            },
            "assignee": {
                "id": 2,
                "username": "jack_smith",
                "email": "jack@example.com",
                "name": "Jack Smith",
                "state": "active",
                "created_at": "2012-05-23T08:01:01Z",
            },
            "author": {
                "id": 1,
                "username": "john_smith",
                "email": "john@example.com",
                "name": "John Smith",
                "state": "active",
                "created_at": "2012-05-23T08:00:58Z",
            },
            "state": "opened",
            "updated_at": UPDATED.isoformat(),
            "created_at": CREATED.isoformat(),
            "weight": 3,
            "work_in_progress": True,
        },
        "target_url": "https://my-git.org/arbitrary_username/project/issues/3",
        "body": "Add user settings",
        "state": "pending",
        "created_at": CREATED.isoformat(),
        "updated_at": UPDATED.isoformat(),
    }


@pytest.fixture
def todo_record(todo):
    return {
        **todo,
        "issue_url": "https://my-git.org/arbitrary_username/project/issues/3",
        "project_name": "project",
        "namespace": "arbitrary_namespace",
        "record_type": "todo",
        "annotations": Annotations(),
    }


@pytest.fixture
def mr():
    return {
        "id": 42,
        "iid": 3,
        "project_id": 8,
        "title": "Add user settings",
        "description": "",
        "labels": ["feature"],
        "milestone": {
            "id": 1,
            "title": "v1.0",
            "description": "",
            "due_date": DUEDATE.date().isoformat(),
            "state": "closed",
            "updated_at": "2012-07-04T13:42:48Z",
            "created_at": "2012-07-04T13:42:48Z",
        },
        "assignee": {
            "id": 2,
            "username": "jack_smith",
            "email": "jack@example.com",
            "name": "Jack Smith",
            "state": "active",
            "created_at": "2012-05-23T08:01:01Z",
        },
        "author": {
            "id": 1,
            "username": "john_smith",
            "email": "john@example.com",
            "name": "John Smith",
            "state": "active",
            "created_at": "2012-05-23T08:00:58Z",
        },
        "state": "opened",
        "updated_at": UPDATED.isoformat(),
        "created_at": CREATED.isoformat(),
        "weight": 3,
        "work_in_progress": True,
    }


@pytest.fixture
def mr_record(mr):
    return {
        **mr,
        "issue_url": "https://my-git.org/arbitrary_username/project/merge_requests/3",
        "project_name": "project",
        "namespace": "arbitrary_namespace",
        "record_type": "merge_request",
        "annotations": Annotations(),
        "truncated_description": "",
    }


@pytest.fixture
def project():
    return {
        "id": 8,
        "description": "This is the description of an arbitrary project",
        "name": "Arbitrary Project",
        "name_with_namespace": "Arbitrary Namespace / Arbitrary Project",
        "path": "arbitrary_project",
        "path_with_namespace": "arbitrary_namespace/arbitrary_project",
        "created_at": CREATED.isoformat(),
        "default_branch": "main",
        "tag_list": [],
        "topics": [],
        "ssh_url_to_repo": "git@my-git.org:arbitrary_namespace/arbitrary_project.git",
        "http_url_to_repo": "https://my-git.org/arbitrary_namespace/arbitrary_project.git",
        "web_url": "https://my-git.org/arbitrary_namespace/arbitrary_project",
        "readme_url": "https://my-git.org/arbitrary_namespace/arbitrary_project/-/blob/main/README.md",
        "avatar_url": None,
        "forks_count": 7,
        "star_count": 11,
        "last_activity_at": UPDATED.isoformat(),
        "namespace": {
            "id": 2,
            "name": "Arbitrary Namespace",
            "path": "arbitrary_namespace",
            "kind": "group",
            "full_path": "arbitrary_namespace",
            "parent_id": None,
            "avatar_url": None,
            "web_url": "https://my-git.org/groups/arbitrary_namespace",
        },
        "container_registry_image_prefix": (
            "my-git.org:5555/arbitrary_namespace/arbitrary_project"
        ),
        "_links": {
            "self": "https://my-git.org/api/v4/projects/8",
            "issues": "https://my-git.org/api/v4/projects/8/issues",
            "merge_requests": "https://my-git.org/api/v4/projects/8/merge_requests",
            "repo_branches": "https://my-git.org/api/v4/projects/8/repository/branches",
            "labels": "https://my-git.org/api/v4/projects/8/labels",
            "events": "https://my-git.org/api/v4/projects/8/events",
            "members": "https://my-git.org/api/v4/projects/8/members",
        },
        "packages_enabled": None,
        "empty_repo": False,
        "archived": False,
        "visibility": "private",
        "resolve_outdated_diff_discussions": False,
        "issues_enabled": True,
        "merge_requests_enabled": True,
        "wiki_enabled": True,
        "jobs_enabled": True,
        "snippets_enabled": False,
        "container_registry_enabled": True,
        "service_desk_enabled": False,
        "service_desk_address": None,
        "can_create_merge_request_in": True,
        "issues_access_level": "enabled",
        "repository_access_level": "enabled",
        "merge_requests_access_level": "enabled",
        "forking_access_level": "enabled",
        "wiki_access_level": "enabled",
        "builds_access_level": "private",
        "snippets_access_level": "disabled",
        "pages_access_level": "public",
        "operations_access_level": "enabled",
        "analytics_access_level": "enabled",
        "container_registry_access_level": "enabled",
        "emails_disabled": False,
        "shared_runners_enabled": True,
        "lfs_enabled": True,
        "creator_id": 22,
        "import_status": "finished",
        "import_error": None,
        "open_issues_count": 22,
        "runners_token": None,
        "ci_default_git_depth": None,
        "ci_forward_deployment_enabled": False,
        "ci_job_token_scope_enabled": False,
        "public_jobs": True,
        "build_git_strategy": "fetch",
        "build_timeout": 3600,
        "auto_cancel_pending_pipelines": "enabled",
        "build_coverage_regex": "^TOTAL.+?()$",
        "ci_config_path": "",
        "shared_with_groups": [],
        "only_allow_merge_if_pipeline_succeeds": True,
        "allow_merge_on_skipped_pipeline": False,
        "restrict_user_defined_variables": False,
        "request_access_enabled": True,
        "only_allow_merge_if_all_discussions_are_resolved": True,
        "remove_source_branch_after_merge": True,
        "printing_merge_request_link_enabled": True,
        "merge_method": "ff",
        "squash_option": "default_off",
        "suggestion_commit_message": "",
        "merge_commit_template": None,
        "squash_commit_template": None,
        "auto_devops_enabled": False,
        "auto_devops_deploy_strategy": "continuous",
        "autoclose_referenced_issues": True,
        "repository_storage": "default",
        "keep_latest_artifact": False,
        "permissions": {"project_access": None, "group_access": None},
    }


SERVICE_CLASS = GitlabService

SERVICE_CONFIG = {
    "service": "gitlab",
    "host": "my-git.org",
    "login": "arbitrary_login",
    "token": "arbitrary_token",
}


class TestGitlabClient:
    @pytest.fixture
    def client(self):
        return GitlabClient(
            "my-git.org",
            "XXXXXX",
            only_if_assigned="",
            also_unassigned=False,
            use_https=True,
            verify_ssl=True,
        )

    def test_init(self):
        http_client = GitlabClient(
            "my-git.org",
            "12345",
            only_if_assigned="",
            also_unassigned=False,
            use_https=False,
            verify_ssl=False,
        )
        expected_base_url = "http://my-git.org/api/v4/"
        assert expected_base_url == http_client._base_url()
        http_client = GitlabClient(
            "my-git.org",
            "12345",
            only_if_assigned="",
            also_unassigned=False,
            use_https=False,
            verify_ssl=True,
        )
        expected_base_url = "http://my-git.org/api/v4/"
        assert expected_base_url == http_client._base_url()
        http_client = GitlabClient(
            "my-git.org",
            "12345",
            only_if_assigned="",
            also_unassigned=False,
            use_https=True,
            verify_ssl=False,
        )
        expected_base_url = "https://my-git.org/api/v4/"
        assert expected_base_url == http_client._base_url()
        http_client = GitlabClient(
            "my-git.org",
            "12345",
            only_if_assigned="",
            also_unassigned=False,
            use_https=True,
            verify_ssl=True,
        )
        expected_base_url = "https://my-git.org/api/v4/"
        assert expected_base_url == http_client._base_url()

    @responses.activate
    def test_get_repo(self, client, project):
        responses.get("https://my-git.org/api/v4/projects/8", json=project)
        result = client.get_repo_cached(repo_id=8)
        assert result == project

    @responses.activate
    def test_get_repos(self, client, project):
        responses.get(
            "https://my-git.org/api/v4/projects?simple=True&archived=False&page=1&per_page=100",
            json=[project],
        )
        responses.get(
            "https://my-git.org/api/v4/projects"
            + "?simple=True&archived=False&membership=True&page=1&per_page=100",
            json=[project],
        )
        responses.get(
            "https://my-git.org/api/v4/projects"
            + "?simple=True&archived=False&owned=True&page=1&per_page=100",
            json=[],
        )
        responses.get(
            "https://my-git.org/api/v4/projects/"
            + "arbitrary_namespace%2Farbitrary_project?simple=true",
            json=project,
        )
        responses.get("https://my-git.org/api/v4/projects/8?simple=true", json=project)
        responses.get(
            "https://my-git.org/api/v4/projects/non_existing?simple=true", json=[]
        )
        responses.get(
            "https://my-git.org/api/v4/projects"
            + "?simple=True&membership=True&owned=False&page=1&per_page=100",
            json=[project],
        )
        responses.get(
            "https://my-git.org/api/v4/projects"
            + "?simple=True&archived=False&membership=True&owned=True&page=1&per_page=100",
            json=[],
        )

        result = client.get_repos(
            include_repos=[], only_membership=False, only_owned=False
        )
        assert result == [project]

        result = client.get_repos(
            include_repos=[], only_membership=True, only_owned=False
        )
        assert result == [project]

        result = client.get_repos(
            include_repos=[], only_membership=True, only_owned=True
        )
        assert result == []

        result = client.get_repos(
            include_repos=["arbitrary_namespace/arbitrary_project"],
            only_membership=False,
            only_owned=False,
        )
        assert result == [project]

        result = client.get_repos(
            include_repos=["id:8"], only_membership=False, only_owned=False
        )
        assert result == [project]

        # A repo that cannot be fetched is skipped rather than included.
        result = client.get_repos(
            include_repos=["non_existing"], only_membership=False, only_owned=False
        )
        assert result == []

    @responses.activate
    def test_get_notes(self, client, issue):
        responses.get(
            "https://my-git.org/api/v4/projects/8/issues/3/notes?page=1&per_page=100",
            json=[{"author": {"username": "john_smith"}, "body": "Some comment."}],
        )
        expected = [{"author": {"username": "john_smith"}, "body": "Some comment."}]
        result = client.get_notes(issue["project_id"], "issues", issue["iid"])
        assert result == expected

    @responses.activate
    def test_get_repo_issues(self, client, issue):
        responses.get(
            "https://my-git.org/api/v4/projects/8/issues?state=opened&page=1&per_page=100",
            json=[issue],
        )
        assert client.get_repo_issues(issue["project_id"]) == {
            issue["id"]: (issue["project_id"], issue)
        }

    @responses.activate
    def test_get_repo_merge_requests(self, client, issue, mr):
        responses.get(
            "https://my-git.org/api/v4/projects/8/merge_requests?state=opened&page=1&per_page=100",
            json=[mr],
        )
        assert client.get_repo_merge_requests(issue["project_id"]) == {
            mr["id"]: (issue["project_id"], mr)
        }

    @responses.activate
    def test_get_issues_from_query(self, client, issue):
        responses.get(
            "https://my-git.org/api/v4/"
            + "issues?assignee_id=2&state=opened&scope=all&page=1&per_page=100",
            json=[issue],
        )
        assert client.get_issues_from_query(
            "issues?assignee_id=2&state=opened&scope=all"
        ) == {issue["id"]: (issue["project_id"], issue)}

    @responses.activate
    def test_get_todos(self, client, todo):
        responses.get(
            "https://my-git.org/api/v4/todos?state=pending&page=1&per_page=100",
            json=[todo],
        )
        assert client.get_todos("todos?state=pending") == [(todo["project"], todo)]


class TestGitlabService:
    @pytest.fixture
    def config(self):
        return {
            "general": {"targets": ["myservice"]},
            "myservice": {
                "service": "gitlab",
                "login": "foobar",
                "token": "XXXXXX",
                "host": "gitlab.com",
                "also_unassigned": "true",
                "owned": "true",
            },
        }

    def get_service(self, config):
        service = get_validated_service(config)
        service.gitlab_client.repo_cache = {
            1: {"id": 1, "path_with_namespace": "arbitrary_namespace/arbitrary_project"}
        }
        return service

    def test_keyring_service_default_host(self, config):
        conf = validate(config)
        conf = conf.service_configs[0]
        assert conf.keyring_service == "gitlab://foobar@gitlab.com"

    def test_keyring_service_custom_host(self, config):
        config["myservice"]["host"] = "my-git.org"
        conf = validate(config)
        conf = conf.service_configs[0]
        assert conf.keyring_service == "gitlab://foobar@my-git.org"

    def test_filter_gitlab_dot_com(self, config, assert_validation_error):
        config["myservice"].update({"host": "gitlab.com", "owned": "false"})
        assert_validation_error(
            config,
            "You must set at least one of the "
            "configuration options to filter "
            "repositories",
        )

        config["myservice"].update(
            {
                "issue_query": "arbitrary_query",
                "merge_request_query": "arbitrary_query",
                "todo_query": "arbitrary_query",
            }
        )
        validate(config)

        config["myservice"]["issue_query"] = ""
        assert_validation_error(
            config,
            "You must set at least one of the "
            "configuration options to filter "
            "repositories",
        )

    def test_add_default_namespace_to_included_repos(self, config):
        config["myservice"]["include_repos"] = "baz, banana/tree"
        service = self.get_service(config)
        assert service.config.include_repos == ["foobar/baz", "banana/tree"]

    def test_add_default_namespace_to_excluded_repos(self, config):
        config["myservice"]["exclude_repos"] = "baz, banana/tree"
        service = self.get_service(config)
        assert service.config.exclude_repos == ["foobar/baz", "banana/tree"]

    def test_filter_repos_default(self, config):
        repo = {"path_with_namespace": "foobar/baz", "id": 1234}
        assert self.get_service(config).filter_repos(repo)

    def test_filter_repos_exclude(self, config):
        config["myservice"]["exclude_repos"] = "foobar/baz"
        repo = {"path_with_namespace": "foobar/baz", "id": 1234}
        assert not self.get_service(config).filter_repos(repo)

    def test_filter_repos_exclude_id(self, config):
        config["myservice"]["exclude_repos"] = "id:1234"
        repo = {"path_with_namespace": "foobar/baz", "id": 1234}
        assert not self.get_service(config).filter_repos(repo)

    def test_filter_repos_include(self, config):
        config["myservice"]["include_repos"] = "foobar/baz"
        repo = {"path_with_namespace": "foobar/baz", "id": 1234}
        assert self.get_service(config).filter_repos(repo)

    def test_filter_repos_include_id(self, config):
        config["myservice"]["include_repos"] = "id:1234"
        repo = {"path_with_namespace": "foobar/baz", "id": 1234}
        assert self.get_service(config).filter_repos(repo)

    def test_include_only_if_assigned(self, config, issue):
        config["myservice"]["only_if_assigned"] = "jack_smith"
        assert self.get_service(config).include((1, issue))
        config["myservice"]["only_if_assigned"] = "smack_jith"
        assert not self.get_service(config).include((1, issue))

    def test_default_priorities(self, config):
        config["myservice"].update(
            {
                "default_issue_priority": "L",
                "default_mr_priority": "M",
                "default_todo_priority": "H",
            }
        )
        service = self.get_service(config)
        assert "L" == service.config.default_issue_priority
        assert "M" == service.config.default_mr_priority
        assert "H" == service.config.default_todo_priority

    def test_default_priorities_fallback(self, config):
        config["myservice"]["default_priority"] = "H"
        service = self.get_service(config)
        assert "H" == service.config.default_issue_priority
        assert "H" == service.config.default_mr_priority
        assert "H" == service.config.default_todo_priority

    def test_body_zero_limit(self, config):
        config["myservice"]["body_length"] = 0
        issue = {"description": "A very short issue body.  Fixes #42."}
        assert "" == self.get_service(config).description(issue)

    def test_body_short_limit(self, config):
        size_limit = 5
        config["myservice"]["body_length"] = size_limit
        issue = {"description": "A very short issue body.  Fixes #42."}
        assert issue["description"][:size_limit] == self.get_service(
            config
        ).description(issue)

    def test_body_no_limit(self, config):
        issue = {"description": "A very short issue body.  Fixes #42."}
        assert issue["description"] == self.get_service(config).description(issue)

    def test_undefined_owned_warning(self, config, caplog):
        config["myservice"].pop("owned")
        config["myservice"]["membership"] = "true"
        validate(config)
        assert len(caplog.records) == 1
        assert (
            "WARNING: Gitlab's 'owned' configuration field should be set "
            "explicitly. In a future release, this will be an error."
            in caplog.records[0].message
        )


class TestGitlabIssue:
    def test_to_taskwarrior(self, service, issue, issue_record):

        expected_output = {
            "description": "(bw)Is#3 - Add user settings .. https://my-git.org/arbitrary_username/project/issues/3",
            "project": issue_record["project_name"],
            "priority": service.config.default_priority,
            "annotations": [],
            "tags": [],
            "due": DUEDATE.replace(microsecond=0),
            "entry": CREATED.replace(microsecond=0),
            "gitlaburl": issue_record["issue_url"],
            "gitlabrepo": "project",
            "gitlabstate": issue["state"],
            "gitlabtype": issue_record["record_type"],
            "gitlabtitle": issue["title"],
            "gitlabnumber": str(issue["iid"]),
            "gitlabupdatedat": UPDATED.replace(microsecond=0),
            "gitlabcreatedon": CREATED.replace(microsecond=0),
            "gitlabduedate": DUEDATE,
            "gitlabdescription": issue["description"],
            "gitlabmilestone": issue["milestone"]["title"],
            "gitlabupvotes": 0,
            "gitlabdownvotes": 0,
            "gitlabwip": 1,
            "gitlabauthor": "john_smith",
            "gitlabassignee": "jack_smith",
            "gitlabnamespace": "arbitrary_namespace",
            "gitlabweight": 3,
        }
        actual_output = to_taskwarrior(service, issue_record).to_task_data()

        assert actual_output == expected_output

    def test_custom_issue_priority(self, issue, issue_record, make_service):
        overrides = {"default_issue_priority": "L"}
        service = make_service(**overrides)
        expected_output = {
            "description": "(bw)Is#3 - Add user settings .. https://my-git.org/arbitrary_username/project/issues/3",
            "project": issue_record["project_name"],
            "priority": "L",
            "annotations": [],
            "tags": [],
            "due": DUEDATE.replace(microsecond=0),
            "entry": CREATED.replace(microsecond=0),
            "gitlaburl": issue_record["issue_url"],
            "gitlabrepo": "project",
            "gitlabstate": issue["state"],
            "gitlabtype": issue_record["record_type"],
            "gitlabtitle": issue["title"],
            "gitlabnumber": str(issue["iid"]),
            "gitlabupdatedat": UPDATED.replace(microsecond=0),
            "gitlabcreatedon": CREATED.replace(microsecond=0),
            "gitlabduedate": DUEDATE,
            "gitlabdescription": issue["description"],
            "gitlabmilestone": issue["milestone"]["title"],
            "gitlabupvotes": 0,
            "gitlabdownvotes": 0,
            "gitlabwip": 1,
            "gitlabauthor": "john_smith",
            "gitlabassignee": "jack_smith",
            "gitlabnamespace": "arbitrary_namespace",
            "gitlabweight": 3,
        }
        actual_output = to_taskwarrior(service, issue_record).to_task_data()

        assert actual_output == expected_output

    def test_custom_todo_priority(self, todo, todo_record, make_service):
        overrides = {"default_todo_priority": "H"}
        service = make_service(**overrides)
        service.import_labels_as_tags = True
        expected_output = {
            "description": "(bw)# - Todo from John Smith for project .. https://my-git.org/arbitrary_username/project/issues/3",
            "project": todo_record["project_name"],
            "priority": overrides["default_todo_priority"],
            "annotations": [],
            "tags": [],
            "due": None,  # currently not parsed for ToDos
            "entry": CREATED.replace(microsecond=0),
            "gitlaburl": todo_record["issue_url"],
            "gitlabrepo": "project",
            "gitlabstate": todo["state"],
            "gitlabtype": todo_record["record_type"],
            "gitlabtitle": "Todo from {} for {}".format(
                todo["author"]["name"], todo["project"]["path"]
            ),
            "gitlabnumber": str(todo["id"]),
            "gitlabupdatedat": UPDATED.replace(microsecond=0),
            "gitlabcreatedon": CREATED.replace(microsecond=0),
            "gitlabduedate": None,  # Currently not parsed for ToDos
            "gitlabdescription": todo["body"],
            "gitlabmilestone": None,
            "gitlabupvotes": 0,
            "gitlabdownvotes": 0,
            "gitlabwip": 0,
            "gitlabauthor": "john_smith",
            "gitlabassignee": None,  # Currently not parsed for ToDos
            "gitlabnamespace": "arbitrary_namespace",
            "gitlabweight": None,  # Currently not parsed for ToDos
        }
        actual_output = to_taskwarrior(service, todo_record).to_task_data()

        assert actual_output == expected_output

    def test_custom_mr_priority(self, issue, mr, mr_record, make_service):
        overrides = {"default_mr_priority": "", "import_labels_as_tags": True}
        service = make_service(**overrides)
        expected_output = {
            "description": "(bw)MR#3 - Add user settings .. https://my-git.org/arbitrary_username/project/merge_requests/3",
            "project": mr_record["project_name"],
            # A blank configured priority means *no* priority.
            "priority": None,
            "annotations": [],
            "tags": ["feature"],
            "due": DUEDATE.replace(microsecond=0),
            "entry": CREATED.replace(microsecond=0),
            "gitlaburl": mr_record["issue_url"],
            "gitlabrepo": "project",
            "gitlabstate": mr["state"],
            "gitlabtype": mr_record["record_type"],
            "gitlabtitle": mr["title"],
            "gitlabnumber": str(mr["iid"]),
            "gitlabupdatedat": UPDATED.replace(microsecond=0),
            "gitlabcreatedon": CREATED.replace(microsecond=0),
            "gitlabduedate": DUEDATE,
            "gitlabdescription": mr["description"],
            "gitlabmilestone": issue["milestone"]["title"],
            "gitlabupvotes": 0,
            "gitlabdownvotes": 0,
            "gitlabwip": 1,
            "gitlabauthor": "john_smith",
            "gitlabassignee": "jack_smith",
            "gitlabnamespace": "arbitrary_namespace",
            "gitlabweight": 3,
        }
        actual_output = to_taskwarrior(service, mr_record).to_task_data()

        assert actual_output == expected_output

    def test_work_in_progress(self, service, issue, issue_record):
        issue_record["work_in_progress"] = False

        expected_output = {
            "description": "(bw)Is#3 - Add user settings .. https://my-git.org/arbitrary_username/project/issues/3",
            "project": issue_record["project_name"],
            "priority": service.config.default_priority,
            "annotations": [],
            "tags": [],
            "due": DUEDATE.replace(microsecond=0),
            "entry": CREATED.replace(microsecond=0),
            "gitlaburl": issue_record["issue_url"],
            "gitlabrepo": "project",
            "gitlabstate": issue["state"],
            "gitlabtype": issue_record["record_type"],
            "gitlabtitle": issue["title"],
            "gitlabnumber": str(issue["iid"]),
            "gitlabupdatedat": UPDATED.replace(microsecond=0),
            "gitlabcreatedon": CREATED.replace(microsecond=0),
            "gitlabduedate": DUEDATE,
            "gitlabdescription": issue["description"],
            "gitlabmilestone": issue["milestone"]["title"],
            "gitlabupvotes": 0,
            "gitlabdownvotes": 0,
            "gitlabwip": 0,
            "gitlabauthor": "john_smith",
            "gitlabassignee": "jack_smith",
            "gitlabnamespace": "arbitrary_namespace",
            "gitlabweight": 3,
        }
        actual_output = to_taskwarrior(service, issue_record).to_task_data()

        assert actual_output == expected_output

    @responses.activate
    def test_issues_from_query(self, issue, make_service):
        overrides = {"issue_query": "issues?state=opened"}
        service = make_service(**overrides)
        responses.get(
            "https://my-git.org/api/v4/issues?state=opened&per_page=100&page=1",
            json=[issue],
        )
        responses.get(
            "https://my-git.org/api/v4/projects/8",
            json={
                "id": 8,
                "path": "arbitrary_username/project",
                "web_url": "example.com",
                "namespace": {"full_path": "arbitrary_username"},
                "path_with_namespace": "arbitrary_username/project",
            },
        )
        responses.get(
            "https://my-git.org/api/v4/projects/8/issues/3/notes?page=1&per_page=100",
            json=[{"author": {"username": "john_smith"}, "body": "Some comment."}],
        )
        gitlab_issue = next(service.issues())
        expected = {
            "annotations": ["@john_smith - Some comment."],
            "description": "(bw)Is#3 - Add user settings .. example.com/issues/3",
            "due": DUEDATE,
            "entry": CREATED,
            "gitlabassignee": "jack_smith",
            "gitlabauthor": "john_smith",
            "gitlabcreatedon": CREATED,
            "gitlabdescription": "",
            "gitlabdownvotes": 0,
            "gitlabmilestone": "v1.0",
            "gitlabnamespace": "arbitrary_username",
            "gitlabnumber": "3",
            "gitlabrepo": "arbitrary_username/project",
            "gitlabstate": "opened",
            "gitlabtitle": "Add user settings",
            "gitlabtype": "issue",
            "gitlabupdatedat": UPDATED,
            "gitlabduedate": DUEDATE,
            "gitlabupvotes": 0,
            "gitlaburl": "example.com/issues/3",
            "gitlabwip": 1,
            "gitlabweight": 3,
            "priority": "M",
            "project": "arbitrary_username/project",
            "tags": [],
        }
        assert gitlab_issue.to_task_data() == expected

    @responses.activate
    def test_mrs_from_query(self, mr, make_service):
        overrides = {
            "include_issues": "false",
            "include_todos": "false",
            "include_merge_requests": "true",
            "merge_request_query": "merge_requests?state=opened",
        }
        service = make_service(**overrides)
        responses.get(
            "https://my-git.org/api/v4/merge_requests?state=opened&per_page=100&page=1",
            json=[mr],
        )
        responses.get(
            "https://my-git.org/api/v4/projects/8",
            json={
                "id": 8,
                "path": "arbitrary_username/project",
                "web_url": "example.com",
                "namespace": {"full_path": "arbitrary_username"},
                "path_with_namespace": "arbitrary_username/project",
            },
        )
        responses.get(
            "https://my-git.org/api/v4/projects/8/"
            + "merge_requests/3/notes?page=1&per_page=100",
            json=[{"author": {"username": "john_smith"}, "body": "Some comment."}],
        )
        gitlab_mr = next(service.issues())
        expected = {
            "annotations": ["@john_smith - Some comment."],
            "description": "(bw)MR#3 - Add user settings .. example.com/merge_requests/3",
            "due": DUEDATE,
            "entry": CREATED,
            "gitlabassignee": "jack_smith",
            "gitlabauthor": "john_smith",
            "gitlabcreatedon": CREATED,
            "gitlabdescription": "",
            "gitlabdownvotes": 0,
            "gitlabmilestone": "v1.0",
            "gitlabnamespace": "arbitrary_username",
            "gitlabnumber": "3",
            "gitlabrepo": "arbitrary_username/project",
            "gitlabstate": "opened",
            "gitlabtitle": "Add user settings",
            "gitlabtype": "merge_request",
            "gitlabupdatedat": UPDATED,
            "gitlabduedate": DUEDATE,
            "gitlabupvotes": 0,
            "gitlaburl": "example.com/merge_requests/3",
            "gitlabwip": 1,
            "gitlabweight": 3,
            "priority": "M",
            "project": "arbitrary_username/project",
            "tags": [],
        }
        assert gitlab_mr.to_task_data() == expected

    @responses.activate
    def test_todos_from_query(self, todo, make_service):
        overrides = {
            "include_issues": "false",
            "include_merge_requests": "false",
            "include_todos": "true",
            "todo_query": "todos?state=pending",
        }
        service = make_service(**overrides)
        responses.get(
            "https://my-git.org/api/v4/todos?state=pending&per_page=100&page=1",
            json=[todo],
        )
        responses.get(
            "https://my-git.org/api/v4/projects/2",
            json={
                "id": 2,
                "path": "arbitrary_namespace/project",
                "web_url": "example.com",
                "namespace": {"full_path": "arbitrary_namespace"},
                "path_with_namespace": "arbitrary_namespace/project",
            },
        )
        responses.get(
            "https://my-git.org/api/v4/projects/arbitrary_namespace%2Fproject?simple=true",
            json={
                "id": 2,
                "path": "arbitrary_namespace/project",
                "web_url": "example.com",
                "namespace": {"full_path": "arbitrary_namespace"},
                "path_with_namespace": "arbitrary_namespace/project",
            },
        )
        gitlab_todo = next(service.issues())
        expected = {
            "annotations": [],
            "description": "(bw)# - Todo from John Smith for project .. "
            "https://my-git.org/arbitrary_username/project/issues/3",
            "due": None,
            "entry": CREATED,
            "gitlabassignee": None,
            "gitlabauthor": "john_smith",
            "gitlabcreatedon": CREATED,
            "gitlabdescription": "Add user settings",
            "gitlabdownvotes": 0,
            "gitlabmilestone": None,
            "gitlabnamespace": "todo",
            "gitlabnumber": "42",
            "gitlabrepo": "project",
            "gitlabstate": "pending",
            "gitlabtitle": "Todo from John Smith for project",
            "gitlabtype": "todo",
            "gitlabupdatedat": UPDATED,
            "gitlabduedate": None,
            "gitlabupvotes": 0,
            "gitlaburl": "https://my-git.org/arbitrary_username/project/issues/3",
            "gitlabwip": 0,
            "gitlabweight": None,
            "priority": "M",
            "project": "project",
            "tags": [],
        }
        assert gitlab_todo.to_task_data() == expected

        overrides = {
            "include_issues": "false",
            "include_merge_requests": "false",
            "include_todos": "true",
            "include_repos": "arbitrary_namespace/project",
            "include_all_todos": "false",
        }
        service = make_service(**overrides)
        gitlab_todo = next(service.issues())
        assert gitlab_todo.to_task_data() == expected

    @responses.activate
    def test_issues(self, service, issue):
        responses.get(
            "https://my-git.org/api/v4/projects?simple=True&archived=False&per_page=100&page=1",
            json=[
                {
                    "id": 8,
                    "path": "arbitrary_username/project",
                    "web_url": "example.com",
                    "namespace": {"full_path": "arbitrary_username"},
                    "path_with_namespace": "arbitrary_username/project",
                }
            ],
        )

        responses.get(
            "https://my-git.org/api/v4/projects/8/issues?state=opened&per_page=100&page=1",
            json=[issue],
        )

        responses.get(
            "https://my-git.org/api/v4/projects/8/issues/3/notes?per_page=100&page=1",
            json=[{"author": {"username": "john_smith"}, "body": "Some comment."}],
        )

        gitlab_issue = next(service.issues())

        expected = {
            "annotations": ["@john_smith - Some comment."],
            "description": "(bw)Is#3 - Add user settings .. example.com/issues/3",
            "due": DUEDATE,
            "entry": CREATED,
            "gitlabassignee": "jack_smith",
            "gitlabauthor": "john_smith",
            "gitlabcreatedon": CREATED,
            "gitlabdescription": "",
            "gitlabdownvotes": 0,
            "gitlabmilestone": "v1.0",
            "gitlabnamespace": "arbitrary_username",
            "gitlabnumber": "3",
            "gitlabrepo": "arbitrary_username/project",
            "gitlabstate": "opened",
            "gitlabtitle": "Add user settings",
            "gitlabtype": "issue",
            "gitlabupdatedat": UPDATED,
            "gitlabduedate": DUEDATE,
            "gitlabupvotes": 0,
            "gitlaburl": "example.com/issues/3",
            "gitlabwip": 1,
            "gitlabweight": 3,
            "priority": "M",
            "project": "arbitrary_username/project",
            "tags": [],
        }

        assert gitlab_issue.to_task_data() == expected

    @responses.activate
    def test_only_if_assigned_user_lookup(self, make_service):
        """Test that only_if_assigned correctly looks up the user and uses first match"""
        # Mock the user lookup API call - WITH username in query string
        responses.get(
            "https://my-git.org/api/v4/users?username=jack_smith",
            json=[
                {
                    "id": 2,
                    "username": "jack_smith",
                    "name": "Jack Smith",
                    "state": "active",
                }
            ],
        )

        overrides = {"only_if_assigned": "jack_smith"}

        # Should not raise an error
        service = make_service(**overrides)

        # Verify service was created successfully
        assert service is not None

    @responses.activate
    def test_only_if_assigned_user_not_found(self, make_service):
        """Test that empty user list causes SystemExit"""
        # Mock empty user lookup response
        responses.get(
            "https://my-git.org/api/v4/users?username=nonexistent_user", json=[]
        )

        overrides = {"only_if_assigned": "nonexistent_user"}

        # Should exit with 1
        with pytest.raises(SystemExit) as cm:
            make_service(**overrides)
        assert cm.value.code == 1

    @responses.activate
    def test_only_if_assigned_multiple_users(self, make_service):
        """Test that multiple users found causes SystemExit"""
        # Mock multiple users with similar names
        responses.get(
            "https://my-git.org/api/v4/users?username=smith",
            json=[
                {
                    "id": 10,
                    "username": "smith",
                    "name": "John Smith",
                    "state": "active",
                },
                {
                    "id": 20,
                    "username": "smithy",
                    "name": "Jane Smith",
                    "state": "active",
                },
            ],
        )

        overrides = {"only_if_assigned": "smith"}

        # Should exit with 1
        with pytest.raises(SystemExit) as cm:
            make_service(**overrides)
        assert cm.value.code == 1
