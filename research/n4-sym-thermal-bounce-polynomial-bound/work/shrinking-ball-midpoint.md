# Shrinking-ball localization of the exact midpoint

The localization radius in [conformal-moment-localization.md](conformal-moment-localization.md) can shrink with rank at an explicitly polynomial cost. For a dimension-three primary, the total cost is $(\beta/R)^6$, including the increasingly many time intervals needed to cover the exact filter. There is no additional volume factor or separate loss from counting those intervals.

## Radius-dependent theorem

Retain the energy-compression and smeared-field hypotheses of [conformal-moment-localization.md](conformal-moment-localization.md):

\[
\|P(E)O_NP(E)\|\leq K_NE^3.
\tag{1}
\]

Let $B_R$ denote the causal completion of a spatial ball of radius $R$ and assume $0<R\leq\beta$. Write $\rho_{N,B_R}$ and $\omega_{N,B_R}$ for the thermal and vacuum restrictions. Fix a Gevrey order $s>1$ and an integer $p\geq2$, and set

\[
q=\frac p{p-1},\qquad
D_{N,R,p}=\widetilde D_q(\rho_{N,B_R}\Vert\omega_{N,B_R}).
\tag{2}
\]

Then a constant $C_s$, independent of $N,R,\beta,p$ and of spectral multiplicities, satisfies

\[
\boxed{
\beta^6G_{N,\beta}(\beta/2)
\leq C_s K_N^2
\left(\frac\beta R\right)^6p^{6s}
\exp\!\left(\frac{D_{N,R,p}}p\right).
}
\tag{3}
\]

As in the fixed-radius theorem, self-adjoint affiliated local smearings and the stated field-domain or regulated-limit construction are required. Formula (3) retains the full zero-spatial-separation midpoint correlator. The ball is used only for estimating time-filter pieces; the observable is not spatially averaged or replaced by a different filter.

## Uniform Gevrey pieces

Choose a nonnegative compact Gevrey function $\chi$ of order $s$, supported in $(-\eta,\eta)$ for a fixed $1/2<\eta<1$, with

\[
\sum_{j\in\mathbb Z}\chi(u-j)=1.
\]

Such a partition follows by dividing translates of a fixed positive Gevrey bump by their periodic sum. Put

\[
g_{j,R}(t)=f_\beta(t)\chi(t/R-j),
\qquad
f_\beta(t)=\beta^{-1}f_1(t/\beta).
\tag{4}
\]

The support lies strictly inside the time-axis segment $|t-jR|<R$, hence inside a translate of $B_R$. The partition is exact:

\[
O_{f_\beta}=\sum_{j\in\mathbb Z}O_{g_{j,R}}.
\tag{5}
\]

Let $x=R/\beta\leq1$. After translation and rescaling, define

\[
h_{j,x}(u)=f_1(x(j+u))\chi(u).
\tag{6}
\]

The midpoint kernel is holomorphic in $|\operatorname{Im}t|<1/4$ and decays exponentially along every narrower horizontal strip. Cauchy estimates and the Gevrey product rule therefore give fixed $A,B,\kappa>0$ such that

\[
\boxed{
\|h_{j,x}^{(m)}\|_1
\leq A e^{-\kappa x|j|}B^m(m!)^s,
\qquad m\geq0,\quad 0<x\leq1.
}
\tag{7}
\]

For completeness, each derivative hitting $f_1(x(j+u))$ contributes $x^\ell\ell!$ times a fixed exponential-analytic constant. Since $x\leq1$ and $s>1$, these derivatives are absorbed into the Gevrey bound for $\chi$. On its fixed support, $e^{-\kappa|x(j+u)|}\leq e^{\kappa\eta}e^{-\kappa x|j|}$. Thus the constants in (7) do not grow when the radius shrinks.

In the original time variable, the same estimate reads

\[
\|g_{j,R}^{(m)}\|_1
\leq A\frac R\beta e^{-\kappa R|j|/\beta}
\left(\frac BR\right)^m(m!)^s.
\tag{8}
\]

Directly inserting $B/R$ into an unspecified constant from a fixed-scale theorem would conceal the radius dependence. Conformal rescaling instead determines it exactly.

