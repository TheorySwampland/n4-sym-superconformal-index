# Finite source degree and collision recursion

Date: 2026-10-20. The original normalized node source has an exact finite-alphabet recursion. Its enlarged numerator has degree at most the opposite alphabet size in each individual source letter. On a Cauchy collision \(f_i g_j=1\), this numerator equals the numerator at rank \(N-1\), with the two colliding letters replaced by \(qf_i\) and \(ug_j\). Lagrange interpolation therefore reconstructs the complete source from lower-rank collision values and one smaller alphabet. The identities preserve the symmetric-function source before any coefficient majorization. They do not yet give a norm estimate for the full Schur matrix. The new derivation below awaits independent review.

## Source

Use the original node convention of [the row source calculation](ward-node-row-source.md):

\[
P_N(F,G;q,u)
=\mathbb E_{U(N)}
\operatorname{Exp}\!\left[
(q+u-qu)ZZ^{-1}
+(1-u)FZ+(1-q)GZ^{-1}
\right].
\tag{1}
\]

For finite ordinary alphabets \(F=(f_1,\ldots,f_m)\) and \(G=(g_1,\ldots,g_n)\), set

\[
C(F,G)=\prod_{i=1}^m\prod_{j=1}^n(1-f_i g_j),
\qquad
\Phi_N=C(F,G)P_N.
\tag{2}
\]

The empty-rank boundary and the empty-alphabet boundary are

\[
\Phi_0(F,G)=C(F,G),
\qquad
\Phi_N(\varnothing,G)=\Phi_N(F,\varnothing)=Z_N(q,u),
\tag{3}
\]

where \(Z_N=P_N(\varnothing,\varnothing)\). The latter equality follows from the central \(U(1)\) action.

## Dual Macdonald kernel

Put \(t=u^{-1}\) and \(c=(1-q)/(1-t)\), interpreted plethystically. The coherent-operator calculation in [the row source note](ward-node-row-source.md#ordinary-macdonald-reduction) gives

\[
\Phi_N(F,G)
=\sum_\lambda a_{N,\lambda}
P_\lambda(F;q,t)\,Q_\lambda[-cG;q,t].
\tag{4}
\]

Here \(P_\lambda,Q_\lambda\) are ordinary Macdonald functions, and the scalar eigenvalue is determined by

\[
\begin{aligned}
\sum_{N\ge0}\xi^Na_{N,\lambda}
&=
\frac{1}{(\xi;q)_\infty(\xi u;u)_\infty}
\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}
     {1-\xi q^ju^i}.
\end{aligned}
\tag{5}
\]

