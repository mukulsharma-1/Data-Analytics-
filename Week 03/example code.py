import statistics

# Question 2: Calculate sample covariance and correlation from stock returns
x_returns = [2, 1, -2, 4, -1]
y_returns = [3, 0, 1, 2, 1]

# Find sample covariance and sample standard deviations (n - 1)
cov_q2 = statistics.covariance(x_returns, y_returns)
sx_q2 = statistics.stdev(x_returns)
sy_q2 = statistics.stdev(y_returns)

# Standardize covariance to get Pearson correlation (r)
r_q2 = cov_q2 / (sx_q2 * sy_q2)

print("Question 2")
print(f"Sample covariance: {cov_q2:.4f}")
print(f"Sample SD of X: {sx_q2:.4f}")
print(f"Sample SD of Y: {sy_q2:.4f}")
print(f"Pearson correlation: {r_q2:.4f}")


# Question 3: Calculate correlation using the covariance given in the prompt
x = [12, 5, 8, 18, 6, 5, 11]
y = [0.50, 0.80, 0.30, 0.40, 0.55, 0.25, 0.67]

cov_q3 = -0.12
sx_q3 = statistics.stdev(x)
sy_q3 = statistics.stdev(y)

r_q3 = cov_q3 / (sx_q3 * sy_q3)

print("\nQuestion 3")
print(f"Given sample covariance: {cov_q3:.4f}")
print(f"Sample SD of X: {sx_q3:.4f}")
print(f"Sample SD of Y: {sy_q3:.4f}")
print(f"Pearson correlation: {r_q3:.4f}")