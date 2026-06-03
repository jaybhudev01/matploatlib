#create chart to display no of TEST PLAYED in each year in mans cricket between year 2000 to 2025
import matplotlib.pyplot as plt

test_matches = [
    42,  # 2000
    43,  # 2001
    47,  # 2002
    51,  # 2003
    48,  # 2004
    47,  # 2005
    45,  # 2006
    43,  # 2007
    50,  # 2008
    52,  # 2009
    45,  # 2010
    47,  # 2011
    46,  # 2012
    45,  # 2013
    47,  # 2014
    49,  # 2015
    47,  # 2016
    46,  # 2017
    48,  # 2018
    47,  # 2019
    22,  # 2020
    45,  # 2021
    54,  # 2022
    47,  # 2023
    51,  # 2024
    44   # 2025
]

years = list(range(2000, 2026))

plt.plot(years,test_matches,color = 'red',marker = 'o')
plt.title("no of test palyed in 2000 to 2026")
plt.xlabel("years")
plt.ylabel("no mf matches")
plt.xticks(ticks=range(2000,2026))
plt.yticks(ticks=range(20,70,5))
plt.grid("true")
plt.legend()
plt.show()

