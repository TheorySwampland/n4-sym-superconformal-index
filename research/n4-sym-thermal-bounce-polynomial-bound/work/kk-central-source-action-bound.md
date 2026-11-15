# Uniform action bound for the central source

The actual positive central-ray source admits a two-sided bound with its exact classical action and only a polynomial loss. This holds on the entire nonnegative frequency–momentum quadrant, including the coalescing core and arbitrarily large momentum-to-frequency ratio. It does not require a uniform WKB expansion or endpoint matching constants.

Consequently, the normalized inverse source has the same suppressive gap as the paired bounce actions, with bounds for every fixed frequency and momentum derivative. This is a bound on a genuine denominator in the exact connection formula. The physical connection numerator requires the separate [open quotient argument](kk-open-horizon-quotient.md); the source theorem does not identify this inverse source with a bounce amplitude.

## Statement

Use the regular source $a(W,K)$ and ground transform of [kk-central-ray-source.md](kk-central-ray-source.md). Define

\[
Q=\sqrt{W^2+K^2},\qquad L=1+Q,
\qquad
\mathcal S(W,K)=\int_0^\infty
\sqrt{\frac{K^2}{1+x^4}+\frac{W^2x^4}{(1+x^4)^2}}\,dx.
\tag{1}
\]

For every $W,K\geq0$,

\[
\boxed{
\frac{e^{-2}}{2\sqrt2}\,L^{-4}e^{\mathcal S(W,K)}
\leq a(W,K)\leq e^{\pi/4}e^{\mathcal S(W,K)}.
}
\tag{2}
\]

These are deliberately coarse polynomial prefactors. In particular they do not assert the exact leading power or coefficient of a semiclassical expansion. The exponential is exact:

\[
\mathcal S(W,K)=W\mathcal H(K/W)
=\frac{\pi W}{2\sqrt2}
+\frac{W}{\sqrt2}\mathcal D(K/W),\qquad W>0,
\tag{3}
\]

where $\mathcal D$ is the [canonical action gap](kk-canonical-action-gap.md). At $W=0$, $\mathcal S(0,K)=\sqrt2\ell K$.

## Positive first-order system

Write $f=\chi g$, $\chi=(1+x^4)^{-1/4}$. The exact equation is

