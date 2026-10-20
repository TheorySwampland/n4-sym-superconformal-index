# Certified scalar value on the physical source ray

Date: 2026-10-20. A finite Taylor computation with Arb enclosures and an explicit bound on the entire omitted source tail gives certified nonzero scalar conditional values at the balanced fifth-root approach. The values at ranks 10, 15, and 20 approach the separately computed local complex critical-curve action and source moment. At rank 10, two source points also have certified complex zero-free neighborhoods. These results concern the complete scalar conditional integral at those finite ranks, rather than an isolated saddle contribution. They do not include the physical higher-mode Gaussian average or establish a large-rank asymptotic.

## Definition

Use the positive fifth-root convention of [finite-beta-conditional-gap.md](finite-beta-conditional-gap.md):

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\zeta=e^{2\pi i/5},\qquad
q_N=\zeta e^{-\beta/N^2},\qquad
p=e^{-\beta-i\pi/5},\qquad
b_N=p\zeta^2e^{\beta/(2N^2)}.
$$

The source is evaluated at the actual finite regulator,

$$
g_1(\delta)=(1-\zeta e^{-\delta})
\left[1-\frac{(1-p\zeta^2e^{\delta/2})^2}{(1-p)^2}\right],
\qquad w_0=N^2y\,g_1(\beta/N^2).
\tag{1}
$$

Write

$$
\mathcal H_N^0(w;q)=\int_{U(N)}
\exp\left[\sum_{m\ge1}\frac{q^m}{m}|P_m|^2+aP_1+bP_{-1}\right]dH_N,
\qquad ab=w,
$$

$$
F_N(w;q)=(q;q)_N\mathcal H_N^0(w;q).
\tag{2}
$$

The scalar exponential retains all scalar modes $q^m$. Only the additional physical regular modes with $m\ge2$ are absent. The normalized function satisfies $F_N(0;q)=1$.

## Exact finite recurrence

The general-$q$ identity established in [root-recurrence.md](root-recurrence.md) applies to

$$
B_q(s,w)=\frac{\Xi_q(s,w)}{(-s;q)_\infty},\qquad
\Xi_q(s,w)=\sum_{n\ge0}s^nq^{n(n-1)/2}\mathcal H_n^0(w;q).
$$

Let $d=1-q$, $\mathcal L_w=w\partial_w^2+\partial_w$, and put

$$
\log B_q(s,w)=\sum_{n\ge1}\ell_n(w)s^n,\qquad
c_n=q^n+q^{-n}-2,\qquad
\lambda_n=\frac{qc_n}{d^2}.
$$

The exact Toda equation is

$$
d^2\mathcal L_w\log B_q
=\frac{s+q}{s+1}\exp\left(\sum_{n\ge1}c_n\ell_n s^n\right)-q.
\tag{3}
$$

The following Bell recurrence avoids expanding a new exponential at every rank. Define

$$
E_n=[s^n]\exp\left(\sum_{k\ge1}c_k\ell_k s^k\right),\qquad E_0=1,
$$

$$
R_n=\frac1n\sum_{k=1}^{n-1}kc_k\ell_kE_{n-k},\qquad
P_n=\frac{qR_n+d\sum_{j=0}^{n-1}(-1)^{n-j-1}E_j}{d^2}.
$$

Then

$$
(\mathcal L_w-\lambda_n)\ell_n=P_n,\qquad
\ell_n(0)=0,\qquad E_n=R_n+c_n\ell_n.
\tag{4}
$$

If $P_n(w)=\sum_kp_{n,k}w^k$, the regular solution is obtained without differential integration:

$$
\ell_{n,k+1}=\frac{\lambda_n\ell_{n,k}+p_{n,k}}{(k+1)^2},
\qquad \ell_{n,0}=0.
\tag{5}
$$

Finally set

$$
v_n=\frac{(-1)^{n+1}}{n(1-q^n)},\qquad A_0=1,
\qquad
A_n=\frac1n\sum_{k=1}^n k(\ell_k+v_k)A_{n-k}.
$$

Here $A_n=[s^n]\Xi_q$, so the desired canonical value is

$$
F_N(w;q)=(q;q)_Nq^{-N(N-1)/2}A_N(w).
\tag{6}
$$

