import numpy as np
import matplotlib.pyplot as plt
teams = ["GT", "CSK", "MI", "RCB", "KKR"]
venues = ["Ahmedabad", "Mumbai", "Chennai", "Bengaluru", "Kolkata"]

runs = [
    [210, 185, 195, 220, 205],
    [180, 190, 215, 175, 200],
    [205, 225, 185, 195, 210],
    [190, 180, 175, 235, 185],
    [215, 205, 195, 200, 225]
]
plt.figure(figsize=(15,12))
plt.imshow(runs,cmap='viridis',interpolation='nearest')

plt.xticks(range(len(venues)), venues)
plt.yticks(range(len(teams)), teams)


plt.colorbar(label="Average Runs")
plt.title("IPL Teams Performance by Venue")

plt.show()           