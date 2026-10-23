# Competing scalar wall and polygon pressure hierarchy

Date: 2026-10-23. The complete physical highest-polygon pressures decrease strictly with cyclotomic order on the attractive real parameter region. Consequently every order \(d\ge3\) has a strict pressure gap below the antipodal highest coefficient. A uniform version of this numerical pressure gap persists on a fixed complex neighborhood.

The exact charge-filter calculation in [the cyclotomic annihilator](double-scalar-cyclotomic-annihilator-32.md) shows what this gap would accomplish if it extended to the actual remaining wall assembly: finitely many, or \(o(N)\) orders, can be annihilated within a shrinking intensive scalar-charge window at subquadratic coefficient cost. Existing full-normal estimates establish that prerequisite only for the antipodal component. The present note keeps the original physical source and identifies the precise missing estimate; it does not infer a full-residue gap from a highest-coefficient gap.

## Physical pressure hierarchy

Fix \(a\ge1\) and real parameters

\[
0<p,q<1,\qquad u>1,\qquad qu<p^{2a}.
\tag{1}
\]

Retain the exclusion of other simultaneous physical divisor coincidences used in [the completed cyclotomic current](double-scalar-cyclotomic-theta-current.md). At the scalar wall \(t=p^{-a}\omega\), where \(\omega\) has primitive order \(d\), the highest coefficient for ranks \(N=dm\) has the exact physical powered-polygon pressure proved in [polygon pressure](double-scalar-polygon-pressure.md):

\[
s_d=a\log u+
\frac1d\sum_{j=1}^a
\log\frac{\theta(p^{dj}/u^d;q^d)}{\theta(p^{dj};q^d)}.
\tag{2}
\]

This includes the full gamma telescope and original polygon activity. At every fixed \(d\), that activity and the factorial normalization are subquadratic in rank. The same highest coefficient applies with the original diffuse binomial filter, because the filter is exactly one on its complete original-slot polygon alphabet. This paragraph makes no assertion about lower normal coefficients or about growing \(d\).

Expanding the theta products, define for real \(r>0\)

\[
f_j(r)=
\frac{(1-u^{-r})\bigl[p^{jr}-(qu/p^j)^r\bigr]}
{r(1-q^r)}.
\tag{3}
\]

The convergent expansion of the exact pressure is

\[
s_d=a\log u+\sum_{j=1}^a\sum_{n\ge1}f_j(dn).
\tag{4}
\]

Every summand is positive under (1). More strongly, each \(f_j(r)\) strictly decreases in \(r\). To prove this, put

\[
A=\frac{\log u}{2},\qquad
B_j=\frac12\log\frac{p^{2j}}{qu},\qquad
C=-\frac{\log q}{2}.
\tag{5}
\]

Then \(A,B_j>0\) and \(C-A-B_j=-j\log p>0\). Direct substitution gives

\[
\begin{aligned}
f_j(r)
&=\frac{2\sinh(Ar)\sinh(B_jr)}{r\sinh(Cr)}\\
&=2\,
\frac{\sinh((A+B_j)r)}{\sinh(Cr)}\,
\frac1{r\coth(Ar)+r\coth(B_jr)}.
\end{aligned}
\tag{6}
\]

The first ratio in the final line strictly decreases: its logarithmic derivative is

\[
(A+B_j)\coth((A+B_j)r)-C\coth(Cr)<0,
\]

because \(x\mapsto x\coth x\) strictly increases for \(x>0\). The denominator of the second factor strictly increases, since

\[
\frac{d}{dr}[r\coth(br)]
=\coth(br)-br\,\operatorname{csch}^2(br)>0
\quad(b>0).
\]

Both factors in (6) are positive, proving the claim. Termwise comparison in the absolutely convergent series (4) now proves

\[
\boxed{
s_2>s_3>s_4>\cdots>a\log u,
\qquad
s_d\le s_2-\Delta\quad(d\ge3),\qquad
\Delta=s_2-s_3>0.
}
\tag{7}
\]

There is also an explicit uniform tail. From (3),

\[
0<f_j(dn)
\le\frac{p^{jdn}}{dn(1-q^{dn})}
\le\frac{p^{dn}}{dn(1-q^d)}.
\]

Consequently

\[
\boxed{
0<s_d-a\log u
\le\frac{-a\log(1-p^d)}{d(1-q^d)}
\le\frac{a p^d}{d(1-q^d)(1-p^d)}.
}
\tag{8}
\]

