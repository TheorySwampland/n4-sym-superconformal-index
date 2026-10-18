# Full higher-mode remainder at the fifth root

Date: 2026-10-18. At the finite benchmark, the entire source after removing its first regular mode has an actual joint coefficient norm of size $\exp[O(N\log N)]$ on the balanced approach $\delta_N=\beta/N^2$. The norm is a sum of total variations of signed coefficient measures and permits independent enlargement of every higher-mode coupling. It retains all resonant modes and every Fourier tail. An arbitrary complex first-mode linear field has an explicit uniform bound, including when that field is of order $N$. The complete physical index is then one exact complex Gaussian average of this conditional signed function. Its possible contribution at the proposed pressure is confined to the single-field annulus $N/2\le|\xi|\le4N$: both complementary regions have strictly smaller certified upper rates.

This gives a controlled remainder around the unstable first mode. It does not supply a relative estimate between the conditional function and its scalar-only value, or determine the cancellation in the remaining Gaussian average.

## Parameter and source

Use the balanced parameters of [finite-beta-oriented-contour.md](finite-beta-oriented-contour.md):

$$
\beta={\pi\over\sqrt{15}},\quad
\alpha={2\pi\over5},\quad
\zeta=e^{i\alpha},\quad
p=e^{-\beta-i\pi/5},\quad
t_\delta=\zeta e^{-\delta},\quad
v_\delta=p\zeta^2e^{\delta/2},
$$
$$
f_m(\delta)=t_\delta^m+g_m(\delta),\qquad
g_m(\delta)=(1-t_\delta^m)h_m(\delta),\qquad
h_m(\delta)=1-{(1-v_\delta^m)^2\over(1-p^m)^2}.
\tag{1}
$$

Throughout the finite-rank estimates, assume

$$
0<\delta\le\delta_0:={\beta\over100},\qquad
\eta={2\over5},\qquad
\Lambda_m=e^{\eta(m-1)}\quad(m\ge2),\qquad
d_m=1-\cos(m\alpha).
\tag{2}
$$

The two estimates needed below are

$$
\boxed{\displaystyle
\Lambda_m|g_m(\delta)|
\le0.89\,e^{-\delta m}d_m
\quad(m\ge2,\ 5\nmid m),}
\tag{3}
$$
$$
\boxed{\displaystyle
\sum_{\substack{m\ge1\\5\mid m}}
{\Lambda_m|g_m(\delta)|\over m}
\le0.611\,\delta^2.}
\tag{4}
$$

Only the first regular mode is left outside these bounds. In particular (4) retains the complete resonant source at positive regulator, rather than setting it to its zero boundary value.

## All-mode certificate

Put $R=e^{-\beta}$ and $s_m=e^{-(\beta-\delta_0/2)m}$. The elementary numerator formula

$$
h_m(\delta)
={2(v_\delta^m-p^m)+p^{2m}-v_\delta^{2m}\over(1-p^m)^2}
$$

gives, uniformly on $[0,\delta_0]$,

$$
|h_m(\delta)|\le{4s_m+2s_m^2\over(1-R^m)^2},\qquad
|h'_m(\delta)|\le{m s_m(1+s_m)\over(1-R^m)^2},
$$
$$
|g'_m(\delta)|\le J_m
:={m(6s_m+4s_m^2)\over(1-R^m)^2}.
\tag{5}
$$

Consequently the ratio in (3), for $m=2,3,4$, is bounded by

$$
B_m:={e^{\eta(m-1)+\delta_0m}\bigl(|g_m(0)|+\delta_0J_m\bigr)\over d_m}.
$$

Arb arithmetic certifies

$$
B_2<0.885,\qquad B_3<0.478,\qquad B_4<0.864.
\tag{6}
$$

For every $m\ge6$ with $5\nmid m$, use $d_m\ge d_1$ and $|1-t_\delta^m|\le2$ in (5). The ratio is at most

$$
Q_m:={e^{-\eta}\left[
8e^{-(\beta-3\delta_0/2-\eta)m}
+4e^{-(2\beta-2\delta_0-\eta)m}\right]
\over(1-R^m)^2d_1}
\le Q_6<0.723.
\tag{7}
$$

Both decay exponents are positive, so $Q_m$ decreases with $m$. Equations (6) and (7) prove (3) for every nonresonant mode; mode five belongs to (4).

For $m=5k$, $t_\delta^m=e^{-\delta m}$, $p^m=(-1)^kR^m$, and $v_\delta^m=p^m e^{\delta m/2}$. Hence $h_m(0)=0$ and (5) gives

$$
|g_m(\delta)|
\le{\delta^2m^2s_m(1+s_m)\over(1-R^m)^2}.
\tag{8}
$$

