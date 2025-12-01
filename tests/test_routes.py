import pytest
from app import create_app
import app.routes as routes


@pytest.fixture(autouse=True)
def clear_store():
    # reset the in-memory store before each test
    routes.todos.clear()
    routes.next_id = 1
    yield


def test_empty_list():
    app = create_app()
    client = app.test_client()
    resp = client.get('/api/todos')
    assert resp.status_code == 200
    assert resp.get_json() == []


def test_create_and_get_todo():
    app = create_app()
    client = app.test_client()

    resp = client.post('/api/todos', json={'title': 'Test item'})
    assert resp.status_code == 201
    data = resp.get_json()
    assert data['id'] == 1
    assert data['title'] == 'Test item'
    assert data['done'] is False

    resp2 = client.get('/api/todos/1')
    assert resp2.status_code == 200
    assert resp2.get_json()['title'] == 'Test item'