\[
(pg')'=Ug,\qquad
p=x\sqrt{1+x^4},\qquad
U=\frac{x^3}{(1+x^4)^{3/2}}
+\frac{K^2x}{\sqrt{1+x^4}}
+\frac{W^2x^5}{(1+x^4)^{3/2}}.
\tag{4}
\]

The regular solution has $g(0)=1$, $(pg')(0)=0$, and $g,g'\geq0$. Set

\[
Z=\sqrt{pU},\qquad q=Z/p,\qquad
v=\frac{pg'}Z,\qquad w=g+v,\qquad h=Z'/Z.
\tag{5}
\]

The crucial monotonicity is exact:

\[
Z^2=\frac{x^4}{1+x^4}+K^2x^2
+\frac{W^2x^6}{1+x^4},
\qquad
(Z^2)'=\frac{4x^3}{(1+x^4)^2}+2K^2x
+\frac{2W^2x^5(3+x^4)}{(1+x^4)^2}>0.
\tag{6}
\]

Thus $h>0$, while

\[
g'=qv,\qquad v'=qg-hv,\qquad
w'=qw-hv.
\tag{7}
\]

For completeness, $v/g$ starts at zero and satisfies

\[
(v/g)'=q[1-(v/g)^2]-h(v/g).
\]

The interval $[0,1]$ is forward invariant. Therefore

\[
0\leq v\leq g,\qquad g\leq w\leq2g,
\qquad (q-h)w\leq w'\leq qw.
\tag{8}
\]

This is an estimate of the exact regular solution, not a formal eikonal ansatz.

## Upper and lower bound

Let $q_*$ be the integrand in (1). Then

\[
q=\sqrt{q_*^2+\frac{x^2}{(1+x^4)^2}},
\qquad
q_*\leq q\leq q_*+\frac{x}{1+x^4}.
\tag{9}
\]

Since $w(0)=1$, the upper differential inequality in (8) gives

\[
a(W,K)=g(\infty)\leq\sup_x w(x)
\leq\exp\int_0^\infty q\,dx
\leq e^{\mathcal S+\pi/4}.
\tag{10}
\]

It is unnecessary to assume $v(\infty)=0$; at $W=K=0$ that assertion would fail. The established finite source limit and $g\leq w$ suffice.

For the lower bound take $\epsilon=L^{-1}$ and $R=L$. Since

\[
q_*\leq Q\quad(0<x<\epsilon),\qquad
q_*\leq Q/x^2\quad(x>R),
\]

the sum of the two omitted principal-action tails is at most $2Q/L\leq2$. Integrating the lower differential inequality yields

\[
w(R)\geq w(\epsilon)\frac{Z(\epsilon)}{Z(R)}
\exp\int_\epsilon^R q\,dx
\geq\frac{Z(\epsilon)}{Z(R)}e^{\mathcal S-2}.
\tag{11}
\]

The geometric residual in (4), although lower order in the action, keeps this bound uniform even at $K=0$:

\[
Z(\epsilon)\geq\frac1{\sqrt2L^2},\qquad
Z(R)^2\leq1+Q^2L^2\leq L^4.
\tag{12}
\]

Finally, $a\geq g(R)\geq w(R)/2$. Equations (11)–(12) prove (2) without excluding any value of $W/K$.

## Normalized inverse source

Define

\[
\mathcal R_c(W,K)=\frac{a(W,0)}{a(W,K)},\qquad
\Delta\mathcal S=\mathcal S(W,K)-\mathcal S(W,0).
\tag{13}
\]

The positive determinant representation also gives $0<\mathcal R_c\leq1$. The action bounds imply

\[
\boxed{
\mathcal R_c(W,K)\leq
2\sqrt2 e^{2+\pi/4}L^4 e^{-\Delta\mathcal S}.
}
\tag{14}
\]

There is likewise the coarse lower bound

\[
\mathcal R_c(W,K)\geq
\frac{e^{-2-\pi/4}}{2\sqrt2}(1+W)^{-4}
e^{-\Delta\mathcal S}.
\tag{15}
\]

For $K=W^{1/3}t$, $W\geq1$, the already proved action inequality gives

\[
\Delta\mathcal S\geq
\frac{4\ell}{3\,2^{3/4}}
\min(t^{3/2},tW^{1/3}).
\tag{16}
\]

Thus the all-ratio source suppression is proved with a polynomial loss, including the limiting frequency wall. This statement is stronger than an identity of classical actions; it applies to the exact positive source itself.

## Complex neighborhood and derivative bound

The derivative estimate follows from a fixed complex neighborhood in the *linear* parameters $W,K$, rather than an angular sector of fixed width. Let

\[
T_0=\frac{a_0^2\pi^2}{16},\qquad
0<\rho\leq\min\left(1,\frac1{4\sqrt{T_0}}\right).
\tag{17}
\]

The previous source note gives $\operatorname{Tr}H_0^{-1}\leq T_0$. For $|z_W-W|,|z_K-K|\leq\rho$, put $\widehat W=(W-2\rho)_+$, $\widehat K=(K-2\rho)_+$. The elementary scalar inequality

\[
\operatorname{Re}z_v^2\geq(v-2\rho)_+^2-2\rho^2
\quad(v\geq0)
\tag{18}
\]

and $0\leq b\leq1$ imply

\[
1+\operatorname{Re}T(z_W,z_K)
\geq1+T(\widehat W,\widehat K)-C,
\quad C=4\rho^2H_0^{-1},\quad
\|C\|\leq\operatorname{Tr}C\leq\tfrac14.
\tag{19}
\]

For an identity plus trace-class operator with strictly positive real part, factoring out that real part proves that its determinant modulus is at least the determinant of its real part. Also, for any $T\geq0$,

\[
\det(1+T-C)\geq\det(1+T)\det(1-C).
\tag{20}
\]

To see the latter, factor out $1+T$ and use the nonzero spectrum of $C^{1/2}(1+T)^{-1}C^{1/2}\leq C$. Finally $\det(1-C)\geq e^{-2\operatorname{Tr}C}\geq e^{-1/2}$. The exact Fredholm formula therefore gives

\[
|a(z_W,z_K)|\geq e^{-1/2}a(\widehat W,\widehat K)>0.
\tag{21}
\]

This proof permits small negative real squared parameters near either axis; it does not incorrectly apply a positive-pencil argument there.

The action is Lipschitz in the linear parameters, with

\[
|\mathcal S(W,K)-\mathcal S(\widehat W,\widehat K)|
\leq2\rho\left(\sqrt2\ell+\frac\pi{2\sqrt2}\right).
\tag{22}
\]

This follows from the triangle inequality for the two-component integrand in (1). For the numerator, the single-parameter positive determinant gives
$|a(z_W,0)|\leq a(|z_W|,0)\leq a(W+\rho,0)$.
Combining (2), (21) and (22) proves on this entire polydisc

\[
\left|\frac{a(z_W,0)}{a(z_W,z_K)}\right|
\leq C_\rho L^4 e^{-\Delta\mathcal S(W,K)}.
\tag{23}
\]

Cauchy's formula, using a circle of radius $\rho/2$ in each variable, now yields, for every fixed pair $j,m\geq0$,

\[
\boxed{
|\partial_W^j\partial_K^m\mathcal R_c(W,K)|
\leq C_\rho j!m!\left(\frac2\rho\right)^{j+m}
L^4e^{-\Delta\mathcal S(W,K)}.
}
\tag{24}
\]

In particular fixed powers of the coupled logarithmic derivative
$W\partial_W+(K/3)\partial_K$ have the same exponential and a polynomial prefactor at most $C_nL^{4+n}$. This is not a claim of a sharp order-zero frequency symbol: (24) has no extra $W^{-j}$ factor. It provides the polynomial derivative bounds needed for an exponentially damped source contribution.

## Remaining physical input

The [exact central connection](kk-central-ray-connection.md) contains the physical incoming solution and its open Wronskians. The normalized inverse central source is only one factor that can appear after those Wronskians are organized. The separate [open quotient theorem](kk-open-horizon-quotient.md) supplies an actual classical numerator bound by a single-horizon monodromy and negative-pencil energy estimate. Separation of the selected future-bounce term and the first effective insertion remain additional. Multiplying (24) by an unidentified numerator would not, by itself, prove a bounce estimate.

All statements here concern the actual classical scalar of mass $-3$ on the black-brane geometry. They neither control the finite-$\Gamma$ singular effective equation nor imply an exact finite-rank thermal amplitude bound. The algebraic identities underlying the positive comparison are checked by [kk-central-source-action-bound.py](kk-central-source-action-bound.py); the inequalities and determinant argument are given above.
