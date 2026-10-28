# Macdonald assembly and the antipodal index

Date: 2026-10-28. Status: analytic derivation, awaiting independent review. The original local dressed-entropy equality remains unresolved. No numerical calculation was used.

The complete original index admits a family of positive Macdonald rank operators with an auxiliary real parameter. On the negative real scalar interval their norms are bounded independently of gauge rank and partition degree. This gives a uniform, nonzero limit of the complete scalar-normalized index at the antipodal regulator, separately for even and odd ranks. It strengthens the previous antipodal upper bound by excluding eventual zeros on independent complex transverse neighborhoods. It does not yet control a scalar phase arc or provide a coefficient lower bound.

## Exact reference

Keep the original independent variables \((x,u,v,p)\), the balance relation \(q=xuv/p\), and the complete physical functions

\[
K_m=\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad h_m=1-K_m,
\qquad f_m=1-(1-x^m)K_m.
\tag{1}
\]

Choose an auxiliary real number \(0<s<1\), independent of every physical fugacity. Define

\[
b_m=\frac{x^m-s^m}{1-s^m},\qquad
a_m=\frac{1-x^m}{1-s^m},\qquad
H_m=1-(1-s^m)K_m=s^m+(1-s^m)h_m,
\qquad g_m=a_mH_m.
\tag{2}
\]

Then \(f_m=b_m+g_m\) exactly. The reference \(b_m\) includes a scalar and one vector derivative sector. It is used only as an exact algebraic reference; setting an original physical variable equal to \(s\) is unnecessary.

Write

\[
D_N(x)=\prod_{j=2}^N(1-x^j),\qquad
R_N(s,x)=\frac{(sx;s)_\infty}{(sx^N;s)_\infty},\qquad
G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{3}
\]

The Macdonald constant-term formula evaluates the complete interacting reference as

\[
Z_N^{\mathrm{ref}}(s,x)
=\int_{SU(N)}\exp\left[\sum_{m\ge1}\frac{b_m}{m}
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)\right]dU
=\prod_{j=2}^N\frac{(s x^{j-1};s)_\infty}{(x^j;s)_\infty}
=\frac{R_N(s,x)}{D_N(x)}.
\tag{4}
\]

The last equality follows by extracting \(1-x^j\) from each denominator and telescoping in \(j\). In particular, it retains the original \(SU(N)\) subtraction.

