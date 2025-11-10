# NumPy Splitting Arrays

import numpy as np

# Example 1: Splitting a 1-D array into 3 parts
arr = np.array([1, 2, 3, 4, 5, 6])
newarr = np.array_split(arr, 3)
print("Split 1-D Array:", newarr)

# Example 2: Splitting a 1-D array into 4 parts (adjusts elements automatically)
newarr = np.array_split(arr, 4)
print("\nSplit 1-D Array into 4 parts:", newarr)

# Example 3: Accessing individual split arrays
print("\nAccessing Split Arrays:")
print(newarr[0])
print(newarr[1])
print(newarr[2])
print(newarr[3])

# Example 4: Splitting a 2-D array into 3 parts
arr = np.array([[1, 2], [3, 4], [5, 6], [7, 8], [9, 10], [11, 12]])
newarr = np.array_split(arr, 3)
print("\nSplit 2-D Array into 3 parts:\n", newarr)

# Example 5: Splitting a 2-D array along columns (axis=1)
arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12], [13, 14, 15], [16, 17, 18]])
newarr = np.array_split(arr, 3, axis=1)
print("\nSplit 2-D Array along columns (axis=1):\n", newarr)

# Example 6: Using hsplit() (horizontal split)
newarr = np.hsplit(arr, 3)
print("\nHorizontally Split 2-D Array:\n", newarr)

# Example 7: Using vsplit() (vertical split)
newarr = np.vsplit(arr, 2)
print("\nVertically Split 2-D Array:\n", newarr)

# Example 8: Using dsplit() (depth split for 3-D arrays)
arr3d = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])
newarr = np.dsplit(arr3d, 3)
print("\nDepth Split 3-D Array:\n", newarr)
