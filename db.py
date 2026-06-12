_orders = {
    "order_paid": {
        "order_id": "order_paid",
        "status": "paid",
        "payment_intent_id": "pi_test_123",
        "total": 6000,
    },
    "order_pending": {
        "order_id": "order_pending",
        "status": "pending",
        "payment_intent_id": "pi_test_456",
        "total": 3000,
    },
}


def get_order(order_id: str) -> dict | None:
    return _orders.get(order_id)


def update_order(order_id: str, updates: dict):
    if order_id in _orders:
        _orders[order_id].update(updates)
