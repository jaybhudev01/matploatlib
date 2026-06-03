import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-3,3,10)
y = np.linspace(-3,3,10)

X , Y = np.meshgrid(x,y)

u = -Y
v =  X
plt.quiver(x,y,u,v,color='blue')
plt.xlabel("x")
plt.ylabel("Y")
plt.grid()
plt.title("quiver plot chart ")
plt.legend()
plt.show()