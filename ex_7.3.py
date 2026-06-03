# create bar chart to display price hike of gold, sliver between year 2010 to 2025 (not overlapping bar)
import matplotlib.pyplot as plt
import numpy as np
years = list(range(2010, 2026))

gold_price = [
    18500,  # 2010
    26400,  # 2011
    31050,  # 2012
    29600,  # 2013
    28006,  # 2014
    26343,  # 2015
    28623,  # 2016
    29667,  # 2017
    31438,  # 2018
    35220,  # 2019
    48651,  # 2020
    48720,  # 2021
    52670,  # 2022
    65330,  # 2023
    77300,  # 2024
    82000   # 2025
]

silver_price = [
    30000,  # 2010
    56000,  # 2011
    57000,  # 2012
    54000,  # 2013
    43070,  # 2014
    37825,  # 2015
    42000,  # 2016
    37825,  # 2017
    40600,  # 2018
    40850,  # 2019
    63600,  # 2020
    62152,  # 2021
    55100,  # 2022
    78100,  # 2023
    94000,  # 2024
    97000   # 2025
]
x = np.arange(len(years))
plt.figure(figsize=(15,12))
plt.bar(x - 0.2,gold_price,width = 0.4,color='gold',label = 'gold price')
plt.bar(x + 0.2,silver_price,width= 0.4,color='silver',label = 'silver price')
plt.title("price diffrence between gold and silver in year 2010 to 2025")
plt.xticks(ticks= x ,labels=years)
plt.yticks(ticks= range(15000,100000,5000))
plt.grid()
plt.legend()
plt.show()