import matplotlib.pyplot as plt
maths = [78, 85, 90, 62, 88, 76, 95, 89]
science = [72, 80, 84, 69, 91, 77, 85, 88]
english = [65, 70, 75, 80, 68, 72, 78, 74]

data = [maths, science, english]
plt.boxplot(data)
plt.xticks([1,2,3],['maths','science','english'])
plt.title("box plot chart")
plt.ylabel('marks')
plt.grid()
plt.show()