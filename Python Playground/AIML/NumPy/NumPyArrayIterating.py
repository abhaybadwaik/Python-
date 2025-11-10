# NumPy Array Iteration

import numpy as np

# Example 1: Iterating a 1-D array
arr = np.array([1, 2, 3])
print("Iterating 1-D array:")
for x in arr:
    print(x)

# Example 2: Iterating a 2-D array (iterates through rows)
arr = np.array([[1, 2, 3], [4, 5, 6]])
print("\nIterating 2-D array (row by row):")
for x in arr:
    print(x)

# Example 3: Iterating each scalar element in 2-D array
print("\nIterating 2-D array (element by element):")
for x in arr:
    for y in x:
        print(y)

# Example 4: Iterating a 3-D array (iterates through 2-D arrays)
arr = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])
print("\nIterating 3-D array (2-D arrays at a time):")
for x in arr:
    print(x)

# Example 5: Iterating each scalar in a 3-D array
print("\nIterating 3-D array (element by element):")
for x in arr:
    for y in x:
        for z in y:
            print(z)

# Example 6: Iterating using np.nditer()
print("\nIterating using nditer():")
for x in np.nditer(arr):
    print(x)

# Example 7: Iterating with different data types (string)
print("\nIterating with different data types:")
arr = np.array([1, 2, 3])
for x in np.nditer(arr, flags=['buffered'], op_dtypes=['S']):
    print(x)

# Example 8: Iterating with a different step size (skip 1 column)
print("\nIterating with a different step size:")
arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])
for x in np.nditer(arr[:, ::2]):  # Skips every alternate column
    print(x)

# Example 9: Enumerated iteration using ndenumerate()
print("\nEnumerate on 1-D array:")
arr = np.array([1, 2, 3])
for idx, x in np.ndenumerate(arr):
    print(idx, x)

print("\nEnumerate on 2-D array:")
arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])
for idx, x in np.ndenumerate(arr):
    print(idx, x)
