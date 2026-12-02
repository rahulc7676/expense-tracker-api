
from app.database import get_connection


def get_all_expenses():
    connection = get_connection()

    expenses = connection.execute(
        "SELECT * FROM expenses"
    ).fetchall()

    connection.close()

    return [dict(expense) for expense in expenses]


def create_expense(description, amount, category):
    connection = get_connection()

    cursor = connection.execute(
        """INSERT INTO expenses
        (description, amount, category)
        VALUES (?, ?, ?)""",
        (description, amount, category)
    )

    connection.commit()
    expense_id = cursor.lastrowid
    connection.close()

    return expense_id


def update_expense(expense_id, description, amount, category):
    connection = get_connection()

    cursor = connection.execute(
        """UPDATE expenses
        SET description = ?, amount = ?, category = ?
        WHERE id = ?""",
        (description, amount, category, expense_id)
    )

    connection.commit()
    updated = cursor.rowcount > 0
    connection.close()

    return updated


def delete_expense(expense_id):
    connection = get_connection()

    cursor = connection.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    connection.commit()
    deleted = cursor.rowcount > 0
    connection.close()

    return deleted
