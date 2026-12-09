"""Safe, explicit NCBI Datasets downloads and genomic FASTA extraction."""
from __future__ import annotations

import hashlib
import re
import shutil
import subprocess
import zipfile
from pathlib import Path, PurePosixPath

_ACCESSION = re.compile(r"^GC[AF]_\d{9}(?:\.\d+)?$")
_FASTA_SUFFIXES = (".fna", ".fna.gz")


class DownloadError(RuntimeError):
    """Raised when NCBI download or archive validation fails."""


def validate_assembly_accession(accession: str) -> str:
    """Accept only explicit RefSeq/GenBank assembly accessions."""
    if not isinstance(accession, str) or not _ACCESSION.fullmatch(accession):
        raise ValueError("Expected an NCBI assembly accession such as GCF_000001405.40.")
    return accession


def sha256_file(path: str | Path) -> str:
    """Return a streaming SHA-256 checksum for a file."""
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download_ncbi_assembly(
    accession: str,
    destination: str | Path,
    include: tuple[str, ...] = ("genome", "protein", "gff3"),
) -> Path:
    """Download one explicitly supplied assembly accession using NCBI Datasets CLI."""
    validate_assembly_accession(accession)
    executable = shutil.which("datasets")
    if executable is None:
        raise DownloadError("NCBI Datasets CLI is not installed or not on PATH.")
    allowed = {"genome", "protein", "cds", "gff3", "gtf", "rna", "seq-report"}
    if not include or any(item not in allowed for item in include):
        raise ValueError(f"include must contain one or more of: {', '.join(sorted(allowed))}")
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    result = subprocess.run(
        [executable, "download", "genome", "accession", accession,
         "--include", ",".join(include), "--filename", str(destination)],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode:
        raise DownloadError(f"NCBI Datasets failed ({result.returncode}): {result.stderr.strip()}")
    if not destination.is_file() or destination.stat().st_size == 0:
        raise DownloadError("NCBI Datasets returned success but the expected archive is missing or empty.")
    if not zipfile.is_zipfile(destination):
        raise DownloadError("Downloaded file is not a valid ZIP archive.")
    return destination


def extract_genomic_fastas(archive: str | Path, destination: str | Path) -> tuple[Path, ...]:
    """Extract only genomic .fna files from a Datasets ZIP, rejecting unsafe paths.

    Annotation FASTA files (.faa/.ffn/.frn) are intentionally not selected.
    Files are written under destination using their archive-relative path.
    """
    archive, destination = Path(archive), Path(destination)
    if not zipfile.is_zipfile(archive):
        raise DownloadError("Input is not a valid NCBI Datasets ZIP archive.")
    extracted: list[Path] = []
    destination.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive) as bundle:
        candidates = [
            info for info in bundle.infolist()
            if not info.is_dir()
            and info.filename.startswith("ncbi_dataset/data/")
            and info.filename.lower().endswith(_FASTA_SUFFIXES)
        ]
        if not candidates:
            raise DownloadError("Archive contains no genomic .fna/.fna.gz files in ncbi_dataset/data/.")
        for info in candidates:
            relative = PurePosixPath(info.filename)
            if relative.is_absolute() or ".." in relative.parts or not relative.parts or "\\\\" in info.filename:
                raise DownloadError(f"Unsafe archive path: {info.filename}")
            target = destination.joinpath(*relative.parts[2:])
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists():
                raise DownloadError(f"Duplicate archive path would overwrite an extracted file: {info.filename}")
            with bundle.open(info) as source, target.open("xb") as output:
                shutil.copyfileobj(source, output)
            if target.stat().st_size == 0:
                target.unlink()
                raise DownloadError(f"Extracted genomic FASTA is empty: {info.filename}")
            extracted.append(target)
    return tuple(extracted)


def extract_protein_fastas(archive: str | Path, destination: str | Path) -> tuple[Path, ...]:
    """Extract NCBI protein FASTA (.faa) files for downstream orthology tools."""
    archive, destination = Path(archive), Path(destination)
    if not zipfile.is_zipfile(archive):
        raise DownloadError("Input is not a valid NCBI Datasets ZIP archive.")
    extracted: list[Path] = []
    destination.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive) as bundle:
        candidates = [
            info for info in bundle.infolist()
            if not info.is_dir()
            and info.filename.startswith("ncbi_dataset/data/")
            and info.filename.lower().endswith(".faa")
        ]
        if not candidates:
            raise DownloadError("Archive contains no protein .faa files in ncbi_dataset/data/.")
        for info in candidates:
            relative = PurePosixPath(info.filename)
            if relative.is_absolute() or ".." in relative.parts or "\\\\" in info.filename:
                raise DownloadError(f"Unsafe archive path: {info.filename}")
            target = destination.joinpath(*relative.parts[2:])
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists():
                raise DownloadError(f"Duplicate archive path would overwrite an extracted file: {info.filename}")
            with bundle.open(info) as source, target.open("xb") as output:
                shutil.copyfileobj(source, output)
            if target.stat().st_size == 0:
                target.unlink()
                raise DownloadError(f"Extracted protein FASTA is empty: {info.filename}")
            extracted.append(target)
    return tuple(extracted)
