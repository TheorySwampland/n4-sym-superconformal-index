# Complete convergence of the one-mark Ward trace

The apparent thermal poles in the diagonal current formula cancel between adjacent partitions. Combining this cancellation with the uniform corner product proves that the complete one-mark trace has finite joint coefficient norm at every fixed strict thermal, grand-fugacity, and Macdonald radius. In particular, its grand-fugacity radius does not have to shrink with the thermal gap. This does not prove the sharper degreewise bound by $d\,p(d)$ required for the one-box case of the character hypothesis. The derivation below is new and awaits independent review.

## Statement

Use the notation and modified Macdonald convention of [ward-physical-firstmark.md](ward-physical-firstmark.md). Put

$$
a=qu,\qquad
r_\xi(\chi)=\frac{1-\xi\chi}{1-a\xi\chi},\qquad
R_\lambda=\prod_{\square\in\lambda}r_\xi(\chi_\square),
\qquad \chi_{(i,j)}=q^ju^i
$$

in zero-based cell coordinates. Let

$$
S_d(\xi;q,u)
=\operatorname{Tr}_{\Lambda_d}(N_1\mathsf R_\xi),
\qquad N_1=p_1\partial_{p_1}.
$$

For every $0\leq\rho,Q,U,H<1$,

$$
\boxed{\qquad
\sum_{d\geq0}H^d\|S_d\|_{\rho,Q,U}<\infty.
\qquad}
\tag{1}
$$

The norm is the joint absolute Taylor coefficient norm in $(\xi,q,u)$. Consequently the same assertion holds for $X_{(d-1,1)}=S_d-\operatorname{Tr}_{\Lambda_d}\mathsf R_\xi$, with $d\geq2$. It also holds for the complete first physical derivative

$$
[s]T=-[z]T=\frac{1-h}{h}\sum_{d\geq0}h^dS_d.
\tag{2}
$$

The quotient in (2) is regular because $S_0=0$.

## Corner current

Write $p=p_1$ and $\partial=\partial_{p_1}$. For an edge $\mu\nearrow\lambda$ of Young's lattice, let

$$
\beta_{\lambda\mu}=p_{\lambda\mu}\partial_{\mu\lambda}.
$$

The two factors are retained as a pair. For a partition $\lambda$, let $\mathcal A_\lambda$ and $\mathcal R_\lambda$ be its addable and removable contents. The current identity of [ward-physical-firstmark.md](ward-physical-firstmark.md), equations (1)–(2), is

$$
\mathscr C_\lambda(t)=\sum_{k\geq0}c_k(\lambda)t^k
=\frac{1-P_\lambda(t)}{1-a},
\qquad
\mathscr J_\lambda(t)=\frac{\mathscr C_\lambda(t)-1}{t},
\tag{3}
$$

$$
P_\lambda(t)
=a\,
\frac{
\displaystyle\prod_{\chi\in\mathcal A_\lambda}(1-t\chi/a)
\prod_{\chi\in\mathcal R_\lambda}(1-at\chi)
}{
\displaystyle\prod_{\chi\in\mathcal A_\lambda}(1-t\chi)
\prod_{\chi\in\mathcal R_\lambda}(1-t\chi)
}.
\tag{4}
$$

The apparent quotient at $t=0$ in (3) is removable. The paired Pieri interpretation of the same current is

$$
c_k(\lambda)
=\sum_{\nu\searrow\lambda}\beta_{\nu\lambda}\chi_{\nu/\lambda}^k
-\sum_{\mu\nearrow\lambda}\beta_{\lambda\mu}\chi_{\lambda/\mu}^k.
\tag{5}
$$

In particular $c_0=1$. All uses of (5) below are at generic parameters, where the finite sums are defined.

Fix nonzero strict moduli $Q_*,U_*<1$ with $\log Q_*/\log U_*$ irrational. On their parameter torus, all contents $q^ju^i$, $i,j\geq0$, are distinct: equality would imply equality of their moduli. This also avoids every mixed Macdonald resonance $q^b=u^c$ with positive $b,c$.

For fixed parameters on this torus, (4) has only simple poles, in the locally finite set

