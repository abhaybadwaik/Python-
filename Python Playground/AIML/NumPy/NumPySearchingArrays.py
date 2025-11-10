import numpy as np

# 1. Finding indexes where the value is 4
arr = np.array([1, 2, 3, 4, 5, 4, 4])
x1 = np.where(arr == 4)

# 2. Finding indexes of even numbers
arr2 = np.array([1, 2, 3, 4, 5, 6, 7, 8])
x2 = np.where(arr2 % 2 == 0)

# 3. Finding indexes of odd numbers
x3 = np.where(arr2 % 2 == 1)

# 4. Find index where 7 should be inserted in sorted array
arr3 = np.array([6, 7, 8, 9])
x4 = np.searchsorted(arr3, 7)

# 5. Search from the right side
x5 = np.searchsorted(arr3, 7, side='right')

# 6. Find indexes for multiple values (2, 4, 6) in sorted array
arr4 = np.array([1, 3, 5, 7])
x6 = np.searchsorted(arr4, [2, 4, 6])

# Printing all results together
print("Indexes where value is 4:", x1)
print("Indexes of even numbers:", x2)
print("Indexes of odd numbers:", x3)
print("Index to insert 7 (left):", x4)
print("Index to insert 7 (right):", x5)
print("Indexes to insert 2, 4, 6:", x6)
