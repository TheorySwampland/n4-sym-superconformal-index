# Uniform perturbation of the actual centered bath near the origin

Date: 2026-10-27. Batch 49, baseline `2c8e695`. The exploration entry was reread in full. The complete transformed physical bath, integrated against the actual trace constraint and coarea factor, differs from its value at zero center by $O(|c|+N|c|^2)$ after division by $N^2$. The estimate is uniform for the logarithmically growing origin scale $c=e^{i\varphi}v/N$, $0\le v\le C\sqrt{\log N}$.

The proof uses a fixed analytic bidisk for the full physical source and the stable-bath scalar density theorem. A positive inflated bath controls the perturbation and the coarea correction; the physical bath itself retains its complex phase. The resulting pointwise error has integrable Gaussian weights on the selected decreasing center ray and supports an $O(N^{-1})$ error after the origin integral. No Gaussian replacement of the whole compact shape measure, new computation, or old certificate rerun is used. The derivation awaits separate review.

## Physical source and scalar density input

Keep

$$
p=e^{-13/170-5\pi i/102},\quad q=p^{50},\quad
\xi=ie^{-13/10},\quad
f_m=1-\frac{(1-\xi^m)^3}{(1-p^m)(1-q^m)},
$$
$$
g_*=f_1,\qquad C_* =\prod_{m\ge1}(1-f_m),\qquad
B_\infty=\prod_{m\ge2}(1-f_m)^{-1}.
\tag{1}
$$

In particular, $C_*B_\infty=1-g_*$. Write $P_m(U)=\operatorname{Tr}U^m$, let $\mu_N$ be probability Haar measure, and set

$$
\mathcal H(U)=\sum_{m\ge2}\frac{f_m}{m}|P_m(U)|^2,
\qquad
d\sigma_N=(N^2-|P_2|^2)\delta^{(2)}(P_1)\,d\mu_N.
\tag{2}
$$

For a stable diagonal bath $b=(b_m)_{m\ge2}$, denote its first-trace density by

$$
d_{N,b}(z)=\int\delta^{(2)}(P_1(U)-z)
\exp\left(\sum_{m\ge2}\frac{b_m}{m}|P_m(U)|^2\right)d\mu_N(U).
\tag{3}
$$

The [stable-bath local density theorem](one-nome-stable-bath-local-density-49.md) applies to fixed families with uniform geometric coefficient decay and $\sup_m\operatorname{Re}b_m<1$. We use only its values at zero:

$$
d_{N,f}(0)=\frac{B_\infty}{\pi}+O(e^{-\kappa_fN}),
\tag{4}
$$

and a uniform upper bound for one positive inflated bath specified below. Equations (28)--(29) of [that same theorem](one-nome-stable-bath-local-density-49.md) explicitly provide the positive constrained exponential moment and its polynomial moment bounds. Thus no separate multivariate insertion theorem is required.

## Complete analytic coefficient bounds

Put $s=|p|$, $t=|q|$, and $v_*=|\xi|$. The physical splitting of the source gives the uniform bound

$$
|f_m|\le F_0s^m,\qquad
F_0=\frac1{1-s}+\frac1{1-t}
+\frac6{(1-s)(1-t)}.
\tag{5}
$$

Here $t,v_*,v_*^2\le s$. Fix constants independent of rank:

$$
R=s^{-1/8}>1,\qquad L=s^{-1/4},\qquad
c_0=\frac{L-R}{2(1+LR)}>0.
\tag{6}
$$

For $|c|\le c_0$, $|z|\le R$,

$$
|M_c(z)|=\left|\frac{z+c}{1+cz}\right|<L,
\qquad sL^2=\sqrt s<1.
$$

Consequently the full logarithmic source

$$
\mathcal E(z)=\sum_{m\ge1}\frac{f_mz^m}{m}
$$

converges absolutely at every argument used in the following two kernels:

$$
\begin{aligned}
\mathscr K(c;z,w)={}&\mathcal E(M_c(z)M_c(w))
-\mathcal E(cM_c(z))-\mathcal E(cM_c(w))+\mathcal E(c^2),\\
\mathscr L(c;z)={}&-\log(1+cz)+\mathcal E(cM_c(z))-\mathcal E(c^2).
\end{aligned}
\tag{7}
$$

