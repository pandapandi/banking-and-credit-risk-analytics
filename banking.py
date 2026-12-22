
from database import get_connection
import math


def validate_amount(amount):
    """Check that the transaction amount is a valid positive number."""
    if not isinstance(amount, (int, float)):
        raise ValueError("Amount must be a number.")

    if not math.isfinite(amount) or amount <= 0:
        raise ValueError("Amount must be greater than zero.")


def get_account(cursor, account_id):
    """Fetch an account and verify that it exists and is active."""
    cursor.execute(
        """
        SELECT account_id, balance, status
        FROM accounts
        WHERE account_id = ?
        """,
        (account_id,)
    )

    account = cursor.fetchone()

    if account is None:
        raise ValueError(f"Account {account_id} does not exist.")

    if account[2] != "Active":
        raise ValueError(f"Account {account_id} is not active.")

    return account


def deposit(account_id, amount):
    """Deposit money and record the transaction."""
    validate_amount(amount)

    conn = get_connection()

    try:
        conn.execute("BEGIN IMMEDIATE")
        cursor = conn.cursor()

        account = get_account(cursor, account_id)
        new_balance = account[1] + amount

        cursor.execute(
            "UPDATE accounts SET balance = ? WHERE account_id = ?",
            (new_balance, account_id)
        )

        cursor.execute(
            """
            INSERT INTO transactions
            (account_id, transaction_type, amount, description)
            VALUES (?, 'Deposit', ?, ?)
            """,
            (account_id, amount, "Cash deposit")
        )

        conn.commit()
        return f"Deposit successful. New balance: {new_balance:.2f}"

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


def withdraw(account_id, amount):
    """Withdraw money if sufficient funds are available."""
    validate_amount(amount)

    conn = get_connection()

    try:
        conn.execute("BEGIN IMMEDIATE")
        cursor = conn.cursor()

        account = get_account(cursor, account_id)
        current_balance = account[1]

        if amount > current_balance:
            raise ValueError("Insufficient funds.")

        new_balance = current_balance - amount

        cursor.execute(
            "UPDATE accounts SET balance = ? WHERE account_id = ?",
            (new_balance, account_id)
        )

        cursor.execute(
            """
            INSERT INTO transactions
            (account_id, transaction_type, amount, description)
            VALUES (?, 'Withdrawal', ?, ?)
            """,
            (account_id, amount, "Cash withdrawal")
        )

        conn.commit()
        return f"Withdrawal successful. New balance: {new_balance:.2f}"

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


def transfer(from_account, to_account, amount):
    """Transfer money between two accounts."""
    validate_amount(amount)

    if from_account == to_account:
        raise ValueError("Source and destination accounts must differ.")

    conn = get_connection()

    try:
        conn.execute("BEGIN IMMEDIATE")
        cursor = conn.cursor()

        source = get_account(cursor, from_account)
        destination = get_account(cursor, to_account)

        source_balance = source[1]
        destination_balance = destination[1]

        if amount > source_balance:
            raise ValueError("Insufficient funds in source account.")

        new_source_balance = source_balance - amount
        new_destination_balance = destination_balance + amount

        cursor.execute(
            "UPDATE accounts SET balance = ? WHERE account_id = ?",
            (new_source_balance, from_account)
        )

        cursor.execute(
            "UPDATE accounts SET balance = ? WHERE account_id = ?",
            (new_destination_balance, to_account)
        )

        cursor.execute(
            """
            INSERT INTO transactions
            (account_id, transaction_type, amount, description)
            VALUES (?, 'Transfer Out', ?, ?)
            """,
            (from_account, amount, f"Transfer to account {to_account}")
        )

        cursor.execute(
            """
            INSERT INTO transactions
            (account_id, transaction_type, amount, description)
            VALUES (?, 'Transfer In', ?, ?)
            """,
            (to_account, amount, f"Transfer from account {from_account}")
        )

        conn.commit()

        return (
            f"Transfer successful. "
            f"Source balance: {new_source_balance:.2f}, "
            f"Destination balance: {new_destination_balance:.2f}"
        )

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()