$$
\mathcal D(q,u)=\{(q^ju^i)^{-1}:i,j\geq0\}.
\tag{6}
$$

Moreover, the family $\{\mathscr J_\lambda\}_\lambda$ is uniformly bounded on each compact subset of $\mathbb C\setminus\mathcal D(q,u)$. To see this directly, every corner belongs to the nonnegative grid, and

$$
\sum_{i,j\geq0}Q_*^jU_*^i
=\frac{1}{(1-Q_*)(1-U_*)}<\infty.
$$

The numerator products in (4) are therefore bounded by convergent whole-grid products on every bounded $t$ set. In the denominator only finitely many grid factors can be close to zero; the remaining inverse factors have a convergent product. The same reasoning, after omitting one grid factor, bounds the residue at any fixed pole uniformly over $\lambda$. Near $t=0$, use (3) and a small circle of radius less than one. These bounds also hold uniformly in the phases of $q,u$ whenever the chosen $t$ set stays a positive distance from the radial grid values $Q_*^{-j}U_*^{-i}$.

No estimate for a separately normalized Pieri coefficient is used here. The factors $\chi/a$ in (4) cause no difficulty on a fixed nonzero parameter torus; regularity at $q=0$ or $u=0$ will follow later from the finite-degree regularity theorem and Cauchy estimates.

## Meromorphic sum

Fix $|h|<1$, initially with $h\ne a$, and set

$$
t_*=-\frac{\xi(h-a)}{1-h},\qquad
w_\lambda=h^{|\lambda|}R_\lambda.
$$

Consider the expression

$$
\mathcal S(h,\xi;q,u)
=\frac{h}{1-h}\sum_\lambda w_\lambda
-\frac{h(1-a)\xi}{(1-h)^2}
\sum_\lambda w_\lambda\mathscr J_\lambda(t_*).
\tag{7}
$$

For every $r<1$, the eigenvalues have the uniform bound

$$
|R_\lambda|\leq L(r,Q_*,U_*)
:=\prod_{i,j\geq0}
\frac{1+rQ_*^jU_*^i}{1-rQ_*^{j+1}U_*^{i+1}}<\infty,
\qquad |\xi|\leq r.
\tag{8}
$$

In particular, $R_\lambda$ has no pole in $|\xi|<1$. The uniform corner bounds and $\sum_\lambda |h|^{|\lambda|}=\mathcal Z(|h|)<\infty$ show that (7) is a meromorphic function of $\xi$ on $|\xi|<1$. Its only possible poles are simple and belong to

$$
\xi_\chi=-\frac{1-h}{(h-a)\chi},
\qquad \chi=q^ju^i.
\tag{9}
$$

Only finitely many points (9) lie in any compact subdisc. The two partition sums and their residues converge absolutely and locally uniformly away from, or after removing the respective single factor at, these points.

This argument constructs (7) as a meromorphic sum. It does not assume convergence or analyticity of the original marked trace at the chosen $h$.

## Residue cancellation

Define the one-cell thermal multiplier

$$
g_\xi(\chi)
=\frac{h\,r_\xi(\chi)}{1-h\,r_\xi(\chi)}
=\frac{h(1-\xi\chi)}{(1-h)+(h-a)\xi\chi}.
\tag{10}
$$

Equations (3) and (5) imply that the contribution of a partition $\lambda$ to (7) is

$$
w_\lambda\left[
\sum_{\nu\searrow\lambda}g_\xi(\chi_{\nu/\lambda})\beta_{\nu\lambda}
-\sum_{\mu\nearrow\lambda}g_\xi(\chi_{\lambda/\mu})\beta_{\lambda\mu}
\right].
\tag{11}
$$

This follows first by expanding near $\xi=0$, using

$$
g_\xi(\chi)
=\frac{h}{1-h}
-\frac{h(1-a)\xi}{(1-h)^2}
\frac{\chi}{1-t_*\chi},
$$

and then as an equality of rational functions. For the cancellation of a fixed pole, no absolute convergence of the entire ungrouped edge sum in (11) is asserted or needed.

Fix a candidate pole corresponding to a content $\chi$. Its contributions come only from the two ends of edges $\mu\nearrow\lambda$ that add this cell. Their combined term is

