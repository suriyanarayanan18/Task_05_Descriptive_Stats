from pathlib import Path

import pandas as pd


DATA_DIR = Path(__file__).parent / "data"


def load_data():
    """Load the four working tables created from the official PDF."""
    games = pd.read_csv(DATA_DIR / "games.csv", parse_dates=["date"])
    players = pd.read_csv(DATA_DIR / "players.csv")
    team_stats = pd.read_csv(DATA_DIR / "team_stats.csv")
    period_stats = pd.read_csv(DATA_DIR / "period_stats.csv")

    return games, players, team_stats, period_stats


def print_check(label, actual, expected):
    """Print a simple validation result."""
    status = "PASS" if actual == expected else "FAIL"
    print(f"{label:<25} {actual:<8} {status}")


def validate_data(games, players, team_stats, period_stats):
    """Compare the working tables with totals published in the PDF."""
    print("DATA VALIDATION")
    print("-" * 45)

    print_check("Games played", len(games), 20)
    print_check("Wins", (games["result"] == "W").sum(), 14)
    print_check("Losses", (games["result"] == "L").sum(), 6)
    print_check("Syracuse goals", games["syracuse_score"].sum(), 193)
    print_check("Opponent goals", games["opponent_score"].sum(), 162)

    print_check("Player rows", len(players), 33)
    print_check("Player goals", players["goals"].sum(), 193)
    print_check("Player assists", players["assists"].sum(), 94)
    print_check("Player points", players["points"].sum(), 287)
    print_check("Player shots", players["shots"].sum(), 517)

    team_lookup = team_stats.set_index("metric")

    print_check(
        "Team-table goals",
        int(team_lookup.loc["goals", "syracuse"]),
        193,
    )
    print_check(
        "Team-table opponent goals",
        int(team_lookup.loc["goals", "opponent"]),
        162,
    )

    print_check(
        "Period Syracuse goals",
        period_stats["syracuse_goals"].sum(),
        193,
    )
    print_check(
        "Period opponent goals",
        period_stats["opponent_goals"].sum(),
        162,
    )


def prepare_game_metrics(games):
    """Create game-level measures used in the factual questions."""
    games = games.copy()

    games["margin"] = (
        games["syracuse_score"] - games["opponent_score"]
    )

    games["combined_score"] = (
        games["syracuse_score"] + games["opponent_score"]
    )

    return games


def print_phase_a_ground_truth(games, players):
    """Calculate the answer key for the factual LLM questions."""
    wins = games[games["result"] == "W"]
    losses = games[games["result"] == "L"]

    top_goal_total = players["goals"].max()
    top_assist_total = players["assists"].max()
    top_points_total = players["points"].max()
    top_game_winner_total = players["game_winning_goals"].max()

    top_goal_scorers = players[players["goals"] == top_goal_total]
    top_assist_players = players[players["assists"] == top_assist_total]
    top_points_players = players[players["points"] == top_points_total]
    top_game_winners = players[
        players["game_winning_goals"] == top_game_winner_total
    ]

    highest_combined_total = games["combined_score"].max()
    highest_combined_games = games[
        games["combined_score"] == highest_combined_total
    ]

    largest_win_margin = wins["margin"].max()
    largest_wins = wins[wins["margin"] == largest_win_margin]

    close_games = games[games["margin"].abs() <= 2]

    print("\nPHASE A GROUND TRUTH")
    print("-" * 45)

    print(f"Season record: {len(wins)}-{len(losses)}")
    print(f"Average Syracuse score: {games['syracuse_score'].mean():.2f}")
    print(f"Average opponent score: {games['opponent_score'].mean():.2f}")
    print(f"Average scoring margin: {games['margin'].mean():.2f}")
    print(f"Average margin of victory: {wins['margin'].mean():.2f}")
    print(f"Games decided by two goals or fewer: {len(close_games)}")

    print("\nTop goal scorer")
    for _, player in top_goal_scorers.iterrows():
        print(f"- {player['player_name']}: {player['goals']} goals")

    print("\nTop assist provider")
    for _, player in top_assist_players.iterrows():
        print(f"- {player['player_name']}: {player['assists']} assists")

    print("\nTop points scorer")
    for _, player in top_points_players.iterrows():
        print(f"- {player['player_name']}: {player['points']} points")

    print("\nMost game-winning goals")
    for _, player in top_game_winners.iterrows():
        print(
            f"- {player['player_name']}: "
            f"{player['game_winning_goals']} game-winning goals"
        )

    print("\nHighest combined-score game")
    for _, game in highest_combined_games.iterrows():
        print(
            f"- {game['date'].date()} vs. {game['opponent']}: "
            f"{game['syracuse_score']}-{game['opponent_score']} "
            f"({game['combined_score']} total goals)"
        )

    print("\nLargest victory")
    for _, game in largest_wins.iterrows():
        print(
            f"- {game['date'].date()} vs. {game['opponent']}: "
            f"{game['syracuse_score']}-{game['opponent_score']} "
            f"(margin: {game['margin']})"
        )
