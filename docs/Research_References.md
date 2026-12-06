# Research source inventory

| No. | Verified bibliography | Source type and role |
|---|---|---|
| 1 | P. W. Shor, “Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer,” *SIAM Journal on Computing*, 26(5), 1484–1509, 1997. [DOI](https://doi.org/10.1137/S0097539795293172) | Peer-reviewed article. Quantum factoring and discrete logarithms motivate the transition from RSA and ECC. |
| 2 | O. Regev, “On Lattices, Learning with Errors, Random Linear Codes, and Cryptography,” *Journal of the ACM*, 56(6), Art. 34, 2009. [DOI](https://doi.org/10.1145/1568318.1568324), [author version on arXiv](https://arxiv.org/abs/2401.03703) | Peer-reviewed journal article. Original conference work appeared at STOC 2005. LWE and the parameter-dependent quantum worst-case reduction. The arXiv posting year is not the journal year. |
| 3 | C. Peikert, “A Decade of Lattice Cryptography,” *Foundations and Trends in Theoretical Computer Science*, 10(4), 283–424, 2016. [DOI](https://doi.org/10.1561/0400000074), [author PDF](https://web.eecs.umich.edu/~cpeikert/pubs/lattice-survey.pdf) | Published survey. Lattice definitions, Gaussian conventions and LWE variants. |
| 4 | D. Micciancio and O. Regev, “Worst-Case to Average-Case Reductions Based on Gaussian Measure,” *SIAM Journal on Computing*, 37(1), 267–302, 2007. [Author record](https://cseweb.ucsd.edu/~daniele/papers/Gaussian.html), [DOI](https://doi.org/10.1137/S0097539705447360) | Peer-reviewed article. Gaussian measure and the role of the smoothing parameter in lattice reductions. |
| 5 | M. R. Albrecht, R. Player, and S. Scott, “On the Concrete Hardness of Learning with Errors,” *Journal of Mathematical Cryptology*, 9(3), 169–203, 2015. [DOI](https://doi.org/10.1515/jmc-2015-0016), [ePrint](https://eprint.iacr.org/2015/046) | Peer-reviewed article and corresponding preprint. Concrete cost depends on algorithm, model, parameters and available samples. |
| 6 | K. Boudgoust, C. Jeudy, A. Roux-Langlois, and W. Wen, “On the Hardness of Module Learning with Errors with Short Distributions,” *Journal of Cryptology*, 36(1), Art. 1, 2023 (online 2022). [DOI](https://doi.org/10.1007/s00145-022-09441-3), [ePrint](https://eprint.iacr.org/2022/472) | Peer-reviewed article and corresponding preprint. Reductions for specified short distributions under explicit parameter and sample conditions. |
| 7 | National Institute of Standards and Technology, *Module-Lattice-Based Key-Encapsulation Mechanism Standard*, FIPS 203, 2024. [Standard](https://doi.org/10.6028/NIST.FIPS.203) | Technical standard. §4.2.2 specifies CBD sampling, §8 gives parameter sets. |
| 8 | E. Alkim, J. W. Bos, L. Ducas, P. Longa, I. Mironov, M. Naehrig, V. Nikolaenko, C. Peikert, A. Raghunathan, and D. Stebila, *FrodoKEM: Learning With Errors Key Encapsulation*, June 4, 2021. [Specification](https://frodokem.org/files/FrodoKEM-specification-20210604.pdf) | Versioned scheme specification. §§2.2.4 and 2.4 specify finite, parameter-specific error tables and the unstructured-LWE parameter sets. |
| 9 | J. W. Bos, C. Costello, L. Ducas, I. Mironov, M. Naehrig, V. Nikolaenko, A. Raghunathan, and D. Stebila, “Frodo: Take off the Ring! Practical, Quantum-Secure Key Exchange from LWE,” in *ACM CCS*, 1006–1018, 2016. [DOI](https://doi.org/10.1145/2976749.2978425) | Peer-reviewed conference paper. Frodo lineage and unstructured LWE as a practical design choice. |

## Additional notebook reference

R. Lindner and C. Peikert, “Better Key Sizes (and Attacks) for LWE-Based Encryption,” in *Topics in Cryptology — CT-RSA*, pp. 319–339, 2011. [DOI](https://doi.org/10.1007/978-3-642-19074-2_21). Peer-reviewed conference paper on the work/success tradeoff in lattice-assisted enumeration.

## Implementation resources

- [mlkem-native](https://github.com/pq-code-package/mlkem-native) is a C implementation of FIPS 203.
- [Microsoft FrodoKEM repository](https://github.com/microsoft/PQCrypto-LWEKE) supplies scheme reference implementations.
- [Lattice Estimator](https://github.com/malb/lattice-estimator) models attacks with explicit assumptions about the problem and lattice-reduction costs.
- [SageMath (Ring-)LWE oracle generators](https://doc.sagemath.org/html/en/reference/cryptography/sage/crypto/lwe.html) document general-purpose sampling interfaces.

These resources provide implementation context. The experiment uses its own notebook implementation.

## Unverified titles

Exact-title and author searches did not establish matches for “Security of CRYSTALS-Kyber under New Quantum Attacks” (Hülsing et al., 2024) or “Randomness Requirements for Lattice-Based Signatures” (Ducas et al., 2023). Both are excluded from the bibliography.
