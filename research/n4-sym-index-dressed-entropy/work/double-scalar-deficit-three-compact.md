# Compact deficit-three current

Date: 2026-10-20. The complete fixed-deficit-three current on the common original-root chart has an exact decomposition into three broad three-auxiliary products, one marked inverse triple with a remaining broad auxiliary, and the two positive four-box axis chains. The correction has only one marked root and one potentially singular raw core moment. The full balanced four-box axis/core interaction has no first-layer central pole. Consequently the existing fixed-block signed estimate extends to this complete compact current, including analytic functions of finitely many normalized collective moments and the actual central polynomial filter. This is a compact relative-cycle result. It does not close the original-root endpoints or replace the full central integral by this chart. The new derivation awaits independent review.

The exact attached prescription is [double-scalar-attached-current.md](double-scalar-attached-current.md). The broad and strict-inner contours are those of [double-scalar-deficit-two-cycle.md](double-scalar-deficit-two-cycle.md) and [double-scalar-inverse-current.md](double-scalar-inverse-current.md). The common chart, signed boundary estimate, and collective calculus are [double-scalar-common-mean.md](double-scalar-common-mean.md), [squashed-boundary-light.md](squashed-boundary-light.md), and [double-scalar-filtered-deficit-two.md](double-scalar-filtered-deficit-two.md).

## Exact current

Use the scalar reference

$$
Q(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}{(1-tz)(1-t/z)(1-uz)(1-u/z)},\qquad
c=\frac{1-tu}{(1-t)(1-u)},
$$

$$
R_s=\operatorname*{Res}_{z=s}Q(z)\frac{dz}{z},\qquad
C_{3,s}=R_s^2Q(s^2),\qquad
C_{4,s}=R_s^3Q(s^2)^2Q(s^3),\quad s=t,u.
\tag{1}
$$

Keep $r$ original roots $V=(v_1,\ldots,v_r)$ frozen. For three auxiliaries set

$$
L_3(x_1,x_2,y;V)
=Q(x_1/x_2)Q(x_1/y)Q(x_2/y)
\prod_{j=1}^rQ(x_1/v_j)Q(x_2/v_j)Q(y/v_j)
F(V,x_1,x_2,y),
\tag{2}
$$

where $F$ is symmetric and holomorphic on the full configuration domains below and $d\mu(z)=dz/(2\pi iz)$. In particular $F=e^{R_N}B_N$ keeps the exact regular source, balance, and additional physical insertion.

Let $\Gamma_1$ enclose the first forward phase, $\Gamma_2$ the second forward phase, and $\Gamma_-$ the inverse phase. In additive coordinates, choose strict rectangles with

$$
\Delta_s+\overline R_1\Subset R_2,\qquad
\overline R_-\Subset\Delta_s+R_1,\qquad s=t,u.
\tag{3}
$$

The first rectangle contains all $sv_j$ and $v_j/s^2$. The inverse rectangle contains all $v_j/s$. Their radial heights are distinct fixed multiples of $\beta$ within the source annulus. The original-root and scalar radial spreads are smaller than every gap. Choose the angular widths small relative to the separation of the three phase arcs, with the $O(\beta)$ displacement of $3\Delta_s-1$ included in each strict margin. These are simultaneously the broad-contour and strict-inner inequalities in the cited deficit-two constructions. The same-phase product $\overline R_1^2$ contains no auxiliary scalar divisor. The full source is required on the filled domains, not merely on their boundaries.

Define

$$
A=\frac1{3!}\int_{\Gamma_1^3}L_3\,d\mu^3,\qquad
B=\frac1{2!}\int_{\Gamma_1^2\times\Gamma_2}L_3\,d\mu^3,\qquad
J=\frac1{2!}\int_{\Gamma_1^2\times\Gamma_-}L_3\,d\mu^3.
\tag{4}
$$

For $B$, expand the two $\Gamma_1$ variables first. For $J$, expand $y$ first. These residue orders are a proof device; the boundary products themselves are ordinary pole-free integrals.

