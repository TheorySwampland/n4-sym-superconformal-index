# Signed contact amplitude and filtered gauge cancellation

Date: 2026-10-28. Ninth analytic batch. Status: an assigned contact current and an actual filtered four-charge contribution are evaluated. The complete remaining joint current is unresolved. The unit entry and current report were reread in full. The new derivations await independent review.

Two sign-sensitive results go beyond a source majorant. An assigned two-stage quartet contact current has a nonzero complete amplitude on a quarter-root scalar slice, while its entire original Gaussian annulus is exponentially small on a surrounding arc. Separately, a legal gauge deformation gives a positive \(N^2\) cancellation debit for a holomorphically filtered contribution to the completed four-charge witness.

Neither result bounds the full index. The contact decomposition retains all other matching faces and deformed bulk, and the filtered coefficient decomposition retains its complementary gauge contribution.

## Assigned quartet contact

Take the explicit rank subsequence \(N=4K\), and retain

\[
x=r_Ne^{i(\pi/2+\eta)},\qquad
r_N=e^{-\delta_N},\qquad
\delta_N=\frac1{\log(N+e)},\qquad
|\eta|\le\delta_N/4,
\]
\[
|u|=|v|=|p|=t\le\frac14,\qquad q=xuv/p,
\qquad
f_m=x^m+(1-x^m)h_m,\qquad
G=\sum_{m\ge1}\frac{(1-x^m)h_m}{m}.
\tag{1}
\]

The target unstable family \(u=v=it\), \(p=te^{-i\pi/4}\), \(q=r_Nte^{-i\pi/4}\) is included at \(\eta=0\). The estimates below hold over every transverse phase in (1).

The [complete matching proof](signed-joint-contact.md) starts from the fixed-field scalar Cauchy determinant and performs two specified contact jumps. The first pairs two labeled blocks of size \(2K\); its maximal matching term has center parameter \(x^2\). The second pairs two blocks of \(K\) of those centers; its center parameter is

\[
X=x^4.
\]

The boundary-value jump is a periodic delta kernel imposing the scalar contact. Determinant multilinearity makes the maximal terms disjoint perfect matchings. Their multiplicity and final canonical coefficient are

\[
(2K)!K!,\qquad
A_K=\frac{(2K)!(K!)^2}{(4K)!}.
\tag{2}
\]

This fixes the incidence of the selected component. It is not an identification of an exterior constant term with an interior rank-reduced index.

Let \(\mathfrak Q_{4K}[\chi]\) denote the assigned current with an original bounded radial Gaussian mask \(\chi\). Define

\[
S_4(z)=1+z+z^2+z^3,\qquad
H_m=h_mS_4(x^{-m}),
\]
\[
g_m^{[4]}
=(1-x^m)h_mS_4(x^m)S_4(x^{-m})
=(1-X^m)H_m.
\tag{3}
\]

The exact interior center integral retains the single original factor \((1-x)e^{-G}\). No separate \(SU(K)\) singlet subtraction is inserted. Every physical mode, self-contraction, and interaction between the fused centers is present.

The root cancellation in \(S_4\) gives, uniformly over the full transverse torus once \(\delta_N\) is sufficiently small,

\[
|H_m|\le(2/3)^m,\qquad \sup_m|H_m|\le1/5.
\tag{4}
\]

At the exact scalar phase \(x=ir_N\), the center parameter \(X=r_N^4\) is positive. The positive Hall–Littlewood contraction then evaluates the full source sum. Since
\[
(-1)^Kx^{-6K^2}=r_N^{-6K^2},
\]
the rank-dependent phase cancels exactly, and the result is

\[
\boxed{
\mathfrak Q_{4K}[1]
=A_K(1-x)e^{-G}
\frac{r_N^{-6K^2}}{(r_N^4;r_N^4)_K}
\left[
\prod_{m\ge1}(1-H_m)^{-1}
+O(e^{-cN/\log(N+e)})
\right].
}
\tag{5}
\]

The leading product is bounded above and away from zero uniformly over the transverse phases. Thus this assigned full-source current is eventually nonzero and has raw quadratic logarithmic rate zero.

