"""Tests that fail on purpose, to demonstrate failure capture in the report.

These make real API calls, then assert something that is deliberately wrong,
so the Allure report shows the request/response bodies next to the traceback.
"""
import allure


@allure.title("[Intentional fail] User ID 1 wrongly expected to be 999")
def test_user_id_mismatch_fails(api_client):
    response = api_client.get("users/1")
    assert response.status_code == 200

    body = response.json()
    # Wrong on purpose: the real id is 1, not 999.
    assert body["id"] == 999


@allure.title("[Intentional fail] Created post wrongly expected to echo title 'WRONG'")
def test_create_post_mismatch_fails(api_client):
    payload = {
        "userId": 1,
        "title": "QA automation test post",
        "body": "Created by the API automation framework.",
    }
    response = api_client.post("posts", json=payload)
    assert response.status_code == 201

    body = response.json()
    # Wrong on purpose: the echoed title is the one we sent, not "WRONG".
    assert body["title"] == "WRONG"
