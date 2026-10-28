# Uniform offwall determinant in a growing cusp

Date: 2026-10-28. Twelfth targeted batch. Status: new uniform analytic bound, awaiting independent review. The exploration entry was reread in full and the eleventh continuation was read. The fixed-cusp theorem and exact crossed-strip aliases are inputs; they were not independently rerun. No parameter scan was used.

The actual normalized standard determinant has subquadratic inverse cost in every sufficiently deep offwall modular cusp, with the cusp data allowed to grow with rank. A convenient sufficient range is

\[
\boxed{Y\ge576Q\log(N+e),\qquad
g\beta_Q,\ 2g\beta_Q\notin\mathbb Z.}
\tag{1}
\]

Here $Y$ is the quotient cusp height defined below. More precisely, the intrinsic condition is $Y\eta\ge4\log(N+e)$, with the actual strip margin $\eta$. The complete determinant satisfies a uniform asymptotic with an $O(N)$ logarithmic remainder. Every hard, winding, and soft character is retained. Exact walls and smaller cusp heights remain outside the theorem.

## Physical point and modular conversion

Put $L=\log4$ and retain

\[
\log^2N\le Q=Q_N\le2\log^2N,\qquad Q\nmid N,
\qquad\delta=\frac{2L}{2Q-1},
\]
\[
\tau=-\frac5{24}+iy,
\qquad y=\frac{Q\delta}{2\pi},
\qquad
\alpha=-\frac{17}{36}+\frac{i\delta}{4\pi}.
\tag{2}
\]

The finite-rank determinant is exactly

\[
\mathscr D_H=\prod_{\chi\ne1}\Lambda_\chi,
\qquad
\mathcal B_H=(-1)^{N-1}\frac{\mathcal Z_H}{\mathscr D_H},
\qquad
H_N=(-1)^{N-1}N\mathscr D_H.
\tag{3}
\]

These are the eigenvalue and residue conventions of [the preceding determinant note](../work/bethe-determinant-pressure.md). In particular, the leading rank factors below belong to the actual determinant.

Take any

\[
\gamma=\begin{pmatrix}a_0&b_0\\c&d_0\end{pmatrix}\in\mathrm{SL}_2(\mathbb Z),
\qquad
w=c\tau+d_0,\quad R=|w|^2,
\]
\[
\tau'=\gamma\tau,\qquad
\alpha'=\frac\alpha w,
\qquad
p'=e^{2\pi i\tau'},\quad a'=e^{2\pi i\alpha'},
\qquad P'=-\log|p'|=\frac{2\pi y}{R}.
\tag{4}
\]

