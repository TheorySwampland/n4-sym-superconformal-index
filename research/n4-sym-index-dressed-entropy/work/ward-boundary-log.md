# Root division for the connected boundary coefficient

The normalized row-boundary family admits a Hilbert metric independent of its first Macdonald parameter. In this metric its uniform exponential bound persists, and the $r$th logarithmic coefficient is a polynomial divisible by $1-q^r$. Dividing by that factor costs at most the external degree. Thus the geometric denominator in the complete Baxter product can be canceled before estimating a connected coefficient. This does not yet bound the sum of all connected coefficients at a degree-independent fugacity radius. The derivation below is new and awaits independent review.

## Parameter-independent metric

Write the Macdonald parameters as $(q,z)$, reserving $t$ for the boundary-operator argument. Fix $|z|<1$ and first let $|q|\le1$. Use the Hall–Littlewood notation and constant $C_0$ of [ward-boundary-binomial.md](ward-boundary-binomial.md). In particular,

$$
\sum_{\mu\vdash n}|\pi_{\mu\beta}(z)|\le C_0^n
\qquad(\beta\vdash n).
$$

Choose square roots

$$
w_m^2=\frac1{1-z^m},
\qquad S_w(p_m)=w_mp_m,
\qquad \|f\|_w=\|S_wf\|_{\mathrm H}.
\tag{1}
$$

This norm depends on $z$ and is independent of $q$. Its phase choices have no effect on the estimates.

For $F_\mu=S_wP_\mu(X;z)$, let $S_{q-1}$ denote the power-diagonal map $p_m\mapsto(q^m-1)p_m$. The Nazarov–Sklyanin normal term becomes

$$
S_w\bigl(q^{|\mu|}Q_\mu P_\mu^{*_{q^{-1},z}}\bigr)S_w^{-1}
=b_\mu(z)M_{F_\mu}(S_{q-1}F_\mu)^\perp.
\tag{2}
$$

Here $\perp$ means the bilinear Hall differential adjoint. Formula (2) follows because the transformed differential coefficient is

$$
\frac{q^m-1}{(1-z^m)w_m}=(q^m-1)w_m.
$$

Hall–Littlewood adjunction gives the two identities

$$
\begin{aligned}
\sum_{\mu\vdash n}|b_\mu|\|F_\mu\|_{\mathrm H}^2
&=\sum_{\beta\vdash n}\sum_{\mu\vdash n}|\pi_{\mu\beta}(z)|,
\\
\sum_{\mu\vdash n}|b_\mu|\|S_{q-1}F_\mu\|_{\mathrm H}^2
&=\sum_{\beta\vdash n}\prod_{m\in\beta}|q^m-1|^2
\sum_{\mu\vdash n}|\pi_{\mu\beta}(z)|.
\end{aligned}
$$

Cauchy–Schwarz in $\mu$, followed by $|q^m-1|\le2$, therefore yields

$$
\boxed{\quad
\sum_{\mu\vdash n}|b_\mu|
\|F_\mu\|_{\mathrm H}\|S_{q-1}F_\mu\|_{\mathrm H}
\le p(n)(2C_0)^n.
\quad}
\tag{3}
$$

Thus the Hall multiplication estimate and the scalar estimate for $c_{\ell(\mu)}(t;z)$ give exactly the boundary bound obtained with the balanced metric in [ward-boundary-operator.md](ward-boundary-operator.md):

$$
\boxed{\quad
\sum_{j\ge0}\rho^j
\sup_{|q|\le1}\|[t^j]E_t|_{\Lambda_h}\|_{w\to w}
\le e^{\pi\sqrt{2h/3}}
\left(1+2C_0\max\left(1,\frac\rho{1-\rho}\right)\right)^h,
\quad 0\le\rho<1.
\quad}
\tag{4}
$$

The proof estimates each normal term coefficient before summing, so the supremum in $q$ may be placed inside the fugacity sum as displayed. No bound for the condition number of $S_w$ is required.

## Polynomial divisibility

On $\Lambda_h$, define the formal logarithmic coefficient

$$
L_r(q,z)=[t^r]\log E_t,
\qquad r\ge1.
\tag{5}
$$

Every coefficient $[t^j]E_t$ is polynomial in $q$ of degree at most $h$. Indeed, in its normal form the factor $q^{|\mu|}$ changes the adjoint numerator into $\prod_m(q^m-1)^{j_m}$, whose degree is $|\mu|\le h$. The scalar coefficient $c_{\ell(\mu)}(t;z)$ is independent of $q$. The finite formal-logarithm formula consequently gives

