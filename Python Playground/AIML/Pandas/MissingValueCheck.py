import pandas as pd
import numpy as np

df = pd.DataFrame({'A': [1, 2, np.nan, 4],
                   'B': [5, np.nan, np.nan, 8],
                   'C': ['a', 'b', 'c', None]})

print(df.isnull())  # Boolean mask of missing values
print(df.isnull().sum())

# Identifying Missing Data
# In pandas, missing data can be represented in several ways:
#
# None: This is a Python singleton object used to represent the absence of a value.
# NaN (Not a Number): This is a special floating-point value defined by the IEEE 754 standard.
# NaT (Not a Time): This is used for missing datetime values.
# Pandas treats None, NaN, and NaT as missing in most operations. We use isnull() or isna() to check for missing values: