import allure
import pytest


@allure.title("Retrieve posts filtered by userId={user_id} returns only that user's posts")
@pytest.mark.parametrize("user_id", [1, 2])
def test_get_posts_filtered_by_user(api_client, user_id):
    """TC-03 / TC-04: Posts filtered by userId return only that user's posts."""
    response = api_client.get("posts", params={"userId": user_id})

    assert response.status_code == 200

    body = response.json()
    assert isinstance(body, list)
    assert len(body) > 0  # the filter should return at least one post

    # The filtering contract: every returned post belongs to the requested user.
    assert all(post["userId"] == user_id for post in body)


@allure.title("Retrieve post by ID returns correct status and field types")
def test_get_post_one(api_client):
    """TC-02: Retrieve post ID 1 and validate its field types."""
    response = api_client.get("posts/1")

    assert response.status_code == 200

    body = response.json()
    assert body["id"] == 1

    # Validate field types, not just presence (brief: "field types").
    assert isinstance(body["id"], int)
    assert isinstance(body["userId"], int)
    assert isinstance(body["title"], str)
    assert isinstance(body["body"], str)


@allure.title("Create a post returns 201 and echoes the submitted payload")
def test_create_post(api_client):
    """TC-05: Create a post and validate the echoed payload and status."""
    payload = {
        "userId": 1,
        "title": "QA automation test post",
        "body": "Created by the API automation framework.",
    }

    response = api_client.post("posts", json=payload)

    # 201 is the documented creation status for JSONPlaceholder.
    assert response.status_code == 201

    body = response.json()
    # The mock echoes the payload back; assert the values round-trip.
    assert body["userId"] == payload["userId"]
    assert body["title"] == payload["title"]
    assert body["body"] == payload["body"]
    # The mock assigns a new id even though nothing is really persisted.
    assert "id" in body


@allure.title("Custom header supplied per-request is sent with the request")
def test_custom_header_is_sent(api_client):
    """TC-07: A custom header supplied per-request is actually sent."""
    custom_headers = {"X-Request-Source": "qa-automation"}

    response = api_client.get("posts/1", headers=custom_headers)

    assert response.status_code == 200
    # response.request.headers holds what the framework actually sent,
    # so we verify the header without needing the server to echo it back.
    assert response.request.headers["X-Request-Source"] == "qa-automation"
