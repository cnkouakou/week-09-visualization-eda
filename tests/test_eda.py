import os

import numpy as np
import pandas as pd
import pytest

from eda import save_charts, strong_correlations, summarize


def sample_df():
    return pd.DataFrame(
        {
            "name": ["Ana", "Ben", "Cid", "Dee"],
            "age": [30.0, np.nan, 40.0, 35.0],
            "score": [10.0, 20.0, 30.0, 40.0],
        }
    )


# --- summarize ------------------------------------------------------------

def test_summarize_counts():
    result = summarize(sample_df())
    assert result["n_rows"] == 4
    assert result["n_cols"] == 3


def test_summarize_missing_by_column():
    result = summarize(sample_df())
    assert result["missing_by_column"] == {"name": 0, "age": 1, "score": 0}


def test_summarize_numeric_columns_in_order():
    result = summarize(sample_df())
    assert result["numeric_columns"] == ["age", "score"]


def test_summarize_empty_frame():
    result = summarize(pd.DataFrame({"a": pd.Series([], dtype=float)}))
    assert result["n_rows"] == 0
    assert result["missing_by_column"] == {"a": 0}
    assert result["numeric_columns"] == ["a"]


# --- strong_correlations --------------------------------------------------

def correlated_df():
    a = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
    return pd.DataFrame(
        {
            "a": a,
            "b": 2.0 * a,            # perfect positive correlation with a
            "c": -a,                 # perfect negative correlation with a
            "d": [3.0, 1.0, 4.0, 1.0, 5.0],  # weak correlation with a
            "label": list("vwxyz"),  # non-numeric: must be ignored
        }
    )


def test_strong_correlations_finds_perfect_pairs():
    pairs = strong_correlations(correlated_df(), threshold=0.7)
    pair_names = {(x, y) for x, y, _ in pairs}
    assert ("a", "b") in pair_names
    assert ("a", "c") in pair_names
    assert ("b", "c") in pair_names


def test_strong_correlations_values_and_sign():
    pairs = {(x, y): r for x, y, r in strong_correlations(correlated_df())}
    assert pairs[("a", "b")] == pytest.approx(1.0)
    assert pairs[("a", "c")] == pytest.approx(-1.0)


def test_strong_correlations_excludes_weak_and_text():
    pairs = strong_correlations(correlated_df(), threshold=0.7)
    pair_names = {(x, y) for x, y, _ in pairs}
    assert ("a", "d") not in pair_names
    assert all("label" not in pair for pair in pair_names)


def test_strong_correlations_sorted_by_strength():
    pairs = strong_correlations(correlated_df(), threshold=0.0)
    strengths = [abs(r) for _, _, r in pairs]
    assert strengths == sorted(strengths, reverse=True)


def test_strong_correlations_respects_threshold():
    pairs = strong_correlations(correlated_df(), threshold=1.1)
    assert pairs == []


# --- save_charts ----------------------------------------------------------

def test_save_charts_creates_pngs(tmp_path):
    df = pd.DataFrame(
        {
            "x": [1.0, 2.0, 3.0, 4.0, 5.0],
            "y": [2.0, 4.0, 6.0, 8.0, 10.0],
            "label": list("abcde"),
        }
    )
    outdir = tmp_path / "charts"
    paths = save_charts(df, str(outdir))
    assert len(paths) >= 2
    for path in paths:
        assert os.path.isfile(path)
        assert path.endswith(".png")
        assert os.path.getsize(path) > 0


def test_save_charts_creates_missing_directory(tmp_path):
    df = pd.DataFrame({"x": [1.0, 2.0, 3.0], "y": [3.0, 2.0, 1.0]})
    outdir = tmp_path / "new" / "nested"
    paths = save_charts(df, str(outdir))
    assert outdir.is_dir()
    assert len(paths) >= 2
