# Mixed connected correlation at the fifth root

Date: 2026-10-22. Mixed scalar-fermion correlations whose mode numbers sum to five have no uncanceled resonant denominator after canonical conditioning. Nevertheless, their connected second and third orders are nonzero at the same \(N^{-1}\) scale on the class \(5\mid N\). Thus a Gaussian closure of the regular-source average misses actual mixed terms, and increasing the connected order does not itself provide another power of \(N^{-1}\).

The concrete signed asymptotics are

$$
\begin{aligned}
\operatorname{Cov}_{N,t_N}(A_1,A_4)
&=\frac{\beta}{N}
(3-\zeta-3\zeta^2-3\zeta^3)+O(N^{-2}),\\
\operatorname{Cov}_{N,t_N}(A_2,A_3)
&=\frac{\beta}{N}
(8+\zeta+4\zeta^2+3\zeta^3)+O(N^{-2}),\\
\operatorname{Cum}_{N,t_N}(A_1,A_1,A_3)
&=\frac{\beta}{N}
(5\zeta+4\zeta^2+3\zeta^3)+O(N^{-2}),
\qquad 5\mid N,
\end{aligned}
\tag{1}
$$

where \(A_m=P_mP_{-m}\), \(\zeta=e^{2\pi i/5}\), \(\beta=\pi/\sqrt{15}\), and \(t_N=\zeta e^{-\beta/N^2}\). The actual physical source weights are retained below. These are higher Taylor coefficients of the full-source canonical average at zero source strength. They do not establish its value or nonvanishing at strength one. The deductions await independent review.

The canonical and rooted normalization is that of [the closed population Fredholm formula](finite-beta-closed-population-rooted-fredholm.md). Its first response was treated in [the rank-class susceptibility](finite-beta-source-class-susceptibility.md) and [the resonant occupation calculation](finite-beta-root-resonant-occupation.md). The present calculation concerns connected orders at least two.

## Source and connected derivative

Keep the actual physical regulator and coefficients

$$
\begin{aligned}
\delta_N&=\beta/N^2,&
p&=e^{-\beta-i\pi/5},&
v_N&=p\zeta^2e^{\delta_N/2},\\
h_m(\delta)&=1-\frac{(1-v_\delta^m)^2}{(1-p^m)^2},&
c_m(\delta)&=\frac{1-t_\delta^m}{m}h_m(\delta),&
t_\delta&=\zeta e^{-\delta}.
\end{aligned}
\tag{2}
$$

Let \(\langle\cdot\rangle_{N,t}\) be the normalized complex scalar Cauchy functional. For finitely many independent source variables, put

$$
F_N(\boldsymbol\lambda)=
\left\langle
\exp\left(\sum_m\lambda_mc_m(\delta_N)A_m\right)
\right\rangle_{N,t_N}.
\tag{3}
$$

Its germ at \(\boldsymbol\lambda=0\) has \(F_N(0)=1\). The normalized rooted canonical coefficient is

$$
Q_N(\boldsymbol\lambda)=
\exp\left[-\sum_m\lambda_mc_m(\delta_N)\right]
F_N(\boldsymbol\lambda).
\tag{4}
$$

The complete pair-source normalization instead has the factor
\(\exp[-N\sum_m\lambda_mc_m]\). These factors are linear in the logarithm. Therefore every connected derivative of order at least two is identical in the rooted, pair, and diagonal-included conventions:

$$
\boxed{
\partial_{\lambda_{m_1}}\cdots
\partial_{\lambda_{m_k}}\log Q_N(0)
=
\left[\prod_{j=1}^kc_{m_j}(\delta_N)\right]
\operatorname{Cum}_{N,t_N}(A_{m_1},\ldots,A_{m_k}),
\qquad k\ge2.
}
\tag{5}
$$

No deterministic root field or normalization term has been dropped in using (5).

## Canonical moment polynomial

The finite-rank input can be extracted from the [Hall–Littlewood trace identity](hl-root.md). For a partition \(\lambda\), write

