# PC-000141 — Two spectator integrations at fixed lattice spacing

## Theorem and conventions

Work at lattice spacing $a=1$ in free rectangular boxes of $\mathbb Z^4$. Put a group variable on every positive edge, its inverse on the reversed edge, and use probability Haar measure independently before weighting. In a nontrivial irreducible unitary representation of dimension $d$, identify variables with their images. For each unoriented elementary square use one cyclic product $U_p$ and set

$$f_p=\operatorname{Re}\operatorname{Tr}U_p,\qquad S=t\sum_p f_p,\qquad d\mu=Z^{-1}e^S\,dU,\quad t=\beta_W/d>0.$$

First exhaust time in each fixed finite spatial box, then take any weak subsequential limit as the free spatial boxes exhaust space. In every such state the physical one-step time translation on the site-reflected Hilbert space has a simple vacuum and a positive Hamiltonian gap under the mass criterion below. The area criterion bounds the liminf of $-\log|\mathbb E W(R,T)|/(RT)$ as both integer side lengths diverge, for normalized trace loops in coordinate planes. The estimates are uniform in the location and the finite boxes containing the tests. For the defining representation of SU(N) the following are sufficient upper endpoints (strict inequalities):

| group and variable | gap | area | joint |
|---|---:|---:|---:|
| SU(2), β_W | .275886923917 | .263805663663 | .263805663663 |
| SU(3), β_W | .632925445797 | .599464622609 | .599464622609 |
| SU(N), N≥4, b=β_W/N² | .060470727120 | .061932086116 | .060470727120 |

For other compact connected simple groups see the representation-dependent criteria below; the area conclusion requires a nontrivial scalar central action. At zero coupling the law is product Haar, the slice transfer has rank one and nondegenerate rectangles have zero mean by integrating one edge. Negative coupling is not considered. There is no continuum limit, claim of uniqueness among all Gibbs states, or Clay Millennium claim.

## Exact scalar criteria

Use t=β_W/N=Nb, C=N(1−N⁻²), Ric=N/2. Write D for a lower bound on C/N, x=b/D (an upper bound on t/C). Define

    δ = 1/2 − b x [A + 540 L x + ((2+u)/3)² (27+36x+126x²)],
    γ = 1/2 − 6b − b x [a + 180 L x + v (6+60x²)].

| rank | D | A | a | L | u | v |
|---|---:|---:|---:|---:|---:|---:|
| 2 | 3/4 | 6 | 0 | 1 | .578 | 1/3 |
| 3 | 8/9 | 15.588 | 3/2 | 1.174 | .662 | 7/16 |
| ≥4 | 15/16 | 51/2 | 3/2 | 9/4 | .708 | 1/2 |

The exact reported cutoffs are the unique positive zeros of δ and γ in the indicated variables, not their decimal displays. Both margins strictly decrease from 1/2 to negative values. With positive respective margins the bounds are

    m ≥ acosh(1+δ/(6b)),    σ_liminf ≥ acosh(1+γ/(2b)).

## Geometry and differential identities

The image has the original Lie algebra up to isomorphism: the differential kernel is an ideal and cannot be the whole algebra by connectedness. The discrete group kernel is finite by compactness; Haar pushes forward by invariance. Use the unnormalized real Hilbert–Schmidt (HS) inner product $\operatorname{Re}\operatorname{Tr}(X^*Y)$ and bi-invariant metric. For an orthonormal Lie basis $T_a$, conjugation preserves the basis sum of squares. Schur's lemma and taking traces give

$$-\sum_a T_a^2=C I,\qquad C=\dim G/d.$$

Along geodesics $e^{sX}U$ the first and second derivatives are $XU,X^2U$ at zero; inverse factors give $-U^*X,U^*X^2$. Hence $-\Delta$ has eigenvalue $C$ on each matrix entry and its conjugate. Polarization gives the diagonal Hessian insertion $(XY+YX)/2$; different slots give one insertion each. Left-invariant fields have connection $[X,Y]/2$ by the Koszul formula and invariance, hence curvature $-[[X,Y],Z]/4$ by Jacobi. Thus

$$\mathrm{Ric}(X,X)=\tfrac14\sum_a\|[T_a,X]\|^2=-\tfrac14\mathrm{Killing}(X,X)=\kappa\|X\|^2.$$

