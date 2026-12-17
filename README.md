# PC-141 · Four-dimensional lattice Yang–Mills at strong coupling

**Partial result · Bo Chen · University of Hong Kong**

At fixed spacing $a=1$, two integrations by parts on spectator links give a positive transfer gap and a positive lower limit for the rectangular Wilson-loop area exponent. The states are obtained by exhausting time first and then taking free spatial subsequences. This is not a continuum construction or a Clay Millennium claim.

[Proof and exact criteria](PROOF.md) · [Root brackets](outputs/intervals.txt) · [Scalar certificate](lean/SpectatorLinkBounds.lean)

Strict sufficient endpoints, rounded down:

| group and variable | gap | area | joint |
|---|---:|---:|---:|
| SU(2), β_W | .275886923917 | .263805663663 | .263805663663 |
| SU(3), β_W | .632925445797 | .599464622609 | .599464622609 |
| SU(N), N≥4, b=β_W/N² | .060470727120 | .061932086116 | .060470727120 |

For a compact connected simple group the proof gives representation-dependent roots for any nontrivial unitary irreducible representation. The area bound requires some central element to act by a nonidentity scalar.

## Reproduce

Run from the repository root with Python 3 and NumPy, without optimization flags. The exact calculation uses only integers and `fractions.Fraction`. No network, accelerator, affinity setting or external data is needed after installing dependencies.

```sh
python3 scripts/certify_ym4d.py --exact-only | cmp - outputs/intervals.txt
python3 scripts/certify_ym4d.py > /dev/null
python3 scripts/verify_ibp.py
lean lean/SpectatorLinkBounds.lean
shasum -a 256 -c SHA256SUMS
```

On Linux `sha256sum -c SHA256SUMS` is equivalent. The manifest excludes itself and the editable issue form. Use Lean 4.35.0 with its core library only. The preserved `Phase2` namespace certifies scaled endpoint decisions, comparisons and diagonal rounding without axioms. `young` and `weighted` use `propext`. No placeholders are used. This is not a formalization of the analytic argument.

The first script checks all 48 parity types and weighted columns and bisects to adjacent multiples of $10^{-52}$ with strict opposite signs. Standard output is deterministic; standard error contains the [floating diagnostics](outputs/orbits.txt). These use 128 points per generator orbit with analytic derivatives and a degree-32 exponential approximation. With action magnitude at most 1.62 the density remainder is bounded by $e^{1.62}1.62^{33}/33!$. Entry frequencies are at most two and total degree at most 36, below the first aliased frequency.

The [independent check](outputs/ibp_verify.txt) counts 12,288 unfolded columns on a side-eight counting grid and uses 96-point Fourier differentiation, seeded unitary samples, both orientations, nonconstant fields and wrong-sign controls. In both programs the absolute mean orbit residual must be below $10^{-15}$ for each tested step. Floating values may vary by platform; these are conditional orbit tests, not Haar integration or a substitute for the proof.

## Comparison of windows

For $SU(N)$, $N\ge4$, the joint window is $0<b=\beta_W/N^2<0.0604707271$. To compare sufficient endpoints we round **down again to 0.06047**. The ratios compare coupling ranges, not gap sizes or identical theorems.

- Shen–Zhu–Zhu, arXiv:2204.12737v1, Assumption 1.1 and Corollary 1.6: strong-coupling exponential clustering for $|b|<1/48$ in four dimensions. Ratio: $48\times0.06047=$ **2.90256×**.
- Cao–Nissim–Sheffield, arXiv:2509.04688v2, (1.2), Definition 1.4, Remark 1.5 and Theorem 1.6: rectangular area law for $b<1/24$ on the torus. Ratio: $24\times0.06047=$ **1.45128×**. Here we use a free-box limit and a liminf exponent.
- Bhattacharjee, Bhattacharya, Lockwood and Romanov, Zenodo DOI 10.5281/zenodo.23823141, v4.21.0 (30 October 2026), abstract, item 3: the reported computer-assisted general gap condition $Nb<2\kappa/28.840002$ gives $b<1/28.840002$ since $2\kappa=N$. The relative increase in the sufficient coupling cutoff is $100(0.06047\times28.840002-1)\%=$ **+74.3955%** rounded. **Theorem-strength caveat:** the compared theorems differ in strength—unlike the October 2026 result, the present proof does **not** establish uniqueness of the infinite-volume Gibbs state; instead it constructs time-first free-box subsequential limits and proves a $\liminf$ rectangular area-law exponent rather than a uniform all-rectangles bound. The straight-line forest is prior work. Distinguish Hexagon:2610.00341v7, *One Cube Estimate Implies the Yang–Mills Mass Gap* (4 November 2026), Theorems 3–5 and Table II: the hand bounds are 0.348, 0.52 and 1/29; additional computations are separate.
- The October record's specialized transfer-gap endpoints in $\beta_W$ remain larger: SU(2) 0.345 versus approximately 0.263806 joint / 0.275887 gap; SU(3) 0.76 versus approximately 0.599465 joint / 0.632925 gap. These six-place displays are nearest roundings, not safe strict cutoffs. Even with all other losses removed, the slab off-diagonal cost requires $1/2-6b>0$, hence $\beta_W<N^2/12$, below both specialized targets. This limits this joint proof, not the physical theory.
- Osterwalder–Seiler, *Gauge field theories on a lattice*, Ann. Phys. **110** (1978), 440–471, DOI 10.1016/0003-4916(78)90039-8, and Seiler, *Gauge Theories as a Problem of Constructive Quantum Field Theory and Statistical Mechanics*, LNP **159** (1982), DOI 10.1007/3-540-11559-5: foundational strong-coupling lattice framework.
- [Physics Commons #693](https://github.com/OpenRSI-Foundation/physics-commons/issues/693), [lattice note at revision 1ea97df](https://github.com/JHollenb/physics-commons-results/blob/1ea97df7f0575841cb8b8a5344927349856627cc/PC-141/directional-lattice-bound.md): a conditional spin-2 stress-tensor gap implication and a directional one-link SU(2) Wasserstein bound. Its lattice discussion also covers transfer gaps and forests. The distinct contribution here is a two-step spectator-link integration by parts giving volume-uniform gap and rectangular area windows across ranks, with a central-action condition for the general-group area bound.