On the particular unstable family in (1),
\[
H_m\to0\quad(4\nmid m),\qquad
H_{4j}\to
\begin{cases}
16t^{4j}/(1+t^{4j})^2,&j\text{ odd},\\
0,&j\text{ even}.
\end{cases}
\]
Its limiting source product is positive and nonzero. No unstable first-mode source has been discarded to obtain (5); it has been included in the complete contact fusion.

## Complete original annulus on the contact current

Use exactly the original Gaussian norm

\[
W_0=\sum_{m\ge1}\sqrt{|h_m|/m}\,|Z_m|,
\qquad
\chi_{\rm ann}=\mathbf1_{\{N/200<W_0<10N\}}.
\tag{6}
\]

The contact jumps are performed at fixed fields, so this mask is unchanged. Conditional Gaussian-angle integration then balances the fused linear fields without changing their radii or the event (6).

For the surrounding scalar arc in (1), the positive reference \(Y=r_N^4\) gives
\[
\operatorname{Re}X^m\le Y^m,\qquad
|1-X^m|/(1-Y^m)\le5/4.
\]
Together with (4), the complete Gaussian tilt has coefficients at most \(1/4\). The weighted Gaussian tail is therefore integrable, with all fields and modes retained. The evaluated rate is

\[
\boxed{
\limsup_{K\to\infty}\frac1{(4K)^2}
\log\sup_{\substack{|\eta|\le\delta_N/4\\
|u|=|v|=|p|=t}}
|\mathfrak Q_{4K}[\chi_{\rm ann}]|
\le-\frac9{1\,280\,000}
<-\frac1{160\,000}.
}
\tag{7}
\]

This is a bound for the entire signed radial annulus of an assigned scalar-contact component. It is not only a fixed-field or conditional center estimate.

All other terms remain in the exact contour identity

\[
\boxed{
I_{4K}[\chi]
=\mathfrak Q_{4K}[\chi]+\mathfrak R_{4K}[\chi].
}
\tag{8}
\]

Here \(\mathfrak R_{4K}\) includes every partial matching at both jumps and both deformed bulk currents. Their signed sum has not been evaluated.

The hard original gauge-moment restriction in [joint-gaussian-remainder.md](joint-gaussian-remainder.md) is not moved through (8). One may work with its full annulus and retain the already bounded original-unitary low-moment contribution separately. No unproved overlap with that mask or a Macdonald row cutoff is used.

## Original charge transfer of the contact error

At \(t=1/4\), restrict (7)'s contact current to its scalar arc and take the original four-variable Cauchy integrals. For every charge, the bound has the form

\[
|e_{4K}^{\rm contact}(a)|
\le
\exp\left[
-\frac{N^2}{160\,000}+o(N^2)
+\delta_Na_1+\log4\,(a_2+a_3+a_4)
\right].
\tag{9}
\]

It holds without any charge-prefix assumption. The scalar Cauchy cost vanishes on quadratic windows. At
\[
\alpha_\star=(1,544/3375,544/3375,0),\qquad
S_\star=8\pi\sqrt2/75,
\]
the original local error rate along \(N=4K\) is at most

\[
\frac{1088}{3375}\log4-\frac1{160\,000}.
\tag{10}
\]

The certified gravitational allowance exceeds \(27/1000\), so this contact error lies strictly below it. The full four-charge Gaussian square completion adds \(3\log^2(4)/(4\kappa)\), and no charge tail is omitted. Using \(\log^2 4<2\), its gap below \(S_\star\) is greater than

\[
\frac{27}{1000}+\frac1{160\,000}-\frac3{128}
=\frac{571}{160\,000}>0
\qquad(\kappa\ge64).
\tag{11}
\]

These statements concern the selected contact error and the stated rank subsequence. They do not bound the remaining original current in (8), or extend its assigned matching normalization to other rank residues modulo four.

## An actual filtered gauge cancellation

A separate result controls signed gauge cancellation at the fixed interior radius of the [completed four-charge period](completed-scalar-period.md). Fix its sufficiently large integer \(M\) before the rank limit, with scalar radius
\[
r_M=e^{-1/(10M)}.
\]

