import matplotlib.pyplot as plt

height = [0,1,2,3,4,5,6,8,10,12]
direction = [180,175,170,165,160,155,150,140,130,120]
speed = [5,8,10,12,15,18,20,22,24,25]

plt.figure(figsize=(8,5))

plt.subplot(1,2,1)
plt.plot(direction,height)
plt.xlabel("Direction (deg)")
plt.ylabel("Height (km)")
plt.title("Wind Direction")

plt.subplot(1,2,2)
plt.plot(speed,height)
plt.xlabel("Speed (m/s)")
plt.ylabel("Height (km)")
plt.title("Wind Speed")

plt.tight_layout()
plt.show()