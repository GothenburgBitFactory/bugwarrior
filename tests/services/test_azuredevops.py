from datetime import UTC, datetime
from unittest import mock

import pytest
import requests
import responses

from bugwarrior.services.azuredevops import (
    AzureDevopsIssue,
    AzureDevopsService,
    striphtml,
)

from ..base import validate
from .base import get_mock_service

SERVICE_CONFIG = {
    "service": "azuredevops",
    "organization": "test_organization",
    "project": "test_project",
    "PAT": "myPAT",
}


@pytest.fixture
def record():
    return {
        "_links": {
            "fields": {
                "href": "https://dev.azure.com/test_organization/c2957126-cdef-4f9a-bcc8-09323d1b7095/_apis/wit/fields"
            },
            "html": {
                "href": "https://dev.azure.com/test_organization/c2957126-cdef-4f9a-bcc8-09323d1b7095/_workitems/edit/1"
            },
            "self": {
                "href": "https://dev.azure.com/test_organization/c2957126-cdef-4f9a-bcc8-09323d1b7095/_apis/wit/workItems/1"
            },
            "workItemComments": {
                "href": "https://dev.azure.com/test_organization/c2957126-cdef-4f9a-bcc8-09323d1b7095/_apis/wit/workItems/1/comments"
            },
            "workItemRevisions": {
                "href": "https://dev.azure.com/test_organization/c2957126-cdef-4f9a-bcc8-09323d1b7095/_apis/wit/workItems/1/revisions"
            },
            "workItemType": {
                "href": "https://dev.azure.com/test_organization/c2957126-cdef-4f9a-bcc8-09323d1b7095/_apis/wit/workItemTypes/Impediment"
            },
            "workItemUpdates": {
                "href": "https://dev.azure.com/test_organization/c2957126-cdef-4f9a-bcc8-09323d1b7095/_apis/wit/workItems/1/updates"
            },
        },
        "fields": {
            "Microsoft.VSTS.Common.ClosedBy": {
                "_links": {
                    "avatar": {
                        "href": "https://dev.azure.com/test_organization/_apis/GraphProfile/MemberAvatars/msa.MjhmZjA5NGItMDZiNy03MzgwLTk4YjQtODIwNjU4N2QzODJi"
                    }
                },
                "descriptor": "msa.MjhmZjA5NGItMDZiNy03MzgwLTk4YjQtODIwNjU4N2QzODJi",
                "displayName": "testuser1",
                "id": "28ff094b-06b7-6380-98b4-8206587d382b",
                "imageUrl": "https://dev.azure.com/test_organization/_apis/GraphProfile/MemberAvatars/msa.MjhmZjA5NGItMDZiNy03MzgwLTk4YjQtODIwNjU4N2QzODJi",
                "uniqueName": "testuser1@example.com",
                "url": "https://spsprodcus3.vssps.visualstudio.com/Aa98ad20f-7b43-48c2-9693-ba2dd8786d34/_apis/Identities/28ff094b-06b7-6380-98b4-8206587d382b",
            },
            "Microsoft.VSTS.Common.ClosedDate": "2020-07-08T19:55:46.113Z",
            "Microsoft.VSTS.Common.Priority": 2,
            "Microsoft.VSTS.Common.StateChangeDate": "2020-07-08T19:55:46.113Z",
            "System.AreaPath": "test_project",
            "System.AssignedTo": {
                "_links": {
                    "avatar": {
                        "href": "https://dev.azure.com/test_organization/_apis/GraphProfile/MemberAvatars/msa.MjhmZjA5NGItMDZiNy03MzgwLTk4YjQtODIwNjU4N2QzODJi"
                    }
                },
                "descriptor": "msa.MjhmZjA5NGItMDZiNy03MzgwLTk4YjQtODIwNjU4N2QzODJi",
                "displayName": "testuser1",
                "id": "28ff094b-06b7-6380-98b4-8206587d382b",
                "imageUrl": "https://dev.azure.com/test_organization/_apis/GraphProfile/MemberAvatars/msa.MjhmZjA5NGItMDZiNy03MzgwLTk4YjQtODIwNjU4N2QzODJi",
                "uniqueName": "testuser1@example.com",
                "url": "https://spsprodcus3.vssps.visualstudio.com/Aa98ad20f-7b43-48c2-9693-ba2dd8786d34/_apis/Identities/28ff094b-06b7-6380-98b4-8206587d382b",
            },
            "System.ChangedBy": {
                "_links": {
                    "avatar": {
                        "href": "https://dev.azure.com/test_organization/_apis/GraphProfile/MemberAvatars/msa.MjhmZjA5NGItMDZiNy03MzgwLTk4YjQtODIwNjU4N2QzODJi"
                    }
                },
                "descriptor": "msa.MjhmZjA5NGItMDZiNy03MzgwLTk4YjQtODIwNjU4N2QzODJi",
                "displayName": "testuser1",
                "id": "28ff094b-06b7-6380-98b4-8206587d382b",
                "imageUrl": "https://dev.azure.com/test_organization/_apis/GraphProfile/MemberAvatars/msa.MjhmZjA5NGItMDZiNy03MzgwLTk4YjQtODIwNjU4N2QzODJi",
                "uniqueName": "testuser1@example.com",
                "url": "https://spsprodcus3.vssps.visualstudio.com/Aa98ad20f-7b43-48c2-9693-ba2dd8786d34/_apis/Identities/28ff094b-06b7-6380-98b4-8206587d382b",
            },
            "System.ChangedDate": "2020-07-08T19:55:46.113Z",
            "System.CommentCount": 1,
            "System.CreatedBy": {
                "_links": {
                    "avatar": {
                        "href": "https://dev.azure.com/test_organization/_apis/GraphProfile/MemberAvatars/msa.MTU2MzZhMTEtZDA2Ny03ZWE5LTllNzItNWQ5ODhjMTYzMWM0"
                    }
                },
                "descriptor": "msa.MTU2MzZhMTEtZDA2Ny03ZWE5LTllNzItNWQ5ODhjMTYzMWM0",
                "displayName": "testuser2",
                "id": "15636a11-d067-6ea9-9e72-5d988c1631c4",
                "imageUrl": "https://dev.azure.com/test_organization/_apis/GraphProfile/MemberAvatars/msa.MTU2MzZhMTEtZDA2Ny03ZWE5LTllNzItNWQ5ODhjMTYzMWM0",
                "uniqueName": "testuser2@example.com",
                "url": "https://spsprodcus3.vssps.visualstudio.com/Aa98ad20f-7b43-48c2-9693-ba2dd8786d34/_apis/Identities/15636a11-d067-6ea9-9e72-5d988c1631c4",
            },
            "System.CreatedDate": "2020-07-08T17:31:46.493Z",
            "System.Description": "<h1> This Description has some html in it </h1>",
            "System.IterationPath": "test_project\\2020.4",
            "System.Reason": "Impediment removed",
            "System.State": "Closed",
            "System.TeamProject": "test_project",
            "System.Title": "Example Title",
            "System.WorkItemType": "Impediment",
        },
        "id": 1,
        "rev": 4,
        "url": "https://dev.azure.com/test_organization/c2957126-cdef-4f9a-bcc8-09323d1b7095/_apis/wit/workItems/1",
    }


