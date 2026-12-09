import pytest
from dinogen.ancestral import parse_iqtree_state

def test_low_posterior_remains_uncertain(tmp_path):
 p=tmp_path/"a.state"
 p.write_text("Site\tNode\tState\tp_A\tp_C\tp_G\tp_T\n1\tN1\tA\t.70\t.10\t.10\t.10\n2\tN1\tC\t.01\t.96\t.02\t.01\n")
 sites=parse_iqtree_state(p)
 assert sites[0].uncertain and not sites[1].uncertain
 assert sites[1].posterior==pytest.approx(.96)

def test_threshold_validation(tmp_path):
 with pytest.raises(ValueError): parse_iqtree_state(tmp_path/"x",confidence_threshold=1.5)
