# Distinct-content envelope for a marked Ward block

The active-cell expansion of [ward-block-kms.md](ward-block-kms.md) carries distinct nonnegative grid contents before normal ordering. This note proves that their elementary-symmetric sums remain summable even after multiplication by any fixed power of a factorial. If the activity assigned to each active cell grows polynomially in the total mark count, the resulting cost is subexponential in that count. Its constants may depend on the two strict tangential radii; its exponential rate can be arbitrarily small. This is an analytic ingredient for a complete paired estimate, not that estimate itself. The derivation is new and awaits review.

## Grid estimate

Fix $0<Q,U<1$, write

$$
\beta=\min\{\log(1/Q),\log(1/U)\}>0,
\qquad
\mathcal C=\{Q^jU^i:i,j\geq0\},
$$

and regard different grid positions as different letters even if their values coincide. Let $e_r(\mathcal C)$ be the elementary symmetric function of this alphabet, with $e_0=1$. Set

$$
Z_{1/2}=\frac1{(1-\sqrt Q)(1-\sqrt U)},
\qquad
a=\frac{\sqrt2\,\beta}{3}.
$$

Then, for every integer $r\geq1$,

$$
\boxed{
e_r(\mathcal C)
\leq\frac{Z_{1/2}^{\,r}}{r!}
\exp\left(-a r^{3/2}+\beta r\right).
}
\tag{1}
$$

To prove this, order the integer distances $i+j$ of the grid positions increasingly, with multiplicity, as $k_1,k_2,\ldots$. There are $(k+1)(k+2)/2\leq(k+2)^2/2$ positions with distance at most $k$, so

$$
k_n\geq\sqrt{2n}-2.
$$

Consequently any $r$ distinct positions have total logarithmic energy at least

$$
\sum_{(i,j)\in S}\bigl(j\log(1/Q)+i\log(1/U)\bigr)
\geq\beta\left(\frac{2\sqrt2}{3}r^{3/2}-2r\right).
\tag{2}
$$

Split every content into two square-root factors. Bound the product of one set of factors by half of the energy estimate (2), and sum the remaining products. The elementary-symmetric estimate $e_r(x)\leq(\sum x)^r/r!$ gives

$$
e_r(\mathcal C)
\leq e^{-ar^{3/2}+\beta r}
e_r(\{Q^{j/2}U^{i/2}\})
\leq e^{-ar^{3/2}+\beta r}\frac{Z_{1/2}^r}{r!},
$$

as claimed. No assumption that the contents are numerically distinct is used.

## Factorial weight

For a fixed real $c\geq0$, define

$$
\mathcal E_c(x)=\sum_{r\geq0}(r!)^c e_r(\mathcal C)x^r,
\qquad x\geq0.
\tag{3}
$$

This series converges for every finite $x$. More quantitatively, put $c_+=\max\{c-1,0\}$ and

$$
B=\log Z_{1/2}+\beta+
\begin{cases}
2c_+\log_+(4c_+/a),&c_+>0,\\
0,&c_+=0,
\end{cases}
$$

$$
C_a=1+\frac23\left(\frac4a\right)^{2/3}\Gamma(2/3),
\qquad \log_+x=\max\{\log x,0\},
$$

with $\log_+0=0$. Then

$$
\boxed{
\mathcal E_c(x)
\leq C_a\exp\left[
\frac{64}{27a^2}\bigl(B+\log_+x\bigr)^3
\right].
}
\tag{4}
$$

Indeed, $\log(r!)\leq r\log r$. Maximizing $2c_+\log t-(a/2)t$ for $t>0$ gives

$$
c_+\log r\leq\frac a2\sqrt r+
2c_+\log_+(4c_+/a)
$$

when $c_+>0$; the corresponding statement is immediate when $c_+=0$. Inserting this bound in (1) shows that the $r$th term of (3) is at most

$$
\exp\left(-\frac a2 r^{3/2}+tr\right),
\qquad t=B+\log_+x.
$$

For $t\geq0$,

$$
tr-\frac a4r^{3/2}\leq\frac{64t^3}{27a^2}.
$$

The remaining sum is bounded using monotonicity:

$$
\sum_{r\geq0}e^{-ar^{3/2}/4}
\leq1+\int_0^\infty e^{-ax^{3/2}/4}\,dx=C_a.
$$

This proves (4), including the $r=0$ term.

## Polynomial mark dependence

Let $C>0$ and $k\geq0$ be fixed, independently of the total mark count $b$. Equation (4) implies

$$
\log\mathcal E_c\bigl(C(b+1)^k\bigr)
=O_{Q,U,c,C,k}\bigl((\log(b+2))^3\bigr).
\tag{5}
$$

