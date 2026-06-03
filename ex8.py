#create bar chart to display GDP growth rate of india & china between year 2010 to 2025 (not overlapping bar)
import matplotlib.pyplot as plt
import numpy as np
years = list(range(2010, 2026))

india_gdp_growth = [
    10.3,  # 2010
    6.6,   # 2011
    5.5,   # 2012
    6.4,   # 2013
    7.4,   # 2014
    8.0,   # 2015
    8.3,   # 2016
    6.8,   # 2017
    6.5,   # 2018
    4.0,   # 2019
    -5.8,  # 2020
    9.1,   # 2021
    7.2,   # 2022
    8.2,   # 2023
    6.8,   # 2024
    6.5    # 2025
]

china_gdp_growth = [
    10.6,  # 2010
    9.5,   # 2011
    7.9,   # 2012
    7.8,   # 2013
    7.3,   # 2014
    6.9,   # 2015
    6.7,   # 2016
    6.9,   # 2017
    6.7,   # 2018
    6.0,   # 2019
    2.2,   # 2020
    8.4,   # 2021
    3.0,   # 2022
    5.2,   # 2023
    4.8,   # 2024
    4.5    # 2025
]

x = np.arange(len(years))
plt.figure(figsize=(15,12))
plt.bar(x - 0.2,india_gdp_growth,width=0.4,color='blue',label='india gdp')
plt.bar(x + 0.2,china_gdp_growth,width=0.4,color='red',label='china gdp')
plt.title("Diffrence  between india and china gdp growth rate")
plt.xticks(ticks=x,labels=years)

#plt.yticks(ticks=range(2.0,11.0,1.0))
plt.yticks(ticks=np.arange(-6.0 ,11.0, 1.0))
plt.legend()
plt.grid()
plt.show()