## Conformal moment scaling and the covering sum

For an arbitrary scalar dimension $\Delta$, time translation and dilation covariance imply that $O_{g_{j,R}}$ is unitarily equivalent in the vacuum representation to

\[
\frac R\beta R^{-\Delta}O_{h_{j,x}}.
\]

Consequently the unit-scale Gevrey moment estimate gives

\[
\omega\bigl(|O_{g_{j,R}}|^{2p}\bigr)^{1/(2p)}
\leq C_s K_N\frac R\beta R^{-\Delta}
 e^{-\kappa R|j|/\beta}p^{s\Delta}.
\tag{9}
\]

For $\Delta=3$, each individual piece therefore costs $\beta^{-1}R^{-2}$, not $R^{-3}$: its mass carries the additional factor $R/\beta$.

Weighted Hölder on the translated ball and time-translation invariance of both states give

\[
\rho\bigl(O_{g_{j,R}}^2\bigr)^{1/2}
\leq e^{D_{N,R,p}/(2p)}
\omega\bigl(|O_{g_{j,R}}|^{2p}\bigr)^{1/(2p)}.
\tag{10}
\]

The exact sum satisfies

\[
\frac R\beta\sum_{j\in\mathbb Z}e^{-\kappa R|j|/\beta}
=x\coth(\kappa x/2)
\leq1+\frac2\kappa.
\tag{11}
\]

Thus the $O(\beta/R)$ effective number of pieces cancels their $R/\beta$ mass. Summing (10) in the thermal GNS norm gives

\[
\|O_{f_\beta}\|_{2,\rho}
\leq C_sK_NR^{-\Delta}p^{s\Delta}
 e^{D_{N,R,p}/(2p)}.
\tag{12}
\]

The same bound proves convergence of the complete time tail. Squaring (12), setting $\Delta=3$, and using the exact midpoint identity proves (3). In general dimension $\Delta$, the corresponding geometric cost is $(\beta/R)^{2\Delta}$.

## Rank-dependent radius and order

Suppose

\[
R_N=\beta c_N^{-r},\qquad
K_N\leq K_0c_N^a,
\qquad q_N=1+\delta_0c_N^{-\kappa},
\tag{13}
\]

where $r,a,\kappa\geq0$ and $\delta_0>0$ are fixed. Choose

\[
p_N=\left\lceil1+\delta_0^{-1}c_N^\kappa\right\rceil.
\]

Then $p_N/(p_N-1)\leq q_N$, so monotonicity permits using any bound on $D_{q_N}$. If

\[
\widetilde D_{q_N}(\rho_{N,B_{R_N}}\Vert\omega_{N,B_{R_N}})
\leq D_0c_N^\kappa,
\tag{14}
\]

equation (3) gives

\[
\boxed{
\beta^6G_{N,\beta}(\beta/2)
\leq Cc_N^{2a+6r+6s\kappa}.
}
\tag{15}
\]

Any one fixed $s>1$ suffices. The choice $\delta_0=1$ reproduces the order in the question. The more general constant permits a fixed order interval lying below two when $\kappa=0$.

A constant exponential factor is not necessary for a polynomial conclusion. Formula (3) still yields a polynomial if $D_{N,R_N,p_N}/p_N=O(\log c_N)$, with the coefficient of $\log c_N$ added to the power in (15). What matters is the logarithm of the local comparison cost, together with the explicit geometric and moment factors.

## Optimizing a hypothetical local bound

Suppose a proved local divergence estimate had the form

\[
D_{N,R,p}\leq A c_N^d x^\nu,
\qquad x=R/\beta\leq1,
\tag{16}
\]

uniformly over the radii and orders used. Then (3) becomes

\[
\beta^6G_N(\beta/2)
\leq C K_N^2x^{-6}p^{6s}
\exp\!\left(\frac{A c_N^d x^\nu}{p}\right).
\tag{17}
\]

For fixed $p$, the minimizing radius in this bound is

\[
x_*^\nu=\frac{6p}{A\nu c_N^d},
\tag{18}
\]

when that value is at most one. The resulting power cost is

