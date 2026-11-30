def test_registration_page_has_labeled_fields_and_disabled_register_button(client):
    response = client.get("/")

    assert response.status_code == 200
    page = response.text
    assert '<label for="username">Username</label>' in page
    assert '<label for="password">Password</label>' in page
    assert 'id="register-button"' in page
    assert "disabled" in page
