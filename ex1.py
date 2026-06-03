#create chart to display no of ODI PLAYED in each year in mans cricket between year 2000 to 2025
import matplotlib.pyplot as plt
x = [
    2000, 2001, 2002, 2003, 2004,
    2005, 2006, 2007, 2008, 2009,
    2010, 2011, 2012, 2013, 2014,
    2015, 2016, 2017, 2018, 2019,
    2020, 2021, 2022, 2023, 2024, 2025
]

y = [
    131, 120, 145, 147, 128,
    107, 160, 191, 126, 153,
    132, 140, 150, 163, 151,
    147, 146, 129, 161, 157,
    89, 74, 134, 220, 103, 114
]
plt.plot(x,y,color="blue",marker="o")
plt.title("No of odi played in each year in mans cricket")
plt.xlabel("Years")
plt.ylabel("Matches")
plt.xticks(ticks=range(2000,2025),labels=range(2000,2025))
plt.yticks(ticks=range(70,251,10))
plt.legend(loc='best')
plt.grid(visible=True,which='major',axis='both')

plt.show()