For the inverse correction put

$$
\begin{aligned}
E={}&\sum_{j=1}^r\sum_{s=t,u}C_{3,s}
\prod_{k\ne j}Q\!\left(\frac{v_j}{sv_k}\right)
Q\!\left(\frac{v_j}{s^2v_k}\right)\\
&\quad\times\oint_{\Gamma_1}
Q\!\left(\frac{s x}{v_j}\right)Q\!\left(\frac{s^2x}{v_j}\right)
\prod_{k=1}^rQ(x/v_k)
F(V,v_j/s,v_j/s^2,x)\,d\mu(x).
\end{aligned}
\tag{5}
$$

Finally let the positive axis-four contribution be

$$
T_4=\sum_{j=1}^r\sum_{s=t,u}C_{4,s}
\prod_{k\ne j}\prod_{a=1}^3Q(s^av_j/v_k)
F(V,sv_j,s^2v_j,s^3v_j).
\tag{6}
$$

Then the complete attached current satisfies the pointwise meromorphic identity

$$
\boxed{\mathscr A_{3\mid r}[F](V)=c^3(A+B-J+E+T_4).}
\tag{7}
$$

Every source in (4)–(6) has exactly $r+3$ physical slots. The full fixed-deficit integrand is obtained by multiplying (7) by $c^r\mathscr Q_r(V)$, where $\mathscr Q_r=\prod_{i<j}Q(v_i/v_j)$. No exceptional pair factor has been omitted or divided out separately.

## Residue verification

Classify a positive attachment by the total degrees of its three nonroot contents.

* Three degree-one contents give either three two-box clusters or one fork and one two-box cluster. These are precisely $A$. The $3!$ label assignments cancel its prefactor. Repeated occupancy vanishes by $Q(1)=0$.
* Two degree-one contents and one degree-two content give a three-box axis plus a two-box cluster, or a single diagram $(3,1)$, $(2,2)$, or $(2,1,1)$. Denote their canonical sum by $T_{21}$.
* One content at each degree one, two, and three gives exactly the row and column in $T_4$.

Thus $\mathscr A_{3\mid r}/c^3=A+T_{21}+T_4$. In $B$, the nesting in (3) excludes inverse children of $y$ from the first two integrations. Their only poles are forward root attachments. The remaining $y$ integral has positive children and inverse-root poles. Its positive children give $T_{21}$, with the two label assignments canceled by $2!$.

In particular, the square is retained. After the two first-level boxes $tv_j,uv_j$ have been captured, $y=tu v_j$ is a genuine simple corner: two child poles are reduced to one by the single wheel zero $Q(y/v_j)$. In contrast, a mixed child with only one of its required parents has that pole canceled completely. The ordinary Young-corner recursion fixes the square coefficient; no extra growth-order factor is inserted.

Write $S$ for the inverse-root part of this expansion. Then

$$
B=T_{21}+S.
\tag{8}
$$

For $J$, the inner rectangle contains precisely $y=v_j/s$ while $x_1,x_2$ are on their boundaries. After this residue, each broad variable may take a forward root pole or an inverse child $v_j/(sq)$. Two forward choices give the same $S$. Mixed inverse children with $q\ne s$ vanish by $Q((tu)^{-1})=0$. Only $v_j/s^2$ remains. Both broad variables cannot occupy it, because of the double diagonal zero in their mutual pair factor. Once either variable takes this inverse child, the other can remain as the full broad integral in (5). The two choices cancel $2!$.

Both inverse residues have negative orientation relative to their forward residues. Their product is $+R_s^2Q(s^2)=C_{3,s}$. Therefore

$$
J=S+E.
\tag{9}
$$

Equations (8)–(9) prove (7). Possible additional poles of the remaining broad integral in (5) are already included in that integral; it is not replaced by only its forward residues. All statements are first made at generic separated roots and scalar parameters and then continued with the complete displayed grouping.

