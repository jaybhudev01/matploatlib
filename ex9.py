import matplotlib.pyplot as plt
#create histogram chart to display walking customers inquiry for 1 year period time.
customers = [
    45, 78, 120, 65, 98, 110, 87, 56, 132, 145,
    76, 89, 154, 67, 92, 101, 83, 74, 129, 138,
    95, 104, 116, 59, 73, 125, 141, 88, 97, 112,
    69, 81, 136, 149, 90, 102, 118, 64, 79, 127,
    143, 85, 99, 115, 71, 84, 133, 147, 93, 106,
    121, 62, 77, 130, 144, 86, 100, 117, 68, 82,
    135, 148, 91, 103, 119, 63, 75, 128, 142, 94,
    107, 122, 60, 80, 131, 146, 87, 96, 113, 70,
    83, 134, 150, 92, 105, 123, 61, 72, 126, 140,
    89, 101, 114, 66, 78, 137, 151, 90, 104, 120
]
plt.hist(customers,bins=10,density=True,color='skyblue',label='sales')
plt.xlabel("cutomers")
plt.ylabel("density")
plt.title("customers inquiery in mall last 100 days")
plt.legend()
plt.grid()
plt.show()