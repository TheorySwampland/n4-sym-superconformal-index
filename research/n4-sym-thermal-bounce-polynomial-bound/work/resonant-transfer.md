# Resonance-safe transfer through a complete block

The heavy scalar formula in [string-residue-bound.md](string-residue-bound.md) has simultaneous vacuum double-trace and thermal multistress poles. An isolated coefficient can therefore have a double pole. A complete Hermitian mixing problem has a more useful estimate: transfer between two sectors joined through a third is bounded by the product of the two coupling norms, with no inverse spectral gap and no factor counting intermediate states. This note proves the estimate to all orders in the block mixing and explains its relation to the two-pole formula.

The theorem is finite-dimensional and exact. Applying it to SYM still requires an identified complete spectral block, its probe and thermal vectors, and bounds on its coupling operators. An isolated planar residue does not provide all these identifications.

## Three-sector theorem

Let a finite-dimensional Hilbert space have orthogonal decomposition

\[
\mathcal H=\mathcal H_P\oplus\mathcal H_M\oplus\mathcal H_T,
\qquad P+M+T=1.
\]

Let $D=D^\dagger$ obey

\[
D\geq d_*1,\qquad PDT=0.
\tag{1}
\]

Write $D_P=PDP|_{\mathcal H_P}$, $D_T=TDT|_{\mathcal H_T}$ and

\[
B_{PM}=PDM,\qquad B_{MT}=MDT.
\]

All interactions within a sector, including arbitrary multiplicity or splitting inside $\mathcal H_M$, are allowed. For any complex $s$ with $\sigma=\operatorname{Re}s\leq0$,

\[
\boxed{
\|Pe^{sD}T\|
\leq\frac{|s|^2}{2}\,e^{\sigma d_*}
\|B_{PM}\|\,\|B_{MT}\|.
}
\tag{2}
\]

No small-coupling assumption, eigenvalue separation, or expansion in the number of states appears in (2).

To prove it, first use Duhamel's formula with the decomposition of $D$ into its $P$ and $1-P$ diagonal blocks. The vanishing direct coupling gives

\[
Pe^{sD}T
=s\int_0^1
e^{(1-u)sD_P}B_{PM}Me^{usD}T\,du.
\tag{3}
\]

Next use the analogous decomposition into $T$ and $1-T$, with the diagonal propagator on the right:

\[
Me^{usD}T
=s\int_0^u
Me^{(u-v)sD}M B_{MT}e^{vsD_T}\,dv.
\tag{4}
\]

Substitution gives the exact identity

\[
Pe^{sD}T
=s^2\int_{0\leq v\leq u\leq1}
e^{(1-u)sD_P}B_{PM}
Me^{(u-v)sD}M
B_{MT}e^{vsD_T}\,dv\,du.
\tag{5}
\]

The middle propagator contains the full $D$, so repeated excursions through all three sectors have not been omitted. Every compression of $D$ is bounded below by $d_*$. The three propagator norms in (5) multiply to at most $e^{\sigma d_*}$, because their nonnegative time fractions sum to one. The integration triangle has area $1/2$, proving (2).

The same proof applies to a growing sequence of finite blocks with the same constants. An unbounded infinite-dimensional extension would require self-adjoint domain and Duhamel hypotheses; none is silently used here.

## Endpoint and branch difference

For the requested radius and angle, put

\[
s_b=\log r_b+\frac{3\pi i}{4},
\qquad
s_-=\log r_b-\frac{\pi i}{4}=s_b-i\pi.
\]

The two exponentials represent the selected upper branch and the physical comparison point. For vectors $u\in\mathcal H_P$ and $v\in\mathcal H_T$, equation (2) gives

\[
|\langle u,e^{s_bD}v\rangle|
\leq\frac{|s_b|^2}{2}r_b^{d_*}
\|u\|\|v\|\|B_{PM}\|\|B_{MT}\|,
\tag{6}
\]

\[
\boxed{
|\langle u,(e^{s_bD}-e^{s_-D})v\rangle|
\leq C_b r_b^{d_*}
\|u\|\|v\|\|B_{PM}\|\|B_{MT}\|,
\quad
C_b=\frac{|s_b|^2+|s_-|^2}{2}
=\frac{(\log2)^2}{4}+\frac{5\pi^2}{16}.
}
\tag{7}
\]

