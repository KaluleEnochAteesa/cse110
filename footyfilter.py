import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime, timedelta

# Function to get the HTML content of a webpage
def get_html(url):
    response = requests.get(url)
    return response.text

# Function to parse the HTML and extract match data
def parse_html(html):
    soup = BeautifulSoup(html, 'html.parser')
    matches = []
    for match in soup.find_all('div', class_='match-row'):
        date = match.find('div', class_='match-date').text.strip()
        team1 = match.find('div', class_='team1').text.strip()
        team2 = match.find('div', class_='team2').text.strip()
        team1_points = float(match.find('div', class_='team1-points').text.strip())
        team2_points = float(match.find('div', class_='team2-points').text.strip())
        team1_win_pct = float(match.find('div', class_='team1-win-pct').text.strip().strip('%')) / 100
        team2_win_pct = float(match.find('div', class_='team2-win-pct').text.strip().strip('%')) / 100
        matches.append((date, team1, team2, team1_points, team2_points, team1_win_pct, team2_win_pct))
    return matches

# Function to filter matches based on the criteria
def filter_matches(matches):
    filtered_matches = []
    for match in matches:
        date, team1, team2, team1_points, team2_points, team1_win_pct, team2_win_pct = match
        if (team1_points >= 2 and team2_points <= 1 and team1_win_pct >= 0.75 and team2_win_pct <= 0.30) or \
           (team2_points >= 2 and team1_points <= 1 and team2_win_pct >= 0.75 and team1_win_pct <= 0.30):
            filtered_matches.append(match)
    return filtered_matches

# Function to print the filtered matches
def print_matches(matches):
    for match in matches:
        date, team1, team2, team1_points, team2_points, team1_win_pct, team2_win_pct = match
        print(f"Match: {team1} vs {team2} on {date}")

# Main function to get and filter matches
def main():
    url = 'https://footystats.org/matches'
    html = get_html(url)
    matches = parse_html(html)
    filtered_matches = filter_matches(matches)
    print_matches(filtered_matches)

if __name__ == '__main__':
    main()
