# Source anchor for every three-coset component

Date: 2026-10-28. Fourteenth analytic batch. Status: a new exact source comparison and a zero upper quadratic source-pressure theorem for all punctured-subgroup configurations, awaiting independent review. No normal determinant or original component incidence is inferred from this source bound.

## Common physical parameter

Use the same selected supporting fugacity at rank $N$ as in [soft-regulator-pressure.md](../work/soft-regulator-pressure.md). All subgroup indices below are evaluated at that **one physical fugacity**, rather than at independently chosen rank-dependent regulators. Write $\mathcal I_1$ for its original Cartan factor.

Let $N=3m$ and let $H\subset E_\tau$ be any finite subgroup of order $m$. Put

\[
K=[2]^{-1}H,\qquad |K|=4m,
\qquad S=K\setminus H,\qquad |S|=3m.
\tag{1}
\]

The quotient $K/H$ is the full two-torsion subgroup of $E_\tau/H$. Thus $S$ is the union of its three nonidentity cosets. The common translation needed to choose an $SU(3m)$ representative does not change any pair difference.

At the rational centre, the flavour has a nontrivial $Q$-primary part while $Q\nmid4m$. Its distance from every relevant subgroup contact is at least an inverse polynomial in $Qm$. The final tiny real selection remains inside this clearance. Therefore the three complete source products at $H,K,S$ are regular and nonzero at the selected physical parameter.

## Actual Bethe configuration

Let $\mathcal R$ be the complete physical multiplier from [the periodic-potential note](nonstandard-periodic-potential.md), and define its isogeny norm

\[
R_H(z)=\prod_{h\in H}\mathcal R(z+h).
\tag{2}
\]

This is elliptic on $E_\tau/H$. Its divisor is the balanced degree-three divisor with flavour equal to the image of $\alpha$: a simple zero at $-2\bar\alpha$, a double zero at $\bar\alpha$, and the reflected pole divisor. Moreover, $R_H(0)=-1$, since opposite points in $H$ cancel and each nonidentity two-torsion point has multiplier one. Thus (2) is exactly the normalized balanced degree-three multiplier on the quotient.

That multiplier equals one at each nonidentity two-torsion point. One proof is inversion: the value there is $\pm1$; its meromorphic dependence on the flavour and its limit one as the flavour tends to zero fix the positive sign. The identity extends through any removable specialization.

For a point in one of the three cosets of $S$, the internal row product is one, and the two cross-coset products are values of (2) at nonidentity two-torsion points. Hence

\[
\boxed{A_i(S)=1\quad\text{for every }i.}
\tag{3}
\]

The same holds for the standard subgroup configurations $H$ and $K$. These are actual physical Bethe configurations, independent of a choice of generic auxiliary target. The set $S$ is the $\xi=1$ point on the degree-three quotient-fiber continuous family.

## Exact source comparison

For a regular Bethe configuration $T$ of rank $r$, let $\mathcal Z_T$ denote the complete gamma numerator with Cartan factor $\mathcal I_1^{r-1}$. The exact [periodic source identity](nonstandard-periodic-potential.md), equation (7), allows its logarithmic pair sum to be computed using the periodic even potential $w$.

This step is essential: the original gamma pair kernel itself is not an elliptic function of a pair difference, so uncorrected pair counting would lose its period multipliers.

The ordered difference multiplicities in $S$ are

\[
\#\{(s,s')\in S^2:s-s'=g\}
=
\begin{cases}
3m,&g\in H,\\
2m,&g\in K\setminus H.
\end{cases}
\tag{4}
\]

For the diagonal-free pair sum $F_T=\sum_{i<j\in T}w(z_i-z_j)$ this gives

\[
F_S=\frac{3m}{2}\sum_{h\in H\setminus\{0\}}w(h)
+m\sum_{g\in K\setminus H}w(g)
=\frac12F_K+F_H.
\tag{5}
\]

Restoring the three exact Cartan powers proves

\[
\boxed{|\mathcal Z_S|^2
=|\mathcal I_1|\,|\mathcal Z_K|\,|\mathcal Z_H|^2.}
\tag{6}
\]

