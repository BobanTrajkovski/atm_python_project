from database import init_db
from models import ATM
from logger import log_error
from utils import is_valid_pin, is_valid_amount
from reports import show_statistics

def main():
    init_db()
    atm = ATM()
    tries = 3

    while tries > 0:
        pin = input("Enter your 4-digit PIN: ")
        if not is_valid_pin(pin):
            print("Invalid PIN format.")
            continue
        if atm.login(pin):
            print(f"Welcome, {atm.current_user.name}!")
            break
        else:
            tries -= 1
            print(f"Incorrect PIN. Attempts left: {tries}")

    if tries == 0:
        print("Too many failed attempts. Exiting.")
        return

    while True:
        print("\n1. Check Balance\n2. Deposit\n3. Withdraw\n4. Make Payment\n5. Change PIN\n6. Change Email\n7. Change Name\n8. View Statistics\n9. Exit")
        choice = input("Choose option: ")

        try:
            if choice == '1':
                print(f"Balance: {atm.check_balance():.2f}")
            elif choice == '2':
                amount = input("Enter amount: ")
                if is_valid_amount(amount):
                    atm.deposit(float(amount))
                    print("Deposit successful.")
                else:
                    print("Invalid amount.")
            elif choice == '3':
                amount = input("Enter amount: ")
                if is_valid_amount(amount):
                    atm.withdraw(float(amount))
                    print("Withdrawal successful.")
                else:
                    print("Invalid amount.")
            elif choice == '4':
                merchant = input("Enter merchant name: ")
                card = input("Card type (Visa/MasterCard): ")
                amount = input("Enter amount: ")
                if is_valid_amount(amount):
                    atm.make_payment(merchant, float(amount), card)
                    print("Payment successful.")
                else:
                    print("Invalid amount.")
            elif choice == '5':
                new_pin = input("New 4-digit PIN: ")
                if is_valid_pin(new_pin):
                    atm.change_pin(new_pin)
                    print("PIN changed.")
                else:
                    print("Invalid PIN format.")
            elif choice == '6':
                email = input("New email: ")
                atm.change_email(email)
                print("Email updated.")
            elif choice == '7':
                name = input("New name: ")
                atm.change_name(name)
                print("Name updated.")
            elif choice == '8':
                show_statistics(atm.current_account.id)
            elif choice == '9':
                print("Goodbye!")
                break
            else:
                print("Invalid choice.")

        except Exception as e:
            print("An error occurred.")
            log_error(str(e))

if __name__ == "__main__":
    main()
