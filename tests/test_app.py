import app as quicknotes


def make_client(tmp_path, monkeypatch):
    monkeypatch.setattr(quicknotes, "DATA_DIR", str(tmp_path))
    monkeypatch.setattr(quicknotes, "NOTES_FILE", str(tmp_path / "notes.txt"))
    return quicknotes.app.test_client()


def test_health(tmp_path, monkeypatch):
    client = make_client(tmp_path, monkeypatch)
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"


def test_add_and_list_note(tmp_path, monkeypatch):
    client = make_client(tmp_path, monkeypatch)
    assert client.get("/notes").get_json() == {"notes": []}
    res = client.post("/notes", json={"text": "buy milk"})
    assert res.status_code == 201
    assert client.get("/notes").get_json() == {"notes": ["buy milk"]}


def test_empty_note_is_rejected(tmp_path, monkeypatch):
    client = make_client(tmp_path, monkeypatch)
    res = client.post("/notes", json={"text": "   "})
    assert res.status_code == 400