Let $s=e^{-(\beta-\delta_0/2)}$ and $a=s e^\eta<1$. Summing the geometric derivative series yields

$$
\sum_{5\mid m}{\Lambda_m|g_m(\delta)|\over m}
\le C_\eta\delta^2,\qquad
C_\eta:={5e^{-\eta}a^5(1+s^5)
\over(1-R^5)^2(1-a^5)^2}<0.611.
\tag{9}
$$

The [certificate script](finite_beta_stable_remainder.py) verifies (6), (7), and (9) at 192-bit Arb precision. Run it with `uv run research/n4-sym-index-dressed-entropy/work/finite_beta_stable_remainder.py` from the repository root. No finite cutoff substitutes for either infinite series.

## Signed coefficient measure

Let $dH_N$ be normalized Haar measure on $U(N)$ and write $P_m(U)=\operatorname{Tr}U^m$. Separate only the first regular mode by defining

$$
d\mathsf M_{N,\delta}(\boldsymbol\lambda;U)
=\exp\left[
\sum_{m\ge1}{t_\delta^m\over m}|P_m|^2
+\sum_{m\ge2}{\lambda_mg_m(\delta)\over m}|P_m|^2
\right]dH_N(U).
\tag{10}
$$

This measure is complex. Its source is absolutely convergent, uniformly for $|\lambda_m|\le\Lambda_m$, because $\beta-\delta_0/2-\eta>0$. For a nonnegative multi-index $\mathbf k=(k_m)_{m\ge2}$ with finite support, its exact coefficient measure is

$$
d\mathsf M_{\mathbf k}(U)
=\exp\left[\sum_{m\ge1}{t_\delta^m\over m}|P_m|^2\right]
\prod_{m\ge2}{1\over k_m!}
\left({g_m(\delta)\over m}|P_m|^2\right)^{k_m}dH_N(U).
\tag{11}
$$

Thus all the physical higher-mode phases remain in the signed coefficients. Put $\boldsymbol\Lambda^{\mathbf k}=\prod_{m\ge2}\Lambda_m^{k_m}$. Tonelli's theorem gives the exact identity

$$
\sum_{\mathbf k}\boldsymbol\Lambda^{\mathbf k}
\|\mathsf M_{\mathbf k}\|_{\rm TV}
=\int_{U(N)}\exp\left[
\sum_{m\ge1}{\operatorname{Re}t_\delta^m\over m}|P_m|^2
+\sum_{m\ge2}{\Lambda_m|g_m(\delta)|\over m}|P_m|^2
\right]dH_N.
\tag{12}
$$

There is no coefficient-extraction loss in (12).

To bound this integral, use the finite-rank Haar regularization proved in [finite-beta-modulus-upper.md](finite-beta-modulus-upper.md). For $r=e^{-\delta}$ and unit-circle eigenvalues,

$$
\log|\Delta|^2
\le-\sum_{m\ge1}{r^m\over m}|P_m|^2
-N\log(1-r)+\delta\binom N2.
\tag{13}
$$

The first-mode coefficient after adding (13) is $-r d_1$. Every higher nonresonant coefficient is nonpositive by (3), and its unused margin is at least $0.11r^m d_m/m$. The resonant terms are at most $0.611\delta^2N^2$ by (4) and $|P_m|\le N$. With

$$
\mathcal B_{N,\delta}
:={1\over N!}
\exp\left[-N\log(1-e^{-\delta})
+\delta\binom N2+0.611\delta^2N^2\right],
\tag{14}
$$

integration of the normalized angular measure therefore proves

$$
\boxed{\displaystyle
\sum_{\mathbf k}\boldsymbol\Lambda^{\mathbf k}
\|\mathsf M_{\mathbf k}\|_{\rm TV}
\le\mathcal B_{N,\delta}.}
\tag{15}
$$

In particular, the map from any bounded insertion $F(U)$ to its complete higher-mode series obeys

$$
\sum_{\mathbf k}\boldsymbol\Lambda^{\mathbf k}
\left|\int F\,d\mathsf M_{\mathbf k}\right|
\le\mathcal B_{N,\delta}\|F\|_\infty.
\tag{16}
$$

For $\delta_N=\beta/N^2$ and $N\ge10$, all hypotheses hold and $\log\mathcal B_{N,\delta_N}=O(N\log N)$. Equations (15) and (16) are uniform in the complete higher-mode coupling polydisk. They concern the physical finite-rank Haar integral on this balanced approach, rather than an unregularized scalar-root measure.

## Conditional first-mode field

Define the exact entire function of two independent complex variables

$$
\mathcal L_{N,\delta}(a,b;\boldsymbol\lambda)
=\int_{U(N)}e^{aP_1+bP_{-1}}
\,d\mathsf M_{N,\delta}(\boldsymbol\lambda;U).
\tag{17}
$$

