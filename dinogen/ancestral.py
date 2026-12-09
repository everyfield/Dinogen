"""Parser for IQ-TREE 2 ancestral-state (.state) posterior output."""
from dataclasses import dataclass
from pathlib import Path
import csv

@dataclass(frozen=True)
class AncestralSite:
    site:int
    node:str
    state:str
    posterior:float
    probabilities:dict[str,float]
    uncertain:bool

def parse_iqtree_state(path:str|Path,*,confidence_threshold:float=0.95)->list[AncestralSite]:
    if not 0<=confidence_threshold<=1: raise ValueError("confidence_threshold must be between 0 and 1")
    result=[]
    with Path(path).open(encoding="utf-8",newline="") as handle:
        reader=csv.DictReader(handle,delimiter="\t")
        if not reader.fieldnames or not {"Site","Node","State"}.issubset(reader.fieldnames):
            raise ValueError("Unexpected IQ-TREE .state header")
        cols=[c for c in reader.fieldnames if c.startswith("p_")]
        if not cols: raise ValueError("No posterior probability columns (p_*) found")
        for row in reader:
            probs={c[2:]:float(row[c]) for c in cols}; posterior=max(probs.values(),default=0.0)
            state=row["State"]
            result.append(AncestralSite(int(row["Site"]),row["Node"],state,posterior,probs,
                posterior<confidence_threshold or state in {"-","N","?"}))
    return result
