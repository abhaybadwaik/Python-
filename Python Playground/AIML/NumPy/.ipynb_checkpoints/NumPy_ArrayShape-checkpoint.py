# NumPy Array Shape

import numpy as np

# Example 1: Shape of a 2-D array
arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])
print("Array:\n", arr)
print("Shape of array:", arr.shape)  # Output: (2, 4) -> 2 rows, 4 columns

# Example 2: Creating a 5-D array using ndmin
arr = np.array([1, 2, 3, 4], ndmin=5)  # 5-dimensional array
print("\n5D Array:\n", arr)
print("Shape of array:", arr.shape)  # Output: (1, 1, 1, 1, 4)

