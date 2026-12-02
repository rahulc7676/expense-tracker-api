
from flask import jsonify, request
from app.models import (
    get_all_expenses,
    create_expense,
    update_expense,
    delete_expense
)


def register_routes(app):

    @app.route("/", methods=["GET"])
    def home():
        return jsonify({
            "message": "Expense Tracker API is running"
        })

    @app.route("/health", methods=["GET"])
    def health():
        return jsonify({"status": "healthy"})

    @app.route("/expenses", methods=["GET"])
    def get_expenses():
        return jsonify(get_all_expenses())

    @app.route("/expenses", methods=["POST"])
    def add_expense():
        data = request.get_json(silent=True) or {}

        description = data.get("description")
        amount = data.get("amount")
        category = data.get("category", "General")

        if not description or amount is None:
            return jsonify({
                "error": "Description and amount are required"
            }), 400

        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError
        except (ValueError, TypeError):
            return jsonify({
                "error": "Amount must be a positive number"
            }), 400

        expense_id = create_expense(
            description, amount, category
        )

        return jsonify({
            "id": expense_id,
            "description": description,
            "amount": amount,
            "category": category
        }), 201

    @app.route("/expenses/<int:expense_id>", methods=["PUT"])
    def edit_expense(expense_id):
        data = request.get_json(silent=True) or {}

        description = data.get("description")
        amount = data.get("amount")
        category = data.get("category", "General")

        if not description or amount is None:
            return jsonify({
                "error": "Description and amount are required"
            }), 400

        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError
        except (ValueError, TypeError):
            return jsonify({
                "error": "Amount must be a positive number"
            }), 400

        updated = update_expense(
            expense_id, description, amount, category
        )

        if not updated:
            return jsonify({
                "error": "Expense not found"
            }), 404

        return jsonify({
            "message": "Expense updated successfully"
        })

    @app.route("/expenses/<int:expense_id>", methods=["DELETE"])
    def remove_expense(expense_id):
        deleted = delete_expense(expense_id)

        if not deleted:
            return jsonify({
                "error": "Expense not found"
            }), 404

        return jsonify({
            "message": "Expense deleted successfully"
        })
