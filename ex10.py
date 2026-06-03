# Create heatmap chart to display last 30 days temperature of Ahmedabad City

import matplotlib.pyplot as plt
import numpy as np

ahmedabad_temp = [
    33.9, 33.9, 33.5, 33.1, 33.0,
    33.7, 35.4, 35.6, 35.8, 36.0,
    37.2, 37.0, 36.9, 36.6, 35.1,
    35.1, 36.4, 36.7, 36.2, 35.2,
    34.8, 35.8, 35.6, 35.9, 35.6,
    36.0, 36.2, 36.5, 35.8, 35.4
]

data = np.array([ahmedabad_temp])
data = np.random.randint(25, 40, (24, 30))

plt.figure(figsize=(14, 3))

plt.imshow(
    data,
    cmap='viridis',
    interpolation='nearest',
    aspect='auto'
)

plt.xticks(ticks=range(30), labels=range(1, 31))
# plt.yticks([0], ['Temperature'])
plt.yticks(ticks=range(24), labels=range(24))
plt.colorbar(label='Temperature (°C)')
plt.xlabel('Days')
# plt.ylabel('Ahmedabad')
plt.ylabel('hours')
plt.title('Ahmedabad Temperature Heatmap (30 Days)')

plt.show()
