from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def test_health():
    r = client.get('/api/health')
    assert r.status_code == 200
    assert r.json()['status'] == 'ok'


def test_seed_and_list_astronauts():
    # Ensure DB initialized by hitting the app
    r = client.get('/api/astronauts/')
    assert r.status_code == 200


def test_chat():
    r = client.post('/api/ai/chat', json={"message": "I feel stress"})
    assert r.status_code == 200
    data = r.json()
    assert 'reply' in data


