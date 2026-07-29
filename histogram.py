"""histogram"""
"""plot the histogram by adding manual columns"""
import matplotlib.pyplot as plt

marks={23,25,34,45,56,78,89}
plt.hist(marks,bins=[20,30,40,50,60,70,80,90],color="black")
plt.title("marks frequency")
plt.show()

#============================================================
"""plot the histogram by using csv file"""

import pandas as pd 
df=pd.read_csv("batter.csv")
df.head(100)
plt.hist(df["avg"],bins=[20,30,40,50],color="skyblue")
plt.title("frequencies of average")
plt.xlabel("averages")
plt.ylabel("frequencies")
plt.show()

#========================================================
import numpy as np
arr=np.load("big-array.npy")
plt.hist(arr)
plt.show()