# Literature review

The numbered sources are listed in [Research References](Research_References.md).

## The security motivation

RSA and elliptic-curve systems use problems believed hard for classical computers at their selected sizes. Shor [1] gives polynomial-time quantum algorithms for factoring and discrete logarithms. A sufficiently capable fault-tolerant machine changes the assumptions that support these public-key systems. Post-quantum cryptography seeks primitives designed for deployment on classical machines against adversaries with both classical and quantum computation.

## What the reductions establish

Regev [2] formulates LWE and shows a quantum reduction from particular worst-case approximate lattice problems to average-case LWE with suitable parameters and errors. The direction matters. An efficient solver for the stipulated LWE family implies a solver for the associated lattice problems. The reduction does not yield a finite running time for an arbitrary noise law. Gaussian measure in Micciancio and Regev [4], and the broader survey by Peikert [3], explain why the specified Gaussian distributions and parameter hypotheses matter. Boudgoust et al. [6] establish additional Module-LWE results for particular short secrets and errors in regimes with explicit hypotheses. Equal variance alone does not justify substituting a new law in those statements.

## Costs and deployed constructions

Albrecht, Player, and Scott [5] compare concrete attack strategies, including lattice-based and sample-combining approaches. A primal approach embeds noisy equations into a lattice geometry and tries to recover a short vector or nearby point. A dual approach seeks relations among public rows whose combination makes the induced distribution distinguishable from uniform. BKW-style methods combine rows to cancel coordinates and trade sample and memory costs against larger combined errors. These mechanisms explain why changing noise can affect realistic cost even when a fixed enumeration evaluates the same number of candidates.

FIPS 203 [7] specifies ML-KEM using polynomial-module arithmetic and CBD parameters. FrodoKEM [8] uses an unstructured matrix-LWE construction and parameter-specific finite sampler tables. The Frodo key-exchange paper [9] explains the underlying design lineage. The schemes differ in algebra, distributions and parameters. This study uses independent uniform rows and fully enumerable small secrets so it can experimentally isolate observation ambiguity and scorer behavior.

## Contribution

The literature supplies LWE, recovery principles and concrete-attack context. The project contributes a paired empirical comparison in a controlled finite model, including a matched-variance contrast and a derived support-filtering diagnostic. It does not establish priority for either likelihood scoring or any noise law.
