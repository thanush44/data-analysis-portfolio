import pandas as pd

# Load data
data = pd.read_csv("ecommerce_data.csv")

print("----- CUSTOMER SEGMENTATION ANALYSIS -----\n")

# Total revenue
total_revenue = data["Amount"].sum()
print("Total Revenue:", total_revenue)

# Revenue per customer
customer_revenue = data.groupby("Customer")["Amount"].sum().reset_index()

# Segmentation
def segment(x):
    if x > 40000:
        return "High Value"
    elif x > 15000:
        return "Medium Value"
    else:
        return "Low Value"

customer_revenue["Segment"] = customer_revenue["Amount"].apply(segment)

print("\nCustomer Revenue & Segment:")
print(customer_revenue)

# Top customer
top_customer = customer_revenue.sort_values(by="Amount", ascending=False).iloc[0]
print("\nTop Customer:", top_customer["Customer"])