For its higher-mode coefficient norm, one can retain the negative first-mode term in (13). Since $P_{-1}=\overline{P_1}$,

$$
\operatorname{Re}(aP_1+bP_{-1})
=\operatorname{Re}\bigl((a+\overline b)P_1\bigr)
\le|a+\overline b|\,|P_1|.
$$

Put $\kappa_\delta=e^{-\delta}d_1>0$ and

$$
\psi_{N,\delta}(L)
:=\max_{0\le x\le N}\{Lx-\kappa_\delta x^2\}
=\begin{cases}
L^2/(4\kappa_\delta),&0\le L\le2\kappa_\delta N,\\
NL-\kappa_\delta N^2,&L\ge2\kappa_\delta N.
\end{cases}
\tag{18}
$$

The argument of (12)–(15), with this insertion, proves

$$
\boxed{\displaystyle
\sum_{\mathbf k}\boldsymbol\Lambda^{\mathbf k}
\left|[\boldsymbol\lambda^{\mathbf k}]
\mathcal L_{N,\delta}(a,b;\boldsymbol\lambda)\right|
\le\mathcal B_{N,\delta}
e^{\psi_{N,\delta}(|a+\overline b|)}.}
\tag{19}
$$

In particular $\psi_{N,\delta}(L)\le\min\{NL,L^2/(4\kappa_\delta)\}$. For $a=NA$, $b=NB$, equation (19) has the explicit rate

$$
\log\|\mathcal L_{N,\delta_N}(NA,NB;\cdot)\|_{\boldsymbol\Lambda}
\le O(N\log N)
+N^2\max_{0\le x\le1}
\bigl\{|A+\overline B|x-\kappa_{\delta_N}x^2\bigr\}.
\tag{20}
$$

The finite-rank inequality (19) is uniform for arbitrary complex $a,b$; it does not assume that the unstable field is small. Its left side is an actual joint coefficient norm, including the coefficient at zero and every higher-mode interaction.

## Exact remaining scalar integral

Choose either square root $c_\delta=\sqrt{g_1(\delta)}$, and let $\xi$ be a standard complex Gaussian with density $\pi^{-1}e^{-|\xi|^2}d^2\xi$. The same complex square root multiplies both fields. The elementary Gaussian identity gives, at every finite rank,

$$
\boxed{\displaystyle
I_N^U(\delta)
=\mathbb E_\xi\,
\mathcal L_{N,\delta}
\left(c_\delta\xi,c_\delta\overline\xi;\mathbf1\right).}
\tag{21}
$$

Indeed the Gaussian average of $e^{c_\delta\xi P_1+c_\delta\overline\xi P_{-1}}$ is $e^{g_1(\delta)|P_1|^2}$. At fixed $N$, the elementary bound $e^{2|c_\delta|N|\xi|}$ justifies Fubini. Equation (21) retains the phase of the first coupling and the complete physical higher-mode source.

Common $U(1)$ rotation of the eigenvalues shows that the conditional function depends only on $w=ab$:

$$
\mathcal L_{N,\delta}(a,b;\boldsymbol\lambda)
=\mathcal H_{N,\delta}(ab;\boldsymbol\lambda),\qquad
\mathcal H_{N,\delta}(w;\boldsymbol\lambda)
=\sum_{k\ge0}{w^k\over(k!)^2}
\int|P_1|^{2k}\,d\mathsf M_{N,\delta}(\boldsymbol\lambda).
\tag{21a}
$$

The function $\mathcal H$ is entire. Setting $a=b=\sqrt w$ in (19) gives the directional coefficient norm

$$
\|\mathcal H_{N,\delta}(w;\cdot)\|_{\boldsymbol\Lambda}
\le\mathcal B_{N,\delta}
\exp\!\left[\psi_{N,\delta}\bigl(2|\operatorname{Re}\sqrt w|\bigr)\right]
\le\mathcal B_{N,\delta}e^{2N\sqrt{|w|}}.
\tag{21b}
$$

The right side is independent of the square-root branch. Polar integration in (21) now gives the exact one-dimensional transform

$$
\boxed{\displaystyle
I_N^U(\delta)=\int_0^\infty e^{-x}
\mathcal H_{N,\delta}\bigl(g_1(\delta)x;\mathbf1\bigr)\,dx.}
\tag{21c}
$$

The order-at-most-one-half bound (21b) permits ordinary contour rotation: for every fixed $|\phi|<\pi/2$,

$$
I_N^U(\delta)=e^{i\phi}\int_0^\infty
e^{-e^{i\phi}x}
\mathcal H_{N,\delta}\bigl(g_1(\delta)e^{i\phi}x;\mathbf1\bigr)\,dx.
\tag{21d}
$$

