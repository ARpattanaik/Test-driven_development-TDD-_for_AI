def test_registration_page_has_labeled_fields_and_disabled_register_button(client):
    response = client.get("/")

    assert response.status_code == 200
    page = response.text
    assert '<label for="username">Username</label>' in page
    assert '<label for="password">Password</label>' in page
    assert 'id="register-button"' in page
    assert "disabled" in page


def test_server_rejects_username_with_non_alphanumeric_characters(client):
    response = client.post(
        "/",
        data={"username": "not valid!", "password": "Strong1!"},
    )

    assert response.status_code == 400
    assert "Username must contain only ASCII letters and numbers." in response.text


def test_server_rejects_password_missing_required_character_types(client):
    response = client.post(
        "/",
        data={"username": "ValidUser7", "password": "noupper1!"},
    )

    assert response.status_code == 400
    assert "Password must be at least 6 characters and include uppercase, lowercase, a digit, and ASCII punctuation." in response.text


def test_server_accepts_a_valid_registration(client):
    response = client.post(
        "/",
        data={"username": "ValidUser7", "password": "Strong1!"},
    )

    assert response.status_code == 200
    assert "Registration complete for ValidUser7." in response.text
