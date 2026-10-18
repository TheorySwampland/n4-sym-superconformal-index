# Scalar cycle in an exterior layer

Date: 2026-10-18. The exact cycle continuation of [scalar-cycle.md](scalar-cycle.md) has two useful estimates at scalar radius $e^{c/N}$: every collection of cycles resonant at one fixed scalar root changes the regular action by only $O_\beta(N)$, and the complete absolute scalar cycle-weight sum also costs only $O_c(N)$. Neither estimate controls the analytic cycle remainder. An explicit Fourier multiplier shows why that remainder cannot be bounded by the unshifted Fourier norm with the same linear cost. The missing interface is a sharp continuation estimate for the summed physical remainder, with its compact cover boundaries retained. These new deductions await independent review.

## Resonant orbit

Use the regular exponent and exact orbit operator of scalar-cycle.md:

$$
R_N(t,u)=\sum_{m\ge1}\frac{(1-t^m)h_m(t)}m p_m(u)p_{-m}(u),
\qquad
S_m^{(\ell)}(t)=\sum_{j=0}^{\ell-1}t^{jm}.
\tag{1}
$$

Fix the transverse fugacities in a compact analytic chamber. There are $\eta>0$ and $C_\beta<\infty$ such that $|h_m(t)|\le C_\beta e^{-\eta m}$ for $t$ in a fixed neighborhood of the scalar unit circle. Choose $c>0$ with $4c<\eta$. Let $\zeta$ be a fixed root of unity and put

$$
t=\zeta e^{a/N},\qquad |a|\le c.
\tag{2}
$$

Take disjoint orbit cycles of lengths $\ell_1,\ldots,\ell_k$ satisfying $\zeta^{\ell_j}=1$. Their centers $v_j$ and the $r=N-D$ spectator variables $U$ initially lie on the unit circle, where $D=\sum_j\ell_j$. Put

$$
W_{\pm m}=\sum_{j=1}^k v_j^{\pm m}S_{\pm m}^{(\ell_j)}(t),
\qquad T_{\pm m}=p_{\pm m}(U).
$$

The exact action difference is

$$
R_N(t;\text{orbit},U)-R_r(t,U)
=\sum_{m\ge1}\frac{h_m(t)}m(1-t^m)
\left[W_mT_{-m}+W_{-m}T_m+W_mW_{-m}\right].
\tag{3}
$$

Resonance gives

$$
(1-t^m)S_m^{(\ell_j)}=1-e^{a\ell_jm/N},
\qquad
|1-e^{a\ell_jm/N}|
\le\frac{|a|\ell_jm}{N}e^{cm}.
\tag{4}
$$

Also $S_{-m}^{(\ell)}=t^{-(\ell-1)m}S_m^{(\ell)}$. Consequently $|W_{\pm m}|\le De^{cm}$, while multiplication by $1-t^m$ improves these bounds to $C|a|mDe^{2cm}/N$. Since $|T_{\pm m}|\le r$, summation in (3) proves

$$
\boxed{
|R_N(t;\text{orbit},U)-R_r(t,U)|
\le C_\beta |a|\frac{D(2r+D)}N
\le C_\beta cN.
}
\tag{5}
$$

The same proof on a fixed smaller spectator annulus shows that the cross term in (3) is an analytic one-body insertion with logarithmic norm at most $C_\beta |a|D/N$. The orbit-only scalar costs at most $C_\beta |a|D^2/N$. The estimates are independent of the number and lengths of the resonant cycles. In particular, they retain a rank-$N-d$ spectator functional after one length-$d$ cycle, rather than replacing it by the maximal scalar-root residue.

For one orbit of arbitrary length $\ell\le N$, resonance is unnecessary for the weaker bound $O_\beta(N)$. Indeed, $|(1-t^m)S_m^{(\ell)}|=|1-t^{\ell m}|\le2e^{cm}$, and (3) then costs at most $C_\beta(r+\ell)$. With several nonresonant cycles this argument pays once per cycle; the uniform multiple-cycle improvement in (5) uses their common resonance.

If the retained spectator functional has a sharp bound with these bounded analytic insertions, its orbit sector therefore has exponent at most $r^2P_\beta+O_\beta(N)\le N^2P_\beta+O_\beta(N)$ when $P_\beta>0$. This is conditional on the spectator estimate. At an exterior scalar point, that spectator functional is itself continued; (5) alone is not an induction proving its bound.

## Scalar cycle weight

Now take $|t|=R_N=e^{c/N}$ with real $c>0$. For every $\ell\ge1$,

$$
|1-t^\ell|\ge R_N^\ell-1\ge\frac{c\ell}{N}.
\tag{6}
$$

The absolute permutation-cycle weight, with the original Weyl factor, satisfies

