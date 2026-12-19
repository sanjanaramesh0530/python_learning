import pandas as pd
arr=pd.Series([1,3,5,7,9],index=['a','b','c','d','e'])
print(arr)
print(arr[arr>5])
arr1=arr.loc[['a','c','e']]
print(arr1)
arr2=arr.iloc[[0,2,4]]
print(arr2)
print(arr.iloc[3])