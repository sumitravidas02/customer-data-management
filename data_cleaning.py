import pandas as pd


def clean_data(df):

    df = df.copy()

    df.columns = df.columns.str.strip().str.lower()

    df = df.drop_duplicates()

    df["customer_name"] = (
        df["customer_name"].astype("string").str.strip().str.title()
    )

    df["email"] = (
        df["email"].astype("string").str.strip().str.lower()
    )

    df["city"] = (
        df["city"].astype("string").str.strip().str.title()
    )

    df["order_date"] = pd.to_datetime(
        df["order_date"], errors="coerce"
    )

    df["amount"] = pd.to_numeric(
        df["amount"], errors="coerce"
    )

    df.dropna(
        subset=["customer_id", "customer_name", "email",
                "city", "order_date", "amount"],
        inplace=True
    )

    df = df[df["amount"] >= 0]

    df["customer_id"] = df["customer_id"].astype(int)

    return df