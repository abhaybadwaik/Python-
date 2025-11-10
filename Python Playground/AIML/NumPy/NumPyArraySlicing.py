# NumPy Array Slicing

import numpy as np

# Slicing in 1-D Array
arr = np.array([1, 2, 3, 4, 5, 6, 7])

print(arr[1:5])   # Elements from index 1 to 4
print(arr[4:])    # Elements from index 4 to end
print(arr[:4])    # Elements from start to index 3

# Negative Slicing
print(arr[-3:-1])  # Elements from the 3rd last to the 2nd last

# Slicing with Step
print(arr[1:5:2])  # Every second element from index 1 to 4
print(arr[::2])    # Every second element from the entire array

# Slicing in 2-D Arrays
arr = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])

print(arr[1, 1:4])   # Elements from index 1 to 3 of the second row
print(arr[0:2, 2])   # Elements at index 2 from both rows
print(arr[0:2, 1:4]) # Slice index 1 to 3 from both rows (returns 2-D array)
