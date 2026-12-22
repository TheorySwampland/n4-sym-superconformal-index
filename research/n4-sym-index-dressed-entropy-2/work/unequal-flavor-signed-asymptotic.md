# Signed asymptotic for a macroscopic flavor row

Date: 2026-10-28. Seventh analytic batch. Status: evaluated complete signed flavor multiplicity in the inherited ordinary-onset and high-density scalar-dressed region, awaiting independent review. No previously uncontrolled intensive-charge region, finite-benchmark lower bound, or counterexample is established. No numerical study was used.

The actual virtual flavor multiplicities with one macroscopic long row and two equal macroscopic shorter rows have the full gravitational exponential rate in the controlled high-density scalar-dressed region. At its onset, one of two neighboring first-row lengths has magnitude at least $c_sN^{-5}e^{(N^2-1)S_0}$. Beyond the onset, a complete scalar-root filter gives a lower bound of size $c_{s,d}N^{-4}e^{((N-d)^2-1)S_0}$ inside every fixed first-row window, for a fixed selected root order $d$. The filter retains all other roots and the scalar polynomial contribution before the coefficient lower bound is taken.

This is a direct estimate of the complete signed multiplicity, not multiplication or transport of the equal-charge rectangular anchor. The additional Weyl insertion has a nonzero quadratic transverse Gaussian moment. Nevertheless, the full signed-contour input is inherited at the same high-density charge region where the original index rates were already known. The new representation asymptotic does not extend that input to the finite dressed benchmark or to a new index equality region.

## Input and target

The [entry](../ENTRY.md) and [current report](../output/report.md) were reread in full. The Markdown style skill is applied. The source authority and original $SU(N)$ four-charge completion remain those of the [specified problem](../input/81-n4-sym-index-dressed-entropy.md).

The analytic inputs are the full-source two-chart amplitude and phase gap of the pinned [quantitative core coefficient theorem](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/quantitative-core-coefficient.md), and the complete root filter and polynomial suppression in the pinned [scalar-dressed region theorem](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/scalar-dressed-region.md). Their endpoint and retained-rank interfaces are [scalar-endpoint-amplitude.md](../../n4-sym-index-dressed-entropy/work/scalar-endpoint-amplitude.md) and [scalar-retained-residue.md](../../n4-sym-index-dressed-entropy/work/scalar-retained-residue.md). They are used at the recorded evidence status of the input-pinned old unit, without rechecking their unchanged gauge-contour proofs.

For every sufficiently large fixed real $s>1$, define

\[
B=\frac{s^3-s}{2},\qquad
a_0=\frac{s^3}{2},\qquad
\beta=\frac\pi{\sqrt{(s+1)(3s-1)}},
\]
\[
S_0=\frac\pi2(s-1)\sqrt{(s+1)(3s-1)},
\qquad
\alpha_0=(a_0,B,B,0).
\tag{1}
\]

These are fixed intensive parameters before $N\to\infty$. The comparison satisfies

\[
\widehat s_{\rm dress}(a_0+a,B,B,0)=S_0
\qquad(a\ge0).
\tag{2}
\]

Write $n=N^2$, $L=n-1$. For the exact flavor expansion

\[
\mathcal I_N(x_1,x_2,x_3,p)
=\sum_{\lambda,v}m_N(\lambda,v)s_\lambda(x_1,x_2,x_3)p^v,
\tag{3}
\]

the target is $m_N((A,k,k),0)$ with $A-k=\Theta(n)$ and $k=\Theta(n)$. The coefficients in (3) are virtual multiplicities of the full physical index, including all balanced derivative sectors and the traceless adjoint factor.

## Onset coefficient

Let $A_N$ and $k_N$ be nearest integers to $La_0$ and $LB$, respectively. There are positive constants $c_s,C_s$ such that, for every sufficiently large integer rank,

\[
\boxed{
c_sN^{-5}e^{LS_0}
\le\max_{q=0,1}|m_N((A_N+q,k_N,k_N),0)|
\le C_sN^{-5}e^{LS_0}.
}
\tag{4}
\]

Both candidate partitions are dominant for large $N$, since $(a_0-B)n=(s/2)n$. Thus (4) is a family of actual macroscopic nonrectangular flavor representations. It holds through all integer ranks; which first-row length avoids the two-chart cancellation may depend on rank.

