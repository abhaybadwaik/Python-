# NumPy Array Copy vs View

import numpy as np

# COPY: A new independent array is created
arr = np.array([1, 2, 3, 4, 5])
x = arr.copy()
arr[0] = 42  # Changing original array

print("Original Array:", arr)  # [42, 2, 3, 4, 5]
print("Copied Array:", x)  # [1, 2, 3, 4, 5] (Unchanged)

# VIEW: A reference to the original array
arr = np.array([1, 2, 3, 4, 5])
x = arr.view()
arr[0] = 42  # Changing original array

print("Original Array:", arr)  # [42, 2, 3, 4, 5]
print("View Array:", x)  # [42, 2, 3, 4, 5] (Changed)

# VIEW Modification: Changes reflect in the original array
arr = np.array([1, 2, 3, 4, 5])
x = arr.view()
x[0] = 31  # Changing view

print("Original Array:", arr)  # [31, 2, 3, 4, 5]
print("View Array:", x)  # [31, 2, 3, 4, 5] (Both affected)

# Checking ownership of data using `base` attribute
arr = np.array([1, 2, 3, 4, 5])
x = arr.copy()  # Independent copy
y = arr.view()  # Reference to original array

print("Copy Base:", x.base)  # None (Independent)
print("View Base:", y.base)  # Original array reference
