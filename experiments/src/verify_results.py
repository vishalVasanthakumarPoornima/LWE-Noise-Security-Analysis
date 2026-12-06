"""Validate stored results and optionally compare a clean notebook rerun."""
import argparse
import json
from pathlib import Path

import nbformat
import numpy as np
import pandas as pd


def verify(root):
    data = root / "results"
    env = json.loads((data / "environment.json").read_text())
    notebook = nbformat.read(root / "LWE_Noise_Research_Final.ipynb", as_version=4)
    nbformat.validate(notebook)
    code = [cell for cell in notebook.cells if cell.cell_type == "code"]
    assert [cell.execution_count for cell in code] == list(range(1, len(code) + 1))
    assert not any(out.output_type == "error" for cell in code for out in cell.outputs)
    raw = pd.read_csv(data / "recovery_trials.csv")
    keys = ["noise", "m", "method", "budget"]
    assert not raw.duplicated(["trial", *keys]).any()
    assert (raw.success <= raw.included).all()
    assert (raw.candidate_sample_evals == raw.budget * raw.m).all()
    grouped = raw.groupby(keys).success.agg(["size", "sum"]).sort_index()
    assert grouped["size"].eq(env["trials"]).all()
    summary = pd.read_csv(data / "recovery_summary.csv").set_index(keys).sort_index()
    np.testing.assert_array_equal(summary.recovered, grouped["sum"])
    np.testing.assert_allclose(summary.rate, grouped["sum"] / grouped["size"])
    assert (summary.wilson_low <= summary.rate + 1e-12).all()
    assert (summary.rate <= summary.wilson_high + 1e-12).all()
    matched = pd.read_csv(data / "matched_variance.csv")
    np.testing.assert_allclose(
        matched.difference_CBD_minus_spike,
        (matched.cbd_only - matched.spike_only) / matched.trials,
    )
    print(f"Verified {len(code)} code cells, {len(raw):,} outcomes, {len(summary)} conditions.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rerun", type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    verify(root)
    if args.rerun:
        verify(args.rerun)
        for source in sorted((root / "results").glob("*.csv")):
            result = pd.read_csv(source)
            repeated = pd.read_csv(args.rerun / "results" / source.name)
            stable_columns = [name for name in result.columns
                              if not name.endswith("ms") and name != "milliseconds"]
            pd.testing.assert_frame_equal(result[stable_columns], repeated[stable_columns])
        print("All seeded CSV columns reproduce exactly. Timing columns were excluded.")


if __name__ == "__main__":
    main()
