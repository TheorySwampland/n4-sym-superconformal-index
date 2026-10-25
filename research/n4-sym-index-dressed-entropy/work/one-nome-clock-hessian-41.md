# Full clock Hessian and its quadratic determinant limit

Date: 2026-10-25. The complete physical pair weight has an exact clock saddle at every rank. At the diagnostic source $\theta=1.3$, its real logarithmic modulus has exactly two unstable directions for every $N\ge256$; all other relative directions are stable. At $\theta=2$, every relative direction is stable in the same rank range. The complex Hessian is nondegenerate in both cases.

After division by the Haar clock determinant, the holomorphic quadratic factor converges to the nonzero product $\mathcal C^{-1}\prod_{m\ge1}(1-f_m)^{-1}$, including at $\theta=1.3$. An explicit $O(N^{-1})$ bound proves this determinant limit. It is a local quadratic calculation, not a full-index asymptotic or a determination of thimble incidence. In particular, a stable product can persist as a local analytic factor after the real clock has become unstable.

The entry was reread in full. The derivation and finite Arb certificate below are author calculations awaiting separate review. No rank extrapolation is used in the mode count.

## Physical source and exact saddle

Use the same physical source and Cartan factor as [the complete signed spectator contraction](one-nome-spectral-period-40.md):

$$
p=\exp\!\left(-\frac\theta{17}-\frac{5\pi i}{102}\right),
\qquad q=p^{50},\qquad \xi=ie^{-\theta},\qquad \xi^3=pq,
$$
$$
f_m=1-\frac{(1-\xi^m)^3}{(1-p^m)(1-q^m)},
\qquad
\mathcal C=\exp\sum_{m\ge1}\frac{f_m}{m}.
\tag{1}
$$

For a real nonintegral difference $z$, the actual pair weight is

$$
W(z)=4\sin^2(\pi z)
\exp\!\left[\sum_{m\ge1}\frac{f_m}{m}
\left(e^{2\pi imz}+e^{-2\pi imz}\right)\right].
\tag{2}
$$

Its logarithmic derivative is unambiguous even if a local logarithm is chosen. Let

$$
L_N(u)=\sum_{i<j}\log W(u_i-u_j),
\qquad u_j^{\mathrm{cl}}=\frac jN,
\quad j=0,\ldots,N-1.
\tag{3}
$$

At (3), the force on each point is the sum of the odd, period-one function $(\log W)'$ over a complete set of nonzero clock differences. Pairing $r$ with $N-r$ makes this sum zero. The clock is therefore an exact complex stationary point for every $N$. No gamma pole or pair zero occurs at its nonzero real differences. This remains true when $3\mid N$; constant reduced Bethe fibers do not make this original configuration singular.

The translation mode is removed by working on $\sum_j\delta u_j=0$. The remaining Fourier vectors have components $e^{2\pi ikj/N}$, $1\le k\le N-1$.

## Exact Fourier diagonalization

Write $\lambda_{N,k}$ for the complex Hessian eigenvalue of $L_N$ on the $k$th Fourier mode. Direct differentiation of (2) gives

$$
\boxed{\lambda_{N,k}=-4\pi^2 a_{N,k},}
$$
$$
\boxed{
a_{N,k}=k(N-k)
+N\sum_{m\ge1}mf_m
\left(2\mathbf1_{N\mid m}
-\mathbf1_{m\equiv k\pmod N}
-\mathbf1_{m\equiv-k\pmod N}\right).
}
\tag{4}
$$

The Haar part uses the finite identity

$$
\sum_{r=1}^{N-1}\frac{1-\cos(2\pi kr/N)}{\sin^2(\pi r/N)}
=2k(N-k).
\tag{5}
$$

For completeness, $\sin^2(kx)/\sin^2x$ is the squared modulus of a length-$k$ geometric sum. Summing it over all $N$th roots gives $Nk$ by orthogonality; subtracting its value $k^2$ at the identity gives $k(N-k)$. This proves (5). The source part of (4) follows by applying the same root-of-unity orthogonality to $\cos(2\pi mr/N)(1-\cos(2\pi kr/N))$.

One has $a_{N,N-k}=a_{N,k}$. On real coordinates, $k$ and $N-k$ give the sine and cosine directions with the same eigenvalue of $\operatorname{Re}\operatorname{Hess}L_N$. In particular, the signs of $\operatorname{Re}a_{N,k}$ count the stability of the real clock: positive means a local maximum direction of $\operatorname{Re}L_N$.

## Uniform tail bound

