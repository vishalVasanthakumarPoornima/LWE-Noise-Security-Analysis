---
title: "Impact of Random Noise on the Security of Learning with Errors (LWE) in Post-Quantum Cryptography (PQC)"
author:
- Vishal Vasanthakumar Poornima
- Thomas Tu Tran
date: "CS 262 — Randomized Algorithms and Applications, San José State University"
---

## Abstract

We investigate how error magnitude, distribution shape, and sample count influence exact secret recovery in a simplified Learning With Errors model. In 400 paired randomized trials, we sample seven error laws at modulus 11 and enumerate the 729 possible six-coordinate ternary secrets. We compare maximum likelihood with centered squared-residual scoring. At four samples, maximum likelihood recovered 19.25% of centered-binomial secrets and 72.00% of spike secrets even though the two error laws had variance 1. The spike advantage was 52.75 percentage points (pointwise paired 95% bootstrap interval 47.00 to 58.75). A short calculation predicts how the narrower support reduces the number of feasible wrong candidates. Across the tested sample counts, more observations improved or preserved recovery for both scorers. Separate timing runs quantify the cost of our dense enumeration and its growth with dimension. The results concern recovery in the toy model and cannot supply security estimates for ML-KEM or FrodoKEM.

## 1. Introduction and problem definition

A sufficiently capable fault-tolerant quantum computer could run Shor's polynomial-time algorithms for factoring and discrete logarithms [1]. That threatens RSA and elliptic-curve public-key systems, whose security relies on the classical difficulty of those problems. Post-quantum cryptography seeks schemes designed to operate on classical hardware and resist known classical and quantum attacks. LWE is a major candidate foundation [2], [3]. It replaces exact linear relations with noisy modular observations.

Noise can frustrate recovery in two ways. Larger offsets can make wrong guesses look plausible, and the pattern of which offsets occur can change the evidence each observation carries. The submitted proposal asks how error distributions and magnitudes affect recovery in controlled simulations, and how recovery and time relate to practical post-quantum cryptography. We ask four questions. How does recovery change across a centered-binomial magnitude sweep? Can two equal-variance laws produce different recovery behavior? How much does recovery change when the solver receives more rows? What does this particular search procedure cost as we change the budget or dimension?

## 2. Background and related work

A lattice is the set of integer combinations of linearly independent basis vectors. For some lattices, a basis can be easy to describe while finding short vectors or a close lattice point is computationally difficult. Regev [2] gives a parameter-dependent quantum reduction from specific worst-case approximate lattice problems to solving average-case LWE with a prescribed error regime. Gaussian measure and smoothing in lattice reductions [4] and the survey by Peikert [3] explain why distributional and parameter hypotheses matter. Boudgoust et al. [6] prove hardness results for selected short distributions in Module-LWE under explicit conditions. These results do not imply that noise laws with the same variance can be substituted for one another.

Concrete hardness is a separate question. Albrecht, Player, and Scott [5] compare attacks such as lattice-based decoding, dual distinguishers, and BKW-style sample combining. Such algorithms can trade running time, memory, sample consumption and success probability. This project contributes a paired finite-model comparison and a support-based explanation for its matched-variance result. It adopts well-established scoring rules and uses concrete-attack literature to bound the interpretation.

## 3. Mathematical foundations

Each public row $a_i$ gives an observation

$$b_i = \langle a_i,s\rangle + e_i \pmod q.$$

The rows share a hidden vector $s$ and have independent errors. For prime $q$ and noiseless full column rank, modular Gaussian elimination recovers $s$. With errors, two guesses may both explain an observation. For example, with $a=3$, $b=4$ and $q=11$, guesses $s=1$ and $s=0$ imply errors 1 and 4. The law determines their likelihoods. Search-LWE asks for $s$. Decision-LWE asks whether responses obey the noisy shared-secret model or are independently uniform [2], [3]. We evaluate the search task.