The proof also applies on a compact part of the inherited unequal-core path where the last two radii and charges coincide and the first radius is strictly smaller. Formula (1) gives an explicit unequal onset family and suffices for the dressed continuation below.

## Exact residual Weyl insertion

Put

\[
D(x)=\prod_{i<j}(1-x_j/x_i).
\tag{5}
\]

The exact flavor formula is

\[
m_N((A,k,k),0)
=[x_1^Ax_2^kx_3^kp^0]D(x)\mathcal I_N(x,p).
\tag{6}
\]

Use the legal onset contour with $b_2=b_3=b_p=\beta$ and $b_1=\beta/n$. The slight inward first-radius displacement is precisely the one allowed by the imported onset amplitude. The index, the target monomial, and the contour are invariant under exchanging $x_2,x_3$. Averaging (5) over that exchange therefore replaces it exactly by

\[
\boxed{
D_{23}(x)
=(1-x_2/x_1)(1-x_3/x_1)
\left(1-\frac{x_3/x_2+x_2/x_3}{2}\right).
}
\tag{7}
\]

Since $|x_2|=|x_3|$, the final factor is $1-\cos(\theta_2-\theta_3)$. The first two factors retain their complex values and their unequal radii. This is not an absolute-value substitution for the signed gauge integral.

Let $x_*$ denote the formal maximum in one of the two complete phase charts. Its last two electric coordinates coincide by symmetry and uniqueness. Write

\[
R=\frac{x_{2,*}}{x_{1,*}},\qquad
e_-=(0,1,-1,0)/\sqrt2,
\qquad He_-=h_-e_-.
\tag{8}
\]

Here $H$ is the full four-dimensional negative complex phase Hessian. The $2\leftrightarrow3$ symmetry gives the displayed eigenspace, and $\operatorname{Re}h_->0$. At the boundary value, $|R|=e^{-\beta}<1$, so $1-R\ne0$. The inward regulator changes these quantities by $O_s(n^{-1})$.

On the scaled phase neighborhood $\theta=\theta_*+L^{-1/2}u$, equation (7) gives

\[
D_{23}(x)
=L^{-1}(1-R)^2\frac{(u_2-u_3)^2}{2}
+O_s\!\left(L^{-3/2}(1+|u|)^4\right).
\tag{9}
\]

The error is used on bounded growing Gaussian neighborhoods; the remaining region has the imported strict phase gap. At every fixed $s$, the nonzero factor $(1-R)^2$ is independent of rank.

The complete complex Gaussian moment is

\[
\boxed{
\int_{\mathbb R^4}\frac{(u_2-u_3)^2}{2}
e^{-u^THu/2}\,du
=h_-^{-1}(2\pi)^2(\det H)^{-1/2}.
}
\tag{10}
\]

Indeed, $(u_2-u_3)/\sqrt2$ is the independent $e_-$ coordinate. Its normalized Gaussian second moment is $h_-^{-1}$. The square-root branch is the continuous Gaussian branch of the imported full-contour theorem.

The ratio of the modulus of this moment to its real-Gaussian absolute majorant is

\[
\kappa_{4,23}
=\frac{\operatorname{Re}h_-}{|h_-|}
\left(\frac{\det\operatorname{Re}H}{|\det H|}\right)^{1/2}
=\frac{3\sqrt3}{8}+O(\beta)>0.
\tag{11}
\]

The last equality uses the electric Hessian phase $\pi/6+O(\beta)$ and the four-dimensional ratio $3/4+O(\beta)$ from the imported amplitude. The pointwise source error is exponentially small in $1/\beta$ and can be made smaller than this fixed margin. Because (7) vanishes quadratically on the equal-transverse phase diagonal, that error has the same $L^{-1}$ Gaussian suppression; no derivative estimate of the source error is needed.

## Two-chart evaluation

The imported signed amplitude is

\[
\mathcal I_N(e^{-b_N+i\theta})
=N e^{L\mathcal F(\theta;b_N)}(1+r_N(\theta)),
\qquad
|r_N|\le\varepsilon_\beta+C_s e^{-c_sN},
\tag{12}
\]

