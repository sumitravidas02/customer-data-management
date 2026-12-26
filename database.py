import sqlite3


def save_database(df):

    conn = sqlite3.connect("database/customers.db")

    df.to_sql(
        "customer_orders",
        conn,
        if_exists="replace",
        index=False
    )

    conn.close()

    print("Customer database created successfully.")