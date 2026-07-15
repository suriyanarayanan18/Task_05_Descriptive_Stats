from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "visualizations"


def load_data():
    """Load the game-level and period-level tables."""
    games = pd.read_csv(
        DATA_DIR / "games.csv",
        parse_dates=["date"],
    )

    period_stats = pd.read_csv(
        DATA_DIR / "period_stats.csv",
    )

    return games, period_stats


def create_game_margin_chart(games):
    """Show Syracuse's scoring margin for each game."""
    games = games.sort_values("date").copy()

    games["scoring_margin"] = (
        games["syracuse_score"]
        - games["opponent_score"]
    )

    labels = [
        f"{date.strftime('%b %d')}\n{opponent}"
        for date, opponent in zip(
            games["date"],
            games["opponent"],
        )
    ]

    plt.figure(figsize=(14, 7))

    bars = plt.bar(
        labels,
        games["scoring_margin"],
    )

    plt.axhline(
        y=0,
        linewidth=1,
    )

    plt.title(
        "Syracuse Scoring Margin by Game"
    )
    plt.xlabel("Game")
    plt.ylabel("Scoring margin")

    plt.xticks(
        rotation=45,
        ha="right",
    )

    for bar, margin in zip(
        bars,
        games["scoring_margin"],
    ):
        if margin >= 0:
            label_position = margin + 0.3
            vertical_alignment = "bottom"
        else:
            label_position = margin - 0.3
            vertical_alignment = "top"

        plt.text(
            bar.get_x() + bar.get_width() / 2,
            label_position,
            f"{margin:+}",
            ha="center",
            va=vertical_alignment,
            fontsize=8,
        )

    plt.tight_layout()

    output_path = (
        OUTPUT_DIR
        / "verified_game_scoring_margins.png"
    )

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()

    print(f"Saved: {output_path}")


def create_period_goal_chart(period_stats):
    """Compare Syracuse and opponent goals by period."""
    period_order = [
        "1st",
        "2nd",
        "3rd",
        "4th",
        "Overtime",
    ]

    period_stats = period_stats.copy()

    period_stats["period"] = pd.Categorical(
        period_stats["period"],
        categories=period_order,
        ordered=True,
    )

    period_stats = period_stats.sort_values(
        "period"
    )

    positions = np.arange(
        len(period_stats)
    )

    bar_width = 0.35

    plt.figure(figsize=(10, 6))

    plt.bar(
        positions - bar_width / 2,
        period_stats["syracuse_goals"],
        width=bar_width,
        label="Syracuse",
    )

    plt.bar(
        positions + bar_width / 2,
        period_stats["opponent_goals"],
        width=bar_width,
        label="Opponents",
    )

    plt.title(
        "Goals by Period: Syracuse vs. Opponents"
    )
    plt.xlabel("Period")
    plt.ylabel("Goals")

    plt.xticks(
        positions,
        period_stats["period"],
    )

    plt.legend()
    plt.tight_layout()

    output_path = (
        OUTPUT_DIR
        / "verified_goals_by_period.png"
    )

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()

    print(f"Saved: {output_path}")


def main():
    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    games, period_stats = load_data()

    create_game_margin_chart(games)
    create_period_goal_chart(period_stats)


if __name__ == "__main__":
    main()