with $\varepsilon_\beta=O(e^{-\gamma/\beta})$, on both surviving charts. The phase complement has a strict $n$-scale gap. Insert (7) into the actual four-variable Cauchy integral, use (9)–(11), and keep the conjugate chart. For $a=(A_N+q,k_N,k_N,0)$, $q=0,1$, this gives

\[
\begin{aligned}
m_N((A_N+q,k_N,k_N),0)
={}&\frac{2NL^{-3}}{(2\pi)^2}
e^{LP(b_N)+b_N\cdot a}|B_{4,N}|\\
&\times\left[
\cos\Phi_{N,q}
+O\!\left(\frac{\varepsilon_\beta}{\kappa_{4,23}}\right)
+o_s(1)\right],
\end{aligned}
\tag{13}
\]

where

\[
B_{4,N}=(1-R_N)^2h_{-,N}^{-1}(\det H_N)^{-1/2}\ne0.
\tag{14}
\]

The bounded rounding offsets and the $O(n^{-1})$ first-radius displacement give

\[
LP(b_N)+b_N\cdot a=LS_0+O_s(1).
\tag{15}
\]

The only phase change between the two candidates in (13) is

\[
\Phi_{N,1}-\Phi_{N,0}=-\theta_{1,*}(b_N).
\]

This angle stays near $-2\pi/3$ for sufficiently large $s$. The elementary inequality

\[
\max\{|\cos\phi|,|\cos(\phi-\vartheta)|\}
\ge\sqrt{\frac{1-|\cos\vartheta|}{2}}
\tag{16}
\]

therefore has a fixed positive right side. First choose the small temperature so that the fixed error in (13) is smaller than that margin, and then take $N$ large. Since $NL^{-3}\asymp N^{-5}$, equations (13)–(16) prove (4). This evaluates the full signed character coefficient; no positive character term or fine derivative sector has been selected.

## Transverse root amplitude

For the strictly dressed lower, first take an onset whose maximizing scalar phase $\zeta$ has fixed order $d$. This includes every sufficiently large integer $s$, with

\[
\zeta=e^{2\pi i(s-1)/(3s-1)},\qquad
d=\frac{3s-1}{\gcd(s-1,2)}.
\tag{17}
\]

Let $r=N-d$, $L_r=r^2-1$, and $k_N$ be nearest to $L_rB$. The complete endpoint construction uses

\[
J_r(t)=t^{r(r-1)/2}I_{U(r)}(t),\qquad
\sum_r\upsilon^rQ_r(t)
=\frac{\sum_r\upsilon^rJ_r(t)}{(-\upsilon;t)_\infty},
\qquad
\widehat Q_r=I_{U(1)}^{-1}Q_r.
\tag{18}
\]

The symbol $\upsilon$ is a formal rank marker. The last multiplication is made before transverse extraction and restores the complete original SU subtraction. Define the actual inserted endpoint coefficient

\[
\mathfrak Q_{r,k}(t)
=[x_2^kx_3^kp^0]D(t,x_2,x_3)\widehat Q_r(t,x_2,x_3,p).
\tag{19}
\]

The same exact $2\leftrightarrow3$ averaging gives (7). On the fixed scalar slice $t=\zeta$, only one complete transverse saddle remains. Let $H_3$ be its three-dimensional negative phase Hessian, with antisymmetric electric eigenvalue $h_{3,-}$. Its new moment is

\[
\int_{\mathbb R^3}\frac{(u_2-u_3)^2}{2}
e^{-u^TH_3u/2}\,du
=h_{3,-}^{-1}(2\pi)^{3/2}(\det H_3)^{-1/2}.
\tag{20}
\]

The weighted phase margin is

\[
\kappa_{3,23}
=\frac{\operatorname{Re}h_{3,-}}{|h_{3,-}|}
\left(\frac{\det\operatorname{Re}H_3}{|\det H_3|}\right)^{1/2}
=\left(\frac{\sqrt3}{2}\right)^{5/2}+O(\beta)>0.
\tag{21}
\]

The complete inward comparison of $\widehat Q_r$ with $t^{r(r-1)/2}I_{SU(r)}$ has error $N^{O(1)}e^{-cN}$ relative to its uninserted exponential scale. Multiplying by the fixed Laurent polynomial $D$ preserves this error bound. The new Gaussian amplitude has only the additional factor $L_r^{-1}$, so the error remains negligible.

