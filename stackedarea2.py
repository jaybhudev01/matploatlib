import matplotlib.pyplot as plt

years = [2020, 2021, 2022, 2023, 2024, 2025]

solar = [20, 30, 45, 60, 80, 100]
wind = [30, 40, 50, 55, 65, 75]
hydro = [50, 55, 60, 65, 70, 75]

plt.stackplot(years,solar,wind,hydro,labels=['solar','wind','hydro'],colors=['green','blue','red'])
plt.xlabel('years')
plt.ylabel('unit')
plt.title('temperature')
plt.grid()
plt.legend(loc='upper left')
plt.show()