# Installation

Requirements: Python 3.12+, MAFFT, and IQ-TREE 2. Create a virtual environment and install:

```bash
python -m venv .venv
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
python -m pip install -e ".[dev]"
pytest
```

MAFFT and IQ-TREE are external executables, not pip dependencies. Verify with
`mafft --version` and `iqtree2 --version`. SQLite requires no separate server.
