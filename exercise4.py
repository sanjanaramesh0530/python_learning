import numpy as np
age=np.array([25, 30, 35, 40, 45])
result=np.where(age>30, "Older than 30", "30 or younger")
result1=np.where(age>30,age,0)
print(result)
print(result1)
#or
result2=age[age>34]
print(result2)
