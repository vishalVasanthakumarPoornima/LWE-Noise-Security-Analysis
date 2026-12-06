# Experiment and dataset

Open `LWE_Noise_Research_Final.ipynb` in Colab and choose **Runtime → Run all**, or run locally with Python 3.12 or 3.13 from this directory.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=300 LWE_Noise_Research_Final.ipynb
python src/verify_results.py
python src/plot_comparisons.py
```

The notebook is self-contained and writes relative to the kernel's working directory. Run on a copy to preserve the archived timing values. To verify against a clean execution, copy the notebook to a separate directory, execute it there, then run `python src/verify_results.py --rerun /path/to/copy` from this directory. Seeded comparisons are exact with the recorded numerical dependencies. Wall-clock timing varies with the computer and its workload.

| CSV files | Unit of observation |
|---|---|
| `recovery_trials.csv`, `recovery_summary.csv` | Trial × noise × sample count × method × budget, and aggregates with Wilson intervals |
| `matched_variance.csv` | Method and sample count at full budget. Signed difference is CBD(2) minus spike. |
| `posterior_trials.csv`, `posterior_summary.csv` | Trial × noise × sample count, and aggregates of exact full-search posterior diagnostics |
| `noise_pmf.csv`, `noise_statistics.csv` | Integer support and modular residues, and per-law analytic moments and entropy |
| `noise_timing_trials.csv`, `noise_timing_summary.csv` | Full-search call and median/p90 runtime by law, method and sample count |
| `scaling_trials.csv`, `scaling_summary.csv` | Full-search call and corresponding summaries by dimension and method |

`results/environment.json` records the seeds, parameter grid and runtime versions. The notebook produces the base figures. The plotting script adds compact confidence plots from the same CSVs. The results are synthetic measurements and contain no external keys or instances.
