"""OrthoFinder orchestration with explicit proteome and isoform checks."""
from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

from Bio import SeqIO

from dinogen.downloader import sha256_file

PROTEIN_ALPHABET = set("ABCDEFGHIKLMNPQRSTVWXYZ*UOJ")


class OrthologyError(RuntimeError):
    """Raised when orthology inputs or external tools are invalid."""


def validate_proteome_directory(directory: str | Path, *, min_species: int = 2) -> tuple[Path, ...]:
    """Validate one non-empty protein FASTA per species; reject duplicate IDs and invalid symbols."""
    directory = Path(directory)
    if not directory.is_dir():
        raise OrthologyError(f"Proteome directory does not exist: {directory}")
    files = sorted(
        path for path in directory.iterdir()
        if path.is_file() and path.suffix.lower() in {".fa", ".faa", ".fasta", ".fas"}
    )
    if len(files) < min_species:
        raise OrthologyError(f"Expected at least {min_species} species FASTA files; found {len(files)}.")
    for path in files:
        seen: set[str] = set()
        count = 0
        invalid: set[str] = set()
        for record in SeqIO.parse(str(path), "fasta"):
            count += 1
            if record.id in seen:
                raise OrthologyError(f"Duplicate protein ID {record.id!r} in {path.name}.")
            seen.add(record.id)
            sequence = str(record.seq).upper()
            invalid.update(set(sequence) - PROTEIN_ALPHABET)
            if not sequence:
                raise OrthologyError(f"Empty protein sequence in {path.name}: {record.id}.")
        if count == 0:
            raise OrthologyError(f"No protein records found in {path.name}.")
        if invalid:
            raise OrthologyError(f"Invalid amino-acid symbols in {path.name}: {''.join(sorted(invalid))}.")
    return tuple(files)


def prepare_primary_transcripts(
    proteome_directory: str | Path,
    *,
    executable: str = "primary_transcript",
) -> Path:
    """Use OrthoFinder's helper to retain the longest protein isoform per gene."""
    proteome_directory = Path(proteome_directory)
    validate_proteome_directory(proteome_directory)
    output = proteome_directory / "primary_transcripts"
    if output.exists():
        raise OrthologyError(f"Primary-transcript output already exists; inspect or remove it before rerunning: {output}")
    command = shutil.which(executable)
    if command is None:
        raise OrthologyError(
            "primary_transcript utility not found. Install OrthoFinder 3.2+ and ensure it is on PATH."
        )
    result = subprocess.run(
        [command, str(proteome_directory)],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode:
        raise OrthologyError(f"primary_transcript failed ({result.returncode}): {result.stderr.strip()}")
    validate_proteome_directory(output)
    return output


def run_orthofinder(
    proteome_directory: str | Path,
    output_directory: str | Path,
    *,
    threads: int = 4,
    analysis_threads: int = 2,
    prepare_isoforms: bool = True,
    executable: str = "orthofinder",
) -> Path:
    """Run OrthoFinder using DIAMOND, FAMSA MSAs, and FastTree gene trees.

    IQ-TREE is deliberately not selected for every orthogroup: that is a costly
    follow-up analysis for a curated subset, not the initial all-proteome pass.
    """
    if threads < 1 or analysis_threads < 1:
        raise ValueError("threads and analysis_threads must both be >= 1.")
    source = Path(proteome_directory)
    validate_proteome_directory(source)
    input_directory = prepare_primary_transcripts(source) if prepare_isoforms else source
    executable_path = shutil.which(executable)
    if executable_path is None:
        raise OrthologyError("OrthoFinder executable not found on PATH.")
    output = Path(output_directory)
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.exists() and any(output.iterdir()):
        raise OrthologyError(f"Output directory must be empty: {output}")
    command = [
        executable_path, "-f", str(input_directory),
        "-S", "diamond", "-M", "msa", "-A", "famsa", "-T", "fasttree",
        "-t", str(threads), "-a", str(analysis_threads), "-o", str(output),
    ]
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    output.mkdir(parents=True, exist_ok=True)
    metadata = {
        "tool": "OrthoFinder",
        "command": command,
        "input_directory": str(input_directory.resolve()),
        "input_files": [
            {"name": path.name, "sha256": sha256_file(path)}
            for path in validate_proteome_directory(input_directory)
        ],
        "sequence_search": "DIAMOND",
        "gene_tree_method": "MSA",
        "alignment": "FAMSA",
        "gene_tree_inference": "FastTree",
        "exit_code": result.returncode,
        "stderr": result.stderr[-4000:],
    }
    (output / "dinogen_orthofinder_run.json").write_text(
        json.dumps(metadata, indent=2) + "\\n", encoding="utf-8"
    )
    if result.returncode:
        raise OrthologyError(f"OrthoFinder failed ({result.returncode}): {result.stderr.strip()}")
    return output
