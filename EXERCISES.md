# Week 9: Visualization and EDA — Mini-project 1

Charts are how you find out what a dataset is trying to tell you. This week: explore first, conclude second.

## What to write where

Write the reusable helpers in `eda.py`. The charts themselves and your write-up live in your EDA notebook (the deliverable).

- `summarize(df)` — the first look: shape, missing values, numeric columns
- `strong_correlations(df, threshold=0.7)` — which numeric columns move together
- `save_charts(df, outdir)` — save a histogram and a correlation heatmap as PNG files

## The tasks

1. **Five charts answering five questions (sales dataset).** Using the cleaned sales data from Week 8, write down five questions first (for example: "Which products bring in the most revenue?", "How does revenue change month to month?", "Are price and quantity related?"). Then make one chart per question — matplotlib or seaborn — each with a title and labelled axes, and one sentence under each chart stating what it shows.
2. **Correlation heatmap (public dataset).** Pick a public dataset with several numeric columns (Titanic or housing work well). Use `strong_correlations` to find the strongest pairs, then draw a correlation heatmap and comment on the two or three strongest relationships — and whether they actually make sense.
3. **Detect and discuss outliers.** On the same dataset, find values that look extreme (a box plot per numeric column helps). For at least two outliers or outlier groups, discuss: is it a data error, or a real but unusual case? What would you do about it, and why?

## Deliverable — Mini-project 1

A full EDA notebook on a dataset **you** choose: load it, run the EDA checklist (shape, types, missing data, distributions, outliers, relationships), include at least five charts, and end with a short written summary of your three most important findings. Be ready to present it in 5 minutes. Reuse the helpers in `eda.py` where they fit.

## Run the self-check tests

```bash
pip install -r requirements.txt
python -m pytest
```

All tests should pass before you submit. The tests use small in-memory DataFrames with known correlations, so you can check `strong_correlations` by hand.

## Submission

Push your repository to GitHub, check the Actions tab shows a green run, and paste your repository link as your submission in Google Classroom.
