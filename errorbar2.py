import matplotlib.pyplot as plt 
import numpy as np 

players = ['Virat Kohli', 'Rohit Sharma', 'Shubman Gill', 'Shreyas Iyer']
average = [58.72, 48.84, 55.00, 46.00]
errors = [4.1, 4.8, 5.2, 5.5] 

plt.errorbar(players,average,errors,fmt='o',capsize=7,ecolor='blue')
plt.xlabel("players name")
plt.ylabel("aevrage ")
#plt.yticks(ticks=range(45,60))#labels=range(45,60))
plt.grid()
plt.title("error bar plot chart")
plt.show()