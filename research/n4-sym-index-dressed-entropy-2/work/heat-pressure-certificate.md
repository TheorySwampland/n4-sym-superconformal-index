# What the two-time heat certificate requires

Date: 2026-10-28. Status: analytic lower-bound attempt with an exact adjoint cancellation and a sharper leakage estimate; no new positive dressed singlet rate has been established. The entry was reread in full, along with the current report and the heat-compression notes. No numerical calculation, delegation, or independent review was used.

## Result

The two-time heat certificate removes the entire adjoint contribution exactly. Every higher gauge representation enters its lower estimator with a negative coefficient. Consequently, positive lower estimates for non-singlet Wilson-character norms cannot by themselves produce a positive singlet lower bound.

For \(N\ge6\), the next center-neutral Casimir after the adjoint is \(2N-2\). This improves the estimator's error from the elementary heat-gap bound to

\[
0\le Z_N-D_N(T,\sigma)
\le\operatorname{poly}(N)
\exp\{N^2(B-2T-\sigma)+O_T(N)\}.
\tag{1}
\]

All quantities in (1) use the complete original four-charge coefficient array. The improvement is a controlled cancellation of an auxiliary gauge sector, not a positive lower rate for the index.

A second exact criterion says that a positive heat norm transfers its pressure to the singlet if its mean Casimir is strictly below the adjoint gap. This mean condition can already be forced at sufficiently large heat time using the actual vacuum coefficient. What remains missing there is a positive lower pressure for the completed heat amplitude itself. Strong heat and correlation positivity do not create that amplitude.

## Exact physical norm

Fix \(\kappa>0\), \(\alpha\in\mathbb R^4\), and \(n=N^2\). Keep the notation

\[
q_{N,\lambda}
=\sum_a |m_{N,a,\lambda}|^2
e^{-2\kappa|a-n\alpha|^2/n},
\qquad
Z_N=q_{N,\mathbf1},
\qquad Q_N=\sum_\lambda q_{N,\lambda},
\tag{2}
\]

from [singlet-compression.md](singlet-compression.md). Here \(m_{N,a,\lambda}\) is the exact virtual gauge multiplicity in the unintegrated original SU(\(N\)) coefficient, including all source signs and the subtracted abelian adjoint singlet. In particular, \(m_{N,a,\mathbf1}=c_N(a)\).

The completed heat norm is

\[
F_N(T)=\sum_\lambda e^{-TN C_2(\lambda)}q_{N,\lambda}.
\tag{3}
\]

Every \(q_{N,\lambda}\) is nonnegative after its complete physical coefficient and Gaussian operations. No positivity is assigned to the source terms from which it is assembled.

For \(T\ge0\), \(\sigma>0\), put

\[
a_N=e^{-\sigma n},
\qquad
D_N(T,\sigma)
=\frac{F_N(T+\sigma)-a_NF_N(T)}{1-a_N}.
\tag{4}
\]

The original two-time certificate gives \(\max\{0,D_N\}\le Z_N\).

## Exact adjoint cancellation

The center-neutral Casimir gap is \(N\), attained by the adjoint. Its coefficient in (4) is identically zero:

\[
e^{-TN^2}\bigl(e^{-\sigma N^2}-a_N\bigr)=0.
\]

Expanding (4) with the same exact spectral weights at both heat times gives

\[
\boxed{
D_N(T,\sigma)
=Z_N-
\sum_{C_2(\lambda)>N}
e^{-TN C_2(\lambda)}
\frac{a_N-e^{-\sigma N C_2(\lambda)}}{1-a_N}
q_{N,\lambda}.}
\tag{5}
\]

Every summand on the second line of (5) is nonnegative. The adjoint is absent, and the higher representations are debits from the unknown singlet norm.

This sign is decisive for a lower-bound attempt. A lower bound on one of those non-singlet norms increases a known debit; it does not supply a positive contribution to the certificate. An upper bound on their whole sum is useful, but a positive value must still come from the completed two-time difference or from an independent singlet input.

