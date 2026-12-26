import os
import pandas as pd
import numpy as np

from data_cleaning import clean_data
from customer_analysis import analyze_customers
from database import save_database


os.makedirs("data", exist_ok=True)
os.makedirs("database", exist_ok=True)
os.makedirs("reports", exist_ok=True)


# Generate sample customer data
if not os.path.exists("data/raw_customers.csv"):

    np.random.seed(42)

    customers = 100

    customer_data = pd.DataFrame({
        "customer_id": range(1, customers + 1),
        "customer_name": [
            f"Customer {i}" for i in range(1, customers + 1)
        ],
        "email": [
            f"customer{i}@gmail.com"
            for i in range(1, customers + 1)
        ],
        "city": np.random.choice(
            ["Vadodara", "Ahmedabad", "Surat", "Mumbai", "Delhi"],
            customers
        )
    })

    orders = []

    for order_id in range(1, 501):

        customer_id = np.random.randint(1, customers + 1)

        orders.append({
            "order_id": order_id,
            "customer_id": customer_id,
            "customer_name": customer_data.loc[
                customer_id - 1, "customer_name"
            ],
            "email": customer_data.loc[
                customer_id - 1, "email"
            ],
            "city": customer_data.loc[
                customer_id - 1, "city"
            ],
            "order_date": pd.Timestamp("2025-01-01") +
                pd.Timedelta(days=int(np.random.randint(0, 365))),
            "amount": round(
                np.random.uniform(500, 15000), 2
            )
        })

    raw_data = pd.DataFrame(orders)

    raw_data.to_csv(
        "data/raw_customers.csv",
        index=False
    )


# Load data
df = pd.read_csv("data/raw_customers.csv")

print("Customer data loaded.")

# Clean data
df = clean_data(df)

df.to_csv(
    "data/cleaned_customers.csv",
    index=False
)

print("Customer data cleaned.")

# Analyze customers
(
    customer_summary,
    city_analysis,
    monthly_analysis,
    segment_analysis,
    kpi
) = analyze_customers(df)

print("Customer analysis completed.")

# Save database
save_database(df)

# Generate Excel report
with pd.ExcelWriter(
    "reports/customer_analytics.xlsx",
    engine="openpyxl"
) as writer:

    kpi.to_excel(
        writer, sheet_name="KPIs", index=False
    )

    customer_summary.to_excel(
        writer, sheet_name="Customers", index=False
    )

    city_analysis.to_excel(
        writer, sheet_name="City Analysis", index=False
    )

    monthly_analysis.to_excel(
        writer, sheet_name="Monthly Trends", index=False
    )

    segment_analysis.to_excel(
        writer, sheet_name="Segments", index=False
    )

print("\nCustomer Analytics Project Completed!")

print(kpi.to_string(index=False))