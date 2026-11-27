import numpy as np

# Sales data: 3 branches, 3 days
sales = np.array([
    [100, 200, 150],
    [300, 250, 400],
    [180, 220, 350]
])

# 1. Array information
print("===== Array Information =====")
print("Shape:", sales.shape)
print("Dimensions:", sales.ndim)
print("Total Elements:", sales.size)

# 2. Total sales of each day and branch
print("\n===== Sales Analysis =====")
daily_sales = np.sum(sales, axis=0)
branch_sales = np.sum(sales, axis=1)

print("Daily Sales:", daily_sales)
print("Branch Sales:", branch_sales)

# 3. Statistical calculations
print("\n===== Statistics =====")
print("Average Sales:", np.mean(sales))
print("Maximum Sales:", np.max(sales))
print("Minimum Sales:", np.min(sales))
print("Standard Deviation:", np.std(sales))

# 4. Filter sales greater than 250
print("\n===== Sales Filtering =====")
high_sales = sales[sales > 250]
print("Sales above 250:", high_sales)

# 5. Increase second branch sales by 10%
print("\n===== Sales Increase =====")
increased_sales = sales[1] * 1.10
print("Original Sales:", sales[1])
print("Increased Sales:", increased_sales)

# 6. Transpose
print("\n===== Transpose =====")
print(sales.T)