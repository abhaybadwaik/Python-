import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
file=rf'C:\Users\ABHAY\Desktop\ABHAY\cricket data Set'
print(os.listdir(file))
a=input("Enter Folder Name: ")
file1=rf'C:\Users\ABHAY\Desktop\ABHAY\cricket data Set/{a}'
print(os.listdir(file1))
b=input("Enter File Name: ")
df=pd.read_csv(rf'C:\Users\ABHAY\Desktop\ABHAY\cricket data Set/{a}/{b}.csv')
print(df.columns.tolist())
# df.dropna(inplace=True)
# df.drop_duplicates(inplace=True)
print(df.to_string())
d=input("Enter the column name to filter the data ")
df[d]=df[d].astype(str).str.replace(r'[^0-9.]','', regex=True)
df[d] = pd.to_numeric(df[d]).dropna()
c=input("Enter the column name for to sort the values ")
if df[c].dtype == 'object':
    df[c] = pd.to_numeric(df[c], errors='coerce')
df=df.sort_values(by=c,ascending=False)
print(df.to_string())
x=int(input("Enter No of Players: "))
e=df['Player'].iloc[:x]
f=df[c].iloc[:x]
plt.figure(figsize=(10,15))
bars=plt.bar(e,f,width=0.5)
plt.xticks(rotation=90)
plt.title(f"Top {x} Players in {b}")
plt.xlabel("Players")
plt.ylabel(f"{c}")
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval, f"{yval:.1f}", ha='center', va='bottom', fontsize=10, fontweight='bold')
plt.show()