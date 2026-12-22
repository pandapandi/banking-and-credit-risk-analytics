
from database import get_connection
import pandas as pd


def get_transaction_history(account_id, transaction_type=None):
    """Return transaction history for an account."""
    conn = get_connection()

    try:
        query = """
            SELECT
                transaction_id,
                transaction_type,
                amount,
                description,
                transaction_date
            FROM transactions
            WHERE account_id = ?
        """

        params = [account_id]

        if transaction_type:
            query += " AND transaction_type = ?"
            params.append(transaction_type)

        query += " ORDER BY transaction_id"

        history = pd.read_sql_query(query, conn, params=params)

        return history

    finally:
        conn.close()


def get_account_summary(account_id):
    """Calculate deposits, withdrawals and transfer totals."""
    conn = get_connection()

    try:
        cursor = conn.cursor()

        cursor.execute(
            "SELECT balance FROM accounts WHERE account_id = ?",
            (account_id,)
        )

        result = cursor.fetchone()

        if result is None:
            raise ValueError("Account does not exist.")

        current_balance = result[0]

        cursor.execute(
            """
            SELECT
                transaction_type,
                SUM(amount),
                COUNT(*)
            FROM transactions
            WHERE account_id = ?
            GROUP BY transaction_type
            """,
            (account_id,)
        )

        rows = cursor.fetchall()

        summary = {
            "current_balance": current_balance,
            "total_deposits": 0,
            "total_withdrawals": 0,
            "transfers_in": 0,
            "transfers_out": 0,
            "transaction_count": 0
        }

        for transaction_type, total, count in rows:
            summary["transaction_count"] += count

            if transaction_type == "Deposit":
                summary["total_deposits"] = total
            elif transaction_type == "Withdrawal":
                summary["total_withdrawals"] = total
            elif transaction_type == "Transfer In":
                summary["transfers_in"] = total
            elif transaction_type == "Transfer Out":
                summary["transfers_out"] = total

        return summary

    finally:
        conn.close()


def generate_account_statement(account_id):
    """Display a simple account statement."""
    history = get_transaction_history(account_id)
    summary = get_account_summary(account_id)

    print("\n========== ACCOUNT STATEMENT ==========")
    print(f"Account ID: {account_id}")
    print(f"Current Balance: ₹{summary['current_balance']:,.2f}")

    print("\nTransaction Summary")
    print(f"Total Deposits: ₹{summary['total_deposits']:,.2f}")
    print(f"Total Withdrawals: ₹{summary['total_withdrawals']:,.2f}")
    print(f"Transfers In: ₹{summary['transfers_in']:,.2f}")
    print(f"Transfers Out: ₹{summary['transfers_out']:,.2f}")
    print(f"Transaction Count: {summary['transaction_count']}")

    print("\nTransaction History")

    if history.empty:
        print("No transactions found.")
    else:
        print(history.to_string(index=False))

    print("\n=======================================")
