import pytest
from app import app, get_member_count, get_active_member_count, get_class_count

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

# --- Test home route ---
def test_home_route(client):
    response = client.get('/')
    assert response.status_code == 200
    data = response.get_json()
    assert data['gym'] == 'ACEest Fitness & Gym'

# --- Test members route ---
def test_get_members(client):
    response = client.get('/members')
    assert response.status_code == 200
    data = response.get_json()
    assert 'members' in data
    assert data['total'] == 3

# --- Test active members ---
def test_get_active_members(client):
    response = client.get('/members/active')
    assert response.status_code == 200
    data = response.get_json()
    assert data['total'] == 2  # Alice and Bob are Active

# --- Test classes route ---
def test_get_classes(client):
    response = client.get('/classes')
    assert response.status_code == 200
    data = response.get_json()
    assert data['total'] == 3

# --- Test available classes ---
def test_get_available_classes(client):
    response = client.get('/classes/available')
    assert response.status_code == 200
    data = response.get_json()
    assert data['total'] > 0

# --- Test health check ---
def test_health_check(client):
    response = client.get('/health')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'healthy'

# --- Test helper functions ---
def test_member_count():
    assert get_member_count() == 3

def test_active_member_count():
    assert get_active_member_count() == 2

def test_class_count():
    assert get_class_count() == 3