Macdonald duality uses
\(\omega_{q,t}p_k=(-1)^{k-1}(1-q^k)(1-t^k)^{-1}p_k\) and says
\(\omega_{q,t}Q_\lambda(q,t)=P_{\lambda'}(t,q)\). See [Macdonald, “A new class of symmetric functions,” §3, Theorem (3.5)](https://www.mat.univie.ac.at/~slc/opapers/s20macdonald.pdf). Since plethystic negation sends every \(p_k\) to \(-p_k\), homogeneity gives

\[
Q_\lambda[-cG;q,t]
=(-1)^{|\lambda|}P_{\lambda'}(G;t,q).
\]

Consequently,

\[
\boxed{
\Phi_N(F,G)
=\sum_\lambda(-1)^{|\lambda|}a_{N,\lambda}
P_\lambda(F;q,u^{-1})
P_{\lambda'}(G;u^{-1},q).
}
\tag{6}
\]

All these identities are first read over the generic rational parameter field. Apparent poles introduced by the ordinary Macdonald basis cancel in the sum. The original integral and the [finite source pole theorem](ward-node-finite-source-pole.md) give continuation to every strict parameter bidisk.

For \(m,n<\infty\), the first factor in (6) vanishes unless \(\ell(\lambda)\le m\), while the second vanishes unless \(\lambda_1\le n\). Hence

\[
\boxed{
\Phi_N(F,G)
=
\sum_{\lambda\subseteq(n^m)}
(-1)^{|\lambda|}a_{N,\lambda}
P_\lambda(F;q,u^{-1})
P_{\lambda'}(G;u^{-1},q).
}
\tag{7}
\]

In particular,

\[
\boxed{
\deg_{f_i}\Phi_N\le n,\qquad
\deg_{g_j}\Phi_N\le m,\qquad
\deg_F\Phi_N=\deg_G\Phi_N\le mn
}
\tag{8}
\]

where the last display means that every nonzero bihomogeneous component has bidegree \((r,r)\) with \(r\le mn\). The individual-letter bounds follow from monomial triangularity: every monomial partition \(\mu\) of \(P_\lambda\) satisfies \(\mu\preceq\lambda\), hence \(\mu_1\le\lambda_1\). These bounds are independent of \(N\).

This is an upper bound, and it can be attained: at \(N=0\), \(\Phi_0=C\) has degree \(n\) in each \(f_i\), degree \(m\) in each \(g_j\), and bidegree \((mn,mn)\). It does not imply a degree bound independent of growing alphabet dimensions.

There is also a stable Schur support restriction. Write

\[
\Phi_N
=\sum_{r\ge0}\sum_{\alpha,\beta\vdash r}
(\Phi_{N,r})_{\alpha\beta}s_\alpha(F)s_\beta(G).
\]

The Schur expansion of \(P_\lambda\) is triangular in dominance order. A nonzero summand in (6) therefore requires
\(\alpha\preceq\lambda\) and \(\beta\preceq\lambda'\).
Conjugation reverses dominance, so

\[
\boxed{
(\Phi_{N,r})_{\alpha\beta}=0
\quad\text{unless}\quad
\alpha\preceq\beta'.
}
\tag{9}
\]

This statement does not majorize the entries of the triangular matrix.

On its conjugate diagonal, the only contributing partition is \(\lambda=\alpha=\beta'\). Since each ordinary Macdonald function is monic triangular in the Schur basis,

\[
(\Phi_{N,r})_{\alpha,\alpha'}=(-1)^r a_{N,\alpha}.
\tag{9a}
\]

## One collision

For \(N\ge1\), let \(F^{(i)}\) replace \(f_i\) by \(qf_i\), and let \(G^{(j)}\) replace \(g_j\) by \(ug_j\). At a generic point of the divisor \(f_i g_j=1\), define

\[
E_{ij}(F,G)
=
\prod_{a\ne i}\frac{1-u f_a/f_i}{1-f_a/f_i}
\prod_{b\ne j}\frac{1-q f_i g_b}{1-f_i g_b}.
\tag{10}
\]

The original source has the residue identity

\[
\boxed{
\left.(1-f_i g_j)P_N(F,G)\right|_{f_i g_j=1}
=(1-qu)E_{ij}(F,G)
\left.P_{N-1}(F^{(i)},G^{(j)})\right|_{f_i g_j=1}.
}
\tag{11}
\]

The identity is between rational functions on the collision divisor. A source-letter coincidence that makes an individual factor of \(E_{ij}\) singular is handled only after the rational identity is combined and continued.

To prove (11), write

\[
b=\frac{1-qu}{(1-q)(1-u)},\qquad
\phi(v)=\frac{(1-v)(1-quv)}{(1-qv)(1-uv)}.
\]

Then (1) has the contour representation

\[
\begin{aligned}
P_N
={}&\frac{b^N}{N!}
\oint\prod_{a=1}^N\frac{dz_a}{2\pi iz_a}
\prod_{a\ne b}\phi(z_a/z_b)\\
&\quad\times
\prod_{a=1}^N
\left[
\prod_i\frac{1-u f_i z_a}{1-f_i z_a}
\prod_j\frac{1-qg_j/z_a}{1-g_j/z_a}
\right].
\end{aligned}
\tag{12}
\]

Start in the usual small-source chamber. Fix \(g_j\) near the unit circle from inside, keep the other source letters small, and continue \(f_i\) until \(a=1/f_i\) lies just outside \(g_j\). Deform each integration contour so it still encloses \(g_j\) and excludes \(a\). The deformations can be confined to an annulus \(\rho<|z|<1\), with \(|q|,|u|<\rho\); hence no pair pole occurs during a deformation. This supplies a nonempty parameter chamber in which the following local contour computation is valid.

Replacing all deformed contours by fixed unit circles subtracts the residues at \(z_a=a\). A term capturing this same pole in two variables vanishes: their pair factor has a double zero when the variables coincide, which removes the second source pole after the first capture. Thus the only possible singular contribution as \(f_i g_j\to1\) comes from the \(N\) identical single-capture terms. The fixed-circle integral is regular at that limit because both colliding poles remain a positive distance from its integration circles.

For the captured variable, the negative of the residue at \(z=a=1/f_i\), multiplied by \(1-f_i g_j\) and by its diagonal factor \(b\), tends to \(1-qu\). Every other source letter contributes exactly (10), evaluated at the collision.

For each remaining variable, put \(v=f_i z\). At \(f_i g_j=1\),

\[
\begin{aligned}
&\phi(v)\phi(v^{-1})
\frac{1-uv}{1-v}
\frac{1-qv^{-1}}{1-v^{-1}}\\
&\hspace{1cm}=
\frac{1-quv}{1-qv}
\frac{1-quv^{-1}}{1-uv^{-1}}.
\end{aligned}
\tag{13}
\]

The right side is precisely the source obtained by \(f_i\mapsto qf_i\) and \(g_j\mapsto ug_j\). The \(N\) choices of captured variable change \(1/N!\) into \(1/(N-1)!\). The remaining fixed contours are admissible for these shifted sources in the same chamber. This proves (11) there. The finite source pole theorem makes both sides rational, so the identity extends to generic parameters and then wherever their continued values exist.

Multiplication by the inverse Cauchy kernel removes all factors in (11). Indeed, on \(f_i g_j=1\),

\[
\left.\frac{C(F,G)}{1-f_i g_j}\right|
(1-qu)E_{ij}(F,G)
=
\left.C(F^{(i)},G^{(j)})\right|.
\]

Therefore the enlarged numerator satisfies the especially simple identity

\[
\boxed{
\left.\Phi_N(F,G)\right|_{f_i g_j=1}
=
\left.\Phi_{N-1}(F^{(i)},G^{(j)})\right|_{f_i g_j=1},
\qquad N\ge1.
}
\tag{14}
\]

Because both sides are polynomials in the finite source alphabets with rational parameter coefficients, (14) continues across nongeneric source coincidences. The \(N=0\) boundary vanishes on every such collision, directly from (3).

## Exact interpolation

Fix one source letter \(x=f_i\), and assume temporarily that the \(g_j\) are distinct and nonzero. By (8), \(\Phi_N\) has degree at most \(n\) in \(x\). Its values at the \(n+1\) points \(x=0,1/g_1,\ldots,1/g_n\) are given by alphabet deletion and (14). Lagrange interpolation gives

\[
\boxed{
\begin{aligned}
\Phi_N(F,G)
={}&
\prod_{j=1}^n(1-xg_j)\,
\Phi_N(F\setminus x,G)\\
&+
\sum_{j=1}^n
xg_j
\prod_{k\ne j}\frac{1-xg_k}{1-g_k/g_j}\,
\Phi_{N-1}\!\left(
F\big|_{x=q/g_j},
G\big|_{g_j=ug_j}
\right),
\qquad N\ge1.
\end{aligned}
}
\tag{15}
\]

All letters not displayed in the substitutions retain their original values. In particular, the collision summand has no remaining dependence on \(x\).

The right side is a polynomial after summation. Its apparent denominators at \(g_j=g_k\) are removable, and repeated letters are interpreted by polynomial continuation, equivalently by confluent interpolation. Taking absolute values of its individual summands before these cancellations need not give a uniform estimate.

The first term reduces the number of \(F\)-letters and leaves \(N\) fixed; each collision term reduces \(N\). The boundary data (3) therefore make (15) a terminating exact recursion. Swapping \(F,G\) and \(q,u\) gives the corresponding recursion in a \(G\)-letter.

## Disjoint collision

Let \(M=\{(i_a,j_a):1\le a\le k\}\) be a matching, meaning that the \(i_a\) are distinct and the \(j_a\) are distinct. Impose \(f_{i_a}g_{j_a}=1\) for all its pairs. If \(k\le N\), repeated application of (14) yields

\[
\boxed{
\left.\Phi_N(F,G)\right|_M
=
\left.
\Phi_{N-k}
\left(
F\big|_{f_i\mapsto qf_i,\ i\in I},
G\big|_{g_j\mapsto ug_j,\ j\in J}
\right)
\right|_M.
}
\tag{16}
\]

The order of the captures does not matter. A shift at one pair changes neither letter in another disjoint pair, so every remaining collision continues to hold and each selected letter shifts exactly once.

For \(k=N+1\), the first \(N\) captures lead to \(\Phi_0\). Its product (3) still contains the unshifted factor associated with the final pair. Hence

\[
\boxed{
\left.\Phi_N(F,G)\right|_M=0
\qquad\text{whenever }|M|\ge N+1.
}
\tag{17}
\]

Over the field \(K=\mathbb Q(q,u)\), this implies

\[
\Phi_N\in
\bigcap_{\substack{M\text{ a matching}\\|M|=N+1}}
\bigl(1-f_i g_j:(i,j)\in M\bigr)
\quad\text{in }K[F,G].
\tag{18}
\]

Each ideal in (18) is prime: its quotient replaces the selected pairs by independent invertible variables, leaving all unselected variables free. Thus polynomial vanishing on the matching locus gives the claimed ideal membership. If polynomial coefficients in \(q,u\) are desired, multiply \(\Phi_N\) by the finite axis denominator \(\prod_{k=1}^N(1-q^k)(1-u^k)\) from the source pole theorem.

One can express the same geometry without inverse-product equations. Put \(G=Y^{-1}=(y_1^{-1},\ldots,y_n^{-1})\) and

\[
\mathcal R_N(F,Y)
=\left(\prod_{j=1}^ny_j^m\right)\Phi_N(F,Y^{-1}).
\tag{19}
\]

The bounds (8) show that \(\mathcal R_N\) is a separately symmetric polynomial, homogeneous of total degree \(mn\), with
\(\deg_{f_i}\mathcal R_N\le n\) and
\(\deg_{y_j}\mathcal R_N\le m\).
Equation (17) becomes vanishing at \(f_{i_a}=y_{j_a}\) for \(N+1\) disjoint pairs. Thus \(\mathcal R_N\) vanishes when
\(\prod_i(z-f_i)\) and \(\prod_j(z-y_j)\) have at least \(N+1\) distinct common roots, and on the closure of that locus. This provides a connection with the common-root locus described by subresultants. No generation statement for a subresultant ideal, multiplicity bound, or coefficient estimate is inferred here.

## Grouped Hall vertex

The sum over \(j\) in (15) can be written without any Lagrange denominators. This gives an exact operator formulation, but also identifies an obstruction to bounding an isolated one-sided mode by a polynomial in source degree.

Let \(h_a^{\perp,F}\) denote the Hall adjoint of multiplication by \(h_a(F)\), and define the lowering operator on the \(G\)-alphabet by

\[
\tau_k^{(u)}
=[z^k]\operatorname{Exp}[(u-1)zG]^\perp.
\]

Equivalently,
\(H[G+(u-1)z]=\sum_{k\ge0}z^k\tau_k^{(u)}H[G]\).
Here \(u\) is an ordinary one-letter alphabet, so
\(p_\ell[u-1]=u^\ell-1\).
Define the Hall–Littlewood vertex mode

\[
\mathsf H_b^{(u)}
=\sum_{k\ge0}h_{b+k}(G)\tau_k^{(u)},
\qquad h_s=0\quad(s<0).
\tag{20}
\]

Each such sum is finite on a homogeneous input. Its generating vertex is

\[
\sum_{b\in\mathbb Z}\mathsf H_b^{(u)}z^b
=
\operatorname{Exp}[zG]\,
\operatorname{Exp}[(u-1)G/z]^\perp.
\tag{21}
\]

Write \(F\) for the alphabet with the distinguished letter \(x\) deleted, and put \(C_x(G)=\prod_j(1-xg_j)\). The complete collision sum in (15) is exactly

\[
\boxed{
C_x(G)
\sum_{d\ge1}x^d
\sum_{a=0}^n q^a\,
\mathsf H_{d-a}^{(u)}
h_a^{\perp,F}\Phi_{N-1}(F,G).
}
\tag{22}
\]

To see this, first expand
\[
\Phi_{N-1}(F+q/g_j,G)
=\sum_{a=0}^n q^ag_j^{-a}
h_a^{\perp,F}\Phi_{N-1}(F,G).
\]
The upper limit is the individual-letter degree bound (8). The shift \(g_j\mapsto ug_j\) is
\(\sum_{k\ge0}g_j^k\tau_k^{(u)}\).
Finally use the divided-difference identity

\[
\sum_{j=1}^n
\frac{g_j^s}{\prod_{\ell\ne j}(1-g_\ell/g_j)}
=h_s(G),
\qquad s\ge1-n,
\tag{23}
\]

with \(h_s=0\) for \(1-n\le s<0\). In the coefficient of \(x^d\), the exponent is \(s=d-a+k\ge1-n\), so (23) applies. Expanding \(xg_j/(1-xg_j)\) and recombining yields (22). This proves denominator cancellation at the operator level. The expression in (22), including its prefactor \(C_x\), is polynomial after the sum is combined.

The individual modes in (20) do not have a uniform polynomial Hall norm. Define the ordinary Bernstein operator by

\[
\mathsf B_b=\sum_{\ell\ge0}(-1)^\ell
h_{b+\ell}e_\ell^\perp.
\]

Splitting \(u-1\) in (21) gives

\[
\mathsf H_b^{(u)}
=\sum_{a\ge0}u^a\mathsf B_{b+a}h_a^\perp.
\tag{24}
\]

Take the staircase \(\delta_k=(k,k-1,\ldots,1)\) and \(b\ge k\). For every horizontal strip \(\delta_k/\mu\), the Bernstein operator in (24) simply prepends a row: \(b+|\delta_k|-|\mu|\ge\mu_1\), so no straightening or sign occurs. Thus

\[
\mathsf H_b^{(u)}s_{\delta_k}
=
\sum_{\delta_k/\mu\text{ horizontal}}
u^{|\delta_k|-|\mu|}
s_{(b+|\delta_k|-|\mu|,\mu)}.
\tag{25}
\]

All displayed output partitions are distinct. For a staircase, the horizontal-strip choices independently remove zero or one box from each of its \(k\) rows. Hence, at real \(0<U<1\),

\[
\boxed{
\left\|\mathsf H_b^{(U)}s_{\delta_k}\right\|_{\mathrm{Hall}}^2
=(1+U^2)^k,\qquad b\ge k.
}
\tag{26}
\]

Taking \(b=k\), the input and output degrees are both \(O(k^2)\), while the norm grows as \(\exp(c_Uk)\). Therefore no bound polynomial in the input and output degrees can hold uniformly for the isolated mode \(\mathsf H_b^{(U)}\). This is already an ordinary real-parameter norm obstruction, and does not arise from taking a Taylor coefficient majorant.

Equation (26) does not give a lower bound for the actual recursive source. In (22), the inverse Cauchy factor, the sum over \(a\), and the correlated two-alphabet input are all retained. They can cancel or restrict directions that are freely available to the isolated mode. The obstruction rules out only the proposed argument that estimates each grouped one-sided mode separately by a polynomial and then iterates that estimate in rank. No bound or counterexample for the complete thin or mixed block follows from it.

## Remaining estimate

Equations (7), (9), (14), (15), and (22) supply exact finite-dimensional algebraic structure for the full source. They retain correlations that are lost when the original contour kernel is majorized factor by factor. The missing quantitative step is to control the complete grouped interpolation in the Hall or Schur matrix norm while the source alphabets grow. The Lagrange denominators are removable only after summation; estimating them individually can introduce artificial singularities and dimension costs. Even after they are canceled, the one-sided mode estimate in (26) shows that further use of the coupled source is essential.

Accordingly, this note establishes the rank-lowering recursion, the sharp general finite-alphabet degree bound, and matching-locus vanishing. It does not establish a universal source-degree base with a subquadratic rank prefactor for the complete thin or mixed source block.
