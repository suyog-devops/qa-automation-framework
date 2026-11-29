import allure
import pytest
import requests

from clients.api_client.rest_client import ApiClient


@allure.title("Invalid endpoint returns a 404 error response")
def test_invalid_endpoint_returns_404(api_client):
    """TC-08: An invalid resource returns a 404 response (NOT an exception).

    requests does not raise on 4xx/5xx; the server answered, just with a
    failure status. So this is a plain assertion on the response.
    """
    response = api_client.get("posts/99999")

    assert response.status_code == 404
    # JSONPlaceholder returns an empty object for a missing resource.
    assert response.json() == {}


@allure.title("Connection failure raises a network exception, not a response")
def test_connection_failure_raises_exception():
    """TC-09: A network failure raises a RequestException (NO response).

    Unlike TC-08, there is no HTTP response here. We point the client at a
    host that cannot be resolved and assert the framework surfaces the
    network exception instead of silently passing.
    """
    unreachable_client = ApiClient("http://this-host-does-not-exist.invalid", timeout=2)

    # RequestException is the base class for ConnectionError and Timeout,
    # so this passes whether the failure is a DNS/connection error or a timeout.
    with pytest.raises(requests.exceptions.RequestException):
        unreachable_client.get("posts/1")
