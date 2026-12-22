
from database import get_connection


def insert_sample_data():
    conn = get_connection()
    cursor = conn.cursor()

    # Prevent duplicate data if the script is run again
    cursor.execute("SELECT COUNT(*) FROM customers")
    if cursor.fetchone()[0] > 0:
        print("Sample data already exists. Skipping insertion.")
        conn.close()
        return

    # Sample customer information
    customers = [
        ("Aarav Sharma", 28, 750000, "Employed", "Savings", 85000),
        ("Priya Verma", 32, 1200000, "Employed", "Savings", 150000),
        ("Rahul Mehta", 25, 480000, "Self-employed", "Current", 65000),
        ("Sneha Patel", 35, 1500000, "Employed", "Savings", 220000),
        ("Karan Singh", 29, 600000, "Self-employed", "Current", 95000),
        ("Ananya Gupta", 24, 400000, "Employed", "Savings", 50000),
        ("Vikram Rao", 42, 2000000, "Employed", "Savings", 300000),
        ("Ishita Jain", 31, 900000, "Employed", "Savings", 125000)
    ]

    for name, age, income, employment, account_type, balance in customers:

        # Insert customer
        cursor.execute("""
            INSERT INTO customers
            (name, age, annual_income, employment_status)
            VALUES (?, ?, ?, ?)
        """, (name, age, income, employment))

        customer_id = cursor.lastrowid

        # Create bank account
        cursor.execute("""
            INSERT INTO accounts
            (customer_id, account_type, balance)
            VALUES (?, ?, ?)
        """, (customer_id, account_type, balance))

        account_id = cursor.lastrowid

        # Record initial deposit
        cursor.execute("""
            INSERT INTO transactions
            (account_id, transaction_type, amount, description)
            VALUES (?, 'Deposit', ?, ?)
        """, (account_id, balance, "Initial account deposit"))

    conn.commit()
    conn.close()

    print("Sample customers and accounts inserted successfully!")


if __name__ == "__main__":
    insert_sample_data()