\[
\boxed{
\beta^6G_N(\beta/2)
\leq C K_N^2c_N^{6d/\nu}p^{6s-6/\nu}.
}
\tag{19}
\]

For the proposed volume-type exponent $\nu=3,d=1$, $R\asymp\beta(p/c_N)^{1/3}$. A fixed admissible order, hence fixed $p$, gives the cost $K_N^2c_N^2$. If instead only $p\asymp c_N^\kappa$ is available, choosing the smallest power shrinkage that keeps the exponential bounded gives

\[
r=\max\!\left(0,\frac{1-\kappa}{3}\right),
\qquad
\text{power}=2a+6s\kappa+2(1-\kappa)_+.
\tag{20}
\]

For $\nu=3$, the exponent increases with $\kappa$ because $6s-2>0$. Thus a fixed admissible Rényi order would be preferable if the radius-dependent theorem actually supplied it.

There is a necessary distinction concerning what a nuclearity argument would bound. If it only yielded

\[
\exp\!\left(\frac{D_{N,R,p}}p\right)
\leq\exp(Ac_Nx^3),
\tag{21}
\]

rather than the divergence estimate (16), sending $q$ toward one gives no further suppression: the factor $1/p$ has already been used in (21). The optimal radius is then $R\asymp\beta c_N^{-1/3}$, independently of $p$, and the bound is $CK_N^2c_N^2p^{6s}$. In either interpretation a volume-type exponential cost can be converted into a polynomial by a shrinking radius, provided its estimate is valid in that regime and genuinely controls the local thermal comparison.

## The nuclearity regime must be checked

The expression $\exp[Cc(R/\beta)^3]$ cannot be extrapolated from a high-temperature asymptotic to $R/\beta\to0$ without a theorem. [Buchholz, D'Antoni and Longo, math-ph/0603083v2, equation (7.1) and Theorem 7.3](https://arxiv.org/html/math-ph/0603083v2#S7) explicitly formulate the relevant asymptotic nuclearity estimate as $\beta\to0$ at fixed region, equivalently $R/\beta\to\infty$ by dilation covariance. Shrinking the region at fixed temperature goes in the opposite direction.

The exact four-dimensional free-scalar conformal character illustrates the distinction. For $m$ scalar copies,

\[
Z_m(s)=\prod_{n\geq1}(1-e^{-sn})^{-mn^2},
\qquad
\log Z_m(s)=m e^{-s}+O(me^{-2s})
\quad(s\to\infty).
\tag{22}
\]

For the full modular-semigroup factor in [local-modular-renyi.md](local-modular-renyi.md),

\[
\cosh s=\cos(2\pi a)+\frac bR\sin(2\pi a).
\tag{23}
\]

At a fixed $0<a<1/2$ and $b\asymp\beta$, shrinking $R$ gives

\[
e^{-s}\sim\frac{R}{2b\sin(2\pi a)},
\qquad
\log Z_m(s)\asymp m\frac R\beta.
\tag{24}
\]

Thus this particular unrestricted character estimate has a small-radius power one, not three. Its higher-dimensional free-field trace is established in [Buchholz, D'Antoni and Longo, section 8.2](https://arxiv.org/html/math-ph/0603083v2#S8.SS2); (22)–(24) follow directly from the product and the semigroup parameter. They do not show that the optimal local thermal comparison must have power one. A different local estimate can be stronger than a full character.

If the semigroup exponent itself scales as $a\asymp c_N^{-\kappa}$, while $R/\beta\asymp c_N^{-r}$ with $r>\kappa$, the same trace has $\log Z\asymp c_N^{1+\kappa-r}$ for $m\asymp c_N$. This statement concerns fixed trace order. Any rank-dependent Schatten order changes the character argument and must be retained explicitly. It does not follow that this trace bounds the needed Rényi divergence: the relative-modular supremum issue remains exactly as explained in the companion note.

The geometric conclusion is therefore useful but conditional. Shrinking balls preserve the exact midpoint filter and cost only a controlled power. This can neutralize a suitably proved radius-dependent exponential comparison. It does not supply that comparison, does not bound the interacting all-state coefficient $K_N$, and does not by itself control the branch-sensitive continued endpoint.
