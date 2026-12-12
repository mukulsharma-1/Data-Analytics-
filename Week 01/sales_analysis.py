import pandas as pd

# Set up the sales data for Jan - June
data = {
    'Month': ['January', 'February', 'March', 'April', 'May', 'June'],
    'Revenue': [80000, 85000, 82000, 95000, 110000, 130000],
    'Products_Sold': [400, 420, 410, 450, 500, 550]
}

df = pd.DataFrame(data)

# --- Part A: Data Analysis ---

total_rev = df['Revenue'].sum()
avg_rev = df['Revenue'].mean()

# Find the rows with the max and min revenue to get the month names
best_month = df.loc[df['Revenue'].idxmax(), 'Month']
worst_month = df.loc[df['Revenue'].idxmin(), 'Month']

total_products = df['Products_Sold'].sum()

# Add a new column for average revenue per product
df['Avg_Rev_Per_Product'] = df['Revenue'] / df['Products_Sold']

# Compare January and June revenue for the overall percentage increase
jan_rev = df.loc[df['Month'] == 'January', 'Revenue'].iloc[0]
jun_rev = df.loc[df['Month'] == 'June', 'Revenue'].iloc[0]
pct_increase = ((jun_rev - jan_rev) / jan_rev) * 100

print("--- Part A: Data Analysis ---")
print(f"Total revenue: ${total_rev:,.2f}")
print(f"Average monthly revenue: ${avg_rev:,.2f}")
print(f"Highest revenue month: {best_month}")
print(f"Lowest revenue month: {worst_month}")
print(f"Total products sold: {total_products}")
print("\nAverage revenue per product each month:")
print(df[['Month', 'Avg_Rev_Per_Product']].to_string(index=False))
print(f"\nPercentage increase (Jan to June): {pct_increase:.2f}%\n")


# --- Part B: Identifying Trends ---

# Calculate month-to-month changes in dollars and percentages
df['Rev_Diff'] = df['Revenue'].diff()
df['Rev_Pct_Change'] = df['Revenue'].pct_change() * 100

# Check if revenue went up every single month without dropping
consistent_growth = df['Revenue'].is_monotonic_increasing

# Filter for any month where the dollar change was negative
dip_months = df[df['Rev_Diff'] < 0]['Month'].tolist()

# Grab the February to March change specifically
mar_diff = df.loc[df['Month'] == 'March', 'Rev_Diff'].iloc[0]
mar_pct = df.loc[df['Month'] == 'March', 'Rev_Pct_Change'].iloc[0]

# Check if products sold and avg revenue per product grew from Jan to June
products_up = df.loc[df['Month'] == 'June', 'Products_Sold'].iloc[0] > df.loc[df['Month'] == 'January', 'Products_Sold'].iloc[0]
avg_rev_up = df.loc[df['Month'] == 'June', 'Avg_Rev_Per_Product'].iloc[0] > df.loc[df['Month'] == 'January', 'Avg_Rev_Per_Product'].iloc[0]

print("--- Part B: Identifying Trends ---")
print(f"1. Consistent monthly increase? {consistent_growth}")
print(f"2. Month with a revenue decline: {', '.join(dip_months)}")
print(f"3. Feb to March change: ${mar_diff:,.2f} ({mar_pct:.2f}%)")
print(f"4. Did products sold increase from Jan to June? {products_up}")
print(f"5. Did avg revenue per product increase from Jan to June? {avg_rev_up}\n")


# --- Part C: Business Interpretation ---

# 1. Three Key Findings:
# - Overall sales grew strongly over the six months, jumping 62.5% from $80,000 in January 
#   to $130,000 in June, bringing total half-year revenue to $582,000.
# - Growth wasn't completely steady—March had a small dip of -$3,000 (-3.53%) compared to 
#   February, before sales picked up sharply from April through June.
# - Customers are buying more items and spending more per item. Monthly products sold rose 
#   from 400 to 550 (+37.5%), and the average revenue per product climbed from $200.00 to $236.36 (+18.18%).

# 2. What is driving revenue growth?
# Revenue growth is linked to both higher sales volume and higher average revenue per product. 
# However, unit volume grew much faster (+37.5%) than the average price per product (+18.18%), 
# meaning selling more products is the main driver, while higher-value purchases are giving 
# total revenue an extra boost.

# 3. Two Business Recommendations:
# - Look into why sales dipped in March (for example, whether it's a post-summer slowdown or a stock issue) 
#   and run a targeted promotion or bundle deal in March next year to keep momentum going.
# - Lean into the rising spend per product by highlighting higher-margin items in marketing and 
#   suggesting add-ons at checkout, since customers are already showing willingness to spend more per item.