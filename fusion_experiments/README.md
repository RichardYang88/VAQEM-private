# Distribution-level quantum error mitigation — fusion proof-of-concept

Code and data accompanying the manuscript *"Distribution-level quantum error
mitigation across variational model families"* (`paper/main_refined.tex`,
REVTeX 4.2 / Physical Review A). The study compares distribution-level
(D-VAQEM) readout mitigation against readout inversion, folded zero-noise
extrapolation (ZNE), task-native maximum likelihood (MLE) and decoder
retraining across three variational model families (AE-QIP, QRANN, VQ-CNNI),
on exact density-matrix simulators and on a superconducting QPU.

## Layout

| Path | Contents |
|------|----------|
| `paper/` | Manuscript source (`main_refined.tex`), `refs.bib`, figures, build PDF. |
| `results/` | Raw and analysed JSON for every experiment (see index below). |
| `tables/` | Auto-generated CSV / LaTeX tables and `validation_caveats.md`. |
| `figures/` | Report-generator output figures (mirrored into `paper/figures/`). |
| `run_fusion_poc.py` | Main fusion protocol runner (three arms, finite-shot). |
| `make_report.py` | Regenerates tables, figures and `report.md` from a results JSON. |
| `task_aeqip.py`, `task_qrann.py`, `task_vqcnni.py` | Per-arm adapters. |
| `fusion_lib.py` | Shared finite-shot / bootstrap / evaluation helpers. |
| `exp_depth_scan.py`, `exp_hw_depth_scan.py` | QRANN depth and hardware-depth scans. |

## Requirements

Python 3 with `qiskit` (2.5.2), `qiskit-aer`, `numpy`, `scipy`, `matplotlib`.
The VQ-CNNI arm loads a frozen decoder checkpoint from the companion D-VAQEM
repository (`task_vqcnni.MODEL_DIR`); the AE-QIP and QRANN adapters likewise
reference their original model code. Set those paths before reproducing the
corresponding arms.

## Reproduction

```bash
# 1. Run the fusion protocol (reference seed); --quick for a fast smoke run.
python3 run_fusion_poc.py --arms aeqip,qrann,vqcnni

# 2. Regenerate tables, figures and report.md from the results JSON.
python3 make_report.py                 # JSON-only figures
python3 make_report.py --with-dm       # also the exact-dm eps-quality figure

# 3. Build the manuscript (apsrev4-2.bst must be on BSTINPUTS).
cd paper
pdflatex main_refined && bibtex main_refined && pdflatex main_refined && pdflatex main_refined
```

## Data index (`results/`)

- `fusion_poc.json` — reference-run headline results, all six configurations,
  per-method RMSE/MAE (per-row MAE included), noise settings and shot budgets.
- `fusion_poc_seed{0..3}/` — four-seed replication of the protocol.
- `scan/` — strength-matched simulator family scan (`ana_*.json`).
- `hw_qrann*.json`, `hw_rep/` — hardware runs, key-map calibration and bootstrap.
- `hw_depth_scan*.json`, `exp_depth_scan.json`, `depth_scan_*.json` — depth scans.
- `qrann_ref/` — verified QRANN reference model and equivalence checks.
- `revision/` — sensitivity sweeps (calibration size, iteration count).

## License

Apache License 2.0. See the manuscript Data Availability statement.
