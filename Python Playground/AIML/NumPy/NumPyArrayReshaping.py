# NumPy Array Reshaping

import numpy as np

# Example 1: Reshape from 1-D to 2-D
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
newarr = arr.reshape(4, 3)
print("Reshaped 1-D to 2-D array:\n", newarr)

# Example 2: Reshape from 1-D to 3-D
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
newarr = arr.reshape(2, 3, 2)
print("\nReshaped 1-D to 3-D array:\n", newarr)

# Example 3: Invalid reshape (will raise an error)
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8])
try:
    newarr = arr.reshape(3, 3)  # Invalid reshape
except ValueError as e:
    print("\nError:", e)

# Example 4: Reshaping with unknown dimension (-1)
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8])
newarr = arr.reshape(2, 2, -1)
print("\nReshaped with unknown dimension (-1):\n", newarr)

# Example 5: Flattening an array into 1D
arr = np.array([[1, 2, 3], [4, 5, 6]])
newarr = arr.reshape(-1)
print("\nFlattened array:\n", newarr)
