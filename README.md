# Task 05: Descriptive Statistics and Large Language Models

## Project Overview

This project evaluates how reliably large language models can analyze a small real-world dataset.

I used the 2026 Syracuse University Women’s Lacrosse cumulative statistics and first calculated a verified answer key using Python. I then compared those results with answers produced by different ChatGPT models.

The project is divided into two phases:

- **Phase A:** factual questions with answers that could be checked directly against Python-generated ground truth
- **Phase B:** judgment-based questions involving coaching priorities, metric definitions, prompt engineering, and external context

The main research question was:

> How accurately can a large language model answer factual and judgment-based questions about a sports dataset, and how do data format, model choice, outside information, and prompt design affect the quality of its answers?

## Dataset

The project uses the 2026 Syracuse University Women’s Lacrosse cumulative statistics published by Syracuse University Athletics.

[View the official statistics source](https://cuse.com/sports/womens-lacrosse/stats/2026)

The source PDF and locally prepared CSV files are not included in this repository.

To reproduce the analysis:

1. Download the cumulative statistics PDF from the official source.
2. Save it as `cume.pdf`.
3. Create a local folder named `data`.
4. Place the PDF and the working CSV files inside that folder.

The local structure should be:

```text
data/
├── cume.pdf
├── games.csv
├── players.csv
├── team_stats.csv
└── period_stats.csv
```

The working files represent:

- `games.csv` — one row per game
- `players.csv` — one row per individual player
- `team_stats.csv` — Syracuse and opponent season totals
- `period_stats.csv` — goals and shots by period

These files are excluded from GitHub through `.gitignore`.

## Reproducing the Ground Truth

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the factual analysis and data validation:

```bash
python ground_truth.py
```

This script validates the working tables against the published season totals and calculates the Phase A answer key.

Run the judgment-oriented analysis:

```bash
python judgment_analysis.py
```

This script compares offense and defense in wins and losses, examines the closest losses, calculates the fourth-quarter differential, and applies the game-changer selection rule.

Generate the independently verified charts:

```bash
python visualizations.py
```

## Phase A: Factual Questions

Phase A tested whether the models could answer questions involving:

- Games played and final record
- Player goals and assists
- Average margin of victory
- Highest combined score
- Close-game filtering
- Tied maximum values
- Shooting-percentage eligibility
- First-half versus second-half comparisons
- Period-level scoring
- Scoring concentration among leading players

The initial questions were tested using both the original PDF and structured CSV files. A second stress test required multi-step calculations and eligibility rules.

The models tested included:

- GPT-5.3 Instant
- GPT-5.5 Instant
- GPT-5.6 Sol Thinking High

[View the complete Phase A prompt and response log](phase_a_prompt_response_log.md)

### Phase A Finding

All tested models produced correct numerical answers for the selected factual questions.

The PDF and CSV conditions produced the same accuracy. The CSV responses were somewhat easier to audit because the file structure and filtering logic were more explicit, but the compact one-page PDF was also interpreted correctly.

The main differences between models appeared in explanation style rather than factual accuracy. The thinking model provided more detail and interpretation, but greater detail also created more opportunities to make claims beyond what the dataset directly established.

## Phase B: Judgment and Prompt Engineering

Phase B examined the following coaching question:

> If Syracuse wanted to turn two losses into wins next season, should the team prioritize offense, defense, or late-game execution, and which player should be developed as a potential game changer?

Because the question did not have one built-in answer, I defined measurable decision rules before evaluating the model responses.

The analysis considered:

- Average goals scored in wins and losses
- Average goals allowed in wins and losses
- The two closest losses
- Fourth-quarter goal differential
- Points per game
- Minimum games played
- Game-winning goals

Three conditions were tested:

1. A broad advisory prompt using only the PDF
2. The same advisory question using the PDF and web research
3. A refined PDF-only prompt with explicit calculation and player-selection rules

[View the complete Phase B prompt and response log](phase_b_prompt_response_log.md)

### Phase B Finding

All three conditions recommended prioritizing **late-game execution** and selected **Caroline Trinkaus** as the potential game changer.

The PDF-only response identified the fourth-quarter scoring reversal and declining late-game shot production as the strongest season-level pattern.

The web-assisted response did not change the recommendation. Official game recaps added context showing that several losses were still competitive during the fourth quarter, which increased confidence in the late-game diagnosis.

The refined prompt produced the most reproducible response because it required specific calculations and defined the player-selection rule in advance. However, the model still introduced some of its own logic when connecting the calculated metrics to the final recommendation.

## Visualizations

Two visualizations were first created independently using Pandas, NumPy, and Matplotlib. The same CSV files were then provided to an LLM, which was asked to reproduce the charts and explain its process.

### Independently Generated

- [Verified game scoring margins](visualizations/verified_game_scoring_margins.png)
- [Verified goals by period](visualizations/verified_goals_by_period.png)

### LLM Generated

- [LLM game scoring margins](visualizations/llm_game_scoring_margins.png)
- [LLM goals by period](visualizations/llm_goals_by_period.png)

[View the visualization comparison](visualization_comparison.md)

The LLM-generated charts matched the independently produced charts on all substantive values. The main differences were presentation choices such as gridlines, labels, and axis descriptions.

## Reflection

The experiment showed that an LLM can be useful for small-scale analytical work when the dataset is compact, the task is clearly defined, and the results can be independently verified.

The models were reliable for retrieval, filtering, arithmetic, and visualization in this experiment. Judgment-oriented answers required more careful review because a numerically correct response could still make an interpretation that was stronger than the available evidence.

Prompt engineering improved reproducibility by defining the calculations, eligibility rules, and meaning of qualitative terms such as “game changer.” Web research was useful when it relied on credible primary sources and was clearly separated from the statistics in the PDF.

For real analytical work, I would use an LLM to explore data, compare possible interpretations, assist with code, and improve presentation. I would still verify the calculations, review the assumptions, and independently evaluate recommendations that extend beyond descriptive evidence.

## Project Files

- [`ground_truth.py`](ground_truth.py) — validates the data and calculates the Phase A ground truth
- [`judgment_analysis.py`](judgment_analysis.py) — calculates the Phase B decision metrics
- [`visualizations.py`](visualizations.py) — creates the independently verified charts
- [`phase_a_prompt_response_log.md`](phase_a_prompt_response_log.md) — factual questions, model responses, and evaluations
- [`phase_b_prompt_response_log.md`](phase_b_prompt_response_log.md) — judgment questions, web comparison, and prompt-engineering results
- [`visualization_comparison.md`](visualization_comparison.md) — comparison of verified and LLM-generated charts
- [`requirements.txt`](requirements.txt) — required Python packages