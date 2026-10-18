# Sign obstruction for the complete hook generator

The real-parameter hook-disk estimate in [ward-virtual-thermal-obstruction.md](ward-virtual-thermal-obstruction.md#real-native-slice) cannot be promoted to a joint coefficient bound by independently changing the signs of $q,u$ and the grand fugacity. The obstruction persists if one allows an arbitrary sign for each grand-fugacity degree, rather than only $\xi\mapsto-\xi$. It occurs in the exact degree-two block and applies both before and after normalization by $R_\infty$.

## Exact degree-two block

Let

$$
T(h,z)=\operatorname{Tr}(\Psi_c\mathsf R_\xi),\qquad
c_m=h^m(1-(-z)^m),\qquad
F(h,z)=T(h,z)/R_\infty.
$$

The hook character identity gives
$T=1+(1+z)\sum_{d\geq1}\sum_{b=0}^{d-1}h^dz^bX_{(d-b,1^b)}$.
In particular, its $h^2z^2$ coefficient is exactly $X_{(1,1)}$. The two-dimensional modified Macdonald calculation in the linked note gives

$$
X_{(1,1)}
=-\frac{\xi(1-\xi)(1-qu)^2}
{(1-\xi qu)(1-\xi q^2u)(1-\xi qu^2)}.
\tag{1}
$$

This expression is regular at $q=u$ and at the origin. No limiting eigenbasis or numerical scan is used.

## Normalized generator

Canceling the factor $1-\xi$ in $R_\infty$ gives

$$
Y:=[h^2z^2]F
=-\frac{\xi(1-qu)^2}
{(\xi q;q)_\infty(\xi u;u)_\infty
(1-\xi qu)(1-\xi q^2u)(1-\xi qu^2)}.
\tag{2}
$$

Four exact coefficients are

$$
[\xi]Y=-1,\qquad
[\xi qu]Y=2,\qquad
[\xi^2q]Y=-1,\qquad
[\xi^2u]Y=-1.
\tag{3}
$$

Suppose $q\mapsto\sigma_q q$, $u\mapsto\sigma_u u$, with $\sigma_q,\sigma_u\in\{\pm1\}$, and multiply every coefficient of $\xi^k$ by an arbitrary sign $\eta_k\in\{\pm1\}$. Nonnegativity of the first two coefficients in (3) requires

$$
\eta_1=-1,\qquad \sigma_q\sigma_u=-1.
$$

Nonnegativity of the last two requires

$$
\eta_2\sigma_q=-1,\qquad \eta_2\sigma_u=-1,
$$

so $\sigma_q=\sigma_u$, a contradiction. Signs in $h$ or $z$ cannot help, since both exponents in this block are even. Thus neither ordinary variable sign changes nor an arbitrary grand-degree sign sequence makes the normalized whole generator coefficientwise nonnegative. Subtracting its scalar vacuum factor $Z_c$ leaves all four witnesses unchanged, because they have positive $\xi$ degree.

## Unnormalized generator

The same conclusion holds for $T$ itself. Equation (1) gives

$$
[\xi]X_{(1,1)}=-1,\qquad
[\xi qu]X_{(1,1)}=2,\qquad
[\xi^2]X_{(1,1)}=1,
$$

$$
[\xi^2q^2u]X_{(1,1)}=-1,\qquad
[\xi^2qu^2]X_{(1,1)}=-1.
\tag{4}
$$

The first two force $\eta_1=-1$ and $\sigma_q\sigma_u=-1$. The constant tangential term at grand degree two forces $\eta_2=1$. Its last two coefficients then force $\sigma_u=\sigma_q=-1$, contradicting $\sigma_q\sigma_u=-1$.

This result only excludes the specified sign corrections as a way to obtain positivity. It does not exclude a regrouping with extra state variables or a direct complex-parameter estimate. In particular, it leaves intact the complete real-native-slice bound on the universal domain $h(1+3|z|)\leq1$ proved in the linked note; extending that bound beyond its positive metric remains the relevant analytic task.