## Common chart and physical source

Set $r=N-3$ and use the original-root chart

$$
v_i=e^{2\pi i(c_0+\xi_i)},\qquad
\xi_i\in[-L,L],\qquad\sum_{i=1}^r\xi_i=0.
\tag{10}
$$

Its symmetric indicator multiplies all of (7), before marking a root. The three broad terms retain all $r$ signed core coordinates. In $E$ and $T_4$, expose the one original marked coordinate $a$, leaving $n=r-1=N-4$. The exact measure and Weyl coefficient are

$$
\frac r{\sqrt n}\,dc_0\,da\,dH_{n-1}(\xi),\qquad
\sum_{i=1}^n\xi_i+a=0,\qquad
\frac r{r!}=\frac1{n!}.
\tag{11}
$$

The marked coordinate remains in the original interval. Neither its descendants nor the free auxiliary enter this real trace. The relative ratio-dependent source makes the common-center integral one. Divide the whole expression by the same exact abelian factor $ce^{S_0}$ as in the lower-deficit current.

In $E$ the exceptional physical slots are $\{v_j,v_j/s,v_j/s^2,x\}$; in $T_4$ they are $\{v_j,sv_j,s^2v_j,s^3v_j\}$. Multiplication by $\mathscr Q_r$ and the full regular source gives all full supersymmetric cross interactions with the retained core and all interactions among these four slots. This is an exact factorization with one marked original root. It neither requires nor produces an external Vandermonde quotient.

The source annulus of $e^{R_N}$ admits all these configurations when the scalar radial regulators are sufficiently small compared with $\beta$. The fixed broad heights consume only a fixed part of that annulus. Keep a spare complex neighborhood for the core, mark, broad auxiliary, and one logarithmic color derivative. The underlying real chart is not complex-recentered when taking that derivative.

## Inverse triple with broad auxiliary

For fixed $x\in\Gamma_1$, the correction (5) is precisely the inverse-axis triple of the established deficit-two boundary calculation, with one extra full physical auxiliary in its source. The extra coupling to the retained core has a fixed scalar gap by the broad-contour construction. Its coupling to the marked inverse triple also has a fixed gap on $\Gamma_1$: all potentially approaching pole locations are either strictly inside that first rectangle or in a different phase arc. The same statement holds on the spare neighborhoods.

The only zero-normal core pole is therefore still the inverse triple's outgoing pole $v_k=v_j/s^3$. The exact balanced degree-one clearing identity and one-boundary-row determinant expansion in squashed-boundary-light apply unchanged. Their analytic cofactors now include the broad auxiliary weight. There remains one raw moment, integrated jointly with $a$, and one global color divided difference. The raw pole order at color confluence is at most two. The real FI coefficient of the mark is one, from (11).

The return divisor obeys precisely the same fixed scaled distance from the joint rectangle vertices as in the common-mean deficit-two statement. The additional broad coordinate has no trace coefficient and does not change this domain. Its coupling costs a fixed number of light flavors; it introduces neither another raw moment nor another marked-root integration. The signed joint low- and high-FI estimates thus apply, retaining all endpoint curtains.

## Four-box axis symbol

Let $K$ be the full supersymmetric elliptic pair factor, write $\Gamma=\Gamma_e(\cdot;p,q)$, and impose $tuw=pq$. For the axis color $s$ and the other scalar $h$, reflection gives

$$
\prod_{a=0}^{3}K(s^az)
=\frac{\Gamma(s^4z)\Gamma(hz)\Gamma(s/z)\Gamma(hs^{-3}/z)}
{\Gamma(z)\Gamma(hs^4z)\Gamma(s^{-3}/z)\Gamma(sh/z)}.
\tag{12}
$$

Here $z=v_j/v_k$ for a positive chain. For $z$ near the original compact-core ratio and scalar phases near the nontrivial cube root, all four numerator arguments have phase near $1/3$. The denominator arguments have phases near zero, $2/3$, zero, and $2/3$, respectively. The two central factors are

