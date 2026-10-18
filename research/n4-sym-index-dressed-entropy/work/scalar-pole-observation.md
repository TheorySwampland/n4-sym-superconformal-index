# Cyclotomic pole observation

Date: 2026-10-18. The exact scalar denominator permits transport between blocks containing the full recurrence order with loss $\exp(O(N))$. It does not permit uniform observation from smaller local windows, even after the polynomial quotient has been removed: an explicit proper rational function retains every allowed pole and has a maximal consecutive zero block of length $\deg Q_N-1$. The zero block can be placed beyond any prescribed positive source charge. Scaling gives the onset rate and sharp outward upper rate of [scalar-onset.md](scalar-onset.md), while the selected later window vanishes. This is an obstruction to deductions from those structural data, not a counterexample to the exact index.

## Denominator and partition bound

Write

$$
Q_N(t)=\prod_{j=2}^{N}(1-t^j),
\qquad m=N-1,
\qquad D=\deg Q_N=\frac{N(N+1)}2-1,
\qquad \sigma=(-1)^m.
\tag{1}
$$

Then

$$
Q_N(t)=\sigma t^D Q_N(t^{-1}),
\qquad
\|Q_N\|_1\le 2^m,
\qquad
\frac1{Q_N(t)}=\sum_{r\ge0}h_r t^r.
\tag{2}
$$

Here $h_r$ counts partitions using parts $2,\ldots,N$. In particular $0\le h_r\le p(r)$, and, for $N\ge3$, $h_r\ge1$ when $r=0$ or $r\ge2$. The latter follows by using only parts 2 and 3.

The Euler product gives an elementary uniform bound:

$$
\log\prod_{j\ge1}(1-e^{-uj})^{-1}
=\sum_{\ell\ge1}\frac1{\ell(e^{u\ell}-1)}
\le\frac{\pi^2}{6u}.
$$

Positivity and minimization of $ur+\pi^2/(6u)$ imply

$$
p(r)\le\exp\!\left(\pi\sqrt{\frac{2r}{3}}\right),
\qquad r\ge1.
\tag{3}
$$

