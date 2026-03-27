import json
import os
from flask import Flask, jsonify, request

app = Flask(__name__)

with open(os.path.join(os.path.dirname(__file__), "data", "customers.json")) as f:
    customers = json.load(f)


@app.route("/api/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/api/customers")
def get_customers():
    page = int(request.args.get("page", 1))
    limit = int(request.args.get("limit", 10))
    start = (page - 1) * limit
    end = start + limit
    return jsonify({
        "data": customers[start:end],
        "total": len(customers),
        "page": page,
        "limit": limit
    })


@app.route("/api/customers/<customer_id>")
def get_customer(customer_id):
    customer = None
    for c in customers:
        if c["customer_id"] == customer_id:
            customer = c
            break
    if customer is None:
        return jsonify({"error": "Customer not found"}), 404
    return jsonify(customer)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