The integer noise PMF induces the modular mass $p_q(r)=\sum_{k\equiv r\;(\mathrm{mod}\;q)}p(k)$. With our modulus 11 and support within $[-4,4]$, map each residue to its unique centered representative in $[-5,5]$. There are no collisions between simulated error values. The implementation sums masses when collisions do occur. For CBD($\eta$), the difference of independent $\mathrm{Binomial}(\eta,1/2)$ variables has mass $\binom{2\eta}{\eta+k}/4^\eta$ and variance $\eta/2$. A full discrete Gaussian weights every integer by a Gaussian-shaped density evaluated at that integer. A rounded Gaussian instead integrates a continuous density over each rounding bin. We normalize weights proportional to $\exp(-k^2/2)$ on $[-4,4]\cap\mathbb Z$, so the resulting law is a truncated discrete Gaussian-like law.

For candidate $t$, let $r_i(t)=b_i-\langle a_i,t\rangle\pmod q$. Maximum likelihood (ML) maximizes $\sum_i\log p_q(r_i(t))$ and excludes zero-probability residuals. Under the uniform secret prior, this is the maximum a posteriori (MAP) rule and minimizes exact-recovery error under the model. Squared-residual scoring minimizes $\sum_i\operatorname{center}(r_i(t))^2$. It ranks feasible candidates as the Gaussian-like likelihood does but can admit residuals outside the true support. For spike noise, for example, a residual of 1 wins against 2 by squared distance, while 1 is impossible.

Variance measures spread. Shannon entropy measures the expected information of an error draw. It does not quantify generator quality or computational attack cost. With $m$ rows, $H(B\mid A,S)=mH(E\bmod q)$ and $H(B\mid A)\le m\log_2 q$. The information about the secret is therefore at most $\min(n\log_2 3,m[\log_2q-H(E\bmod q)])$. This bound and the posterior below describe observation ambiguity. Neither prescribes an efficient solver.

## 4. Solution strategy and experimental methodology

We fix $q=11$, $n=6$, independent uniform public rows and a uniform prior on $\{-1,0,1\}^6$. Each of 400 independent trial blocks draws a matrix with ten rows and a secret. Each error law uses an independent error stream on this shared instance. We score both methods at prefixes of 4, 6, 8, and 10 rows. We also restrict candidate selection to nested prefixes of an independent uniform candidate permutation. Budgets are 10, 30, 100, 300, and 729. We record exact equality with the hidden secret and treat an abstention as a failure. This yields 112,000 outcomes in 280 conditions. The trial block is the independent observational unit. Repeated rows, laws, methods and budgets within a block share information.

| Law | Variance | Entropy (bits) |
| --- | --- | --- |
| Zero noise | 0 | 0.000 |
| CBD η=1 | 0.5 | 1.500 |
| CBD η=2 | 1 | 2.031 |
| CBD η=4 | 2 | 2.544 |
| Gaussian-like | 0.99993 | 2.047 |
| Uniform | 2 | 2.322 |
| Spike | 1 | 1.061 |

Table 1. Error laws. Variance and entropy come from the discrete PMFs. The spike experiment assigns 3/4 to zero and 1/8 to each of ±2. Uniform draws from the five integers between −2 and 2. The Gaussian-like law is approximately, rather than exactly, variance 1.

We report Wilson 95% intervals for individual rates. For CBD(2) versus spike we compute within-trial success differences and use 3,000 resamples of complete trial pairs for pointwise percentile bootstrap intervals. Extreme near-ceiling rates can give discrete or degenerate bootstrap distributions. Inference is exploratory, with no family-wise error correction across sample counts or methods.

## 5. Implementation and timing

