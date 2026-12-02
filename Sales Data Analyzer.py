import numpy as np

# Sales data: 7 days × 4 products
sales = np.array([
    [120, 150, 100, 180],
    [140, 130, 110, 160],
    [100, 170, 120, 190],
    [160, 180, 140, 200],
    [130, 160, 150, 170],
    [180, 190, 160, 210],
    [150, 140, 130, 180]
])

products = np.array([
    "Laptop",
    "Mobile",
    "Tablet",
    "Headphones"
])

days = np.array([
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
])

print("Weekly Sales Data:")
print(sales)