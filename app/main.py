
from flask import Flask, jsonify
from datetime import datetime, timezone

app = Flask(__name__)

PRODUCTS = [
    {"id": 1, "name": "Laptop", "price": 899.99},
    {"id": 2, "name": "Smartphone", "price": 599.99},
    {"id": 3, "name": "Headphones", "price": 79.99},
]


@app.route("/")
def home():
    return jsonify({
        "application": "ShopEase API",
        "message": "Welcome to the ShopEase e-commerce service!",
        "status": "running"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }), 200


@app.route("/ready")
def ready():
    return jsonify({
        "status": "ready"
    }), 200


@app.route("/api/products")
def products():
    return jsonify({
        "count": len(PRODUCTS),
        "products": PRODUCTS
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
