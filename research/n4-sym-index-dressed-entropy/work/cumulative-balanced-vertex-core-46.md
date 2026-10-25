# Balanced vertex core and a linear shell deficit

Date: 2026-10-25. Batch 46, baseline 91b79cd. This note retains a complete creation–annihilation vertex conjugation around the Hall–Littlewood length operator. Its one-site core has an exact trace at every source degree. The highest powers of the rank variable carry the inverse Gaussian factor automatically, and the radial deficit is linear in source degree on every rank shell.

For one vertex pair the remaining forward transfer drops from the graded trace by an exact degree argument. This statement does not apply to arbitrary products of vertex pairs or to their separately dressed factors. The extension to independent physical source modes remains open. No computation is used.

## Exact conjugation

Use the Hall–Littlewood multiplicity representation and factorization from [the all-source pole classification](cumulative-all-source-rank-pole-46.md):

$$
E(x)=\sum_{n\ge0}e_nx^n=V(x)R(x),
\qquad
V(x)=\sum_{n\ge0}\frac{x^n(c_1^\dagger)^n}{(t;t)_n},
\qquad
R(x)=\prod_{j\ge1}V_j(x).
\tag{1}
$$

The auxiliary variables \(x,y\) in this note are vertex parameters, not physical fugacities. The adjoint is the stable bilinear Hall–Littlewood adjoint, so

$$
E^*(y)=R^*(y)V^*(y),
\qquad
V^*(y)=\sum_{n\ge0}\frac{y^n c_1^n}{(t;t)_n}.
\tag{2}
$$

Let \(\Gamma=\zeta^{\mathsf L}\), where \(\mathsf L\) counts parts. The bulk operators \(R,R^*\) preserve length. Hence

$$
(\Gamma E(x)\Gamma^{-1})E(x)^{-1}
=V(\zeta x)V(x)^{-1},
\tag{3}
$$

$$
E^*(y)^{-1}\Gamma E^*(y)\Gamma^{-1}
=V^*(y)^{-1}V^*(\zeta^{-1}y).
\tag{4}
$$

Take \(D=E^*(y)E(x)\). The other ordering changes \(D\) only by a scalar Cauchy factor and therefore gives the same conjugation. Equations (3) and (4) give the exact operator identity

$$
\boxed{
D^{-1}\Gamma D\Gamma^{-1}
=R(x)^{-1}\,C_\zeta(x,y)\,R(x),
}
\tag{5}
$$

where the balanced one-site core is

$$
\boxed{
C_\zeta(x,y)
=V(x)^{-1}V^*(y)^{-1}
V^*(\zeta^{-1}y)V(\zeta x).
}
\tag{6}
$$

In particular \(C_1=1\). Both inverse vertex factors in (6) are retained. For example,

$$
V(x)^{-1}
=\sum_{n\ge0}\frac{(-x)^n t^{n(n-1)/2}(c_1^\dagger)^n}{(t;t)_n}.
\tag{7}
$$

Thus the inverse Gaussian factor is part of the actual conjugation, rather than an additional weight imposed on a normal-ordered monomial.

## One-site trace to all degrees

Let \(a\) be the geometric multiplicity parameter at one site, and define

$$
\mathbb E_a A=(1-a)\sum_{m\ge0}a^m\langle m|A|m\rangle.
\tag{8}
$$

Only terms of equal \(x\)- and \(y\)-degree contribute to this diagonal trace. For \(0\le\ell\le r\), direct action on \(|m\rangle\) gives

$$
\boxed{
\mathbb E_a\bigl[(c^\dagger)^{r-\ell}c^r(c^\dagger)^\ell\bigr]
=\frac{a^{r-\ell}(t;t)_r}{(at;t)_r}.
}
\tag{9}
$$

Indeed, the summand vanishes unless \(m\ge r-\ell\); setting \(n=m+\ell-r\) reduces the geometric sum to
\(\sum_{n\ge0}a^n(t;t)_{n+r}/(t;t)_n\).

The annihilation ratio in (6) has coefficient

$$
[y^r]\bigl[V^*(y)^{-1}V^*(\zeta^{-1}y)\bigr]
=\frac{\prod_{j=0}^{r-1}(\zeta^{-1}-t^j)}{(t;t)_r}\,c^r.
\tag{10}
$$

Split the total creation degree \(r\) into \(r-\ell\) from the inverse factor and \(\ell\) from the final forward factor. Substitute (7) and (9), and sum over \(\ell\). The finite Gaussian-binomial identity is

$$
\sum_{\ell=0}^{r}
\frac{(-1)^{r-\ell}t^{(r-\ell)(r-\ell-1)/2}
a^{r-\ell}\zeta^\ell}
{(t;t)_{r-\ell}(t;t)_\ell}
=\frac{\zeta^r(a/\zeta;t)_r}{(t;t)_r}.
\tag{11}
$$