This is a hierarchy of the actual physical polygon pressures, rather than a comparison of absolute replacement kernels.

## Uniform complex pressure gap

Fix a real base point in (1) and use a small complex neighborhood with a fixed branch of \(\log u\). Equation (4) defines holomorphic numbers \(\mathscr s_d\) by the same normally convergent series. On a sufficiently small compact neighborhood, choose constants

\[
|q|\le q_*<1,\qquad |u|>1,\qquad
\max_{1\le j\le a}
\left\{|p|^j,\left|\frac{qu}{p^j}\right|\right\}
\le\rho<1.
\tag{9}
\]

The direct complex bound on (3) gives

\[
\boxed{
|\mathscr s_d-a\log u|
\le\frac{4a\rho^d}{d(1-q_*^d)(1-\rho^d)}.
}
\tag{10}
\]

Choose a fixed order cutoff so that this tail is smaller than a fixed fraction of the base-point gap. Continuity preserves the finitely many remaining gaps after shrinking the neighborhood. Therefore there is \(\delta>0\) such that

\[
\operatorname{Re}\mathscr s_d
\le\operatorname{Re}\mathscr s_2-\delta
\qquad(d\ge3)
\tag{11}
\]

throughout that neighborhood. For each fixed \(d\), the existing complex saddle identifies \(\operatorname{Re}\mathscr s_d\) with the corresponding highest-coefficient rate on its saddle neighborhood. Formula (11) itself is uniform as a statement about these analytic pressure numbers. It does not establish a common saddle neighborhood for every \(d\), or a rank-uniform activity estimate when \(d\) grows with \(N\).

## Exact charge isolation and its physical weight

At one fixed nome depth put \(r=p^{-a}\). A pole at \(t=r\omega\) of order at most \(m_d=\lfloor N/d\rfloor\) contributes an actual signed scalar residue of the form

\[
R_{d,\omega,N}(k)=r^{-k}\omega^{-k}P_{d,\omega,N}(k),
\qquad \deg P_{d,\omega,N}<m_d.
\tag{12}
\]

The polynomial contains all required normal contractions and the actual Laurent weight has been displayed. If several physical currents meet the same scalar wall, their incidences must first be summed into the polynomial at that wall. A charge filter cannot separate two contributions with the same frequency.

The exact finite product for all possible root frequencies is

\[
\prod_{d\le N}\Phi_d(z)^{\lfloor N/d\rfloor}
=\prod_{j=1}^N(z^j-1).
\tag{13}
\]

Writing \(m=\lfloor N/2\rfloor\), remove the antipodal factor:

\[
Q_N(z)=\frac{\prod_{j=1}^N(z^j-1)}{(z+1)^m},
\qquad
L_N=\deg Q_N=\frac{N(N+1)}2-m.
\tag{14}
\]

For the stripped sequence \(S_N(k)=r^k\sum R_{d,\omega,N}(k)\), \(Q_N(E)\), with \(Ef(k)=f(k+1)\), kills every other listed frequency with the full allowed polynomial multiplicity. Its target normalization is unusually favorable:

\[
|Q_N(-1)|=2^N m!,\qquad
\left\|\frac{Q_N}{Q_N(-1)}\right\|_{\ell^1}=1.
\tag{15}
\]

Indeed, \(Q_N(-z)/Q_N(-1)\) is a product of the probability-generating polynomials \((1+z^j)/2\) for odd \(j\) and \((1+\cdots+z^{j-1})/j\) for even \(j\). The additional difference \((E+1)^{m-1}\) extracts the highest antipodal polynomial coefficient, with coefficient norm at most \(2^{m-1}\) and total charge diameter \(N(N+1)/2-1\).

The norm-one assertion is for the stripped sequence. For the actual weighted sequence \(R_N(k)=r^{-k}S_N(k)\), the exact operator relation is

\[
Q(E)S_N(k)=r^kQ(rE)R_N(k).
\tag{16}
\]

Thus restoring the original Cauchy weight costs at most a fixed exponential per unit charge shift. This remains subquadratic over \(o(N^2)\) shifts; it can be quadratic over the complete range (14). At a real base point \(r>1\), the centered normalized filter already has

\[
\log\left[
r^{-L_N/2}\frac{|Q_N(-r)|}{|Q_N(-1)|}
\right]
=\frac{N^2}{4}\log r+O(N\log N).
\tag{17}
\]

