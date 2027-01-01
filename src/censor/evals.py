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
    """Sumuje liczniki po tekstach i dzieli raz."""
    
    hit_preds, n_pred, covered_golds, n_gold = 0, 0, 0, 0
    for text, gold in examples:
        pred = finder(text)
        h_p, n_p, c, n_g = counts(gold, pred)
        hit_preds += h_p
        n_pred += n_p
        covered_golds += c
        n_gold += n_g

    recall = covered_golds/n_gold if n_gold != 0 else 1.0
    precision = hit_preds/n_pred if n_pred != 0 else 1.0

    return (precision, recall)

def char_counts(gold: list[Found], pred: list[Found]) -> tuple[int, int]:

    total_chars = 0
    covered_chars = 0

    for g in gold:

        covered: set[int] = set()
        total_chars += g.end - g.start
        for p in pred:
            if g.kind == p.kind:
                covered |= set(range(max(g.start, p.start), min(g.end, p.end)))
        covered_chars += len(covered)                

    return (covered_chars, total_chars)

def char_coverage_dataset(examples: list[tuple[str, list[Found]]], finder: Callable[[str], list[Found]]) -> float:
    """Sumuje przykryte i wszystkie znaki etykiet po tekstach i dzieli raz."""
    total_chars, covered_chars = 0, 0

    for text, gold in examples:

        pred = finder(text)

        c_c, t_c = char_counts(gold, pred)

        total_chars += t_c
        covered_chars += c_c

    return covered_chars/total_chars if total_chars != 0 else 1.0