The standard finite and stable Macdonald norm formulas are the only representation-theoretic input here. They are recorded in [Atai–Hallnäs–Langmann, Section 2.1, equations (12), (18), and (27)](https://doi.org/10.1007/s00220-021-04166-z), with the ordinary Macdonald parameters specialized to \((s,x)\). The trace construction and negative-parameter bound below are deductions from these formulas.

## Positive rank operator

For real \(-1<x<1\), give the symmetric-function ring the positive inner product

\[
\langle p_\nu,p_\mu\rangle_{s,x}
=\delta_{\nu\mu}z_\nu\prod_{m\ge1}a_m^{-\nu_m},
\qquad z_\nu=\prod_m m^{\nu_m}\nu_m!.
\tag{5}
\]

Both \(1-s^m\) and \(1-x^m\) are positive. Macdonald polynomials \(P_\lambda(\cdot;s,x)\) therefore give an orthogonal basis also when \(x<0\). The usual formulas extend to this interval without crossing a denominator zero; equivalently, the finite gauge measure in (4) is positive there.

In the orthonormal Macdonald basis, define

\[
C_N(s,x)e_\lambda=
\begin{cases}
d_{N,\lambda}(s,x)e_\lambda,&\ell(\lambda)\le N,\\
0,&\ell(\lambda)>N,
\end{cases}
\]
\[
d_{N,\lambda}(s,x)
=\prod_{(i,j)\in\lambda}
\frac{1-s^{j-1}x^{N-i+1}}{1-s^jx^{N-i}}.
\tag{6}
\]

This is the ratio of the normalized finite-rank norm to the stable norm. All its nonzero eigenvalues are positive. At \(s=0\), (6) reduces to the Hall–Littlewood length weight from [extensive-trace.md](extensive-trace.md).

Let \(T_H p_\nu=H_\nu p_\nu\), with \(H_\nu=\prod_mH_m^{\nu_m}\). Expanding the complete regular-source exponential in power sums and using the finite norm gives

\[
\boxed{
D_N(x)\mathcal I_N(x,u,v,p)
=R_N(s,x)e^{-G}\operatorname{Tr}\bigl(C_N(s,x)T_H\bigr).
}
\tag{7}
\]

In particular, if \(e_\nu\) is the normalized power-sum basis and

\[
k_{N,\nu}(s,x)=\langle e_\nu,C_N(s,x)e_\nu\rangle_{s,x},
\]

then the exact occupation expansion is

\[
D_N(x)\mathcal I_N
=R_N(s,x)e^{-G}\sum_\nu k_{N,\nu}(s,x)H_\nu.
\tag{8}
\]

Indeed the coefficient of \(|p_\nu(U)|^2\) in the source exponential is \(a_\nu H_\nu/z_\nu\), while its stable squared norm is \(z_\nu/a_\nu\). This proves (7)–(8) directly and fixes their normalization. The singlet exponential is \(e^{-G}\), not an omitted abelian factor. The identities may first be read with a source marker near zero; they converge absolutely under the activity condition used below.

For \(s\le x<1\), every factor in (6) is at most one, so

\[
0\le C_N(s,x)\le\mathbf1.
\tag{9}
\]

There is a rank-independent bound on the negative interval as well. Put

\[
\mathcal K_s=\prod_{j\ge1}\frac{1+s^{j-1}}{1-s^j}
=2\frac{(-s;s)_\infty}{(s;s)_\infty}<\infty.
\tag{10}
\]

Then

\[
\boxed{
0\le C_N(s,-r)\le\mathcal K_s\mathbf1,
\qquad s\le r<1,quad N\ge1.
}
\tag{11}
\]

To prove (11), organize (6) by columns. In column \(j\), set \(A=s^{j-1}\). Its factors are

\[
F_k=\frac{1-A(-r)^k}{1-sA(-r)^{k-1}},
\qquad k=N,N-1,\ldots,N-\lambda'_j+1.
\]

An unpaired even \(k\) has \(F_k\le1\). Pair every odd \(k\ge3\) with the following even index \(k-1\). The difference between the denominator and numerator of this pair is

\[
\begin{aligned}
&(1-sAr^{k-1})(1+sAr^{k-2})
 -(1+Ar^k)(1-Ar^{k-1})\\
&\qquad=A(1-r)r^{k-2}(s+r)
       +A^2r^{2k-3}(r^2-s^2)\ge0.
\end{aligned}
\tag{12}
\]

Hence each paired factor is at most one. At most one odd factor remains in the column, and it is at most \((1+A)/(1-sA)\). Multiplying these bounds over columns proves (11). No bound on partition size is imposed.

Replacing any collection of Macdonald eigenvalues by zero preserves (9) or (11). Thus the same upper estimate holds after arbitrary selections of complete Macdonald rank layers. These are the layers of the present reference; they are not silently identified with the earlier Hall–Littlewood Newton layers.

## Complete trace bound

Suppose throughout a parameter set that

\[
|H_m|\le A_m,\qquad
\sup_m A_m<1,\qquad \sum_m A_m<\infty.
\tag{13}
\]

Here the capital \(A_m\) is an activity majorant, distinct from the metric factor \(a_m\) in (2). Equations (8) and (11) imply

\[
\left|D_N(x)\mathcal I_N\right|
\le \frac{\mathcal K_s^2}{2}
\exp\left[\frac{2}{1-s}\sum_m\frac{A_m}{m}\right]
\prod_m(1-A_m)^{-1}
\tag{14}
\]

for \(x=-r\), \(s\le r<1\). We used the elementary uniform bound

\[
\frac{2}{\mathcal K_s}\le |R_N(s,x)|\le\frac{\mathcal K_s}{2}
\qquad (|x|\le1).
\tag{15}
\]

All quantities on the right of (14) are independent of gauge rank. The same proof works on the positive interval with the smaller operator constant in (9).

At \(x_N=-e^{-\tau/N^2}\), the complete scalar factor obeys

\[
\left|\log D_N(x_N)\right|=O_\tau(N\log(N+1)).
\tag{16}
\]

For example, odd factors lie between one and two, while the reciprocals of even factors are bounded by the usual factorial estimate for \(\prod_{k\le N/2}(1-e^{-2\tau k/N^2})^{-1}\). Thus (14) gives upper pressure zero. The next result supplies the nonvanishing that this bound alone lacks.

## Nonzero antipodal limit

Let \(\mathcal U\) be a compact set of independent complex triples \((u,v,p)\), with \(p\ne0\) and

\[
|u|,\ |v|,\ |p|,\ |uv/p|\le t<1.
\tag{17}
\]

Fix \(s\in(0,1)\), and assume (13) uniformly for \(x=x_N\), every sufficiently large integer rank, and \((u,v,p)\in\mathcal U\). Set

\[
q_*=-uv/p,\qquad
K_m^*=\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q_*^m)},
\qquad h_m^*=1-K_m^*.
\tag{18}
\]

Then the complete original normalized index has the uniform limits

