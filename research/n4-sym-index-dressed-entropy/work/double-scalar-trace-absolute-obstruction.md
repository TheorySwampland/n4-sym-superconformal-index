# Absolute obstruction on the original trace chart

Date: 2026-10-20. The quadratic regulator loss of the complete scalar kernel persists inside the actual compact original-root chart at growing deficit. One can place only $D/2$ original roots in the two central clusters that complete a four-cluster auxiliary configuration, satisfy the original real trace exactly with the remaining roots, and retain the complete physical source $e^{R_N}$. The absolute mass of the all-inner-circle component then grows as $\exp\{(D^2/8)\log(\sigma/\eta)-O_{\beta,\sigma,\varepsilon}(N^2)\}$. Thus retaining all Haar zeros and only $O(D)$ marked roots does not justify estimating the circular components separately in total variation. This is an obstruction to that estimate, not a lower bound for the signed completed current. The new deduction awaits independent review.

The full-kernel four-cluster calculation is [double-scalar-kernel-phase-scale.md](double-scalar-kernel-phase-scale.md). The physical chart and closed current are [double-scalar-closed-mean-current.md](double-scalar-closed-mean-current.md). The present construction embeds the former in the latter, including its actual trace constraint and the source.

## Component and parameter

Use

$$
Q_{t,u}(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}{(1-tz)(1-t/z)(1-uz)(1-u/z)},
\qquad K_N(Z)=\prod_{i<j}Q_{t,u}(z_i/z_j),
\qquad c=\frac{1-tu}{(1-t)(1-u)}.
\tag{1}
$$

Fix a sufficiently small temperature $\beta>0$, a positive compact-chart half-width $L$, and a fixed sufficiently small $\sigma>0$. Require $4\sigma<2\pi L$ and keep the chemical phases within the fixed neighborhood on which the physical regular source has its usual annulus. Let

$$
\psi=\frac{2\pi}{3}+\sigma,\qquad
t=e^{\eta+i\psi},\qquad u=e^{2\eta+i\psi},\qquad
b=e^{-\eta/2},\qquad 0<\eta\ll\sigma.
\tag{2}
$$

The inner circle satisfies $|t|^{-1}<b<1$. For every $D$ with $D\eta\ll\beta$, the nested outer circles of the complete $P_D$ current fit in the same physical source annulus; for example the growing-deficit choice in [double-scalar-growing-wall-subset.md](double-scalar-growing-wall-subset.md) applies after decreasing the fixed regulator constant.

Write $r=N-D$ and

$$
T_0^{(r)}=\{\xi\in[-L,L]^r:\sum_i\xi_i=0\},
\qquad \nu_i=e^{2\pi i\xi_i}.
\tag{3}
$$

The all-inner product $C_b^D$ has coefficient $(-1)^D$ in $P_D(C_{R_1}-C_b,\ldots,C_{R_D}-C_b)$. Indeed the translation identity gives $P_D(-b,\ldots,-b)=(-b)^D$. Define its physical absolute mass, including the original Weyl and auxiliary normalization, by

$$
\mathcal V_{N,D}^{\rm tr}
=\frac{\sqrt r}{r!D!}
\int_{T_0^{(r)}}\int_{C_b^D}
\left|c^N K_N(\nu,X)e^{R_N(\nu,X)}\right|
\,|d\mu(X)|\,dH_{r-1}(\xi).
\tag{4}
$$

The closed common mean contributes one, by ratio invariance. Formula (4) uses $B_N=1$ and the actual $N$-slot regular source. It does not replace that source by a vacuum value or by a smaller-rank source. Any argument that first expands the current into circle products and then bounds their absolute integrals must bound (4).

Fix $0<\varepsilon<1/12$, take $m=\lfloor\varepsilon N\rfloor$, and put

$$
D=4m,\qquad M=6m,\qquad n=N-6m.
\tag{5}
$$

For all sufficiently large $N$ and sufficiently small $\eta/\sigma$, there is a constant $C_{\beta,\sigma,\varepsilon,L}$, independent of $N$ and $\eta$, such that