class TestAzureDevopsConfig:
    @pytest.fixture
    def config(self):
        return {
            "general": {"targets": ["myservice"]},
            "myservice": {"service": "azuredevops"},
        }

    def test_validate_config_required_fields(self, config):
        config["myservice"].update(
            {
                "organization": "test_organization",
                "project": "test_project",
                "PAT": "myPAT",
            }
        )
        validate(config)

    def test_validate_config_no_organization(self, config, assert_validation_error):
        config["myservice"].update({"project": "test_project", "PAT": "myPAT"})

        assert_validation_error(config, "[myservice]\norganization  <- Field required")

    def test_validate_config_no_project(self, config, assert_validation_error):
        config["myservice"].update({"organization": "http://one.com/", "PAT": "myPAT"})

        assert_validation_error(config, "[myservice]\nproject  <- Field required")

    def test_validate_config_no_PAT(self, config):
        config["myservice"].update(
            {"organization": "http://one.com/", "project": "test_project"}
        )

        validate(config)


def test_entra_auth_without_pat():
    credential = mock.MagicMock()
    credential.get_token.return_value.token = "entra-token"
    identity = mock.MagicMock()
    identity.DefaultAzureCredential.return_value = credential
    with mock.patch.dict("sys.modules", {"azure.identity": identity}):
        service = get_mock_service(
            AzureDevopsService, {k: v for k, v in SERVICE_CONFIG.items() if k != "PAT"}
        )
    credential.get_token.assert_called_once_with(
        "499b84ac-1321-427f-aa17-267ca6975798/.default"
    )
    assert service.client.session.headers["authorization"] == "Bearer entra-token"


