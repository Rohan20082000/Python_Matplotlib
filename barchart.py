"""barchart"""
#==================================================================================
import pandas as pd 
import matplotlib.pyplot as plt 

subjects=["english","maths","science","hindi"]
marks=[89,79,80,99]

plt.bar(subjects,marks,color="skyblue")
plt.title("subject marks of each student")
plt.xlabel("subjects")
plt.ylabel("marks")
plt.grid()
plt.show()

#===================================================================================
"""horizontal bar(barh)"""
df=pd.read_csv("sharma-kohli.csv")
plt.barh(df["index"],df["RG Sharma"],color="skyblue")
plt.show()

#===================================================================================

# import pandas as pd
# import matplotlib.pyplot as plt 
# records=pd.read_csv("batsman_season_record.csv")
# plt.bar(records["batsman"],records["2017"],label="2017")
# plt.bar(records["batsman"],records["2016"],bottom=df["2017"],label="2016")
# plt.bar(records["batsman"],records["2015"],bottom=(df["2016"]+df["2017"]),label="2015")

# plt.legend()
# plt.show()

#==================================================================================

