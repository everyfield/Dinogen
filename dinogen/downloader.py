"""Explicit NCBI Datasets CLI integration; never guesses accessions."""
from pathlib import Path
import shutil, subprocess

class DownloadError(RuntimeError): pass

def download_ncbi_assembly(accession:str,destination:str|Path)->Path:
    """Download one explicitly supplied assembly accession using NCBI Datasets CLI."""
    if not accession or not accession.startswith(("GCA_","GCF_")):
        raise ValueError("Provide an explicit NCBI assembly accession (GCA_... or GCF_...).")
    executable=shutil.which("datasets")
    if executable is None: raise DownloadError("NCBI datasets CLI is not installed or not on PATH.")
    destination=Path(destination); destination.parent.mkdir(parents=True,exist_ok=True)
    result=subprocess.run([executable,"download","genome","accession",accession,
                           "--filename",str(destination)],capture_output=True,text=True)
    if result.returncode:
        raise DownloadError(f"NCBI Datasets failed ({result.returncode}): {result.stderr.strip()}")
    if not destination.is_file() or destination.stat().st_size==0:
        raise DownloadError("NCBI Datasets returned success but the expected archive is missing or empty.")
    return destination
