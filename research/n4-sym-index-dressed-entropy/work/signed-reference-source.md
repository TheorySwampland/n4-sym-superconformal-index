# Signed scalar reference with a retained source

Two source estimates below keep the original rank and integrate against the signed two-scalar reference. The first handles an arbitrary complex first-mode coupling. The second handles all modes on an explicit source domain, with scalar singularities costing only a factor exponential in the rank. The physical diagonal belongs to that domain, as proved below, but the resulting source cost does not preserve the sharp physical pressure. The broad analytic-source estimate is treated separately in `double-scalar-functional.md`.

These derivations await independent review. No new total-variation estimate for the two-scalar measure is used.

## Convention

For $|x|,|y|<1$, put

$$
P_m(U)=p_m(U)p_{-m}(U),\qquad
M_m=(1-x^m)(1-y^m),\qquad
a_m=1-M_m=x^m+y^m-(xy)^m,
$$

$$
\mathcal L_N^{x,y}(F)
=\int_{U(N)}F(U)
\exp\left(\sum_{m\ge1}\frac{a_m}{m}P_m(U)\right)dU.
\tag{1}
$$

Haar measure is normalized to one. Write $\phi_k(t)=(t;t)_k$, $\phi_0=1$, and

$$
Z_N(x,y)=\mathcal L_N^{x,y}(1)
=\sum_{k=0}^N\frac{y^k}{\phi_k(y)\phi_{N-k}(x)}.
\tag{2}
$$

The exact identity (2) is symmetric in $x,y$, although this expression is not manifestly symmetric. Its generating function is

$$
G(\xi;x,y)=\sum_{N\ge0}\xi^N Z_N(x,y)
=\frac1{(\xi;x)_\infty(\xi y;y)_\infty}.
\tag{3}
$$

The functional in (1) is not divided by $Z_N(x,y)$; no nonvanishing hypothesis on that complex vacuum value is needed.

## First-mode estimate

For every $\gamma\in\mathbb C$ and $N\ge1$,

$$
\boxed{
\left|\mathcal L_N^{x,y}(e^{\gamma P_1})\right|
\le Z_N(|x|,|y|)
e^{N^2|\gamma|}.
}
\tag{4}
$$

The scalar factor can be bounded by

$$
Z_N(|x|,|y|)
\le\frac1{\phi_N(|x|)\phi_N(|y|)},
\qquad
Z_N(|x|,|y|)\le(N+1)\delta^{-N},
\quad \delta=\min(1-|x|,1-|y|).
\tag{5}
$$

This bound applies at arbitrary first-mode strength and has no scalar-gap loss per source mark. Its dependence on $|\gamma|$ does not preserve the phase of the physical action. We first give an independent weighted-operator argument with a weaker source constant, then use coefficient positivity to obtain (4).

### Exact Hall–Littlewood diagonal

For a dominant integer signature $\lambda\in\mathbb Z^N$, let $m_r(\lambda)$ count its entries equal to $r$, including $r=0$ and negative $r$. Set

$$
v_\lambda(x)=\frac{\prod_{r\in\mathbb Z}\phi_{m_r(\lambda)}(x)}{(1-x)^N},
\qquad
W_x(U)=\prod_{i\ne j}\frac{1-u_i/u_j}{1-xu_i/u_j}.
$$

The finite Hall–Littlewood Laurent polynomials obey

$$
\frac1{N!}\operatorname{CT}
\left[W_x(U)P_\lambda(U;x)P_\mu(U^{-1};x)\right]
=\frac{\delta_{\lambda\mu}}{v_\lambda(x)}.
\tag{6}
$$

