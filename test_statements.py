
from statements import (
    get_transaction_history,
    get_account_summary,
    generate_account_statement
)

# View all transactions
print("ALL TRANSACTIONS")
print(get_transaction_history(1))

# View only deposits
print("\nDEPOSITS ONLY")
print(get_transaction_history(1, "Deposit"))

# View account summary
print("\nACCOUNT SUMMARY")
print(get_account_summary(1))

# Generate complete statement
generate_account_statement(1)