$$
(w_\mu-w_\lambda)\,
g_\xi(\chi)\,\beta_{\lambda\mu}.
$$

Since $w_\lambda=h\,r_\xi(\chi)w_\mu$, it satisfies the exact identity

$$
\boxed{\qquad
(w_\mu-w_\lambda)g_\xi(\chi)\beta_{\lambda\mu}
=w_\lambda\beta_{\lambda\mu}.
\qquad}
\tag{12}
$$

The right side is holomorphic for $|\xi|<1$. At a fixed content, a given partition has at most one incident addable or removable corner of that content. The uniform residue bounds following (6), together with (8), imply absolute convergence of the residue sum over all these edges. It may therefore be paired and reindexed using (12). Its total residue is zero.

Every possible pole of (7) is simple, so all of them are removable. Thus (7) is holomorphic in the full disc $|\xi|<1$ for every fixed $|h|<1$ and every parameter pair on the selected torus. If $h=a$, then $t_*=0$ and the original sum in (7) is already holomorphic and uniformly convergent; if $h=0$, (7) is zero. This also handles a neighborhood of these points using the small-$t$ bound.

The same construction gives a holomorphic function of $(h,\xi)$ for $|h|,|\xi|<1$. Locally only finitely many candidate hypersurfaces occur. Their removable simple principal parts vanish by (12), and the partition sums are normally convergent elsewhere. The original formal first-mark identity identifies the Taylor coefficient $[h^d]\mathcal S$ with $S_d$. Equivalently, that identification holds in the initial small-$h$, small-$\xi$ domain of (7), and then by uniqueness of analytic continuation. No marked-trace convergence outside that initial domain has been assumed.

## Uniform circle bound

Fix $H_*<1$ and $0<\rho_1<\rho_2<1$. A bound for (7), uniform over

$$
|h|=H_*,\qquad |q|=Q_*,\qquad |u|=U_*,\qquad |\xi|\leq\rho_1,
\tag{13}
$$

can be obtained without evaluating the corner products at any of their poles.

Put

$$
\eta=\frac{|h-a|}{|1-h|}
\leq\eta_{\max}:=\frac{H_*+Q_*U_*}{1-H_*}.
$$

If $\rho_2\eta\leq1/2$, use $|t_*|\leq1/2$ directly. Otherwise choose a radius $r\in[\rho_1,\rho_2]$ such that

$$
T=r\eta
$$

stays a uniform positive distance from every radial grid value $Q_*^{-j}U_*^{-i}$. Such a choice exists uniformly in (13): the interval $[\rho_1\eta,\rho_2\eta]$ has length at least $(\rho_2-\rho_1)/(2\rho_2)$, is bounded above by $\rho_2\eta_{\max}$, and only finitely many radial grid values can lie within distance one of that bounded interval. Delete sufficiently small neighborhoods of those finitely many values; their total length is less than half the stated minimum interval length. The remaining point supplies $T$.

The corner products are uniformly bounded for all $t$ on the selected circle $|t|=T$, independently of the partition and all parameter phases. Equation (8) then bounds (7) on $|\xi|=r$ by a finite constant depending only on $(H_*,\rho_1,\rho_2,Q_*,U_*)$. The removable-pole argument has already proved holomorphy inside this circle. The maximum principle therefore gives a uniform finite constant $M_*$ such that

$$
\boxed{\qquad
|\mathcal S(h,\xi;q,u)|\leq M_*
\quad\text{on (13).}
\qquad}
\tag{14}
$$

The radius $r$ may depend on the parameter point; its common lower bound $\rho_1$ and the uniform corner bound are all that the maximum-principle argument requires.

## Coefficient norm

Given strict target radii $(H,\rho,Q,U)$, choose

$$
H<H_*<1,\qquad
\rho<\rho_1<\rho_2<1,\qquad
Q<Q_*<1,\qquad U<U_*<1,
$$

with $\log Q_*/\log U_*$ irrational. On every fixed homogeneous degree, the complete matrix entries of $\mathsf R_\xi$ are holomorphic throughout $|q|,|u|\leq1$, $|\xi|<1$, by the regularity theorem in [ward-gaussian.md](ward-gaussian.md). Hence $S_d$ has the same regularity, including the mixed parameter-resonance loci.

