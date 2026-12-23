import numpy as np

prices = np.array([float(r["price"]) for r in data])
print(prices.shape)
print(prices.mean(), prices.max())

above = prices[prices > prices.mean()]
print(len(above))

table = np.array([[float(r["price"]), float(r["quantity"])] for r in data])
print(table.shape)
print(table[:3, :2])