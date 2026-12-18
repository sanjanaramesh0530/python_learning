import numpy as np

a = np.array([1, 2, 3])

b = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

c = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])

print(a.shape, a.ndim)
print(b.shape, b.ndim)
print(c.shape, c.ndim)