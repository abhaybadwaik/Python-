import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
batting_odi = pd.read_csv(r"C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\Batting\ODI data.csv")
batting_t20 = pd.read_csv(r'C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\Batting\t20.csv')
batting_test=pd.read_csv(r"C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\Batting\test.csv")
bowling_odi=pd.read_csv(r"C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\Bowling\Bowling_ODI.csv")
bowling_t20=pd.read_csv(r"C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\Bowling\Bowling_t20.csv")
bowling_test=pd.read_csv(r"C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\Bowling\Bowling_test.csv")
fielding_odi=pd.read_csv(r"C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\Fielding\Fielding_ODI.csv")
fielding_t20=pd.read_csv(r"C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\Fielding\Fielding_t20.csv")
fielding_test=pd.read_csv(r"C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\Fielding\Fielding_test.csv")

# Function to clean the data
def clean_data(df):
    numeric_columns = ['Mat', 'Inns', 'NO', 'Runs', 'BF', 'SR', '100', '50', '0','Wkts']
    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
    df = df.dropna()
    return df

# Clean each dataset
batting_odi = clean_data(batting_odi)
batting_t20 = clean_data(batting_t20)
batting_test = clean_data(batting_test)

bowling_odi = clean_data(bowling_odi)
bowling_t20 = clean_data(bowling_t20)
bowling_test = clean_data(bowling_test)

fielding_odi = clean_data(fielding_odi)
fielding_t20 = clean_data(fielding_t20)
fielding_test = clean_data(fielding_test)

#Group by player and sum the runs
#Top five batsman performance according to matches
batsmen_performance = batting_odi.groupby('Player')['Runs'].sum().reset_index()
top_batsmen = batsmen_performance.sort_values(by='Runs', ascending=False).head(5)
plt.subplot(1, 3, 1)
sns.barplot(x='Runs', y='Player', data=top_batsmen,palette='viridis')
plt.title('Top 5 Batsmen Based on Runs(ODI)')

batsmen_performance = batting_t20.groupby('Player')['Runs'].sum().reset_index()
top_batsmen = batsmen_performance.sort_values(by='Runs', ascending=False).head(5)
plt.subplot(1, 3, 2)
sns.barplot(x='Runs', y='Player', data=top_batsmen,palette='viridis')
plt.title('Top 5 Batsmen Based on Runs(t20)')

batsmen_performance = batting_test.groupby('Player')['Runs'].sum().reset_index()
top_batsmen = batsmen_performance.sort_values(by='Runs', ascending=False).head(5)
plt.subplot(1, 3, 3)
sns.barplot(x='Runs', y='Player', data=top_batsmen,palette='viridis')
plt.title('Top 5 Batsmen Based on Runs(test)')
plt.show()


# Top five Bowler performance based on Wickets
bowler_performance=bowling_odi.groupby('Player',as_index=False)['Wkts'].max()
top_bowler=bowler_performance.sort_values(by='Wkts',ascending=False).head(5)
plt.subplot(1, 3, 1)
sns.barplot(x='Wkts', y='Player', data=top_bowler,palette='viridis')
plt.title('Top 5 Bowlers Based on Wickets in ODI')

bowler_performance=bowling_t20.groupby('Player',as_index=False)['Wkts'].max()
top_bowler=bowler_performance.sort_values(by='Wkts',ascending=False).head(5)
plt.subplot(1, 3, 2)
sns.barplot(x='Wkts', y='Player', data=top_bowler,palette='viridis')
plt.title('Top 5 Bowlers Based on Wickets in t20')

bowler_performance = bowling_test.groupby('Player',as_index=False)['Wkts'].max()
top_bowler = bowler_performance.sort_values(by='Wkts', ascending=False).head(5)
plt.subplot(1, 3, 3)
sns.barplot(x='Wkts', y='Player', data=top_bowler,palette='viridis')
plt.title('Top 5 Bowlers (Test)')
plt.show()

# Top five fielder performance based on catch
fielding_performance = fielding_odi.groupby('Player')['Ct'].sum().reset_index()
top_fielder = fielding_performance.sort_values(by='Ct', ascending=False).head(5)
plt.subplot(1, 3, 1)
sns.barplot(x='Ct', y='Player', data=top_fielder, palette='viridis')
plt.title('Top 5 Fielders (ODI)')

fielding_t20['Ct'] = pd.to_numeric(fielding_t20['Ct'], errors='coerce').fillna(0).astype(int)
fielding_t20['Player'].fillna('Unknown Player', inplace=True)
fielding_performance = fielding_t20.groupby('Player')['Ct'].sum().reset_index()
fielding_performance = fielding_performance[fielding_performance['Ct'] > 0]  # Exclude zero values
top_fielder = fielding_performance.sort_values(by='Ct', ascending=False).head(5)
plt.subplot(1, 3, 2)
sns.barplot(x='Ct', y='Player', data=top_fielder, palette='magma')
plt.title('Top 5 Fielders (T20)')

fielding_performance = fielding_test.groupby('Player')['Ct'].sum().reset_index()
top_fielder = fielding_performance.sort_values(by='Ct', ascending=False).head(5)
plt.subplot(1, 3, 3)
sns.barplot(x='Ct', y='Player', data=top_fielder, palette='plasma')
plt.title('Top 5 Fielders (Test)')
plt.tight_layout()
plt.show()


#single player performnace in all three format
batting_odi['Matches'] = 'ODI'
batting_t20['Matches'] = 'T20'
batting_test['Matches'] = 'Test'
# Combine all formats into one dataframe
batting_data = pd.concat([batting_odi, batting_t20, batting_test], ignore_index=True)
# Analyze player performance across formats
player_performance = batting_data.groupby(['Player', 'Matches'])[['Runs', 'Ave']].sum().reset_index()
print(player_performance)
# Filter for a specific player (e.g., Virat Kohli)
player_name = 'RG Sharma (INDIA)'
player_data = player_performance[player_performance['Player'] == player_name]

plt.figure(figsize=(10, 6))
sns.barplot(x='Matches', y='Runs', data=player_data, palette='viridis',width=0.2)
plt.title(f'Performance of {player_name} Across Matches')
plt.show()


#single player performnace in all three format
batting_odi['Matches'] = 'ODI'
batting_t20['Matches'] = 'T20'
batting_test['Matches'] = 'Test'
# Combine all formats into one dataframe
batting_data = pd.concat([batting_odi, batting_t20, batting_test], ignore_index=True)
# Analyze player performance across formats
player_performance = batting_data.groupby(['Player', 'Matches'])[['Runs', 'Ave']].sum().reset_index()
print(player_performance)
# Filter for a specific player (e.g., Virat Kohli)
player_name = 'RG Sharma (INDIA)'
player_data = player_performance[player_performance['Player'] == player_name]

plt.figure(figsize=(10, 6))
sns.barplot(x='Matches', y='Runs', data=player_data, palette='viridis',width=0.2)
plt.title(f'Performance of {player_name} Across Matches')
plt.show()