For nonnegative signatures, this is [Venkateswaran, Theorem 3.1](https://arxiv.org/pdf/1011.4734#page=5). Multiplying both signatures by a common determinant power proves the Laurent version. The same paper's equation (2.2) gives the Hall–Littlewood Cauchy identity used next.

For a partition $\lambda$ of length at most $N$, put $b_\lambda(x)=\prod_{r\ge1}\phi_{m_r(\lambda)}(x)$. Factoring (1) into the one-scalar measure and the Cauchy kernel gives

$$
\begin{aligned}
\mathcal L_N^{x,y}(F)
&=\frac1{(1-x)^N N!}\operatorname{CT}
\left[
W_x(U)F(U)
\prod_{i,j}\frac{1-xyu_i/u_j}{1-yu_i/u_j}
\right]\\
&=\sum_{\ell(\lambda)\le N}
\frac{y^{|\lambda|}}{\phi_{N-\ell(\lambda)}(x)}
[P_\lambda]\bigl(FP_\lambda\bigr).
\end{aligned}
\tag{7}
$$

The bracket in the last line denotes the diagonal coefficient of multiplication by $F$ in the full Laurent basis. Indeed, Cauchy's coefficient is $y^{|\lambda|}b_\lambda(x)$, while $(1-x)^Nv_\lambda=b_\lambda\phi_{N-\ell(\lambda)}$. This retains the zero-part factor exactly.

### Weighted Pieri operator

Equip the vector space of Laurent signatures with the artificial Hilbert basis

$$
e_\lambda=\sqrt{|v_\lambda(x)|}\,P_\lambda.
$$

This is a coefficient norm; it is not an assertion that the complex contour pairing is positive. Let $T_+$ and $T_-$ represent multiplication by $p_1$ and $p_{-1}$ in this basis.

The one-box Hall–Littlewood Pieri rule moves a part from $r$ to $r+1$. If $a=m_r(\lambda)\ge1$ and $b=m_{r+1}(\lambda)$ before the move, its unweighted coefficient is $[b+1]_x=(1-x^{b+1})/(1-x)$. This is the one-box specialization of the classical Pieri rule, also recorded in [Konvalinka and Lauve, Theorem 1](https://users.fmf.uni-lj.si/konvalinka/skewrules.pdf). After weighting, the squared modulus of the coefficient is

$$
\left|[b+1]_x\right|^2
\left|\frac{v_\lambda(x)}{v_\mu(x)}\right|
=\left|[a]_x[b+1]_x\right|
\le\frac4{|1-x|^2}.
\tag{8}
$$

Each row and column has at most $N$ such edges. The Schur test therefore gives

$$
\|T_+\|\le\frac{2N}{|1-x|}.
$$

Inversion sends $\lambda$ to $(-\lambda_N,\ldots,-\lambda_1)$ and preserves $|v_\lambda|$. It is unitary in this coefficient norm and conjugates $T_+$ to $T_-$. Hence

$$
\|T_-\|\le\frac{2N}{|1-x|},\qquad
\|e^{\gamma T_+T_-}\|
\le\exp\left(\frac{4N^2|\gamma|}{|1-x|^2}\right).
\tag{9}
$$

Diagonal coefficients are unchanged by diagonal rescaling of a basis. Apply (9) in (7), and use

$$
\sum_{\ell(\lambda)\le N}
\frac{|y|^{|\lambda|}}{|\phi_{N-\ell(\lambda)}(x)|}
\le\sum_{k=0}^N
\frac{|y|^k}{\phi_k(|y|)\phi_{N-k}(|x|)}
=Z_N(|x|,|y|).
$$

This proves the weighted variant

$$
\left|\mathcal L_N^{x,y}(e^{\gamma P_1})\right|
\le Z_N(|x|,|y|)
\exp\left(\frac{4N^2|\gamma|}{|1-x|^2}\right),
$$

first for source polynomials and then for the exponential. Interchanging $x,y$ is allowed. The exponential converges in the bounded-operator norm in (9) and uniformly on the original compact gauge torus; these limits give the same diagonal in (7). No bound on a change-of-basis condition number is used.

### First-mode coefficient positivity

In the unweighted Laurent basis, every Pieri coefficient of both $p_1$ and $p_{-1}$ is a polynomial $[b+1]_x$ with nonnegative integer coefficients. Thus every diagonal coefficient of multiplication by $P_1^k=(p_1p_{-1})^k$ has nonnegative polynomial coefficients in $x$. In (7), the additional factors $1/\phi_{N-\ell(\lambda)}(x)$ have nonnegative Taylor coefficients, as do the explicit powers of $y$. Consequently $\mathcal L_N^{x,y}(P_1^k)$ has nonnegative Taylor coefficients in $x,y$.

Let $r=|x|$ and $s=|y|$. Exact coefficient regrouping gives

$$
\left|\mathcal L_N^{x,y}(P_1^k)\right|
\le\mathcal L_N^{r,s}(P_1^k)
\le N^{2k}Z_N(r,s).
$$

The second inequality uses the positive real reference density and $0\le P_1(U)\le N^2$. Summing the exponential series proves (4). All expansions converge at strict scalar radii, and the exponential is uniform on the original torus.

Finally, each summand in (2) is at most $\delta^{-N}$, because $\phi_k(s)\ge(1-s)^k$ and $\phi_{N-k}(r)\ge(1-r)^{N-k}$. This proves the second bound in (5). The first follows by bounding $1/\phi_{N-\ell}(r)$ by $1/\phi_N(r)$ in the partition sum and using $\sum_{\ell(\lambda)\le N}s^{|\lambda|}=1/\phi_N(s)$.

## Fixed-rank Ward coefficient

Use the ordinary positive Hall norm on the auxiliary symmetric-function space, with $\|p_\nu\|^2=z_\nu$. Set

$$
\delta_x=1-|x|,\qquad \delta_y=1-|y|,
\qquad c_0=\frac{5\pi}{\sqrt6}.
$$

The normal vertex and its reference average are

$$
V_N(U)=
\exp\left(-\sum_{m\ge1}\frac{p_m(U)}m p_m\right)
\exp\left(\sum_{m\ge1}M_mp_{-m}(U)\partial_{p_m}\right),
\qquad A_N=\mathcal L_N^{x,y}(V_N).
\tag{10}
$$

Then, on homogeneous auxiliary degree $d$,

$$
\boxed{
\left\|A_N\big|_{\Lambda_d}\right\|_{\mathrm{Hall}}
\le 2\left(\frac{12}{\delta_x\delta_y}\right)^N
e^{c_0N\sqrt d}.
}
\tag{11}
$$

The relevant degree dependence is $e^{c_0N\sqrt d}$ at fixed $N$. This statement is not a bound on the grand-rank operator at a degree-independent grand-fugacity radius.

### Small-circle inversion

The exact identity in [ward-gaussian.md](ward-gaussian.md) is

$$
\sum_{N\ge0}\xi^N A_N=G(\xi;x,y)R_\xi,
\qquad
R_\xi\widetilde H_\lambda
=\prod_{(i,j)\in\lambda}
\frac{1-\xi x^{j-1}y^{i-1}}{1-\xi x^jy^i}
\widetilde H_\lambda.
\tag{12}
$$

For the row alphabet $Y_\lambda=\sum_{i\ge1}x^{\lambda_i}y^{i-1}$, define

$$
E(z)\widetilde H_\lambda
=\prod_{i\ge1}(1-zx^{\lambda_i}y^{i-1})\widetilde H_\lambda,
\qquad E_0(z)=(z;y)_\infty.
$$

The first coefficient theorem in [ward-elementary-norm.md](ward-elementary-norm.md) yields

$$
\|[z^k]E(z)\|_{\Lambda_d}
\le\frac{|y|^{k(k-1)/2}}{\phi_k(|y|)}e^{c_0k\sqrt d}
\le\frac1{k!}
\left(\frac{e^{c_0\sqrt d}}{\delta_y}\right)^k.
\tag{13}
$$

For the second inequality, $1-r^j\ge j r^{j-1}(1-r)$ cancels the numerator when $0<r<1$; the endpoint $r=0$ follows by continuity. Write $L=e^{c_0\sqrt d}/\delta_y$. Thus

$$
\|E(z)-I\|\le e^{|z|L}-1,\qquad
\|E(z)\|\le e^{|z|L}.
$$

If $t=|z|L\le1/12$, its Neumann inverse on the finite-dimensional space $\Lambda_d$ satisfies

$$
\|E(z)^{-1}\|\le(2-e^t)^{-1}\le e^{2t}.
\tag{14}
$$

The exact rowwise product is

$$
R_\xi=
\prod_{k\ge0}
\left[
E(\xi x^{k+1}y)E(\xi x^k)^{-1}
\frac{E_0(\xi x^k)}{E_0(\xi x^{k+1}y)}
\right].
\tag{15}
$$

It follows first from the eigenvalues at generic parameters and then from polynomial regularity. On the circle below, the product also converges in operator norm, directly from (13)–(14). For $|z|\le1/12$ the scalar bounds are $|E_0(z)|\le e^{|z|/\delta_y}$ and $|E_0(z)^{-1}|\le e^{2|z|/\delta_y}$. Summing the geometric series in $k$ gives

$$
\|R_\xi\|\le\exp\left(\frac{6|\xi|L}{\delta_x}\right).
$$

Choose the degree-dependent radius

$$
\rho_d=\frac{\delta_x\delta_y}{12}e^{-c_0\sqrt d}.
\tag{16}
$$

On $|\xi|=\rho_d$, every inverse in (15) is justified and $\|R_\xi\|\le e^{1/2}$. The vacuum factor satisfies

$$
|G(\xi;x,y)|
\le\exp\left[
\frac{|\xi|}{1-|\xi|}
\frac{1-|xy|}{\delta_x\delta_y}
\right]\le e^{1/11}.
$$

Cauchy extraction of the exact coefficient $A_N$, together with $e^{1/2+1/11}<2$, proves (11). The inversion uses proximity to the identity, not a spectral-projector estimate for a nonnormal operator.

## Restricted all-mode source

Let

$$
R_N(U)=\sum_{m\ge1}\frac{M_mh_m}{m}P_m(U),
\qquad
c_m=-\frac{h_m}{1-h_m}.
$$

Suppose that for some $\eta>0$,

$$
B_m=e^{\eta m}|c_m|<1\quad\text{for all }m,
\qquad \sum_{m\ge1}B_m<\infty.
\tag{17}
$$

Then the original equal-circle integral obeys

$$
\boxed{
\left|\mathcal L_N^{x,y}(e^{R_N})\right|
\le
2\left(\frac{12}{\delta_x\delta_y}\right)^N
\exp\left(\frac{25\pi^2N^2}{24\eta}\right)
\prod_{m\ge1}\frac{|1-c_m|}{1-B_m}.
}
\tag{18}
$$

The sign in $c_m$ is material. To check the normalization, the diagonal of the one-mode normal vertex is a Laguerre polynomial:

$$
[p_m^k]V_N(U)p_m^k
=L_k\left(\frac{M_mP_m(U)}m\right),
\qquad
\sum_{k\ge0}c^kL_k(z)
=\frac1{1-c}\exp\left(-\frac{cz}{1-c}\right).
$$

Since $-c_m/(1-c_m)=h_m$, one obtains the exact identity

$$
\mathcal L_N^{x,y}(e^{R_N})
=\prod_{m\ge1}(1-c_m)\,
\operatorname{Tr}_{\Lambda}(\Psi_c A_N),
\qquad \Psi_c p_m=c_mp_m.
\tag{19}
$$

For an auxiliary power partition $\nu=(1^{k_1}2^{k_2}\cdots)$, let $d=\sum_mmk_m$. Apply (11) to its normalized Hall diagonal, then use

$$
c_0N\sqrt d\le\eta d+\frac{c_0^2N^2}{4\eta}.
$$

The trace is bounded by the resulting scalar exponential times

$$
\sum_{(k_m)}\prod_m B_m^{k_m}
=\prod_m(1-B_m)^{-1},
$$

which proves (18). Condition (17) also gives uniform convergence of the Laguerre generating series on the gauge torus at fixed $N$; hence (19) equals the actual integral, not only a formal source expansion. For example, the elementary absolute Laguerre bound gives a convergent majorant involving $\sum_m|c_m|/(m(1-|c_m|))$, since $|M_mP_m|\le4N^2$.

## Scope

The scalar singular loss in (18) is $N\log(1/(\delta_x\delta_y))+O(N)$. Its source loss is $25\pi^2N^2/(24\eta)$, in addition to the explicit source product. If $\eta$ is of order $\beta^2$, that loss already has the leading Cardy scale.

At zero reserve, $|c_m|<1$ is equivalent to $\operatorname{Re}h_m<1/2$. If $h_m$ decays geometrically and this strict inequality holds for every mode, a positive reserve $\eta$ can be chosen. This is a substantive domain restriction. In particular, no conclusion for a physical source violating (17) follows from analytic continuation alone.

The first-mode theorem has no small-coupling restriction, but its absolute-coupling cost likewise need not preserve the formal pressure or a chemical-phase gap. Both results control a signed functional with a source retained. Neither supplies the localized or diffuse-insertion estimate needed for the remaining actual-index comparison.

## Physical diagonal Cayley domain

The restriction (17) does not exclude the exact diagonal physical source. In the notation of [double-scalar-geometry.md](double-scalar-geometry.md), let

$$
1<v<3,\qquad
\beta=\frac{\pi(3-v)}{\sqrt v(v+1)},\qquad
d=\frac{v-1}{2v},\qquad
w=\frac{(3-v)(-1+i\sqrt v)}{2v(v+1)},
$$

$$
p=q=e^{2\pi i w},\qquad x=y=e^{2\pi i d},\qquad
z=\frac{p^2}{x^2}.
\tag{20}
$$

Here the two scalar fugacities are on the unit circle; the statement concerns the source parameters, independently of the strict scalar radii required to define (1). The physical source and its Cayley transform are

$$
h_m=\frac{z^m-2p^m+p^{2m}}{(1-p^m)^2},\qquad
c_m=-\frac{h_m}{1-h_m}
=\frac{2p^m-p^{2m}-z^m}{1-z^m}.
\tag{21}
$$

For every $v\in(1,3)$ and every integer $m\ge1$,

$$
\boxed{|c_m|<1,\qquad \operatorname{Re}h_m<\frac12.}
\tag{22}
$$

The equivalence follows from $|h|<|1-h|$. The denominators in (21) are nonzero because $|p|=e^{-\beta}$ and $|z|=e^{-2\beta}$.

### Three-residue reduction

Set

$$
A=m\beta,\qquad C=\frac{2\pi m}{3},\qquad
a=\frac{v+1}{3\sqrt v},\qquad
b=\frac{v-2}{3\sqrt v}.
$$

The exact relations $2\pi d=2\pi/3-a\beta$ and $\arg p=-\beta/\sqrt v$ give

$$
f_m(A)=\cos(C-bA)-e^{-A}\cos(C-aA),
$$

$$
\boxed{
1-|c_m|^2
=\frac{4e^{-2A}\bigl(\sinh^2 A-f_m(A)^2\bigr)}{|1-z^m|^2}.
}
\tag{23}
$$

For example, put $r=p^m/x^m$, so $z^m=r^2$. Then $c_m=2x^m r(1-r\cos(2\pi md))/(1-r^2)$, and expansion of the squared moduli proves (23). Thus only the three values of $m\bmod3$ remain.

For $A>\log3$,

$$
|f_m(A)|\le1+e^{-A}<\sinh A.
$$

Suppose $0<A\le\log3$, and define

$$
F=\cos(bA)-e^{-A}\cos(aA),\qquad
G=e^{-A}\sin(aA)-\sin(bA).
$$

The ranges

$$
\frac23\le a\le\frac4{3\sqrt3},\qquad
-\frac13\le b\le\frac1{3\sqrt3},\qquad
|b|<a,\qquad a\log3<1
$$

imply $F\ge0$. They also give $G\ge0$: this is immediate when $b\le0$; when $b>0$, one has $b\le a/4$ and

$$
e^{-A}\sin(aA)\ge\frac{5aA}{18}>bA\ge\sin(bA).
$$

Here $\sin t\ge5t/6$ for $0\le t\le1$. The three residues are consequently

$$
f_0=F,\qquad f_1=-\frac F2-\frac{\sqrt3G}2,\qquad
f_2=-\frac F2+\frac{\sqrt3G}2,
\qquad |f_2|\le|f_1|.
\tag{24}
$$

For the first residue define

$$
Q(A)=\sinh A+f_1(A)
=\sinh A-\cos(\pi/3+bA)+e^{-A}\cos(\pi/3+aA).
$$

Direct differentiation yields

$$
\begin{aligned}
Q''(A)={}&\sinh A+b^2\cos(\pi/3+bA)\\
&+e^{-A}\left[(1-a^2)\cos(\pi/3+aA)+2a\sin(\pi/3+aA)\right]
\ge\frac{e^A}{2}\ge\frac12.
\end{aligned}
\tag{25}
$$

Indeed, $0<\pi/3+bA<\pi/2$ and $\pi/3\le\pi/3+aA\le2\pi/3$. The bracket is at least $-1/2+2\sqrt3/3>1/2$. Moreover,

$$
Q(0)=0,\qquad
Q'(0)=-\frac{\sqrt{3/v}-1}{2},\qquad
\frac{\beta}{\sqrt{3/v}-1}
=\frac{\pi(\sqrt3+\sqrt v)}{v+1}
\ge\frac{\pi\sqrt3}{2}.
$$

Since the physical modes satisfy $A=m\beta\ge\beta$, it follows that

$$
Q(A)\ge\kappa A^2,\qquad
\kappa=\frac14-\frac1{\pi\sqrt3}>0.
\tag{26}
$$

For the zeroth residue, using $a^2-b^2=(2v-1)/(3v)\le5/9$ gives

$$
F\le1-e^{-A}+\frac{e^{-A}(a^2-b^2)A^2}{2},
\qquad
\sinh A-F\ge\frac{2A^2}{9}>\kappa A^2.
$$

The bound on the cosine difference follows by integrating $\sin t\le t$ between $|b|A$ and $aA$. Equations (24)–(26) therefore prove

$$
|f_m(A)|\le\sinh A-\kappa A^2
\quad(\beta\le A\le\log3),
$$

which completes the all-mode proof of (22).

### Size of the analytic reserve

The same argument gives an explicit low-mode gap. In (23), use $|1-z^m|^2\le4$, $e^{-2A}\ge1/9$, and $\sinh A\ge A$. Then

$$
\boxed{
1-|c_m|\ge\frac{\kappa}{18}(m\beta)^3
\quad\text{if }m\beta\le\log3.
}
\tag{27}
$$

Define the maximal modewise exponential reserve by

$$
\eta_{\max}(\beta)=\inf_{m\ge1}\frac{-\log|c_m|}{m},
$$

with $-\log0=+\infty$. As $\beta\downarrow0$ along (20),

$$
\boxed{\eta_{\max}(\beta)=\Theta(\beta^3).}
\tag{28}
$$

For the lower bound, (27) controls $m\beta\le\log3$. On the compact interval $\log3\le m\beta\le2\log3$, continuity gives a uniform positive gap as $v\to3$. The endpoint is strict: equality in $|f|\le1+e^{-A}$ would require the two cosine arguments to differ by an odd multiple of $\pi$, whereas their difference at $A=\log3$ is $A/\sqrt v<\pi$. For $A\ge2\log3$, the direct estimate

$$
|c_m|\le\frac{2e^{-A}}{1-e^{-A}}\le e^{-A/2}
$$

controls the remaining tail. These three ranges give $\eta_{\max}\ge C\beta^3$ for sufficiently small $\beta$, with a fixed $C>0$.

For the upper bound, expansion of the first mode gives

$$
f_1(\beta)
=-\beta+\left(\frac79-\frac1{\pi\sqrt3}\right)\beta^2+O(\beta^3),
$$

$$
\boxed{
1-|c_1|
=\left(\frac{28}{27}-\frac4{3\pi\sqrt3}\right)\beta^3+O(\beta^4).
}
\tag{29}
$$

Here $3-v=(4\sqrt3/\pi)\beta+O(\beta^2)$ and $|1-z|^2\to3$. Equation (29) proves the matching upper bound in (28).

Choosing any sufficiently small fixed multiple $\eta=C_1\beta^3$ therefore satisfies (17). The tail is summable because $|c_m|=O(e^{-m\beta})$. This establishes source-domain admissibility, with a reserve that shrinks cubically rather than quadratically. Substitution into (18) produces an $O(N^2/\beta^3)$ source cost. It is larger than the $N^2/\beta^2$ Cardy scale and therefore does not preserve the exterior phase gap. The domain obstruction is absent on this physical diagonal; the quantitative cost remains the limitation of this Ward estimate.

At each fixed $\beta>0$, all-mode admissibility also persists under sufficiently small scalar radial regularizations and phase perturbations. The tail remains uniformly exponentially small, and continuity controls the finitely many remaining modes. This gives a local physical neighborhood; it does not assert a perturbation width independent of $\beta$.

### Nearby angular ratio

The all-mode strict inequality also persists in a neighborhood of the diagonal at high temperature. There exist $\beta_0,\varepsilon_0>0$ such that the exact canonical solution with angular decay rates

$$
b_p=\beta(1+\varepsilon),\qquad
b_q=\beta(1-\varepsilon),\qquad
0<\beta<\beta_0,\quad |\varepsilon|<\varepsilon_0
$$

satisfies $|c_m|<1$ for every $m\ge1$. This is an existence neighborhood, without explicit values of $\beta_0,\varepsilon_0$.

Here is the uniform expansion that controls the infinitely many modes. Put $A_0=1+\varepsilon$, $B_0=1-\varepsilon$, and write

$$
\sigma=\frac{\beta A_0}{2\pi}(-\alpha+i),\qquad
\tau=\frac{\beta B_0}{2\pi}(-\gamma+i),\qquad
\Delta_1=\Delta_2=d.
$$

The formal canonical stationarity equations on this face reduce to

$$
\begin{aligned}
0&=(1-2d)(1-\alpha^2-2\alpha\gamma)
 +\frac{\beta B_0}{\pi}\alpha(1+\gamma^2),\\
0&=(1-2d)(1-\gamma^2-2\alpha\gamma)
 +\frac{\beta A_0}{\pi}\gamma(1+\alpha^2),\\
0&=(1-3d)\frac{\alpha+\gamma}{(1+\alpha^2)(1+\gamma^2)}
 -\frac{\beta}{2\pi}
 \left(\frac{B_0}{1+\alpha^2}+\frac{A_0}{1+\gamma^2}\right).
\end{aligned}
\tag{30}
$$

At $\beta=0$, the solution is $(\alpha,\gamma,d)=(1/\sqrt3,1/\sqrt3,1/3)$. The Jacobian has upper block $-(3\sqrt3)^{-1}\left(\begin{smallmatrix}4&2\\2&4\end{smallmatrix}\right)$ and remaining diagonal entry $-9\sqrt3/8$, so it is invertible. The analytic canonical branch therefore obeys, uniformly near $\varepsilon=0$,

$$
\begin{aligned}
\alpha&=\frac1{\sqrt3}+\frac{4B_0-2A_0}{3\pi}\beta+O(\beta^2),\\
\gamma&=\frac1{\sqrt3}+\frac{4A_0-2B_0}{3\pi}\beta+O(\beta^2),\\
d&=\frac13-\frac{\sqrt3(A_0+B_0)}{9\pi}\beta+O(\beta^2).
\end{aligned}
$$

For $t=m\beta$, $j=m\bmod3$, and $\omega=e^{2\pi i/3}$, the exact mode fugacities are

$$
P=e^{-A_0t(1+i\alpha)},\qquad
Q=e^{-B_0t(1+i\gamma)},\qquad
Z=\omega^j e^{-(A_0+B_0)t+i t\chi},
$$

where

$$
\chi=-A_0\alpha-B_0\gamma-\frac{4\pi(d-1/3)}\beta
=\frac{A_0+B_0}{3\sqrt3}+O(\beta)
$$

extends analytically to $\beta=0$. The Cayley gap is $D_j=|1-Z|^2-|P+Q-PQ-Z|^2$. Its uniform Taylor expansion is

$$
\begin{aligned}
D_0&=\frac89A_0B_0(A_0+B_0)t^3+O(\beta t^3+t^4),\\
D_1&=A_0B_0(A_0+B_0)
\left(\frac{28}{9}t^3-\frac{4\sqrt3}{3\pi}\beta t^2\right)
+O(\beta^2t^2+\beta t^3+t^4),\\
D_2&=4A_0B_0t^2+O(\beta t^2+t^3).
\end{aligned}
\tag{31}
$$

These coefficients follow by substituting the displayed phase expansion into $D_j=2\operatorname{Re}((1-Z)\overline{(1-P)(1-Q)})-|(1-P)(1-Q)|^2$. For example, the cubic part of $(1-P)(1-Q)$ at $\beta=0$ is $-A_0B_0(A_0+B_0)(1+i/\sqrt3)^3t^3/2$; the additional $\beta t^2$ term in $D_1$ is determined by $\alpha'(0)+\gamma'(0)=2(A_0+B_0)/(3\pi)$.

The physical modes satisfy $t\ge\beta$. Since $28/9>4\sqrt3/(3\pi)$, (31) makes all three gaps positive for sufficiently small $t>0$, uniformly in a fixed neighborhood of $\varepsilon=0$. On a remaining compact interval of $t$, strict diagonal scaling positivity follows from (23)–(26) at $v=3$, and continuity supplies a common neighborhood in $(\beta,\varepsilon)$. Finally, the tail is positive whenever $\min(A_0,B_0)t>\log3$, because $|P|+|Q|+3|PQ|<1$ implies $|P+Q-PQ-Z|<|1-Z|$. This proves the stated nearby-ratio corollary. It does not improve the quantitative Ward cost in (18).