Equation (6) is an exact modulus identity at finite rank. No square-root phase convention is needed for the pressure result.

## All-isogeny source pressure

Write a standard subgroup as $H=H_{a,b,r}$, $ab=m$. Its two-division preimage is

\[
K=H_{2a,2b,2r}.
\tag{7}
\]

In particular, $K$ contains all of $E_\tau[2]$ and cannot be the cyclic basic subgroup. The inherited all-label numerator theorem applies to both ranks $m$ and $4m$ at the common physical parameter: $Q\nmid m,4m$, $Q\asymp\log^2m$, the scalar regulator tends to zero with $\delta\log m\to0$, and the horizontal flavour perturbation tends to zero. These are the actual uniformity conditions in its product, radial-comparison, and Fourier-tail arguments. The particular endpoints of the prime-selection interval are immaterial for these proportional auxiliary ranks.

If $H$ is nonbasic, both factors on the right of (6) have zero upper quadratic pressure. It remains to test the only positive basic source exception for $H$; one may not bound $K$ by zero and leave that exception untreated.

Let

\[
\tau_\infty=x+iy=-\frac5{24}+\frac{iL}{2\pi},
\qquad R=x^2+y^2.
\tag{8}
\]

For basic $H$, equation (7) gives the fixed-horizontal-label-two family for $K$. The exact cubic actions from the all-label numerator theorem are

\[
P_0=-\frac{17L}{648R^2}\left(R+\frac{17x}{36}\right),
\]
\[
P_{2,0}=-\frac{L}{324R^2}\left(4R-\frac x9\right).
\tag{9}
\]

Since the ranks of $K$ and $H$ are $4m$ and $m$, respectively, equation (6) gives the source rate

\[
\frac{P_0+8P_{2,0}}9
=-\frac{L}{5832R^2}
\left(81R+\frac{25x}{4}\right)<0.
\tag{10}
\]

The sign is elementary: at $x=-5/24$,

\[
81x^2+\frac{25x}{4}=\frac{425}{192}>0.
\]

Thus the negative action of the full two-division preimage more than removes the positive basic source exception. Consequently

\[
\boxed{
\limsup_{m\to\infty}\frac1{(3m)^2}
\max_{|H|=m}\log|\mathcal Z_{[2]^{-1}H\setminus H}|\le0.}
\tag{11}
\]

There are at most $m(1+\log m)$ subgroup labels, so

\[
\boxed{
\lim_{m\to\infty}\frac1{(3m)^2}
\log\!\left(1+\sum_{|H|=m}
|\mathcal Z_{[2]^{-1}H\setminus H}|\right)=0.}
\tag{12}
\]

Every subgroup shape, shear, and growing isogeny is present. This is a source theorem for a concrete nonstandard family at the common selected supporting fugacity. The restriction $3\mid N$ belongs to the geometry of this family and is not used to discard any rank in a claimed full-index theorem.

More generally, a fixed cusp $(C,d)$ for $H$ is taken by (7) to $(2C,2d)$ for $K$. Its exact source rate at $S$ is $[P_{C,d}+8P_{2C,2d}]/9$. The proof of (11) does not need to reclassify those already controlled cases.

## Normal and current boundary

The source identity does not imply a determinant comparison. For a character $\chi$ of $H$, the three-coset Jacobian block is obtained from the corresponding four-coset block of $K$ by removing one coset **and subtracting the interaction with that coset from each diagonal**. It is not an ordinary principal minor alone. An invertible full standard block can therefore coexist algebraically with a singular three-coset block; a physical Fay identity or a quantitative dual-symbol argument is still needed.

The original component also retains its zero-mode residue operation, its gauge-period cap cocycle, and the incidence assigned by the original annular current. Neither (11) nor (12) estimates those terms. In particular, the newly evaluated positive-rate basic transport cap in the original-cycle route rules out an indiscriminate claim that every original cap has zero pressure.

The entire nonstandard/continuous/contact complement to the original index remains unbounded at the required scale. Equations (6) and (12) provide an actual global source anchor for a complete isogeny family; they do not replace that missing current estimate.
