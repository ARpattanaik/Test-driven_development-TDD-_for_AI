import pytest


@pytest.fixture
def client():
    from app import app

    app.config.update(TESTING=True)
    return app.test_client()