$$
z_\lambda=\prod_{m\ge1}m^{k_m}k_m!,
\qquad
b_\nu(t)=\prod_{j\ge1}(t;t)_{m_j(\nu)},
\qquad
P_\nu=\sum_{\lambda}a_{\nu\lambda}(t)p_\lambda.
\tag{6}
$$

The coefficients \(a_{\nu\lambda}(t)\) are polynomials in \(t\) with rational coefficients. The same \(P_\nu\) denotes a Hall–Littlewood symmetric function in this section; the trace notation \(P_m=\sum_jz_j^m\) is its power-sum specialization.

Introduce an independent rank variable \(u\) and the polynomial

$$
w_l(u,t)=\prod_{j=0}^{l-1}(1-ut^{-j}).
\tag{7}
$$

At \(u=t^N\), it equals \(w_N(l;t)\); when \(l>N\), it vanishes. The exact moment polynomial is

$$
\boxed{
\mathcal M_\lambda(u,t)=
\frac{z_\lambda^2}
{\prod_{i=1}^{\ell(\lambda)}(1-t^{\lambda_i})^2}
\sum_{\nu\vdash|\lambda|}
b_\nu(t)a_{\nu\lambda}(t)^2
w_{\ell(\nu)}(u,t),
\qquad
\mathcal M_\lambda(t^N,t)
=\left\langle p_\lambda p_{-\lambda}\right\rangle_{N,t}.
}
\tag{8}
$$

The squares in (8) are algebraic squares, not absolute squares. The scalar functional is complex.

For completeness, (8) follows by extracting one coefficient from the finite-rank trace formula. The coefficient of \(h_\lambda\) in the Hall–Littlewood diagonal is

$$
b_\nu(t)z_\lambda a_{\nu\lambda}(t)^2
\prod_i(1-t^{\lambda_i})^{-1}.
$$

The coefficient of the same monomial in the source exponential is
\(\langle p_\lambda p_{-\lambda}\rangle\prod_i(1-t^{\lambda_i})/z_\lambda\).
Equating these coefficients gives (8), including its repeated-mode factorials.

An equivalent implementation expands

$$
p_\lambda=\sum_\nu B_{\lambda\nu}(t)P_\nu,
\qquad
\mathcal M_\lambda(u,t)=
\sum_\nu \frac{B_{\lambda\nu}(t)^2}{b_\nu(t)}
w_{\ell(\nu)}(u,t).
\tag{9}
$$

The exact script uses (9), while (8) makes the resonance cancellation transparent.

## Cancellation at every fixed order

First suppose every part of \(\lambda\) is nondivisible by five. Every denominator displayed in (8) is then nonzero at \(t=\zeta\). Thus \(\mathcal M_\lambda\) is a polynomial in \(u\), of degree at most \(|\lambda|\), with coefficients holomorphic at the root.

In particular, a relation such as \(m+n=5\) does not introduce a pole. A Hall–Littlewood term with five equal parts contributes a zero through \(b_\nu\). It does not create a denominator. This is a termwise algebraic cancellation before any large-rank estimate.

The corresponding statement also holds for fixed-frequency moments carrying all actual physical source weights. Put

$$
\widehat{\mathcal M}_\lambda(u,t)
=\left[\prod_i c_{\lambda_i}(t)\right]
\mathcal M_\lambda(u,t).
$$

Along the physical analytic germ \(t=\zeta e^{-\delta}\), this is

$$
\boxed{
\widehat{\mathcal M}_\lambda(u,t)=
z_\lambda^2
\left[
\prod_i\frac{h_{\lambda_i}(t)}
{\lambda_i(1-t^{\lambda_i})}
\right]
\sum_{\nu\vdash|\lambda|}
b_\nu(t)a_{\nu\lambda}(t)^2
w_{\ell(\nu)}(u,t).
}
\tag{10}
$$

For \(5\mid m\), the exact physical source satisfies
\(h_m(t)=O(1-t^m)\). This follows from
\(p^m=(-1)^{m/5}e^{-\beta m}\) and
\(v^m=p^me^{\delta m/2}\).
Therefore every quotient \(h_m(t)/(1-t^m)\) in (10) is holomorphic at the root. Nonresonant denominators are already separated from zero. Consequently (10) proves fixed-frequency root regularity for the full physical weighted moment, including lists that contain resonant modes.

