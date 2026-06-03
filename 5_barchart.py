import matplotlib.pyplot as plt
runs_per_over = [4, 8, 3, 6, 9, 4, 7, 11, 15, 5, 10, 6, 8, 12, 9, 11, 7, 14, 13, 6]

overs = list(range(1,21)) #create list with value of 1 to 20

plt.figure(figsize=(12,10))
plt.bar(overs,runs_per_over,width=0.8,color='blue',edgecolor='white')
plt.ylim(0,25)
plt.xlim(1,20)
plt.xticks(ticks=range(1,21),labels=range(1,21))
plt.grid()
plt.legend()
plt.show()
