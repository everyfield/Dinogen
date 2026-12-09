"""Download the pinned DINOGEN reference panel and register file-level provenance."""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
import re
from typing import Any

from dinogen.downloader import (
    DownloadError,
    download_ncbi_assembly,
    extract_genomic_fastas,
    extract_protein_fastas,
    sha256_file,
    validate_assembly_accession,
)
from dinogen.provenance import add_dataset, connect


def _slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", value.lower()).strip("_")


def load_manifest(path: str | Path) -> list[dict[str, Any]]:
    """Load and minimally validate the pinned reference-species manifest."""
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    records = payload.get("records")
    if not isinstance(records, list) or not records:
        raise ValueError("Manifest must contain a non-empty records array.")
    required = {"taxon", "common_name", "provider", "accession", "source_url"}
    for record in records:
        missing = required - record.keys()
        if missing:
            raise ValueError(f"Manifest record is missing fields: {sorted(missing)}")
    for record in records:
        validate_assembly_accession(record["accession"])
    accessions = [record["accession"] for record in records]
    if len(accessions) != len(set(accessions)):
        raise ValueError("Manifest contains duplicate assembly accessions.")
    return records


def download_reference_panel(
    *,
    manifest_path: str | Path = "data/manifest/reference_species.json",
    data_root: str | Path = "data",
    database_path: str | Path = "dinogen.sqlite3",
    taxa: set[str] | None = None,
) -> list[dict[str, Any]]:
    """Download each selected assembly and register extracted FASTA checksums.

    Downloads are intentionally explicit and are never started merely by importing
    this module. Protein FASTA may be absent for a GenBank assembly; that condition
    is recorded and is not silently replaced with a different assembly.
    """
    records = load_manifest(manifest_path)
    if taxa:
        records = [record for record in records if record["taxon"] in taxa]
        found = {record["taxon"] for record in records}
        missing = taxa - found
        if missing:
            raise ValueError(f"Taxa not present in manifest: {sorted(missing)}")

    root = Path(data_root)
    Path(database_path).parent.mkdir(parents=True, exist_ok=True)
    database = connect(database_path)
    results: list[dict[str, Any]] = []
    try:
        for record in records:
            accession = record["accession"]
            slug = _slug(record["common_name"])
            raw_dir = root / "downloads" / slug
            genome_dir = root / "genomes" / slug / "genome"
            protein_dir = root / "genomes" / slug / "protein"
            archive = raw_dir / f"{accession}.zip"
            if archive.exists():
                raise FileExistsError(
                    f"Refusing to overwrite existing archive: {archive}. Inspect it or choose another data root."
                )
            retrieved_at = datetime.now(timezone.utc).isoformat()
            download_ncbi_assembly(accession, archive)
            archive_hash = sha256_file(archive)
            add_dataset(
                database,
                taxon=record["taxon"],
                provider=record["provider"],
                accession=accession,
                assembly_version=accession.rsplit(".", 1)[-1],
                source_url=record["source_url"],
                retrieved_at=retrieved_at,
                sha256=archive_hash,
                local_path=str(archive),
                data_type="ncbi_datasets_archive",
                status="downloaded",
                notes=f"assembly_name={record.get('assembly_name', '')}",
            )

            genomes = extract_genomic_fastas(archive, genome_dir)
            for path in genomes:
                add_dataset(
                    database,
                    taxon=record["taxon"],
                    provider=record["provider"],
                    accession=accession,
                    assembly_version=accession.rsplit(".", 1)[-1],
                    source_url=record["source_url"],
                    retrieved_at=retrieved_at,
                    sha256=sha256_file(path),
                    local_path=str(path),
                    data_type="genomic_fasta",
                    status="downloaded",
                    notes="Extracted from NCBI Datasets archive.",
                )

            protein_status = "available"
            try:
                proteins = extract_protein_fastas(archive, protein_dir)
            except DownloadError as error:
                proteins = ()
                protein_status = "not_provided"
                add_dataset(
                    database,
                    taxon=record["taxon"],
                    provider=record["provider"],
                    accession=accession,
                    assembly_version=accession.rsplit(".", 1)[-1],
                    source_url=record["source_url"],
                    retrieved_at=retrieved_at,
                    data_type="protein_fasta",
                    status="not_provided",
                    notes=str(error),
                )
            else:
                for path in proteins:
                    add_dataset(
                        database,
                        taxon=record["taxon"],
                        provider=record["provider"],
                        accession=accession,
                        assembly_version=accession.rsplit(".", 1)[-1],
                        source_url=record["source_url"],
                        retrieved_at=retrieved_at,
                        sha256=sha256_file(path),
                        local_path=str(path),
                        data_type="protein_fasta",
                        status="downloaded",
                        notes="Extracted from NCBI Datasets archive.",
                    )

            results.append({
                "taxon": record["taxon"],
                "accession": accession,
                "archive": str(archive),
                "archive_sha256": archive_hash,
                "genome_files": [str(path) for path in genomes],
                "protein_files": [str(path) for path in proteins],
                "protein_status": protein_status,
            })
    finally:
        database.close()
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", default="data/manifest/reference_species.json")
    parser.add_argument("--data-root", default="data")
    parser.add_argument("--database", default="dinogen.sqlite3")
    parser.add_argument("--taxon", action="append", dest="taxa", help="Scientific name; repeat to select multiple taxa.")
    args = parser.parse_args()
    results = download_reference_panel(
        manifest_path=args.manifest,
        data_root=args.data_root,
        database_path=args.database,
        taxa=set(args.taxa) if args.taxa else None,
    )
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
