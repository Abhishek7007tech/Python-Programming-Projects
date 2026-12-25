"""Educational ATM simulation; balance resets when the program exits."""

def main():
    balance = 5000.0
    while True:
        print("\n--- ATM ---")
        print("1. Check balance\n2. Deposit\n3. Withdraw\n4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            print(f"Available balance: Rs. {balance:.2f}")
        elif choice in ("2", "3"):
            try:
                amount = float(input("Enter amount: Rs. "))
                if amount <= 0:
                    print("Amount must be positive.")
                elif choice == "2":
                    balance += amount
                    print("Deposit successful.")
                elif amount > balance:
                    print("Insufficient balance.")
                else:
                    balance -= amount
                    print("Withdrawal successful.")
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "4":
            print("Thank you.")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
