import json
import shutil
import subprocess
from pathlib import Path

import pytest

import dinogen.orthology as orthology
from dinogen.orthology import OrthologyError, run_orthofinder, validate_proteome_directory


def _proteomes(path: Path):
    path.mkdir()
    for name in ("chicken", "ostrich", "emu", "alligator", "crocodile"):
        (path / f"{name}.faa").write_text(f">{name}_gene1\\nMPEPTIDE\\n", encoding="utf-8")
    return path


def test_validates_five_protein_fastas(tmp_path):
    directory = _proteomes(tmp_path / "proteomes")
    assert len(validate_proteome_directory(directory, min_species=5)) == 5


def test_rejects_duplicate_protein_ids(tmp_path):
    directory = tmp_path / "proteomes"
    directory.mkdir()
    (directory / "species_a.faa").write_text(">gene1\\nMPEP\\n>gene1\\nMPEP\\n")
    (directory / "species_b.faa").write_text(">gene2\\nMPEP\\n")
    with pytest.raises(OrthologyError, match="Duplicate protein ID"):
        validate_proteome_directory(directory)


def test_rejects_invalid_protein_symbols(tmp_path):
    directory = tmp_path / "proteomes"
    directory.mkdir()
    (directory / "species_a.faa").write_text(">gene1\\nMP?P\\n")
    (directory / "species_b.faa").write_text(">gene2\\nMPEP\\n")
    with pytest.raises(OrthologyError, match="Invalid amino-acid"):
        validate_proteome_directory(directory)


def test_run_records_exact_command_and_input_checksums(tmp_path, monkeypatch):
    source = _proteomes(tmp_path / "proteomes")
    monkeypatch.setattr(orthology.shutil, "which", lambda _: "/usr/bin/orthofinder")
    captured = {}

    def fake_run(command, **kwargs):
        captured["command"] = command
        return subprocess.CompletedProcess(command, 0, "done", "")

    monkeypatch.setattr(orthology.subprocess, "run", fake_run)
    output = run_orthofinder(
        source,
        tmp_path / "results",
        threads=3,
        analysis_threads=1,
        prepare_isoforms=False,
    )
    metadata = json.loads((output / "dinogen_orthofinder_run.json").read_text())
    assert metadata["exit_code"] == 0
    assert len(metadata["input_files"]) == 5
    assert captured["command"][captured["command"].index("-S") + 1] == "diamond"
    assert captured["command"][captured["command"].index("-A") + 1] == "famsa"
    assert captured["command"][captured["command"].index("-T") + 1] == "fasttree"


def test_prepare_primary_transcripts_uses_official_helper(tmp_path, monkeypatch):
    source = _proteomes(tmp_path / "proteomes")
    monkeypatch.setattr(orthology.shutil, "which", lambda _: "/usr/bin/primary_transcript")

    def fake_run(command, **kwargs):
        output = source / "primary_transcripts"
        output.mkdir()
        for path in source.glob("*.faa"):
            shutil.copy2(path, output / path.name)
        return subprocess.CompletedProcess(command, 0, "done", "")

    monkeypatch.setattr(orthology.subprocess, "run", fake_run)
    prepared = orthology.prepare_primary_transcripts(source)
    assert len(validate_proteome_directory(prepared, min_species=5)) == 5
