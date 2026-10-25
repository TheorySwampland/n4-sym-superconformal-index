# All-rank physical fiber trace and charged insertion recursion

Date: 2026-10-25. The physical one-coordinate Bethe trace extends to every rank and every integer Fourier charge. It has $3n$ roots for $n$ regular spectators, fifty actual nome colors, and unit incidence for every root. All gamma poles in the physical short annulus cancel. Its complete confluent trace extends holomorphically across spectator collisions inside the physical tube, including configurations where the Bethe fiber becomes constant.

The charged traces obey an exact spectator-addition convolution. At fixed spectators, a finite charge projection evaluates the insertion with a uniform error bound and bandwidth linear in the spectator count for fixed absolute accuracy. This is a tractable insertion hierarchy; it does not close the full rank recursion on the single scalar index or prove a large-rank signed-pressure estimate. The entry was reread in full. The new derivation awaits separate review.

## Physical insertion

Keep the exact one-nome parameters and physical pair weight

$$
L=50,\quad q=p^{50},\quad p=e^{2\pi i\omega},\quad
\Delta=17\omega+\frac23,\quad \xi=e^{2\pi i\Delta}=ie^{-\theta},
$$
$$
W(z)=\frac{\Gamma_e(\Delta+z;\omega,50\omega)^3
\Gamma_e(\Delta-z;\omega,50\omega)^3}
{\Gamma_e(z;\omega,50\omega)\Gamma_e(-z;\omega,50\omega)}.
\tag{1}
$$

For $n\ge1$ spectators $\boldsymbol w=(w_1,\ldots,w_n)$, define

$$
F_n(z;\boldsymbol w)=\prod_{j=1}^nW(z-w_j),\qquad
\chi_n(z;\boldsymbol w)=(-1)^n\prod_{j=1}^nS(z-w_j),
\tag{2}
$$

where $S$ is the torsion pair operator used in batch 38. The physical long shift is

$$
F_n(z-50\omega;\boldsymbol w)=\chi_n(z;\boldsymbol w)F_n(z;\boldsymbol w).
\tag{3}
$$

The insertion moment of integer charge $k$ is

$$
M_n(k;\boldsymbol w)=\int_{C}e^{2\pi ikz}F_n(z;\boldsymbol w)\,dz.
\tag{4}
$$

Initially all spectator and integration contours have small imaginary offsets in an interval of length less than $\operatorname{Im}\omega/10$. The spectators are distinct and have no differences $\pm1/3$ modulo $E$. The original gamma integrand is holomorphic under these offset deformations. At zero charge, (4) is the actual one-particle marginal needed to add a particle to the index.

## Charged physical projector

Put

$$
D_{n,k}=1-q^{-k}\chi_n,
$$
$$
E_{n,k}(z;\boldsymbol w)
=e^{2\pi ikz}\sum_{m=0}^{49}p^{-km}
F_n(z-m\omega;\boldsymbol w).
\tag{5}
$$

This is the unweighted fifty-term shift sum of the entire charged numerator $e^{2\pi ikz}F_n$. Thus, with $Tz=z-\omega$,

$$
\boxed{
(1-T^*)\frac{E_{n,k}}{D_{n,k}}
=e^{2\pi ikz}F_n.
}
\tag{6}
$$

No color or charge sector is suppressed. The Bethe equation is now

$$
\chi_n(z;\boldsymbol w)=q^k.
\tag{7}
$$

For regular spectators, $\chi_n:E\to\mathbb P^1$ has degree $3n$: it has disjoint triple poles at $w_j+1/3$ and triple zeros at $w_j-1/3$. Consequently (7) has exactly $3n$ roots, with multiplicity, for every integer $k$.

The charged exponential does not introduce a gamma pole. At a collision lift in the physical short annulus, the effective nome integer after the color shift is in $[-50,0]$. The vector gamma factors have no zeros at those exponents, because their first positive zero is at $51$. At $z-w_j=1/3$ modulo $E$, the only possible chiral pole has exponent $17+\ell$, $\ell\in[-50,0]$, and order at most three. The pole of $D_{n,k}$ is exactly of order three and cancels it. At the opposite chiral translate the chiral factor is finite or zero, while $D_{n,k}$ tends to one. Regularity keeps all these pair divisors disjoint. This is the batch-38 pole proof with an arbitrary number of spectators and the nonzero constant multiplier $q^{-k}$ retained.

