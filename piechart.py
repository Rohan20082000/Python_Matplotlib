"""pie chart"""
"""plot the piechart by giving manual data"""

import matplotlib.pyplot as plt
import pandas as pd 

data=[34,67,89,56,78]
subjects=["maths","english","hindi","science","geography"]
plt.pie(data,labels=subjects)
plt.title("marks piechart")
plt.show()

#====================================================================
"""plot piechart by using csv file"""

d=pd.read_csv("gayle-175.csv")
plt.pie(d["batsman_runs"],labels=d["batsman"],autopct='%0.1f%%',explode=[0,0,0,0,0,1],shadow=True)


#autopct for showing percentage 
#explode for make seperateparticular part of the piechar
#shadow to show the shadow on piechard 
plt.savefig("sample.png")
#=========================================================================

    