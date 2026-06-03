import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-3,3,15)
y = np.linspace(-3,3,15)

X,Y = np.meshgrid(x,y)

u = -Y
v = X

plt.streamplot(X,Y,u,v,density=1,linewidth=1,color='red')
plt.xlabel("x")
plt.ylabel("y")
plt.title(" strem plot chart")
plt.grid()
plt.show()
