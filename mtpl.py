"""matplotlib"""
import matplotlib.pyplot as plt
import seaborn as sns

# sns.displot([0, 1, 2, 3, 4, 5])

# plt.show()

"""2d plot"""
"""single column=univeriant analysis
   two columns= bivarient analysis
   multi columns=multivariant analysis"""
"""two types of data 
   1.numeric data 
   2.categorical data """

#================================================
"""importing personal fetched data"""

price=[55000,65000,24000,13000]
year=[2015,2017,2019,2020]

plt.plot(year,price)
plt.show()

#==================================================
"""importing csv file"""

import pandas as pd 
batsman=pd.read_csv("sharma-kohli.csv")
batsman
plt.plot(batsman["index"],batsman["V Kohli"])
plt.plot(batsman["index"],batsman["RG Sharma"])
plt.show()

"""label titles"""
plt.plot(batsman["index"],batsman["V Kohli"])
plt.plot(batsman["index"],batsman["RG Sharma"])
plt.title("Rohit Sharma vs V Kohli Carier Comparison")
plt.xlabel("Seasons")
plt.ylabel("Runs scored")
plt.show()

"""colors"""
plt.plot(batsman["index"],batsman["V Kohli"],color="green")
plt.plot(batsman["index"],batsman["RG Sharma"],color="black")
plt.title("Rohit Sharma vs V Kohli Carier Comparison")
plt.xlabel("Seasons")
plt.ylabel("Runs scored")
plt.grid()
plt.show()

"""Line style"""
plt.plot(batsman["index"],batsman["RG Sharma"],color="black",linestyle='--',linewidth=3,marker="D")
plt.plot(batsman["index"],batsman["V Kohli"],color="red",linestyle="dashdot")
plt.show()

"""label and legend"""
plt.plot(batsman["index"],batsman["RG Sharma"],color="blue",linestyle="dotted",linewidth=3,label="RG Sharma")
plt.plot(batsman["index"],batsman["V Kohli"],color="yellow",linestyle="dashed",linewidth=3,label="V Kohli")
plt.legend(loc="upper right")
plt.show()

"""xlim and ylim"""
plt.xlim(2008,2010)
plt.ylim(200,500)
plt.grid()
plt.show()