It proves the exact all-degree trace

$$
\boxed{
\mathbb E_a C_\zeta(x,y)
=\sum_{r\ge0}
\frac{(\zeta;t)_r(a/\zeta;t)_r}
{(t;t)_r(at;t)_r}\,(xy)^r.
}
\tag{12}
$$

For the length-weighted thermal multiplicity at site \(j\), take \(a=\zeta u^j\). The coefficient becomes

$$
\boxed{
B_{r,j}(\zeta;t,u)
=\frac{(\zeta;t)_r(u^j;t)_r}
{(t;t)_r(\zeta u^j t;t)_r}.
}
\tag{13}
$$

Every nonconstant coefficient is centered at \(\zeta=1\). Its numerator contains the exact correlation

$$
[\zeta^r](\zeta;t)_r=(-1)^r t^{r(r-1)/2}.
\tag{14}
$$

Separating the rank-variable powers from this coefficient would discard the cancellation relevant to the shell estimate.

## Exact removal of the forward transfer for one pair

Equation (5) does not assert that \(R^{-1}C_\zeta R=C_\zeta\) as operators. There is, however, an exact equality of their graded diagonal traces in this single-pair situation.

Every coefficient of positive \(x\)-degree in \(R(x)\) or \(R(x)^{-1}\) preserves length and raises homogeneous degree by that positive degree. A coefficient \(x^a y^b\) of the one-site core changes both length and homogeneous degree by \(a-b\), because its site is one. In a diagonal matrix element of \(R^{-1}C_\zeta R\), length conservation first forces \(a=b\). Homogeneous-degree conservation then forces the total \(x\)-degree taken from the two \(R\) factors to be zero. Their constant coefficients are the identity.

Consequently, with \(A_0(\zeta)=\operatorname{Tr}(u^{\mathsf D}\Gamma)\),

$$
\boxed{
\frac{\operatorname{Tr}(u^{\mathsf D}D^{-1}\Gamma D)}{A_0(\zeta)}
=\frac{\operatorname{Tr}(u^{\mathsf D}\Gamma C_\zeta)}{A_0(\zeta)}
=\sum_{r\ge0}B_{r,1}(\zeta;t,u)(xy)^r.
}
\tag{15}
$$

This argument is coefficientwise and does not require an absolute trace or a positivity assumption. The displayed series is the basic hypergeometric function
\({}_2\phi_1(\zeta,u;\zeta ut;t;xy)\).

## Every-shell linear deficit

Set \(t=\rho T\), \(u=\rho U\), and place the outer rank contour at radial valuation \(\operatorname{val}_\rho\zeta=-\kappa\), with \(\kappa\) between consecutive integer shell levels. Put

$$
\phi_\kappa(s)=(\kappa-s)_+.
\tag{16}
$$

The factors \((u^j;t)_r\) and \((t;t)_r\) have valuation zero. From (13),

$$
\operatorname{val}_\rho B_{r,j}
=-\sum_{n=0}^{r-1}
\left[\phi_\kappa(n)-\phi_\kappa(n+j+1)\right].
\tag{17}
$$

The bracket lies between zero and \(j+1\). Hence

$$
\boxed{
\operatorname{val}_\rho B_{r,j}\ge-(j+1)r
\qquad\text{on every outer shell.}
}
\tag{18}
$$

For the actual one-pair boundary core at site one, the deficit is at most \(2r\), uniformly in the shell level. When \(\kappa\ge j+r\), equality holds in (18). This proves an all-degree linear bound for the complete traced core, before adding any physical height carried by its eventual source coefficient. In original height units, multiply these scalar-degree deficits by two.

The cancellation is stronger than treating the scalar poles or the highest power of \(\zeta\) separately. It results from pairing the numerator levels \(0,\ldots,r-1\) with denominator levels \(j+1,\ldots,j+r\), retaining the full polynomial (14).

## Independent-source gap

The single auxiliary pair in (15) correlates all power-sum modes through \(x^k,y^k\). It does not represent arbitrary independent physical source multiindices. Those require multiple vertex variables, or an equivalent independent-power-sum construction, before Gaussian extraction.

For several vertices, the bulk transfer of one vertex does not commute with the boundary factor of another. Their conjugation therefore produces ordered, dressed cores. The positive-degree argument proving (15) cannot be applied after simply replacing those dressed factors by independent one-site cores. Likewise, a small rank-pole level does not justify discarding all higher multiplicity sites: their analytic factors can still dress a lower pole.

The exact result is the balanced core (6), its all-degree trace (12)–(15), and the uniform linear shell deficit (18). A complete multivertex or finite-shell projection theorem preserving that cancellation remains necessary before applying it to the entire physical source jet.
