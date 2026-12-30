import pytest

from censor.evals import counts, evaluate_dataset, matches
from censor.find import Found


#matches
def test_matches_correct_strict() -> None:
    assert matches(Found("PESEL", 0, 11, "44051401359"), Found("PESEL", 3, 9, "44051401359"))

def test_matches_incorrect_kind_nokind() -> None:
    assert not matches(Found("PHONE", 0, 11, "44051401359"), Found("PESEL", 3, 9, "44051401359"))

def test_matches_pred_ends_before_or_at_gold_start_le_or() -> None:
    assert not matches(Found("PESEL", 6, 11, "44051401359"), Found("PESEL", 3, 6, "44051401359"))

def test_matches_pred_starts_after_or_at_gold_ends_le_or() -> None:
    assert not matches(Found("PESEL", 0, 5, "44051401359"), Found("PESEL", 5, 8, "44051401359"))

def test_matches_pred_contains_gold_contain() -> None:
    assert matches(Found("PESEL", 0, 11, "44051401359"), Found("PESEL", 3, 15, "44051401359"))

#counts
def test_counts_both_empty() -> None:
    assert counts([], []) == (0, 0, 0, 0)

def test_counts_both_filled_tpreuse() -> None:
    gold = [Found("PESEL", 0, 11, "44051401359")]
    pred = [Found("PESEL", 0, 6, "44051401359"), Found("PESEL", 2, 7, "44051401359")]
    assert counts(gold, pred) == (2, 2, 1, 1)

#evaluate_dataset

def test_evaluate_dataset_avg_and_lastonly() -> None:

    examples = [
        ("t1", [Found("PESEL", 0, 11, "44051401359")]),
        ("t2", [Found('PHONE', 0, 9, '600123456')]),
        ("t3", [Found('IBAN', 0, 28, 'PL61109010140000071219812874')]),
    ]
    preds = {
        "t1": [],
        "t2": [Found("PESEL", 0, 11, "44051401359")],
        "t3": [Found('IBAN', 0, 28, 'PL61109010140000071219812874'), Found('PHONE', 0, 9, '600123456'), Found("PESEL", 0, 11, "44051401359")]
    }

    result = evaluate_dataset(examples, lambda text: preds[text])

    assert result == pytest.approx((1 / 4, 1 / 3))
    
def test_evaluate_dataset_emptyzero() -> None:
    precision, recall = evaluate_dataset([], lambda text: [])
    assert (precision, recall) == (1.0, 1.0)
