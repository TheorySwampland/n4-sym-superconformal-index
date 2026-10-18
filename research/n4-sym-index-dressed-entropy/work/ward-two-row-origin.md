# Square threshold for the origin two-row trace

At the Macdonald origin, the complete two-row trace has a square threshold in its marked weight. For every positive integer $k$, the nonvacuum trace of $B_0^k$ against the positive two-letter alphabet first occurs at marked degree $k^2$, and its leading coefficient is explicit. Consequently the grand-fugacity degree of a two-row character with tail $b$ is at most $\lfloor\sqrt b\rfloor+1$, with equality at every square tail. The proof uses Littlewood–Richardson dominance before any absolute estimate. These are new derivations awaiting review; they do not establish a bound at nonzero strict Macdonald parameters.

## Full-parameter target

For independent Macdonald parameters, define

$$
\mathcal F_2(h,t;\xi,q,u)
=\operatorname{Tr}_{\Lambda}
\bigl(\Psi_{h^m(1+t^m)}\mathsf R_\xi(q,u)\bigr).
$$

The two-letter alphabet supports only partitions with at most two rows, and

$$
s_{(d-b,b)}[1,t]
=\frac{t^b-t^{d-b+1}}{1-t}.
$$

Consequently the exact extraction is

$$
\boxed{
X_{(d-b,b)}(\xi;q,u)
=[h^dt^b](1-t)\mathcal F_2(h,t;\xi,q,u),
\qquad 0\leq b\leq d/2,\quad d\geq1.
}
\tag{A1}
$$

Put $A_m=h^m(1+t^m)$, $Z_2=\prod_m(1-A_m)^{-1}$, $M_m=(1-q^m)(1-u^m)$ and $G=[(\xi;q)_\infty(\xi u;u)_\infty]^{-1}$. The same complete normal ordering as in [ward-hook-resummation.md](ward-hook-resummation.md) gives

$$
\mathcal F_2
=\frac{Z_2}{G}\sum_{N\geq0}\xi^N
\mathbb E_{U(N)}\exp\left[
\sum_{m\geq1}\frac1m
\left(1-\frac{M_m}{1-A_m}\right)
|\operatorname{Tr}U^m|^2
\right].
\tag{A2}
$$

This is a coefficientwise identity in $h,\xi$, not a claim of absolute convergence of the grand-rank sum throughout the scalar domain. At the origin, the following result reduces its complete time expansion to

$$
\mathcal F_2(h,t;\xi,0,0)
=(1-\xi)\sum_{k\geq0}\xi^kS_k(h,t),
\tag{A3}
$$

with only $k\leq\lfloor\sqrt b\rfloor$ contributing to a nonvacuum coefficient of marked weight $b$.

## Setup

Use the Hall-unitary conjugation and Bernstein operator of [ward-hook-resummation.md](ward-hook-resummation.md):

$$
\mathcal R_\xi=(1-\xi)(1-\xi B_0)^{-1},
\qquad B_0s_\lambda=s_{(0,\lambda)}.
\tag{1}
$$

For a nonempty partition $\lambda$ of Durfee side $r$, write its Frobenius coordinates as $(a_i\mid c_i)_{i=1}^r$. If $a_r\geq k$, then

$$
B_0^ks_\lambda=(-1)^{rk}s_\beta,
\qquad \beta=\lambda^{[k]}=(a_i-k\mid c_i+k)_{i=1}^r.
\tag{2}
$$

Otherwise the image is zero. Both partitions in (2) have Durfee side $r$, and

$$
\beta_i=\lambda_i-k\quad(1\leq i\leq r),
\qquad
\beta'_j=\lambda'_j+k\quad(1\leq j\leq r),
\qquad
d-|\lambda\cap\beta|=rk.
\tag{3}
$$

The vacuum is fixed separately. Define

$$
S_k(h,t)=\operatorname{Tr}_{\Lambda}
\bigl(\Psi_{h^m(1+t^m)}B_0^k\bigr).
\tag{4}
$$

For $k=0$, this is the separate scalar product $S_0=Z_2=\prod_{m\geq1}[1-h^m(1+t^m)]^{-1}$. Every $S_k$ includes the vacuum contribution one. The square-threshold statements below concern $S_k-1$ with $k\geq1$.

The positive alphabet substitution $X\mapsto X+tX$ gives

