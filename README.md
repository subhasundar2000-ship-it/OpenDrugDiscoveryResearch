# Open Drug Discovery Research

Open-source starter resources for computational chemistry, molecular modelling, and natural-product drug-discovery research.

## Scope

This repository collects transparent, reproducible examples for:
- Molecular docking result organization and visualization
- Molecular dynamics trajectory analysis
- DFT output post-processing
- ADMET and drug-likeness data organization
- Scientific plotting and tabular reporting

## Structure

```text
.
├── README.md
├── requirements.txt
├── data/
│   └── README.md
├── scripts/
│   ├── docking_summary.py
│   └── admet_summary.py
└── docs/
    └── reproducibility.md
```

## Setup

Python 3.10 or later is recommended.

```bash
python -m venv .venv
# Activate the environment, then:
pip install -r requirements.txt
```

## Example usage

```bash
python scripts/docking_summary.py --input data/docking_results.csv --output docking_summary.csv
python scripts/admet_summary.py --input data/admet_results.csv --output admet_summary.csv
```

See each script's help output for accepted columns and options.

## Scientific integrity

Use your own experimental or computational data. Preserve raw files and document software versions, protein and ligand preparation, force fields, simulation settings, and analysis choices. Example outputs must not be represented as experimental evidence. Validate every workflow for the scientific system under study.

## Project status

Initial community resource. Contributions, issue reports, and validated improvements are welcome.

## License

MIT License. See [LICENSE](LICENSE).
