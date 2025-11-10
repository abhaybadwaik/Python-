import pandas as pd
import matplotlib.pyplot as plt
import re

# Load the fielding datasets
fielding_odi = pd.read_csv(r"C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\Fielding\Fielding_ODI.csv")
fielding_t20 = pd.read_csv(r"C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\Fielding\Fielding_t20.csv")
fielding_test = pd.read_csv(r"C:\Users\ABHAY\Desktop\ABHAY\cricket data Set\Fielding\Fielding_test.csv")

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
def convert_to_numeric(player_data):
    if player_data is not None:
        player_data['Mat'] = pd.to_numeric(player_data['Mat'], errors='coerce')  # Matches
        player_data['Inns'] = pd.to_numeric(player_data['Inns'], errors='coerce')  # Innings
        player_data['Dis'] = pd.to_numeric(player_data['Dis'], errors='coerce')  # Dismissals
        player_data['Ct'] = pd.to_numeric(player_data['Ct'], errors='coerce')  # Catches
    return player_data

# Ask for player name
player_name = input("Enter the player's name: ")

# Fetch player data from all formats
odi_player = convert_to_numeric(get_player_data(player_name, fielding_odi))
test_player = convert_to_numeric(get_player_data(player_name, fielding_test))
t20_player = convert_to_numeric(get_player_data(player_name, fielding_t20))

# Check if player exists in any format
if odi_player is None and test_player is None and t20_player is None:
    print(f"No data found for player: {player_name}")
else:
    # Prepare data for plotting
    formats = ['ODI', 'Test', 'T20']
    matches_played = []
    innings = []
    dismissals = []
    catches = []

    for player in [odi_player, test_player, t20_player]:
        if player is not None:
            matches_played.append(player['Mat'] if not pd.isna(player['Mat']) else 0)
            innings.append(player['Inns'] if not pd.isna(player['Inns']) else 0)
            dismissals.append(player['Dis'] if not pd.isna(player['Dis']) else 0)
            catches.append(player['Ct'] if not pd.isna(player['Ct']) else 0)
        else:
            matches_played.append(0)
            innings.append(0)
            dismissals.append(0)
            catches.append(0)

    # Plotting
    fig, ax = plt.subplots(2, 2, figsize=(12, 8))
    fig.suptitle(f"Fielding Comparison for {player_name}", fontsize=16)

    # Matches Played
    ax[0, 0].bar(formats, matches_played, color=['blue', 'green', 'red'])
    ax[0, 0].set_title('Matches Played')
    ax[0, 0].set_ylabel('Matches')

    # Innings
    ax[0, 1].bar(formats, innings, color=['blue', 'green', 'red'])
    ax[0, 1].set_title('Innings')
    ax[0, 1].set_ylabel('Innings')

    # Dismissals
    ax[1, 0].bar(formats, dismissals, color=['blue', 'green', 'red'])
    ax[1, 0].set_title('Dismissals')
    ax[1, 0].set_ylabel('Dismissals')

    # Catches
    ax[1, 1].bar(formats, catches, color=['blue', 'green', 'red'])
    ax[1, 1].set_title('Catches')
    ax[1, 1].set_ylabel('Catches')

    plt.tight_layout()
    plt.show()