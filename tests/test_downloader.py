from pathlib import Path
import zipfile

import pytest

from dinogen.downloader import (
    DownloadError,
    extract_genomic_fastas,
    extract_protein_fastas,
    sha256_file,
    validate_assembly_accession,
)


@pytest.mark.parametrize("accession", ["GCA_000001405.29", "GCF_000001405.40"])
def test_valid_assembly_accessions(accession):
    assert validate_assembly_accession(accession) == accession


@pytest.mark.parametrize("accession", ["", "GCA_123", "../GCF_000001405.40", "GCF_000001405.40.zip"])
def test_rejects_invalid_accessions(accession):
    with pytest.raises(ValueError):
        validate_assembly_accession(accession)


def test_extracts_only_genomic_fasta_and_hashes(tmp_path):
    archive = tmp_path / "dataset.zip"
    with zipfile.ZipFile(archive, "w") as bundle:
        bundle.writestr("ncbi_dataset/data/GCF_000001405.40/GCF_000001405.40_genomic.fna", ">chr1\nACGT\n")
        bundle.writestr("ncbi_dataset/data/GCF_000001405.40/protein.faa", ">p1\nM\n")
    outputs = extract_genomic_fastas(archive, tmp_path / "out")
    assert len(outputs) == 1
    assert outputs[0].read_text() == ">chr1\nACGT\n"
    assert len(sha256_file(outputs[0])) == 64


def test_rejects_archive_without_genomic_fasta(tmp_path):
    archive = tmp_path / "empty.zip"
    with zipfile.ZipFile(archive, "w") as bundle:
        bundle.writestr("ncbi_dataset/data/annotation.gff", "##gff-version 3\n")
    with pytest.raises(DownloadError):
        extract_genomic_fastas(archive, tmp_path / "out")


def test_rejects_non_zip(tmp_path):
    archive = tmp_path / "bad.zip"
    archive.write_text("not a zip")
    with pytest.raises(DownloadError):
        extract_genomic_fastas(archive, tmp_path / "out")


def test_extracts_protein_fasta_for_orthology(tmp_path):
    archive = tmp_path / "dataset.zip"
    with zipfile.ZipFile(archive, "w") as bundle:
        bundle.writestr("ncbi_dataset/data/GCF_000001405.40/protein.faa", ">XP_1\nMPEPTIDE\n")
        bundle.writestr("ncbi_dataset/data/GCF_000001405.40/genomic.fna", ">chr1\nACGT\n")
    outputs = extract_protein_fastas(archive, tmp_path / "proteins")
    assert len(outputs) == 1
    assert outputs[0].name == "protein.faa"
    assert outputs[0].read_text() == ">XP_1\nMPEPTIDE\n"


def test_download_requests_genome_protein_and_annotation(tmp_path, monkeypatch):
    import subprocess
    import dinogen.downloader as downloader

    captured = {}

    def fake_run(args, **kwargs):
        captured["args"] = args
        archive_path = Path(args[args.index("--filename") + 1])
        with zipfile.ZipFile(archive_path, "w") as bundle:
            bundle.writestr("ncbi_dataset/data/GCF_000001405.40/genomic.fna", ">chr1\\nACGT\\n")
            bundle.writestr("ncbi_dataset/data/GCF_000001405.40/protein.faa", ">p1\\nMPEP\\n")
        return subprocess.CompletedProcess(args, 0, "", "")

    monkeypatch.setattr(downloader.shutil, "which", lambda _: "datasets")
    monkeypatch.setattr(downloader.subprocess, "run", fake_run)
    target = tmp_path / "genome.zip"
    assert downloader.download_ncbi_assembly("GCF_000001405.40", target) == target
    assert captured["args"][captured["args"].index("--include") + 1] == "genome,protein,gff3"


def test_download_rejects_unknown_include_type(tmp_path, monkeypatch):
    import dinogen.downloader as downloader

    monkeypatch.setattr(downloader.shutil, "which", lambda _: "datasets")
    with pytest.raises(ValueError):
        downloader.download_ncbi_assembly("GCF_000001405.40", tmp_path / "x.zip", include=("everything",))