Indeed the eigenspaces of the invariant symmetric form relative to the metric are ideals; simplicity and zero Lie center give a single positive eigenvalue.

For SU(N), the two skew units $(E_{ij}-E_{ji})/\sqrt2,i(E_{ij}+E_{ji})/\sqrt2$ for each pair contribute $-Z_{jj}E_{ii}-Z_{ii}E_{jj}$ to the sum of $T_a Z T_a$. Adding the imaginary diagonal units gives $-\operatorname{Tr}(Z)I$; removing $iI/\sqrt N$ gives $-\operatorname{Tr}(Z)I+Z/N$. At $Z=I$ this yields $C=N-1/N$. On traceless $X$ the double commutator sum is $-2(C+1/N)X$, so $\kappa=N/2$.

For a forward occurrence with cyclic word $U$, the real trace derivative is $\operatorname{Re}\operatorname{Tr}(XU)$, so the force in this frame is minus the real orthogonal Lie projection $P(U)$. Reversing the whole word preserves its real trace. Exactly, for any image group,

$$\|P(U)\|_{HS}^2=\sum_a(\operatorname{Re}\operatorname{Tr} T_a U)^2,\qquad \|P(U)\|_{op}=\max_j |(Hw)_j|,$$

where in a diagonal maximal torus containing $U$, $w_j=\sin\theta_j$ for eigenangles $\theta_j$, and $H$ projects real diagonal coordinates onto the torus Lie subspace after removing the factor $i$. Indeed equivariance makes the projection fixed by that torus, whose Lie centralizer is its own algebra by maximality. Thus the HS norm is exactly $\|Hw\|_2\le\sqrt d$. For SU(N), $Hw=w-\mu\mathbf1$, $\mu=\sum w_j/N$. In particular the operator norm is at most $2(1-1/N)$, not an HS estimate.

For completeness an exact extremal formula for the SU(N) operator norm is

$$\frac{N-1}{N}\max_{0\le s\le 2\pi}\left[\sin s+\cos\left(\frac{\operatorname{dist}((N-1)\pi/2-s,2\pi\mathbb Z)}{N-1}\right)\right].$$

Reverse phases to maximize a positive deviation, fix one angle $s$ and shift the remaining angles by $\pi/2$ to maximize their cosine sum at prescribed sum modulo $2\pi$. For one angle this is immediate; for two use the cosine addition formula. For $n\ge3$ remaining angles, stationarity gives equal sines. If any cosines have opposite signs the sum is at most $n-2$, smaller than $n\cos(\pi/n)$ (use $\cos y\ge1-y^2/2$). Nonpositive cosines alone cannot maximize either. Thus all angles are equal modulo a turn, with the nearest lift optimal. The low-rank evaluations are given below.

## Covariance reduction

Identify one-forms and fields by the product metric. Write $E=\int\sum_i|X_i|^2d\mu$ and $H=\int\sum_{i,k}|\nabla_k X_i|^2d\mu$. Here $i,k$ are variable slots, not basis indices. The nonnegative scalar operator $\mathcal L=-\Delta-\nabla S\cdot\nabla$ has form $\int|df|^2d\mu$ by weighted divergence. On the connected compact product its kernel consists of constants. Compact elliptic spectral theory (compact resolvent and elliptic regularity) therefore gives a smooth mean-zero solution $\mathcal L\phi=f-\mu f$ for smooth $f$. In normal frames commuting the contracted second derivatives of $d\phi$ contributes $\mathrm{Ric}(d\phi)$ to $d(-\Delta\phi)$ relative to the rough Laplacian; differentiating the drift contributes $-\nabla_{\nabla S}d\phi-\mathrm{Hess}(S)d\phi$. Consequently

$$A d\phi=df,\quad A=\nabla_\mu^*\nabla+\mathrm{Ric}-\mathrm{Hess} S,\qquad \mathrm{Cov}_\mu(f,g)=\langle d\phi,dg\rangle_\mu.$$

The last equality is scalar integration by parts, with complex conjugation in the first slot. We bound $\langle X,AX\rangle=H+\kappa E-\int\mathrm{Hess} S(X,X)d\mu$ for **all** real smooth fields, hence also complex fields by splitting parts. The same argument will apply to the conditional three-dimensional spin systems described below.

