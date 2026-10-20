# Evaluation of the actual continuous period and source jet

Date: 2026-10-20. At the physical rank-three regulator \(\delta=\beta/9\), the elliptic-period and first-normal-jet formula gives

$$
\boxed{
\frac{\mathcal I_1^2}{6}\mathfrak T_C
=0.0077213863071594905370686042361188797262
+0.0006293282830070211518628281251667786638\,i
}
\tag{1}
$$

numerically. This calculation uses one elliptic period, four ordinary source-jet residues, explicit period-lift corrections, and eight scalar-reference torsion values. It does not evaluate the original two-dimensional integral or subtract its Hong--Liu sectors. Its result agrees to more than 35 significant digits with the independently certified complete-period difference in [the nonzero continuous-group result](finite-beta-rank-three-nonzero-continuous-group.md).

The formulas are exact. The actual simple-branching and isolation conditions are supplied by that result's Arb certificate. The period evaluation recorded here uses ordinary arbitrary-precision arithmetic and is not itself an interval enclosure. The deductions, including the geometric identification with the canonical continuous trace, await independent review.

## Coordinate and normalization

Use

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
L=-\beta-\frac{\pi i}{5},\qquad
p=e^L,\qquad
\omega=\frac{2\pi i}{L},\qquad
z=p^u.
\tag{2}
$$

The elliptic lattice in the \(u\)-coordinate is \(\mathbb Z+\omega\mathbb Z\). For numerical elliptic functions, its modular parameter is \(-\omega\), which has positive imaginary part. A shift \(u\mapsto u+1\) is the physical \(p\)-period, while \(u\mapsto u+\omega\) traverses the angular cycle.

For the rank-three source in these coordinates,

$$
\Omega=L^2W(P)W(Q)W(P-Q)\,dP\wedge dQ.
\tag{3}
$$

Thus the scalar reference norm is

$$
G(\lambda)=c_0\frac{(\lambda+1)^2}{\lambda},
\qquad
c_0=L^2C_0,
\qquad
C_0=\frac{
W(1/2)W(\omega/2)W(-(1+\omega)/2)
}{4}.
\tag{4}
$$

Here \(W(u)\) means the full physical gamma kernel at \(p^u\). The three arguments in (4) form the multiplier-one fiber, so the formula is the exact source norm. The physical trace normalization is \(\mathcal I_1^2/6\). Changing between these coordinates and period-\((1,\tau)\) coordinates preserves that trace; the factor \(L^2\) in (3) must change together with the derivatives.

The starting exact identity from [the period and jet calculation](finite-beta-continuous-period-jet.md) is

$$
\mathfrak T_C
=\mathfrak T_{\mathrm{ref}}
+\frac{2}{2\pi i}\int_{\mathcal A_E}\omega_E
-\sum_{p\in D}\operatorname{Res}_p j.
\tag{5}
$$

The new [scalar-reference torsion formula](finite-beta-scalar-reference-torsion.md) evaluates its first term:

$$
\boxed{
\mathfrak T_{\mathrm{ref}}
=-\frac13\sum_{q\in E[3]\setminus\{0\}}
\frac{G(\mathcal R(q))}{d(q)^2},
\qquad
d(q)=\partial_q\log\mathcal R(q).
}
\tag{6}
$$

The proof retains both exceptional roots in the special target direction \(f_2=0\); their finite contribution is essential. It also gives a quartic coefficient calculation for (6). The evaluator here directly uses the eight torsion points \((a+b\omega)/3\), with \(0\le a,b<3\) and \((a,b)\ne(0,0)\).

## Reduction of the six source jets

At a branch point, parameterize the two colliding inverse points by

$$
q_2=r+x,\qquad
\mathcal R(q_3)=\mathcal R(q_2),\qquad
q_3=r-x+O(x^2),\qquad
q_1=-q_2-q_3.
\tag{7}
$$

Write \(d_i=d(q_i)\), \(\ell_W=\log W\). Differentiation of the equal multiplier values gives

$$
\frac{dq_3}{dx}=\frac{d_2}{d_3},
\qquad
\frac{dq_1}{dx}=-\frac{d_2+d_3}{d_3},
\qquad
d_1(d_2+d_3)=-d_2d_3.
\tag{8}
$$

