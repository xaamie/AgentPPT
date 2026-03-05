from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def test_health():
    r = client.get('/health')
    assert r.status_code == 200
    assert r.json()['status'] == 'ok'


def test_project_synthesis_deck_flow():
    project = client.post('/api/v1/projects', json={'name': 'T1', 'owner': 'owner@example.com'}).json()
    pid = project['id']

    src = client.post(
        f'/api/v1/projects/{pid}/sources',
        json={'type': 'file', 'uri': 's3://bucket/doc.pdf', 'metadata': {}},
    )
    assert src.status_code == 200

    syn = client.post(f'/api/v1/projects/{pid}/synthesis')
    assert syn.status_code == 200
    assert len(syn.json()['themes']) >= 1

    deck = client.post(
        f'/api/v1/projects/{pid}/decks',
        json={'audience': 'Exec', 'slide_count': 10, 'tone': 'analytical', 'citation_style': 'footnotes'},
    )
    assert deck.status_code == 200
    assert deck.json()['pptx_uri'].endswith('.pptx')
