# NumPy Data Type Conversion

import numpy as np

# Change data type using 'i' (integer)
arr = np.array([1.1, 2.1, 3.1])
newarr = arr.astype('i')
print(newarr)
print(newarr.dtype)  # int32 or int64 depending on system

# Change data type from float to integer
arr = np.array([1.1, 2.1, 3.1])
newarr = arr.astype(int)
print(newarr)
print(newarr.dtype)  # int32 or int64

# Change data type from integer to boolean
arr = np.array([1, 0, 3])
newarr = arr.astype(bool)
print(newarr)
print(newarr.dtype)  # bool
