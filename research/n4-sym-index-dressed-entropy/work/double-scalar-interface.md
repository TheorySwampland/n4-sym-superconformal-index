# Compact interface with two scalar decays

Date: 2026-10-18. The physical first-pole removal and fixed-depth triangular light estimate extend uniformly when both first scalar decays vanish, provided every approaching light chiral receives its matching physical zero. The required extraction of those zeros from the actual index is not supplied by multiplying two copies of the scalar-border expansion. That operation produces nonintegrable artificial poles at coincident core variables, already at rank three with one external label. This note gives the positive local statement, the exact obstruction, and the missing grouping requirement. These deductions await independent review.

The domain is a fixed small phase and ratio neighborhood of the high-density family in [double-scalar-geometry.md](double-scalar-geometry.md). The scalar phases may differ independently inside this neighborhood. No equality of the two phases is assumed in the local estimates or the obstruction. The note concerns the actual signed integral and its local interface; it asserts neither a double-boundary pressure theorem nor a coefficient asymptotic.

## Exact scalar separation

Write the two approaching scalar fugacities as \(t=x_1\), \(u=x_2\), retain \(z=x_3\), and impose \(pq=tuz\). For every positive integer \(m\), split the exact letter as

\[
f_m=t^m+u^m-(tu)^m+g_m,
\qquad
g_m=\frac{(1-t^m)(1-u^m)[z^m-p^m-q^m+(pq)^m]}
{(1-p^m)(1-q^m)}.
\tag{1}
\]

The decays of \(z,p,q\) stay above \(c\beta>0\), while \(|t|,|u|\le1\). Consequently

\[
|g_m|\le
\frac{C e^{-c\beta m}}{(1-e^{-c\beta m})^2}
\le\frac{C}{\beta^2m^2}.
\tag{2}
\]

The constants are independent of both approaching scalar decays. At fixed \(\beta\), the regular factor

\[
R_N(V)=\sum_{m\ge1}\frac{g_m}{m}p_m(V)p_{-m}(V)
\tag{3}
\]

is analytic on a sufficiently small fixed gauge annulus, with width proportional to \(\beta\). Equation (1) is the appropriate two-scalar split: the nondecaying negative letter \(-(tu)^m\) cannot be assigned to a geometrically decaying remainder.

For multiplicative gauge variables \(v_1,\ldots,v_N\), define

\[
\mathcal H_N(V)=\prod_{i\ne j}(1-v_i/v_j),\qquad
K_c(V)_{ij}=\frac1{1-cv_i/v_j},\qquad
b_N=\frac{N(N-1)}2,
\]

\[
\mathcal A_N(tu;V)=\prod_{i,j}(1-tu\,v_i/v_j).
\]

The exact reference density, including its diagonal scalar factors, is

\[
\boxed{
\mathcal D_N(t,u;V)
\equiv\mathcal H_N(V)
\exp\!\left[\sum_{m\ge1}\frac{t^m+u^m-(tu)^m}{m}
p_m(V)p_{-m}(V)\right]
=(tu)^{-b_N}\frac{\det K_t(V)\det K_u(V)}{\mathcal H_N(V)}
\mathcal A_N(tu;V).
}
\tag{4}
\]

The equality follows from the ordinary Cauchy determinant separately for each scalar. The exact index integrand is \(\mathcal D_Ne^{R_N}\), with the original Weyl normalization and, for \(SU(N)\), its original trace section and abelian normalization. At coincident gauge variables, (4) is interpreted by its removable continuation. The quotient in (4) is not an authorization to divide each independently expanded term by the Haar zero and then estimate it.

## Physical paired light weight

Use the angular scale and physical contour convention of [squashed-light-interface.md](squashed-light-interface.md):

\[
s_{\rm ang}=\sqrt{\sigma\tau}=i|s_{\rm ang}|e^{i\theta},
\qquad \zeta=e^{-i\theta},\qquad
\ell_\theta(y)=\Im(e^{i\theta}y).
\]

The periods \(ib,i/b\) have normal components at least \(c_{\rm per}>0\). Each original light flavor has

\[
\mu_e=m_e^0-\varepsilon_e\zeta a_e,
\qquad \varepsilon_e\in\{1,-1\},\quad a_e\in\mathbb R,
\qquad y_e(x)=\mu_e+\varepsilon_ex.
\tag{5}
\]

