import csv
from collections import defaultdict

TEAM_SIZE = 3  # change as needed

# parsing the lists from the input file
def parse_list(value):
    if not value.strip():
        return set()
    return set(v.strip() for v in value.split(";"))

# loads each user's teammate preferences into a structured dictionary
def load_players(filename):
    players = {}
    with open(filename, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            players[row["name"]] = {
                "prefer": parse_list(row.get("prefer_with", "")),
            }
    return players

def preference_score(player, team, players):
    return sum(1 for member in team if member in players[player]["prefer"])

# list out preferred teammates that didn't sign up
def validate_preferences(players):
    all_names = set(players.keys())

    for name, data in players.items():
        invalid = data["prefer"] - all_names
        if invalid:
            print(
                f"Warning: {name} listed unknown preferred teammates: "
                f"{', '.join(invalid)}"
            )

def build_teams(players):
    teams = []

    for player in players:
        best_team = None
        best_score = -1

        for team in teams:
            if len(team) >= TEAM_SIZE:
                continue

            score = preference_score(player, team, players)
            if score > best_score:
                best_score = score
                best_team = team

        if best_team is not None:
            best_team.append(player)
        else:
            teams.append([player])

    return teams

def write_teams(filename, teams):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["team_id", "member"])
        for i, team in enumerate(teams, start=1):
            for member in team:
                writer.writerow([i, member])

def main():
    input_file = input("Enter file name: ")
    players = load_players(input_file)
    validate_preferences(players)
    teams = build_teams(players)
    write_teams("output_teams.csv", teams)

if __name__ == "__main__":
    main()