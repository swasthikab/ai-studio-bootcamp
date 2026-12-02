import pandas as pd

df = pd.read_csv("data/vendor_payments.csv")
df["invoice_date"] = pd.to_datetime(df["invoice_date"])
df["due_date"] = pd.to_datetime(df["due_date"])
df["payment_date"] = pd.to_datetime(df["payment_date"])

print("First 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn information:")
print(df.dtypes)

print("\nMissing values:")
print(df.isnull().sum())

print("\nVendor ID and vendor name combinations:")
print(df[["vendor_id", "vendor_name"]].drop_duplicates().sort_values("vendor_id"))
print("\nTotal amount for each vendor:")

vendor_totals = df.groupby("vendor_name")["amount"].sum()

print(vendor_totals)
print("\nLate payments:")

late_payments = df[
    (df["payment_status"] == "Paid") &
    (df["payment_date"] > df["due_date"])
]

print(late_payments[
    ["vendor_name", "invoice_number", "due_date", "payment_date", "amount"]
])

print("\nVendor Details:")

vendor_details = df[["vendor_id", "vendor_name"]].drop_duplicates()

print(vendor_details)

print("\nPayment Details:")

payment_details = df[["invoice_number", "vendor_id", "amount"]]

print(payment_details.head())

print("\nMerged Data:")

merged_data = pd.merge(
    payment_details,
    vendor_details,
    on="vendor_id",
    how="inner"
)

print(merged_data.head())
