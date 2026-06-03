import matplotlib.pyplot as plt
virat = [45, 78, 120, 65, 98, 110]
rohit = [30, 55, 140, 80, 95, 100]
dhoni = [25, 60, 75, 90, 50, 85]

players = [virat, rohit, dhoni]

plt.boxplot(players)
plt.xticks([1,2,3],['virat','rohit','dhoni'])
plt.title("box plot chart of players")
plt.ylabel('runs')
plt.grid()
plt.show()