Hence the only poles of $E_{n,k}/D_{n,k}$ in the physical short annulus are its $3n$ Bethe roots. Define

$$
h(z)=\frac1{2\pi i}\partial_z\log S(z).
$$

The negative annulus boundary and the derivative of $1-q^{-k}\chi_n$ give the exact trace

$$
\boxed{
M_n(k;\boldsymbol w)
=\sum_{u:\,\chi_n(u)=q^k}
\frac{
e^{2\pi iku}\displaystyle\sum_{m=0}^{49}p^{-km}
\prod_{j=1}^nW(u-m\omega-w_j)
}{\displaystyle\sum_{j=1}^nh(u-w_j)}.
}
\tag{8}
$$

Every root has unit physical incidence. The derivative in the denominator is independent of $k$ because $q^{-k}\chi_n=1$ at a root. The formula uses a complete small-circle residue at multiple roots, rather than separate divisions by vanishing derivatives.

Changing a root representative by $\omega$ leaves the complete residue unchanged. More precisely,

$$
E_{n,k}-T^*E_{n,k}=D_{n,k}\,e^{2\pi ikz}F_n.
\tag{9}
$$

Thus the numerator is periodic modulo the whole Bethe ideal, not merely on its reduced zero set. This retains the normal jets at confluent roots. The factor $e^{2\pi ikz}$ in (5) is important: the weighted sum without it has a nontrivial flat transition, whereas the full integer-charged numerator has period one and descends to the root algebra.

## Canonical continuation of every fiber exception

The physical marginal (4) is holomorphic in all spectator coordinates whenever the original integration contour stays inside the pair-weight analytic strip. In particular, it is holomorphic on a common neighborhood of the real spectator torus, including repeated spectators, spectator differences $\pm1/3$ modulo $E$, and exact three-strings.

Equation (8) holds on the dense regular subset of that tube, so its *complete* trace has a unique holomorphic continuation to all of it. This continuation is supplied by (4); it is not an arbitrary rule assigning separate singular residues. Ordinary root ramification is already removable by a complete fixed-circle trace. If a triple pole cancels a triple zero as spectators collide, or if $\chi_n$ becomes constant on an exact three-string divisor, the sum of all roots and all colors still has this same continuation.

Individual root terms, selected normal directions, or partial color sums can diverge in such a limit. The assertion concerns their complete physical fiber trace. It does not imply that a raw kernel with $D_{n,k}\equiv0$ can be evaluated by direct substitution. The [clock insertion calculation](one-nome-clock-insertion-collapse-39.md) gives an explicit all-rank family of these vertical-fiber limits.

## Exact rank insertion identity

Let

$$
\mathcal L_n[A]
=\frac{\mathcal C^{n-1}}{n!}
\int_{\mathbb T^{n-1}}
\left[\prod_{1\le i<j\le n}W(w_i-w_j)\right]
A(\boldsymbol w)\,d^{n-1}w,
\qquad w_n=0.
\tag{10}
$$

This is the physical anchored rank-$n$ functional with a symmetric insertion. Directly factoring the interactions of the added particle gives

$$
\boxed{
\mathcal I_{n+1}=\frac{\mathcal C}{n+1}
\mathcal L_n[M_n(0;\boldsymbol w)].
}
\tag{11}
$$

Equations (8) and (11) are an all-rank physical recursion with explicit fiber incidence. It does not require dividing by a possibly vanishing lower-rank index. The insertion depends on the entire spectator configuration, so (11) is not a closed recursion on the scalar sequence $\mathcal I_n$.

## Charged convolution closure

The physical pair weight itself, including its vector zeros, is holomorphic for

$$
|2\pi\operatorname{Im}z|<\theta.
\tag{12}
$$

The nearest possible chiral poles are at $z=\pm\Delta$ modulo the real period. The closer vector zeros do not restrict this holomorphic strip. Therefore its Fourier series

$$
W(z)=\sum_{\ell\in\mathbb Z}b_\ell e^{2\pi i\ell z}
\tag{13}
$$

