import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from readiness import band, report, score

FULL = {k: [5, 5] for k in
        ("leadership", "data", "people", "process", "governance")}


def test_full_marks():
    per_dim, overall, missing = score(FULL)
    assert overall == 100 and missing == []
    assert band(overall) == "Ready to scale"


def test_missing_dimension_gives_no_overall():
    answers = dict(FULL)
    del answers["data"]
    _, overall, missing = score(answers)
    assert overall is None and missing == ["data"]
    assert "No overall score" in report("Acme", answers)


def test_out_of_range_rejected():
    try:
        score({"leadership": [9]})
    except ValueError:
        return
    raise AssertionError("expected ValueError")


def test_weak_dimension_gets_next_step():
    answers = {k: [2] for k in FULL}
    text = report("Acme", answers)
    assert "40/100" in text and "Next step:" in text