$$
\boxed{
\log\mathcal V_{N,4m}^{\rm tr}
\ge 2m^2\log\frac\sigma\eta
-C_{\beta,\sigma,\varepsilon,L}N^2.
}
\tag{6}
$$

The proof below retains enough volume to absorb all normalizing factorials and the real trace measure into the displayed remainder.

## Four cluster inside the compact chart

Use angular coordinates in radians in this paragraph. Put $m$ original roots near phase zero and $m$ original roots near phase $3\sigma$, both on the unit circle. Put $2m$ auxiliary slots near phase $\psi$ and $2m$ auxiliary slots near phase $2\psi$, all on $C_b$. Thus the exceptional cluster occupancies and radial logarithms are

$$
\begin{array}{c|c|c|c}
\text{cluster}&\text{phase}&\text{occupancy}&\log|z|\\\hline
0&0&m&0\\
1&\psi&2m&-\eta/2\\
2&2\psi&2m&-\eta/2\\
3&3\psi\equiv3\sigma&m&0.
\end{array}
\tag{7}
$$

Only $2m=D/2$ original roots have been marked. They all belong to the original compact interval. In each cluster take phases $j\psi+\eta y_a$, with ordered offsets on disjoint intervals of width $1/(4k)$ for a cluster of size $k$, as in the full-kernel phase-scale construction. Their separations obey $|y_a-y_b|\ge c|a-b|/k$.

The unequal radial logarithms in (7) do not change any pair scale of that construction. A ratio between clusters has radial logarithm $0$ or $\pm\eta/2$. At a gap-one scalar denominator, the relevant radial coefficients are therefore $1\pm1/2$ and $2\pm1/2$, bounded away from zero. At a gap-two small mixed numerator they are $3\pm1/2$, also bounded away from zero. Consequently the complete pair factors satisfy the uniform scales

$$
\begin{array}{c|c|c}
\text{cluster gap}&|Q|\text{ scale}&\text{pair count}\\\hline
0&\eta^2|y_a-y_b|^2&5m^2-3m\\
1&\sigma\eta^{-2}&8m^2\\
2&\eta\sigma^{-2}&4m^2\\
3&\sigma^2&m^2.
\end{array}
\tag{8}
$$

Every scalar and vector factor of $K_M$ is included. The elementary grid estimate $\prod_{a<b}((b-a)/k)^2\ge e^{-Ck^2}$ then gives

$$
|c^M K_M(Z_{\rm ex})|
\ge e^{-CM^2}\eta^{-M}
\left(\frac\sigma\eta\right)^{2m^2}.
\tag{9}
$$

The $M$ exceptional angular variables have product volume at least $\eta^M e^{-CM\log(M+1)}$. Here the marked-root angles will remain independent coordinates on the trace section; the trace is enforced with the unmarked roots below. Thus the factor $\eta^{-M}$ in (9) is canceled by actual integration volume, not by dropping any coordinate.

## Exact real trace and retained root

Let $S$ be the sum of the $2m$ marked original-root angles, using the representatives near zero and $3\sigma$. Then

$$
S=3m\sigma+O(m\eta),\qquad a=-S/n.
\tag{10}
$$

Place the remaining $n$ original roots in a short interval centered at $a$, of fixed width $w=c\varepsilon\sigma$, where $c>0$ is a sufficiently small absolute constant. For large $N$ and $\eta\ll\sigma$, this interval lies strictly to the negative side of zero, is separated from zero by a positive multiple of $\varepsilon\sigma$, and remains inside $[-2\pi L,2\pi L]$.

Choose a centered ordered grid $q_j$ in that interval, with spacing comparable to $w/n$, and write the unmarked angles as

$$
\theta_j=a+q_j+d_j,\qquad
\sum_jq_j=0,\qquad
\sum_jd_j=0.
\tag{11}
$$

For $j<n$, take $d_j$ independently in intervals of width $cw/n^2$ centered at zero; set $d_n=-\sum_{j<n}d_j$. After decreasing $c$, all pair separations remain at least $cw|i-j|/n$, including those involving the last root. Equations (10)–(11) impose precisely

$$
\sum_{j=1}^n\theta_j+S=0.
\tag{12}
$$

