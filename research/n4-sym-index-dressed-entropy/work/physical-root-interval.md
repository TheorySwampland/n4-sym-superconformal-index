# Physical inward interval from a large root jet

Date: 2026-10-18. The physical high-order jet lower bound transfers to every fixed interval of inward regulators of order $N^{-2}$. At the full-rank jet it retains the complete small-temperature canonical pressure. The conclusion is an interval supremum of a fixed transverse coefficient, and hence of the canonical transverse norm. It selects neither one regulator nor one transverse phase, and it does not localize the scalar charge.

The endpoint result in [physical-root-jet.md](physical-root-jet.md) is used as an established input. The new step is an analytic truncation and polynomial interval estimate. A direct degree-$O(N^3)$ continuation estimate would lose too much; the analytic disk of radius $O(N^{-1})$ reduces the required polynomial degree to $O(N^2/\log N)$.

## Analytic interval lemma

Let $A_N$ be holomorphic on a neighborhood of $|x|\le c/N$, with fixed positive constants $c,C$, and suppose

$$
\sup_{|x|\le c/N}|A_N(x)|\le e^{CN^2}.
\tag{1}
$$

Suppose $0\le j_N\le C_1N$ and

$$
\log|[x^{j_N}]A_N(x)|\ge \Gamma_N-o(N^2),
\qquad \liminf_N\Gamma_N/N^2>0.
\tag{2}
$$

Then, for every fixed $0<a<b<\infty$,

$$
\boxed{\displaystyle
\log\sup_{a/N^2\le x\le b/N^2}|A_N(x)|
\ge \Gamma_N-o(N^2).}
\tag{3}
$$

The error may depend on $a,b,c,C,C_1$ but not on a selected point in the interval.

To prove this, set $L=\lceil(C+2)N^2/\log N\rceil$ and write

$$
A_N(y/N^2)=P_N(y)+T_N(y),\qquad
P_N(y)=\sum_{k=0}^L [x^k]A_N\,{y^k\over N^{2k}}.
\tag{4}
$$

Cauchy's estimate from (1) gives

$$
\sup_{a\le y\le b}|T_N(y)|
\le 2e^{CN^2}\left({b\over cN}\right)^{L+1}
\le e^{-N^2}
\tag{5}
$$

for all sufficiently large $N$. The coefficient of $y^{j_N}$ in $P_N$ is exactly $N^{-2j_N}[x^{j_N}]A_N$, since $j_N\le L$ eventually.

Here is an elementary interval estimate including the required derivative. Put $u=(a+b)/2$, $h=(b-a)/2$, and $r=a/2$. Expand the degree-$L$ polynomial $P$ as

$$
P(y)=\sum_{k=0}^L c_k T_k((y-u)/h),
\qquad |c_k|\le2\sup_{a\le y\le b}|P(y)|,
$$

where the coefficient bound follows from the cosine integral for the Chebyshev coefficients and remains valid for complex $P$. On $|y|\le r$, the recurrence for $T_k$ gives $|T_k((y-u)/h)|\le K^k$, where $K=2(u+r)/h+1>1$. Cauchy's estimate on this fixed circle therefore yields

$$
|[y^j]P(y)|
\le 2(L+1)r^{-j}K^L\sup_{a\le y\le b}|P(y)|.
\tag{6}
$$

Applying (6) to (4), its total logarithmic cost is

$$
2j_N\log N+O_{a,b}(j_N+L+\log(L+1))
=O(N\log N)+O(N^2/\log N)=o(N^2).
$$

Equations (2), (5), and (6) prove (3). No estimate of a signed Taylor sum is omitted: the tail is controlled before the interval estimate is applied.

## Physical disk uniformly in transverse phase

Fix the sufficiently large even-$s$ family of [physical-root-jet.md](physical-root-jet.md), with its fixed $d=3s-1$, primitive root $\zeta$, temperature $\beta$, pressure $P_0$, and onset label $B$. Let

$$
F_N(t,z,w,p)=(t;t)_N I_{U(N)}(t,z,w,p),\qquad
q={tzw\over p},\qquad
t(x)=\zeta(1-x)^{1/d}.
\tag{7}
$$

Both the fixed transverse variables $(z,w,p)$ and the balanced substitution

$$
\widetilde F_N(x;Z,W,P)
=F_N\bigl(t(x),(t(x)/\zeta)^{-1/2}Z,
(t(x)/\zeta)^{-1/2}W,P\bigr)
\tag{8}
$$