$$
[h^dt^b](S_k-1)
=\sum_{\substack{\lambda\vdash d\\a_r\geq k}}
(-1)^{rk}
\sum_{\substack{\eta\vdash d-b\\\nu\vdash b}}
c^\lambda_{\eta,\nu}c^{\lambda^{[k]}}_{\eta,\nu}
\qquad(d\geq1).
\tag{5}
$$

Indeed, $s_\beta[X+tX]=\sum_{\eta,\nu}t^{|\nu|}c^\beta_{\eta,\nu}s_\eta[X]s_\nu[X]$, and taking its $s_\lambda$ coefficient proves (5).

## Common-support lemma

Suppose $\lambda\ne\varnothing$, $\beta=\lambda^{[k]}$ is defined by (2), and

$$
c^\lambda_{\eta,\nu}c^\beta_{\eta,\nu}>0.
$$

Then

$$
\boxed{\quad r\geq k,\qquad |\eta|\geq rk,\qquad |\nu|\geq rk\geq k^2.\quad}
\tag{6}
$$

For a partition $\theta$, let $R_r(\theta)$ be the number of cells in its first $r$ rows, let $C_r(\theta)$ be the number in its first $r$ columns, and put $w_r(\theta)=|\theta\cap(r^r)|$. Since $\eta,\nu\subseteq\lambda$, both lie in the $(r,r)$ fat hook. Therefore

$$
R_r(\theta)+C_r(\theta)=|\theta|+w_r(\theta),
\qquad w_r(\theta)\leq r^2,
\quad\theta\in\{\eta,\nu\}.
\tag{7}
$$

Littlewood–Richardson dominance, applied once directly and once after conjugation, gives

$$
R_r(\lambda)\leq R_r(\eta)+R_r(\nu),
\qquad
C_r(\beta)\leq C_r(\eta)+C_r(\nu).
\tag{8}
$$

