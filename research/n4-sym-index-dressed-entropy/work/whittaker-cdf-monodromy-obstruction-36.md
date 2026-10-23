# Certified neutral CDF nonclosure

Date: 2026-10-23. At the fixed amplified activity, the exact neutral CDF inverse germ starting at $U=1$ does not close after one phase turn. A complete-mode Rouché certificate continues that germ through $0\le s\le2\pi$ and places its endpoint more than $0.4398$ from its starting point. This excludes the regular closed degree-one inverse contour through $1$. It does not exclude a gapped equilibrium, a different inverse branch, another charge sector, or a different contributing saddle.

The entry was reread in full. All work uses the fixed parameters

$$
p=\exp\left(-\frac{39}{510}-\frac{5\pi i}{102}\right),\qquad
t=\frac45e^{-i\pi/32},\qquad u_0=t^2,
$$

and the complete source

$$
A(z)=\exp\sum_{m\ge1}\frac{z^m}{m|1-p^m|},\qquad
\Phi(z)=\frac{A(z)}{A(pz)}.
$$

No finite-rank norm table was computed. All jobs have ended.

## Exact inverse problem

The [batch-35 contour construction](whittaker-complex-mobius-circle-35.md) and [theta transition identity](whittaker-affine-edge-fredholm-35.md) give

