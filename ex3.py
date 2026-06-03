import matplotlib.pyplot as plt

years = list(range(2000, 2026))

t20_matches = [
    0,    # 2000
    0,    # 2001
    0,    # 2002
    0,    # 2003
    0,    # 2004
    3,    # 2005
    9,    # 2006
    38,   # 2007
    29,   # 2008
    48,   # 2009
    68,   # 2010
    21,   # 2011
    82,   # 2012
    53,   # 2013
    61,   # 2014
    97,   # 2015
    100,  # 2016
    126,  # 2017
    145,  # 2018
    723,  # 2019
    550,  # 2020
    664,  # 2021
    748,  # 2022
    876,  # 2023
    920,  # 2024
    950   # 2025
]

plt.plot(years,t20_matches,color="skyblue",marker="*")
plt.title("t20 mathes played in 2000 to 2026")
plt.xticks(ticks=range(2000,2026))
plt.yticks(ticks=range(0,1100,100))
plt.xlabel("years")
plt.ylabel("matchs")
plt.legend(loc='best')
plt.grid()
plt.show()