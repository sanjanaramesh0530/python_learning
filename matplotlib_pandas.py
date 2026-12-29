import matplotlib.pyplot as plt
import pandas as pd  
import numpy as np 
import seaborn as sns 

df=pd.read_csv('data.csv')
print(df["Type1"].value_counts(ascending=True))
plt.bar(df["Type1"].value_counts().index, df["Type1"].value_counts().values)
plt.xlabel("Type 1")
plt.ylabel("Count")
plt.title("Distribution of Type 1")
plt.show()