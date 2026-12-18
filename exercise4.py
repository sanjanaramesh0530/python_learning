import numpy as np
age=np.array([25, 30, 35, 40, 45])
result=np.where(age>30, "Older than 30", "30 or younger")
print(result)
#or
result2=age[age>34]
print(result2)
