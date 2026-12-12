import matplotlib.pyplot as plt
import pandas as pd

# Create the sample orders dataset (note: O05 has a missing order value)
orders = pd.DataFrame({
    "order": ["O01", "O02", "O03", "O04", "O05", "O06", "O07", "O08"],
    "method": ["Standard", "Express", "Standard", "Express",
               "Standard", "Express", "Standard", "Express"],
    "items": [1, 2, 3, 4, 2, 1, 4, 3],
    "value": [12, 23, 31, 38, None, 15, 42, 29],
    "delivery_days": [4, 1, 3, 2, 5, 2, 4, 1],
    "rating": ["Fair", "Excellent", "Good", "Good",
               "Poor", "Good", "Fair", "Excellent"],
    "late": ["Yes", "No", "No", "No", "Yes", "No", "Yes", "No"]
})

# --- 1. Quick Data Check ---
print(orders.head())               # Preview the first 5 rows
print(orders.dtypes)               # Check column data types
print(orders.isna().sum())         # Count missing (NaN) values per column
print(orders["value"].mean())      # Mean order value (skips the missing O05 value)


# --- 2. Delivery Time Comparison by Shipping Method ---
summary = orders.groupby("method")["delivery_days"].agg(
    ["count", "mean", "median", "std"]
)
print(summary.round(2))

# Plot and save the bar chart
summary["mean"].plot(kind="bar", rot=0)
plt.xlabel("Delivery method")
plt.ylabel("Mean delivery time (days)")
plt.title("Mean delivery time by method")
plt.tight_layout()                                          # Prevents labels from getting cut off
plt.savefig("delivery_time_by_method.png", dpi=300)         # Save image before plt.show()
plt.show()


# --- 3. Relationship Between Item Count and Order Value ---
pairs = orders[["items", "value"]].dropna()
correlation = pairs["items"].corr(pairs["value"])

print("Orders with both values:", len(pairs))
print("Pearson correlation:", round(correlation, 3))

# Plot and save the scatter chart
pairs.plot(kind="scatter", x="items", y="value")
plt.xlabel("Number of items")
plt.ylabel("Order value ($)")
plt.title("Item count and order value")
plt.tight_layout()
plt.savefig("items_vs_order_value.png", dpi=300)            # Save image before plt.show()
plt.show()