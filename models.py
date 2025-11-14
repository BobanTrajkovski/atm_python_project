import sqlite3
from database import DB_NAME
from logger import log_action

class User:
    def __init__(self, user_id, name, email, pin):
        self.id = user_id
        self.name = name
        self.email = email
        self.pin = pin

class Account:
    def __init__(self, account_id, user_id, balance):
        self.id = account_id
        self.user_id = user_id
        self.balance = balance

class ATM:
    def __init__(self):
        self.conn = sqlite3.connect(DB_NAME)
        self.cursor = self.conn.cursor()
        self.current_user = None
        self.current_account = None

    def login(self, pin):
        self.cursor.execute("SELECT * FROM users WHERE pin = ?", (pin,))
        user_data = self.cursor.fetchone()
        if user_data:
            user = User(*user_data)
            self.cursor.execute("SELECT * FROM accounts WHERE user_id = ?", (user.id,))
            acc_data = self.cursor.fetchone()
            account = Account(*acc_data)
            self.current_user = user
            self.current_account = account
            log_action(user.id, "LOGIN", 0)
            return True
        return False

    def check_balance(self):
        return self.current_account.balance

    def deposit(self, amount):
        self.current_account.balance += amount
        self.cursor.execute("UPDATE accounts SET balance = ? WHERE id = ?", 
                            (self.current_account.balance, self.current_account.id))
        self.cursor.execute("INSERT INTO transactions (account_id, type, amount) VALUES (?, ?, ?)",
                            (self.current_account.id, "DEPOSIT", amount))
        self.conn.commit()
        log_action(self.current_user.id, "DEPOSIT", amount)

    def withdraw(self, amount):
        if amount > self.current_account.balance:
            raise ValueError("Insufficient funds.")
        self.current_account.balance -= amount
        self.cursor.execute("UPDATE accounts SET balance = ? WHERE id = ?", 
                            (self.current_account.balance, self.current_account.id))
        self.cursor.execute("INSERT INTO transactions (account_id, type, amount) VALUES (?, ?, ?)",
                            (self.current_account.id, "WITHDRAW", amount))
        self.conn.commit()
        log_action(self.current_user.id, "WITHDRAW", amount)

    def make_payment(self, merchant, amount, card_type):
        if amount > self.current_account.balance:
            raise ValueError("Insufficient funds.")
        self.current_account.balance -= amount
        self.cursor.execute("UPDATE accounts SET balance = ? WHERE id = ?",
                            (self.current_account.balance, self.current_account.id))
        self.cursor.execute("INSERT INTO transactions (account_id, type, amount, merchant, card_type) VALUES (?, ?, ?, ?, ?)",
                            (self.current_account.id, "PAYMENT", amount, merchant, card_type))
        self.conn.commit()
        log_action(self.current_user.id, f"PAYMENT to {merchant}", amount)

    def change_pin(self, new_pin):
        self.cursor.execute("UPDATE users SET pin = ? WHERE id = ?", (new_pin, self.current_user.id))
        self.conn.commit()
        log_action(self.current_user.id, "PIN CHANGE", 0)

    def change_email(self, new_email):
        self.cursor.execute("UPDATE users SET email = ? WHERE id = ?", (new_email, self.current_user.id))
        self.conn.commit()
        log_action(self.current_user.id, "EMAIL CHANGE", 0)

    def change_name(self, new_name):
        self.cursor.execute("UPDATE users SET name = ? WHERE id = ?", (new_name, self.current_user.id))
        self.conn.commit()
        log_action(self.current_user.id, "NAME CHANGE", 0)
