import pandas as pd
import matplotlib.pyplot as plt
import re

# Load the bowling datasets
bowling_odi = pd.read_csv(r"C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\Bowling\Bowling_ODI.csv")
bowling_t20 = pd.read_csv(r"C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\Bowling\Bowling_t20.csv")
bowling_test = pd.read_csv(r"C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\Bowling\Bowling_test.csv")

# Function to escape special characters in the player's name
def escape_special_characters(name):
    return re.escape(name)

# Function to fetch player data
def get_player_data(player_name, data):
    escaped_name = escape_special_characters(player_name)
    player = data[data['Player'].str.contains(escaped_name, case=False, na=False, regex=True)]
    if not player.empty:
        return player.iloc[0]  # Return the first match
    else:
        return None

# Function to convert columns to numeric
# Function to convert columns to numeric
def convert_to_numeric(player_data):
    if player_data is not None:
        player_data['Mat'] = pd.to_numeric(player_data['Mat'], errors='coerce')  # Replace 'Mat' with the correct column name
        player_data['Balls'] = pd.to_numeric(player_data['Balls'], errors='coerce')  # Replace 'Balls' with the correct column name
        player_data['Runs'] = pd.to_numeric(player_data['Runs'], errors='coerce')  # Replace 'Runs' with the correct column name
        player_data['Wkts'] = pd.to_numeric(player_data['Wkts'], errors='coerce')  # Replace 'Wkts' with the correct column name
    return player_data
# Ask for player name
player_name = input("Enter the player's name: ")

# Fetch player data from all formats
odi_player = convert_to_numeric(get_player_data(player_name, bowling_odi))
test_player = convert_to_numeric(get_player_data(player_name, bowling_test))
t20_player = convert_to_numeric(get_player_data(player_name, bowling_t20))

# Check if player exists in any format
if odi_player is None and test_player is None and t20_player is None:
    print(f"No data found for player: {player_name}")
else:
    # Prepare data for plotting
    formats = ['ODI', 'Test', 'T20']
    matches_played = []
    balls_bowled = []
    runs_conceded = []
    wickets_taken = []

    for player in [odi_player, test_player, t20_player]:
        if player is not None:
            matches_played.append(player['Mat'] if not pd.isna(player['Mat']) else 0)
            balls_bowled.append(player['Balls'] if not pd.isna(player['Balls']) else 0)
            runs_conceded.append(player['Runs'] if not pd.isna(player['Runs']) else 0)
            wickets_taken.append(player['Wkts'] if not pd.isna(player['Wkts']) else 0)
        else:
            matches_played.append(0)
            balls_bowled.append(0)
            runs_conceded.append(0)
            wickets_taken.append(0)

    # Plotting
    fig, ax = plt.subplots(2, 2, figsize=(12, 8))
    fig.suptitle(f"Bowling Comparison for {player_name}", fontsize=16)

    # Matches Played
    ax[0, 0].bar(formats, matches_played, color=['blue', 'green', 'red'])
    ax[0, 0].set_title('Matches Played')
    ax[0, 0].set_ylabel('Matches')

    # Balls Bowled
    ax[0, 1].bar(formats, balls_bowled, color=['blue', 'green', 'red'])
    ax[0, 1].set_title('Balls Bowled')
    ax[0, 1].set_ylabel('Balls')

    # Runs Conceded
    ax[1, 0].bar(formats, runs_conceded, color=['blue', 'green', 'red'])
    ax[1, 0].set_title('Runs Conceded')
    ax[1, 0].set_ylabel('Runs')

    # Wickets Taken
    ax[1, 1].bar(formats, wickets_taken, color=['blue', 'green', 'red'])
    ax[1, 1].set_title('Wickets Taken')
    ax[1, 1].set_ylabel('Wickets')

    plt.tight_layout()
    plt.show()