Their coefficients are exactly the complete transported coefficients $K_{kl}(c)$ and $L_k(c)$ of the global center action. Define

$$
M_E=F_0[-\log(1-\sqrt s)],\qquad
M_L=-\log(1-c_0R)+2M_E.
$$

The kernels in (7) have bounds $4M_E$ and $M_L$ on the fixed bidisks. At $c=0$, $K_{kl}(0)=f_k\delta_{kl}/k$. Also $\partial_c\mathscr L(0;z)=(g_*-1)z$, so every $L_k$ with $k\ge2$ vanishes to order at least two in $c$. Cauchy's estimates in $c,z,w$ therefore give, for $|c|\le c_0/2$,

$$
\boxed{
\left|K_{kl}(c)-\frac{f_k}{k}\delta_{kl}\right|
\le C_K|c|R^{-k-l},\qquad
|L_k(c)|\le C_L|c|^2R^{-k}\quad(k\ge2),
}
\tag{8}
$$

with the explicit choices

$$
C_K=\frac{8M_E}{c_0},\qquad C_L=\frac{2M_L}{c_0^2}.
$$

The bounds include every physical mode. They do not truncate the bath or take a Gaussian expectation.

## Pointwise domination of the perturbation

On the constraint $P_1=0$, write the exact transformed shape exponent as $\mathcal H+D_N(c;U)$, where

$$
D_N(c;U)=N\sum_{k\ge2}L_k(c)(P_k+P_{-k})
+\sum_{k,l\ge2}\left(K_{kl}(c)-\frac{f_k}{k}\delta_{kl}\right)P_kP_{-l}.
\tag{9}
$$

Introduce the positive quadratic statistic

$$
\mathcal A(U)=\sum_{k\ge2}\frac{R^{-k}}{k}|P_k(U)|^2,
\qquad E_R=\sum_{k\ge2}kR^{-k}<\infty.
$$

Cauchy--Schwarz gives $(\sum_{k\ge2}R^{-k}|P_k|)^2\le E_R\mathcal A$. Equations (8)--(9), together with $2\sqrt{\mathcal A}\le1+\mathcal A$, prove

$$
\boxed{
|D_N(c;U)|\le\epsilon_N(c)(1+\mathcal A(U)),\qquad
\epsilon_N(c)=C_KE_R|c|+C_L\sqrt{E_R}\,N|c|^2.
}
\tag{10}
$$

This is a pointwise statement on the actual constrained unitary shape space.

The known physical stable bath has

$$
b_0:=\sup_{k\ge2}(\operatorname{Re}f_k)_+<1.
$$

Choose once and for all

$$
\varepsilon=\frac{1-b_0}{4}>0,\qquad
\beta_k=(\operatorname{Re}f_k)_++\varepsilon R^{-k}.
\tag{11}
$$

This positive bath has geometric coefficient decay and a fixed stability gap. Equation (28) of [the density theorem](one-nome-stable-bath-local-density-49.md), applied to this inflation, gives a constant $M_\beta<\infty$ and a rank threshold, independent of $c$, such that

$$
0\le d_{N,\beta}(0)\le M_\beta.
\tag{12}
$$

For example, after enlarging the threshold, one may take $M_\beta=2\pi^{-1}\prod_{k\ge2}(1-\beta_k)^{-1}$. This positive density is used only as a majorant.

## Actual coarea perturbation bound

Define the normalized constrained bath integral

$$
J_N(c)=\frac1{N^2}\int e^{\mathcal H(U)+D_N(c;U)}\,d\sigma_N(U).
\tag{13}
$$

Assume $|c|\le c_0/2$ and $\epsilon_N(c)\le\varepsilon/2$. Since $0\le1-|P_2|^2/N^2\le1$, the exact coarea factor can be retained while bounding the difference:

$$
\begin{aligned}
|J_N(c)-J_N(0)|
&\le\int\delta^{(2)}(P_1)e^{\operatorname{Re}\mathcal H}
|e^{D_N}-1|\,d\mu_N\\
&\le C_\delta\,\epsilon_N(c),
\end{aligned}
\tag{14}
$$