The notebook enumerates the ternary candidates once and computes modular predictions with NumPy. For the accuracy experiment it precomputes predictions and cumulative score arrays and selects only from the requested budget prefix. Scores within absolute tolerance $10^{-12}$ of the best score share a tie, resolved by the smallest candidate index. Exact posterior diagnostics normalize shifted log-likelihoods for numerical stability. Assertions test mass normalization, modular collisions, candidate uniqueness, noiseless recovery, ties, abstention, score equivalence and seeded reproducibility. The master seed is 20261201. Seeds, versions, counts and CSV schemas accompany the notebook. A fresh rerun in a separate working directory reproduced the non-timing columns across all exported CSVs.

Timing uses a monotonic high-resolution clock around one full scoring and selection call. It includes matrix prediction, modular residuals, scoring and selection. It excludes setup, generating candidates, noise draws and reporting. The noise timing run uses 40 trials per combination. The separate scaling run warms both methods at each dimension and uses 24 calls per method at $n=4,6,8$, with CBD(2) and $m=2n$. These times characterize the vectorized implementation and local machine.

## 6. Experimental results

### Noise magnitude and sample count

| Law | m = 4 | m = 6 | m = 8 | m = 10 |
| --- | --- | --- | --- | --- |
| Zero noise | 97.75 / 97.75 | 100.00 / 100.00 | 100.00 / 100.00 | 100.00 / 100.00 |
| CBD η=1 | 47.00 / 47.00 | 94.25 / 93.50 | 100.00 / 100.00 | 100.00 / 100.00 |
| CBD η=2 | 19.25 / 19.25 | 60.00 / 60.25 | 89.00 / 88.50 | 98.75 / 98.25 |
| CBD η=4 | 8.00 / 8.00 | 24.00 / 23.75 | 50.00 / 49.25 | 70.00 / 69.00 |
| Gaussian-like | 21.75 / 21.75 | 57.75 / 57.75 | 87.25 / 87.25 | 95.75 / 95.75 |
| Uniform | 3.00 / 1.50 | 16.25 / 14.50 | 56.50 / 46.00 | 86.75 / 74.00 |
| Spike | 72.00 / 31.50 | 97.75 / 61.00 | 99.75 / 84.00 | 100.00 / 95.50 |

Table 2. Full-search exact-secret recovery, in percent. Each cell is ML / squared residuals, from 400 shared trial blocks. The remaining budgets and all Wilson intervals are available in the results CSVs.

At four samples, increasing CBD variance from 0.5 to 2 lowered ML recovery from 47.00% to 8.00%. At ten samples, the widest CBD law reached 70.00%. Across the full-search results, recovery increased or stayed level as more rows became available. Under zero noise, recovery at four samples was 97.75% because a limited set of rows can give the same responses for multiple ternary candidates. At six it reached 400 of 400 successes. A finite run of 400 successes still has statistical uncertainty.

![Figure 1. Full-search recovery versus available samples. Bars are pointwise Wilson 95% intervals.](../experiments/figures/recovery_comparison.png){width=100%}

### Matched variance

| Samples | Rule | Difference | 95% interval | Spike only / CBD only |
| --- | --- | --- | --- | --- |
| 4 | ML | +52.75 | [+47.00, +58.75] | 231 / 20 |
| 4 | Squared | +12.25 | [+6.25, +18.25] | 103 / 54 |
| 6 | ML | +37.75 | [+32.99, +42.75] | 156 / 5 |
| 6 | Squared | +0.75 | [-5.75, +7.50] | 91 / 88 |
| 8 | ML | +10.75 | [+7.75, +14.00] | 44 / 1 |
| 8 | Squared | -4.50 | [-9.00, -0.00] | 32 / 50 |
| 10 | ML | +1.25 | [+0.25, +2.50] | 5 / 0 |
| 10 | Squared | -2.75 | [-5.00, -0.50] | 6 / 17 |

Table 3. Matched-variance differences in percentage points, calculated as spike minus CBD(2). Intervals resample paired trial blocks. The last column counts trials on which precisely one law yielded successful recovery.

