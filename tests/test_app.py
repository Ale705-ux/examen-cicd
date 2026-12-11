from app import app


def cliente():
    app.config["TESTING"] = True
    return app.test_client()


def test_index():
    r = cliente().get("/")
    assert r.status_code == 200


def test_health():
    r = cliente().get("/health")
    assert r.status_code == 200
    assert r.get_json() == {"status": "ok"}