Cauchy extraction in $h$ from (14) gives

$$
|S_d(\xi;q,u)|\leq M_*H_*^{-d}
$$

on the parameter torus with $|\xi|\leq\rho_1$. Applying the finite-degree parameter regularity and Cauchy extraction in $(\xi,q,u)$ gives

$$
\|S_d\|_{\rho,Q,U}
\leq
\frac{M_*H_*^{-d}}
{(1-\rho/\rho_1)(1-Q/Q_*)(1-U/U_*)}.
\tag{15}
$$

Summing $H^d$ proves (1), with the additional factor $(1-H/H_*)^{-1}$. This argument uses finite-degree regularity only after the uniform nonresonant-torus bound has been established. It does not estimate singular Macdonald projectors separately.

## Limit of the result

For every fixed strict $(\rho,Q,U)$ and every $\varepsilon>0$, (15) gives a degree-independent $A_\varepsilon$ with

$$
\|S_d\|_{\rho,Q,U}\leq A_\varepsilon e^{\varepsilon d}.
\tag{16}
$$

The constants in the circle construction can grow as $H_*\uparrow1$. The argument therefore does not imply $\|S_d\|\leq A\,d\,p(d)$ with a single degree-independent $A$. In particular, it does not prove the one-box case of [ward-physical-character.md](ward-physical-character.md), equation (17), or a radius uniform in the number of marks. Its established consequence is complete convergence of the first marked trace and the first physical derivative for every fixed strict tuple of radii, with no condition relating $\rho$ to $1-H$.

## Two-mark accumulation

The locally finite pole argument above does not extend directly to the complete block multiplier in [ward-block-kms.md](ward-block-kms.md), equation (3). Already for $X=p_1^2$, take

$$
\mu_L=(L),\qquad \lambda_L=(L+1,1),\qquad L\geq1.
$$

The two added cells have contents $u$ and $q^L$. Their multiplier is

$$
g_{2,L}(\xi)
=\frac{h^2r_\xi(u)r_\xi(q^L)}
{1-h^2r_\xi(u)r_\xi(q^L)}.
\tag{17}
$$

Its candidate poles solve

$$
F(\xi,v)
:=h^2(1-\xi u)(1-\xi v)
-(1-a\xi u)(1-a\xi v)=0,
\qquad v=q^L.
\tag{18}
$$

At $v=0$, the finite root is

$$
\xi_*=-\frac{1-h^2}{u(h^2-a)}.
\tag{19}
$$

For the explicit nonresonant choice

$$
q=\frac12,\qquad u=\frac13,\qquad h=\frac9{10},
\qquad a=\frac16,
$$

one obtains

$$
\xi_*=-\frac{171}{193},\qquad |\xi_*|<1,
\qquad \partial_\xi F(\xi_*,0)=u(a-h^2)\ne0.
\tag{20}
$$

Thus an analytic root $\xi(v)$ exists near $v=0$. It is nonconstant: differentiating (18) and using its root relation at $v=0$ gives

$$
\partial_vF(\xi_*,0)
=\xi_*(a-1)(1-a\xi_*u)\ne0.
$$

Consequently the roots $\xi_L=\xi(q^L)$ are distinct for sufficiently large $L$ and converge to the interior point $\xi_*$. The denominators of $r_\xi(u)$ and $r_\xi(q^L)$ are nonzero there; at a root the numerator of (17) equals one. These are actual poles of the scalar block multipliers, rather than singularities introduced by clearing their denominators.

This example invalidates a direct assertion that every fixed block has only locally finitely many thermal poles. One cell can remain near the origin while a second cell goes arbitrarily far away and its ratio approaches one. The same source-target identity as (12) cancels each block pole after its two endpoint contributions are paired. No singularity of the complete two-mark trace, and no failure of its convergence, follows from (17)–(20). Extending the proof requires control at the accumulating pole set, or an exact resummation of the distant unmarked cells before the meromorphic estimate. The active-cell expansion in [ward-block-kms.md](ward-block-kms.md), equations (17)–(18), makes this additional requirement explicit.