At four samples the spike advantage was much larger under ML than under squared residuals. For ML, 231 trials recovered only the spike secret and 20 recovered only the CBD secret. The ML advantage shrank at larger sample counts as the rates approached the ceiling. At eight samples, the squared-residual point estimate favored CBD, with a pointwise interval touching zero. The metric's handling of impossible residuals explains why its performance can differ substantially from likelihood scoring.

### Candidate budgets and elapsed time

A uniform random subset of $k$ distinct guesses contains the true secret with probability $k/729$. Since successful recovery requires inclusion, this probability upper-bounds population recovery. For instance, at budget 300 the inclusion ceiling is 41.15%. Empirical inclusion itself fluctuates across the 400 trials. The prefix experiment measures success under an uninformative search order. The experiment calculates full scores before selecting a candidate, so its subset curves cannot measure runtime savings.

At eight samples, median timings across noise laws ranged from 57.8–60.0 μs for ML and 71.5–73.5 μs for squared residuals. Both score a fixed number of residual entries at a given $m,n$. The dimension benchmark increased the number of candidate-sample pairs from 648 to 104,976 and ML median time from 0.025 to 0.785 ms. Here both $n$ and $m$ grow. The dense predictor uses $O(mn3^n)$ arithmetic, and candidates plus residuals occupy $O((n+m)3^n)$ entries.

![Figure 2. Median wall-clock time for full search. The 24 trials per method and dimension use CBD(2) and m = 2n.](../experiments/figures/dimension_scaling.png){width=87%}

## 7. Discussion

For a fixed wrong candidate $t$, $d=s-t$ is nonzero modulo the prime 11. At least one coordinate of $d$ is invertible, so the dot product of a uniform row with $d$ is uniform. Conditioned on the actual errors, adding each error to that dot product preserves uniformity, and rows are independent. If the noise law permits $h$ residues, the chance that this wrong candidate survives $m$ rows is $(h/q)^m$. Summing over the wrong candidates gives

$$\mathbb E[\text{false feasible candidates}]=(3^n-1)(h/q)^m.$$

There is no assumption of independence among wrong candidates. A union bound also gives an upper bound on the probability that any false feasible candidate survives, capped at 1. At four samples the expression predicts 31.08 false feasible candidates for CBD(2) and 4.03 for spike. The observed averages were 30.91 and 4.00. This gives a mechanism for the spike advantage despite equal variance. The relative mass of feasible residuals matters too. At four samples, posterior maximum probabilities averaged 19.81% for CBD(2) and 70.39% for spike. The uniform law illustrates a separate point. At four samples, it had the same five-point support as CBD(2) and similar mean feasible count, but lower ML recovery. Its feasible candidates all share equal likelihood.

Sample availability and computational hardness involve different questions. True MAP success over the population cannot decrease when given more observations, since the observer can discard extra rows. Exact search can still fail under ambiguous data, and a solver that does less work can succeed on many easy observations. Fixed enumeration cost therefore says little about how error changes the cost of a noise-aware search. A validated concrete estimator would need a suitable model and cost assumptions for the specific parameter regime [5].

## 8. Relevance to ML-KEM and FrodoKEM

ML-KEM uses Module-LWE, with vectors and matrices of polynomials over a quotient ring, and parameter-specific centered-binomial sampling with $\eta$ equal to 2 or 3 [7]. FrodoKEM uses unstructured matrix LWE and finite, parameter-specific error sampling tables [8], building on prior work on Frodo key exchange [9]. The experiment reproduces neither scheme's parameter regime, sample structure, nor error and secret generation. It illustrates why a designer must specify the whole distribution. Production choices also balance security analysis, efficient sampling and acceptable decapsulation failure. The measured differences do not rank the two schemes.

## 9. Limitations and future work

The prime modulus is tiny, the secret has six ternary coordinates in the main experiment, and the data generator supplies independent uniform rows. The results depend on this prior, the chosen sample counts and the exact-PMF access granted to ML. Near-ceiling comparisons have limited discriminatory power. Independent error draws across laws leave residual Monte Carlo variability even when the public matrix is paired. Clock readings depend on hardware and implementation. The dimension experiment also changes the sample count and therefore cannot isolate the contribution of $n$ to wall-clock time.

