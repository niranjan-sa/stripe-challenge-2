import pytest
from unittest.mock import patch, MagicMock
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True 
    with app.test_client() as client:
        yield client


# check out tests
def test_invalid_order_id(client):
    with patch("app.stripe.Refund.create"):
        response = client.post('/orders/abc123/refund')
        data = response.get_json()
    assert response.status_code == 404

def test_valid_order_id(client):
    mock_refund = MagicMock()
    mock_refund.id = "re_test_123"
    with patch("app.stripe.Refund.create", return_value=mock_refund):
        response = client.post('/orders/order_paid/refund')
        data = response.get_json()
    assert response.status_code == 200
    assert "refund_id" in data
    
def test_order_not_paid(client):
    mock_refund = MagicMock()
    mock_refund.id = "re_test_456"
    with patch("app.stripe.Refund.create", return_value=mock_refund):
        response = client.post('/orders/order_pending/refund')
        data = response.get_json()
    assert response.status_code == 400
    