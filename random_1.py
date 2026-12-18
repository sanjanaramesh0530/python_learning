import numpy as np

# Create random generator
rng = np.random.default_rng(42)

# 1. Random integer
print("Random Integer:")
print(rng.integers(1, 100))

# 2. Random integers in a 1D array
print("\nRandom 1D Array:")
print(rng.integers(1, 100, size=5))

# 3. Random integers in a 2D array
print("\nRandom 2D Array:")
print(rng.integers(1, 100, size=(3, 4)))

# 4. Random integers in a 3D array
print("\nRandom 3D Array:")
print(rng.integers(1, 100, size=(2, 3, 4)))

# 5. Random decimal numbers (0 to 1)
print("\nRandom Decimals:")
print(rng.random(5))

# 6. Random decimal numbers using uniform distribution
print("\nUniform Distribution (10 to 50):")
print(rng.uniform(10, 50, size=5))

# 7. Random numbers using normal distribution
print("\nNormal Distribution:")
print(rng.normal(loc=50, scale=10, size=5))

# 8. Random selection from an array
arr = np.array([10, 20, 30, 40, 50])
print("\nRandom Choice:")
print(rng.choice(arr, size=3, replace=False))

# 9. Random selection with replacement
print("\nRandom Choice With Replacement:")
print(rng.choice(arr, size=7, replace=True))

# 10. Shuffle an array (modifies original)
arr = np.array([1, 2, 3, 4, 5])
rng.shuffle(arr)
print("\nShuffled Array:")
print(arr)

# 11. Random permutation (returns shuffled copy)
arr = np.array([10, 20, 30, 40, 50])
print("\nRandom Permutation:")
print(rng.permutation(arr))

# 12. Reproducibility using seed
rng1 = np.random.default_rng(42)
rng2 = np.random.default_rng(42)

print("\nSame Seed:")
print(rng1.integers(1, 100, size=5))
print(rng2.integers(1, 100, size=5))