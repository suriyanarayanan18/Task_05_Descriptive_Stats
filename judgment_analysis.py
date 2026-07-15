from pathlib import Path

import pandas as pd


DATA_DIR = Path(__file__).parent / "data"


def load_data():
    """Load the tables needed for the judgment analysis."""
    games = pd.read_csv(DATA_DIR / "games.csv", parse_dates=["date"])
    players = pd.read_csv(DATA_DIR / "players.csv")
    period_stats = pd.read_csv(DATA_DIR / "period_stats.csv")

    return games, players, period_stats


def prepare_games(games):
    """Add the scoring margin used to compare wins and losses."""
    games = games.copy()
    games["margin"] = (
        games["syracuse_score"] - games["opponent_score"]
    )

    return games


def analyze_offense_and_defense(games, period_stats):
    """Compare the offensive and defensive patterns in wins and losses."""
    wins = games[games["result"] == "W"]
    losses = games[games["result"] == "L"]

    win_scoring_average = wins["syracuse_score"].mean()
    loss_scoring_average = losses["syracuse_score"].mean()

    win_goals_allowed = wins["opponent_score"].mean()
    loss_goals_allowed = losses["opponent_score"].mean()

    offensive_gap = win_scoring_average - loss_scoring_average
    defensive_gap = loss_goals_allowed - win_goals_allowed

    closest_losses = (
        losses.assign(loss_margin=losses["margin"].abs())
        .sort_values(["loss_margin", "date"])
        .head(2)
    )

    fourth_period = period_stats[
        period_stats["period"] == "4th"
    ].iloc[0]

    fourth_period_differential = (
        fourth_period["syracuse_goals"]
        - fourth_period["opponent_goals"]
    )

    print("TEAM DIRECTION ANALYSIS")
    print("-" * 45)

    print(f"Average goals scored in wins: {win_scoring_average:.2f}")
    print(f"Average goals scored in losses: {loss_scoring_average:.2f}")
    print(f"Offensive performance gap: {offensive_gap:.2f}")

    print()
    print(f"Average goals allowed in wins: {win_goals_allowed:.2f}")
    print(f"Average goals allowed in losses: {loss_goals_allowed:.2f}")
    print(f"Defensive performance gap: {defensive_gap:.2f}")

    print("\nTwo closest losses")
    total_additional_goals = 0
    total_goals_prevented = 0

    for _, game in closest_losses.iterrows():
        change_needed = int(game["loss_margin"] + 1)

        total_additional_goals += change_needed
        total_goals_prevented += change_needed

        print(
            f"- {game['date'].date()} vs. {game['opponent']}: "
            f"{game['syracuse_score']}-{game['opponent_score']}; "
            f"{change_needed} additional goals or "
            f"{change_needed} fewer goals allowed would create a win"
        )

    print(
        f"\nTotal change needed across the two closest losses: "
        f"{total_additional_goals} additional goals or "
        f"{total_goals_prevented} goals prevented"
    )

    print(
        f"Fourth-quarter goal differential: "
        f"{fourth_period['syracuse_goals']} - "
        f"{fourth_period['opponent_goals']} = "
        f"{fourth_period_differential}"
    )

    print("\nInterpretation")
    print(
        "The two closest losses do not separate offense from defense, "
        "because the required scoring and prevention changes are equal."
    )

    if defensive_gap > offensive_gap:
        print(
            "Across all losses, the change in goals allowed was larger "
            "than the change in goals scored. This supports investigating "
            "defense and late-game execution, but it does not prove causation."
        )
    else:
        print(
            "Across all losses, the change in scoring was larger than the "
            "change in goals allowed. This supports investigating offense, "
            "but it does not prove causation."
        )


def analyze_game_changer(players):
    """Identify a player using a transparent two-stage rule."""
    eligible = players[players["games_played"] >= 15].copy()

    eligible["points_per_game"] = (
        eligible["points"] / eligible["games_played"]
    )

    top_candidates = eligible.nlargest(3, "points_per_game").copy()

    recommendation = top_candidates.sort_values(
        ["game_winning_goals", "points_per_game"],
        ascending=[False, False],
    ).iloc[0]

    print("\nGAME-CHANGER ANALYSIS")
    print("-" * 45)

    print("Eligibility rule: at least 15 games played")
    print(
        "Selection rule: identify the top three players in points per "
        "game, then select the player with the most game-winning goals."
    )

    print("\nTop three candidates")
    for _, player in top_candidates.iterrows():
        print(
            f"- {player['player_name']}: "
            f"{player['points_per_game']:.2f} points per game, "
            f"{player['game_winning_goals']} game-winning goals"
        )

    print("\nRecommended game-changer candidate")
    print(
        f"- {recommendation['player_name']}: "
        f"{recommendation['points_per_game']:.2f} points per game and "
        f"{recommendation['game_winning_goals']} game-winning goals"
    )

    print(
        "\nThis rule does not claim that the selected player is objectively "
        "the team's best player. It combines sustained production with a "
        "measure of contribution to decisive outcomes."
    )


def main():
    games, players, period_stats = load_data()

    games = prepare_games(games)

    analyze_offense_and_defense(games, period_stats)
    analyze_game_changer(players)


if __name__ == "__main__":
    main()