def test_entra_missing_extra_has_install_guidance(caplog):
    with (
        mock.patch.dict("sys.modules", {"azure.identity": None}),
        pytest.raises(SystemExit),
    ):
        get_mock_service(
            AzureDevopsService, {k: v for k, v in SERVICE_CONFIG.items() if k != "PAT"}
        )
    assert "bugwarrior[entra]" in caplog.text


def test_entra_credential_failure_has_guidance(caplog):
    identity = mock.MagicMock()
    identity.DefaultAzureCredential.return_value.get_token.side_effect = RuntimeError(
        "failed"
    )
    with (
        mock.patch.dict("sys.modules", {"azure.identity": identity}),
        pytest.raises(SystemExit),
    ):
        get_mock_service(
            AzureDevopsService, {k: v for k, v in SERVICE_CONFIG.items() if k != "PAT"}
        )
    assert "DefaultAzureCredential" in caplog.text
    assert "az login" in caplog.text


def test_entra_401_does_not_instruct_user_to_check_pat(caplog):
    identity = mock.MagicMock()
    identity.DefaultAzureCredential.return_value.get_token.return_value.token = "token"
    with mock.patch.dict("sys.modules", {"azure.identity": identity}):
        service = get_mock_service(
            AzureDevopsService, {k: v for k, v in SERVICE_CONFIG.items() if k != "PAT"}
        )
    service.client.session.post = mock.Mock(return_value=mock.Mock(status_code=401))
    with pytest.raises(SystemExit):
        service.client.get_work_items_from_query("SELECT [System.Id] FROM workitems")
    assert "DefaultAzureCredential" in caplog.text
    assert "check 'PAT'" not in caplog.text


@pytest.mark.parametrize("pat", ["myPAT", ":myPAT", "@oracle:eval:unused"])
def test_pat_auth_preserves_basic_and_oracle(pat):
    with mock.patch(
        "bugwarrior.config.secrets.get_service_password", return_value="myPAT"
    ) as secret:
        service = get_mock_service(AzureDevopsService, {**SERVICE_CONFIG, "PAT": pat})
    assert service.client.session.headers["authorization"] == "Basic Om15UEFU"
    assert secret.called == pat.startswith("@oracle:")


def test_empty_configured_pat_uses_keyring():
    with mock.patch(
        "bugwarrior.config.secrets.get_service_password", return_value="myPAT"
    ) as secret:
        service = get_mock_service(AzureDevopsService, {**SERVICE_CONFIG, "PAT": ""})
    secret.assert_called_once()
    assert service.client.session.headers["authorization"] == "Basic Om15UEFU"


def test_pat_401_guides_pat_user(caplog):
    service = get_mock_service(AzureDevopsService, SERVICE_CONFIG)
    service.client.session.post = mock.Mock(return_value=mock.Mock(status_code=401))
    with pytest.raises(SystemExit):
        service.client.get_work_items_from_query("query")
    assert "check 'PAT'" in caplog.text


@pytest.mark.parametrize("mode", ["pat", "entra"])
@pytest.mark.parametrize("endpoint", ["query", "work_item", "comments"])
@responses.activate
def test_403_reports_permissions_guidance(mode, endpoint, record, caplog):
    identity = mock.MagicMock()
    identity.DefaultAzureCredential.return_value.get_token.return_value.token = "token"
    config = (
        SERVICE_CONFIG
        if mode == "pat"
        else {k: v for k, v in SERVICE_CONFIG.items() if k != "PAT"}
    )
    with mock.patch.dict("sys.modules", {"azure.identity": identity}):
        client = get_mock_service(AzureDevopsService, config).client
    url = {
        "query": f"{client.base_url}/wiql",
        "work_item": f"{client.base_url}/workitems/1",
        "comments": record["_links"]["workItemComments"]["href"],
    }[endpoint]
    responses.add(
        responses.POST if endpoint == "query" else responses.GET,
        url,
        status=403,
        json={"message": "Access denied"},
    )

    request = {
        "query": lambda: client.get_work_items_from_query("query"),
        "work_item": lambda: client.get_work_item(1),
        "comments": lambda: client.get_workitem_comments(record),
    }[endpoint]
    with pytest.raises(SystemExit) as exc:
        request()

    assert exc.value.code == 1
    assert "HTTP 403" in caplog.text
    assert "permissions" in caplog.text.lower()
    assert "project" in caplog.text.lower()
    assert "myPAT" not in caplog.text
    assert "token" not in caplog.text.lower()


