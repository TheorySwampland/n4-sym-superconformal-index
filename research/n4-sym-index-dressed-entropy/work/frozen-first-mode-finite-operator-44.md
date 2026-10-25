# Finite bath operator with the physical first mode retained

Date: 2026-10-25. Batch 44, baseline `3ee47cb`. The exploration entry was reread in full. Keeping the physical first mode exact and Taylor-expanding only the complete higher-mode bath gives a finite operator for the entire signed index, with no discarded auxiliary tail. The native cutoff remains $D_N=348N^2$. At the actual point the error is at most

$$
\boxed{41\exp\left(64+67N-\frac{17}{5}N^2\right).}
$$

The same finite operator approximates the complex first-mode source path and the unit disk of the radial probe, with an error at most $41\exp(64+67N-7N^2/5)$. Its seed is a finite sum of Toeplitz minors in an $(N+1)$-dimensional Bessel differential module, and exact radial heat evolution restores the unstable first mode. Every bath phase is retained in the finite coefficients. This gives a concrete finite analytic family for signed evaluation or a zero-gap test. It does not yet prove a zero gap, a bound on the signed finite operator, or the physical pressure. The derivation awaits separate review.

## Physical source and the frozen family

Use the same complete native curve as in [the finite reconstruction](marked-native-finite-jet-42.md):

$$
f_k(p)=1-\frac{(1-\omega^{2k}p^{17k})^3}
{(1-p^k)(1-p^{50k})},\qquad \omega=e^{2\pi i/3},
$$
$$
p_*=e^{-13/170-5\pi i/102},\qquad
C(p)=\prod_{k\ge1}(1-f_k(p)),\qquad g_*=f_1(p_*).
\tag{1}
$$

Write $p_k(U)=\operatorname{Tr}U^k$ and use probability Haar measure. Introduce an independent first-mode source $g$ and the central-rotation-invariant probe $x$:

$$
\mathcal A_N(p;g,x)=C(p)\int_{U(N)}
e^{g|p_1|^2+\sum_{k\ge2}f_k(p)|p_k|^2/k}
I_0(2N\sqrt{x}\,|p_1|)\,dU.
\tag{2}
$$

The Bessel series makes the expression entire in $x$ and independent of the square-root choice. Equivalently, insert $e^{N(ap_1+bp_{-1})}$ with $ab=x$ and use common-rotation invariance. The function is entire in $g$ and $x$, and holomorphic in $|p|<1$. At the target point,

$$
\mathcal A_N(p_*;g_*,0)=R_N(p_*)=I_N/I_\infty.
\tag{3}
$$

Keep the prescribed cutoff and define

$$
D_N=348N^2,\qquad
\mathcal Y_N(g,x)=
\left(T_{D_N}^{(p)}\mathcal A_N(p;g,x)\right)\big|_{p=p_*}.
\tag{4}
$$

Here $g$ is held fixed during the nome Taylor operation. In particular $g_*$ is not expanded as $f_1(p)$. The scalar normalization $C(p)$ remains inside the Taylor operation. Thus (4) is a different finite resummation from $T_{D_N}R_N$, but it has the same physical target, the same source at $p_*$, and the same nome cutoff. Its relation to the actual finite sector corridor is quantified below.

## New bath pressure on the nome circle

Use $R=19/20$. The complete all-angle source bound from batch 42 is

$$
\operatorname{Re}f_k(p)\le U_k(R):=
\frac{R^k}{1+R^k}
+\frac{3(R^{17k}+R^{34k})}{(1-R^k)(1-R^{50k})}
+\frac{R^{50k}}{1-R^{50k}},\qquad |p|=R.
\tag{5}
$$

The sequence $U_k(R)$ decreases. The new exact rational checks give

$$
U_2<\frac{171}{25},\qquad
U_3<\frac{423}{200},\qquad U_4<1.
$$

Consequently every mode $k\ge4$ has nonpositive bath pressure, and

$$
\boxed{
\sup_{|p|=R}\sum_{k\ge2}
\frac{(\operatorname{Re}f_k(p)-1)_+}{k}
<\frac{79}{24}<\frac{33}{10}.
}
\tag{6}
$$

Indeed, the first upper bound is

