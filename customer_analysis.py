import pandas as pd


def analyze_customers(df):

    df = df.copy()

    # Customer purchase analysis
    customer_summary = df.groupby(
        ["customer_id", "customer_name", "email", "city"]
    ).agg(
        Total_Orders=("order_id", "nunique"),
        Total_Spending=("amount", "sum"),
        Average_Order_Value=("amount", "mean"),
        Last_Purchase=("order_date", "max")
    ).reset_index()

    # Recency calculation
    reference_date = df["order_date"].max() + pd.Timedelta(days=1)

    customer_summary["Recency"] = (
        reference_date - customer_summary["Last_Purchase"]
    ).dt.days

    # Customer segmentation
    def segment_customer(row):

        if row["Total_Orders"] >= 5 and row["Total_Spending"] >= 20000:
            return "VIP"

        elif row["Total_Orders"] >= 3:
            return "Loyal"

        elif row["Total_Orders"] == 1:
            return "New"

        else:
            return "Regular"

    customer_summary["Segment"] = customer_summary.apply(
        segment_customer, axis=1
    )

    # City performance
    city_analysis = df.groupby("city").agg(
        Total_Revenue=("amount", "sum"),
        Total_Orders=("order_id", "nunique"),
        Total_Customers=("customer_id", "nunique")
    ).reset_index()

    # Monthly purchasing trends
    df["Month"] = df["order_date"].dt.to_period("M").astype(str)

    monthly_analysis = df.groupby("Month").agg(
        Revenue=("amount", "sum"),
        Orders=("order_id", "nunique"),
        Customers=("customer_id", "nunique")
    ).reset_index()

    # Segment analysis
    segment_analysis = customer_summary.groupby("Segment").agg(
        Customers=("customer_id", "count"),
        Revenue=("Total_Spending", "sum"),
        Average_Spending=("Total_Spending", "mean")
    ).reset_index()

    # Repeat customer analysis
    repeat_customers = customer_summary[
        customer_summary["Total_Orders"] > 1
    ]

    total_customers = customer_summary["customer_id"].nunique()

    repeat_rate = (
        len(repeat_customers) / total_customers * 100
        if total_customers else 0
    )

    kpi = pd.DataFrame({
        "Metric": [
            "Total Customers",
            "Total Orders",
            "Total Revenue",
            "Average Order Value",
            "Repeat Customers",
            "Repeat Purchase Rate"
        ],
        "Value": [
            total_customers,
            df["order_id"].nunique(),
            round(df["amount"].sum(), 2),
            round(df["amount"].mean(), 2),
            len(repeat_customers),
            round(repeat_rate, 2)
        ]
    })

    return (
        customer_summary,
        city_analysis,
        monthly_analysis,
        segment_analysis,
        kpi
    )