For an original label $(m,n,r)$, the transformed subgroup is exactly some $(M,g,r')$, where

\[
M=\gcd(N,cn,d_0m-cr),\qquad
g=N/M,\qquad0\le r'<g.
\tag{5}
\]

Indeed the vertical coordinates of the two transformed generators are $-c/m$ and $(d_0m-cr)/N$, whose generated subgroup in $\mathbb R/\mathbb Z$ has order $g$. Its horizontal kernel has order $M$, giving the asserted Hong–Liu form. Thus $g\mid N$, $M\mid N$, and $Q$ divides neither. The induced group isomorphism retains every character, including the shear carry.

Define the quotient cusp height

\[
\boxed{Y=\frac{Ny}{g^2R}=\frac{MP'}{2\pi g}.}
\tag{6}
\]

This differs by the bounded factor $y$ from the convention $N/(g^2R)$. Since $\tau$ stays in a fixed compact subset of the upper half-plane,

\[
R\asymp c^2+d_0^2,\qquad R\ge r_0>0,\qquad P'\le C,
\tag{7}
\]

with absolute constants, through all selected ranks and modular matrices. The balancing identities of the full kernel give the exact weight-one conversion

\[
\Lambda'_{\chi'}=w\Lambda_\chi,
\qquad
\mathscr D_{H'}=w^{N-1}\mathscr D_H.
\tag{8}
\]

## Exact strip margin

The transformed flavor has the form $\alpha'=A'+\beta_Q\tau'$ with real rational coefficients and

\[
\boxed{
\beta_Q=\frac{17c}{36}+\frac{24d_0-5c}{48Q}
=\frac{(68Q-15)c+72d_0}{144Q}.}
\tag{9}
\]

An integral period shift of $\alpha'$ leaves the complete kernel unchanged. The floor indices below can therefore be reduced before use; their absolute size never enters a bound.

Suppose that $g\beta_Q$ and $2g\beta_Q$ are not integers. Write

\[
t=\{g\beta_Q\}\in(0,1)\setminus\{1/2\},
\quad
\eta_D=\min(t,1-t),\quad
\eta_E=|1-2t|,
\]
\[
\boxed{
\eta=\min(\eta_D,\eta_E)
=\min\{\operatorname{dist}(g\beta_Q,\mathbb Z),
\operatorname{dist}(2g\beta_Q,\mathbb Z)\}>0.}
\tag{10}
\]

One has $2\eta_D+\eta_E=1$ and $0<\eta\le1/3$. Let

\[
B=\lfloor g\beta_Q\rfloor,\qquad A=\lfloor2g\beta_Q\rfloor,
\qquad\sigma=4B-2A+1\in\{1,-1\}.
\]

The exact crossed-strip parameters are

\[
\begin{array}{c|c|c|c|c}
&D&E&j&k\\ \hline
t<1/2&a'/(p')^{B/g}&(p')^{(2B+1)/g}/(a')^2&-B&2B+1\\
t>1/2&(p')^{(B+1)/g}/a'&(a')^2/(p')^{(2B+1)/g}&B+1&-(2B+1).
\end{array}
\tag{11}
\]

All powers use the displayed additive period. They obey

\[
D^2E=(p')^{1/g},\qquad2j+k=1,
\qquad
-\log|D|=\frac{P'\eta_D}{g},\quad
-\log|E|=\frac{P'\eta_E}{g}.
\tag{12}
\]

Thus the only small radial parameter needed for the alias estimates is

\[
s=\frac{P'\eta}{g},\qquad\rho=e^{-s},\qquad
\rho^M=e^{-2\pi Y\eta}.
\tag{13}
\]

## Uniform complete alias

For $\zeta_\nu=e^{-2\pi i\nu/g}$, the inherited exact coefficient and factor are

\[
F_{\ell,\nu}=\sigma-\Phi_{\ell,\nu}
=\sigma\frac{(1-D^\ell\zeta_\nu^j)^2
(1-E^\ell\zeta_\nu^k)}{1-(p')^{\ell/g}\zeta_\nu},
\tag{14}
\]

This is the arbitrary-floor identity proved in the fixed-cusp calculation. Put $A_s=(1-e^{-s})^{-1}$. Since $P'/g\ge3s$, it gives, for every $\ell\ge1$ and every vertical character,

\[
|F_{\ell,\nu}|\ge\frac1{2A_s^3},\qquad
|\Phi_{\ell,\nu}|\le6A_s\rho^\ell,
\qquad
A_s\le1+s^{-1}.
\tag{15}
\]

For example, with $U=D^\ell\zeta_\nu^j$, $V=E^\ell\zeta_\nu^k$, and $W=U^2V$, the numerator of $\sigma- F$ is $2U-U^2+V-2UV$. Hence the second estimate is a complete-source bound, independent of the floor indices and of the phases.

The exact finite-group aliases then give, for $1\le b<M$,

\[
\frac{\Lambda'_{b,\nu}}M
=\sigma F_{b,\nu}F_{M-b,-\nu-r'}
+O\left(A_s^2\frac{\rho^M}{1-\rho^M}\right).
\tag{16}
\]

The endpoint product is retained before estimating its error. Dividing by (15), multiplying all $(M-1)g$ hard modes, and extending the two endpoint products to their complete Euler product is legitimate with total relative error bounded by

\[
\mathcal E=C N\left(1+g+\frac{g}{P'\eta}\right)^8e^{-2\pi Y\eta},
\tag{17}
\]

provided $\rho^M\le1/2$ and $\mathcal E$ is sufficiently small. The extra $g$ in (17) also covers the nonzero winding-mode errors below. This explicit polynomial is deliberately nonoptimal.

Define

\[
d_j=\gcd(g,j),\qquad d_k=\gcd(g,k).
\]

The exact hard Euler factor is

\[
\boxed{
\mathcal D_\infty
=\prod_{\ell\ge1}
\left[
\frac{(1-D^{\ell g/d_j})^{2d_j}
(1-E^{\ell g/d_k})^{d_k}}
{1-(p')^\ell}
\right]^2,}
\tag{18}
\]

It comes from multiplication over every vertical character; the shear is retained in the finite aliases and permutes the endpoint factors in this product.

## Euler cost without a gcd restriction

For $u>0$,

\[
\sum_{\ell\ge1}-\log(1-e^{-u\ell})\le\frac{\pi^2}{6u}.
\]

Consequently the complete factor (18) obeys

\[
\boxed{
|\log|\mathcal D_\infty||
\le\frac C{P'}
\left(\frac{d_j^2}{\eta_D}+\frac{d_k^2}{\eta_E}+1\right)
\le\frac{Cg^2}{P'\eta}
=\frac{CN}{Y\eta}.}
\tag{19}
\]

The final equality absorbs $2\pi$ into $C$. Only $d_j,d_k\le g$ was used. No inherited bound $d_j,d_k<Q$ is assumed after a growing modular transformation. Large gcds, repeated cyclic residues, and large floor indices are all allowed.

## Complete vertical product

For $1\le\nu<g$, the exact winding value is

\[
e_\nu=\sigma\frac{(1-\zeta_\nu^j)^2(1-\zeta_\nu^k)}{1-\zeta_\nu}.
\tag{20}
\]

When it is nonzero, root separation gives $cg^{-3}\le|e_\nu|\le Cg$. The complete vertical alias differs from $e_\nu$ by at most $CA_s\rho^M/(1-\rho^M)$, so (17) controls the product of these relative errors.

The zero sets

\[
\mathcal Z_D=\{1\le\nu<g:\zeta_\nu^j=1\},\qquad
\mathcal Z_E=\{1\le\nu<g:\zeta_\nu^k=1\}
\]

are disjoint because $2j+k=1$. Their sizes are $d_j-1$ and $d_k-1$. Every actual soft eigenvalue has the uniform relative expansion

\[
\begin{aligned}
\Lambda'_{0,\nu}
&=2\sigma M(1-\cos(2\pi\nu k/g))
E^M\zeta_{-r'}^k[1+O(\rho^M)],&&\nu\in\mathcal Z_D,\\
\Lambda'_{0,\nu}
&=4\sigma M(1-\cos(2\pi\nu j/g))
D^M\zeta_{-r'}^j[1+O(\rho^M)],&&\nu\in\mathcal Z_E.
\end{aligned}
\tag{21}
\]

The relative constants in (21) are absolute. For the first set, the symmetric difference of $(1-U)^2(1-Vz)/(1-U^2Vz)$ factors exactly as

\[
2V(1-\cos\theta)
\frac{(1-U)^2(1-U^2)(1+U^2V)}
{(1-U^2V)(1-U^2Vz)(1-U^2V/z)},\qquad z=e^{i\theta}.
\]

Its leading coefficient is uniform even when $\theta$ is small. The second set follows by expanding $(1-Uz)^2(1-V)/(1-U^2Vz^2)$ and using $1-\cos(\ell\theta)\le\ell^2(1-\cos\theta)$. In both cases the higher alias harmonics have a relative geometric tail. Thus (21) does not discard modes whose cusp limit is zero.

Let $\mathcal V$ be the product of all explicit leading factors in (20)–(21), after removing the factor $M$ from every vertical eigenvalue. The only radial soft loss is

\[
M(d_j-1)(-\log|E|)+M(d_k-1)(-\log|D|)
\le MP'.
\tag{22}
\]

The trigonometric soft products can even be multiplied exactly: their moduli are $d_j^2$ and $2^{d_k-1}d_k^2$. Together with the nonzero winding factors, this proves the uniform estimate

\[
\boxed{|\log|\mathcal V||\le MP'+Cg\log(g+1).}
\tag{23}
\]

## Uniform determinant theorem

Combining all $N-1$ actual characters yields

\[
\mathscr D_{H'}
=M^{N-1}\sigma^{N-g}\mathcal D_\infty\mathcal V
[1+O(\mathcal E)].
\tag{24}
\]

For $\mathcal E\le1/2$ with a sufficiently small absolute adjustment, (8), (19), and (23) imply

\[
\boxed{
\left|\log|\mathscr D_H|
-\frac{N-1}{2}\log\left(\frac{NY}{y}\right)\right|
\le C\left(MP'+g\log(g+1)+\frac{N}{Y\eta}+\mathcal E\right).}
\tag{25}
\]

The identity in the leading term is exact: $M/\sqrt R=\sqrt{NY/y}$.

Now assume

\[
\boxed{Y\eta\ge4\log(N+e).}
\tag{26}
\]

Equation (6) gives

\[
1+g+\frac{g}{P'\eta}
=1+g+\frac{N}{2\pi gY\eta}\le CN,
\]

so $\mathcal E\le CN^9(N+e)^{-8\pi}=O(N^{-16})$. Also $\eta\le1/3$ implies $Y\ge12\log(N+e)$. By (7), this bounds $g\le C\sqrt{N/\log(N+e)}$, while $MP'\le CN/g\le CN$. The right side of (25) is therefore $O(N)$, with a constant independent of all cusp data:

\[
\boxed{
\log|\mathscr D_H|
=\frac{N-1}{2}\log\left(\frac{NY}{y}\right)+O(N),
\qquad Y\eta\ge4\log(N+e).}
\tag{27}
\]

In particular every selected determinant is nonzero for all sufficiently large ranks. Since $Y\le CN$ and $Y\ge12\log(N+e)$, equation (27) also gives the uniform $|\log|\mathscr D_H||=O(N\log N)$ and hence the desired subquadratic inverse cost. No raw $U(1)$, center, or Weyl factor was added or omitted.

## Arithmetic range and exact wall

Write

\[
K_0=24d_0-5c.
\]

By (9), every nonzero wall distance in (10) is at least $1/(144Q)$. Thus (1) implies (26), through all integer ranks and all original shears.

The prime condition has a precise role. Since $Q\nmid g$ and $Q>5$, either exact wall forces

\[
\boxed{Q\mid K_0.}
\tag{28}
\]

This divisibility is necessary, not sufficient. If $K_0=QT$, then

\[
\beta_Q=\frac{68c+3T}{144}.
\]

In that case there is an exact wall precisely when

\[
72\mid g(68c+3T),
\tag{29}
\]

with divisibility by $144$ distinguishing $g\beta_Q\in\mathbb Z$ from a half-integer wall. If (29) fails, then $\eta\ge1/144$ and the sharper sufficient range is

\[
\boxed{Y\ge576\log(N+e),\qquad Q\mid K_0,
\qquad72\nmid g(68c+3K_0/Q).}
\tag{30}
\]

No restriction on common factors of $g,j,k$ beyond their actual definitions was used. This avoids importing an invalid $\gcd<Q$ estimate into growing-cusp data.

## Scope

For every nonbasic label admitting an offwall representative in (26), the all-label numerator theorem and (27) give zero upper quadratic pressure for its actual grouped residue. The same holds for the absolute sum of any such selected labels, since the total number of standard labels is polynomial in rank. The numerator is still evaluated in the original physical coordinates; (8) transforms only the exact determinant.

The result leaves exact-wall representatives, and offwall representatives with $Y\eta<4\log(N+e)$, unestimated. In particular a claim uniform over compact quotient shapes or over every growing cusp does not follow. Nonstandard and continuous roots, scalar contacts, original-cycle incidence, and original four-charge coefficient extraction remain separate.