$$
\frac{171/25-1}{2}+\frac{423/200-1}{3}
=\frac{79}{24}.
$$

This estimate treats the entire nome circle and the entire higher-mode tail. It does not sample an angular grid. The [new rational certificate](frozen_first_mode_certificate_44.py) and [saved output](frozen-first-mode-certificate-44.json) verify only these new inequalities and their resulting margins; the old angular certificate was not rerun.

The existing complete bounds also give

$$
\sup_{|p|=R}\sum_{k\ge2}(\operatorname{Re}f_k(p))_+<62,
\qquad \sup_{|p|=R}|C(p)|<e^{64}.
\tag{7}
$$

For $\operatorname{Re}g\le3$, the first-mode pressure is at most $2$, and its positive source correction is at most $3$. The same finite-rank smoothed Weyl estimate used in [the density contraction](marked-corridor-trace-contraction-43.md) therefore gives

$$
\boxed{
\sup_{|p|=R}\int
\left|C(p)e^{g|p_1|^2+\sum_{k\ge2}f_k(p)|p_k|^2/k}\right|dU
\le\exp\left(64+\frac{53}{10}N^2+67N\right).
}
\tag{8}
$$

The linear coefficient allows $62+3$ for the source correction and $3/2$ for the Weyl remainder. The direct rank-one bound also satisfies (8). No modulus of the complex bath coefficients is substituted for their real part in this estimate.

For the probe, the elementary angular representation of $I_0$ gives

$$
|I_0(2N\sqrt{x}\,|p_1|)|
\le e^{2N|\operatorname{Re}\sqrt{x}|\,|p_1|}
\le e^{2N^2\sqrt{|x|}}.
\tag{9}
$$

Thus the unit probe disk adds at most $2N^2$ to the circle exponent. This is used to control the Taylor remainder only; the finite operator itself retains the complex Bessel probe.

## Uniform approximation of the actual analytic family

The previously certified Cauchy margins are

$$
\log(R/|p_*|)>\frac1{40},\qquad
\frac1{1-|p_*|/R}<41.
\tag{10}
$$

Equations (8)--(10), with $D_N/40=87N^2/10$, prove the uniform bound

$$
\boxed{
\begin{aligned}
|\mathcal A_N(p_*;g,x)-\mathcal Y_N(g,x)|
&\le41\exp\left[
64+67N-\left(\frac{17}{5}-2\sqrt A\right)N^2
\right],\\
&\hspace{12mm}\operatorname{Re}g\le3,\quad |x|\le A.
\end{aligned}
}
\tag{11}
$$

In particular,

$$
\boxed{
|R_N(p_*)-\mathcal Y_N(g_*,0)|
\le\delta_N^{(0)}:=41e^{64+67N-17N^2/5},
}
\tag{12}
$$

and

$$
\boxed{
\sup_{\operatorname{Re}g\le3,\ |x|\le1}
|\mathcal A_N(p_*;g,x)-\mathcal Y_N(g,x)|
\le\delta_N^{(1)}:=41e^{64+67N-7N^2/5}.
}
\tag{13}
$$

For $N\ge168$, equation (12) is at most $41e^{64}e^{-3N^2}$. The physical source segment $g=tg_*$, $0\le t\le1$, lies strictly inside the half-plane in (13), because the physical enclosure gives $\operatorname{Re}g_*<3$.

The microscopic probe used in the [radial source analysis](one-nome-radial-heat-zero-flow-44.md) is $x=\zeta/N^4$. On $|\zeta|\le A$, the stronger specialization of (11) is

$$
\boxed{
|\mathcal A_N(p_*;g,\zeta/N^4)
-\mathcal Y_N(g,\zeta/N^4)|
\le e^{2\sqrt A}\delta_N^{(0)}.
}
\tag{14}
$$

The source, observable, and first-mode phase are unchanged at the physical evaluation. The improvement comes from excluding the varying first mode from the auxiliary nome circle and resumming its actual physical value exactly.

## Finite Toeplitz seed

Define the actual finite bath insertion

$$
P_{N,D}(U)=
\left(T_{D_N}^{(p)}
\left[C(p)e^{\sum_{k\ge2}f_k(p)|p_k(U)|^2/k}\right]
\right)\big|_{p=p_*}.
\tag{15}
$$

