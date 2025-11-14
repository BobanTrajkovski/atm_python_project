import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from database import DB_NAME

def show_statistics(account_id):
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM transactions WHERE account_id = ?", conn, params=(account_id,))
    conn.close()

    if df.empty:
        print("No transactions.")
        return

    print("\n--- Transaction Stats ---")
    print(df['amount'].describe())

    df['timestamp'] = pd.to_datetime(df['timestamp'])

    # Balance over time
    df.groupby('timestamp')['amount'].sum().cumsum().plot(title="Balance Over Time")
    plt.ylabel("Balance")
    plt.show()

    # Payments by merchant
    payments = df[df['type'] == 'PAYMENT']
    if not payments.empty:
        payments.groupby('merchant')['amount'].sum().plot(kind='bar', title="Payments by Merchant")
        plt.ylabel("Total Spent")
        plt.show()

    # Monthly spending
    df['month'] = df['timestamp'].dt.to_period('M')
    df.groupby('month')['amount'].sum().plot(title="Monthly Spending Trend")
    plt.ylabel("Amount")
    plt.show()