$$
T_t(U)=U\frac{\Phi(tU)}{\Phi(t/U)},\qquad
H_t(U)=\frac{UT_t'(U)}{T_t(U)}
=1+\sum_{m\ge1}\omega_mt^m(U^m+U^{-m}),
\tag{1}
$$

$$
\omega_m=\frac{1-p^m}{|1-p^m|},\qquad
\chi_j(pU;y)=y^{-1}T_t(U)^{-N}\chi_j(U;y).
$$

The series in (1) initially converges on $|t|<|U|<|t|^{-1}$. The complete product determines its continuation beyond that annulus. No growing-source edge operator is removed in making this identification.

Let $F$ be the continued local logarithm of $T_t$, normalized by $F(1)=0$. A regular neutral inverse contour through $1$ must solve

$$
F(U(s))=is,\qquad U(0)=1,
\qquad
\frac{dU}{ds}=\frac{iU}{H_t(U)},
\quad 0\le s\le2\pi.
\tag{2}
$$

For a closed degree-one inverse contour, $U(2\pi)=1$ is necessary. The certificate proves that the unique continued germ in (2) instead satisfies

$$
\boxed{
\left|U(2\pi)-
\left(1.4210201189248943+0.12717019850514766i\right)
\right|<10^{-8}.}
\tag{3}
$$

In particular,

$$
\boxed{|U(2\pi)-1|>0.43980699.}
\tag{4}
$$

This is an obstruction to the specified transport, rather than a critical-point search: the continued germ stays regular throughout the certified phase interval. Critical points elsewhere need not be classified to obtain (4).

## Complete pole subtraction

Put $q=|p|$, $\beta_a=4^{-a}\binom{2a}{a}$, and

$$
\delta_0=1,\qquad \delta_a=\beta_a-\beta_{a-1}\quad(a\ge1).
$$

The convergent binomial product gives

$$
\omega_m=\sum_{a,b\ge0}\delta_a\beta_b
(p^a\overline p^{\,b})^m.
\tag{5}
$$

For a fixed depth $K$, write

$$
\zeta_{ab}=p^a\overline p^{\,b},\qquad
w_{ab}=\delta_a\beta_b,\qquad
r_m=\omega_m-\sum_{a+b\le K}w_{ab}\zeta_{ab}^{\,m}.
$$

Because $\delta_a<0$ for $a\ge1$,

$$
\sum_{a+b=k}|\delta_a|\beta_b=2\beta_k\le2
\quad(k\ge1),
$$

and therefore

$$
\boxed{|r_m|\le\frac{2q^{(K+1)m}}{1-q^m}.}
\tag{6}
$$

With $a_{ab}=t\zeta_{ab}$, exact analytic continuation now has the form

$$
\begin{aligned}
F(U)={}&\log U
-\sum_{a+b\le K}w_{ab}
\left[\log(1-a_{ab}U)-\log(1-a_{ab}/U)\right]\\
&+\sum_{m\ge1}\frac{r_m t^m}{m}(U^m-U^{-m}),
\end{aligned}
\tag{7}
$$

where each logarithm is continued from $U=1$. Additive constants in each pair are fixed to make $F(1)=0$. Differentiating gives

$$
H_t(U)=1+\sum_{a+b\le K}w_{ab}
\left[\frac{a_{ab}U}{1-a_{ab}U}+\frac{a_{ab}}{U-a_{ab}}\right]
+\sum_{m\ge1}r_mt^m(U^m+U^{-m}).
\tag{8}
$$

Thus the explicitly extracted source poles are exact, while the remaining Taylor series converges on the enlarged annulus

$$
q^{K+1}|t|<|U|<q^{-(K+1)}|t|^{-1}.
$$

This continuation retains every original source mode. It does not replace the full source by the finite pole set.

On any domain where $\sigma=q^{K+1}|t|\max(|U|,|U|^{-1})<1$, truncation after $M$ terms has the bounds

$$
E_H\le\frac{4\sigma^{M+1}}{(1-q^{M+1})(1-\sigma)},
\qquad E_F\le\frac{E_H}{M+1},
\tag{9}
$$

$$
E_{H'}\le
\frac{4\sigma^{M+1}[(M+1)-M\sigma]}
{U_{\min}(1-q^{M+1})(1-\sigma)^2},
\tag{10}
$$

where $U_{\min}$ is a lower bound for $|U|$. Equations (9)–(10) also control the complete second derivative $F''=H_t'/U-H_t/U^2$.

## Rouché continuation certificate

The [diagnostic implementation](whittaker-cdf-inverse-36.py), with [saved trajectory data](whittaker-cdf-inverse-36.json), uses floating-point integration only to propose centers. The separate [certificate](whittaker-cdf-monodromy-certificate-36.py), with [saved interval output](whittaker-cdf-monodromy-certificate-36.json), checks those centers using 192-bit Arb arithmetic. Its proof does not rely on the integrator's error estimate.

The certificate uses $K=6$, $M=256$, and 1024 equal phase intervals. Each phase node has an isolated root disk of radius $10^{-8}$. Each interval midpoint has a disk of radius $0.0015$, with both neighboring nodal disks strictly inside it.

For every extracted factor, a fixed rotated logarithm branch is chosen and proved analytic on the entire chain of disks. The minimum factor branch-cut clearance exceeds $0.01810$. The branch of $\log U$ stays in the right half-plane with clearance exceeding $0.9985$. Every extracted pole is excluded from these disks, and the remainder annulus contains the chain.

Let $c$ be a midpoint center, $s_c$ its phase, $r=0.0015$, and $D$ the global bound for $|F''|$. If $F_M$ is (7) truncated at $M$, then the certificate verifies

$$
\left(|F_M'(c)|-\frac{E_H}{|c|}\right)r
>
|F_M(c)-is_c|+E_F+\frac{\pi}{1024}+\frac{Dr^2}{2}.
\tag{11}
$$

For every $s$ in that interval, Rouché's theorem applied to the linear term proves that $F(U)-is$ has exactly one root, counting multiplicity, in the midpoint disk. The analogous inequality without the phase-width term proves a unique root in each nodal disk. Containment of those nodal disks identifies the endpoint roots with the midpoint roots. Successive intervals consequently continue one and the same simple analytic inverse germ.

The interval output gives the following strict bounds:

| Quantity | Certified bound |
| --- | --- |
| Complete primitive remainder $E_F$ | $<6.324\times10^{-47}$ |
| Complete $H_t$ remainder $E_H$ | $<1.626\times10^{-44}$ |
| Global second derivative $D$ | $<656.462$ |
| Center derivative lower bound | $>7.36883$ |
| Maximum center equation residual, including $E_F$ | $<1.246\times10^{-14}$ |
| Minimum nodal Rouché margin | $>7.3688\times10^{-8}$ |
| Minimum interval Rouché margin | $>0.0072467$ |
| Minimum nodal-disk containment margin | $>0.0010836$ |

The final nodal disk is exactly the enclosure in (3). It is disjoint from $U=1$, establishing (4). The certificate used one CPU thread, about 118 MB, and about five seconds.

## Curved one-cut checkpoint

The independent [curved-circle Fredholm construction](whittaker-curved-circle-fredholm-36.md) retained the complete vector product and source, using exact integration of the translated pole parts in the circle chart. Three bounded seeds reached the admissible parameter boundary without solving the complex mass equation. At the final fixed parameters, increasing the retained even modes from 24 to 64 changed its modulus from approximately $0.405567$ to $0.405532$.

That stable order-one residual is numerical evidence that this bounded construction did not find an endpoint root. It is not a certified exclusion of roots throughout the parameter rectangle. The independently checked force residual remains nonzero. The source and nome-product tail formulas do not certify the finite density truncation, and the available global analytic kernel bound is too weak for a Fredholm contraction theorem. No positive mass transport or real-coercivity conclusion follows.

## Scope

The exact Möbius contour from batch 35 remains admissible. Its existence supplied a valid integration cycle and analytic domain; it did not imply that the neutral CDF germ had a closed inverse contour. The present certificate settles that specific proposed inverse contour negatively at $u_0$.

The source-dressed theta relation in (1) still holds. Nonclosure does not delete an affine winding, justify evaluating the charge projection at one point, or make the growing-source edge correction negligible. It therefore gives no pressure bound by itself.

An actual gapped or otherwise different contributing equilibrium, exact positive transport, real coercivity, exterior control of the original cycle, and charge noncancellation remain open. The hypotheses of the [quadratic Gaussian phase theorem](finite-beta-quadratic-gaussian-continuation-34.md) have not been established at this amplified activity. The separate moderate-source physical calculation concerns different parameters.
