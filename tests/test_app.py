from app import app


def test_accueil():
    reponse = app.test_client().get("/")
    assert reponse.status_code == 200
    assert reponse.get_json()["message"] == "Bonjour DevOps"


def test_health():
    reponse = app.test_client().get("/health")
    assert reponse.status_code == 200
    assert reponse.get_json() == {"status": "ok"}
