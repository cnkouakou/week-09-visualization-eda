"""Week 9: small EDA helpers (matplotlib / seaborn / pandas).

Fill in each function body. Do not change the function names or signatures.
Run the self-checks with:  python -m pytest
"""

import matplotlib

matplotlib.use("Agg")  # headless: charts are saved to files, not shown

import pandas as pd


def summarize(df):
    """Return a first-look summary of ``df`` as a dict with keys:

    - "n_rows": number of rows (int)
    - "n_cols": number of columns (int)
    - "missing_by_column": dict mapping every column name to its
      number of missing values (int)
    - "numeric_columns": list of the columns with a numeric dtype,
      in the order they appear in ``df``
    """
    raise NotImplementedError("TODO: implement summarize")


def strong_correlations(df, threshold=0.7):
    """Return the strongest correlations between numeric columns.

    Consider only numeric columns. For every pair of columns
    (col_a, col_b) with col_a < col_b (alphabetical order), compute the
    Pearson correlation r. Keep the pairs where |r| >= ``threshold``.

    Return a list of (col_a, col_b, r) tuples sorted by |r| descending.
    """
    raise NotImplementedError("TODO: implement strong_correlations")


def save_charts(df, outdir):
    """Save starter EDA charts for ``df`` into ``outdir`` and return paths.

    Create ``outdir`` if it does not exist. Save at least:
    - a histogram PNG of the first numeric column, and
    - a correlation heatmap PNG of the numeric columns.

    Return the list of file paths written (as strings).
    """
    raise NotImplementedError("TODO: implement save_charts")
