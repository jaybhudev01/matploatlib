import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(1,100,10)
y = np.sin(x)
plt.fill_between(x,y,color='lightblue',alpha = 0.5,label = 'sin(x)')
plt.xlabel("x")
plt.ylabel("y")
plt.title("area plot chart")
plt.grid()
plt.legend()
plt.show()