Substituting these identities into the exact adjunction and first-jet differentials gives a useful simplification:

$$
\boxed{
\alpha=\frac{G(\lambda)}{d_3}\,dx,
\qquad
j=
\frac{G(\lambda)
\bigl[\ell_W'(q_2)-\ell_W'(q_3)\bigr]}
{d_2d_3}\,dx.
}
\tag{9}
$$

No transverse derivative or limiting two-dimensional Jacobian remains in (9). At an ordinary critical point, equal local lifts therefore give

$$
A_r:=\operatorname{Res}\alpha
=-\frac{G(\mathcal R(r))}{d'(r)},
\qquad
J_r:=\operatorname{Res}j
=-\frac{2G(\mathcal R(r))\ell_W''(r)}{d'(r)^2}.
\tag{10}
$$

Inversion gives \(A_{-r}=-A_r\) and \(J_{-r}=J_r\), so only two distinct ordinary gamma second derivatives are needed.

There is a stronger simplification at the two physical bases. Let \(a\) denote the additive point represented by \(p/v\), and put

$$
\mathcal R(a+x)=c_a x^2(1+O(x)).
\tag{11}
$$

Both \(W(a+x)\) and \(W(-a+x)\) are analytic and nonzero. In (9), \(G=O(x^{-2})\), \(d_2d_3=O(x^{-2})\), and \(\ell_W'(q_2)-\ell_W'(q_3)=O(x)\). Hence \(j=O(x)\,dx\) and

$$
\boxed{J_a=J_{-a}=0}
\tag{12}
$$

in equal lifts. The adjunction residues are

$$
A_a=-\frac{c_0}{2c_a},
\qquad
A_{-a}=\frac{c_0}{2c_a}.
\tag{13}
$$

These vanishing source-jet residues do not authorize deleting the base points from the period bookkeeping.

To choose the physical period cell, write \(u=s\omega+t\), and take \(0\le s,t<1\). For each equal-lift companion \(Q_{\mathrm{nat}}=-2r\), choose its representative by adding \(n_r\) physical \(p\)-periods and an angular lattice period. The physical source character changes the residue by

$$
\boxed{J_r^{\mathrm{cell}}=J_r-n_rA_r.}
\tag{14}
$$

The angular shift has no source character. At the actual parameter, the ordering of the four ordinary critical points \(r_1,-r_1,r_2,-r_2\), followed by \(a,-a\), used in the recorded calculation gives

$$
(n_{r_1},n_{-r_1},n_{r_2},n_{-r_2},n_a,n_{-a})
=(-1,2,-2,3,1,0).
\tag{15}
$$

All six corrections in (14) are included in the final jet sum.

## Elliptic period

The evaluator uses the exact tangent-line realization

$$
\mathcal R(u)
=\frac{T(X)-Y}{T(X)+Y},
\qquad
X=\wp(u),\quad Y=\wp'(u),\quad
Y^2=4X^3-g_2X-g_3,\quad T(X)=mX+b.
\tag{16}
$$

At a chosen \(Q\), set \(\lambda=\mathcal R(Q)\), \(h=(1-\lambda)/(1+\lambda)\). The other two inverse points are obtained from the quadratic remaining after the known root \(X=\wp(Q)\) is divided out of

$$
4X^3-g_2X-g_3-h^2(mX+b)^2=0.
\tag{17}
$$

Their logarithmic derivatives determine the single-valued coefficient

$$
\boxed{\omega_E=-\frac{G(\lambda)}{d_2+d_3}\,dQ.}
\tag{18}
$$

The sum is symmetric in the two quadratic roots, so a square-root ordering does not alter (18). The physical period runs from \(Q_0=0.013\,\omega\) to \(Q_0+\omega\), on the lower edge of the chosen cell. Removable chart singularities are interpreted by meromorphic continuation.

The four ordinary critical points in the displayed modular representatives are

$$
\begin{aligned}
r_1&=0.106234291149001171169013077797
+1.40748682663426543028620698213\,i,\\
r_2&=-0.390721600529606410713692842742
+1.41371841227848303927440636076\,i,
\end{aligned}
\tag{19}
$$

and their negatives. Their small critical values are

$$
\begin{aligned}
\lambda_1&=-0.0009229944027131105370954271
-0.001654272749386692127657606\,i,\\
\lambda_2&=-0.0004813898460936556836854352
-0.001299721534059363787386789\,i,
\end{aligned}
\tag{20}
$$

with the other two values their reciprocals. These values are found from the exact quadratic critical-point equation, not from a discretized contour.

## Recorded evaluation

The [new evaluator](finite_beta_continuous_period_evaluation.py) retains 150 gamma-product terms and uses 45-digit arithmetic. It reuses the modular elliptic implementation in [the sheet-transport evaluator](finite_beta_rank_two_sheet_transport.py), whose 15 nonzero Fourier terms are evaluated at the very small modular nome. The period uses arbitrary-precision quadrature on 32 subdivisions. The [recorded output](finite_beta_continuous_period_evaluation.json) preserves the individual critical values, adjunction residues, natural source jets, integer period shifts, torsion residues, and all final components.

| Term in (5) | Recorded numerical value |
| --- | --- |
| \(\mathfrak T_{\mathrm{ref}}\) | \(0.0000257608011506682111396888374955551-0.0000257103961011804347675527587066216i\) |
| \(2(2\pi i)^{-1}\int_{\mathcal A_E}\omega_E\) | \(0.0001160857261528467433059156267598185-0.00000201217797525241842908941526289236i\) |
| \(\sum_D\operatorname{Res}j\) | \(0.0000404565159057710704441162363182192-0.0001070822944175830952133140538660410i\) |
| \(\mathfrak T_C\) | \(0.0001013900113977438840014882279371543+0.0000793597203411502420166718798965270i\) |

Multiplication by \(\mathcal I_1^2/6\), with

$$
\mathcal I_1
=-18.1992982494035290642315199518148
+5.45855106147607734587286496180181\,i,
\tag{21}
$$

gives (1). The six adjunction residues sum to approximately \(8.6\times10^{-50}-1.3\times10^{-49}i\) in this run, as required by the scalar elliptic residue theorem. This is a numerical consistency observation, not an independent interval estimate.

## Actual compact-curve hypothesis

The [actual-parameter certificate](finite-beta-rank-three-nonzero-continuous-group.md) establishes that all six ramification points of the degree-three multiplier are simple, their branch values are distinct, the eight nonzero three-torsion configurations are isolated, and the complete collision is isolated. These facts close the geometric hypotheses used by (5) at this parameter.

The ordered-fiber cover is a smooth compact genus-four curve. At an ordinary configuration with three distinct inverse points, all three \(d_i\) are nonzero and the Bethe differential has rank one with a nonzero normal coefficient. The reduced ideal is locally principal.

At a double fiber, take the labeling \(q_2=q_3=r\), \(q_1=s\), with \(r\) the simple ramification point and \(s\) the distinct simple inverse. Then \(d_2=d_3=0\), \(d_1\ne0\), and

$$
df_2=-d_1\,dQ\ne0.
\tag{22}
$$

On the smooth local curve \(f_2=0\), the implicit-function theorem determines \(q_1\) as the unique simple inverse with the same value as \(q_2\). The Abel sum of the full degree-three fiber forces \(q_3=-q_1-q_2\) to be its remaining inverse. Thus \(f_1\) vanishes identically on this local curve and \((f_1,f_2)=(f_2)\). Relabeling gives the other cases. A triple fiber is excluded by simple branching.

The six zero/pole base configurations use the known resolved chart \(u=w^2q\). At the finite physical target, one multiplier has nonzero derivative in \(q\). The exact continuous branch makes the other equation divisible by the first, so the common ideal is again the reduced curve ideal. These charts cover the finite-target arcs approaching those bases. Resolving away from this neighborhood does not change it.

The [rank-three support classification](finite-beta-rank-three-continuous-trace.md) leaves only the isolated torsion groups and the isolated complete collision besides this compact curve. The certified isolation separates them from \(C\); the collision source has zero trace. Consequently the actual component has the smooth, compact, isolated, reduced rank-one model required in (5). This argument uses the stated parameter certificate and the exact local equations, rather than assuming the compact hypothesis from the source norm alone.

The result is a finite-rank analytic mechanism and its independent numerical evaluation. It gives no estimate uniform in growing rank.