A useful extension varies $q$, $n$ and $m$ independently, adds further equal-variance laws and measures how scoring responds to an incorrect PMF. A subsequent cost study could validate a non-exhaustive solver in an appropriate regime and report its work, memory use and probability of recovery. Published practical-LWE cost models provide context here [5]. No such estimated costs enter the experiments.

## 10. Conclusion

In this controlled toy LWE model, recovery fell as the tested CBD magnitude increased at fixed sample count and improved as more rows became available. Equal variance left a large difference between spike and CBD(2) under an exact-likelihood scorer. The support calculation and observed feasible counts explain an important part of that difference. The study quantifies recovery and work for a specific enumerable model and helps explain why a practical scheme specifies its full error law.

## AI assistance acknowledgment

OpenAI Codex assisted with auditing and revising the existing notebook, executing and validating experiments, checking sources, deriving and explaining results, and drafting and formatting the report and presentation.

## References

[1] P. W. Shor, “Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer,” *SIAM Journal on Computing*, 26(5), 1484–1509, 1997. [DOI](https://doi.org/10.1137/S0097539795293172)

[2] O. Regev, “On Lattices, Learning with Errors, Random Linear Codes, and Cryptography,” *Journal of the ACM*, 56(6), Art. 34, 2009. [DOI](https://doi.org/10.1145/1568318.1568324), [author version on arXiv](https://arxiv.org/abs/2401.03703)

[3] C. Peikert, “A Decade of Lattice Cryptography,” *Foundations and Trends in Theoretical Computer Science*, 10(4), 283–424, 2016. [DOI](https://doi.org/10.1561/0400000074), [author PDF](https://web.eecs.umich.edu/~cpeikert/pubs/lattice-survey.pdf)

[4] D. Micciancio and O. Regev, “Worst-Case to Average-Case Reductions Based on Gaussian Measure,” *SIAM Journal on Computing*, 37(1), 267–302, 2007. [Author record](https://cseweb.ucsd.edu/~daniele/papers/Gaussian.html), [DOI](https://doi.org/10.1137/S0097539705447360)

[5] M. R. Albrecht, R. Player, and S. Scott, “On the Concrete Hardness of Learning with Errors,” *Journal of Mathematical Cryptology*, 9(3), 169–203, 2015. [DOI](https://doi.org/10.1515/jmc-2015-0016), [ePrint](https://eprint.iacr.org/2015/046)

[6] K. Boudgoust, C. Jeudy, A. Roux-Langlois, and W. Wen, “On the Hardness of Module Learning with Errors with Short Distributions,” *Journal of Cryptology*, 36(1), Art. 1, 2023 (online 2022). [DOI](https://doi.org/10.1007/s00145-022-09441-3), [ePrint](https://eprint.iacr.org/2022/472)

[7] National Institute of Standards and Technology, *Module-Lattice-Based Key-Encapsulation Mechanism Standard*, FIPS 203, 2024. [Standard](https://doi.org/10.6028/NIST.FIPS.203)

[8] E. Alkim, J. W. Bos, L. Ducas, P. Longa, I. Mironov, M. Naehrig, V. Nikolaenko, C. Peikert, A. Raghunathan, and D. Stebila, *FrodoKEM: Learning With Errors Key Encapsulation*, June 4, 2021. [Specification](https://frodokem.org/files/FrodoKEM-specification-20210604.pdf)

[9] J. W. Bos, C. Costello, L. Ducas, I. Mironov, M. Naehrig, V. Nikolaenko, A. Raghunathan, and D. Stebila, “Frodo: Take off the Ring! Practical, Quantum-Secure Key Exchange from LWE,” in *ACM CCS*, 1006–1018, 2016. [DOI](https://doi.org/10.1145/2976749.2978425)