In particular, for every $\varepsilon>0$ there is a finite constant $A_\varepsilon=A_\varepsilon(Q,U,c,C,k)$ such that

$$
\boxed{
\mathcal E_c\bigl(C(b+1)^k\bigr)
\leq A_\varepsilon e^{\varepsilon b}
\quad\text{for every integer }b\geq0.
}
\tag{6}
$$

Thus fixed factorial powers in the number of active cells, and polynomial dependence on the total mark count per active cell, can be absorbed into a single prefactor and an arbitrarily small exponential rate. The prefactor is allowed to diverge as $Q,U$ approach one. Taking $Q=U=1$ before applying this estimate is not valid.

The same conclusion holds if each grid position can occur at most a fixed multiplicity $m$. Indeed, the number of letters of distance at most $k$ is then at most $m(k+2)^2/2$, and (1) holds with $a=\sqrt2\beta/(3\sqrt m)$ and $Z_{1/2}$ replaced by $mZ_{1/2}$. The multiplicity must be independent of $b$.

## Application before pairing

For the Ward ratio, let

$$
r(\chi)=\frac{1-\xi\chi}{1-qu\xi\chi},
\qquad
K_\rho=\frac{1+\rho}{1-\rho},
$$

and define the finite whole-quadrant product

$$
L_{\rm grid}(\rho,Q,U)
=\prod_{i,j\geq0}
\frac{1+\rho Q^jU^i}{1-\rho Q^{j+1}U^{i+1}}.
\tag{7}
$$

For a skew diagram $S$ with $b$ cells, the distinctness of its grid positions gives

$$
\left\|\prod_{\chi\in S}r(\chi)\right\|
\leq\min\{K_\rho^b,L_{\rm grid}\}.
\tag{8}
$$

The norm is the joint coefficient norm at radii $(\rho,Q,U)$. If $HK_\rho<1$, the complete thermal multiplier therefore obeys

$$
\boxed{
\left\|
\frac{h^b\prod_{\chi\in S}r(\chi)}
{1-h^b\prod_{\chi\in S}r(\chi)}
\right\|
\leq\frac{L_{\rm grid}H^b}{1-HK_\rho}.
}
\tag{9}
$$

Bound one copy of the product by $L_{\rm grid}$ and all further copies by $K_\rho^b$ in its geometric expansion. The result is first $L_{\rm grid}H^b/[1-(HK_\rho)^b]$, which implies (9). This sharpens the per-cell scalar estimate to the exact thermal base $H^b$, at one common prefactor. The same estimate is recorded in equation (4a) of [ward-block-kms.md](ward-block-kms.md).

The more detailed expansion there is

$$
g_b(S)=\frac{h^b}{1-h^b}
+\sum_{j\geq1}h^{bj}
\sum_{\varnothing\ne T\subseteq S}
\prod_{\chi\in T}\bigl(r(\chi)^j-1\bigr),
$$

$$
r(\chi)^j-1
=-\frac{(1-qu)\xi\chi}{1-qu\xi\chi}
\sum_{\ell=0}^{j-1}r(\chi)^\ell.
\tag{10}
$$

Each active cell contributes its content, and the cells of $T$ are distinct within the original monotone skew block. Equations (4)–(6) quantify what could be gained by preserving that structure after pairing.

## Missing paired estimate

A precise sufficient intermediate statement would bound the complete coefficient associated with a set of $r$ active cells by

$$
b!\,C_0^b\,(r!)^c\,[C_1(b+1)^k]^r
\prod_{\chi\in T}|\chi|,
\tag{11}
$$

after unmarked thermal contractions and all normalization-pole cancellations have been performed. Here $c,k$ are fixed, $C_0,C_1$ are independent of $Q,U$, and at most one common prefactor depending on $Q,U$ is permitted. Summing the active sets using (6) would turn (11) into $A_\varepsilon b!(C_0e^\varepsilon)^b$. The first-mode occupation factorial would then cancel $b!$.

No bound of the form (11) is proved here. In particular, bounding separate Pieri coefficients does not establish it; their normalization poles must cancel first. It is also not enough to assign a separate grid product to each contraction, since that would raise a tangential-radius-dependent factor to order $b$. For general modes the correct factorial is $\prod_m\gamma_m!$, not the larger total-degree factorial $b!$. These are genuine remaining requirements for the full physical activity series.

The established result is the active-content summability theorem (1)–(6), together with the scalar block estimate (9). It identifies a substantially weaker missing kernel bound than a uniform estimate with no active-set combinatorics, while leaving the entropy proposition unresolved.