@pytest.mark.parametrize("mode", ["pat", "entra"])
@pytest.mark.parametrize("endpoint", ["work_item", "comments"])
def test_get_401_reports_authentication_guidance(mode, endpoint, record, caplog):
    identity = mock.MagicMock()
    identity.DefaultAzureCredential.return_value.get_token.return_value.token = "token"
    config = (
        SERVICE_CONFIG
        if mode == "pat"
        else {k: v for k, v in SERVICE_CONFIG.items() if k != "PAT"}
    )
    with mock.patch.dict("sys.modules", {"azure.identity": identity}):
        service = get_mock_service(AzureDevopsService, config)
    response = mock.Mock(status_code=401)
    service.client.session.get = mock.Mock(return_value=response)

    def request():
        if endpoint == "work_item":
            return service.client.get_work_item(1)
        return service.client.get_workitem_comments(record)

    with pytest.raises(SystemExit) as exc:
        request()

    assert exc.value.code == 1
    assert "HTTP 401" in caplog.text
    assert ("check 'PAT'" in caplog.text) == (mode == "pat")
    assert ("DefaultAzureCredential" in caplog.text) == (mode == "entra")
    response.json.assert_not_called()


@pytest.mark.parametrize("mode", ["pat", "entra"])
def test_comment_link_rejects_cross_origin_without_sending_credentials(mode, record):
    identity = mock.MagicMock()
    identity.DefaultAzureCredential.return_value.get_token.return_value.token = "token"
    config = (
        SERVICE_CONFIG
        if mode == "pat"
        else {k: v for k, v in SERVICE_CONFIG.items() if k != "PAT"}
    )
    with mock.patch.dict("sys.modules", {"azure.identity": identity}):
        client = get_mock_service(AzureDevopsService, config).client
    record["_links"]["workItemComments"]["href"] = "https://attacker.example/comments"
    with (
        mock.patch.object(client.session, "send") as send,
        pytest.raises(ValueError, match="Untrusted Azure DevOps comment URL"),
    ):
        client.get_workitem_comments(record)
    send.assert_not_called()


@pytest.mark.parametrize(
    "url",
    [
        "http://dev.azure.com/comments",
        "https://dev.azure.com.attacker.example/comments",
        "https://dev.azure.com@attacker.example/comments",
        "https://user@dev.azure.com/comments",
        "https://dev.azure.com:444/comments",
        "https://dev.azure.com:0/comments",
        "https://dev.azure.com:bad/comments",
        "//dev.azure.com/comments",
        "https://dev.azure.com\\@attacker.example/comments",
        "https://dev.azure.com/\ncomments",
    ],
)
def test_comment_link_rejects_unsafe_urls(url, record):
    client = get_mock_service(AzureDevopsService, SERVICE_CONFIG).client
    record["_links"]["workItemComments"]["href"] = url
    with (
        mock.patch.object(client.session, "send") as send,
        pytest.raises(ValueError, match="Untrusted Azure DevOps comment URL"),
    ):
        client.get_workitem_comments(record)
    send.assert_not_called()


@pytest.mark.parametrize(
    ("host", "url"),
    [
        (
            "dev.azure.com",
            "https://DEV.AZURE.COM:443/org/project/_apis/wit/comments?api-version=7.1",
        ),
        (
            "example.visualstudio.com",
            "https://example.visualstudio.com/org/_apis/wit/comments",
        ),
        (
            "ado.example.com:8443/tfs",
            "https://ado.example.com:8443/tfs/project/_apis/wit/comments",
        ),
    ],
)
@responses.activate
def test_comment_link_accepts_configured_https_origin(host, url, record):
    client = get_mock_service(
        AzureDevopsService, {**SERVICE_CONFIG, "host": host}
    ).client
    record["_links"]["workItemComments"]["href"] = url
    responses.add(responses.GET, url, json={"comments": [{"text": "hello"}]})
    assert client.get_workitem_comments(record) == [{"text": "hello"}]
    assert responses.calls[0].request.headers["Authorization"] == "Basic Om15UEFU"


@pytest.mark.parametrize("endpoint", ["work_item", "query", "comments"])
@responses.activate
def test_authenticated_requests_reject_redirects(endpoint, record):
    client = get_mock_service(AzureDevopsService, SERVICE_CONFIG).client
    comment_url = record["_links"]["workItemComments"]["href"]
    url = {
        "work_item": f"{client.base_url}/workitems/1",
        "query": f"{client.base_url}/wiql",
        "comments": comment_url,
    }[endpoint]
    method = responses.POST if endpoint == "query" else responses.GET
    responses.add(
        method, url, status=302, headers={"Location": "http://dev.azure.com/steal"}
    )
    responses.add(responses.GET, "http://dev.azure.com/steal", json={}, status=200)

    def request():
        if endpoint == "query":
            client.get_work_items_from_query("query")
        elif endpoint == "work_item":
            client.get_work_item(1)
        else:
            client.get_workitem_comments(record)

    with pytest.raises(requests.HTTPError, match="redirects are not allowed"):
        request()
    assert len(responses.calls) == 1