Set $P=|p|=e^{-\theta/17}$. Using $\xi^3=pq$, the numerator of $f_m$ is $3\xi^m-3\xi^{2m}-p^m-q^m+2p^mq^m$. For every $m\ge d\ge1$,

$$
|f_m|\le C_dP^m,
\qquad
C_d=
\frac{1+3P^{16d}+3P^{33d}+P^{49d}+2P^{50d}}
{(1-P^d)(1-P^{50d})}.
\tag{6}
$$

Thus the following are explicit upper bounds:

$$
\sum_{m\ge d}|f_m|\le U_d:=\frac{C_dP^d}{1-P},
$$
$$
\sum_{m\ge d}m|f_m|\le T_d:=C_dP^d
\left(\frac d{1-P}+\frac P{(1-P)^2}\right).
\tag{7}
$$

For $1\le k\le N/2$, isolate the first term $-kf_k$ in $a_{N,k}/N$. All remaining source indices are at least $d=\lceil N/2\rceil$, and their integer coefficients have modulus at most two. Consequently

$$
\frac{a_{N,k}}N=k\left(1-\frac kN-f_k\right)+R_{N,k},
\qquad |R_{N,k}|\le2T_d.
\tag{8}
$$

At the even-rank midpoint $k=N/2$, one copy of the doubled term is retained in $R_{N,k}$; (8) still holds.

## Rank-uniform mode count

The [256-bit Arb calculation](one-nome-clock-hessian-41.py), with [saved output](one-nome-clock-hessian-41.json), proves

| Source | Finite low-mode inequality | Uniform remaining-mode inequality | $2T_{128}$ |
|---|---|---|---|
| $\theta=1.3$ | $\operatorname{Re}f_1>2.88$, $\operatorname{Im}f_1>6.48$ | $\operatorname{Re}f_m<0.21$ for every $m\ge2$ | $<0.215$ |
| $\theta=2$ | — | $\operatorname{Re}f_m<0.12$ for every $m\ge1$ | $<0.001$ |

Only modes through $32$ are needed for the real-part inequalities; (6) with $d=33$ covers every later mode. The tail bounds decrease with $d$, so these inequalities and (8) apply simultaneously to all $N\ge256$.

At $\theta=1.3$, they imply

$$
\operatorname{Re}\frac{a_{N,1}}N
<1-2.88+0.215=-1.665,
$$
$$
\operatorname{Re}\frac{a_{N,k}}N
>0.29k-0.215\ge0.365,
\qquad 2\le k\le N/2.
\tag{9}
$$

At $\theta=2$, they imply

$$
\operatorname{Re}\frac{a_{N,k}}N
>0.38k-0.001\ge0.379,
\qquad1\le k\le N/2.
\tag{10}
$$

Therefore, on the $N-1$ real relative coordinates,

$$
\boxed{
\begin{array}{c|cc}
&\text{unstable directions}&\text{stable directions}\\\hline
\theta=1.3&2&N-3\\
\theta=2&0&N-1
\end{array}
\qquad (N\ge256).
}
\tag{11}
$$

Every complex eigenvalue is nonzero. Moreover, at $\theta=1.3$, $\operatorname{Im}(a_{N,1}/N)<-6.265$. Under the straight source homotopy $f_m\mapsto t f_m$, $0<t\le1$, this mode remains in the lower half-plane while the other modes have positive real part. This specifies a continuous Gaussian determinant branch from Haar, without crossing a complex Hessian zero. A change in real stability does not force such a zero.

## Quadratic determinant limit

Define the Hessian ratio

$$
r_{N,k}=\frac{a_{N,k}}{k(N-k)}.
\tag{12}
$$

The source action at the clock, together with the physical factor $\mathcal C^{N-1}$, is exactly

$$
\exp\!\left[N\sum_{\ell\ge1}\frac{f_{N\ell}}\ell
-\sum_{m\ge1}\frac{f_m}m\right].
\tag{13}
$$

Indeed, the source pair action is $\sum_m f_m(|P_m(u)|^2-N)/m$ and the clock satisfies $P_m(u^{\mathrm{cl}})=N\mathbf1_{N\mid m}$.

The resulting quadratic factor relative to the Haar clock Gaussian is

$$
G_N=
\exp\!\left[N\sum_{\ell\ge1}\frac{f_{N\ell}}\ell
-\sum_{m\ge1}\frac{f_m}m\right]
\prod_{k=1}^{\lfloor(N-1)/2\rfloor}r_{N,k}^{-1}
\begin{cases}
r_{N,N/2}^{-1/2},&N\text{ even},\\
1,&N\text{ odd}.
\end{cases}
\tag{14}
$$