The first inequality also follows directly from an LR tableau: all entries in the first $r$ rows are at most $r$, so these rows contain at most $\nu_1+\cdots+\nu_r$ skew cells. The second uses $c^\beta_{\eta,\nu}=c^{\beta'}_{\eta',\nu'}$.

By (3), the sum of the left sides of (8) is $d+r^2+rk$. Equations (7)–(8) consequently imply

$$
r^2+rk\leq w_r(\eta)+w_r(\nu)\leq2r^2.
\tag{9}
$$

Thus $k\leq r$. Finally $\eta,\nu\subseteq\lambda\cap\beta$, so each has size at most $d-rk$. Since their sizes sum to $d$, each also has size at least $rk$. This proves (6). Excluding the vacuum is necessary: it is fixed by every $B_0^k$.

## Exact leading coefficient

For every $k\geq1$,

$$
\boxed{
S_k(h,t)-1
=(-1)^k\frac{h^{2k^2}}{(h;h)_k^2}\,t^{k^2}
+O(t^{k^2+1}).
}
\tag{10}
$$

The vanishing below $k^2$ follows term by term from (6). At $|\nu|=k^2$, equation (6) forces $r=k$. Equality in (9) then forces $w_k(\nu)=k^2$, and hence $\nu=(k^k)$. Also $|\eta|=d-k^2=|\lambda\cap\beta|$, so $\eta=\lambda\cap\beta$.

Conversely, for every $\lambda$ of Durfee side $k$ with $a_k\geq k$, these choices satisfy

$$
\lambda=\eta+(k^k),\qquad
\beta'=\eta'+(k^k).
$$

Both LR coefficients are therefore one: each is a Cartan coefficient $c^{\alpha+\gamma}_{\alpha,\gamma}=1$, with conjugation used for the second. Every contribution in (5) has the same sign $(-1)^{k^2}=(-1)^k$.

The admissible source diagrams consist of the rectangle $(2k)^k$ with independent right and bottom extensions. Equivalently their Frobenius coordinates are

$$
a_i=k+(k-i)+\alpha_i,
\qquad
c_i=(k-i)+\gamma_i,
\qquad 1\leq i\leq k,
$$

where $\alpha,\gamma$ are arbitrary partitions of length at most $k$. Their size generating function is $h^{2k^2}/(h;h)_k^2$, proving (10). In particular the square threshold is attained and cannot be improved.

## Two-row grand degree

For $0\leq b\leq d/2$, the character identity

$$
s_{(d-b,b)}=h_{d-b}h_b-h_{d-b+1}h_{b-1}
$$

gives

$$
\operatorname{Tr}_{\Lambda_d}
\bigl(\mathsf K_{(d-b,b)}B_0^k\bigr)
=[h^dt^b](1-t)S_k(h,t).
\tag{11}
$$

Thus (10) makes this trace zero when $k^2>b$. Combining with (1) proves

$$
\boxed{
\deg_\xi X_{(d-b,b)}(\xi;0,0)
\leq\lfloor\sqrt b\rfloor+1.
}
\tag{12}
$$

For every $k\geq1$ and $d\geq2k^2$, the square tail attains the bound:

$$
\boxed{
\deg_\xi X_{(d-k^2,k^2)}(\xi;0,0)=k+1,
\qquad
[\xi^{k+1}]X_{(d-k^2,k^2)}
=(-1)^{k+1}[h^{d-2k^2}](h;h)_k^{-2}.
}
\tag{13}
$$

The coefficient on the right is nonzero for every stated degree. The scalar case $b=0$ is separately $X_{(d)}=(1-\xi)p(d)$.

## Finite-alphabet corollary

The same argument applies to $A_m=1+\sum_{j=1}^s t_j^m$, with $s\geq1$. A nonzero matrix coefficient of total marked weight $b$ supplies common iterated LR support of $\lambda,\beta$ in a product of $s+1$ Schur functions $s_{\theta_0}\cdots s_{\theta_s}$, where $|\theta_0|=d-b$. Adding the two iterated dominance inequalities gives

$$
r^2+rk\leq\sum_{j=0}^s w_r(\theta_j)\leq(s+1)r^2.
$$

Since $\theta_0\subseteq\lambda\cap\beta$, one also has $b\geq rk$. Hence

$$
\boxed{\quad k^2\leq s b.\quad}
\tag{14}
$$

For an irreducible $\mu\vdash d$ with at most $s+1$ rows, a positive Kronecker coefficient $g_{\mu,\lambda,\beta}$ contributes the highest-weight monomial $t_1^{\mu_2}\cdots t_s^{\mu_{s+1}}$ positively to the corresponding matrix coefficient of $\Psi_A$. Its marked weight is $b=d-\mu_1$. Thus no coefficient extraction shift is needed, and

$$
\boxed{
\deg_\xi X_\mu(\xi;0,0)
\leq\left\lfloor\sqrt{s(d-\mu_1)}\right\rfloor+1
\qquad(\ell(\mu)\leq s+1).
}
\tag{15}
$$

This is an exact origin selection rule. Its continuation to nonzero $q,u$, or to the full joint character coefficient norm, remains open.

## Entire grand-fugacity resummation

The square threshold also gives an analytic resummation of the complete origin grand series. Choose $0\leq H$, $0\leq T<T_*$ with $H(1+T_*)<1$, and write $\mathcal Z(v)=\prod_{m\geq1}(1-v^m)^{-1}$. Then

$$
\boxed{
\|S_k-1\|_{H,T}
\leq\left(\frac{T}{T_*}\right)^{k^2}
\bigl[\mathcal Z(H(1+T_*))-1\bigr]
\qquad(k\geq0),
}
\tag{16}
$$

where the exponent-zero factor at $k=0$ is one. Indeed, $B_0^k$ is a signed partial permutation of the orthonormal Schur basis. The permutation character associated with $h_{d-b}h_b$ has dimension $\binom db$, so its Kronecker operator has Hall norm at most $\binom db$. Consequently $|[h^dt^b]\bigl(S_k-1\bigr)|\leq p(d)\binom db$ for $d\geq1$. Summing at $(H,T_*)$ gives the bracketed expression. For $k\geq1$, every nonzero coefficient has $b\geq k^2$, allowing the displayed factor to be extracted when replacing $T_*$ by $T$.

For every finite grand radius $\rho\geq0$, equation (A3) therefore yields

$$
\boxed{
\|\mathcal F_2(h,t;\xi,0,0)-1\|_{\rho,H,T}
\leq(1+\rho)\bigl[\mathcal Z(H(1+T_*))-1\bigr]
\sum_{k\geq0}\rho^k
\left(\frac{T}{T_*}\right)^{k^2}<\infty.
}
\tag{17}
$$

Thus the complete origin trace is entire in $\xi$, with values in the joint coefficient-norm space in $h,t$, throughout $H(1+T)<1$. The last sum is a theta-type majorant; at $T=0$, only its $k=0$ term remains. This conclusion retains the complete grand-fugacity series and does not extend the theorem away from the Macdonald origin.
