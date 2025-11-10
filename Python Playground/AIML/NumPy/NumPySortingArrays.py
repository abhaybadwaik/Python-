import numpy as np

# 1. Sorting a numerical array
arr1 = np.array([3, 2, 0, 1])
sorted_arr1 = np.sort(arr1)

# 2. Sorting an array of strings
arr2 = np.array(['banana', 'cherry', 'apple'])
sorted_arr2 = np.sort(arr2)

# 3. Sorting a boolean array
arr3 = np.array([True, False, True])
sorted_arr3 = np.sort(arr3)

# 4. Sorting a 2-D array
arr4 = np.array([[3, 2, 4], [5, 0, 1]])
sorted_arr4 = np.sort(arr4)

# Printing all results together
print("Sorted numerical array:", sorted_arr1)
print("Sorted string array:", sorted_arr2)
print("Sorted boolean array:", sorted_arr3)
print("Sorted 2-D array:\n", sorted_arr4)
