### ATM Simulation Program ###

balance = 10000.0
pin = "1234"
print("\n")
print("=" * 40)
print("Welcome to ATM Machine")
print("=" * 40)

user_pin = input("Enter your 4-digit PIN: ")

if user_pin != pin:
    print("\nIncorrect PIN.")
else:
    print("\nPIN Accepted.\n")

    while True:
            withdraw = float(input("Amount to withdraw: "))

            if withdraw <= 0:
                print("Invalid amount!.\n")
                continue
            elif withdraw > balance:
                print(f"You have only Rs {balance:.2f}\n")
                continue

            balance -= withdraw
            print("\nProcessing your transaction...")
            print("=" * 40)

            print(f" Rs {withdraw:.2f} withdrawn successfully.")
            print(f" Remaining Balance: Rs {balance:.2f}\n")

            print("=" * 40)
            again = input("Do you want to try again? (yes/no): ").strip().lower()
            if again != "yes":
                print("="*40)
                print(f"Final Balance: Rs {balance:.2f}")
                print("=" *40)
                break
