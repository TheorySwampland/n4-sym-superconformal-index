# Frobenius extraction of the complete character source

The complete character trace has an exact finite-superalphabet extraction in Frobenius coordinates. The apparent poles in its Cauchy determinant do not restrict the coefficient contours: crossing one of them gives zero for the required nonnegative arm and leg exponents. Consequently geometrically decreasing, interleaved source radii give a coefficient cost at most \(16^{\kappa_*(\tau)}s^{-|\tau|}\), with a total alphabet radius at most \(s/2\), independently of the tail Durfee side. This extends the single-hook identity in [the grouped hook trace](ward-thin-profile-obstruction.md#grouped-hook-trace). It is an algebraic reduction of the full grouped Ward operator, not an estimate for the remaining finite-alphabet trace.

## Source identity

Let \(\tau\vdash b\) have Durfee side \(D\) and Frobenius coordinates

\[
\tau=(a_1,\ldots,a_D\mid c_1,\ldots,c_D),
\qquad
a_i=\tau_i-i,\qquad c_i=\tau_i'-i.
\]

Thus

\[
b=\sum_{i=1}^D(a_i+c_i+1),
\qquad
\kappa_*(\tau)=\sum_{i=1}^D i(a_i+c_i+1).
\tag{1}
\]

The second identity follows by decomposing the diagram into its principal diagonal hooks: every cell of the \(i\)-th hook has \(\min(\text{row},\text{column})=i\).

For \(d-b\geq\tau_1\), put \(\mu=(d-b,\tau)\). Define the complete finite-degree source

\[
Z_d(X,Y)
=\operatorname{Tr}_{\Lambda_d}
\left(\Psi_{A(X,Y)}\mathsf R_\xi\right),
\qquad
A_m(X,Y)=1+\sum_{i=1}^D x_i^m-\sum_{j=1}^D(-y_j)^m.
\tag{2}
\]

Here \(\Psi_Ap_\nu=\prod_m A_m^{m_m(\nu)}p_\nu\). No spectral projector or finite-rank part of \(\mathsf R_\xi\) is separated. Then

\[
\boxed{
X_\mu
=[x_1^{a_1}\cdots x_D^{a_D}y_1^{c_1}\cdots y_D^{c_D}]
\det\!\left(\frac1{x_i+y_j}\right)_{i,j=1}^D
\prod_{i=1}^D\frac{1-x_i}{1+y_i}\,
Z_d(X,Y).
}
\tag{3}
\]

Initially the coefficient is read with every \(y\)-contour inside every \(x\)-contour. The next section removes this ordering restriction for (3).

To prove (3), let \(H(x)=\sum_{n\geq0}h_nx^n\) and \(E(y)=\sum_{n\geq0}e_ny^n\). For \(a,c\geq0\),

\[
[x^ay^c]\frac{H(x)E(y)}{x+y}
=\sum_{j=0}^c(-1)^j h_{a+j+1}e_{c-j}
=s_{(a+1,1^c)}.
\tag{4}
\]

Expand the determinant in

\[
\det\!\left(\frac1{x_i+y_j}\right)
\prod_iH(x_i)E(y_i).
\]

Each permutation term pairs one \(x_i\) with one \(y_j\). Equation (4), followed by the Giambelli determinant in Frobenius coordinates, identifies its indicated coefficient with \(s_\tau\).

The stable Bernstein formula for \(s_{(d-b,\tau)}\) first applies the substitution \(p_m\mapsto p_m-1\) to the tail and then induces each homogeneous term with the trivial representation of the residual degree. The substitution multiplies \(\prod_iH(x_i)E(y_i)\) by \(\prod_i(1-x_i)/(1+y_i)\). Induction assigns each permutation cycle either to the trivial residual part, to one of the \(x\)-letters, or to one of the exterior \(y\)-letters, giving precisely \(A_m\) in (2). Taking the trace against the complete \(\mathsf R_\xi\) proves (3). The extracted total tail degree is \(b\), so only nonnegative residual degrees occur.

## Contour crossing

Write

\[
\mathcal F_d(X,Y)=
\prod_i\frac{1-x_i}{1+y_i}\,Z_d(X,Y).
\]

It satisfies the exact cancellation property

\[
\left.\mathcal F_d(X,Y)\right|_{x_i=-y_j}
=\mathcal F_d(X\setminus x_i,Y\setminus y_j).
\tag{5}
\]

The paired letters cancel in every \(A_m\), and their two scalar prefactors also cancel. On \(x_i=-y_j\), the residue of the Cauchy determinant is, up to sign, its \((i,j)\)-minor. Hence the residue of the full source in (3) is independent of the colliding variable.

Suppose an \(x_i\)-contour crosses the pole \(-y_j\). After taking its residue, the remaining \(y_j\)-integral is a constant multiple of

\[
\oint y_j^{-a_i-c_j-2}\,\frac{dy_j}{2\pi i}=0,
\tag{6}
\]

because \(a_i,c_j\geq0\). The other source variables and parameters are spectators. Contours can be moved one at a time, with distinct radii throughout each crossing. Thus (3) has the same value for any positive source radii less than one such that no \(x_i\)-radius equals a \(y_j\)-radius. The poles at \(y_j=-1\) are not crossed.

This argument applies equally to the thermal sum \(\sum_d h^dZ_d\) on any domain where that sum is holomorphic. It uses cancellation of the full source at the collision, rather than a bound on its separated terms.

## Geometric radius bound

Fix \(0<s\leq1/4\), and use

\[
|x_i|=s\,4^{-i},
\qquad
|y_i|=\frac{s}{2}\,4^{-i},
\qquad 1\leq i\leq D.
\tag{7}
\]

Every ratio of an \(x\)-radius to a \(y\)-radius is an odd power of two, so the contours are disjoint. Their total radius is

\[
\sum_i(|x_i|+|y_i|)\leq\frac{s}{2}.
\tag{8}
\]

Let \(M_{d,D}(s)\) denote the supremum of \(|Z_d|\) on this torus, with any fixed values of the Ward parameters for which the finite trace is defined. Since two unequal radii in (7) differ by at least half the larger one,

\[
\left|\frac1{x_i+y_j}\right|
\leq \frac{2}{|x_i|}
=2s^{-1}4^i.
\]

The determinant therefore obeys

\[
\left|\det\!\left(\frac1{x_i+y_j}\right)\right|
\leq D!\,2^D s^{-D}4^{D(D+1)/2}.
\tag{9}
\]

The scalar Bernstein prefactor has a bound independent of \(D\):

\[
\prod_i\left|\frac{1-x_i}{1+y_i}\right|
\leq
\exp\left(\sum_i|x_i|+2\sum_i|y_i|\right)
\leq e^{2s/3}\leq e^{1/6}.
\tag{10}
\]

Cauchy extraction in (3) now gives

\[
|X_\mu|
\leq e^{1/6}D!\,2^{D+\sum_i c_i}
4^{\kappa_*(\tau)}s^{-b}M_{d,D}(s).
\tag{11}
\]

Here the power of four is exactly \(\kappa_*(\tau)\) by (1); no estimate on an arm or leg length has been taken. Since

\[
D+\sum_i c_i\leq b\leq\kappa_*(\tau),
\qquad
D!\leq2^{D(D-1)/2}\leq2^{\kappa_*(\tau)},
\]

we obtain the explicit bound

\[
\boxed{
|X_{(d-b,\tau)}|
\leq e^{1/6}\,16^{\kappa_*(\tau)}s^{-b}M_{d,D}(s).
}
\tag{12}
\]

Thus a source norm on a total alphabet radius of order \(s\) gives an individual character norm with only a universal exponential in the physical shape penalty. In particular, replacing every source radius by \(s/D\) and paying \(D^b\) is unnecessary.

## Conditional relaxed-degree consequence

The preceding extraction identifies a sufficient analytic estimate precisely. Let

\[
\mathcal Z_D(h;X,Y)=\sum_{d\geq0}h^dZ_d(X,Y).
\]

Suppose that on larger fixed strict Ward parameter radii there are constants \(c>0\), \(C<\infty\), and a fixed integer \(k\geq0\), with \(c\) universal, such that

\[
\sup_{\substack{|h|=H\\
|x_i|=c(1-H)4^{-i}\\
|y_i|=\frac12c(1-H)4^{-i}}}
|\mathcal Z_D(h;X,Y)|
\leq
A\exp\!\left[C(D+1)^2(1-H)^{-k}\right].
\tag{13}
\]

We may decrease \(c\) to ensure \(c\leq1/4\). Constants \(A,C\) may depend on the fixed Ward radii; neither depends on \(d,b,D\). The supremum is also taken over those larger Ward parameter tori. Cauchy extraction on the larger tori transfers the result to their joint coefficient norm on any smaller fixed radii, with only a fixed multiplicative factor.

For \(b\geq1\), choose

\[
H=\frac d{d+b},
\qquad
1-H=\frac b{d+b}.
\tag{14}
\]

The elementary estimates

\[
H^{-d}\leq e^b,
\qquad
(1-H)^{-b}\leq2^b(d/b)^b
\leq2^b\binom db
\tag{15}
\]

hold for \(b\leq d\). The hook-dimension comparison from [the induced normalization note](ward-hall-induced-normalization.md),

\[
\binom db f^\tau\leq2^b f^{(d-b,\tau)}
\tag{16}
\]

then absorbs the binomial factor. Combining (12)–(16) yields a universal \(B\), depending only on the universal source radius \(c\), such that

\[
\boxed{
\|X_{(d-b,\tau)}\|_{\rho,Q,U}
\leq
A' f^{(d-b,\tau)}B^{\kappa_*(\tau)}
\exp\!\left[
C(D+1)^2\left(1+\frac db\right)^k
\right].
}
\tag{17}
\]

One may take \(B=64e/c\). We used \(f^\tau\geq1\), so no additional tail-dimension estimate is required.

For example, in the unresolved range

\[
b\geq\frac d{\log^2d},
\qquad
\kappa_*(\tau)\leq C_0b\log(b+1),
\tag{18}
\]

the Durfee square contributes

\[
\kappa_*(\tau)\geq
\sum_{i,j=1}^D\min(i,j)
=\frac{D(D+1)(2D+1)}6.
\tag{19}
\]

Consequently \(D=O((d\log d)^{1/3})\). For any fixed \(k\), the final exponential in (17) is therefore

\[
\exp\!\left[
O_{C,C_0,k}\!\left(
d^{2/3}(\log d)^{2k+2/3}
\right)\right]
=\exp(o(d)).
\tag{20}
\]

Thus (13), with any fixed thermal power \(k\), would close this entire range under the relaxed degree allowance. Equation (13) is not proved here. The completed result is the exact full-source identity, the contour-cancellation theorem, and the universal extraction bound (12).