where a valid uniform constant is

$$
C_\delta=e^{\varepsilon/2}
\left(1+\frac2{e\varepsilon}\right)M_\beta.
$$

Indeed, (10) and $|e^z-1|\le|z|e^{|z|}$ give a factor $(1+\mathcal A)e^{\varepsilon\mathcal A/2}$. The elementary inequality

$$
(1+\mathcal A)e^{\varepsilon\mathcal A/2}
\le\left(1+\frac2{e\varepsilon}\right)e^{\varepsilon\mathcal A}
$$

then reduces the integral to (12).

The coarea correction at $c=0$ is also uniformly controlled. Since $|P_2|^2\le2R^2\mathcal A$,

$$
\left|J_N(0)-d_{N,f}(0)\right|
\le\frac{C_2}{N^2},\qquad
C_2=\frac{2R^2M_\beta}{e\varepsilon}.
\tag{15}
$$

Here one uses $\mathcal A e^{-\varepsilon\mathcal A}\le1/(e\varepsilon)$ inside the same positive density. Combining (4), (14), and (15) proves the actual signed estimate

$$
\boxed{
\left|J_N(c)-\frac{B_\infty}{\pi}\right|
\le C_\delta\epsilon_N(c)+\frac{C_2}{N^2}
+C_fe^{-\kappa_fN}.
}
\tag{16}
$$

The rank threshold is the maximum of those in the two scalar density applications, together with the explicit conditions preceding (14). No limiting Gaussian measure has been substituted for $\sigma_N$.

## Uniform logarithmic origin scale

For any fixed $C>0$ and any phase $\varphi$, set

$$
c=e^{i\varphi}\frac vN,\qquad 0\le v\le C\sqrt{\log N}.
$$

For all sufficiently large $N$, uniformly in this range,

$$
\epsilon_N(c)\le
\frac{C_KE_Rv+C_L\sqrt{E_R}\,v^2}{N}
=O\left(\frac{v+v^2}{N}\right).
\tag{17}
$$

The conditions $|c|\le c_0/2$ and $\epsilon_N(c)\le\varepsilon/2$ then hold. Equation (16) is consequently uniform over the logarithmic range, with error $O(\log N/N)=o(1)$ and the stronger pointwise dependence in (17).

To restore the scalar part of the actual normalized center insertion, use

$$
S(c)=\log(1-c^2)+\sum_{m\ge1}\frac{f_mc^{2m}}m
=(g_*-1)c^2+O(c^4).
\tag{18}
$$

The remainder is bounded on the same fixed disk; for example

$$
|S(c)-(g_*-1)c^2|
\le C_S|c|^4,\qquad
C_S=\frac{F_0s^2+1}{2(1-c_0^2)}.
$$

The complete normalized centered density is exactly

$$
\mathcal C_N(c)
=C_*(1-c^2)^{-2}e^{N^2S(c)}N^2J_N(c).
\tag{19}
$$

Because $B_\infty\ne0$ and $C_*B_\infty=1-g_*$, equations (16)--(19) give

$$
\boxed{
\mathcal C_N(e^{i\varphi}v/N)
=\frac{N^2(1-g_*)}{\pi}
e^{(g_*-1)e^{2i\varphi}v^2}
\left[1+O\left(
\frac{v+v^2}{N}+\frac{1+v^4}{N^2}+e^{-\kappa_fN}
\right)\right].
}
\tag{20}
$$

The constants are uniform for $0\le v\le C\sqrt{\log N}$ and for all phases. The comparison keeps the complex physical phase in both the prefactor and exponent.

On a ray with $\gamma=\operatorname{Re}[(1-g_*)e^{2i\varphi}]>0$, the errors in (20) have integrable weights $v(1+v+v^2+v^4)e^{-\gamma v^2}$. Thus they contribute $O(N^{-1})$ after the normalized origin-center integration. The [actual origin-core calculation](one-nome-actual-center-origin-core-49.md) uses this pointwise bound together with the established outer part of the origin interval. No conclusion about the uncontrolled compact middle-center region follows from the local estimate alone.