$$
\begin{aligned}
\mathscr W_N(t)
&:=\frac1{N!}\sum_{\sigma\in S_N}
\prod_{C\in\sigma}|1-t^{|C|}|^{-1}\\
&=[s^N]\exp\left(\sum_{\ell\ge1}
\frac{s^\ell}{\ell|1-t^\ell|}\right)\\
&\le\exp\left(\frac N c\sum_{\ell\ge1}\frac1{\ell^2}\right)
=\exp\left(\frac{\pi^2N}{6c}\right).
\end{aligned}
\tag{7}
$$

The coefficient bound uses a series with nonnegative coefficients and evaluates it at $s=1$. In addition,

$$
|(t;t)_N|\le(1+e^c)^N,
\qquad |t^{-N(N-1)/2}|\le1.
\tag{8}
$$

Thus full scalar normalization and absolute cycle counting together cost only $e^{C_cN}$. They do not force an $N\log N$ loss. The $SU(N)$ scalar normalization removes the factor $1-t$; near a fixed $\zeta\ne1$ this changes the bound by a fixed constant.

Equation (7) bounds the scalar weights only. It does not replace a cycle's analytic numerator by its orbit evaluation, and therefore does not bound the full continued index.

## Analytic remainder

For a balanced cycle Fourier vector $n=(n_1,\ldots,n_\ell)$, let

$$
A(n)=\max_{0\le j\le\ell}\sum_{i=1}^j n_i,
\qquad E(n)=\sum_{i=1}^\ell(i-1)n_i.
$$

The exact decomposition from scalar-cycle.md is

$$
\mathcal C_{\ell,t}F
=\frac{\mathcal E_{\ell,t}F}{1-t^\ell}
+\mathcal B_{\ell,t}F,
\qquad
\mathcal B_{\ell,t}(u^n)
=-t^{E(n)}\sum_{j=0}^{A(n)-1}t^{\ell j}.
\tag{9}
$$

Take $\ell=N$ along ranks with $\zeta^N=1$, and choose $n=(H,-H,0,\ldots,0)$ with integer $H\ge1$. At $t=\zeta e^{c/N}$,

$$
\mathcal B_{N,t}(u^n)
=-t^{-H}\frac{1-t^{NH}}{1-t^N},
$$

$$
\boxed{
\log|\mathcal B_{N,t}(u^n)|
=c(1-1/N)H+O_c(1).
}
\tag{10}
$$

The input monomial has Fourier coefficient norm one. For $H\asymp N^2$, the multiplier has a genuine $N^2$ exponential cost. A scalar normalization cannot uniformly turn this into an $e^{O(N)}$ operator bound: on this exterior circle,

$$
\frac{c^N N!}{N^N}
\le |(t;t)_N|\le(1+e^c)^N,
\tag{11}
$$

where the lower bound again follows from (6). Both logarithms have size $O_c(N)$.

This example concerns the cycle operator, not an isolated term known to dominate the physical source. Its analytic Fourier decay can absorb (10) when $c$ is smaller than the source's gauge annulus width. The available absolute estimate for the physical source on that thicker annulus, however, has an unsharp $C_\beta N^2$ exponent. It does not retain the exact $N^2P_\beta+O_\beta(N)$ rate. The missing estimate must exploit the actual source or cancellation in the summed cycle remainder.

## Compact continuation interface

The finite-minor identity of [scalar-border.md](scalar-border.md) suggests where such cancellation could be kept. In a sparse cell with $h$ original external coordinates, the principal intersection retains at least $N-3h$ core coordinates, and every approaching scalar entry lies in a border of order at most $2h$. The central core's scalar phase separation persists through a small exterior displacement. An exterior continuation acting only on the at most $3h$ external and marked coordinates would move orbit radii by at most $O(ch/N)$ and would leave a large principal core available for its sharp compact estimate.

There is a specific unresolved step. The actual cover cells have interval endpoints and occupancy conditions. They are not analytic test functions on closed gauge circles, whereas (9) is a closed-circle identity. Continuing each restricted cell separately can produce endpoint contributions and artificial singularities, which cancel only after the appropriate neighboring cells are recombined. The interior estimate $(1-|t|)^{-2h}$ is a bound on actual scalar entries; replacing it by $(|t|-1)^{-2h}$ estimates an exterior real-contour integral and does not identify that integral with the continued interior functional.

A sufficient new interface would combine these cell boundary contributions, apply a finite continuation to the entire border, and retain its large principal core and original mixed action. Its norm would need the original sparse coercivity plus at most $O_\beta(N)$ overall loss. Equivalently, one could prove the same estimate directly for the summed physical $\mathcal B$ functional. Equations (5)–(8) settle the resonant orbit action and scalar counting parts of that program; they leave this local closed-contour interface open. They also give no lower bound or noncancellation theorem for the retained rank-$N-d$ contribution.
