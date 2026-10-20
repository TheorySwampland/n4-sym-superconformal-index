# Signed homogeneous trace at the physical root

Date: 2026-10-20. The complete numerical physical source has an explicitly growing signed Hall–Littlewood trace in each homogeneous degree. Its leading coefficient is a nonzero convergent product, and its phase is retained. A band of partition lengths proportional to the square root of that degree supplies the trace. Consequently, when the degree is proportional to $N^2$, this signed growth occurs at lengths proportional to $N$.

The same calculation proves divergence of the actual numerical absolute partition sum in the proposed infinite root-length transform, strengthening the source-monomial obstruction in [finite-beta-newton-moment.md](finite-beta-newton-moment.md). It does not prove divergence of that note's signed local germ, or a lower bound on the length-weighted physical index. The derivation has not received an independent review.

## Full physical source

Use the root orientation and benchmark of [finite-beta-growing-jet.md](finite-beta-growing-jet.md):

$$
\beta=\frac\pi{\sqrt{15}},\qquad
\zeta=e^{2\pi i/5},\qquad
p=e^{-\beta-i\pi/5},\qquad
h_m=1-\frac{(1-p^m\zeta^{2m})^2}{(1-p^m)^2}.
\tag{1}
$$

The full letter is $f_m=\zeta^m+(1-\zeta^m)h_m$. In particular $h_{5m}=0$. Let $\mathcal T_{\mathbf h}p_m=h_mp_m$, and let $a_\lambda(\zeta,\mathbf h)$ be its Hall–Littlewood diagonal in the convention of [hl-root.md](hl-root.md). These are finite polynomial expressions at each partition, evaluated at the numerical values (1).

The existing all-mode certificate, as used after equation (14) of [finite-beta-conditional-gap.md](finite-beta-conditional-gap.md), gives

$$
|h_m|\le b_m:=0.89e^{-2(m-1)/5}\quad(m\ge2),
\qquad
h_1=0.73909434906130\ldots+3.06546904758567\ldots i,
\qquad |h_1|>1.
\tag{2}
$$

No new finite-mode approximation is used below. The zero resonant values satisfy the same bound.

## Exact signed trace and its pole

Define

$$
T_H:=\sum_{\lambda\vdash H}a_\lambda(\zeta,\mathbf h).
\tag{3}
$$

This is the trace of $\mathcal T_{\mathbf h}$ on the finite-dimensional homogeneous symmetric-function space of degree $H$. In the power-sum basis the eigenvalue at $p_\mu$ is $\prod_i h_{\mu_i}$. Trace invariance therefore gives the exact identity

$$
\boxed{
T_H=[z^H]\prod_{m\ge1}(1-h_mz^m)^{-1}.}
\tag{4}
$$

Put

$$
G(z):=\prod_{m\ge2}(1-h_mz^m)^{-1},\qquad
C_*:=G(1/h_1)
=\prod_{m\ge2}(1-h_m/h_1^m)^{-1}.
\tag{5}
$$

By (2), $G$ is holomorphic and nonzero on a neighborhood of the closed unit disk. For instance, on $|z|\le e^{1/5}$,

$$
|h_mz^m|\le0.89e^{2/5-m/5}\le0.89
\quad(m\ge2),
$$

and the bounds are summable. Since $|h_1|>1$, $C_*$ is a convergent nonzero product. Thus the only pole of $G(z)/(1-h_1z)$ inside the unit disk is the simple pole at $z=1/h_1$.

An explicit coefficient remainder follows without a contour asymptotic. Set

$$
\mathcal B:=\exp\!\left[
\frac{0.89e^{-2/5}}
{(1-e^{-2/5})(1-0.89e^{-2/5})}
\right].
\tag{6}
$$

The inequality $-\log(1-b_m)\le b_m/(1-b_2)$ shows $|G(z)|\le\mathcal B$ for $|z|\le1$, and also $|C_*|\le\mathcal B$. The apparent pole of

$$
\frac{G(z)-C_*}{1-h_1z}
$$

is removable. On the unit circle its modulus is at most $2\mathcal B/(|h_1|-1)$. Cauchy's coefficient bound proves

$$
\boxed{
\left|T_H-C_*h_1^H\right|
\le\frac{2\mathcal B}{|h_1|-1},\qquad H\ge0.}
\tag{7}
$$

In particular,