All these are identities of finite rank coefficients. Computing each series modulo $w^{K+1}$ gives the exact first $K+1$ source coefficients before interval rounding. The implementation scales the variable to $w=w_0x$, evaluates the resulting polynomial at $x=1$, and uses $O(N^2)$ truncated series multiplications. No Fourier-level cutoff or Fredholm norm approximation occurs.

## Entire source tail

Let $r=|q|<1$. Center invariance of Haar measure gives the coefficient formula

$$
[w^k]\mathcal H_N^0(w;q)
=\frac1{(k!)^2}\int_{U(N)}e^{\sum_{m\ge1}q^m|P_m|^2/m}|P_1|^{2k}\,dH_N.
$$

Using $|P_1|\le N$ and the positive scalar partition at $r$,

$$
\left|[w^k]F_N(w;q)\right|
\le V_N\frac{N^{2k}}{(k!)^2},\qquad
V_N=\frac{|(q;q)_N|}{(r;r)_N}.
\tag{7}
$$

For $X=N^2|w|$ and $\rho=X/(K+2)^2<1$, the omitted tail therefore obeys

$$
\boxed{
\left|F_N(w;q)-\sum_{k=0}^K[w^k]F_N\,w^k\right|
\le\frac{V_NX^{K+1}}{((K+1)!)^2(1-\rho)}.}
\tag{8}
$$

The derivative with respect to the scaled variable $x$, at $w=w_0x$, has tail bounded by

$$
\frac{V_NX^{K+1}}{((K+1)!)^2}
\left[\frac{K+1}{1-\rho}+\frac{\rho}{(1-\rho)^2}\right].
\tag{9}
$$

The script computes every finite coefficient with Arb complex balls and adds (8) as a complex disk, enclosed by a square. Thus the reported nonvanishing includes both rounding error and every omitted source coefficient. The separately reported derivative enclosure gives

$$
m_N(w)=\frac1{2N}\partial_z\log\mathcal H_N^0(z^2;q)
=\frac{w\partial_wF_N(w;q)}{N\sqrt w\,F_N(w;q)}.
\tag{10}
$$

This is a complex source moment. It is not a positive expectation.

## Finite-rank value

The table displays rounded centers of the certified enclosures for

$$
\Phi_N(y)=N^{-2}\log|\mathcal H_N^0(N^2yg_1(\beta/N^2);q_N)|.
$$

| $N$ | $y=1/4$ | $y=1$ |
| --- | --- | --- |
| 5 | 0.753707204301798 | — |
| 10 | 0.767120208620633 | 2.338820124043384 |
| 15 | 0.769963025556445 | 2.342925636405273 |
| 20 | 0.771022347458628 | 2.344428459948761 |

At rank 10, the additional values are

| $y$ | $\Phi_{10}(y)$ | $\Phi_{10}(y)-y$ |
| --- | --- | --- |
| 2 | 3.718206511108730 | 1.718206511108730 |
| 4 | 5.729446360498719 | 1.729446360498719 |
| 8 | 8.647885906024801 | 0.647885906024801 |
| 16 | 12.866073652100239 | −3.133926347899761 |

Subtracting $y$ records the modulus of the scalar Laplace integrand on the $N^2$ scale. It is not a lower bound for the signed radial integral.

The source moments at $y=1/4$ are

$$
\begin{aligned}
m_{10}&=0.820970663269580+0.174457037829595i,\\
m_{15}&=0.821296102970787+0.175198708370524i,\\
m_{20}&=0.821408596205543+0.175459242475479i.
\end{aligned}
$$

At $y=1$, $m_{10}=0.883146529285323+0.083561046000879i$, $m_{15}=0.883097472947969+0.083925566002606i$, and $m_{20}=0.883079707231086+0.084053477104698i$. The independently explored planar critical curve in [finite-beta-scalar-critical-curve.md](finite-beta-scalar-critical-curve.md) gives the candidate limiting values

$$
\begin{array}{c|cc}
y&\operatorname{Re}S_{\rm local}&m_{\rm local}\\
\hline
1/4&0.77252590315&0.82155213184+0.17579493896i\\
1&2.34650341553&0.88305641032+0.08421818210i\\
2&3.72733333282&\text{see the critical-curve data}\\
4&5.74042512722&0.92795180333+0.03266291531i
\end{array}
$$

