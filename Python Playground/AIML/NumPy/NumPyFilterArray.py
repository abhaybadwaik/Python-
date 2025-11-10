import numpy as np

# Original arrays
arr1 = np.array([41, 42, 43, 44])
arr2 = np.array([1, 2, 3, 4, 5, 6, 7])

# 1. Manual boolean index filtering
manual_filter = [True, False, True, False]
filtered_manual = arr1[manual_filter]

# 2. Filtering values greater than 42 (using loop)
filter_arr1 = [element > 42 for element in arr1]
filtered_greater_42 = arr1[filter_arr1]

# 3. Filtering even numbers (using loop)
filter_arr2 = [element % 2 == 0 for element in arr2]
filtered_even_loop = arr2[filter_arr2]

# 4. Direct NumPy filtering (values > 42)
filtered_greater_42_np = arr1[arr1 > 42]

# 5. Direct NumPy filtering (even numbers)
filtered_even_np = arr2[arr2 % 2 == 0]

# Print all results in one console screen
print("Manual Boolean Filter:", filtered_manual)
print("Filtered (values > 42, loop):", filtered_greater_42)
print("Filtered (even numbers, loop):", filtered_even_loop)
print("Filtered (values > 42, NumPy):", filtered_greater_42_np)
print("Filtered (even numbers, NumPy):", filtered_even_np)