The first two physical flavor families are allowed lower normal margins \(\eta_1,\eta_2\ge0\); the third retains a fixed positive lower margin. All base masses remain in a fixed compact set. The identity underlying this assertion is

\[
\ell_\theta(m_i^0)=\frac{\Im\Delta_i}{|s_{\rm ang}|},\qquad
\sum_{i=1}^3\ell_\theta(m_i^0)=2\ell_\theta(\omega),
\qquad \omega=\frac i2(b+b^{-1}).
\tag{6}
\]

Thus the third flavor's upper margin also tends to zero when both first lower margins vanish. This is an approaching hyperbolic-gamma zero, not a pole. It must remain in the holomorphic light weight. Treating that factor as a nonvanishing analytic logarithmic source, or taking its reciprocal, would not have a uniform domain.

For each collapsing light flavor, its matching physical multiplier is

\[
Q_e(x)=1-e^{2\pi s_{\rm ang}y_e(x)}.
\tag{7}
\]

Let \(\Psi_b\) denote the natural light block used in squashed-geronimus.md. On a fixed contour rectangle
\(x=\zeta(r+i\gamma)\), \(|\gamma|\le h_c\), choose \(h_c\) smaller than a fixed fraction of the period margin and the third flavor's lower margin. For each first or second flavor, only its simple pole at \(y_e=0\) can approach this rectangle. The identity

\[
\frac{1-e^{2\pi s_{\rm ang}y}}y
=-2\pi s_{\rm ang}\int_0^1e^{2\pi s_{\rm ang}\lambda y}\,d\lambda
\tag{8}
\]

is entire in \(y\), while \(y\Psi_b(y)\) is holomorphic and uniformly bounded near zero. Therefore the paired weight

\[
W_{\rm clr}(x)=
\prod_{e\in\mathscr L_{12}}Q_e(x)\Psi_b(y_e(x))
\prod_{e\in\mathscr L_3}\Psi_b(y_e(x))
\tag{9}
\]

is holomorphic on the fixed rectangles, uniformly down to \(\eta_1=\eta_2=0\). Reflection, or the local gamma divisor, shows that the third flavor is bounded at its approaching zero. No lower bound for \(|W_{\rm clr}|\) is required.

The same local estimate near zero and sectorial gamma bound away from zero give

\[
|W_{\rm clr}(\zeta(r+i\gamma))|
\le\exp[B+Cf r^2],\qquad
B=C\sum_{e\in\mathscr L}(1+a_e^2).
\tag{10}
\]

All constants are independent of the two vanishing margins, tangential collisions, and relative phase separation of the two scalar families. Intersections of colored edge equations cause no additional difficulty in this statement: each factor in (9) is a holomorphic pullback along its own affine argument. Coincident arguments supply repeated cancellations, and opposite orientations do not leave a pinch denominator once both corresponding factors are paired. This statement requires a matching \(Q_e\) for every relevant original light chiral; clearing only selected residue edges is insufficient.

## Fixed-depth compact estimate

The larger low-FI saddle box still requires only a fixed number of higher pole layers. If a pole
\(y_e=-i(rb+s/b)\) meets that fixed box, the period normal lower bound and the nonnegative base normal imply \(r+s\le C_{\rm box}/c_{\rm per}\). Choose the same type of fixed integer \(L_0\) as in squashed-geronimus.md and its triangular polynomials \(P_+,P_-\). Then

\[
H=P_+P_-W_{\rm clr}
\tag{11}
\]

is holomorphic on the enlarged box and has bound \(e^B\), after enlarging the fixed constant in \(B\). The physical factors (7) are entire and do not change the triangular polynomial degree. Repeated roots of \(P_\pm\) cancel repeated gamma poles, while surplus zeros remain harmless.

If \(f\) is the original light count, the exact moment identity has correction rank at most \(L_0f\). Its boundary rows now contain \(W_{\rm clr}\), which satisfies (10) on a fixed-height rectangle. Thus the compact estimate applies without the vanishing-strip logarithmic loss:

\[
\boxed{
\begin{aligned}
\log\left|\frac{J_{n,M,\mathcal S}^{T'}
[W_{\rm clr}e^{\sum(g+k)}]}{Z_{SU,M,b}^{\infty}}\right|
\le{}&CM\sum_e(1+a_e^2)
+C\delta_bM|n-M|+C|n-M|\\
&+C(1+F^2+G^2)+Cf(F+G).
\end{aligned}}
\tag{12}
\]

Here the rank, source-width, endpoint, small flavor-fraction, and affine-trace hypotheses are those of squashed-geronimus.md. Its proof uses upper norms of the holomorphic weight and never inverts it. This is why the closing third-flavor zero margin is allowed in (12). The mass contacts remain inside \(\Psi_b\), with the affine conversion counted once as in squashed-light-interface.md.

For the original sparse cell with \(h\) external labels, each external label has at most one light orientation per flavor in the small phase box. Hence

\[
f_1+f_2\le2h,\qquad f=f_1+f_2+f_3\le3h,
\qquad L_0f\le3L_0h.
\tag{13}
\]

Full stripping of both scalar denominators in all core-external pairs would supply \(4h\) physical factors per retained core variable. At most \(2h\) cancel approaching light poles. The other factors are bounded analytic numerators on the physical compact domains and add at most \(CNh\). Promoted labels still lying in the original core arc create no additional light family. These counts are independent of whether the first two wall bands overlap.

Equation (12) is a theorem for the paired weight (9). It does not establish that the actual index admits a finite border expansion putting every required \(Q_e\) into that weight with only \(O(h)\) remaining scalar singularities. The next calculation obstructs the immediate two-copy construction.

## Removal multiplicity

Apply the scalar-border identity independently to both determinants in (4). For color \(a=1,2\), let \(I_a,J_a\) be the core row and column deletions, of equal size at most \(h\). The remaining common core is

\[
S=\text{core}\setminus(I_1\cup J_1\cup I_2\cup J_2),
\qquad |S|\ge N-5h.
\tag{14}
\]

For a marked original-core label \(v\), define

\[
d_R(v)=\mathbf1_{v\in I_1}+\mathbf1_{v\in I_2},\quad
d_C(v)=\mathbf1_{v\in J_1}+\mathbf1_{v\in J_2},\quad
m_v=d_R(v)+d_C(v).
\tag{15}
\]

Separate a common-core variable \(w\) from this marked variable in the two Cauchy minor products. After division by the original Haar cross factor and inclusion of the mixed fermionic numerator, their one-body cross factor is, up to the color powers and ordering signs independent of \(w\),

\[
\boxed{
\frac{(1-tu\,w/v)(1-tu\,v/w)
(w-v)^{1-d_R(v)}(w^{-1}-v^{-1})^{1-d_C(v)}}
{\displaystyle\prod_{a=1}^2
(1-t_a v/w)^{1-\mathbf1_{v\in I_a}}
(1-t_a w/v)^{1-\mathbf1_{v\in J_a}}},
\qquad t_1=t,\quad t_2=u.
}
\tag{16}
\]

Each retained row supplies one Vandermonde zero and each retained column one inverse-variable Vandermonde zero. Across both colors their total multiplicity is \(4-m_v\). The original Haar denominator removes two of those zeros. Since

\[
w^{-1}-v^{-1}=-\frac{w-v}{wv},
\]

the collision order in (16) is exactly

\[
\boxed{2-m_v.}
\tag{17}
\]

In the phase box under consideration, \(t,u\) stay away from one and \(tu\) stays away from one. Thus the scalar denominators and mixed numerator in (16) are nonzero at \(w=v\). Multiplicity \(m_v=3\) produces a simple pole and \(m_v=4\) a double pole. The border factors depend only on marked and original external variables; they cannot provide a missing zero in the retained variable \(w\). Some complete groups of terms cancel these poles, but an individual term need not.

## Rank-three counterexample

Take \(N=3\), \(h=1\), with core variables \(w,v\) and external variable \(e\). In each color choose

\[
I_a=J_a=\{v\}.
\]

The principal minor is \((1-t_a)^{-1}\); the bordered determinant is

\[
-\frac1{(1-t_a v/e)(1-t_a e/v)}.
\]

Writing \(q_0=tu\) and \(\mathcal H(x,y)=(1-x/y)(1-y/x)\), the product term from (4), before the unchanged Weyl factor, is exactly

\[
\mathcal T(w,v,e)=
\frac{q_0^{-3}\mathcal A_3(q_0;w,v,e)}
{\mathcal H(w,v)\mathcal H(w,e)\mathcal H(v,e)}
\prod_{a=1}^2
\frac1{(1-t_a)(1-t_a v/e)(1-t_a e/v)}.
\tag{18}
\]

Its double-pole coefficient at \(w=v\) is

\[
\begin{aligned}
\lim_{w\to v}(w-v)^2\mathcal T(w,v,e)
={}&-\frac{q_0^{-3}v^2(1-q_0)^5
[(1-q_0v/e)(1-q_0e/v)]^2}{\mathcal H(v,e)^2}\\
&\times\prod_{a=1}^2
\frac1{(1-t_a)(1-t_a v/e)(1-t_a e/v)}.
\end{aligned}
\tag{19}
\]

This coefficient is generically nonzero even at fixed strictly positive scalar decays. For instance, choose distinct \(v,e\) on the actual circles, avoiding the finitely many displayed zeros, and take \(t,u\) close to the Cardy scalar phase. The regular source \(e^{R_3}\) is analytic and nonzero there and does not cancel the pole.

The original density is regular at this core collision, so the pole in (18) is artificial and cancels in the complete expansion. Nevertheless its individual absolute integral along the actual core arc diverges. Embedding the same deletion pattern in any larger rank leaves the same pole and allows a retained rank at least two. The original affine trace does not remove this issue: core coincidences occur inside the corresponding actual cube sections.

This contradicts the required analytic-numerator hypothesis before any estimate depending on the vanishing scalar margins is attempted. The obstruction is therefore stronger than an unfavorable bound in \(\eta_1,\eta_2\). It is an invalid separation of meromorphic terms at fixed positive parameters.

## Exact grouping with insufficient control

There is a simple grouping that restores the artificial collision zeros. For each color, keep the original block matrix and define

\[
G_{a,k}=[\lambda^k]\det
\begin{pmatrix}A_a&\lambda B_a\\ C_a&D_a\end{pmatrix}.
\tag{20}
\]

For every \(\lambda\), equal core variables make both corresponding rows and columns equal. Thus every coefficient \(G_{a,k}\) retains the two core Vandermonde factors, and \(G_{a,k}/\mathcal H_{\rm core}\) has removable core-collision singularities. This grouping includes the cancellations among different marked sets that were lost in (18).

It does not yet retain the desired small border cost. For \(h=1\), the Cauchy product formula gives exactly

\[
G_{a,1}=\frac{\det A_a}{1-t_a}
\left[
t_a^n\prod_{s\in\mathrm{core}}
\frac{\mathcal H(v_s,e)}
{(1-t_a v_s/e)(1-t_a e/v_s)}-1
\right].
\tag{21}
\]

All \(n\) core-external denominators have reappeared. An absolute estimate of this formula does not confine the scalar singularity to \(O(h)\) entries. Equations (20)–(21) exhibit a genuine algebraic grouping, but supply no replacement for the missing compact signed-integral bound.

## Consequence for the interface

The one-layer principal-intersection identity in scalar-border.md has one Cauchy determinant and one Haar factor. Its unmatched numerator is holomorphic after the stated vector/Haar cancellation. With two layers, simply multiplying the two identities spends two Vandermonde factors while the physical density contains only one Haar factor; (16) records the resulting deficit precisely. The mixed numerator does not fix collisions because its value there is \((1-tu)^2\ne0\).

Using only one scalar border avoids this artificial division, but supplies the physical pole-removal factors for only that scalar family. The second collapsing family then remains in the conditional light weight. The vanishing-strip estimate retains its flavor-quadratic logarithmic loss and does not give the claimed uniform two-boundary interface. Reversing the order only exchanges the two roles.

A successful two-scalar extension must group the terms responsible for (17) before taking border norms or deforming the retained core. That grouping must preserve the signed integral, restore the missing collision zeros, and deliver a fixed-domain holomorphic numerator with an allowance controlled by the original \(h\) and flavor counts. Neither independent scalar borders nor independent colored strings establish this requirement; [double-scalar-pole.md](double-scalar-pole.md) separately records a surviving mixed fork in the residue geometry.

The concrete result here is the uniform paired compact estimate (12), together with the explicit failure (18)–(19) of the direct two-border route to it. The actual grouped extraction remains unresolved. No claim about a uniform double-scalar index pressure follows from the local phase Hessian or from the first-pole cancellation alone.