On the intervening sector, exponential decay from $e^{-x}$ dominates the $e^{O(\sqrt{|x|})}$ growth at fixed rank. This proves the rotation while retaining the same complete higher-mode norm; it does not specify a saddle or its phase.

The linear cap in (19) also controls the region beyond fields of order $N$. Write $\chi_\delta=|\operatorname{Re}c_\delta|$. For $R_{\rm f}>2\chi_\delta$,

$$
\mathbb E_\xi\left[
\mathbf1_{|\xi|>R_{\rm f}N}
\left|\mathcal L_{N,\delta}
(c_\delta\xi,c_\delta\overline\xi;\mathbf1)\right|
\right]
\le{\mathcal B_{N,\delta}\over1-2\chi_\delta/R_{\rm f}}
\exp\left[-(R_{\rm f}^2-2\chi_\delta R_{\rm f})N^2\right].
\tag{22}
$$

To prove this, use $|a+\overline b|=2\chi_\delta|\xi|$ and $\psi_{N,\delta}(L)\le NL$, then integrate $2r e^{-r^2+2\chi_\delta Nr}$ over $r>R_{\rm f}N$. On this region its exponent is at most $-(1-2\chi_\delta/R_{\rm f})r^2$. The quantity $\chi_\delta$ is bounded on $[0,\delta_0]$, so one fixed $R_{\rm f}$ works along the balanced sequence.

## Gaussian annulus localization

The same certificate verifies the strict limiting bounds

$$
\chi_0=\left|\operatorname{Re}\sqrt{g_1(0)}\right|<1.9,
\qquad \kappa_0=1-\cos\alpha>0.69,
\qquad P_*={3\beta\over2}>1.21.
\tag{23}
$$

By continuity, $\chi_{\delta_N}<1.9$ and $\kappa_{\delta_N}>0.69$ for every sufficiently large $N$. Write $|\xi|=Nr$. The exponent in the absolute Gaussian integrand of (21), apart from $\log\mathcal B_{N,\delta_N}$, is bounded by $N^2\overline F(r)$, where

$$
\overline F(r)
=-r^2+\max_{0\le x\le1}\{3.8rx-0.69x^2\}.
\tag{24}
$$

On $0\le r\le0.69/1.9$, this equals $(1.9^2/0.69-1)r^2$, which increases. For $r\ge0.69/1.9$, it equals $-r^2+3.8r-0.69$. Thus

$$
\max_{0\le r\le1/2}\overline F(r)=\overline F(1/2)=0.96,
\qquad
\overline F(4)=-1.49.
\tag{25}
$$

For $r\ge4$, the latter quadratic decreases and obeys

$$
\overline F(r)\le-1.49-{21\over40}(r^2-16).
\tag{26}
$$

Define the actual signed annulus integral, with the complete higher-mode source retained,

$$
\mathfrak J_N
:={1\over\pi}\int_{N/2\le|\xi|\le4N}
e^{-|\xi|^2}
\mathcal L_{N,\delta_N}
\left(c_{\delta_N}\xi,c_{\delta_N}\overline\xi;\mathbf1\right)d^2\xi.
\tag{27}
$$

Equivalently, the scalar form (21c) gives

$$
\mathfrak J_N=\int_{N^2/4}^{16N^2}e^{-x}
\mathcal H_{N,\delta_N}\bigl(g_1(\delta_N)x;\mathbf1\bigr)\,dx.
\tag{27a}
$$

Integrating the radial majorants in (25) and (26) gives, for all sufficiently large $N$,

$$
\boxed{\displaystyle
|I_N^U(\delta_N)-\mathfrak J_N|
\le\mathcal B_{N,\delta_N}
\left[{N^2\over4}e^{0.96N^2}
+{40\over21}e^{-1.49N^2}\right].}
\tag{28}
$$

The inner disk contributes at most its scaled area $N^2/4$ times the first exponential. For the outer region, integrating $2N^2r\exp[-(21/40)N^2(r^2-16)]$ from four to infinity gives $40/21$. Since $\log\mathcal B_{N,\delta_N}=o(N^2)$, both error rates lie strictly below $P_*$. Equation (28) identifies the only remaining Gaussian region that can contribute at that pressure; it does not assert that this contribution occurs.

The physical special-unitary index is $I_N^{SU}=I_N^U/I_1^U$, with $I_1^U=(1-t_\delta)^{-1}\exp(\sum_mg_m(\delta)/m)$ bounded above and below in modulus near the root. Dividing both the index and (27) by this rank-independent factor preserves the rates in (28). The remaining analytic target is the signed large-field behavior of (17) on the annulus in (27). Neither the coefficient norm nor the localization compares this function relatively to its scalar-only value or prevents cancellation of its Gaussian average. No pressure or entropy equality follows from these bounds alone.