The endpoint transfer is also unchanged at the exponential scale. Multiplying (19) by $t^2$ clears its possible scalar negative powers. The resulting fixed-transverse coefficient has degree $O_s(N^3)$ and obeys the same sharp inward interval upper bound. The recorded short-interval polynomial estimate transfers it to $t=\zeta$ with error $N^{O(1)}e^{-cN}$, smaller than the new $r^{-4}$ amplitude. Equations (20)–(21) therefore prove

\[
\boxed{
|\mathfrak Q_{N-d,k_N}(\zeta)|
\ge c_{s,d}N^{-4}
\exp\!\left[((N-d)^2-1)S_0\right].
}
\tag{22}
\]

The harmless bounded rounding cost is included in $c_{s,d}$. This is the endpoint value after complete source and transverse extraction; it is not the absolute norm of an individual Hall–Littlewood or Schur term.

## Completed dressed filter

Fix $a>0$ and a sufficiently small original window width $\epsilon>0$. For the scalar sequence

\[
f_N(A)=m_N((A,k_N,k_N),0),
\]

choose $K_N,M_N$ with $M_N\asymp\epsilon n$ and

\[
K_N+M_N/2=(a_0+a)n+O(1),\qquad
[K_N,K_N+M_N]\subset
\{A:|A/n-(a_0+a)|<\epsilon\}.
\tag{23}
\]

All partitions in this interval are dominant for large rank. Apply the complete scalar filter

\[
\mathcal L_N(f_N)
=2^{-M_N}\sum_{j=0}^{M_N}
\binom{M_N}{j}\zeta^{K_N+j}f_N(K_N+j).
\tag{24}
\]

Its absolute coefficient weights sum to one. The exact scalar function being filtered is

\[
C_N^D(t)
=[x_2^{k_N}x_3^{k_N}p^0]
D(t,x_2,x_3)I_N(t,x_2,x_3,p).
\tag{25}
\]

The simple-pole term with rank deficit $d$ in the exact scalar rank convolution contributes

\[
A_N^{\rm fl}
=\frac{\zeta^{-N(N-1)/2+d(d-1)/2}}{d^2}
\mathfrak Q_{N-d,k_N}(\zeta).
\tag{26}
\]

The completed filter satisfies

\[
\boxed{\mathcal L_N(f_N)=A_N^{\rm fl}(1+o(1)).}
\tag{27}
\]

Here is why the full signed error proof applies to (25), beyond the new lower amplitude (22).

* Multiplication by $D$ commutes with the exact rank convolution. It creates no additional pole on the scalar unit circle. Its possible pole at $t=0$ affects no positive macroscopic scalar coefficient. The leading rank-deficit-$d$ term is still a simple pole and acquires precisely the endpoint factor in (26).
* Every higher Laurent term retains the same rank deficit, while its scalar derivatives of $D$ have at most polynomial cost per derivative on the endpoint disks. The imported $e^{-cN}$ rank loss absorbs the extra $N^2$ relative cost of the smaller amplitude (22). The other-root filter penalty and its uniform root-order bounds are likewise unchanged by a fixed Laurent multiplier bounded on the full transverse torus.
* For the scalar polynomial contribution, the exact outer-contour identity still uses the complete function (25). The multiplier $D$ is uniformly bounded on both contour scales used in the inherited proof: $|t|=e^{c/N}$ for the high-deficit tail and a fixed outer annulus for the finitely many retained deficits. It neither changes the physical exponential pressure nor the fixed positive outward displacement $a$. The first contour has a strict linear-rank margin after choosing the deficit cutoff; the second has a strict $n$-scale margin. Both dominate the polynomial factor $N^{-4}$ in (22).

Thus the entire signed polynomial part and every unselected scalar root are included in the $o(1)$ of (27). A single residue is not being declared to be the original coefficient.

Combining (22), (24), and (27) gives the all-rank window witness

\[
\boxed{
\max_{K_N\le A\le K_N+M_N}
|m_N((A,k_N,k_N),0)|
\ge c_{s,d}'N^{-4}
e^{((N-d)^2-1)S_0}.
}
\tag{28}
\]

The short rows obey $k_N/n\to B$ and the first-row excess obeys $(A-k_N)/n\to s/2+a$ as the window shrinks. Positive macroscopic determinant depth and long first-row excess are both retained.