## Geometry, including boundaries

At every vertex choose the outgoing direction by parity index Σ 2^j (z_j mod 2), table [0,0,3,2,1,3,1,2,2,1,3,1,2,3,0,0]. Freeze the assigned positive edge if present. The table is unchanged along its assigned axis, so components are straight lines, not cycles. Each square has one frozen edge: for base parity s and axes h,l sum the indicators for owner h at s and s xor 2^l and owner l at s and s xor 2^h. All 96 sums equal one (the finite enumeration below). Gauge transport along each line preserves Haar on remaining edges conditional on the frozen values. Only gauge invariant observables are replaced this way. Boundary restriction deletes whole incidences, not edges of retained squares.

For an ordered pair i,j on p the active spectator k is unique off diagonal and chosen with weight 1/2 each on diagonal. Two different elementary squares cannot share two edges: perpendicular adjacent edges determine both axes and corner, parallel opposite edges determine the square as well. Thus any q≠p containing k has its own frozen edge and exactly two further active edges m, neither in p; average equally. There is no fourth active link for a second integration on the off-diagonal self term, and a product of two coefficients in one variable need not have eigenvalue C. The slab uses NO forest: each edge interaction has two spins, and for the diagonal first integration at the other endpoint, each different incident interaction has one new endpoint.

## Two integrations

Write f_p=Re Tr U_p. Use product frames. Let B be a scalar coefficient of Hess f_p on i,j, W the product of corresponding field components, and brackets expectation with density exp S. For F_q=∇_k f_q · ∇_k B we have exactly

    t〈BW〉 = (t/C)〈∇_k B · ∇_k W〉 + (t²/C) Σ_{q∋k}〈F_q W〉,
    〈F_q W〉 = (1/C)〈∇_m F_q · ∇_m W〉
                 + (t/C) Σ_{r∋m}〈(∇_m f_r · ∇_m F_q) W〉     (q≠p).

Indeed −Δ_k B=CB, −Δ_m F_q=CF_q by a single fundamental or dual occurrence and commutation across factors; the weighted product rule gives both plus signs. No independence assumption on W. The mixed derivative at m,k of f_q, viewed as a linear map between Lie algebras, is a real HS contraction: unitary multiplications, possible adjoint/sign and orthogonal projection. The same holds for fixed slab backgrounds. In the final drift r=q is included, not discarded.

### Self and mixed drift

Cycle the plaquette at k, orienting it forward by inversion if necessary. In the frame δU=T U put P(M)=(M−M*)/2 minus its normalized trace times I. The gradient is G=−P(U). Write B=Re Tr(R U) with the two transported insertions in R (symmetrized for the diagonal); transport is through the other factors, independent of k. Then

    F_p = Re Tr(R G U),    G U = (I−U²)/2 + i μ U,
    μ = mean sin θ_j,     eigenvalues of U = exp(i θ_j).

Here R is a product of two skew matrices up to orientation signs; on diagonal R=Y². The Hermitian part of GU has eigenvalues sin²θ_j−μ sin θ_j ≥−1/4. Thus diagonal self costs at most 1/4, off diagonal at most ||G||op. For SU(2), U+U*=Tr(U)I and Y²=−|Y|² I/2, so B_ii=−f_p |Y|²/2 and self costs exactly −s²|Y|², s=|sin θ|. The two off-diagonal partners cost ≤2s per row, hence 2s−s²≤1. This uses identical s for every choice on p. Multiply row bounds by six. The slab keeps only diagonal self.

The sharp single-gradient norm is 1 for SU(2). For SU(3), fix one angle θ in [0,π] after conjugating eigenvalues if necessary (or reversing all angles). The other sines sum to ±2 sin(θ/2) times a cosine. The maximum absolute deviation is (2/3) max(sin θ+sin(θ/2)), attained with equal other angles −θ/2. The maximizing cos(θ/2)=(√33−1)/8 by differentiation; substitution gives <1.174 (square and use 5.74456<√33<5.74457). In general use 2(1−1/N). The real HS mixed block norm one is attained at identity on aligned directions; no uniform strict contraction is assumed.