\[
\boxed{
\begin{aligned}
\lim_{\substack{N\to\infty\\N\ \mathrm{even}}}
D_N(x_N)\mathcal I_N(x_N,u,v,p)
&=\exp\left[-2\sum_{\substack{m\ge1\\m\ \mathrm{odd}}}
\frac{h_m^*}{m}\right],\\
\lim_{\substack{N\to\infty\\N\ \mathrm{odd}}}
D_N(x_N)\mathcal I_N(x_N,u,v,p)
&=1.
\end{aligned}
}
\tag{19}
\]

Both limits are nonzero. They are independent of the auxiliary parameter \(s\).

For the proof, first restrict to a fixed symmetric-function degree \(d\). The number of partitions in this block is fixed as \(N\) grows. If \(N\) is even, every nonempty partition has the box \((1,1)\), whose numerator factor in (6) is \(1-r_N^N=O_\tau(N^{-1})\). All other factors in that fixed block have finite limits and nonzero denominators. Every nonvacuum eigenvalue therefore tends to zero. The degree-zero trace is one.

If \(N\) is odd, every partition of length at least two has the box \((2,1)\), with numerator \(1-r_N^{N-1}=O_\tau(N^{-1})\). Only the one-row partition \((d)\) can survive in degree \(d\).

Write

\[
B_d(s,x)=\frac{(x;s)_d}{(s;s)_d},\qquad
Q_{(d)}=B_dP_{(d)}.
\]

The stable one-row generating identity and norm are

\[
\sum_{d\ge0}Q_{(d)}z^d
=\exp\left(\sum_{m\ge1}\frac{a_mp_mz^m}{m}\right),
\qquad \|Q_{(d)}\|_{s,x}^2=B_d(s,x).
\tag{20}
\]

Consequently the exact one-row contribution to the trace in degree \(d\) is

\[
\frac{d_{N,(d)}(s,x)}{B_d(s,x)}
[z^d]\exp\left(\sum_{m\ge1}\frac{a_mH_mz^m}{m}\right).
\tag{21}
\]

At odd \(N\), \(x=x_N\), the ratio in front tends to one: both its numerator and denominator tend to \((-1;s)_d/(s;s)_d\). Moreover,

\[
a_m\longrightarrow
\begin{cases}2/(1-s^m),&m\ \mathrm{odd},\\0,&m\ \mathrm{even}.
\end{cases}
\]

The sum of the limiting one-row contributions is therefore \(e^{G_*}\), where

\[
G_*=2\sum_{m\ \mathrm{odd}}
\frac{H_m^*}{m(1-s^m)}.
\tag{22}
\]

This fixed-degree argument does not assume a nonsingular change of basis at \(x=-1\). The finite-rank eigenvalue bounds remove the unwanted subspace, and (20) computes the surviving row directly.

To pass from fixed degree to the complete trace, use (11) in the normalized power-sum basis. The absolute contribution above degree \(D\) is at most

\[
\mathcal K_s\sum_{|\nu|>D}A_\nu.
\tag{23}
\]

The full sum is \(\prod_m(1-A_m)^{-1}<\infty\), so (23) tends to zero uniformly in rank and the physical parameters. This retains the complete source and every partition before taking the limit.

Finally, \(G\to G_*\), while

\[
R_N(s,x_N)\longrightarrow
\begin{cases}
(-s;s)_\infty/(s;s)_\infty,&N\ \mathrm{even},\\
1,&N\ \mathrm{odd}.
\end{cases}
\]

At even rank, use \(H_m^*=s^m+(1-s^m)h_m^*\) and

\[
\log\frac{(-s;s)_\infty}{(s;s)_\infty}
=2\sum_{m\ \mathrm{odd}}\frac{s^m}{m(1-s^m)}
\]

to obtain the first line of (19). At odd rank, the surviving row sum \(e^{G_*}\) cancels the full singlet exponential, giving the second line. This proves (19).

Uniform convergence on a compact set, together with the nonzero limiting functions, bounds \(|D_N\mathcal I_N|\) above and below by positive constants there for all sufficiently large ranks. Combining this with (16) gives the all-integer-rank statement

\[
\boxed{
\sup_{(u,v,p)\in\mathcal U}
\left|N^{-2}\log|\mathcal I_N(x_N,u,v,p)|\right|
\longrightarrow0.
}
\tag{24}
\]

Thus zeros are eventually absent on these compact complex transverse sets. This is stronger than an added-one upper pressure estimate.

## The transverse domain

The union of the available auxiliary-parameter domains has a simple description. In the strict physical transverse chamber (17), define

\[
\mathcal A^-=
\{(u,v,p):\operatorname{Re}K_m^*>0\text{ for every }m\ge1\}.
\tag{25}
\]

