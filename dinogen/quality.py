"""Conservative FASTA integrity checks; not assembly completeness estimates."""
from dataclasses import asdict, dataclass
from pathlib import Path
from Bio import SeqIO

DNA_IUPAC=set("ACGTRYSWKMBDHVN-")
CANONICAL=set("ACGT")

@dataclass(frozen=True)
class FastaQualityReport:
    path:str
    records:int
    total_bases:int
    ambiguous_bases:int
    ambiguous_fraction:float
    duplicate_ids:tuple[str,...]
    invalid_symbols:tuple[str,...]
    empty_records:tuple[str,...]
    passed:bool
    limitations:tuple[str,...]=(
        "FASTA integrity does not establish assembly completeness.",
        "Missing sequence is not evidence of biological gene absence.",
        "Contamination requires independent evidence and is not inferred here.",
    )
    def to_dict(self)->dict:
        return asdict(self)

def check_fasta(path:str|Path)->FastaQualityReport:
    path=Path(path); seen=set(); duplicates=set(); invalid=set(); empty=[]
    records=total=ambiguous=0
    for record in SeqIO.parse(str(path),"fasta"):
        records+=1
        if record.id in seen: duplicates.add(record.id)
        seen.add(record.id); seq=str(record.seq).upper()
        if not seq: empty.append(record.id)
        total+=len(seq); ambiguous+=sum(b not in CANONICAL for b in seq)
        invalid.update(b for b in seq if b not in DNA_IUPAC)
    fraction=ambiguous/total if total else 0.0
    passed=records>0 and not duplicates and not invalid and not empty
    return FastaQualityReport(str(path),records,total,ambiguous,fraction,
        tuple(sorted(duplicates)),tuple(sorted(invalid)),tuple(empty),passed)
