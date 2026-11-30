import pytest
from threading import Thread

from werkzeug.serving import make_server


@pytest.fixture
def client():
    from app import app

    app.config.update(TESTING=True)
    return app.test_client()


@pytest.fixture
def live_server():
    from app import app

    server = make_server("127.0.0.1", 0, app)
    thread = Thread(target=server.serve_forever)
    thread.start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()
    thread.join()