The first physical scalar coefficient supplies a simple exact check of the mechanism. At \(a=(1,0,0,0)\), the unintegrated coefficient is exactly \(\chi_{\mathrm{adj}}\), while the SU singlet coefficient vanishes. For this one coefficient block,

\[
F_N(T)=e^{-TN^2},\qquad Z_N=0,\qquad D_N(T,\sigma)=0.
\tag{6}
\]

This is an actual coefficient of the original array, not an independently chosen spectral measure. It is a fixed-charge example and has no implication by itself for an interior quadratic-charge entropy. It shows why an adjoint heat lower signal is eliminated rather than converted into a singlet lower signal.

## The next Casimir level

For a dominant root-lattice weight, let

\[
k=\sum_{\lambda_i>0}\lambda_i.
\]

The bound \(C_2\ge Nk/2\) and the fixed-bipartition formula were proved in [heat-singlet-asymptotic.md](heat-singlet-asymptotic.md). They imply, for every \(N\ge6\),

\[
\boxed{C_2(\lambda)>N\quad\Longrightarrow\quad C_2(\lambda)\ge2N-2.}
\tag{7}
\]

Indeed, \(k=1\) gives only the adjoint. At \(k=2\), the bipartition formula has minimum \(2N-2\), attained by \(\mu=\nu=(1,1)\). At \(k=3\), it is at least \(3N-6\ge2N-2\). For \(k\ge4\), the general bound gives \(C_2\ge2N\). The bipartition formulas for \(k\le3\) are valid at \(N\ge6\), so these cases exhaust every representation. The highest weight \((1,1,0,\ldots,0,-1,-1)\) attains (7).

Using (7) in (5) proves the finite-rank error bound

\[
\boxed{
0\le Z_N-D_N(T,\sigma)
\le\frac{e^{-\sigma n}}{1-e^{-\sigma n}}
e^{-TN(2N-2)}Q_N,
\qquad N\ge6.}
\tag{8}
\]

If \(Q_N\le P_Ne^{Bn}\) is the explicit complete-source Gaussian bound of the compression note, then

\[
0\le Z_N-D_N(T,\sigma)
\le\frac{P_N}{1-e^{-\sigma n}}
\exp\{n(B-2T-\sigma)+2TN\}.
\tag{9}
\]

Here \(P_N=(1+\sqrt{\pi n/(2\kappa)})^4\) is polynomial in rank. Thus \(2T+\sigma>B\) makes the two-time estimator exponentially accurate absolutely, through every sufficiently large integer rank. It may use smaller heat times than the elementary single-time bound because the first nontrivial representation has been canceled exactly.

Absolute precision is not a positive entropy statement. An estimator exponentially close to an exponentially small norm can remain exponentially small.

## A finite-rank correlation criterion

Because the Gaussian sum includes the exact vacuum coefficient \(c_N(0)=1\), one has \(F_N(T)>0\). Define its normalized spectral measure and mean Casimir by

\[
\mathbb P_{N,T}(\lambda)
=\frac{e^{-TN C_2(\lambda)}q_{N,\lambda}}{F_N(T)},
\qquad
\mathfrak e_N(T)
=\frac1N\sum_\lambda C_2(\lambda)\mathbb P_{N,T}(\lambda).
\tag{10}
\]

The gap \(C_2/N\ge1\) on every non-singlet representation gives

\[
\boxed{
Z_N\ge F_N(T)\max\{0,1-\mathfrak e_N(T)\}.}
\tag{11}
\]

For \(T>0\), differentiation of the positive convergent sum is legitimate and yields

\[
\mathfrak e_N(T)
=-\frac1{N^2}\partial_T\log F_N(T)
=-2\partial_T\left[\frac1{2N^2}\log F_N(T)\right].
\tag{12}
\]

