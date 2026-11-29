import allure


@allure.title("Retrieve user by ID returns correct status, fields, and types")
def test_user_present(api_client):
    """TC-01: Retrieve user ID 1 and validate ID, expected fields, and types."""
    response = api_client.get("users/1")

    assert response.status_code == 200

    body = response.json()

    # Identity: the right user.
    assert body["id"] == 1

    # Expected fields are present.
    assert "name" in body
    assert "username" in body
    assert "email" in body

    # Field types, not just presence (brief: "expected data types").
    assert isinstance(body["id"], int)
    assert isinstance(body["name"], str)
    assert isinstance(body["email"], str)

    # Nested structure parses as expected.
    assert body["address"]["city"] == "Gwenborough"