from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from ..extensions import limiter

product_bp = Blueprint("products", __name__)

#  Your existing data
products = [
    {"id": 1, "name": "Fancy Sarees", "price": 2999, "category": "Sarees"},
    {"id": 2, "name": "Soft Silk Sarees", "price": 999, "category": "Sarees"},
    {"id": 3, "name": "Soft Sandals", "price": 1299, "category": "Footwear"},
    {"id": 4, "name": "Comfort Sandals", "price": 1999, "category": "Footwear"},
    {"id": 5, "name": "Fancy Blouses", "price": 999, "category": "Blouses"},
    {"id": 6, "name": "Embroidered Blouses", "price": 1599, "category": "Blouses"},
]

#  GET all products
@product_bp.route("/", methods=["GET"])
@jwt_required()
@limiter.limit("10 per minute")
def get_products():
    return jsonify(products)

#  GET single product
@product_bp.route("/<int:product_id>", methods=["GET"])
@jwt_required()
def get_product(product_id):
    product = next((p for p in products if p["id"] == product_id), None)
    if product:
        return jsonify(product)
    return jsonify({"error": "Product not found"}), 404

#  ADD product
@product_bp.route("/", methods=["POST"])
@jwt_required()
def add_product():
    data = request.get_json()

    new_product = {
        "id": len(products) + 1,
        "name": data.get("name"),
        "price": data.get("price"),
        "category": data.get("category")
    }

    products.append(new_product)
    return jsonify(new_product), 201

#  FILTER by category
@product_bp.route("/category/<string:category>", methods=["GET"])
@jwt_required()
def get_by_category(category):
    filtered = [p for p in products if p["category"].lower() == category.lower()]
    return jsonify(filtered)