$$
T_H=C_*h_1^H\left[1+O(|h_1|^{-H})\right].
\tag{8}
$$

Equation (8) is a signed asymptotic for the full numerical source. It already includes cancellations among all partitions of degree $H$ and among the source monomials in each diagonal entry.

## Uniform bound at a fixed length

The next step locates the lengths that supply (8). Introduce a complex degree marker $u$ by the full physical substitution

$$
h_m(\delta,u)=u^m h_m(\delta),\qquad
t_\delta=\zeta e^{-\delta},
$$

and write $E_n(\delta,u)$ for the corresponding scalar-normalized physical index. This multiplies its regular coupling $g_m(\delta)$ by $u^m$; it does not change the scalar kernel. Define the fixed-length functions by the finite inversion from finite-beta-newton-moment.md,

$$
\mathcal H_l(\delta,u)
:=(t_\delta;t_\delta)_l A_l(t_\delta,u)
=\sum_{n=0}^{l}(-1)^{l-n}
t_\delta^{\binom{l-n}{2}}
{l\brack n}_{t_\delta}E_n(\delta,u).
\tag{9}
$$

Each $A_l$ is holomorphic at $\delta=0$. One can first retain finitely many Fourier modes, use the formal Hall–Littlewood identity to remove the possible root pole in (9), and then pass to the full source on the common original contour. No convergence of an infinite length sum is needed.

Fix

$$
0<s<\min\{1,4\beta/7\},\qquad D:=D_\beta(s),
\tag{10}
$$

where $D_\beta$ is the explicit all-mode contour constant in equations (22)–(26) of finite-beta-growing-jet.md. For $|u|\le1$, multiplying by $u^m$ does not enlarge that majorant. At every $n\le l$, on the common disk $|\delta|\le s/(2l)$,

$$
|E_n(\delta,u)|\le e^{Dn^2}\le e^{Dl^2}.
\tag{11}
$$

The geometric source decay in fact leaves an open neighborhood of $|u|\le1$ in this bound's holomorphic domain. Thus Cauchy coefficient extraction in $u$ is legitimate after removing the root singularity in (9).

The Gaussian binomial has nonnegative coefficients, degree $n(l-n)$, and value $\binom ln$ at one. Since $|t_\delta|\le e^{s/(2l)}$, and

$$
n(l-n)+\binom{l-n}{2}\le\binom l2,
$$

equation (9) gives

$$
\sup_{|\delta|\le s/(2l),\,|u|\le1}
|\mathcal H_l(\delta,u)|
\le2^l e^{s(l-1)/4}e^{Dl^2}.
\tag{12}
$$

Write $l=5k+a$, $0\le a<5$, and $C_a=(\zeta;\zeta)_a$. The scalar factor has leading coefficient

$$
(t_\delta;t_\delta)_l
=25^k k!C_a\,\delta^k+O(\delta^{k+1}).
\tag{13}
$$

The numerator in (9) has a zero of order at least $k$. Cauchy's estimate at that order, followed by (13), therefore proves

$$
|A_l(\zeta,u)|
\le\frac{2^l e^{s(l-1)/4}e^{Dl^2}}
{|C_a|25^k k!}\left(\frac{2l}{s}\right)^k.
\tag{14}
$$

For $k\ge1$, use $k!\ge(k/e)^k$ and $(1+a/(5k))^k\le e^{a/5}$. With

$$
C_0:=\frac{e^{4/5}}{\min_{0\le a<5}|C_a|},\qquad
c_s:=\log2+\frac s4+\frac15\log\frac{2e}{5s},
$$

the same bound also covers $0\le l<5$, and yields

$$
\boxed{
\sup_{|u|\le1}|A_l(\zeta,u)|
\le C_0e^{Dl^2+c_sl},\qquad l\ge0.}
\tag{15}
$$

Set

$$
a_{l,H}:=\sum_{\substack{\lambda\vdash H\\\ell(\lambda)=l}}
a_\lambda(\zeta,\mathbf h).
$$

Homogeneity gives $A_l(\zeta,u)=\sum_Ha_{l,H}u^H$ in its actual analytic disk. Applying Cauchy on $|u|=1$ to (15) gives the uniform signed coefficient bound

$$
\boxed{|a_{l,H}|\le C_0e^{Dl^2+c_sl}.}
\tag{16}
$$

This is a bound after the finite-degree partition sum at a fixed length. No absolute partition norm is used to justify the analytic disk.

