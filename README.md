# LWE Noise Security Analysis

**Vishal Vasanthakumar Poornima and Thomas Tu Tran**  
CS 262 Randomized Algorithms, San José State University

How do error magnitude, distribution shape and the number of samples affect recovery of a hidden Learning With Errors secret? We simulate a fixed six-coordinate ternary prior and modulus 11. Each of 400 paired trial blocks reuses the public matrix and secret across seven independent error laws. Full search scores all 729 candidates with maximum likelihood (ML) and centered squared residuals.

## Main finding

At four LWE samples, **maximum-likelihood recovery was 72.00% with spike noise and 19.25% with centered binomial noise (CBD, η = 2)**. Both laws had variance 1. Across 400 paired trials, the spike advantage was **52.75 percentage points** (pointwise paired 95% bootstrap CI: **47.00–58.75 points**). The spike law permits fewer residuals, so a scorer that knows the exact noise law can rule out more wrong guesses. [Matched-variance results](experiments/results/matched_variance.csv)

Within the tested CBD family, increasing η lowered recovery at fixed sample count. More samples improved or preserved the measured full-search rates.

![Exact recovery vs. public equations for each rule; Wilson 95% intervals.](experiments/figures/recovery_comparison.png)

![Paired differences between spike and CBD η=2; pointwise paired 95% intervals.](experiments/figures/matched_variance.png)

## Reproduce

Use Python 3.12 or 3.13. In a checkout of this repository:

```sh
cd experiments
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=300 LWE_Noise_Research_Final.ipynb
python src/verify_results.py
python src/plot_comparisons.py
```

Or open the final notebook in Colab and choose **Run all**. For exact comparisons, use the recorded numerical dependency versions. To retain the archived timings and notebook output, run in a separate checkout. Machine-specific timing values will change.

## Repository contents

- [Executed notebook](experiments/LWE_Noise_Research_Final.ipynb)
- [Dataset guide, parameters, and reproducibility details](experiments/README.md)
- [Results and provenance](experiments/results/)
- [Plots](experiments/figures/) and [verification and plotting scripts](experiments/src/)
- [Research report](docs/Research_Report.md), [theory](docs/Theoretical_Analysis.md), [literature review](docs/Literature_Review.md), and [source inventory](docs/Research_References.md)
- [Citation metadata](CITATION.cff)

## Scope and attribution

The results are specific to modulus 11, six-coordinate ternary secrets, and the tested scoring rules. Maximum likelihood assumes the exact error distribution is known. At fixed dimension, exhaustive search scores the same number of candidates under every noise law. With a uniformly random subset of size k, recovery also requires that the true secret be included, which happens with probability k/729. The measurements describe recovery in this synthetic setting and do not estimate practical attack costs or security levels for ML-KEM or FrodoKEM.

This is a graduate academic research project. OpenAI Codex assisted with notebook development, experimental validation, analysis, and documentation.

## License

Vishal Vasanthakumar Poornima and Thomas Tu Tran license the project's original code, notebook, documentation, figures, and synthetic results under the [MIT License](LICENSE) to the extent they hold the rights to do so. Third-party works, including cited papers and linked resources, retain their own terms.
