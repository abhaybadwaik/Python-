# NumPy Joining Arrays

import numpy as np

# Example 1: Concatenating two 1-D arrays
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

arr = np.concatenate((arr1, arr2))
print("Concatenated 1-D Array:\n", arr)

# Example 2: Concatenating two 2-D arrays along rows (axis=1)
arr1 = np.array([[1, 2], [3, 4]])
arr2 = np.array([[5, 6], [7, 8]])

arr = np.concatenate((arr1, arr2), axis=1)
print("\nConcatenated 2-D Array (axis=1):\n", arr)

# Example 3: Stacking arrays along a new axis
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

arr = np.stack((arr1, arr2), axis=1)
print("\nStacked Array (New Axis - axis=1):\n", arr)

# Example 4: Stacking along rows using hstack()
arr = np.hstack((arr1, arr2))
print("\nHorizontally Stacked Array:\n", arr)

# Example 5: Stacking along columns using vstack()
arr = np.vstack((arr1, arr2))
print("\nVertically Stacked Array:\n", arr)

# Example 6: Stacking along depth using dstack()
arr = np.dstack((arr1, arr2))
print("\nDepth Stacked Array:\n", arr)
