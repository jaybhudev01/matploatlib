import matplotlib.pyplot as plt
import numpy as np

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']

laptops = [120, 150, 180, 200, 170, 210]
mobiles = [200, 220, 250, 240, 280, 300]
tablets = [80, 90, 100, 95, 110, 120]
bottom2 = [laptops[i] + mobiles[i] for i in range(len(months))]

plt.bar(months, laptops, color='blue', label='Laptops')

plt.bar(months, mobiles,
        bottom=laptops,
        color='black',
        label='Mobiles')

plt.bar(months, tablets,
        bottom=bottom2,
        color='red',
        label='Tablets')

plt.legend()
plt.grid()
plt.title("sale of laptops , mobiles, tablets ")
plt.tight_layout()
plt.xlabel("months")
plt.ylabel("sales")
plt.show()