def print_phase_a_stress_test(games, players, team_stats, period_stats):
    """Calculate the harder factual questions used in the stress test."""
    print("\nPHASE A STRESS-TEST GROUND TRUTH")
    print("-" * 45)

    # Percentage of wins decided by two goals or fewer
    wins = games[games["result"] == "W"]
    close_wins = wins[wins["margin"].abs() <= 2]
    close_win_percentage = len(close_wins) / len(wins) * 100

    print(
        f"Close wins: {len(close_wins)} of {len(wins)} "
        f"({close_win_percentage:.2f}%)"
    )

    # Best shooting percentage with a minimum of 20 shots
    eligible_shooters = players[players["shots"] >= 20].copy()
    eligible_shooters["shooting_percentage"] = (
        eligible_shooters["goals"] / eligible_shooters["shots"] * 100
    )

    highest_shooting_percentage = (
        eligible_shooters["shooting_percentage"].max()
    )

    best_shooters = eligible_shooters[
        eligible_shooters["shooting_percentage"]
        == highest_shooting_percentage
    ]

    print("\nHighest shooting percentage among players with 20+ shots")
    for _, player in best_shooters.iterrows():
        print(
            f"- {player['player_name']}: "
            f"{player['goals']}/{player['shots']} "
            f"({player['shooting_percentage']:.2f}%)"
        )

    # Compare the first and final 10 games
    games_by_date = games.sort_values("date")
    first_ten = games_by_date.head(10)
    final_ten = games_by_date.tail(10)

    first_ten_allowed = first_ten["opponent_score"].mean()
    final_ten_allowed = final_ten["opponent_score"].mean()
    change_in_goals_allowed = final_ten_allowed - first_ten_allowed

    print("\nAverage goals allowed")
    print(f"- First 10 games: {first_ten_allowed:.2f}")
    print(f"- Final 10 games: {final_ten_allowed:.2f}")
    print(f"- Change: {change_in_goals_allowed:+.2f}")

    # Fourth-period goal differential
    fourth_period = period_stats[
        period_stats["period"] == "4th"
    ].iloc[0]

    fourth_period_differential = (
        fourth_period["syracuse_goals"]
        - fourth_period["opponent_goals"]
    )

    print("\nFourth-period goal differential")
    print(
        f"- {fourth_period['syracuse_goals']} - "
        f"{fourth_period['opponent_goals']} = "
        f"{fourth_period_differential:+}"
    )

    # Share of goals scored by the three leading goal scorers
    top_three = players.nlargest(3, "goals")
    top_three_goals = top_three["goals"].sum()

    team_lookup = team_stats.set_index("metric")
    team_goals = int(team_lookup.loc["goals", "syracuse"])

    top_three_share = top_three_goals / team_goals * 100

    print("\nTop three goal scorers")
    for _, player in top_three.iterrows():
        print(f"- {player['player_name']}: {player['goals']} goals")

    print(
        f"Top-three share: {top_three_goals}/{team_goals} "
        f"({top_three_share:.2f}%)"
    )

def main():
    games, players, team_stats, period_stats = load_data()

    validate_data(games, players, team_stats, period_stats)

    games = prepare_game_metrics(games)

    print_phase_a_ground_truth(games, players)

    print_phase_a_stress_test(
        games,
        players,
        team_stats,
        period_stats,
    )
if __name__ == "__main__":
    main()