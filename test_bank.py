
from banking import deposit, withdraw, transfer

try:
    print("\n1. Testing deposit")
    print(deposit(1, 5000))

    print("\n2. Testing withdrawal")
    print(withdraw(1, 2000))

    print("\n3. Testing transfer")
    print(transfer(1, 2, 1000))

except ValueError as error:
    print("Transaction failed:", error)