To see (17), each factor in (14) is dominated by its highest power at fixed \(r>1\), with a summable logarithmic error, so \(\log|Q_N(-r)|=L_N\log r+O(N)\). Equation (15) supplies the remaining \(O(N\log N)\) normalization. Centering therefore does not make the full weighted filter subquadratic.

The complete filter has quadratic charge diameter even before this weight is restored. It gives no direct lower bound in every shrinking intensive charge window. Truncating its concentrated coefficients is insufficient without a pressure estimate: its centered coefficient variance is \(N^3/18+O(N^2)\), but any truncation to width \(o(N^2)\) discards at least \(e^{-O(N)}\) coefficient mass. The detailed exact calculation is in [the annihilator note](double-scalar-cyclotomic-annihilator-32.md).

## The sufficient low-order route

If only orders \(d\le D_N\) need exact annihilation, use

\[
Q_{N,D_N}(z)
=\prod_{\substack{d\le D_N\\d\ne2}}
\Phi_d(z)^{\lfloor N/d\rfloor}.
\tag{18}
\]

Its degree is at most \(ND_N\). Since \(\Phi_d(-1)\) is a nonzero integer for \(d\ne2\), the target-normalized coefficient norm is at most \(2^{ND_N}\). For \(D_N=o(N)\), the support, its restored radial-weight cost, and the additional antipodal finite difference all remain subquadratic. Fixed finitely many competing orders give an \(O(N)\) support and an \(e^{O(N)}\) cost.

Suppose an actual scalar contour identity has supplied all of the following: the antipodal aggregate has the nonzero leading coefficient used in [the signed scalar residue bound](double-scalar-signed-residue-charge-window-32.md); its other comparable-pressure terms have the finite frequency-polynomial form annihilated by (18); and the remaining physical terms, including their true incidences and remaining contour contribution, obey a uniform bound with rate at most \(\operatorname{Re}\mathscr s_2-\delta\) on every charge used by the filter. Then the subquadratic filter cost preserves that strict gap, and the exact highest-coefficient difference yields a matching lower bound for the assembled scalar-charge window.

This is a sufficient implication, not a claim that these three premises hold for the index. In particular, equation (7) verifies only the highest-polygon numerical gap. It does not verify the needed bound on the actual remainder in this implication.

## Why the known normal estimate does not supply that gap

The [source-retaining defect current](double-scalar-cyclotomic-defect-current-29.md) bounds the number of exposed original roots at normal order \(j\) by

\[
n\le\min(N,2dj).
\tag{19}
\]

The actual residue uses every order through \(j=\lfloor N/d\rfloor-1\). At this endpoint, (19) permits a macroscopic population of exposed roots, also for growing \(d\). The physical marginal still contains all defect–defect regular gamma factors and all defect–polygon cross factors. The [existing estimate](double-scalar-cyclotomic-normal-pressure-29.md) for these factors has the form \(e^{CNn}\); when \(n=\Theta(N)\), its logarithm is quadratic, and its constants have not been made uniform in \(d\). Replacing that marginal by the highest-polygon period would discard physical source terms.

Likewise, the complete cycle estimate retains the norm of the full original source. The cancellation that makes [the antipodal normal bound](double-scalar-complete-antipodal-residue-bound-31.md) sharp uses its special one-sided Toeplitz positivity. No counterpart for general \(d\) has been proved. The exact endpoint polynomial structure (12) does not turn its unknown coefficients into a pressure bound.

There are two further assembly requirements. The prior closed-current component is not yet identified with the complete original scalar continuation after all preceding walls, and companion captured-state currents may contribute at the same antipodal scalar wall. Other nome depths, mixed scalar divisors, and the coupled Abel remainder require their own actual incidence. None of these contributions is removed merely by listing the root frequencies in (13).

## Fixed-interval possibility

The quadratic width in (14) obstructs the direct shrinking-window argument, but it does not rule out every compactness use. A lower bound over a fixed intensive scalar interval could still be useful if the entire interval stayed inside the required physical charge region and the comparison entropy admitted a uniform strict gap there. Such a deduction must keep the varying original Cauchy weight, including the possible quadratic cost in (17). It would also require the actual scalar contour incidence, the aggregate antipodal coefficient, and the remaining three charge projections.

No such counterexample or full-index comparison follows at present. The new positive information is the strict physical hierarchy (7), its uniform analytic gap (11), and the precise cheap-isolation implication above. The next missing estimate is a pressure gap for the full signed higher-order wall assembly with its physical source retained.