The exact Weyl difference bounds each multiplicity above by six nearby original physical coefficients. The inherited original upper rate on this dressed region is $S_0$. Therefore (28) has the matching upper rate and proves

\[
\boxed{
\lim_{\epsilon\downarrow0}\liminf_N\frac1n
\log\!\left(1+
\sum_{\substack{|A/n-(a_0+a)|<\epsilon\\
|k/n-B|<\epsilon}}
|m_N((A,k,k),0)|\right)
=S_0,
}
\tag{29}
\]

with the same equality for the rank limsup. All summands in this displayed family are actual physical signed multiplicities.

For a nonrational maximizing scalar phase, choose nearby fixed rational-phase onsets before taking the rank limit. Their phases are dense because $\theta_1^*(s)=2\pi(s-1)/(3s-1)$ has nonzero derivative. Each requested window contains a sufficiently small window around one such fixed nearby point, with the outward displacement adjusted to keep the first intensive charge fixed. Continuity of $B(s)$ and $S_0(s)$ then gives (29) for every sufficiently large fixed real $s$. No rank/root-order interchange is made.

## Why the first row alone does not reach a new density

The companion [long-row calculation](long-row-character-asymptotic.md) gives a separate exact test of an algebraic stabilization shortcut. For $k\ge0$, $v\ge-k$,

\[
\sum_{L\ge0}m_N((k+L,k,k),v)x^L
=\frac{Q_{N;k,v}(x)}{\prod_{j=2}^N(1-x^j)}.
\tag{30}
\]

In the macroscopic regime its integral numerator has degree $N(2k+v)$ and leading coefficient one. The unique eventual quasipolynomial begins exactly at

\[
L=N(2k+v)-\frac{N(N+1)}2+2.
\tag{31}
\]

The final preceding discrepancy is $(-1)^{N-1}$. For $k=\Theta(N^2)$ and $v\ge-k$, the onset (31) is cubic. Thus fixed-rank eventual row behavior cannot be used as an exact stabilization theorem at the required quadratic row excess. The companion explicitly leaves approximate quadratic-scale entropy behavior open; its unit endpoint discrepancy is outside the fixed-intensive regime and has zero entropy.

The Toeplitz-minor investigation in [unequal-flavor-determinant.md](unequal-flavor-determinant.md) keeps the same physical source signs in a different representation. For $\lambda=(r+k,k,k)$ at spin zero, its winding sum has the exact finite range

\[
-\min\!\left(k,\left\lfloor\frac{r+k}{2}\right\rfloor\right)
\le w\le k.
\tag{32}
\]

At positive macroscopic determinant depth this still permits order-$n$ windings; taking the first row large does not select one term. Every angular mode remains in their gauge-dependent $3\times3$ minors.

That companion also evaluates a complete signed symbol entry at the strict physical radii $p=q=1/4$. At the central gauge point and Fourier degree $2(N^2-1)$, its positive one-saddle asymptotic has rate at least $2\log(10/9)$ below the rate $3\log3-2\log2$ predicted by every fixed normal-jet approximation. Thus a fixed-symbol or fixed-jet determinant asymptotic fails exponentially in an actual all-mode entry. The central point has Haar measure zero, so this is neither a lower nor an upper bound for the gauge-averaged minor or for a physical multiplicity. A uniform completed gauge/source estimate is still needed at an uncontrolled density.

## Boundary of the result

Equations (4) and (29) evaluate a complete signed nonrectangular flavor family, including the genuinely dressed side of the controlled high-density onset. Their noncancellation mechanism is the nonzero residual Weyl Gaussian together with either neighboring first-row phases or the completed scalar-root filter. It does not use a dimension lower bound, a positive Green Gram, a parity untwist, or omission of derivative sectors.

The region of full-index contour control is inherited. In particular, $s=2$, which gives the transverse benchmark charge $B=3$, is not licensed by the sufficiently-large-$s$ hypothesis. The finite dressed benchmark and other previously uncontrolled unequal-electric densities remain outside the proved estimate. Extending (29) there requires a new signed full-source amplitude or a uniform completed determinant estimate; the long first row and the exact quasipolynomial tail do not provide it by themselves.
