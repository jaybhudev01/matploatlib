import matplotlib.pyplot as plt

days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
sales = [100, 150, 120, 180, 200]
p_colors = ['blue', 'red', 'orange', 'green', 'purple']
plt.pie(sales, labels=days, colors=p_colors, autopct='%.1f%%', shadow='true')
plt.legend(loc='best')
plt.show()