Every compact subset of \(\mathcal A^-\) admits one fixed \(s\in(0,1)\) and one summable majorant satisfying (13) at all sufficiently large antipodal-regulator ranks. Thus (19)–(24) hold locally uniformly throughout \(\mathcal A^-\).

Here is the elementary argument. Uniform strict fugacity bounds imply \(K_m^*=1+O_t(t^m)\). For sufficiently large \(m\), the points \(K_m^*\) lie in the disk \(|K-1|<1/8\), where

\[
|1-\epsilon K|<1\qquad(0<\epsilon\le1).
\]

For the remaining finitely many modes, compactness and (25) give positive lower bounds for \(\operatorname{Re}K_m^*\). The exact condition

\[
|1-\epsilon K|^2<1
\quad\Longleftrightarrow\quad
0<\epsilon<\frac{2\operatorname{Re}K}{|K|^2}
\tag{26}
\]

then holds with \(\epsilon=1-s^m\) once \(s\) is sufficiently close to one. All finitely many activities have a common strict margin. Their large-mode tail is bounded by

\[
|H_m|\le s^m+C_t t^m,
\tag{27}
\]

also uniformly for \(x_N\) close to \(-1\). Equations (26)–(27) construct the required majorant. Conversely, \(|H_m^*|<1\) for any real auxiliary \(s\) forces \(\operatorname{Re}K_m^*>0\), so this reference family cannot cross an accretivity failure.

Every real transverse point satisfying \(|u|,|v|,|p|,|uv/p|<1\), \(p\ne0\), lies in \(\mathcal A^-\), because every factor in (18) is positive. Hence the result includes independent complex neighborhoods of all such real points, rather than only a neighborhood of the Schur center. The old Hall–Littlewood criterion \(|h_m^*|<1\) requires \(K_m^*\) to lie in the disk centered at one with radius one; (25) is a larger domain.

For example, at \(u=v=0\) and real \(p=s_0\in(1/2,1)\), the first Hall–Littlewood activity has modulus \(s_0/(1-s_0)>1\). Choosing the auxiliary parameter \(s=s_0\) instead gives \(H_m=0\) for every mode. Independent sufficiently small complex perturbations of \(u,v,p\) therefore satisfy (13). Nonzero perturbations keep all physical fugacities inside the original chamber. This example demonstrates a strict enlargement of the earlier trace criterion; it is not an entropy counterexample.

## Scope of the contraction

The new bound contracts the completely assembled physical source. It does not establish positivity of ordinary flavor multiplicities, physical cohomology, or original signed coefficients. The mixed virtual flavor slice in [flavor-character.md](flavor-character.md) is unchanged.

It also does not automatically preserve the original insertion cutoff. If the earlier marker \(w\) multiplies \((1-x^m)h_m\) once per insertion, then the activities in the present reference become

\[
H_m(w)=s^m+(1-s^m)w h_m.
\tag{28}
\]

Their supremum on \(|w|\le w_0\) is \(s^m+(1-s^m)w_0|h_m|\). Requiring this to be below one again requires \(w_0|h_m|<1\). Thus the larger domain at \(w=1\) uses cancellations between the original insertion orders; it cannot be assigned separately to their extensive tail by the old marker argument.

Likewise, a positive-width scalar phase arc is not supplied by (19). The proof uses a positive metric at real \(x\), and that metric is unavailable at general complex scalar phase. A zero-measure real slice alone cannot be removed from, or used as a lower bound for, the original four-phase coefficient integral. The separate phase-box upper bound in [real-phase-exclusion.md](real-phase-exclusion.md) remains the available scalar-arc result. The present nonzero limit refines the assembled trace on its central slice and identifies exactly how the even and odd rank sectors cancel their auxiliary reference.

## Cohomological comparison

The algebraic search also checked two tempting routes against existing evidence. Kostant separation and the scalar half-BPS denominator are already established in the old [scalar-module.md](../../n4-sym-index-dressed-entropy/work/scalar-module.md); the actual numerator can reach degree \(\Theta(N^3)\) at quadratic transverse charge, so that factorization does not give a local dressing plateau. Disjoint quantum-plane Koszul contractions are already established in the old [resolved-letter-majorant-35.md](../../n4-sym-index-dressed-entropy/work/resolved-letter-majorant-35.md); their retained cancellations yield an upper model, not positivity of the index.

The separate new [physical-cohomology note](physical-cohomology-obstruction.md) derives an exact charge-conjugation-twined integral and exhibits an actual cancellation between its two protected sectors at fixed charge for every \(N\ge3\). It also records classical discriminant torsion with scalar degree \(N(N-1)\), already a macroscopic displacement. These mechanisms do not furnish a signed coefficient lower bound. The Macdonald identity above is an alternative exact assembly that avoids an unsigned replacement and proves the nonvanishing statement (24), while leaving the original local entropy question open.
