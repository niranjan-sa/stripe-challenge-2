import stripe
from flask import Flask, jsonify
from db import get_order, update_order
import config

stripe.api_key = config.STRIPE_SECRET_KEY

app = Flask(__name__)


@app.route("/orders/<order_id>", methods=["GET"])
def order_status(order_id):
    order = get_order(order_id)
    if not order:
        return jsonify({"error": "Order not found"}), 404
    return jsonify(order)


# TODO: implement POST /orders/<order_id>/refund
@app.route("/orders/<order_id>/refund", methods=["POST"])
def order_refund(order_id):
    order = get_order(order_id)
    if not order:
        return jsonify({"error": "Order not found"}), 404
    
    status = order['status']
    if status.lower() != 'paid':
        return jsonify({"error": "Order is not eligible for refund"}), 400
    
    refund = stripe.Refund.create(payment_intent=order['payment_intent_id'])
    if not refund:
        return jsonify({"error": "Could not create a refund."}), 400

    update_order(order_id, {'status': 'refunded'})
    return jsonify({"refund_id": refund.id})


if __name__ == "__main__":
    app.run(debug=True)
