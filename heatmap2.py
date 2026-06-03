import matplotlib.pyplot as plt
import numpy as np

sales = [
    [120, 135, 150, 165, 180, 190, 210, 220, 205, 195, 185, 175],  # Laptop
    [90, 95, 100, 110, 120, 130, 140, 145, 138, 130, 125, 118],     # Mobile
    [60, 65, 70, 75, 80, 90, 95, 100, 98, 92, 88, 85],              # Tablet
    [40, 45, 50, 55, 60, 70, 75, 80, 78, 72, 68, 65],               # Printer
    [25, 30, 35, 40, 45, 50, 55, 60, 58, 54, 50, 48]                # Scanner
]

products = ["Laptop", "Mobile", "Tablet", "Printer", "Scanner"]
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
plt.figure(figsize=(15,12))

plt.imshow(sales,cmap='hot',interpolation='gaussian')
plt.xticks(range(len(months)),months)
plt.yticks(range(len(products)),products)
plt.title("heat map example")


plt.colorbar(label="sales")
plt.xlabel("months")
plt.ylabel("products")
plt.legend()
plt.show()