This is a balanced Laurent polynomial in the eigenvalues. Since $f_k(p)=O(p^k)$, its positive and negative weighted degree is at most $D_N$. Its finite Schur expansion has the form

$$
P_{N,D}(U)=
\sum_{d=0}^{D_N}\ \sum_{\substack{\lambda,\mu\vdash d\\
\ell(\lambda),\ell(\mu)\le N}}
b^{(N,D)}_{\lambda\mu}\,s_\lambda(U)s_\mu(U^{-1}).
\tag{16}
$$

The coefficients contain the physical nome and every bath phase. No norm or absolute value is applied to this finite coefficient matrix.

The initial first-mode response is

$$
H_{N,D}(s)=\int P_{N,D}(U)I_0(2\sqrt s\,|p_1(U)|)\,dU.
\tag{17}
$$

Andreief's determinant identity and common-rotation invariance give the explicit finite formula

$$
\boxed{
H_{N,D}(s)=\sum_{d,\lambda,\mu}b^{(N,D)}_{\lambda\mu}
\det\left[I_{\lambda_i-\mu_j-i+j}(2\sqrt s)\right]_{i,j=1}^N.
}
\tag{18}
$$

The powers of the two linear source variables cancel because $|\lambda|=|\mu|$. Formula (18) is an exact finite operator on the actual bath insertion, not a formal expansion in the physical first-mode coefficient.

The [finite Bessel module calculation](finite-native-bessel-module-44.md) gives a compact differential description. Put

$$
a(s)=I_0(2\sqrt s),\qquad
b(s)=\frac{I_1(2\sqrt s)}{\sqrt s},\qquad
V_j(s)=a(s)^{N-j}b(s)^j,\quad 0\le j\le N.
$$

Then $H_{N,D}=\sum_{j=0}^Nr_j(s)V_j(s)$ with rational Laurent functions $r_j$, explicitly obtainable from the finite minors, and

$$
\boxed{
V_j'=(N-j)V_{j+1}+\frac j{s}(V_{j-1}-V_j).
}
\tag{19}
$$

Terms outside $0\le j\le N$ have zero coefficient. Thus the seed belongs to an $(N+1)$-dimensional differential module independently of the nome cutoff. The Laurent representation can have artificial poles at $s=0$; the complete combination (18) is entire and must be kept together when taking limits or integrating.

## Exact restoration of the first mode

The finite analytic family is exactly

$$
\boxed{
\mathcal Y_N(g,x)=\int P_{N,D}(U)
e^{g|p_1|^2}I_0(2N\sqrt x\,|p_1|)\,dU.
}
\tag{20}
$$

It obeys the same radial heat equation as the complete physical family:

$$
\boxed{
\partial_g\mathcal Y_N
=\frac1{N^2}(x\partial_x^2+\partial_x)\mathcal Y_N,
\qquad
\mathcal Y_N(0,x)=H_{N,D}(N^2x).
}
\tag{21}
$$

To check (21), apply $x\partial_x^2+\partial_x$ to the Bessel series; it multiplies the integrand by $N^2|p_1|^2$. This identity is exact at finite rank. No factorization of connected trace correlations is assumed.

For $g\ne0$ and an admissible ray $\arg s=\phi$ with $\operatorname{Re}(e^{i\phi}/g)>0$, the complete heat operator is the one-dimensional period

$$
\boxed{
\mathcal Y_N(g,x)
=\frac{e^{-N^2x/g}}g
\int_{0}^{e^{i\phi}\infty}
e^{-s/g}
I_0\!\left(\frac{2N\sqrt{xs}}g\right)
H_{N,D}(s)\,ds.
}
\tag{22}
$$

For positive real $g$, this follows from the two-dimensional Gaussian heat integral: integrate the angular variable first, use the radial variable $s$, and complete the square in the linear source. Equivalently, expand the two Bessel series and integrate each Gaussian moment. The finite group integral justifies the calculation. Analytic continuation and the bound $H_{N,D}(s)=O_{N,D}(e^{2N|\operatorname{Re}\sqrt s|})$ extend it to the stated rays. The additional Bessel factor also grows only as $e^{O(\sqrt{|s|})}$, so the linear decay in $s$ ensures absolute convergence at each fixed rank.

