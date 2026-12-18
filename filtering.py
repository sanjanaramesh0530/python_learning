import numpy as np

arr = np.array([10, 25, 30, 45, 50, 65, 70, 85])

# Elements greater than 40
print(arr[arr > 40])

# Elements less than 50
print(arr[arr < 50])

# Elements equal to 30
print(arr[arr == 30])