class TestAzureDevopsService:
    @pytest.fixture
    def make_service(self, record):
        def make(**overrides):
            service = get_mock_service(
                AzureDevopsService, {**SERVICE_CONFIG, **overrides}
            )
            service.client = mock.MagicMock()
            service.client.get_parent_name.return_value = None
            service.client.get_work_items_from_query.return_value = [1]
            service.client.get_work_item.return_value = record
            return service

        return make

    @pytest.fixture
    def service(self, make_service):
        return make_service()

    def test_to_taskwarrior(self, service, record):
        issue = service.get_issue_for_record(record)
        extra = {
            "project": None,
            "annotations": [],
            "namespace": "test_organization\\test_project",
        }
        issue.extra.update(extra)

        expected = {
            "adotitle": record["fields"]["System.Title"],
            "adodescription": striphtml(record["fields"]["System.Description"]),
            "adoid": record["id"],
            "adourl": record["_links"]["html"]["href"],
            "adotype": record["fields"]["System.WorkItemType"],
            "adostate": record["fields"]["System.State"],
            "adopriority": record["fields"]["Microsoft.VSTS.Common.Priority"],
            "priority": "M",
            "project": None,
            "annotations": [],
            "adonamespace": "test_organization\\test_project",
            "entry": datetime(2020, 7, 8, 17, 31, 46, 0, tzinfo=UTC),
            "end": datetime(2020, 7, 8, 19, 55, 46, 0, tzinfo=UTC),
            "adoactivity": "",
            "adoremainingwork": None,
            "adoparent": None,
        }
        actual_output = issue.to_taskwarrior().to_task_data()
        assert actual_output == expected

    @pytest.mark.parametrize(
        ("priority", "expected"), AzureDevopsIssue.PRIORITY_MAP.items()
    )
    def test_priority(self, service, record, priority, expected):
        # The API returns the priority as an integer.
        record["fields"]["Microsoft.VSTS.Common.Priority"] = priority
        issue = service.get_issue_for_record(record)

        assert issue.get_priority() == expected

    def test_issues(self, service):
        expected = {
            "project": None,
            "priority": "M",
            "annotations": [],
            "tags": [],
            "entry": datetime(2020, 7, 8, 17, 31, 46, 0, tzinfo=UTC),
            "end": datetime(2020, 7, 8, 19, 55, 46, 0, tzinfo=UTC),
            "adotitle": "Example Title",
            "adodescription": " This Description has some html in it ",
            "adoid": 1,
            "adourl": "https://dev.azure.com/test_organization/c2957126-cdef-4f9a-bcc8-09323d1b7095/_workitems/edit/1",
            "adotype": "Impediment",
            "adostate": "Closed",
            "adoactivity": "",
            "adopriority": 2,
            "adoremainingwork": None,
            "adoparent": None,
            "adonamespace": "test_organization\\test_project",
            "description": "(bw)Impediment#1 - Example Title .. https://dev.azure.com/test_organization/c2957126-cdef-4f9a-bcc8-09323d1b7095/_workitems/edit/1",
        }
        task = next(service.issues())
        assert task.to_task_data() == expected

    def test_issues_wiql_filter(self, make_service):
        expected = {
            "project": None,
            "priority": "M",
            "annotations": [],
            "tags": [],
            "entry": datetime(2020, 7, 8, 17, 31, 46, 0, tzinfo=UTC),
            "end": datetime(2020, 7, 8, 19, 55, 46, 0, tzinfo=UTC),
            "adotitle": "Example Title",
            "adodescription": " This Description has some html in it ",
            "adoid": 1,
            "adourl": "https://dev.azure.com/test_organization/c2957126-cdef-4f9a-bcc8-09323d1b7095/_workitems/edit/1",
            "adotype": "Impediment",
            "adostate": "Closed",
            "adoactivity": "",
            "adopriority": 2,
            "adoremainingwork": None,
            "adoparent": None,
            "adonamespace": "test_organization\\test_project",
            "description": "(bw)Impediment#1 - Example Title .. https://dev.azure.com/test_organization/c2957126-cdef-4f9a-bcc8-09323d1b7095/_workitems/edit/1",
        }
        service = make_service(wiql_filter="something")
        task = next(service.issues())
        assert task.to_task_data() == expected