Thus all partition coefficients sampled at $r=O(N^2)$ cost only $\exp(O(N))$. The Euler product and restricted-partition comparison also appear in [Hardy–Ramanujan, *Asymptotic formulae in combinatory analysis*, equation (1.11) and §2.2](https://ramanujan.sirinudi.org/Volumes/published/ram36.html); (3) is the elementary bound just derived, without an asymptotic interchange of $r$ and $N$.

## Full recurrence block

Let

$$
A(t)=\frac{P(t)}{Q_N(t)}=\sum_{n\ge0}a_nt^n,
\qquad \deg P<D.
\tag{4}
$$

For $u\ge0$ put $v_u=(a_u,\ldots,a_{u+D-1})$. If $L\ge0$, then

$$
\boxed{
C_N(L)^{-1}\|v_u\|_2
\le \|v_{u+L}\|_2
\le C_N(L)\|v_u\|_2,
\qquad
C_N(L)=2^{N-1}D
\exp\!\left(\pi\sqrt{\frac{2(L+D)}3}\right).
}
\tag{5}
$$

To prove the upper bound, shift the sequence to start at $u$. Its generating numerator $R$ has degree below $D$ and is the truncation below degree $D$ of $Q_N(t)\sum_{i=0}^{D-1}a_{u+i}t^i$. Hence

$$
\|R\|_1\le2^m\sqrt D\,\|v_u\|_2.
$$

Convolution with $h_r$ bounds each coefficient through index $L+D-1$ by $\|R\|_1\exp(\pi\sqrt{2(L+D)/3})$. Passing to a $D$-coefficient norm gives the upper inequality in (5). Reversing the recurrence gives the lower inequality: the constant and leading coefficients of $Q_N$ are units, and reciprocity in (2) makes its reversed recurrence identical up to a scalar.

For $L=O(N^2)$, $\log C_N(L)=O(N)$. The estimate improves substantially on a generic order-$D$ Turán bound, but its observation block has intensive width approaching $1/2$. It cannot be used after a local-window width tends to zero.

For comparison, [Batenkov–Yomdin, *Taylor Domination, Turán lemma, and Poincaré-Perron Sequences*, §3 and Theorem 3.1](https://arxiv.org/html/1301.6033#S3) explicitly permits multiple characteristic roots and proves

$$
|a_k|R^k
\le \left[2e\left(\frac{k}{d}+1\right)\right]^d
\max_{0\le i<d}|a_i|R^i,
\qquad k\ge d,
\tag{6}
$$

where $d$ is the recurrence order and $R$ is the smallest pole modulus. With $d=D$ and $R=1$, its general loss is $\exp(\Theta(N^2))$ at $k=\Theta(N^2)$. Formula (5) uses the specific factorization (1), rather than just the location and total multiplicity of the poles.

## Proper rational function with a maximal gap

For any integer $K\ge0$, define

$$
B_K(t)=\sum_{n=0}^K h_{K-n}t^n,
\qquad
P_K(t)=Q_N(t)B_K(t)-\sigma t^{K+D}.
\tag{7}
$$

Despite the displayed high degree of the two terms, $P_K$ has degree at most $D-1$. Indeed, for $H_K(x)=\sum_{r=0}^K h_rx^r$,

$$
Q_N(x)H_K(x)=1+x^{K+1}R_K(x),
\qquad \deg R_K\le D-1.
$$

Using $B_K(t)=t^K H_K(t^{-1})$ and (2) gives

$$
P_K(t)=\sigma t^{D-1}R_K(t^{-1}),
\tag{8}
$$

which proves polynomiality and the degree assertion. Consequently

$$
F_K(t)=\frac{P_K(t)}{Q_N(t)}
=B_K(t)-\sigma\frac{t^{K+D}}{Q_N(t)}
\tag{9}
$$

is proper. Its Euclidean polynomial quotient is zero. Its coefficient sequence is exactly

$$
[t^n]F_K=
\begin{cases}
h_{K-n},&0\le n\le K,\\
0,&K<n<K+D,\\
-\sigma h_{n-K-D},&n\ge K+D.
\end{cases}
\tag{10}
$$

In particular, the two endpoints are $[t^K]F_K=1$ and $[t^{K+D}]F_K=-\sigma$, separated by $D-1$ consecutive zeros. Every root $\zeta$ of $Q_N$ satisfies

$$
P_K(\zeta)=-\sigma\zeta^{K+D}\ne0.
\tag{11}
$$

Thus every allowed pole is present with its full multiplicity: $N-1$ at 1 and $\lfloor N/d\rfloor$ at each primitive $d$-th root for $2\le d\le N$. Neither missing pole support nor cancellation of a pole in the rational function explains the coefficient gap.

The length $D-1$ is maximal. Any $D$ consecutive zero coefficients of a proper rational function with denominator $Q_N$ propagate both forward and backward by the homogeneous recurrence, forcing the entire sequence to vanish.

The gap has a primary literature interpretation. [Rødseth–Sellers, *Partitions with parts in a finite set*, Theorem 3, equations (6.2)–(6.3)](https://www.d.umn.edu/~jsellers/ppfs.pdf#page=10) extend the restricted partition function to all integer arguments by its recurrence and prove, with $s=\sum_{a\in A}a$,

$$
p_A(-n)=(-1)^{|A|-1}p_A(n-s),
\qquad
p_A(n)=0\quad(-s<n<0).
\tag{12}
$$

For $A=\{2,\ldots,N\}$, (10) is the shifted reflected extended partition sequence $h_{K-n}$. Equations (7)–(11) give its explicit proper numerator and retain the dependence needed when both $K$ and $D$ grow with $N$.

There is no large coefficient penalty hidden in the numerator:

$$
\|P_K\|_1
\le2^{N-1}(K+1)p(K)+1
=\exp(O_C(N))
\qquad (0\le K\le CN^2).
\tag{13}
$$

For every fixed $C,C'>0$, (10) also gives

$$
\max_{0\le n\le C'N^2}|[t^n]F_K|
\le\exp(O_{C,C'}(N)).
\tag{14}
$$

When $N$ is even, $-\sigma=1$, so all coefficients in (10) are nonnegative. The exact gap therefore persists even along a subsequence with positive coefficients.

## Placement on an outward ray

Fix scalar densities $a_1>a_0\ge0$ and a rate $S\ge0$. Choose

$$
0<\varepsilon<
\min\left\{\frac{a_1-a_0}{4},\frac18\right\},
\qquad
K_N=\left\lfloor(a_1-2\varepsilon)N^2\right\rfloor,
\qquad
M_N=\left\lceil e^{SN^2}\right\rceil.
\tag{15}
$$

Let $J_\varepsilon(a)=\{n\ge0:|n/N^2-a|<\varepsilon\}$ and set $c_{N,n}=M_N[t^n]F_{K_N}$. For all sufficiently large $N$, the source window lies strictly below $K_N-1$, whereas

$$
J_\varepsilon(a_1)\subset(K_N,K_N+D).
$$

The partition lower bound $h_r\ge1$ for $r\ge2$ and (14) imply

$$
\frac1{N^2}\log\|c_N\|_{\ell^2(J_\varepsilon(a_0))}
\longrightarrow S,
\qquad
\|c_N\|_{\ell^2(J_\varepsilon(a_1))}=0.
\tag{16}
$$

Every fixed compact scalar-charge interval has coefficient and window-norm upper rate at most $S$. The same statements hold for all sufficiently small source and target window widths, so they also survive the local-window limit. A single fixed transverse-charge slice can be assigned any desired transverse label without changing the construction.

This family therefore matches an onset source rate $S$ and the sharp upper rate $S$ along the outward scalar ray, while violating the proposed local lower transfer at any selected outward density. It also satisfies the exact scalar denominator, the full pole multiplicities, a proper numerator of degree below $D$, and an $\exp(SN^2+O(N))$ numerator norm. It does not reproduce the exact matrix integral, its residue identities, or all interior canonical pressures. Those additional data could distinguish the physical index.

The conclusion is stronger than the warning about an $O(N^3)$ polynomial quotient: removing that quotient alone does not supply local observation. An entropy-carrying projection of recurrence order $o(N^2)$, together with an estimate on its residual at the source and target, can evade this obstruction; the sufficient formulation is developed in [scalar-pole-transfer.md](scalar-pole-transfer.md).