No auxiliary angle or complex scalar shift enters this trace. The independent marked angles and $n-1$ independent $d_j$ parametrize a subset of the original section (3). The change of variables is linear up to the harmless dependence of $a$ on $S$; its induced coarea has no exponentially small rank factor. The unmarked-coordinate volume is at least $e^{-C_{\varepsilon,\sigma}N\log(N+1)}$. The fixed conversion between radians and $\xi$ changes only the constant in this bound.

On the unmarked interval the non-Haar factors of $Q$ stay uniformly away from zero and infinity. The grid bound therefore gives

$$
|c^nK_n(Z_{\rm core})|
\ge e^{-C_{\varepsilon,\sigma}N^2}.
\tag{13}
$$

For every core-exceptional pair, the core angle lies in a fixed negative interval separated from all relevant scalar or mixed numerator phases. In particular, its distance from the central exceptional phases is at least $c\varepsilon\sigma$, while the would-be gap-one and gap-two small factors are displaced by that same fixed amount. Compactness therefore supplies a positive lower bound for each complete cross factor, independent of $N$ and $\eta$:

$$
\prod_{z\in Z_{\rm core},\,w\in Z_{\rm ex}}|Q(z/w)|
\ge e^{-C_{\varepsilon,\sigma}N^2}.
\tag{14}
$$

The retained roots have not been integrated with a fictitious independent trace. Their dependence on the marked coordinates through $a$ is included in (12), and all their interactions remain in (13)–(14).

## Physical source and normalization

The actual regular source is

$$
R_N(Z)=\sum_{\ell\ge1}\frac{g_\ell}{\ell}p_\ell(Z)p_{-\ell}(Z).
\tag{15}
$$

The uniform physical coefficient bound is $\sum_\ell|g_\ell|e^{a\beta\ell}\le C_a/\beta^2$ on a spare source annulus; see [double-scalar-broad-contour.md](double-scalar-broad-contour.md). Every radius in the present integration set is either one or $b$, so

$$
|p_\ell(Z)p_{-\ell}(Z)|\le N^2e^{\eta\ell/2},
\qquad
|R_N(Z)|\le C_\beta N^2,
\qquad
|e^{R_N(Z)}|\ge e^{-C_\beta N^2}.
\tag{16}
$$

This keeps the full balance-dependent source at its actual configuration. The exact abelian division, if included, is a nonzero scalar with logarithm bounded at fixed $\beta$ and does not change the conclusion.

Combine (9), (13), (14), and (16), and integrate the constructed trace subset. The exceptional volume cancels $\eta^{-M}$, while the remaining volume and $r!D!$ cost only $O(N\log N)$. Absorbing those terms in $C_{\beta,\sigma,\varepsilon,L}N^2$ proves (6).

For the allowed polynomial regulator $\eta=\eta_*N^{-2}$ with fixed $\eta_*>0$, this becomes

$$
\boxed{
\log\mathcal V_{N,D}^{\rm tr}
\ge \frac{D^2}{4}\log N
-C_{\beta,\sigma,\varepsilon,L,\eta_*}N^2,
\qquad D=4\lfloor\varepsilon N\rfloor.
}
\tag{17}
$$

At every fixed temperature this exceeds an $O(N^2/\beta^2)$ action scale as $N\to\infty$. It also exceeds any regulator loss of order $D\log(1/\eta)$.

## Scope of the obstruction

The example lies on the same original-root trace chart used by the completed closed-mean current, uses only $D/2$ marked original roots, and includes the full exceptional kernel, all retained-root cross interactions, and $e^{R_N}$. The failure of a componentwise absolute estimate cannot therefore be attributed only to unrestricted marked-root phases, a lost Vandermonde, or a constant-source simplification.

The result concerns $B_N=1$. An additional filter requires its own lower bound on this subset and is not covered merely by the holomorphy of that filter. More importantly, (6) gives no lower bound for the signed $P_D$ combination, its grouped wall jump, or a core integral performed before taking absolute values. Those operations can cancel the large mass, as the known closed signed norm illustrates. The remaining growing-deficit problem is to preserve that cancellation on admissible closed cycles while producing a jointly holomorphic physical core output; sparse mark counting alone does not supply it.
