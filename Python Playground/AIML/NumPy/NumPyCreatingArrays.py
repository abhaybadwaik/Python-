# Creating a NumPy ndarray Object
import numpy as np

arr = np.array([1, 2, 3, 4, 5])
print(arr)
print(type(arr))  # Check the type of the object

# Creating an ndarray from a tuple
arr = np.array((1, 2, 3, 4, 5))
print(arr)

# 0-D Array (Scalar)
arr = np.array(42)
print(arr)

# 1-D Array (Uni-dimensional)
arr = np.array([1, 2, 3, 4, 5])
print(arr)

# 2-D Array (Matrix)
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr)

# 3-D Array (Tensor)
arr = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])
print(arr)

# Checking Number of Dimensions
a = np.array(42)
b = np.array([1, 2, 3, 4, 5])
c = np.array([[1, 2, 3], [4, 5, 6]])
d = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])

print(a.ndim)  # 0-D
print(b.ndim)  # 1-D
print(c.ndim)  # 2-D
print(d.ndim)  # 3-




# Creating Higher Dimensional Arrays
arr = np.array([1, 2, 3, 4], ndmin=5)
print(arr)
print('Number of dimensions:', arr.ndim)