## Signed length band

Root multiplicity factorization from hl-root.md and $h_{5m}=0$ imply

$$
a_\lambda(\zeta,\mathbf h)=0
\quad\text{if some }m_j(\lambda)\ge5.
\tag{17}
$$

If $l=4q+a$, $0\le a<4$, the smallest degree of a partition of length $l$ with all multiplicities below five is

$$
D_{\min,5}(l)=2q(q+1)+a(q+1).
\tag{18}
$$

Let $L_H$ be the largest $l$ with $D_{\min,5}(l)\le H$. Then $L_H=\sqrt{8H}+O(1)$, and no length greater than $L_H$ contributes to $T_H$.

Choose any fixed $\gamma>0$ satisfying

$$
D\gamma^2<\log|h_1|.
\tag{19}
$$

By (16),

$$
\left|\sum_{l\le\gamma\sqrt H}a_{l,H}\right|
\le C_0(\gamma\sqrt H+1)
\exp[D\gamma^2H+c_s\gamma\sqrt H].
\tag{20}
$$

Combining (7), (17), and (20) gives the actual signed band asymptotic

$$
\boxed{
\sum_{\substack{\lambda\vdash H\\
\gamma\sqrt H<\ell(\lambda)\le L_H}}
a_\lambda(\zeta,\mathbf h)
=C_*h_1^H+
O\!\left(e^{D\gamma^2H+O(\sqrt H)}\right)+O(1).}
\tag{21}
$$

Its relative error decays exponentially in $H$. In particular its normalized logarithmic modulus tends to $\log|h_1|$. For $H/N^2\to\eta>0$, the band has lengths between $\gamma\sqrt\eta\,N+o(N)$ and $\sqrt{8\eta}\,N+o(N)$. This is a genuine signed macroscopic-length statement for the homogeneous trace, with the complete physical source retained.

## Numerical absolute partition divergence

For a fixed complex $V$ with $V^5\ne1$, define the root length weight

$$
P_l(V;\zeta)=\prod_{a=0}^{l-1}(1-V\zeta^{-a}).
$$

Writing $l=5q+a$ gives

$$
P_l(V;\zeta)=(1-V^5)^qP_a(V;\zeta).
\tag{22}
$$

Every residual factor $P_a(V;\zeta)$ is nonzero under the stated hypothesis. Since only $l\le L_H$ survives, (22) gives constants $c_V>0$ and $C_V\ge0$ such that

$$
\min_{0\le l\le L_H}|P_l(V;\zeta)|
\ge c_Ve^{-C_V\sqrt H}.
\tag{23}
$$

The triangle inequality applied to the already evaluated numerical diagonal, followed by (7), now proves, for all sufficiently large $H$,

$$
\boxed{
\sum_{\lambda\vdash H}
|a_\lambda(\zeta,\mathbf h)P_{\ell(\lambda)}(V;\zeta)|
\ge c'_Ve^{-C_V\sqrt H}|h_1|^H.}
\tag{24}
$$

The lower bound grows exponentially. Consequently the full numerical absolute partition sum

$$
\sum_\lambda
|a_\lambda(\zeta,\mathbf h)P_{\ell(\lambda)}(V;\zeta)|
$$

diverges for every fixed $V$ with $V^5\ne1$. Unlike a source-monomial norm, this includes all cancellations within each actual physical $a_\lambda$ before taking its modulus. No positivity of those diagonals is assumed.

The excluded fifth roots matter: their length weights vanish beyond a bounded residual length. Also, (24) does not contradict the finite physical polynomial in finite-beta-newton-moment.md. That polynomial uses only lengths $l\le N$ and defines each fixed-length coefficient by its analytic finite-rank value. An infinite partition rearrangement is a further operation that (24) does not permit absolutely.

## Scope

Equations (7) and (21) control a genuinely signed homogeneous trace. Equation (24) rules out absolute summation of the numerical full-source partition expansion at generic root-length argument. These strengthen the diagnosis of the infinite resummation problem.

They do not control the differently weighted sum entering the index. The factors $P_l(V;\zeta)$ vary with length, and the finite-regulator source also varies with the regulator; either operation can change the signed cancellation in (21). Nor does absolute divergence imply that the signed local germs or the grand-rank quotient have zero convergence radius after their fixed-length analytic definitions. The physical macroscopic-block cancellation remains unresolved by this trace argument.
