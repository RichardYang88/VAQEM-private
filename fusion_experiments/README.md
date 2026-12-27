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
cd ..

# 4. P2 noise-family diagnostics on the current hardware run (zero quota;
#    reads results/hw_qrann_raw.json + hw_qrann_circuits.json).  Run in order:
python3 p2_diagnostics.py                            # -> revision/p2_diagnostics.json
python3 results/revision/p2_extended.py --fit --rich # -> revision/p2_extended.json
```

## Data index (`results/`)

- `fusion_poc.json` — reference-run headline results, all six configurations,
  per-method RMSE/MAE (per-row MAE included), noise settings and shot budgets.
- `fusion_poc_seed{0..3}/` — four-seed replication of the protocol.
- `scan/` — strength-matched simulator family scan (`ana_*.json`).
- `hw_qrann_raw.json` — current hardware submission (WK_C180_3, 2026-12-15,
  36 circuits, 1024 shots); `hw_qrann.json` analysed; `hw_qrann_circuits.json`
  frozen circuit package; `hw_rep/` five-submission replication (WK_C180_3).
- `hw_depth_scan*.json`, `exp_depth_scan.json`, `depth_scan_*.json` — depth scans.
- `qrann_ref/` — verified QRANN reference model and equivalence checks.
- `revision/` — sensitivity sweeps (calibration size, iteration count);
  `hw_bootstrap.json` (P0 paired count-bootstrap, B=2000, seed 10000);
  `hw_replication.json` (P1); `p2_diagnostics.json` + `p2_extended.json`
  (P2 noise-family membership and extended-family fits, current WK_C180_3 run).
- `*_WKC180_2.json` — archived artifacts of the earlier 2026-10-25 WK_C180_3
  submission (`hw_qrann_raw_WKC180_2.json`, `hw_bootstrap_WKC180_2.json`,
  `p2_diagnostics_WKC180_2.json`, `p2_extended_WKC180_2.json`), kept for
  provenance; the manuscript quotes the current WK_C180_3 run.

## License

Apache License 2.0. See the manuscript Data Availability statement.