For a fixed list \(\mathbf m=(m_1,\ldots,m_k)\), form its connected polynomial by the finite set-partition formula

$$
\mathcal C_{\mathbf m}(u,t)=
\sum_{\pi\in\mathcal P([k])}
(-1)^{|\pi|-1}(|\pi|-1)!
\prod_{B\in\pi}\mathcal M_{(m_j:j\in B)}(u,t).
\tag{11}
$$

For a nonresonant list, this polynomial is holomorphic at \(t=\zeta\). Replacing every moment by (10) gives the analogous assertion for the actual weighted connected polynomial, with no restriction on the list. Its degree in \(u\) is at most \(\sum_jm_j\).

## Actual balanced expansion

Write \(N=5M+r\), \(0\le r<5\). On the physical sequence,

$$
u_N=t_N^N=\zeta^re^{-\beta/N},
\qquad
t_N=\zeta+O(N^{-2}).
\tag{12}
$$

Taylor expansion of the finite polynomial (11) therefore proves

$$
\boxed{
\operatorname{Cum}_{N,t_N}
(A_{m_1},\ldots,A_{m_k})
=
\mathcal C_{\mathbf m}(\zeta^r,\zeta)
-\frac{\beta}{N}\zeta^r
\partial_u\mathcal C_{\mathbf m}(\zeta^r,\zeta)
+O_{\mathbf m}(N^{-2})
}
\tag{13}
$$

for every fixed nonresonant list. The same formula applies to the physical weighted connected derivative using (10). The change of each actual coefficient \(c_m(\delta_N)\) contributes only at order \(N^{-2}\) for a fixed nonresonant list. In particular, the finite-\(N\) identity has not frozen the regulator.

The root value in (13) is the analytic rank-\(r\) value with the original limiting physical parameters. It is not evaluated at a replacement regulator \(\beta/r^2\). For \(r=0\), every nonempty moment vanishes at \(u=1\), since (7) contains \(1-u\). For \(r=1\), all \(A_m\) equal one on the single-particle scalar integral, so every connected root value of order at least two also vanishes.

## Same leading scale at every connected order

On class zero there is a particularly direct consequence. At \((u,t)=(1,\zeta)\), every nonempty moment polynomial is zero. Every product in (11) with two or more blocks has a double zero there. Its first \(u\)-derivative vanishes. Hence

$$
\boxed{
\partial_u\mathcal C_{\mathbf m}(1,\zeta)
=
\partial_u\mathcal M_{(m_1,\ldots,m_k)}(1,\zeta).
}
\tag{14}
$$

This statement holds for every fixed connected order; the weighted version follows in the same way. The leading \(N^{-1}\) term is the leading raw joint moment, not a product of lower responses.

Moreover,

$$
-\partial_u w_l(1,\zeta)=
\begin{cases}
\displaystyle\prod_{j=1}^{l-1}(1-\zeta^{-j}),&1\le l\le5,\\
0,&l\ge6.
\end{cases}
\tag{15}
$$

Together, (8), (14), and (15) express the leading connected coefficient through partitions of length at most five. Terms with a multiplicity of five vanish through \(b_\nu(\zeta)\). This is a finite computation for each fixed total frequency. It is not a truncation of the source to five modes, and the size of the partitions remains unrestricted when the source order is allowed to grow.

## Explicit mixed second and third order

Set

$$
\begin{aligned}
C_{14}&=\mathcal M_{(4,1)}
-\mathcal M_{(1)}\mathcal M_{(4)},\\
C_{23}&=\mathcal M_{(3,2)}
-\mathcal M_{(2)}\mathcal M_{(3)},\\
C_{113}&=\mathcal M_{(3,1,1)}
-\mathcal M_{(1,1)}\mathcal M_{(3)}
-2\mathcal M_{(3,1)}\mathcal M_{(1)}
+2\mathcal M_{(1)}^2\mathcal M_{(3)}.
\end{aligned}
\tag{16}
$$

Exact arithmetic in \(\mathbb Q(\zeta)\) gives

