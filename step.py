import matplotlib.pyplot as plt

days = [1, 2, 3, 4, 5, 6]
stock = [100, 100, 80, 80, 50, 50]

plt.step(days,stock,where='post',color='red')
plt.title("step plot chart ")
plt.grid()
plt.legend()
plt.show()