Those planar numbers are numerical critical-curve results, not Arb enclosures. Agreement of both action and complex derivative supports that branch as a candidate for the full scalar integral. It does not prove contour accessibility or dominance as rank grows.

There is a more specific numerical consistency check at $y=1/4$. Using the displayed planar action, the values of $N^2(\operatorname{Re}S_{\rm local}-\Phi_N)-\log(N)/12$ are approximately $0.34868736$, $0.35097661$, and $0.35177792$ for $N=10,15,20$. The corresponding scaled moment differences $N^2(m_N-m_{\rm local})$ are approximately $-0.0581469-0.1337901i$, $-0.0576065-0.1341519i$, and $-0.0574143-0.1342786i$. This is consistent with the logarithmic normalization correction and bounded next-order moment correction of a single-cut saddle. It is an exploratory comparison using the numerical planar data, not a proved expansion or an estimate of its remainder.

## Zero-free neighborhood

Let $P(x)$ be the certified Taylor polynomial for $F_N(w_0x;q)$. Shift it to $x=1+u$, and choose the midpoint of $P'(1)/P(1)$ as a fixed complex number $\lambda$. Define

$$
Q(u)=\frac{P(1+u)}{P(1)}e^{-\lambda u}.
$$

The first $J+1$ Taylor coefficients of $Q$ are computed with Arb. For $R=2r_0$, an explicit majorant on $|u|=R$ is

$$
M(R)=e^{|\lambda|R}
\sum_{k=0}^K\left|\frac{[u^k]P(1+u)}{P(1)}\right|R^k.
$$

Cauchy's estimate bounds the centered tail on $|u|\le r_0$ by

$$
M(R)\frac{(r_0/R)^{J+1}}{1-r_0/R}.
$$

The original source tail (8) is separately applied at $|w|\le|w_0|(1+r_0)$, then multiplied by $e^{|\lambda|r_0}/|P(1)|$. The sum of these bounds and the computed finite deviation from one is less than one in both cases below:

| $N$ | source center $y$ | $r_0$ | $J$ | bound on deviation from one |
| --- | --- | --- | --- | --- |
| 10 | 1/4 | 0.02 | 160 | 0.007778732277 |
| 10 | 1 | 0.02 | 160 | 0.016193106384 |

Therefore the full scalar function has no zero in either complex disk

$$
\boxed{|w/w_0-1|\le0.02,\qquad q=q_{10}.}
\tag{11}
$$

The disks contain genuinely complex sources. This statement is stronger than nonvanishing at their centers, but it concerns two fixed finite-rank neighborhoods; no uniform large-rank zero-free region is established.

## Artifact and limit

The implementation is [finite-beta-scalar-toda.py](finite-beta-scalar-toda.py). Run, for example,

```sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-scalar-toda.py --rank 10 15 20 --y 0.25 1 --output /tmp/finite-beta-scalar-toda-grid.json
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-scalar-toda.py --rank 10 --y 0.25 1 --disk-ratio 0.02 --disk-order 160 --output /tmp/finite-beta-scalar-toda-zero.json
```

The stored results are [the rank comparison](finite-beta-scalar-toda-grid.json), [the wider rank-10 field sample](finite-beta-scalar-toda-field.json), [the zero-free disk certificate](finite-beta-scalar-toda-zero.json), and [the low-rank check](finite-beta-scalar-toda-small.json). Each record includes the source, cutoff, working precision, interval result, derivative enclosure, and source-tail bound. Rank one agrees with $F_1(w;q)=I_0(2\sqrt w)$; rank two was also compared with the independent Bessel expression for $\operatorname{Tr}(D_qT)^2$.

The computation proves the reported finite-rank scalar enclosures and zero-free disks, conditional on the exact Toda identity used in the recurrence. It provides no estimate uniform in $N$, no control of the higher-mode Gaussian average, and no signed lower bound after the final Laplace integration. In particular, neither the positive values of $\Phi_N-y$ nor numerical agreement with a local saddle establishes the proposed pressure.
