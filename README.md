# LWE Noise Security Analysis

**Vishal Vasanthakumar Poornima and Thomas Tu Tran**  
San José State University

How do error magnitude, distribution shape and the number of samples affect recovery of a hidden Learning With Errors secret? We simulate a fixed six-coordinate ternary prior and modulus 11. Each of 400 paired trial blocks reuses the public matrix and secret across seven independent error laws. Full search scores all 729 candidates with maximum likelihood (ML) and centered squared residuals.

At four samples, exact ML recovery was 72.00% with spike noise and 19.25% with centered binomial noise at η=2. Both laws have variance 1. The paired gap was 52.75 percentage points (pointwise 95% bootstrap interval 47.00–58.75 points). The spike law permits fewer residuals, which rules out more wrong guesses. Within the CBD family, larger η lowered recovery at fixed sample count. More samples improved or preserved the measured full-search rates.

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

The simulator measures exact recovery and work for small synthetic instances. Its exhaustive scorer examines the same candidate set at fixed dimension, and the uninformative subset experiment is limited by the probability of including the true secret. It does not provide practical attack costs or security levels for ML-KEM or FrodoKEM. OpenAI Codex assisted with the notebook audit, validation, research synthesis and artifact preparation.

Local release candidate. Public distribution and a license require both researchers’ agreement. This course research project has no claim of peer-reviewed publication.