All logarithms and the possible square root are continued from Haar as above. The $N!$ index normalization cancels in this comparison. Equation (14) defines a local holomorphic quadratic factor; it does not insert an unproved intersection number or nonlinear saddle normalization.

Let

$$
I_{\mathrm{quad}}=\mathcal C^{-1}\prod_{m\ge1}(1-f_m)^{-1}.
\tag{15}
$$

The source decays exponentially, and each factor is nonzero by the mode bounds. The product therefore converges to a nonzero number. To quantify its relation to (14), put $\alpha=0.21$ or $0.12$ at the two sources, $a=1-\alpha$, and

$$
A_1=\sum_{m\ge1}m|f_m|.
$$

At $\theta=1.3$, (15)'s first denominator has modulus greater than $6.48$; every other denominator has real part greater than $a=0.79$. At $\theta=2$, every denominator has real part greater than $a=0.88$. Hence $|1-f_m|\ge a$ in both cases.

Equation (8) yields

$$
\delta_{N,k}:=r_{N,k}-(1-f_k),
\qquad
|\delta_{N,k}|\le\frac{2k|f_k|}N+\frac{4T_d}k,
\quad d=\lceil N/2\rceil.
\tag{16}
$$

The same Arb calculation proves $A_1<179$ and $\sup_m m|f_m|<8$ at $\theta=1.3$, and $A_1<84$, $\sup_m m|f_m|<6$ at $\theta=2$. These bounds and (7) give $\max_k|\delta_{N,k}|<a/2$ for every $N\ge512$. Along the compatible logarithm branches,

$$
|\log r_{N,k}-\log(1-f_k)|
\le\frac{2|\delta_{N,k}|}a.
\tag{17}
$$

Summing (17), using $H_{\lfloor N/2\rfloor}\le1+\log(N/2)$, and including the missing product tail gives

$$
\boxed{
\left|\log\frac{G_N}{I_{\mathrm{quad}}}\right|
\le
\frac{4A_1}{aN}
+\frac{8T_d}{a}\left(1+\log\frac N2\right)
+2U_d
+\frac{NC_NP^N}{1-P^N},
\quad N\ge512.
}
\tag{18}
$$

The midpoint half-weight at even rank is covered by the same $2U_d$ tail term. The final term bounds the clock action in (13). Thus

$$
\boxed{G_N=I_{\mathrm{quad}}\bigl(1+O_\theta(N^{-1})\bigr).}
\tag{19}
$$

This convergence holds for all integer ranks, including multiples of three.

## Finite enclosure and interpretation

The code retains the exact complex nome phase, evaluates $4096$ source modes at 256-bit precision, and encloses every omitted sum using (6)--(7). It gives

$$
I_{\mathrm{quad}}(1.3)
=0.0044798358581631195170
-0.0046292294343610734197\,i+O(10^{-22}),
$$
$$
I_{\mathrm{quad}}(2)
=0.0938302981639379023083
-0.1196777026106258027982\,i+O(10^{-22}).
\tag{20}
$$

Representative determinant ratios are

| $\theta$ | $N$ | $G_N/I_{\mathrm{quad}}$ |
|---|---:|---|
| $1.3$ | $512$ | $1.0406992422+0.0542558341i$ |
| $1.3$ | $1024$ | $1.0201339043+0.0266593425i$ |
| $1.3$ | $2048$ | $1.0100148948+0.0132140479i$ |
| $2$ | $512$ | $1.0134231216+0.0512507054i$ |
| $2$ | $1024$ | $1.0067740514+0.0253540215i$ |
| $2$ | $2048$ | $1.0034028165+0.0126100882i$ |

The new result identifies the precise local obstruction that a real-clock localization argument must handle at $\theta=1.3$: a two-dimensional first Fourier sector. The other $N-3$ relative directions have a uniform positive stiffness after division by $N$. The [growing-rank block-clock family](one-nome-clock-block-dyson-bound-41.md), when its block size is $K>1$, retains only modes divisible by $K$ at this saddle, so it excludes both unstable directions. Stability or cancellation bounds on that family alone cannot supply the missing full-dimensional contour statement.

Equation (19) also explains why obtaining the stable infinite product from a quadratic calculation cannot, by itself, establish the physical pressure. At $\theta=1.3$, that same nonzero product coexists with the two real unstable directions. A full result still needs the physical contour's incidence with the complex saddle and control of nonlinear fluctuations and competing saddles. None of these global assertions is inferred from the Hessian or from the determinant limit.