$$
\frac1{\Gamma(z)\Gamma(s^{-3}/z)}.
\tag{13}
$$

Their first layers are zeros at $z=1$ and $z=s^{-3}$, not poles. Every nonzero nome layer has the fixed-temperature normal separation used in the boundary-light analysis. Thus the four-box axis weight has a pole-free physical core tube with width proportional to $\beta$, uniformly as the scalar radial gaps vanish. In particular, a direct estimate of the unfused individual factors would obscure an exact cancellation needed for this conclusion.

Reflection expresses each reciprocal gamma in (12) as an ordinary gamma at the complementary argument. The resulting finite set of light factors satisfies the same quadratic upper-symbol estimate and finite-layer clearing argument as the fixed-margin compact theorem. Zeros of the weight cause no inverse-weight estimate. Tangential displacements on the compact interval cost at most $C(1+L^2/\beta^2)$ per retained coordinate. This establishes the ordinary analytic-core interface for $T_4$ without a raw Cauchy moment.

The scalar coefficient also has the required finite confluence order. Explicitly,

$$
A_{4,t}=c^4C_{4,t}
=-t^{-6}\frac{\prod_{j=1}^{4}(1-ut^j)}{(1-t^4)\prod_{j=0}^{3}(1-ut^{-j})},\qquad
A_{4,u}=A_{4,t}(u,t).
\tag{14}
$$

Near $t=u=s$ in the fixed cubic phase domain, its only color denominator is the simple factor $1-u/t$. The residues of the two terms are opposite, and their complete physical alphabets agree at confluence. Their sum is one divided difference of the full signed functionals. A logarithmic color derivative of a reciprocal-gamma zero is analytic; it does not create a core pole. Fixed scalar-return and nome margins control the remaining coefficient and its derivatives. The interpolation in logarithmic color parameters is taken within the same admissible phase neighborhood, including its scalar-return margin.

## Compact signed estimate

Retain the phase, nome, spare-width, and joint-vertex hypotheses of the common-mean deficit-two estimate. Apply (7) with the exact physical source and insertion one. Each broad term has three exceptional slots on fixed-gap contours and at most nine light flavors. The correction $E$ has the single raw/marked pair just established and one additional fixed-gap light insertion. The term $T_4$ has the ordinary analytic weight (12). Each term has at least two slots in phase arcs separated by a fixed angle from the core, so the physical mixed action supplies a negative linear-rank term of order $N/\beta^2$.

The real comparison replaces only the exceptional slots' small radial displacements. Their regular-source cost is $O(N/\beta)$; the finitely many exceptional mutual interactions cost $O(\beta^{-2})$. The signed light estimate retains the tangential allowance $CN L_1^2/\beta^2$. The finite coarea, marked-label, and global color-derivative factors cost rank polynomials. Consequently, for

$$
\mathcal M_N=\exp[(N^2-1)\mathcal F],\qquad
\mathcal F=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau},
$$

the complete compact current satisfies

$$
\boxed{
\log\left|\frac{I^{SU}_{N,D=3,\mathrm{com}}[1]}{\mathcal M_N}\right|
\le E_{3,N}:=-\frac{c_1N}{\beta^2}+\frac{CNL_1^2}{\beta^2}
+\frac{CN}{\beta}+CN\left(1+\log\frac1\beta\right)
+\frac C{\beta^2}+C\log\frac N\beta.
}
\tag{15}
$$

Choose $L_1$ small, then the fixed temperature small, and finally $N$ large. This is at most $-c_2N/\beta^2$. The constant absorbs the five-term sum. The estimate is uniform under the inherited one-sided regulator limit and color confluence in the stated admissible domain. The regulator may also be retained at $\delta_N=\delta_*N^{-2}$, at source cost $O(\beta^{-2})$.

## Collective insertion and filter