have a disk bound of the form (1), uniformly on the corresponding transverse torus of radii $e^{-\beta}$. This extension of [uniform-root-jet.md, equation (5)](uniform-root-jet.md) does not require the transverse phases to equal their formal saddle values.

For completeness, put $b_0=\beta/4$ and use ordered gauge circles

$$
|u_i|=\exp\!\left[-{b_0\over N}{N+1-2i\over2}\right].
$$

Write $\sigma=\log(t/\zeta)$ and restrict $|\sigma|\le b_0/(2N)$. The exact oriented integral has scalar factor $\prod_{i<j}(1-u_i/u_j)/(1-tu_i/u_j)$ and regular source

$$
\sum_{\ell\ge1}{g_\ell\over\ell}p_\ell(u)p_{-\ell}(u),
\qquad
g_\ell=(1-t^\ell)\left[1-
{(1-z^\ell)(1-w^\ell)\over(1-p^\ell)(1-q^\ell)}\right].
\tag{9}
$$

The scalar estimate in uniform-root-jet gives $\exp(C_A N^2)$ with

$$
C_A={1\over2}\log{4e^{b_0}\over b_0}+{3\over4}.
$$

For either (7) or (8), all four chiral and angular moduli lie between $e^{-\beta-|\sigma|}$ and $e^{-\beta+|\sigma|}$, with the sharper product bounds following from $pq=tzw$. Expanding the numerator in (9) gives the sufficient uniform bound

$$
|g_\ell|
\le{(8e^{-\beta\ell}+4e^{-2\beta\ell})e^{2|\sigma|\ell}
\over(1-e^{-(\beta-|\sigma|)\ell})^2}.
$$

Since $|p_\ell(u)p_{-\ell}(u)|\le N^2e^{b_0(1-1/N)\ell}$ and $2|\sigma|\le b_0/N$, the source is bounded by $C_RN^2$, where

$$
C_R=\sum_{\ell\ge1}
{8e^{-3\beta\ell/4}+4e^{-7\beta\ell/4}
\over \ell(1-e^{-7\beta\ell/8})^2}<\infty.
\tag{10}
$$

Taking $c=\min\{1/4,db_0/8\}$ maps $|x|\le c/N$ strictly into the chosen $\sigma$ disk. Thus (1) holds with $C=C_A+C_R$, uniformly on the transverse torus. Normal convergence in (10) proves holomorphy for the full physical source, not only for a mode truncation. The corresponding special-unitary scalar normalization differs by the analytic abelian factor $\exp(-\sum_\ell g_\ell/\ell)$, whose logarithm is bounded independently of $N$. It has the same bound after increasing $C$.

## Full-rank consequence

Take $N=dM$ and $m=dj$ with $\eta N\le m\le N$ for a fixed $\eta>0$. Define

$$
\mathbf q_m=((m^2-1)B,(m^2-1)B,0),\qquad
H_m=2B(m^2-1),
$$
$$
A_{N,m}(x)=e^{-\beta H_m}
[z^{q_{m,2}}w^{q_{m,3}}p^0]F_N(t(x),z,w,p).
\tag{11}
$$

The transverse Cauchy coefficient inequality and the uniform estimate (10) imply (1) for $A_{N,m}$. The general-rank version of physical-root-jet gives

$$
[x^j]A_{N,m}
=e^{-\beta H_m}\eta_{N,m}
d^j{M!\over(M-j)!}\,Q_{m,\mathbf q_m}(\zeta)
\bigl[1+O(e^{-c_s m+O_s(\log m)})\bigr],
\qquad |\eta_{N,m}|=1.
\tag{12}
$$

Its established endpoint lower bound implies

$$
\log|[x^j]A_{N,m}|\ge(m^2-1)P_0-O_s(\log N).
\tag{13}
$$

The positive factorial factor in (12) can be dropped in this lower estimate. Applying the analytic interval lemma proves, for every fixed $0<a<b$,

$$
\boxed{\displaystyle
\log\sup_{a/N^2\le x\le b/N^2}
e^{-\beta H_m}
\left|[z^{q_{m,2}}w^{q_{m,3}}p^0]F_N(t(x))\right|
\ge(m^2-1)P_0-o_s(N^2).}
\tag{14}
$$

In particular, $m=N$ is allowed. This is the highest relevant root-jet order $j=M=N/d$, and (14) then retains the complete pressure $P_0$. More generally, if $m/N\to\theta\in(0,1]$, the normalized lower rate is $\theta^2P_0$ at transverse intensive label $\theta^2(B,B,0)$.

