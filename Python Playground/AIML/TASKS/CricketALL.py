import pandas as pd
import matplotlib.pyplot as plt
import os
import re

# Set your base folder path
folder = r'C:\Users\ABHAY\Desktop\ABHAY\cricket data Set'
print(os.listdir(folder))
a = input("Enter the Folder Name: ")
dynamic_path = fr'C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\{a}'
x = os.listdir(dynamic_path)

for y in x:
    if a == 'Batting':
        z = y.strip('.csv')
        df = pd.read_csv(rf'C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\{a}\{z}.csv')
        print(z)
        print(df.head(5))
        print(df.columns.tolist())
        df.reset_index(inplace=True)
        print(df.head(5))
        filt = input("Enter the column to filter (e.g., HS, Mat, 100, 50): ")
        df[filt] = df[filt].astype(str).str.replace(r'[^0-9.]', '', regex=True)
        df[filt] = pd.to_numeric(df[filt]).dropna()
        name = input("Enter player name (e.g., Virat Kohli): ")
        escaped_search_word = re.escape(name)
        filtered_df = df[df.apply(lambda row: row.astype(str).str.contains(escaped_search_word, case=False, na=False, regex=True).any(), axis=1)]
        print(filtered_df.to_string())
        for i, j in filtered_df.iterrows():
            player_name = name
            stats = j.iloc[4:].astype(float)
            plt.figure(figsize=(8, 5))
            plt.bar(stats.index, stats.values, color='red')
            plt.xlabel("Statistics")
            plt.ylabel("Values")
            plt.title(f"Performance of {player_name} in {z}")
            plt.xticks(rotation=90)
            plt.grid(axis='y', linestyle='--', alpha=0.7)
            plt.show()
        saving = input("Save changes? (Yes/No): ")
        if saving.lower() in ['yes', 'y']:
            df.to_csv(rf'C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\{a}\{z}.csv', index=False)

    elif a == 'Bowling':
        z = y.strip('.csv')
        df = pd.read_csv(rf'C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\{a}\{z}.csv')
        print(z)
        print(df.head(5))
        print(df.columns.tolist())
        df.reset_index(inplace=True)
        print(df.head(5))
        filt = input("Enter the column to filter (e.g., Wkts, Econ): ")
        name = input("Enter player name: ")
        escaped_search_word = re.escape(name)
        filtered_df = df[df.apply(lambda row: row.astype(str).str.contains(escaped_search_word, case=False, na=False, regex=True).any(), axis=1)]
        print(filtered_df.to_string())
        for i, j in filtered_df.iterrows():
            player_name = name
            stats = j.iloc[4:].astype(float)
            plt.figure(figsize=(8, 5))
            plt.bar(stats.index, stats.values, color='blue')
            plt.xlabel("Statistics")
            plt.ylabel("Values")
            plt.title(f"Performance of {player_name} in {z}")
            plt.xticks(rotation=90)
            plt.grid(axis='y', linestyle='--', alpha=0.7)
            plt.show()
        saving = input("Save changes? (Yes/No): ")
        if saving.lower() in ['yes', 'y']:
            df.to_csv(rf'C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\{a}\{z}.csv', index=False)

    elif a == 'Fielding':
        z = y.strip('.csv')
        df = pd.read_csv(rf'C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\{a}\{z}.csv')
        print(z)
        print(df.head(5))
        print(df.columns.tolist())
        df.reset_index(inplace=True)
        print(df.head(5))
        name = input("Enter player name: ")
        escaped_search_word = re.escape(name)
        filtered_df = df[df.apply(lambda row: row.astype(str).str.contains(escaped_search_word, case=False, na=False, regex=True).any(), axis=1)]
        print(filtered_df.to_string())
        for i, j in filtered_df.iterrows():
            player_name = name
            stats = j.iloc[4:].astype(float)
            plt.figure(figsize=(8, 5))
            plt.bar(stats.index, stats.values, color='green')
            plt.xlabel("Statistics")
            plt.ylabel("Values")
            plt.title(f"Performance of {player_name} in {z}")
            plt.xticks(rotation=45)
            plt.grid(axis='y', linestyle='--', alpha=0.7)
            plt.show()
        saving = input("Save changes? (Yes/No): ")
        if saving.lower() in ['yes', 'y']:
            df.to_csv(rf'C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\{a}\{z}.csv', index=False)