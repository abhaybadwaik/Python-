import pandas as pd
import matplotlib.pyplot as plt
import re

# Load the batting datasets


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

# Ask for player name
player_name = input("Enter the player's name: ")

# Fetch player data from all formats
odi_player = get_player_data(player_name, batting_odi)
test_player = get_player_data(player_name, batting_test)
t20_player = get_player_data(player_name, batting_t20)

# Check if player exists in any format
if odi_player is None and test_player is None and t20_player is None:
    print(f"No data found for player: {player_name}")
else:
    # Prepare data for plotting
    formats = ['ODI', 'Test', 'T20']
    runs = []
    highest_scores = []
    centuries = []
    half_centuries = []

    for player in [odi_player, test_player, t20_player]:
        if player is not None:
            runs.append(player['Runs'])
            highest_scores.append(player['HS'])
            centuries.append(player['100'])
            half_centuries.append(player['50'])
        else:
            runs.append(0)
            highest_scores.append(0)
            centuries.append(0)
            half_centuries.append(0)

    # Plotting
    fig, ax = plt.subplots(2, 2, figsize=(12, 8))
    fig.suptitle(f"Career Comparison for {player_name}", fontsize=16)

    # Runs
    ax[0, 0].bar(formats, runs, color=['blue', 'green', 'red'])
    ax[0, 0].set_title('Total Runs')
    ax[0, 0].set_ylabel('Runs')

    # Highest Score
    ax[0, 1].bar(formats, highest_scores, color=['blue', 'green', 'red'])
    ax[0, 1].set_title('Highest Score')
    ax[0, 1].set_ylabel('Runs')

    # Centuries
    ax[1, 0].bar(formats, centuries, color=['blue', 'green', 'red'])
    ax[1, 0].set_title('Centuries')
    ax[1, 0].set_ylabel('Number of 100s')

    # Half-Centuries
    ax[1, 1].bar(formats, half_centuries, color=['blue', 'green', 'red'])
    ax[1, 1].set_title('Half-Centuries')
    ax[1, 1].set_ylabel('Number of 50s')

    plt.tight_layout()
    plt.show()