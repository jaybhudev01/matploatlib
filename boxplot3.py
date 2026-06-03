import matplotlib.pyplot as plt


delhi = [40, 42, 45, 43, 41, 44]
mumbai = [32, 33, 34, 35, 31, 32]
rajkot = [38, 39, 41, 40, 37, 42]

cities = [delhi, mumbai, rajkot]
plt.boxplot(cities,label='temprature')
plt.xticks([1,2,3],['delhi','mumbai','rajkot'])
plt.ylabel('temprature')
plt.title("temprature comparision ")
plt.grid()
plt.legend()
plt.show()