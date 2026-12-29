from censor.find import Found


def matches(gold: Found, pred: Found) -> bool:
    if gold.kind != pred.kind:
        return False
    return gold.start < pred.end and pred.start < gold.end
    

def evaluate(gold: list[Found], pred: list[Found]) -> tuple[float, float]:
    """Zwraca (precision, recall)."""


    recall = sum(1 for g in gold if any(matches(g, p) for p in pred))/len(gold) if gold else 1.0
    precision = sum(1 for p in pred if any(matches(g, p) for g in gold))/len(pred) if pred else 1.0

    return (precision, recall)
