from playwright.sync_api import expect


def test_register_button_tracks_valid_fields_in_the_browser(page, live_server):
    page.goto(live_server)

    register_button = page.get_by_role("button", name="Register")
    expect(register_button).to_be_disabled()

    page.get_by_label("Username").fill("ValidUser7")
    page.get_by_label("Password").fill("Strong1!")
    expect(register_button).to_be_enabled()

    page.get_by_label("Username").fill("not valid")
    expect(register_button).to_be_disabled()


def test_password_visibility_control_preserves_the_password(page, live_server):
    page.goto(live_server)
    password = page.get_by_label("Password")
    password.fill("Strong1!")

    page.get_by_role("button", name="Show password").click()
    expect(password).to_have_attribute("type", "text")
    expect(password).to_have_value("Strong1!")

    page.get_by_role("button", name="Hide password").click()
    expect(password).to_have_attribute("type", "password")