Thus an actual all-rank estimate \(\mathfrak e_N(T)\le1-\delta_N\), with \(\delta_N>0\) and \(\log\delta_N=o(N^2)\), transfers any positive lower pressure of the completed heat norm to the singlet. This is a finite-rank estimate; it does not interchange differentiation and a large-rank limit.

The equivalent two-time ratio is

\[
R_N(T,\sigma)
=\frac{F_N(T+\sigma)}{F_N(T)}
=\mathbb E_{N,T}e^{-\sigma N C_2}.
\]

The certificate reads

\[
\frac{Z_N}{F_N(T)}
\ge\max\left\{0,\frac{R_N(T,\sigma)-e^{-\sigma N^2}}
{1-e^{-\sigma N^2}}\right\}.
\tag{13}
\]

The strict comparison in (13) is additional information. Positivity, monotonicity, and log convexity of the heat norm do not imply it. In the actual adjoint coefficient block (6), the ratio is exactly its threshold at every heat time. For a pure higher representation it would be below that threshold.

## What strong heat does establish

The mean-Casimir condition can be forced at sufficiently large heat time using only the known vacuum. This separates it from the missing amplitude estimate.

Since \(Z_N\ge e^{-2\kappa n|\alpha|^2}\), and since \(y e^{-Tny}\) decreases on \(y\ge1\) whenever \(Tn\ge1\),

\[
\begin{aligned}
\mathfrak e_N(T)
&\le\frac{e^{-Tn}Q_N}{Z_N}\\
&\le P_N\exp\{n[B+2\kappa|\alpha|^2-T]\}.
\end{aligned}
\tag{14}
\]

Therefore, choosing \(T>B+2\kappa|\alpha|^2+\eta\) makes \(\mathfrak e_N(T)\) exponentially small. The singlet then carries almost all of the heat norm by (11). The lower amplitude supplied by the same argument is still only

\[
F_N(T)\ge Z_N\ge e^{-2\kappa n|\alpha|^2},
\tag{15}
\]

which has no positive added-one pressure. The filter has selected the desired representation, but no macroscopic number of surviving signed coefficients has been demonstrated.

This also explains the danger of using two separate leading estimates when the adjoint dominates both heat times. Writing

\[
F_N(T)=Z_N+e^{-TN^2}q_{N,\mathrm{adj}}+F_N^{>\mathrm{adj}}(T),
\]

the same large adjoint amplitude appears at both times and cancels in (4). Relative errors \(o(1)\) on those two large terms need not resolve a smaller exponential singlet signal. One must retain their common amplitude exactly, as in (5), or control the completed difference to the required absolute exponential precision. The sharper debit bound (9) handles the higher representation remainder; it does not determine the singlet amplitude.

## Exact missing estimate

At the dressed benchmark \(\alpha_*=(5,3,3,0)\), the desired local entropy is \(S_*=\pi\sqrt{15}/2\). A useful completion of this route would establish, for arbitrarily large fixed \(\kappa\), an all-rank lower bound

\[
\liminf_N\frac1{2N^2}\log F_N(T_\kappa)
\ge S_*-\varepsilon(\kappa),
\qquad \varepsilon(\kappa)\longrightarrow0,
\tag{16}
\]

at heat strengths where either (11) has a subexponential margin or the explicit non-singlet leakage is negligible. The existing bounds provide the latter control. They do not provide (16).

The equivalent missing signed input is a positive lower value of the completed two-time numerator in (4), after the common adjoint amplitude is canceled and the higher-sector debit is controlled by (9). A large positive non-singlet spectral weight, a positive gauge-diagonal replica trace, or a low-temperature nonzero grand-canonical value cannot replace that input.

This investigation therefore does not establish a new dressed open-phase equality or a benchmark lower bound. Its concrete result is the exact adjoint-null structure, the next-Casimir error bound, and the separation between an achievable correlation condition and the still-missing positive singlet amplitude. All statements retain the complete physical source and four-charge Gaussian norm.