At the physical point use $g=g_*$ and $\phi=5\pi/6$, the already established full physical cycle. In particular,

$$
\boxed{
\mathcal Y_N(g_*,0)
=\frac{e^{i\phi}}{g_*}\int_0^\infty
e^{-e^{i\phi}t/g_*}H_{N,D}(e^{i\phi}t)\,dt.
}
\tag{23}
$$

The full interval is retained in (22)--(23). The error estimate (12) was proved before this representation, using the mixed-source circle. It therefore does not require an absolute Gaussian majorant to dominate an infinite auxiliary tail. The large-field signed part is included in the finite operator itself.

## Actual corridor and zero criterion

Let $\mathscr J_N$ be the actual shortened sector corridor from [batch 43](marked-corridor-trace-contraction-43.md):

$$
\mathscr J_N=
\sum_{\lfloor2N/5\rfloor<m<\lceil239N/20\rceil}
(T_{348N^2}G_N^{(m)})(p_*).
$$

That result gives, for $N\ge1040$,

$$
|R_N(p_*)-1-\mathscr J_N|
\le\varepsilon_N+\ell_N+h_N^{\rm sec},
$$

where

$$
\varepsilon_N=41e^{64+64N-7N^2/10},\qquad
\ell_N=\frac{e^{-N/80}}{1-e^{-N/80}}
+\frac{82}{5}Ne^{120-7N^2/10},\qquad
h_N^{\rm sec}=e^{-13N^2/40}.
$$

Combining this with the new entire-observable approximation yields

$$
\boxed{
|\mathscr J_N-[\mathcal Y_N(g_*,0)-1]|
\le\varepsilon_N+\ell_N+h_N^{\rm sec}+\delta_N^{(0)}.
}
\tag{24}
$$

Thus the actual remaining finite corridor has been contracted into the finite Toeplitz seed followed by an exact first-mode heat operator, with an explicit physical error. A separate estimate of an untruncated marked series is unnecessary.

Equation (13) also makes a zero test finite. Fix $g$ in the stated half-plane and a simple closed contour $\Gamma$ inside $|x|\le1$. If the finite operator satisfies the verifiable inequality

$$
\inf_{x\in\Gamma}|\mathcal Y_N(g,x)|>\delta_N^{(1)},
\tag{25}
$$

then Rouche's theorem gives the same zero count for $\mathcal Y_N(g,\cdot)$ and $\mathcal A_N(p_*;g,\cdot)$ inside $\Gamma$. A uniform gap along the physical source segment would transfer its zero-free probe property. The corresponding microprobe estimate uses (14), and the derivative at $\zeta=0$ is the normalized macroscopic trace response when the value at the origin is nonzero. These are concrete finite-operator conditions; no gap in (25) has been established here.

The [radial zero-flow note](one-nome-radial-heat-zero-flow-44.md), equations (19)--(25), makes the conditional implication quantitative. On a common source path, zero count zero inside $|x|=R_N$ and boundary modulus at least $2\delta_N^{(1)}$ for this finite family, with $0<R_N\le1$ and $N^2R_N\to\infty$, suffice for its zero-pressure criterion. The present construction supplies the finite analytic family and its error; the required zero count and boundary gap remain unproved.

## Remaining estimate and scope

The finite source coefficients in (16) may still require substantial computation, and the physical first-mode period can contain large cancellations. Dimension $N+1$ in (19) refers to the differential module of the seed, not to the number of its independent source coefficients or to a proved polynomial-time evaluation algorithm. No bound on the signed value follows merely from this dimension.

The [rank-two closure obstruction](first-mode-scalar-closure-obstruction-44.md) shows why an exact finite-order rational scalar differential equation for the untruncated complete bath cannot be presumed: already at rank two the physical transform is not D-finite. The controlled finite native jet avoids that obstruction. Its finite differential operator, the exact heat restoration, and the uniform errors (12)--(14) are valid statements about the specified physical source. Determining the finite operator's signed growth or proving a zero gap remains necessary to settle the physical pressure and the original entropy proposition.