$$
\boxed{
\begin{aligned}
-\partial_uC_{14}(1,\zeta)
&=3-\zeta-3\zeta^2-3\zeta^3=:L_{14},\\
-\partial_uC_{23}(1,\zeta)
&=8+\zeta+4\zeta^2+3\zeta^3=:L_{23},\\
-\partial_uC_{113}(1,\zeta)
&=5\zeta+4\zeta^2+3\zeta^3=:L_{113}.
\end{aligned}
}
\tag{17}
$$

Each is nonzero: its displayed polynomial has degree less than the degree-four minimal polynomial of \(\zeta\), and is not the zero polynomial. Substitution in (13) proves (1).

The actual higher derivatives of the rooted canonical average consequently satisfy

$$
\boxed{
\begin{aligned}
\partial_{\lambda_1}\partial_{\lambda_4}\log Q_N(0)
&=\frac{\beta c_1(0)c_4(0)L_{14}}N+O(N^{-2}),\\
\partial_{\lambda_2}\partial_{\lambda_3}\log Q_N(0)
&=\frac{\beta c_2(0)c_3(0)L_{23}}N+O(N^{-2}),\\
\partial_{\lambda_1}^2\partial_{\lambda_3}\log Q_N(0)
&=\frac{\beta c_1(0)^2c_3(0)L_{113}}N+O(N^{-2}),
\qquad5\mid N.
\end{aligned}
}
\tag{18}
$$

These physical coefficients are nonzero. For \(1\le m\le4\), \(1-\zeta^m\ne0\), and

$$
h_m(0)=
\frac{p^m(\zeta^{2m}-1)
[2-p^m(1+\zeta^{2m})]}{(1-p^m)^2}
\ne0.
\tag{19}
$$

Indeed \(\zeta^{2m}\ne1\), while
\(|p^m(1+\zeta^{2m})|<2\). This verifies that the nonzero coefficients in (17) survive the actual \(h,v\) source rather than only a generic formal weight.

For orientation, direct evaluation of the exact expressions in (18) gives the following limits of \(N\) times the indicated derivative:

| Mixed derivative | Physical limiting coefficient |
| --- | --- |
| \(\partial_{\lambda_1}\partial_{\lambda_4}\log Q_N(0)\) | \(-0.4771309055+0.8160708851i\) |
| \(\partial_{\lambda_2}\partial_{\lambda_3}\log Q_N(0)\) | \(-0.1504983920-0.0277886219i\) |
| \(\partial_{\lambda_1}^2\partial_{\lambda_3}\log Q_N(0)\) | \(-8.3465593911-3.5723261584i\) |

The decimal values are diagnostics. Nonvanishing and the asymptotic orders follow from (8)--(19).

## Exact calculation

The [Sage script](finite-beta-mixed-connected.py) constructs every moment in (16) from its Hall–Littlewood expansion and the exact finite-rank Gram factor (9). It builds connected moments by the set-partition formula, verifies the rank-zero and rank-one calibrations, checks the root denominator cancellation, and proves (17) by exact cyclotomic equality.

Run

~~~sh
uv run sage -python research/n4-sym-index-dressed-entropy/work/finite-beta-mixed-connected.py
~~~

The [output](finite-beta-mixed-connected.json) includes the entire root polynomial in \(u\) for each case, all five rank-class values and first coefficients, and numerical diagnostics at \(N=100,500\) with the actual regulator and physical source coefficients. The exact assertions passed. The asymptotic proof uses the finite polynomial expansion (12)--(13), rather than a fit to those two ranks.

## Resummation boundary

For any fixed order and fixed mode list, the proof removes the apparent mixed resonance and gives a controlled signed expansion. It does not bound the constants in (13) uniformly when the order or total frequency grows. In particular, (14) shows that all connected orders can share the \(N^{-1}\) scale; the third coefficient in (18) is not suppressed by another power of \(N\).

Consequently these identities do not justify summing the connected expansion at \(\lambda_m=1\), interchanging its infinite order with the balanced limit, or replacing the regular Gaussian average by independent trace covariances. A full-coupling argument must control that sum, including the physical first mode. The present result supplies exact higher-order terms and their canonical cancellation mechanism for such a resummation, while leaving the complete signed pressure unresolved.
