# Visualization Comparison

## Purpose

Two visualizations were created independently using Pandas, NumPy, and Matplotlib. The same CSV files were then provided to a large language model, which was asked to reproduce the charts and explain its process.

The purpose was to determine whether the model could correctly calculate, organize, and visualize the same values used in the verified analysis.

## Files

### Independently generated

- `visualizations/verified_game_scoring_margins.png`
- `visualizations/verified_goals_by_period.png`

### LLM generated

- `visualizations/llm_game_scoring_margins.png`
- `visualizations/llm_goals_by_period.png`

## Prompt

> I created two visualizations from the attached Syracuse Women’s Lacrosse data and want to see how you would reproduce them.
>
> The first should be a game-by-game bar chart of Syracuse’s scoring margin, calculated as Syracuse score minus opponent score. Keep the games in chronological order, place the opponent and date on the horizontal axis, and include a zero line so wins and losses are easy to identify.
>
> The second should be a grouped bar chart comparing Syracuse goals and opponent goals in each period, including overtime.
>
> Please create both visualizations from the attached CSV files and save them as:
>
> - llm_game_scoring_margins.png
> - llm_goals_by_period.png
>
> After creating them, briefly explain:
>
> 1. Which tools or Python libraries you used
> 2. How you calculated the values shown in each chart
> 3. Whether you made any assumptions about ordering or formatting
> 4. What each visualization helps reveal about the season
>
> Please use only the attached files and do not use outside information.

## LLM Explanation

The model reported using Python with Pandas to read and organize the data, NumPy to calculate bar positions, and Matplotlib to create and save the visualizations.

For the game chart, it calculated scoring margin as:

`Syracuse score - opponent score`

For the period chart, it used the Syracuse and opponent goal totals contained in `period_stats.csv`.

The model converted the game dates into date values and sorted them chronologically. It explicitly ordered the periods as first, second, third, fourth, and overtime. Positive scoring margins represent Syracuse wins, while negative values represent losses.

The model stated that the game-level chart highlights close games, two 10-goal victories, and the 10-goal loss against North Carolina. The period chart shows that Syracuse outscored its opponents during each of the first three periods but was outscored 55–31 during the fourth period.

## Validation

The LLM-produced visualizations matched the independently generated charts on all substantive values:

- All 20 games were included.
- Games appeared in chronological order.
- California and Virginia Tech were both shown as 10-goal victories.
- The North Carolina postseason loss was shown with a margin of -10.
- Fourth-period totals were correctly shown as 31 Syracuse goals and 55 opponent goals.
- Overtime totals were correctly shown as 1–1.

The overtime row represents the combined total across all overtime periods because the working CSV consolidates them into one category.

## Main Differences

The primary differences were visual rather than analytical.

The LLM charts included more gridlines, more explicit axis descriptions, and value labels on the period-level bars. The independently generated charts used a simpler presentation. Both versions communicated the same statistical patterns and neither contained a numerical error.

## Finding

The model successfully reproduced both visualizations when the chart definitions and calculation rules were clearly stated. It used appropriate tools, preserved the required ordering, and accurately explained the main patterns.

This result is consistent with the factual question experiments: the model was reliable when working with a compact structured dataset and a prompt that clearly defined the expected calculation. The charts were still independently checked because a visually convincing output does not by itself guarantee that the underlying values are correct.