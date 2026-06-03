import matplotlib.pyplot as plt

days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
sales = [100, 150, 120, 180, 200]

plt.pie(sales,labels=days,
colors=['white','red','green','yellow','pink'],autopct='%.1f%%',shadow=True)
plt.legend(loc='upper left')
plt.show()
