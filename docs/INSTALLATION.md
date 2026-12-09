# Installation

Requirements: Python 3.12+, NCBI Datasets CLI, OrthoFinder 3.2+, MAFFT, and IQ-TREE 2. Create a virtual environment and install:

```bash
python -m venv .venv
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
python -m pip install -e ".[dev]"
pytest
```

MAFFT and IQ-TREE are external executables, not pip dependencies. Verify with
`mafft --version` and `iqtree2 --version`. SQLite requires no separate server.

For the five-species comparative workflow, install NCBI Datasets CLI and OrthoFinder 3.2+ separately. OrthoFinder's `primary_transcript` helper must be available on PATH. OrthoFinder's default dependencies include DIAMOND, FAMSA, FastTree, and MCL; use its recommended installation method so compatible versions are installed. On Windows, run OrthoFinder through WSL2. See the [official OrthoFinder installation guide](https://orthofinder.org/).