The [filtered-debit proof](filtered-gauge-debit.md) constructs a common-\(U(1)\)-invariant holomorphic trace-polynomial filter \(\Phi_N\). On unitary matrices \(0\le\Phi_N\le1\); it approaches one exponentially near the witness density modulo rotation and is exponentially small outside a larger fixed finite-moment neighborhood.

Let \(R=(r_x,r_u,r_v,r_p)\) be the same fixed legal four-fugacity radii, and define the actual filtered original coefficient

\[
c_N^\Phi(a)
=\frac1{(2\pi)^4}
\int_{\mathbb T^4}R^{-a}e^{-ia\cdot\vartheta}
\int_{SU(N)}
\Phi_N(U)e^{\mathcal S_N(Re^{i\vartheta},U)}
\,dU\,d\vartheta,
\]
\[
\mathcal S_N(X,U)
=\sum_{m\ge1}\frac{f_m(X)}m
\left(\operatorname{Tr}U^m\operatorname{Tr}U^{-m}-1\right).
\tag{12}
\]

The comparison is the same filtered full four-phase and gauge total variation:

\[
\mathfrak M_N^\Phi
=\frac1{(2\pi)^4}\int_{\mathbb T^4}
\int_{SU(N)}
\Phi_N(U)\left|e^{\mathcal S_N(Re^{i\vartheta},U)}\right|
\,dU\,d\vartheta.
\tag{13}
\]

There are constructively specified constants \(d_M>0\), \(C_M<\infty\) such that, for every \(a\in\mathbb Z^4\),

\[
\boxed{
|c_N^\Phi(a)|
\le R^{-a}\mathfrak M_N^\Phi
\exp[-d_MN^2+C_MN\log(N+1)].
}
\tag{14}
\]

The debit is fixed and positive at fixed \(M\). No polynomial lower bound in \(M^{-1}\) is asserted.

This estimate uses the nonzero complete gauge phase force of the witness. A determinant-preserving imaginary gauge graph decreases the real action linearly in its step. The Bernstein filter has only a quadratic modulus cost under that graph. The proof controls the full source, scalar-pole clearance, Haar zeros, Jacobian, and filter leakage. The external phase contribution outside the two witness neighborhoods is controlled by the saved global scalar-phase gap. Thus (14) includes the four original coefficient integrals rather than only a conditional gauge amplitude.

The exact coefficient split remains
\[
c_N(a)=c_N^\Phi(a)+c_N^{1-\Phi}(a).
\tag{15}
\]

The complementary current is not estimated. Also, the exponent of \(\mathfrak M_N^\Phi\) has not been identified with the completed external-period rate on the earlier quantile boxes. Consequently (14) is not a below-gravity bound and is not a cancellation debit relative to an unrelated central witness action.

For completeness, its all-charge form also controls the entire localized Gaussian norm. Set
\[
\Lambda=(-\log r_x,-\log r_u,-\log r_v,-\log r_p),
\qquad
P_\Phi^{\rm TV}
=\limsup_NN^{-2}\log\mathfrak M_N^\Phi.
\]
Completing the square in all four charges gives
\[
\limsup_N G_{N,\kappa}(c^\Phi;\alpha)
\le
\max\left\{0,\,
P_\Phi^{\rm TV}
+\Lambda\cdot\alpha
+\frac{|\Lambda|^2}{4\kappa}
-d_M\right\}.
\tag{16}
\]
The same unresolved comparison with the gravitational value remains in this form.

## Remaining signed current

Equation (5) evaluates a nonzero full-source contact amplitude; equation (7) suppresses its complete original annulus. Equation (14) gives actual exponential cancellation for a specified filtered original coefficient contribution. These are separate calculations on their stated contours and radii, and they are not intersected without an additional overlap proof.

The full joint remainder outside the controlled phase union still contains the partial-contact and deformed-bulk sum in (8), or the complementary gauge current in (15), depending on the representation used. No complete pressure below \(0.027\) at \(t=1/4\), no new full-index equality region, and no interior entropy counterexample is established.
