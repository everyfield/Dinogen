"""Metrics for comparing inferred bases with a held-out observed sequence."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ValidationMetrics:
    compared_sites:int
    exact_matches:int
    accuracy:float|None
    prediction_coverage:float
    uncertain_sites:int

def compare_prediction(predicted:list[str],observed:str,*,uncertain:set[int]|None=None)->ValidationMetrics:
    """Compare equal-length sequences; uncertain positions are excluded from exact accuracy."""
    if len(predicted)!=len(observed): raise ValueError("Predicted and observed sequences must have equal length")
    uncertain=uncertain or set()
    if any(i<0 or i>=len(observed) for i in uncertain): raise ValueError("Uncertain index out of range")
    eligible=[i for i,p in enumerate(predicted) if i not in uncertain and p in "ACGT" and observed[i] in "ACGT"]
    matches=sum(predicted[i]==observed[i] for i in eligible)
    denom=sum(1 for b in observed if b in "ACGT")
    coverage=len(eligible)/denom if denom else 0.0
    return ValidationMetrics(len(eligible),matches,matches/len(eligible) if eligible else None,
                             coverage,len(uncertain))
