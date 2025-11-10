# Converting a series of strings
import pandas as pd

df = pd.DataFrame({'date': ['2023-07-15', '2023-07-16', '2023-07-17']})
df['date'] = pd.to_datetime(df['date'])
print(df)