Equation (7) keeps the actual branch comparison. It does not replace the endpoint by its physical value.

If the two outer sectors are one-dimensional, write
$B_{PM}=|p\rangle\langle g_P|$,
$B_{MT}=|g_T\rangle\langle t|$,
$u=u_0|p\rangle$ and $v=v_0|t\rangle$.
The final factor is then

\[
|u_0v_0|\|g_P\|\|g_T\|
=\|u_0g_P\|\,\|v_0g_T\|.
\tag{8}
\]

These are the probe-weighted and thermal-source-weighted vectors in the intermediate species space. Their directions need not be aligned. This is the form suited to coupling-weighted residue norms; a separate count of intermediate states would be redundant.

## A direct coupling cannot be discarded

If $B_{PT}=PDT$ is nonzero, let $b=\|B_{PT}\|$ and remove this pair of off-diagonal blocks to define

\[
\widetilde D=D-B_{PT}-B_{PT}^\dagger.
\]

Then $\widetilde D\geq(d_*-b)1$, while its two couplings through $M$ are unchanged. Duhamel's formula comparing $D$ and $\widetilde D$ gives

\[
\|e^{sD}-e^{s\widetilde D}\|
\leq |s|b\,e^{\sigma(d_*-b)}.
\]

Together with (2),

\[
\boxed{
\|Pe^{sD}T\|
\leq e^{\sigma(d_*-b)}
\left[|s|b+\frac{|s|^2}{2}
\|B_{PM}\|\|B_{MT}\|\right].
}
\tag{9}
\]

This is deliberately conservative. It shows the additional quantity that must be estimated if projection, higher-order matching, or other interactions induce direct probe-to-thermal-sector transport. Calling a diagram “massive exchange” does not establish $PDT=0$ for an exact finite-rank block.

## A longer block chain

The argument has an exact extension that preserves the number of required transitions. Suppose $1=P_0+\cdots+P_k$, $D\geq d_*1$, and $D$ is block tridiagonal:
$P_iDP_j=0$ for $|i-j|>1$.
Put $B_j=P_jDP_{j+1}$. Repeated Duhamel expansion across the nested cuts
$Q_j=P_0+\cdots+P_j$ gives

\[
\boxed{
\|P_0e^{sD}P_k\|
\leq \frac{|s|^k}{k!}\,e^{\sigma d_*}
\prod_{j=0}^{k-1}\|B_j\|,
\qquad \operatorname{Re}s=\sigma\leq0.
}
\tag{9a}
\]

At cut $Q_j$, the only crossing operator is $B_j$. The propagator on its left is a compression of $D$ to $Q_j\mathcal H$, while the right side retains the full propagator until the next cut. Every such compression is bounded below by $d_*$. The ordered integration simplex has volume $1/k!$, and all time fractions sum to one. This proves (9a), including repeated backward excursions inside the retained propagators.

For example, if $\|B_j\|\leq Cg(j+1)^\alpha$, then the product in (9a) is at most $(Cg)^k(k!)^\alpha$. If an outer thermal vector had the additional bound
$\|v_k\|\leq T_0A^kg^{-k}/(k!)^\beta$, the corresponding matrix element would obey

\[
|\langle u_0,e^{sD}v_k\rangle|
\leq \|u_0\|T_0e^{\sigma d_*}
(CA|s|)^k(k!)^{\alpha-1-\beta}.
\tag{9b}
\]

Thus cancellation of coupling powers does not alone prove convergence. At the illustrative cubic-interaction/coherent-state powers $\alpha=3/2$, $\beta=1/2$, the factorials cancel as well, leaving a geometric envelope whose radius still matters. These are explicit conditional exponents, not estimates for exact SYM. An exact trace-number grading with this band structure and these operator-norm bounds has not been established; finite-rank trace labels do not supply it.

## How two perturbative poles recombine

For illustration take three nondegenerate diagonal dimensions $d_P,d_M,d_T$, with weak couplings $g_P$ and $g_T$ along the two links and no direct link. The leading off-diagonal exponential is

