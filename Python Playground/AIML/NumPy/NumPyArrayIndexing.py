# NumPy Array Indexing

import numpy as np

# Accessing elements in 1-D array
arr = np.array([1, 2, 3, 4])
print(arr[0])  # First element
print(arr[1])  # Second element
print(arr[2] + arr[3])  # Sum of third and fourth elements

# Accessing elements in 2-D array
arr = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])
print('2nd element on 1st row:', arr[0, 1])  # First row, second column
print('5th element on 2nd row:', arr[1, 4])  # Second row, fifth column

# Accessing elements in 3-D array
arr = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])
print(arr[0, 1, 2])  # Third element of the second array of the first array

# Negative Indexing
print('Last element from 2nd dim:', arr[1, -1])  # Last element from second dimension
