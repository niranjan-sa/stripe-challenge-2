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


if __name__ == "__main__":
    app.run(debug=True)
