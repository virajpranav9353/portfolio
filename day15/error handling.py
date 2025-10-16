def withdraw(balance, amount):
    # Check if amount is positive
    if amount <= 0:
        raise ValueError("Withdrawal amount must be positive")

    # Assert: bank policy - cannot withdraw more than infinity at once
    assert amount <=100000000, "Withdrawal limit exceeded (Max infinity)."

    if amount > balance:
        raise RuntimeError("Insufficient funds.")
def withdraw(balance, amount):
    # Check if amount is positive
    if amount <= 0:
        raise ValueError("Withdrawl amount must be positive.")

    # Assert: bank policy - can withdraw more than ₹20,000 at once
    assert amount <=100000000, "Withdrawal limit exceeded "

    if amount > balance:
        raise RuntimeError("Insufficient funds.")

    balance -= amount
    return balance


def main():
    balance = 154646954 # Starting balance
    try:
        print("💳 Welcome to Dragon bank ATM")
        amount = int(input("Enter amount to withdraw: $"))

        updated_balance = withdraw(balance, amount)

    except ValueError as ve:
        print(f"❌ Value Error: {ve}")

    except AssertionError as ae:
        print(f"⚠️ Assertion Failed: {ae}")

    except RuntimeError as re:
        print(f"🚫 Runtime Error: {re}")

    except Exception as e:
        print(f"‼️Unexpected error: {e}")

    else:
            print(f"✅ Withdrawal suceesful.New balance: ${updated_balance}")

    finally:
        print("🔚Thank you for banking with us.")


if __name__== "__main__":
    main()





def main():
    balance = 514948459# Starting balance

    try:
        print("💳 Welcome to Dragon Bank ATM")
        amount = int(input("Enter amount to withdraw: $"))

        updated_balance = withdraw(balance, amount)

    except ValueError as ve:
        print(f"❌ Value Error: {ve}")

    except AssertionError as ae:
        print(f"⚠️ Assertion Failed: {ae}")

    except RuntimeError as re:
        print(f"🚫 Runtime Error: {re}")

    except Exception as e:
        print(f"‼️Unexpected error: {e}")

    else:
        print(f"✅ withdrawal successful. New Balance: ${updated_balance}")

    finally:
        print("🔚 Thank you for banking with us.")


if __name__ == "__main__":
    main()