For the last drift we need ||P(V G_r W')||op for arbitrary unitary factors, allowing adjoints. If singular values of G_r are d_j with maximum d_max, pairing against i(zz*−I/N) for unit z gives ≤(1−2/N)d_max+Σd_j/N by the singular value trace inequality. For ranks two and three, traceless skew implies Σd_j=2d_max, so the bound is d_max. Generally d_max≤1+|μ| and mean |sin θ_j−μ|≤1−μ² by the chord bound for the absolute value on [−1,1]. Hence ≤2+|μ|−μ²≤9/4. This proves L. Each initial row has weight 18, at most five nonself q and six r, hence 540L; slab weight six gives 180L. The cubic term has a large multiplicity even after averaging m.

### Argument derivatives and column check

For differentiation of X_i, sum squares of the insertion coefficients over output basis Y=T_c and spectator basis T_d, fixing Z=X_j. Off diagonal, first sum over d by real Bessel, then over c using Σ T_c* T_c=C I, giving ≤C|Z|². On diagonal the same argument gives Σ_c |(T_c Z+Z T_c)/2|²=(C−1/N)|Z|²/2. In fact Σ T_c Z T_c=Z/N for traceless Z, obtained by completing to the u(N) basis (full sum −Tr(Z)I); expanding the two cross terms gives −2|Z|²/N before division by four. The second integration composes the spectator slot with the HS contraction above, so the same estimates apply. Thus diagonal costs at most u√C, with squared relative cost ≤v=(C−1/N)/(2C) or the tabulated upper bound. This is a tensor bound, not a claim of simultaneous attainment.

Here is the weighted Schur calculation. Index rows by (i,end), columns by j. On each first choice add weight 1 off diagonal or u/2 on diagonal at end=k. For each second path add the same weight times x/2 at end=m. Denote the nonnegative array by M. Then |M z|² summed over rows is ≤Σ_j |z_j|² Σ_rows M_row,j (row sum), by weighted Cauchy. In the infinite periodic geometry let n(i,end) count second paths, and h indicate adjacency on an active face. Row sum is (1+u/2)(h+x n/2). For each active i one finds Σh=12, Σhn=16, Σn²=224. More importantly, for EACH column the weighted sum above is

    (1+u/2)² (12+16x+56x²) = ((2+u)/3)² (27+36x+126x²).

This is a finite enumeration, not an inference from average row sums. In geometry() enumerate all 48 base link types, retaining actual integer displacements through both faces. For each incidence accumulate into j reduced modulo two only at the end: translation by even vectors carries each occurrence to the unique chosen representative of that column. With u=1 use weights scaled by four and row sums scaled by four. The off/diagonal subtotals at powers 0,1,2 divided by 16 are respectively (18,24,84) and (9,12,42), checked for all columns. Restoring u scales diagonal entries by u and all row sums by (2+u)/3. Deleting paths at boundaries only decreases these nonnegative sums.

The slab has j=i only, six first endpoints and at most 30 nonreturning two-step paths, disjoint from first endpoints by parity, multiplicity at most two. Thus the squared bound is v(6+60x²); 60 is conservative. For either array bound K both argument terms together cost ≤2t√(K EH/C) by Cauchy, with the second argument obtained by swapping i,j. Minimizing H−2t√(K EH/C) gives −t²KE/C exactly by completing the square. Spending only θH would divide the loss by θ, not improve this cutoff. Adding drift and in the slab the pointwise off-diagonal 6t yields precisely Nδ and Nγ as lower bounds for the weighted one-form operator.

Here are details of the reductions and a reproducible finite counting rule. The gauge action is $U_{xy}\mapsto g_xU_{xy}g_y^{-1}$. Start each path at the identity and propagate $g_y=g_xU_{xy}$ along its edges. Conditional on forest links, this is a fixed left and right translation of each remaining variable in the **reference** product measure. The transformed action and gauge-invariant tests depend only on those new variables with forest links set to identity, so the forest integrations cancel in normalized expectations. A spatially gauge-invariant slice test remains a function of its own slice. We do not apply this substitution to arbitrary charged tests.

For the two identities, integrate the divergence of $e^S W\nabla_k B$ and then of $e^S W\nabla_m F_q$ in the indicated factors. The derivative of the density supplies the positive drift on the right after moving the Laplacian term. For the second identity only the differentiated word on $q$ contains $m$, once. The factors of $W$ may depend on both variables; their frame derivatives there are covariant derivatives since the slots differ. The successive drift prefactors are $t^2/C$ and $t^3/C^2$. For a mixed derivative, moving one test insertion next to the trace pairing leaves the other multiplied on both sides by unitaries, possibly with adjoint and sign. Real projection has HS norm at most one. The final drift thus inserts the projected mixed force into the derivative of $B$; the trace against two transported fields is bounded by its operator norm times their HS lengths. In summing these costs use $2|X_i||X_j|\le |X_i|^2+|X_j|^2$ and symmetry of the ordered choices. In the rank-two self estimate apply this face by face before discarding the negative diagonal.

The following pseudocode specifies the entire finite sum without any symmetry assumptions about columns. A link is (base, axis); a square at z in axes a,b has links (z,a), (z,b), (z+e_a,b), (z+e_b,a). Delete a link precisely when its axis equals the owner of its base. For each of 16 bases and six unordered axis pairs, the number deleted is one (histogram: 96 ones). For `star(i)` take the six squares with other axis b and base either the base of i or that base minus e_b, retaining only active links in each. All coordinates below are integers until the final column lookup.

```text
for z in {0,1}^4, a in {0,1,2,3} except owner(z):
    i = (z,a); h = zero map; n = zero map; paths = empty list
    for p in star(i), k in p minus {i}:
        h[k] += 1; append (p,k,k,0) to paths
        for q in star(k) except p, m in q minus {k}:
            n[m] += 1; append (p,k,m,1) to paths
    tally (sum h, sum h*n, sum n*n) over endpoints
    for (p,k,end,r) in paths, j in p minus {k}:
        w = (1 if j == i else 2) * (2-r)
        column[parity(j), j == i] += w*x^r*(6*h[end]+3*x*n[end])
```

Here parity keeps the axis. Each owner class contributes 12 active types and each has the same tally (12,16,224). The two column polynomials before division by 16 are $288+384x+1344x^2$ and $144+192x+672x^2$ respectively for different and equal arguments, each occurring 48 times. These are finite integer operations; the independent side-eight periodic count is only a way to unfold the sum, not a periodic gauge fixing. In the slab there are six straight endpoints of multiplicity one and twelve bent endpoints of multiplicity two, giving $54\le60$.

More explicitly, with $z_j=|X_j|$, the first differentiated argument costs at most $(t/\sqrt C)\int\sum_{i,k}|\nabla_kX_i|(Mz)_{i,k}d\mu$ by the basis estimates; the second integration has already been included in $M$ since $t/C\le x$. Applying Cauchy in slots and measure yields the square completion stated above. Thus the bulk loss below curvature is at most $(t^2/C)(A+540Lx+K)$, with $A$ here the scalar table entry. The slab loss is at most $6t+(t^2/C)(a+180Lx+K_{\rm slab})$. Dividing by $N$ gives exactly the stated sufficient margins after using $t^2/(NC)\le bx$.

## Compact connected simple groups

For any nontrivial irreducible unitary representation of dimension d use its image and induced real HS metric, C=dim(G)/d, Ric=κg (κ from minus one quarter Killing). Put t=β_W/d, x=t/C. A general sufficient gap cutoff is d times the unique positive t solving

    κ = t²/C [18√d + 540√d x + 27+36x+126x²].

Indeed HS projection gives single force ≤√d in HS, preserved as an upper bound through the mixed contraction. Use the unsymmetrized triangle bound u=1 for diagonal derivatives. For a representation with nontrivial scalar central action also take the smaller root with

    κ = 6t + t²/C [6√d + 180√d x + 6+60x²]

for a joint window. The same acosh formulas use λ equal to κ minus the respective right side and J=6t,2t. This covers the gap for simple classical and exceptional algebras without a representation-independent normalization. It does not prove an area law for centerless images (in particular G₂,F₄,E₈), or for the adjoint representation. Without scalar symmetry the disconnected contribution is uncontrolled. No continuum implication.

For clarity, the general diagonal derivative bound follows by bounding the square of the average of the two ordered products by the average of their squares, then summing with the Casimir identity. Each self insertion is bounded by the HS force times the two field lengths, even on the diagonal. Each of the six incident faces allows three arguments in bulk and only one diagonal argument in a slab. All remaining counts are independent of the group. Both right sides are strictly increasing from zero to unbounded values, so these are nonempty open windows.

## Weighted decay

Take the appropriate positive form lower bound $\lambda$ ($N\delta$ or $N\gamma$ in the table). Assign integer heights $h_i$ to the slots and multiply each by $D_i=e^{\alpha h_i}$. These are constants on configuration space and parallel on the product splitting. Hence the rough operator and the diagonal blocks commute with $D$. In the symmetric part of $DAD^{-1}$ each off-diagonal block changes by that block times $\cosh(\alpha(h_i-h_j))-1$, by taking the average with the adjoint. Each individual mixed interaction costs at most $t$. In bulk use distance of the base time to the source time interval. A temporal link has one higher-base spatial partner per incident square; a spatial link has at most two lower partners in its backward time square and one higher in its forward square. Other partners have equal height. In a slab take the signed coordinate along the separation, zero at the source; only two neighbors change height. All changes are at most one. Thus the symmetric row sums of changes in norm are at most $J(\cosh\alpha-1)$ with $J=6t$ or $2t$. The quadratic bound follows by twice-product versus sum-of-squares.

For $0<\alpha<\operatorname{arcosh}(1+\lambda/J)$ put $r=\lambda-J(\cosh\alpha-1)>0$. Pair the conjugated equation with $Dd\phi$ and take real parts. If $df$ is supported at height zero, then $r\|Dd\phi\|^2\le\|Dd\phi\|\|df\|$. If $dg$ is at heights at least $s$, insert $D^{-1}$ on it in the covariance identity to obtain

$$|\mathrm{Cov}(f,g)|\le r^{-1}e^{-\alpha s}\|df\|\|dg\|.$$

All norms here are integrated in the relevant Gibbs law. There is no finite prefactor asserted at the endpoint.

## Time transfer and the infinite-volume Hilbert space

Return to unfixed links. A spatial slice $u$ carries product Haar probability $du$. Let $M(u)$ be the exponential of half the spatial action, $P$ the orthogonal projection obtained by averaging spatial vertex gauges, and $K_0$ the integral operator with kernel

$$k_0(u,v)=\prod_e\exp(t\operatorname{Re}\operatorname{Tr}(u_ev_e^*)).$$

For temporal links $h_x$ between slices the time-square words are $u_{xy}h_yv_{xy}^*h_x^*$. Their weight is $k_0(u,h\cdot v)$. Integrating gives $K=K_0P=PK_0P$ since simultaneous gauge transformations preserve the kernel. Therefore $T=MKM$ and the free partition function on $n$ intervals is $\langle M,T^n M\rangle$; the two end factors supply the missing half actions. This also describes insertions by integration, leaving the relevant temporal variables unintegrated until the insertion is made.

The real HS pairing is a Gram kernel and every nonnegative integer power is a tensor-power Gram kernel. Uniform convergence of the exponential series on the compact domain and products over links give $K_0\ge0$, hence $T\ge0$ as an operator. Its smooth symmetric kernel is strictly positive pointwise, and it is compact by square integrability. The largest eigenvalue $\rho>0$ exists by the compact spectral theorem. Replacing a real maximizing eigenfunction by its absolute value can only increase the Rayleigh quotient, strictly for a sign change on sets of positive measure. The kernel maps nonzero nonnegative functions to strictly positive smooth functions. Thus a normalized top eigenfunction $\psi>0$ exists and any independent top eigenfunction would yield a real orthogonal sign-changing one, impossible. Every nonzero-eigenvalue eigenfunction is smooth and gauge invariant by the range of $T$.

Since $\langle M,\psi\rangle>0$ and $(T/\rho)^n$ converges in operator norm to the ground projection, sending both ends to infinity gives the stationary reversible slice chain

$$\pi(du)=\psi(u)^2du,\qquad Q(u,dv)=\frac{T(u,v)\psi(v)}{\rho\psi(u)}dv.$$

Indeed the outer powers on each side of any bounded cylinder insertion converge to those projections and the normalization cancels their overlaps. The eigenfunction equation normalizes each transition and symmetry gives detailed balance. Given slices, independently sample the temporal links on each interval with density proportional to $k_0(u,h\cdot v)$ against Haar. This reconstructs all local link laws. Multiplication by $\psi$ intertwines $Q$ with $T/\rho$.

For any normalized eigenfunction $\chi\perp\psi$ with eigenvalue $\eta>0$, the slice test $f=\chi/\psi$ is smooth, centered in $\pi$, and has stationary lag-$n$ covariance $(\eta/\rho)^n$. Apply the free-box bound to the two copies before taking the time limit. Gauge invariance permits the forest substitution, and after setting selected links to identity the gradient norm is bounded by the slice supremum of the original gradient, finite at fixed spatial volume and independent of time length and separation. Thus $(\eta/\rho)^n\le c_f e^{-\alpha n}/r$. Taking nth roots gives $\eta/\rho\le e^{-\alpha}$. By compactness and positivity this bounds the entire centered operator, including its kernel, uniformly in spatial volume.

The countable product of compact link spaces is compact metrizable. Extend outside each spatial box arbitrarily and extract a common weakly converging subsequence of time-stationary laws. For each finite edge set, resampling it with the normalized weight of all incident plaquettes maps continuous cylinders to continuous cylinders: the boundary dependence is finite and the denominator strictly positive. The finite-volume resampling identity against any exterior cylinder holds once all incident squares are inside, so passes through both limits. Cylinder density and the monotone class theorem give the Gibbs conditional laws. Time stationarity, gauge invariance and site reflection symmetry pass by the same local tests.

Reflect sites through time zero, reversing inverted edge orientations, and denote pullback by $\theta$. On complex continuous future cylinders (links with both ends at nonnegative times), let $\tau$ translate the support forward one step. Write $(F,H)_0=\mathbb E[\overline{\theta F}H]$. At fixed spatial volume, conditional on slice zero, the past and future are independent with reflected laws by reversibility and the interval densities (reflection swaps endpoints and inverts temporal links). With $g_F=\mathbb E[F\mid u_0]$ this gives

$$ (F,H)_0=\langle g_F,g_H\rangle_\pi,\qquad (F,\tau H)_0=\langle g_F,Qg_H\rangle_\pi.$$

In particular site reflection positivity holds. For $F_c=F-\mathbb EF$ we have $0\le(F_c,\tau F_c)_0\le e^{-\alpha}(F_c,F_c)_0$. Both inequalities and positivity of the full one-step form pass to the common limit since they involve only local expectations. Divide the future algebra by the zero-norm subspace and complete. The one-step form is positive, bounded by the original norm squared on the diagonal (split off constants), hence descends by Cauchy–Schwarz. Its representing self-adjoint contraction $B$ acts by forward shift: testing against every cylinder gives exactly the defining pairing, so null vectors shift to null vectors. Constants give a unit vacuum and on its orthogonal complement $0\le B\le e^{-\alpha}I$. Thus the vacuum is simple. This construction also restricts to the closed gauge-invariant sector.

By spectral calculus on the positive spectral subspace the Hamiltonian is $-\log B$ (zero transfer modes have infinite energy, or are discarded). Its nonvacuum spectrum lies above every admissible $\alpha$, hence

$$m\ge m_0=\operatorname{arcosh}(1+\lambda/J)>0.$$

## Rectangular Wilson loops

In an unfixed free box choose the side of length $T$ as layer direction, not necessarily physical time. Condition on **all** transverse links. The remaining links are spins $U_x$ indexed by the three transverse coordinates in each interval. Every square involving the chosen direction joins exactly two nearest neighbors in one interval, with weight exponent $t\operatorname{Re}\operatorname{Tr}(U_x A_{xy}U_y^* B_{xy})$ for fixed unitary backgrounds. Other squares are constant. Hence the intervals are conditionally independent. Each site has at most six neighbors, so the off-diagonal Hessian costs at most $6tE$ by the mixed contraction. For the diagonal at $x$ take the other endpoint $y$ as first spectator; every other bond at $y$ has a new endpoint, giving the second spectator. This is precisely the slab estimate above, uniform in the conditioning.

Let a central element act by $\zeta I$ with $\zeta\ne1$. Simultaneously multiplying the spins of one interval by it preserves Haar and every bond, so each entry has conditional mean zero. For any entry, $\sum_a|(T_aU)_{ij}|^2\le\sum_a\|T_aUe_j\|^2=C$. Consequently every entry of $D_s=\mathbb E[U_x\otimes\overline{U_y}\mid\text{transverse links}]$ in interval $s$ is bounded by $Ce^{-\alpha R}/r$ by the slab covariance inequality at separation $R$. Its operator norm is at most its Frobenius norm, bounded by $d^2Ce^{-\alpha R}/r$.

For side products $P_x,P_y$ in increasing interval order and unitary caps $A,B$, the loop is $d^{-1}\operatorname{Tr}(B^*P_x A P_y^*)$. On the matrix space with HS inner product the map $A\mapsto P_x A P_y^*$ is the tensor product action on row and column indices. Conditional expectation replaces it by the ordered product of the $D_s$, by independence. Both cap vectors have norm $\sqrt d$, canceling the normalization. Taking absolute values and removing conditioning gives

$$|\mathbb E W(R,T)|\le(d^2Ce^{-\alpha R}/r)^T.$$

This passes to both limits for every fixed rectangle. With zero expectation assigned infinite exponent, division of the negative logarithm by $RT$ gives at least $\alpha-\log(d^2C/r)/R$. Take the liminf as both sides diverge and then the supremum over admissible $\alpha$. This proves $\sigma_{\rm liminf}\ge\operatorname{arcosh}(1+\lambda/(2t))>0$ with the slab margin, without assuming existence of a string-tension limit.

## Comparison of windows

For $SU(N)$, $N\ge4$, the joint window is $0<b=\beta_W/N^2<0.0604707271$. To compare sufficient endpoints we round **down again to 0.06047**. The ratios compare coupling ranges, not gap sizes or identical theorems.

- Shen–Zhu–Zhu, arXiv:2204.12737v1, Assumption 1.1 and Corollary 1.6: strong-coupling exponential clustering for $|b|<1/48$ in four dimensions. Ratio: $48\times0.06047=$ **2.90256×**.
- Cao–Nissim–Sheffield, arXiv:2509.04688v2, (1.2), Definition 1.4, Remark 1.5 and Theorem 1.6: rectangular area law for $b<1/24$ on the torus. Ratio: $24\times0.06047=$ **1.45128×**. Here we use a free-box limit and a liminf exponent.
- Bhattacharjee, Bhattacharya, Lockwood and Romanov, Zenodo DOI 10.5281/zenodo.23823141, v4.21.0 (30 October 2026), abstract, item 3: the reported computer-assisted general gap condition $Nb<2\kappa/28.840002$ gives $b<1/28.840002$ since $2\kappa=N$. The relative increase is $100(0.06047\times28.840002-1)\%=$ **+74.3955%** rounded. The straight-line forest is prior work. Distinguish Hexagon:2610.00341v7, *One Cube Estimate Implies the Yang–Mills Mass Gap* (4 November 2026), Theorems 3–5 and Table II: the hand bounds are 0.348, 0.52 and 1/29; additional computations are separate.
- The October record's specialized transfer-gap endpoints in $\beta_W$ remain larger: SU(2) 0.345 versus approximately 0.263806 joint / 0.275887 gap; SU(3) 0.76 versus approximately 0.599465 joint / 0.632925 gap. These six-place displays are nearest roundings, not safe strict cutoffs. Even with all other losses removed, the slab off-diagonal cost requires $1/2-6b>0$, hence $\beta_W<N^2/12$, below both specialized targets. This limits this joint proof, not the physical theory.
- Osterwalder–Seiler, *Gauge field theories on a lattice*, Ann. Phys. **110** (1978), 440–471, DOI 10.1016/0003-4916(78)90039-8, and Seiler, *Gauge Theories as a Problem of Constructive Quantum Field Theory and Statistical Mechanics*, LNP **159** (1982), DOI 10.1007/3-540-11559-5: foundational strong-coupling lattice framework.
- [Physics Commons #693](https://github.com/OpenRSI-Foundation/physics-commons/issues/693), [lattice note at revision 1ea97df](https://github.com/JHollenb/physics-commons-results/blob/1ea97df7f0575841cb8b8a5344927349856627cc/PC-141/directional-lattice-bound.md): a conditional spin-2 stress-tensor gap implication and a directional one-link SU(2) Wasserstein bound. Its lattice discussion also covers transfer gaps and forests. The distinct contribution here is a two-step spectator-link integration by parts giving volume-uniform gap and rectangular area windows across ranks, with a central-action condition for the general-group area bound.
