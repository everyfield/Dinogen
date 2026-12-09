import pytest
from dinogen.validation import compare_prediction

def test_validation_excludes_uncertain_and_ambiguous_sites():
    metrics=compare_prediction(list("ACNT"),"ACGT",uncertain={1})
    assert metrics.compared_sites==2
    assert metrics.exact_matches==2
    assert metrics.accuracy==1.0
    assert metrics.prediction_coverage==pytest.approx(0.5)
    assert metrics.uncertain_sites==1

def test_validation_rejects_length_mismatch():
    with pytest.raises(ValueError):
        compare_prediction(list("AC"),"A")
