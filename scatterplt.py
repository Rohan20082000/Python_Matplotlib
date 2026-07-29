"""scatterplt"""
"""basec scatterplt code"""
import matplotlib.pyplot as plt

x=[1,2,3,4,5]
y=[25,37,24,35,67]
plt.scatter(x,y)
plt.show()

"""imorting csv """
import pandas as pd 
data=pd.read_csv("batter.csv") 
data.head(5)

plt.scatter(data["avg"],data["strike_rate"],color="Orange")
plt.title("Average and Strikerate")
plt.xlabel("Average")
plt.ylabel("Strikerate")
plt.grid()
plt.show()


