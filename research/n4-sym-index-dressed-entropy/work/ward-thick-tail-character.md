# Character bound in a thick tail sector

The existing degree-exponential Ward bound implies the desired character estimate whenever the physical tail penalty grows faster than the external degree. The exponential base in the character penalty is universal even though the original degree base depends on the tangential radii. This supplies a sector complementary to [ward-growing-tail-character.md](ward-growing-tail-character.md); the intermediate and thin tails remain open. This corollary is new exploration and awaits independent review.

## Statement

Fix strict radii $\rho,Q,U<1$, and write $\mu=(d-b,\tau)$. Then

$$
\boxed{
\|X_\mu\|_{\rho,Q,U}
\leq A(\rho,Q,U)\,p(d)f^\mu e^{\kappa_*(\tau)}
\qquad
\text{if }\kappa_*(\tau)\geq d\log(d+2).
}
\tag{1}
$$

Thus the sufficient character hypothesis holds on this sector with $B=e$, independently of the closing tangential radii. The prefactor may diverge arbitrarily with those radii, as permitted by the hypothesis.

More generally, fix any nondecreasing function $\omega(d)$ tending to infinity. The same conclusion, with a possibly different prefactor depending on the fixed function, holds on

$$
\kappa_*(\tau)\geq d\,\omega(d).
\tag{2}
$$

The function is fixed independently of the parameter radii. Equation (1) is a concrete choice with an explicit prefactor estimate.

## Proof

The every-cycle theorem in [ward-macdonald-allmode.md](ward-macdonald-allmode.md) supplies constants $A_0,C_0\geq1$, depending only on the fixed radii, such that

$$
\|[p_\nu]\mathsf R_\xi p_\nu\|_{\rho,Q,U}
\leq A_0 C_0^d
\qquad(\nu\vdash d).
$$

Character boundedness therefore gives

$$
\|X_\mu\|_{\rho,Q,U}
\leq A_0p(d)f^\mu C_0^d.
\tag{3}
$$

If $\kappa_*(\tau)\geq d\log(d+2)$, then

$$
C_0^d e^{-\kappa_*(\tau)}
\leq\left(\frac{C_0}{d+2}\right)^d
\leq\exp(C_0/e).
$$

The last inequality follows from $x\log(C_0/x)\leq C_0/e$ for $x>0$. Thus (1) holds with $A=A_0\exp(C_0/e)$, after including degree zero if necessary.

For (2), the quantity

$$
\sup_{d\geq1}\exp\{d[\log C_0-\omega(d)]\}
$$

is finite because $\omega(d)\to\infty$. Multiplying $A_0$ by this supremum proves the claim. No assertion that $C_0$ is uniform in $Q,U$ is used.

## Balanced shape

Let $r$ be the Durfee side of $\tau$. Suppose that, for a fixed $A\geq1$,

$$
\tau_1\leq Ar,\qquad \ell(\tau)\leq Ar.
\tag{4}
$$

The tail lies in the union of its first $r$ rows and first $r$ columns. Hence

$$
b\leq(2A-1)r^2.
$$

It contains the $r\times r$ square, whose penalty is

$$
\sum_{i,j=1}^r\min(i,j)
=\frac{r(r+1)(2r+1)}6\geq\frac{r^3}3.
$$

Consequently,

$$
\kappa_*(\tau)
\geq\frac{b^{3/2}}{3(2A-1)^{3/2}}.
\tag{5}
$$

The concrete sufficient condition

$$
b\geq3^{2/3}(2A-1)[d\log(d+2)]^{2/3}
\tag{6}
$$

therefore places every shape satisfying (4) in the sector of (1). Other fixed choices of $\omega$ in (2) give the corresponding weaker threshold with $\log(d+2)$ replaced by $\omega(d)$.

## Remaining sector

For any fixed $\alpha<1/6$, combine this note with [ward-growing-tail-character.md](ward-growing-tail-character.md). After enlarging a common prefactor, the sufficient character bound holds with universal $B=e$ on the union

$$
b\leq d^\alpha
\qquad\text{or}\qquad
\kappa_*(\tau)\geq d\log(d+2).
\tag{7}
$$

The unresolved sector has both $b>d^\alpha$ and $\kappa_*(\tau)<d\log(d+2)$. A row or column tail has $\kappa_*=b\leq d$ and is never covered by the thick-sector argument. In particular, this corollary leaves the large two-row family for the direct character resummation. It does not establish the complete all-tail hypothesis or a positive transverse radius.
