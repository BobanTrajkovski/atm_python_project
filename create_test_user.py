import sqlite3
from database import DB_NAME

def create_test_user():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Insert test user
    cursor.execute("INSERT INTO users (name, email, pin) VALUES (?, ?, ?)", 
                   ("Boban", "boban@example.com", "1234"))
    user_id = cursor.lastrowid

    # Create account with initial balance
    cursor.execute("INSERT INTO accounts (user_id, balance) VALUES (?, ?)", 
                   (user_id, 500.0))

    conn.commit()
    conn.close()
    print("✅ Test user created: Name=Boban, PIN=1234, Balance=500.0")

if __name__ == "__main__":
    create_test_user()
