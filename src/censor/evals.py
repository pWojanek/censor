from collections.abc import Callable

from censor.find import Found


def matches(gold: Found, pred: Found) -> bool:
    if gold.kind != pred.kind:
        return False
    return gold.start < pred.end and pred.start < gold.end
    

def counts(gold: list[Found], pred: list[Found]) -> tuple[int, int, int, int]:

    hit_preds = sum(1 for p in pred if any(matches(g, p) for g in gold))
    covered_golds = sum(1 for g in gold if any(matches(g, p) for p in pred))

    return (hit_preds, len(pred), covered_golds, len(gold))


def evaluate(gold: list[Found], pred: list[Found]) -> tuple[float, float]:
    """Zwraca (precision, recall)."""
    
    hit_preds, n_pred, covered_golds, n_gold = counts(gold, pred)

    recall = covered_golds/n_gold if gold else 1.0
    precision = hit_preds/n_pred if pred else 1.0

    return (precision, recall)


def evaluate_dataset(examples: list[tuple[str, list[Found]]], finder: Callable[[str], list[Found]]) -> tuple[float, float]:
    hit_preds, n_pred, covered_golds, n_gold = 0, 0, 0, 0
    for text, gold in examples:
        pred = finder(text)
        hp, np, c, ng = counts(gold, pred)
        hit_preds += hp
        n_pred += np
        covered_golds += c
        n_gold += ng

    recall = covered_golds/n_gold if n_gold != 0 else 1.0
    precision = hit_preds/n_pred if n_pred != 0 else 1.0

    return (precision, recall)