\[
(e^{sD})_{PT}
=g_Pg_T\,f_s[d_P,d_M,d_T]+\cdots,
\qquad f_s(x)=e^{sx},
\tag{10}
\]

where

\[
f_s[d_P,d_M,d_T]
=\sum_{j\in\{P,M,T\}}
\frac{e^{sd_j}}{\prod_{k\ne j}(d_j-d_k)}.
\tag{11}
\]

The ellipsis denotes higher link orders, not a remainder bound for SYM. Each term in (11) has apparent denominators. Their complete sum is the second divided difference and has the integral representation

\[
f_s[d_P,d_M,d_T]
=s^2\int_{0\leq v\leq u\leq1}
e^{s[(1-u)d_P+(u-v)d_M+vd_T]}\,dv\,du.
\tag{12}
\]

Thus the leading expression already has the bound in (2), and all repeated dimensions are obtained by continuity. At a triple collision,

\[
f_s[d,d,d]=\frac{s^2}{2}e^{sd}.
\tag{13}
\]

The complete resonant term is proportional to $z^d(\log z)^2$, rather than to an infinite isolated coefficient. For even $d$, its half-turn difference is

\[
\frac{e^{s_bd}}2\left[s_b^2-(s_b-i\pi)^2\right]
=e^{s_bd}\left(i\pi s_b+\frac{\pi^2}{2}\right).
\tag{14}
\]

At the requested angle this coefficient is finite and nonzero. A model with only a single collision gives the first divided difference and the familiar $z^d\log z$. The exact estimate (2) is stronger than either leading calculation because it retains the full Hermitian propagation in (5).

## Relation to the heavy thermal problem

The vacuum coefficient of a massive state can acquire a pole from mixing with a two-probe state; its thermal one-point coefficient can acquire another pole from mixing with a stress-containing state. Equations (10)–(14) identify the minimal complete mixing structure behind their product. A simultaneous pole is not a reason to impose a Diophantine lower bound on the exact mass distance to an integer. The quantities to bound are the couplings and source vectors of the complete block.

For a schematic stress order $m$, conventional fixed-order large-rank counting gives a thermal vector of order $c_N^{m/2}$, a probe-to-massive coupling of order $c_N^{-1/2}$, and a massive-to-$m$-stress coupling of order $c_N^{-(m-1)/2}$. Their rank powers cancel in (6). This is only a counting illustration: the coefficients, primary normalizations, source direction, and errors may depend strongly on $m$. No uniform growing-$m$ hypothesis is inferred from fixed-order counting.

The exact tree residue in [string-residue-bound.md](string-residue-bound.md) is relevant because it bounds coupling-weighted norms, already summing degenerate massive species. If a complete level-$n$ block were identified with

\[
d_*\geq \Delta_n-\varepsilon_n,\qquad
\|u_n\|\|v_n\|\|B_{PM,n}\|\|B_{MT,n}\|
\leq Cc_N^q(1+n)^a e^{-\kappa\Delta_n}r_b^{-\Delta_n},
\tag{15}
\]

and $\varepsilon_n$ had a controlled cost, (6)–(7) would preserve the desired exponential heavy envelope uniformly through every internal resonance. Direct couplings, if present, need the additional term in (9). Summability over levels would then use the weighted residue identity rather than a separate species count.

Condition (15) is not established for the actual finite-rank theory. In particular:

* The flat-space vacuum residue does not by itself identify the finite-rank dimension-mixing operator or its spectral projector.
* The full thermal source includes higher-curvature, derivative, and spinning couplings. Its norm is the open dynamical quantity, even at string tree level.
* Projection onto an isolated exact cluster can change the source/probe vectors and induce direct transport; those changes need a uniform estimate.
* A spectral floor near $\Delta_n$ is needed to retain the radial suppression. Using only the global inequality $D\geq0$ would discard it.

The theorem removes inverse internal gaps and multiplicity as separate costs once these data are controlled. It does not replace the missing source estimate, cluster identification, or complementary-tail bound. No proof or counterexample for the full SYM proposition is claimed.
