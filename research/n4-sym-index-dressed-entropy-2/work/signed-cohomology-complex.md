# Signed collision cohomology and the original coefficient rate

Date: 2026-10-28. Status: exact signed reduction and quantitative error bound, awaiting independent review. The entry and current report were read in full. The original dressed-entropy equality remains unresolved; no new equality region or interior counterexample is obtained. No numerical calculation was used.

The full index can be replaced, at both original local rates, by the signed Euler coefficients of the non-Coulomb part of classical cohomology. The discarded Cartan-visible part has total dimension at most \(\exp[O_K(N^{5/3})]\) through physical grade \(KN^2\). Combining this estimate with the cited discriminant theorem identifies the retained space exactly with discriminant torsion. This retains every derivative, current differential, gauge singlet projection, and physical sign. It does not assume that any individual classical class survives quantum lifting.

There is a concrete limitation on the next geometric step. For \(N\ge3\), inverting the scalar discriminant already makes the degree-zero part of the pure-scalar invariant ring infinite dimensional. Thus an Euler-character localization or collision-stratum spectral sequence cannot be summed naively in the original coefficient completion. The finite coefficientwise kernel used below avoids that problem.

## Exact complex

Let

\[
A=\mathbb C[z_+,z_-]\otimes\Lambda(\theta_1,\theta_2,\theta_3),
\qquad A_+=\ker(A\longrightarrow\mathbb C),
\qquad \mathfrak g_N=\mathfrak{sl}_N.
\tag{1}
\]

Consider the relative Chevalley–Eilenberg complex

\[
C_N=C^\bullet(\mathfrak g_N[A],\mathfrak g_N;\mathbb C)
=\operatorname{Sym}_{\mathrm s}\!\left(
\Pi(\mathfrak g_N\otimes A_+)^\vee\right)^{SL_N}.
\tag{2}
\]

Here the dual is restricted degree by degree and \(\Pi\) reverses parity. Assign the coefficient generator associated with
\(z_+^r z_-^s\theta_I\) the positive bookkeeping weight

\[
p^r q^s x_I,\qquad x_I=\prod_{i\in I}x_i,
\qquad |\xi_{r,s,I}|=1+|I|\pmod2.
\tag{3}
\]

The generator with \(r=s=0\) and \(I=\varnothing\) is absent. These are weights on coefficient generators; equivalently one can give the underlying Lie-algebra monomials inverse torus weights before dualizing. The differential preserves (3), since multiplication in \(A\) adds the monomial degrees.

