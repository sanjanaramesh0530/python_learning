import numpy as np

arr = np.array([
    [
        [1, 2, 3],
        [4, 5, 6]
    ],
    [
        [7, 8, 9],
        [10, 11, 12]
    ]
])

print(arr)
print("Shape:", arr.shape)
print("Dimensions:", arr.ndim)
# Access the first 2D array
print(arr[0])

# Access the second 2D array
print(arr[1])

# Access the first row of both 2D arrays
print(arr[:, 0, :])

# Access the first column of both 2D arrays
print(arr[:, :, 0])

# Get the first two elements of every row
print(arr[:, :, :2])

# Reverse the last dimension
print(arr[:, :, ::-1])

# Access a particular element
print(arr[1, 1, 2])