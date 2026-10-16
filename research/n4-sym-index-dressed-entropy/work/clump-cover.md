# Finite-grid clump cover

Date: 2026-10-17. A finite-grid majority-arc event has an exact signed representation whose chosen core occupies one full common interval. Every remaining occupancy restriction is imposed only on the external particles. The representation uses only coefficients $+1$ and $-1$, has at most $Mk$ interval types for a grid with $M$ cells and windows of $k$ cells, and retains at most $2h$ external particles when the original occupancy threshold is $N-h$.

More precisely, the shell between thresholds $N-h$ and $N-h+1$ uses only terms with $h\le H\le2h$ external particles. After the Weyl normalization and cell grouping, its total coefficient mass at fixed $H$ is bounded by a fixed grid constant times $M^H/H!$, independently of $N$. This is a combinatorial identity before integration. It supplies no estimate for the conditional core integral or for trace/center continuation.

## Grid event

Work on $\mathbb T=\mathbb R/\mathbb Z$. Fix integers $M,k$ with

$$
1\le k<M/3,
$$

and use the half-open cells and arcs

$$
C_j=[j/M,(j+1)/M),\qquad
I_j=\bigcup_{r=0}^{k-1}C_{j+r},\qquad j\in\mathbb Z/M\mathbb Z.
\tag{1}
$$

All indices below are cyclic. Half-open conventions give a pointwise identity even at grid endpoints. For $x=(x_1,\ldots,x_N)$ and an integer $0\le h<N/2$, define