converges absolutely on every smaller closed strip. Multiplying by the next physical pair factor in (4) gives

$$
\boxed{
M_{n+1}(k;w_1,\ldots,w_{n+1})
=\sum_{\ell\in\mathbb Z}
b_\ell e^{-2\pi i\ell w_{n+1}}
M_n(k+\ell;w_1,\ldots,w_n),
}
\tag{14}
$$

with $M_0(k)=\delta_{k0}$. Combining (8) and (14) gives an exact identity between complete physical Bethe traces at successive spectator counts. The left side has $3(n+1)$ roots; each moment on the right has $3n$ roots with its own charged equation (7). The fixed fifty-color source is retained at every stage.

For fixed spectators, (14) is a product of Toeplitz convolution operators on one integer charge. It offers an alternative to locating the Bethe roots. It also specifies which extra observables are needed to add a spectator: one must retain charged moments, not just the zero-charge insertion.

## Explicit finite charge error

Choose $0<s<\theta$ and define

$$
B_s=\sup_{|2\pi\operatorname{Im}z|\le s}|W(z)|<\infty.
\tag{15}
$$

The convergent physical product for $W$ makes this constant computable. If $P=|p|$, $Q=P^{50}$, $r=e^{-\theta}$, one convenient explicit upper bound is

$$
B_s\le(1+e^s)^2
\exp\!\left[
2e^s\left(\frac{P}{1-P}+\frac{Q}{1-Q}\right)
+\frac{6e^s}{(1-P)(1-Q)}
\left(r^2+\frac{r}{1-re^s}\right)
\right].
\tag{16}
$$

This follows from the exact product in [the continued-kernel calculation](one-nome-gww-full-bath-31.md): use $\log(1+x)\le x$ for numerator bounds and $-\log(1-x)\le x/(1-x)$ for the chiral denominator. It is intentionally an elementary bound, not an optimized estimate of the complex phase.

Cauchy's estimate gives $|b_\ell|\le B_se^{-s|\ell|}$. Suppose $2\pi|\operatorname{Im}w_j|\le\delta$ and choose $\tau>0$ with $\tau+\delta<s$. Put

$$
A=\max\!\left\{1,
\sum_{\ell\in\mathbb Z}|b_\ell|e^{(\tau+\delta)|\ell|}\right\}
\le\max\!\left\{1,
B_s\left[1+\frac2{e^{s-\tau-\delta}-1}\right]\right\}.
\tag{17}
$$

For the weighted sequence norm $\|v\|_\tau=\sum_k|v_k|e^{\tau|k|}$, every update in (14) has norm at most $A$. Hence $\|M_n\|_\tau\le A^n$.

Let $P_K$ retain charges $|k|\le K$, and apply $P_K$ after every convolution in (14), starting with the exact $M_0$. Denote the resulting finite vector by $\widetilde M_n$. Then

$$
\boxed{
\|M_n-\widetilde M_n\|_0
\le nA^ne^{-\tau(K+1)}.
}
\tag{18}
$$

Indeed, the discarded tail of the exact $j$th vector is at most $A^je^{-\tau(K+1)}$, and the remaining updates have unweighted norm at most $A$. Summing the $n$ propagated errors proves (18). In particular,

$$
K+1\ge\frac{n\log A+\log(n/\varepsilon)}{\tau}
\tag{19}
$$

guarantees pointwise absolute insertion error at most $\varepsilon$, uniformly over the prescribed spectator tube. At fixed $\theta,\delta,\varepsilon$, the needed bandwidth is $O(n)$. Each finite update uses only $b_\ell$ with $|\ell|\le2K$ and is an ordinary Toeplitz product; direct arithmetic costs $O(nK^2)$, or $O(nK\log K)$ using convolution.

This controls the insertion pointwise. Inserting the error into (11) multiplies it by the total variation of the remaining complex spectator measure. That quantity is not bounded subexponentially in $n^2$ here, so (18) is not a proof that the full signed index can be approximated at its entropy scale with a linear charge cutoff. The all-rank result is the exact physical fiber trace, its canonical singular continuation, and an explicit charged recursion whose remaining large-rank obligation is now visible.