$$
\deg_q L_r\le rh.
\tag{6}
$$

At generic parameters its eigenvalue on $P_\lambda(q^{-1},z)$ is

$$
L_rP_\lambda
=\frac{1-q^r}{r}
\left(\sum_{(i,j)\in\lambda}q^{r(j-1)}z^{r(i-1)}\right)P_\lambda.
\tag{7}
$$

Fix an $r$th root $\zeta$. The ordinary Macdonald $P$ basis remains regular and unitriangular at $q=\zeta$, $|z|<1$: its integral-form denominator consists of factors $1-q^{-a}z^{l+1}$, all nonzero there. Consequently (7) gives $L_r(\zeta,z)=0$ as a full matrix. Together with polynomiality, this proves

$$
\boxed{\quad
L_r(q,z)=(1-q^r)B_r(q,z),
\qquad \deg_q B_r\le r(h-1)
\quad(h\ge1).
\quad}
\tag{8}
$$

This is divisibility of the complete connected matrix coefficient, including its normal-ordering contractions. It is stronger than a cancellation stated only for generic eigenvalues. For $h=0$, both sides vanish.

## Norm cost of division

For any scalar polynomial $F$ of degree at most $D$ divisible by $1-q^r$, the sharp root-division lemma of [ward-rational-division.md](ward-rational-division.md), combined with Bernstein's inequality, gives

$$
\sup_{|q|=1}\left|\frac{F(q)}{1-q^r}\right|
\le\frac{D}{r}\sup_{|q|=1}|F(q)|.
\tag{9}
$$

The same assertion holds for a polynomial with values in any finite-dimensional normed space. Apply (9) to every norm-one complex linear functional of that space, then take the supremum over the functionals. Applying it to the operator space with the fixed norm (1) and using (6) proves

$$
\boxed{\quad
\sup_{|q|\le1}\|B_r(q,z)\|_{w\to w}
\le h\sup_{|q|\le1}\|L_r(q,z)\|_{w\to w}.
\quad}
\tag{10}
$$

The norms in (10) use the same $S_w$ at every $q$, which is why the unbalanced version (1) is useful. The maximum principle extends the unit-circle bound to the closed disc.

There is also a coefficient-norm version: if $\|\cdot\|_{q,1}$ denotes the sum of the operator norms of the $q$ coefficients, then the weighted derivative form of the division lemma gives

$$
\|B_r\|_{q,1}
\le\frac1r\|q\partial_qL_r\|_{q,1}
\le h\|L_r\|_{q,1}.
\tag{11}
$$

Thus root division itself introduces neither a closing-radius singularity nor an exponential in $r$.

## Complete Baxter cancellation

The complete ratio satisfies

$$
\widehat{\mathsf R}_\xi(q,z)
=\prod_{a\ge0}E_{\xi q^{a+1}z}E_{\xi q^a}^{-1}.
$$

Since the factors commute, its logarithmic coefficient for $|q|<1$ is

$$
\begin{aligned}
[\xi^r]\log\widehat{\mathsf R}_\xi
&=\sum_{a\ge0}q^{ar}\bigl((qz)^r-1\bigr)L_r(q,z)\\
&=\frac{(qz)^r-1}{1-q^r}L_r(q,z)\\
&=\bigl((qz)^r-1\bigr)B_r(q,z).
\end{aligned}
\tag{12}
$$

The last expression is regular for every $|q|\le1$, and (10) gives

$$
\sup_{|q|\le1}
\|[\xi^r]\log\widehat{\mathsf R}_\xi\|_{w\to w}
\le2h\sup_{|q|\le1}\|L_r\|_{w\to w}.
\tag{13}
$$

Equation (12) retains the geometric cancellation before taking norms. A bound on the separate infinite products would lose it.

## Remaining connected estimate

The finite-dimensional bound (4) does not directly control $\log E_t$ at a radius independent of $h$: applying a generic Neumann expansion to $E_t-I$ can give a radius exponentially small in $h$. Similarly, products in the coefficient formula for $L_r$ can cost $\exp(O(rh))$ under a termwise operator majorant. Equations (8)–(13) remove the closing-$q$ denominator but do not resolve this fugacity-summation problem.

For the physical trace in [ward-physical-trace.md](ward-physical-trace.md), the needed next estimate must combine the complete connected normal coefficient with the normalized Wick covariance and its scalar exchange prefactor. An external-degree operator bound alone does not sum that trace near the exchanged activity boundary. No fixed-radius physical trace theorem is claimed here.