$$
E_j^{(h)}=\left\{\#\{a:x_a\in I_j\}\ge N-h\right\},
\qquad U_h=\bigcup_jE_j^{(h)}.
\tag{2}
$$

If two arcs are active, their particle sets intersect because $N-2h>0$. Thus the active arcs are pairwise intersecting. A pairwise-intersecting family of arcs of length less than $1/3$ has a common lift to ordinary intervals and a nonempty common intersection: fix one arc of length $\ell$; every intersecting arc lies in its extension of total length $3\ell<1$, and interval Helly then applies. Since all endpoints lie on the grid, the active starting indices lie in a single cyclic block of span at most $k-1$.

## Minimal-cover identity

For a nonempty active set, order its indices in that short block. It has one more vertex than consecutive edges. A pair $j,j+d$, $1\le d\le k-1$, is such an edge exactly when both endpoint arcs are active and no intervening arc is active. Therefore

$$
\boxed{
\begin{aligned}
\mathbf1_{U_h}
={}&\sum_{j=0}^{M-1}\mathbf1_{E_j^{(h)}}\\
&-\sum_{j=0}^{M-1}\sum_{d=1}^{k-1}
\mathbf1_{E_j^{(h)}}\mathbf1_{E_{j+d}^{(h)}}
\prod_{r=1}^{d-1}\left(1-\mathbf1_{E_{j+r}^{(h)}}\right).
\end{aligned}
}
\tag{3}
$$

The empty active set contributes zero to both sides. There is no closing edge around the long complementary gap, since that gap is longer than $k-1$. Equation (3) is the ordinary inclusion–exclusion sum after cancellation over subsets with the same extreme arcs; it avoids an exponential number of grid-overlap terms.

For $d\ge1$, write

$$
J_{j,d}=I_j\cap I_{j+d}
=\bigcup_{r=d}^{k-1}C_{j+r}.
\tag{4}
$$

Every intermediate arc $I_{j+r}$, $0\le r\le d$, contains $J_{j,d}$. Its length is $(k-d)/M\ge1/M$. Thus every nonempty core interval occurring in (3) has a fixed positive grid width; no width tends to zero with $N$.

## External-only restrictions

For a single-arc term, partition configurations by exactly $H$ particles outside $I_j$. Its threshold is simply $0\le H\le h$, and the domain is

$$
I_j^{N-H}\times(\mathbb T\setminus I_j)^H.
\tag{5}
$$

For a pair term, declare **all** particles outside $J=J_{j,d}$ external, and denote them by $y_1,\ldots,y_H$. The remaining $N-H$ particles vary freely in $J$. Define

$$
q_r(y)=\#\{a:y_a\in I_{j+r}\},\qquad 0\le r\le d.
$$

The pair's external domain is exactly

$$
\begin{aligned}
Y_{j,d,H}^{(h)}=\{y\in(\mathbb T\setminus J)^H:;&
q_0(y),q_d(y)\ge H-h,\\
&q_r(y)\le H-h-1\quad(1\le r<d)\}.
\end{aligned}
\tag{6}
$$

There is no restriction on the core besides membership in $J^{N-H}$. The upper bound on the number of externals is

$$
\boxed{H\le2h.}
\tag{7}
$$

Indeed the particles outside $J=I_j\cap I_{j+d}$ are contained in the union of the two sets of particles outside the endpoint arcs, each of size at most $h$.

The annular count can be made more explicit. Let $\ell,r,o$ count particles in $I_j\setminus J$, $I_{j+d}\setminus J$, and outside $I_j\cup I_{j+d}$, respectively. Then

$$
H=\ell+r+o,\qquad r+o\le h,\qquad \ell+o\le h.
\tag{8}
$$

These fringe particles are external even though they belong to one endpoint arc. They cannot be absorbed into the common core. Moreover, if $d>1$, a nonzero domain in (6) necessarily has $H>h$: otherwise every intermediate arc is automatically active, contradicting the required inactivity.

The factor two is sharp for this common-core construction. For $h\ge1$, place $N-2h$ particles in $J$, $h$ particles in the first grid cell of $I_j$, and $h$ in the last grid cell of $I_{j+d}$, with $d\ge2$. Both endpoint windows meet the threshold, every intervening window misses both fringe groups, and exactly $2h$ particles lie outside $J$.

## Integral and normalization

Let $\Phi_N$ be any symmetric complex integrable density. A symmetric trace constraint may be retained in the integration measure; the identity is pointwise and does not require independent coordinates. Write its normalized integral as $N!^{-1}\int\Phi_N$. Choosing the $H$ external labels gives

$$
\frac1{N!}\binom NH=\frac1{H!(N-H)!}.
\tag{9}
$$

Consequently (3) gives the exact formula

$$
\begin{aligned}
\frac1{N!}\int\Phi_N\mathbf1_{U_h}
={}&\sum_j\sum_{H=0}^h\frac1{H!(N-H)!}
\int_{I_j^{N-H}\times(\mathbb T\setminus I_j)^H}\Phi_N\\
&-\sum_j\sum_{d=1}^{k-1}\sum_{H=0}^{2h}
\frac1{H!(N-H)!}
\int_{J_{j,d}^{N-H}\times Y_{j,d,H}^{(h)}}\Phi_N.
\end{aligned}
\tag{10}
$$

The chosen trace constraint is present in every integral on the right. Equation (10) introduces no further indicator on its core. Translating a chosen interval to a central chart, resolving the trace branches, or estimating the resulting affine core are separate operations.

Every external domain in (6) is an explicit union of products of the grid cells. If $\nu_c$ is the number of external particles in cell $C_c$, its conditions become finite integer inequalities:

$$
\sum_c\nu_c=H,\quad \nu_c=0\text{ for }C_c\subset J,\quad
\sum_{C_c\subset I_j}\nu_c,\quad
\sum_{C_c\subset I_{j+d}}\nu_c\ge H-h,
$$

$$
\sum_{C_c\subset I_{j+r}}\nu_c\le H-h-1\quad(1\le r<d).
\tag{11}
$$

After grouping the $H!/\prod_c\nu_c!$ external assignments with the same occupancy vector, their coefficient in (10) is

$$
\frac{\pm1}{(N-H)!\prod_c\nu_c!}.
\tag{12}
$$

Relative to the natural $1/(N-H)!$ normalization of a conditional core, the sum of absolute coefficients at fixed $H$ is at most

$$
\boxed{Mk\,\frac{M^H}{H!}.}
\tag{13}
$$

Here $\sum_{\sum\nu=H}1/\prod\nu!=M^H/H!$, and there are at most $M+M(k-1)=Mk$ interval types. Restricting the allowed profiles only lowers this bound. No factor involving $N!$ or $N^H$ remains after labels are normalized.

## Exact occupancy shell

Put $U_{-1}=\varnothing$ and define $S_h=U_h\setminus U_{h-1}$. Subtract (10) at consecutive thresholds. Every term with $H<h$ cancels:

* Single-arc terms with $H\le h-1$ have identical domains at both thresholds.
* For $d=1$ and $H\le h-1$, the endpoint inequalities in (6) are automatic at both thresholds, so the domains agree.
* For $d>1$ and $H\le h-1$, the intermediate inactivity condition is impossible at both thresholds, so both domains are empty.

Thus

$$
\boxed{
\mathbf1_{S_h}\text{ has an exact representation of the form (10) using only }
h\le H\le2h.
}
\tag{14}
$$

For each external cell profile, subtraction changes its coefficient to another element of $\{-1,0,1\}$; all conditions remain external-only. The bound (13) still applies, or one may use the conservative bound twice its right side. In particular the hierarchy has fixed-grid complexity $C^H$ after labels, and for shell $h$ this is at most $C^{2h}$ up to a fixed prefactor. If an analytic minor estimate is available only up to $H\le\kappa N$, apply this construction to shells $h\le\kappa N/2$.

## Width comparison

Let $\mathcal C(\delta,h)$ denote the continuously centered event that some arc of length $\delta$ contains at least $N-h$ particles. With $\ell=k/M$,

$$
\boxed{
\mathcal C(\ell-1/M,h)\subset U_h\subset\mathcal C(\ell,h).
}
\tag{15}
$$

For the first inclusion, move the left endpoint of the shorter arc backward to the preceding grid point; the extra length is at most one mesh. The second inclusion is immediate. More generally, one can choose the grid so that $\delta_1\le\ell-1/M$ and $\ell\le\delta_2$. The identity (10) is exact for the resulting **grid sector** $U_h$. It is not an equality between the continuously centered narrow-arc event and the wider grid event.

No signed integral inequality follows merely by enlarging an indicator's support. If an argument requires the original narrower sector, its difference from the grid sector must be retained. Likewise, for nested arcs $K\subset I$, the event with at most $h$ particles outside $K$ has the exact three-region decomposition

$$
\frac1{N!}\int\Phi_N\mathbf1_{\{\#\{a:x_a\notin K\}\le h\}}
=
\sum_{\substack{q,r\ge0\\q+r\le h}}
\frac1{(N-q-r)!q!r!}
\int_{K^{N-q-r}\times(I\setminus K)^q\times(\mathbb T\setminus I)^r}\Phi_N.
\tag{16}
$$

The integer $q$ is the annular-particle count. Replacing the core domain $K^{N-q-r}$ by a full power of $I$ while forgetting $q$ changes the sector or reintroduces an occupancy indicator on the core. Equations (6), (8), and (16) keep these particles explicit. This is the required distinction when two widths satisfy $\delta_1\ll\delta_2$.