The same proof applies after the balanced substitution (8). Indeed, the coefficient in (11) is then multiplied by $(1-x)^{-H_m/(2d)}$; the physical-root-jet estimate already differentiates this factor, and the disk estimate above includes the entire substituted source. On the final interval that factor has logarithm $O_s(1)$, so it does not change the rate in (14).

Apply the argument to the scalar-normalized $SU(N)$ function

$$
E_N(t)=\prod_{k=2}^N(1-t^k)I_{SU(N)}(t)
$$

with the abelian normalization performed before transverse extraction, as in physical-root-jet. Since $|\prod_{k=2}^N(1-t^k)|\le2^{N-1}$ for these inward $t$, (14) also implies the physical-index statement

$$
\boxed{\displaystyle
\log\sup_{a/N^2\le x\le b/N^2}
e^{-\beta H_m}
\left|[z^{q_{m,2}}w^{q_{m,3}}p^0]I_{SU(N)}(t(x))\right|
\ge(m^2-1)P_0-o_s(N^2).}
\tag{15}
$$

Taking the transverse phase supremum can only increase the left side. Thus (15) gives the same lower bound for the canonical supremum over this scalar-regulator interval and the transverse phase torus. The root phase $\arg t=\arg\zeta$ is fixed; the maximizing transverse phases are not prescribed. The preceding intermediate-rank statement uses the subsequence $N\in d\mathbb N$.

## Full rank in every residue class

The full-rank case of (15) extends to every sufficiently large $N$. Write $N=dM+\epsilon$, $0\le\epsilon<d$, and keep the fixed transverse label $\mathbf q_N=((N^2-1)B,(N^2-1)B,0)$. Put $V_u=\prod_{v=1}^u(1-\zeta^v)$, with $V_0=1$. In the exact convolution of physical-root-jet, the rank-$N$ term has

$$
[x^M]W_{N,N}(t(x))
=\zeta^{-N(N-1)/2}d^M M!V_\epsilon.
\tag{16}
$$

For a lower rank $N-h$, write $h=da+u$, $0\le u<d$. Its scalar weight has root order $M-a$. After clearing this zero, the modulus of its leading value relative to (16) is exactly

$$
{1\over d^a a!|V_u|}.
\tag{17}
$$

These follow directly from $(t;t)_{dM+\epsilon}/x^M\to d^M M!V_\epsilon$ and $(t;t)_{da+u}/x^a\to d^a a!V_u$. All $V_u$ are nonzero and belong to a fixed finite set. The same common endpoint disk and Cauchy estimate as in physical-root-jet bound the required $a$ extra derivatives by $\rho_N^{-a}$ times (17). The rank gap is $P_0h(2N-h)$; it absorbs this cost for the large lower ranks, and the established small-rank bound retains a strict $N^2$ gap. Thus

$$
[x^M z^{q_{N,2}}w^{q_{N,3}}p^0]F_N
=\zeta^{-N(N-1)/2}d^M M!V_\epsilon
Q_{N,\mathbf q_N}(\zeta)
\left[1+O_s\!\left(e^{-c_sN+O_s(\log N)}\right)\right].
\tag{18}
$$

The error is uniform in the finitely many $\epsilon$. The balanced substitution and the special-unitary normalization are treated before extraction exactly as above. Applying the analytic interval lemma to (18) proves the all-rank conclusion

$$
\boxed{\displaystyle
\liminf_{N\to\infty}{1\over N^2}
\log\sup_{a/N^2\le x\le b/N^2}
e^{-2\beta B(N^2-1)}
\left|[z^{(N^2-1)B}w^{(N^2-1)B}p^0]
I_{SU(N)}(t(x))\right|\ge P_0.}
\tag{19}
$$

Here $s$ is still one fixed sufficiently large even integer. The result has not been extended to the finite fifth-root benchmark.

The scalar radius is $r=(1-x)^{1/d}$, so $-\log r=x/d+O(N^{-4})$. Hence every fixed natural-scale radial interval is covered after changing $a,b$. The scalar factors $r^L$ differ by only $e^{O(1)}$ across such intervals when $L=O(N^2)$. This fact does not prove that the mass in (15) is carried by scalar charges of that size: the scalar charge has not been localized. No coefficient-window lower bound, positive dressing increment, fixed-regulator lower bound, or finite fifth-root conclusion follows from (15) alone.