The relation to the classical supercharge is the superfield identity \(Q_0\Psi=\Psi^2\), with \(\Psi(0,0)=0\). Its relative-cohomology formulation is [Chang–Yin, arXiv:1305.6314v2, Sections 2–3](https://arxiv.org/html/1305.6314v2#S3). Only that classical complex is used here. In particular, the paper's historical finite-rank exhaustion conjecture is not adopted.

The signed character of the generator space, before multiplying by the adjoint character, is exactly

\[
\begin{aligned}
\sum_{(r,s,I)\ne(0,0,\varnothing)}
(-1)^{1+|I|}p^rq^sx_I
&=1-\frac{(1-x_1)(1-x_2)(1-x_3)}{(1-p)(1-q)}\\
&=f.
\end{aligned}
\tag{4}
\]

Now impose the original relation \(pq=x_1x_2x_3\), with \(p=y\). The physical grading is

\[
j(p)=j(q)=3,\qquad j(x_i)=2,
\qquad j(a)=2(a_1+a_2+a_3)+3a_4.
\tag{5}
\]

Every generator of (2) has positive grade at least two. Therefore every fixed \(j\)-piece is finite dimensional, its cohomological degree is at most \(j/2\), and passing from the five bookkeeping weights to the four original quotient charges preserves coefficientwise finiteness.

The supercharacter of the invariant cochain algebra is consequently

\[
\operatorname{sch}C_N
=\int_{SU(N)}dU\,
\exp\left[\sum_{m\ge1}\frac{f(X^m)}m
\left(\operatorname{Tr}U^m\operatorname{Tr}U^{-m}-1\right)\right]
=\mathcal I_N(X).
\tag{6}
\]

The \(-1\) is the traceless adjoint subtraction, so there is no extra abelian factor. Reductivity makes taking invariant subspaces exact in each finite grade. Since the differential is odd and preserves all four charges, elementary Euler invariance gives

\[
\boxed{c_N(a)=\operatorname{sdim}H(C_N)_a.}
\tag{7}
\]

Equation (7) follows directly from the specified index and the finite complex. It does not identify the ordinary dimension of classical cohomology with the quantum BPS dimension. Quantum pairings may change the latter without changing (7). Likewise, every bounded spectral sequence of this complex preserves the same signed coefficient; its individual page dimensions need not be protected.

## Cartan restriction

Let \(\mathfrak h_N\subset\mathfrak g_N\) be a Cartan subalgebra, of dimension \(N-1\), and let \(W=S_N\). Restriction to \(\mathfrak h_N[A]\) induces

\[
\rho_N:H(C_N)\longrightarrow C_{\mathfrak h_N}^{W},
\qquad
C_{\mathfrak h_N}
=\operatorname{Sym}_{\mathrm s}\!\left(
\Pi(\mathfrak h_N\otimes A_+)^\vee\right).
\tag{8}
\]

The Cartan differential is zero, because its Lie algebra is abelian. The image is Weyl invariant because the original cochains are gauge invariant. Define the finite-graded supervector spaces

\[
T_N=\ker\rho_N,\qquad V_N=\operatorname{im}\rho_N,
\qquad
t_N(a)=\operatorname{sdim}(T_N)_a,
\quad v_N(a)=\operatorname{sdim}(V_N)_a.
\tag{9}
\]

Then, coefficient by coefficient,

\[
0\longrightarrow T_N\longrightarrow H(C_N)
\longrightarrow V_N\longrightarrow0,
\qquad
\boxed{c_N(a)=t_N(a)+v_N(a).}
\tag{10}
\]

The retained \(t_N(a)\) is still a signed superdimension. No positivity is asserted for it.

## Quantitative Cartan bound

Forget parity only to bound the error \(V_N\), and then replace each exterior generator by a polynomial generator. The number of coefficient generators for one Cartan direction has ordinary graded series

\[
b(t)=\frac{(1+t^2)^3}{(1-t^3)^2}-1
=\frac{3t^2+2t^3+3t^4}{(1-t^3)^2}.
\tag{11}
\]

Thus

\[
\sum_{j\ge0}\dim(V_N)_j\,t^j
\le
\exp\left[(N-1)\sum_{m\ge1}\frac{b(t^m)}m\right],
\qquad 0<t<1.
\tag{12}
\]

The inequality uses only an embedding in the Cartan cochain algebra. It does not assume surjectivity of Cartan restriction, a Chevalley restriction theorem for the full superalgebra, or a presentation of its image.

For every \(s>0\),

\[
b(e^{-s})\le\frac{10}{s^2}.
\tag{13}
\]

For \(s\le1\), use \(1-e^{-3s}\ge(1-e^{-3})s\) and bound the numerator in (11) by eight. For \(s\ge1\), bound it by \(8e^{-2s}\), use \(1-e^{-3s}\ge1-e^{-3}\), and use \(s^2e^{-2s}\le e^{-2}\). Both bounds imply (13).

Set \(A_0=10\zeta(3)\) and

\[
B_0=\frac{3}{2^{2/3}}A_0^{1/3}.
\]

For \(L>0\), (12)–(13) and \(t=e^{-\beta}\) give

\[
\sum_{0\le j\le L}\dim(V_N)_j
\le\exp\left[\beta L+\frac{A_0(N-1)}{\beta^2}\right].
\]

Minimizing at \(\beta=(2A_0(N-1)/L)^{1/3}\) proves

\[
\boxed{
\log\sum_{0\le j\le L}\dim(V_N)_j
\le B_0(N-1)^{1/3}L^{2/3}.}
\tag{14}
\]

In particular, at every fixed \(K>0\),

\[
\boxed{
\sum_{j(a)\le KN^2}|v_N(a)|
\le\exp\left[B_0K^{2/3}N^{5/3}\right].}
\tag{15}
\]

All coefficients in (15) have nonnegative physical grade. This is a dimension bound only for the discarded Cartan-visible image, whose color dimension is linear in \(N\). Applying the same argument to the entire adjoint complex would give a quadratic exponent and would not remove its signed difficulty.

## Original local rate

Define \(L^T_{N,\epsilon}(\alpha)\) exactly as the original \(L_{N,\epsilon}(\alpha)\), replacing \(c_N(a)\) by \(t_N(a)\). A fixed window lies in \(j(a)\le KN^2\) for some fixed \(K=K(\alpha,\epsilon)>0\), since

\[
j(a)\le N^2\bigl(j(\alpha)+9\epsilon\bigr).
\]

Let \(A_N=\sum_W|c_N|\), \(B_N=\sum_W|t_N|\), and \(E_N=\sum_W|v_N|\). Equation (10) gives \(|A_N-B_N|\le E_N\), hence

\[
\left|\log(1+A_N)-\log(1+B_N)\right|
\le\log(1+E_N).
\]

Using (15),

\[
\boxed{
\left|L_{N,\epsilon}(\alpha)-L^T_{N,\epsilon}(\alpha)\right|
\le B_0K^{2/3}N^{-1/3}+\frac{\log2}{N^2}.}
\tag{16}
\]

This holds through all integer ranks \(N\ge2\); it includes vanishing windows and keeps the added one. Therefore both original local rates satisfy

\[
\boxed{
s_-(\alpha)=s_-^T(\alpha),\qquad
s_+(\alpha)=s_+^T(\alpha).}
\tag{17}
\]

The statement holds wherever the original rates are considered, including throughout \(\mathscr D\). At a point where the original signed index has positive quadratic entropy, its Cartan-visible cohomology cannot supply that rate. The entire rate must be present in the signed non-Coulomb contribution, not merely in its unsigned dimension.

## Complete Gaussian norm

The same replacement also works before the strong-localization limit in the current report. At fixed \(\kappa>0\), put

\[
G^T_{N,\kappa}(\alpha)
=\frac1{2N^2}\log\left(
1+\sum_a|t_N(a)|^2
e^{-2\kappa|a-N^2\alpha|_2^2/N^2}\right).
\tag{18}
\]

The linear functional \(j\) has squared Euclidean norm \(21\). Consequently the squared norm of the error in (10) is bounded by

\[
\sum_{j\ge0}
\exp\left[
2B_0N^{1/3}j^{2/3}
-\frac{2\kappa}{21N^2}\bigl(j-N^2j(\alpha)\bigr)^2
\right].
\tag{19}
\]

To bound this entire sum, write \(u=j-N^2j(\alpha)\) and use
\(j^{2/3}\le N^{4/3}|j(\alpha)|^{2/3}+|u|^{2/3}\). One half of the Gaussian controls the sum with an \(O_\kappa(N+1)\) factor. Maximizing the remaining expression
\(O(N^{1/3}|u|^{2/3})-\kappa u^2/(21N^2)\) costs only \(O_\kappa(N^{3/2})\). Thus (19) has logarithm \(O_{\alpha,\kappa}(N^{5/3})\).

The triangle inequality in the weighted \(\ell^2\) space, with an extra coordinate one for the added one, now yields

\[
\boxed{
G_{N,\kappa}(\alpha)-G^T_{N,\kappa}(\alpha)
\longrightarrow0\qquad(N\to\infty).}
\tag{20}
\]

The error is \(O_{\alpha,\kappa}(N^{-1/3})\). No cutoff of the Gaussian charge tail was made. Combining (20) with the existing [local recovery theorem](four-charge-localization.md) gives an equivalent completed signed-torsion norm target.

## Discriminant torsion

Choose the scalar \(\Phi=\phi^1(0)\), and let

\[
\Delta_N=\prod_{a<b}(\zeta_a-\zeta_b)^2,
\qquad
d_N=\deg_\Phi\Delta_N=N(N-1).
\tag{21}
\]

Its index weight is \(x_1^{d_N}\), and its physical grade is \(2d_N\). It is an even closed element acting on \(H(C_N)\).

[Kibe–van Leuven–Mathieson, arXiv:2610.22332v1, Section 6.2, equation (110)](https://arxiv.org/html/2610.22332v1#S6.SS2) show that a classical cohomology class with zero Cartan restriction is annihilated by some power of this discriminant. Their argument contracts off-diagonal pairs after inverting eigenvalue differences and then clears denominators. No uniform nilpotence exponent is supplied.

The reverse inclusion follows without a further cohomological theorem. The Cartan algebra in (8) is free over the polynomial algebra in the Cartan components of \(\Phi\), with a basis made of monomials in its other even and odd variables. The nonzero scalar polynomial \(\Delta_N\) is therefore a nonzerodivisor on this algebra and on its Weyl-invariant subspace. If \(\Delta_N^k h=0\), then
\(\Delta_N^k\rho_N(h)=0\) forces \(\rho_N(h)=0\). Hence

\[
\boxed{
T_N=\{h\in H(C_N):\Delta_N^k h=0
\text{ for some }k\ge1\}.}
\tag{22}
\]

Equations (16)–(17), together with (22), are the signed collision-torsion reduction. The dimension estimate and rate transfer are independent of the cited discriminant theorem; that theorem supplies the support interpretation (22).

## Completion obstruction

A localization triangle is a useful algebraic description of support, but its terms do not automatically have Euler series in the original completion. This fails already in the pure-scalar subring

\[
R_N=\mathbb C[P_2,\ldots,P_N],\qquad
P_r=\operatorname{Tr}\Phi^r,\qquad \deg_\Phi P_r=r.
\tag{23}
\]

For \(N\ge3\), the degree-zero element

\[
u_N=\frac{P_2^{d_N/2}}{\Delta_N}
\in R_N[\Delta_N^{-1}]
\tag{24}
\]

is a nonconstant rational function. For example, there are traceless scalar spectra with a repeated eigenvalue and \(P_2\ne0\), so the denominator's zero locus cannot coincide with that of the numerator. A nonconstant rational function on the irreducible affine space \(\operatorname{Spec}R_N\) is transcendental over \(\mathbb C\). Thus
\(1,u_N,u_N^2,\ldots\) are linearly independent, all at scalar degree zero. In particular,

\[
\boxed{\dim R_N[\Delta_N^{-1}]_0=\infty\qquad(N\ge3).}
\tag{25}
\]

The original index has finite charge pieces. Its localized scalar subring already does not. It is therefore invalid to write an ordinary coefficientwise Euler-character identity for \(C_N[\Delta_N^{-1}]\), take absolute coefficients of its terms, and infer a bound for the original index. A pole-order regulator, a different completion, or an actual finite resolution could make a localization method meaningful, but its final assembly must be proved to recover the original finite charge coefficients.

This obstruction is separate from the scalar displacement \(d_N/N^2\to1\). Even before considering how that displacement affects a local window, the unregulated localized Euler coefficients are undefined.

## A finite torsion identity

There is an entirely coefficientwise alternative that keeps both multiplication endpoints. Define

\[
K_N=\ker(\Delta_N:T_N\to T_N),
\qquad Q_N=T_N/\Delta_NT_N,
\]

and write \(\tau_N,\kappa_N,\eta_N\) for their signed generating series. The exact kernel–cokernel sequence for multiplication by \(\Delta_N\) gives

\[
\boxed{
(1-x_1^{d_N})\tau_N
=\eta_N-x_1^{d_N}\kappa_N.}
\tag{26}
\]

If \(e_N(a)\) denotes the coefficient of the right side, then

\[
\boxed{
t_N(a)=\sum_{r\ge0}e_N(a-rd_Ne_1).}
\tag{27}
\]

The sum is finite in every original charge sector. Through grade \(KN^2\), it has at most
\(1+\lfloor KN^2/(2d_N)\rfloor=O_K(1)\) terms. This statement needs no uniform bound on the nilpotence exponent of \(\Delta_N\): the positive physical grading alone truncates the geometric series.

Equations (26)–(27) are genuine signed endpoint identities. They do not permit deleting \(K_N\), replacing either endpoint by its dimension, or taking a maximum of the finitely many shifted contributions as a lower bound. The shifts remain order one in the intensive scalar charge, and cancellation between the endpoint terms is part of the original problem.

## Conditional collision criterion

The same counting argument supplies a useful quantitative test for any proposed collision-stratum resolution. A complex whose cochain alphabet is bounded by \(m_N\) copies of the complete one-color alphabet (11) has total dimension through \(KN^2\) at most

\[
\exp\left[O_K\bigl(m_N^{1/3}N^{4/3}\bigr)\right].
\tag{28}
\]

Suppose a completed resolution of \(T_N\) were built from collision blocks with sizes \(n_1+\cdots+n_k=N\), with at most this alphabet for their Levi algebra. Suppose also that the total direct-sum multiplicity, number of resolution terms, and every additional factor in their prefix-dimension bounds have combined size \(\exp[o(N^2)]\), uniformly across those terms. Its Levi color dimension is

\[
m_N=\sum_i n_i^2-1\le N\max_i n_i-1.
\tag{29}
\]

If every block obeyed \(\max_i n_i=o(N)\), equations (28)–(29) would force zero quadratic entropy. Summing over integer partitions or color permutations would not alter that conclusion: their numbers are at most \(N!\), whose logarithm is \(o(N^2)\).

This is a conditional criterion, not a claimed resolution theorem. Discriminant support alone does not bound the normal-direction module or its multiplicities by the Levi complex. A positive quadratic rate therefore requires, within such a proved resolution, either a collision block of order \(N\) or additional normal/torsion data with quadratic exponential size. Establishing and estimating that data is precisely the absent step; omitting it would silently replace the signed complex by a smaller one.

## Remaining target

The reduction (17) evaluates no positive entropy by itself. It places the original question in one finite, sign-preserving object:

\[
t_N(a)=\operatorname{sdim}\left[
\operatorname{Tor}_{\Delta_N}H^\bullet\!left(
\mathfrak{sl}_N[A],\mathfrak{sl}_N;\mathbb C\right)
\right]_a.
\tag{30}
\]

An estimate of its completed signed coefficients at one fixed interior charge would be an estimate for the original index with the explicit subquadratic error (16). A collision filtration could contribute such an estimate only after its normal terms, differentials, and coefficient completion are controlled. A protected family of classes or a large unsigned dimension of (30) would still leave its even–odd imbalance unresolved.

This route differs from the positive Macdonald occupation and scalar-only Koszul estimators in [macdonald-coefficient-bound.md](macdonald-coefficient-bound.md): it discards a proved subquadratic error only after complete cohomology, while keeping the entire signed current-and-matter contribution that may have quadratic entropy.
