import requests
import csv
from io import StringIO
from datetime import datetime

def get_matches():
    url = "https://footystats.org/matches/today.csv"
    response = requests.get(url)
    response.raise_for_status()  # Check if the request was successful

    csv_data = response.text
    matches = list(csv.DictReader(StringIO(csv_data)))

    filtered_matches = []

    for match in matches:
        home_win = float(match['home_win_percentage'])
        away_win = float(match['away_win_percentage'])
        home_form = float(match['home_form'])
        away_form = float(match['away_form'])
        games_played_home = int(match['games_played_home'])
        games_played_away = int(match['games_played_away'])

        # Case 1
        if home_win >= 75 and away_win <= 33 and home_form >= 2 and away_form <= 0.99 and games_played_home >= 5 and games_played_away >= 5:
            filtered_matches.append(match)
        # Case 2
        elif home_win <= 33 and away_win >= 75 and home_form <= 0.33 and away_form >= 2 and games_played_home >= 5 and games_played_away >= 5:
            filtered_matches.append(match)

    return filtered_matches

matches = get_matches()
for match in matches:
    print(match)