Let $\mathcal T_{3,N}$ be the complete normalized compact functional in (15). Take compact and exceptional source neighborhoods as in the filtered deficit-two theorem, now including the four-slot axis alphabets and the free auxiliary in (5). If $V$ is holomorphic there with $|V|\le e^{B_{\rm c}}$ on the compact neighborhoods and $|V|\le e^{B_{\rm e}}$ on the exceptional neighborhoods, the same proof gives

$$
\left|\mathcal T_{3,N}\!\left[\prod_{j=1}^NV(z_j/z_*)\right]\right|
\le e^{E_{3,N}}e^{NB_{\rm c}+4B_{\rm e}},\qquad z_*=e^{2\pi ic_0}.
\tag{16}
$$

Indeed, the broad terms have $N-3$ compact and three exceptional slots, and the marked terms have $N-4$ compact and four exceptional slots. The fixed derivatives in the one raw-moment estimate and the global color difference use Cauchy bounds on spare neighborhoods. Their numerator dependence is exactly the right side of (16), without an uncontrolled derivative norm.

For normalized collective observables $A_j=N^{-1}\sum_a\phi_j(z_a/z_*)$, define

$$
d_{N,j}=q_{{\rm c},j}+\frac4Nq_{{\rm e},j},\qquad
q_{{\rm c},j}=\sup_{\Omega_{\rm c}}|\phi_j|,\quad
q_{{\rm e},j}=\sup_{\Omega_{\rm e}}|\phi_j|.
\tag{17}
$$

The exponential generating insertion and the collective moment estimate yield, for $H$ analytic on $|a_j|\le r_j$ with $r_j>d_{N,j}$,

$$
|\mathcal T_{3,N}[H(A)]|
\le3^s e^{E_{3,N}}\|H\|_{\mathbf r}
\prod_{j=1}^s(1-d_{N,j}/r_j)^{-2}.
\tag{18}
$$

For $\phi_\pm=z^{\pm1}-1$, the actual normalized physical statistic is

$$
Q_N=1-(1+A_+)(1+A_-),\qquad
d_{N,\pm}\le C(L+\beta)+\frac CN.
\tag{19}
$$

With the same fixed small polydisk as in the deficit-two filter theorem, its actual central polynomial $C_K=1-D_K$ therefore obeys

$$
\boxed{
|\mathcal T_{3,N}[C_K(Q_N)]-\mathcal T_{3,N}[1]|
\le144e^{E_{3,N}}e^{-c_0K/2}.
}
\tag{20}
$$

This includes $K=\lceil\Lambda N^2/\beta^2\rceil$. No coefficient norm depending on the filter degree appears. The complete compact filtered deficit-three current has the same linear-rank exponential suppression as (15).

## Remaining cycle

Equation (7) is an exact compact interface at the next deficit. It retains the full exceptional interaction, exact physical source, common real trace, one marked root, and fixed-width signed analytic cofactors. Its only raw singularity is the already controlled one-sided inverse-triple return. The auxiliary factors in $A,B,J,E$ are closed contours, but the compact original-root chart has its inherited boundary. Neither (7) nor (20) identifies that chart with a closed original-root cycle.

The complete deficit-three fixed-root integrand still has genuine central-return divisors, even though the separate positive four-box axis weight (12) is regular there. In (7) these are represented by the inverse-triple correction with its remaining auxiliary. Integrating a second original root to an endpoint can therefore produce a logarithmic branch, as derived in [double-scalar-deficit-three-root-endpoint.md](double-scalar-deficit-three-root-endpoint.md). Such a branch is consistent with the jointly integrated signed estimate: a pointwise holomorphic source in the marked root was never asserted for the unintegrated raw term.

The sparse and diffuse complement, growing deficit, mixed external-wall currents, and endpoint recollection needed for a global closed-cycle theorem remain outside this result. This fixed-deficit construction does not provide a bound by merely substituting a growing number of marks into the one-mark estimate.
