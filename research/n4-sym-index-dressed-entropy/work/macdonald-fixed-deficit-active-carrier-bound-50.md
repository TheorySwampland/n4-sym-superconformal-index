# Active-center coefficient bound at every fixed polar deficit

Date: 2026-10-27. Batch 50. At terminating depth one, every fixed distance below the highest pole has an actual subquadratic coefficient bound, including its scalar baseline. For \(N=2m\), fixed \(d\ge0\), and \(m>d\), the coefficient of \(h^{-(m-d)}\) has finite nome and complete transverse-source windows of cost \(e^{O_d(N)}\) through quadratic source and insertion degrees. Both physical gauge groups are included.

The argument uses the exact cycle and active-subset assembly in the companion [fixed-deficit reduction](macdonald-fixed-deficit-polar-reduction-50.md). A normal jet of order \(R\) activates at most \(2R\) pair centers. The cycle deficit leaves only \(n\) unpaired letters with \(n+2R\le2d\). All remaining connected contacts therefore live in a finite family of decorated continued currents whose graph sizes depend only on \(d\).

This is a fixed-deficit theorem. Its constants are not uniform in \(d\). A diagonal argument below gives an unspecified slowly growing band, but no prescribed growth rate for its width. The [entry](../ENTRY.md) was reread in full and the style-markdown skill is used. The coefficient mechanism is the [fixed-graph signed extraction theorem](macdonald-fixed-rank-signed-window-bound-49.md), applied after exact contact assembly. No numerical computation, scan, old calculation, or independent review was used.

## Actual coefficient and bound

Use the terminating parameters

\[
t=-s/p,\qquad u=p^2,\qquad h=1-s^2,
\qquad q=-sz,
\qquad N=2m.
\tag{1}
\]

All currents are continued from the defining chamber. The full source \(z\), every necessary normal coefficient, and the complete abelian quotient are retained. For \(G=U,SU\), define

\[
\mathcal L^G_{N,m-d}(f)
=[h^{-(m-d)}]\mathcal I_N^G[f(X_N)],
\qquad X_N=p_1(Z)p_{-1}(Z),
\]

\[
\|H\|_{P,D}
=\sum_{a=0}^{D}\sum_{|\nu|\le P}|[p^\nu z^a]H|.
\tag{2}
\]

For fixed \(d\ge1\), let \(f\) be a finite polynomial of degree at most \(k\), and put

\[
M_d(f)=\sup_{0\le X\le(2d)^2}|f(X)|.
\tag{3}
\]

There are constants \(C_d,c_d\), depending only on \(d\), such that for every \(m>d\),

\[
\boxed{
\|\mathcal L^G_{N,m-d}(f)\|_{P,D}
\le C_d(1+N^2+P+D+k)^{c_d}
e^{C_d\sqrt{D+1}}M_d(f),
\qquad G=U,SU.
}
\tag{4}
\]

No condition \(f(0)=0\) is imposed in (4). For \(P,D,k=O(N^2)\), its logarithm, after adding one, is \(O_d(N)+\log(1+M_d(f))\). The actual physical nome shifts are retained in the reduction before this window norm is taken.

## Deficit and active alphabet

Select singular even cycles of lengths \(2\ell\), with multiplicities \(c_\ell\). Write

\[
a=\sum_\ell c_\ell,
\qquad Q=\sum_\ell(\ell-1)c_\ell,
\qquad R=a-(m-d).
\]

The remaining regular core has rank

\[
\boxed{
n=2(d-R-Q),\qquad R+Q\le d.
}
\tag{5}
\]

Only the normal Taylor coefficient of order \(R\) can contribute. Thus \(R\le d\), every selected cycle has \(\ell\le d+1\), and there are only finitely many long-cycle types for fixed \(d\). The number of selected transpositions can grow with \(N\).

If \(f(0)=0\), the zero-core terms vanish and (5) sharpens to \(R+Q\le d-1\). They will instead be kept below. This is the only additional sector needed to control the scalar baseline.

Let the selected cycles have centers \(y_1,\ldots,y_a\) and weights \(\ell_1,\ldots,\ell_a\). Each center contributes \(\ell_u\) copies of \((y_u,-y_u)\). Put

\[
S_2=\sum_u\ell_u^2.
\]

The deficit restriction gives \(S_2=O(N)+O_d(1)\), since
\(\sum_u\ell_u=N/2-n/2\) and \(\sum_u\ell_u(\ell_u-1)\le(d+1)Q\).

## Exact normalized paired dressing

Let \(\mathcal W_N\) be the complete weight multiplying the face Cauchy determinant. It contains the extra depth-one theta quotient and the full relative Schur source. Its normalized restriction is

\[
E_{c,n}(h)
=p^{-(N^2-n^2)}
\frac{\mathcal W_N(h;Y,-Y,W)}{\mathcal W_n(h;W)},
\qquad E_{c,n}(0)=1.
\tag{6}
\]

For \(n=0\), set \(\mathcal W_0=1\). This is an identity of weights before any center integral. It does not assert that the nonconstant normal jets factor over spectator centers.

Set \(v=1-h\) and

\[
\Theta_\alpha(h)
=\frac{\vartheta(p^{-2}\alpha;vz^2)}
{\vartheta(vp^{-2}\alpha;vz^2)}.
\tag{7}
\]

The exact color part of (6) is

\[
\Theta_1^{2S_2}
\prod_{u,i}
\left(\Theta_{(y_u/W_i)^2}
\Theta_{(W_i/y_u)^2}\right)^{\ell_u}
\prod_{u<v}
\left(\Theta_{(y_u/y_v)^2}
\Theta_{(y_v/y_u)^2}\right)^{2\ell_u\ell_v}.
\tag{8}
\]

Repeated centers within a selected long cycle have already been included by their weight \(\ell_u\). In particular, their internal interactions account for the exponent \(2S_2\).

The remaining Schur relative source has logarithm

\[
\sum_{\substack{b\ge1\\b\ \mathrm{even}}}
\chi_b(h,z)
\left(X_b(Y,-Y,W)-X_b(W)\right),
\qquad
\chi_b(h,z)
=\frac{z^b(1-v^{b/2})^2}
{b(1-v^{b/2}z^b)}.
\tag{9}
\]

Odd traces agree exactly. Each \(\chi_b\) starts at order \(h^2\). The trace difference in (9) is a sum of terms supported on one or two selected centers. Its center-independent part is \(4S_2\).

Accordingly, split (6) exactly as

\[
E_{c,n}
=\Lambda_c(h)E_{\mathrm{nonloop}}(\{1,\ldots,a\};h),
\]

\[
\boxed{
\Lambda_c(h)
=\Theta_1(h)^{2S_2}
\exp\left(4S_2\sum_{b\ \mathrm{even}}\chi_b(h,z)\right).
}
\tag{10}
\]

For a subset \(T\) of selected centers, \(E_{\mathrm{nonloop}}(T)\) retains exactly the center-core and distinct-center factors whose selected-center support is contained in \(T\). The core variables remain present. Every retained factor is a unit at \(h=0\).

Define

\[
E_{\mathrm{act}}(S)
=\sum_{T\subseteq S}(-1)^{|S|-|T|}
E_{\mathrm{nonloop}}(T).
\tag{11}
\]

Finite inclusion-exclusion gives

\[
\boxed{
E_{\mathrm{nonloop}}(\{1,\ldots,a\})
=\sum_{S\subseteq\{1,\ldots,a\}}E_{\mathrm{act}}(S).
}
\tag{12}
\]

Each nonconstant color factor costs at least one power of \(h\) and touches at most two centers. Each activated Schur trace-pair factor costs at least two powers and also touches at most two centers. The alternating sum in (11) kills every monomial missing any center of \(S\). Hence

\[
\boxed{
E_{\mathrm{act}}(S)=O\left(h^{\lceil|S|/2\rceil}\right).
}
\tag{13}
\]

At the required order \(R\), only \(|S|\le2R\) survives. The completed residual term therefore has at most

\[
\boxed{n+|S|\le n+2R=2(d-Q)\le2d}
\tag{14}
\]

active variables. All other center integrals become \(\operatorname{CT}(1)\) only after the exact identity (12) and truncation (13). Connected interactions among the retained centers and the core are still inside one continued current.

## Sparse jet coefficient estimate

The normalized theta factor has the exact product

\[
\Theta_\alpha(h)
=\prod_{b\ge0}
\frac{1-xv^bz^{2b}}{1-xv^{b+1}z^{2b}}
\prod_{b\ge0}
\frac{1-x^{-1}v^{b+1}z^{2b+2}}
{1-x^{-1}v^bz^{2b+2}},
\qquad x=p^{-2}\alpha.
\tag{15}
\]

Its zero-source factor is

\[
\frac{1-x}{1-vx}=(1+hu_\alpha)^{-1},
\qquad u_\alpha=\frac{x}{1-x}.
\tag{16}
\]

Every nonconstant source-positive factor of (15) supplies a power of \(h\). Thus a jet of order at most \(d\) is a finite sum of rational basis terms with total zero-source denominator multiplicity at most \(d\). The positive-source numerator is finite through source degree \(D\); its nome bandwidth is at most \(D+2d\), and all gauge bandwidths are \(O_d(D+1)\).

For the loop power in (10), at most \(d\) of its identical unit factors can be activated. Their binomial multiplicities are polynomial in \(S_2\), hence polynomial in \(N\) at fixed \(d\). For \(E_{\mathrm{nonloop}}(T)\) with \(|T|\le2d\), the number of interaction factors and their powers are bounded in terms of \(d\). The Möbius sum (11) has at most \(2^{2d}\) terms.

For (9), a coefficient \(z^a\) has a finite divisor sum and powers of \(v\) of size \(O(a)\). A fixed normal derivative therefore has polynomial coefficient cost in \(D\). At most \(\lfloor d/2\rfloor\) such logarithmic source factors can be selected. Their multiplicities are polynomial in \(S_2\) and in the selected cycle weights.

It follows that all jets through order \(d\) of \(\Lambda_c E_{\mathrm{act}}(S)\), through source degree \(D\), have a rational presentation whose coefficient sum is bounded by

\[
\boxed{C_d(1+N+D)^{c_d}.}
\tag{17}
\]

This presentation has only \(O_d(1)\) denominator occurrences, each of the form \(1-p^{-2}\alpha\), and numerator bandwidth \(O_d(D+1)\). Equation (17) does not assign coefficient norm one to those denominators. They remain inside the continued graph functional in the next step.

## Continued decorated graph

The regular core uses the exact cycle operators

\[
\mathcal P_C(s)
=\frac{\mathcal D_C}{1-s^{|C|}}+\mathcal H_C(s)
\]

for even cycles, with odd cycles unchanged. Its regularity is established before setting the separate cycle parameters equal. Adding the sparse factors (16) creates only positive-color edges. A cycle containing such an edge has nonzero total color and cannot become resonant at the scalar wall for \(0<|p|<1\). The regular core therefore remains regular for each sparse rational insertion. This justifies retaining only normal jets through order \(R\) in (13), including after the center current is formed.

For the coefficient estimate, expand the finitely many remaining \(\mathcal H_C\)'s as \(\mathcal P_C-\mathcal D_C/(1-s^{|C|})\). All these cycles lie on at most \(2d\) variables. This produces a finite family of ordinary geometric graph currents and scalar cycle denominators. Any extra poles introduced by the separate terms have order bounded in terms of \(d\); the complete sum keeps the required normal cancellations.

Each squared-ratio denominator can be factored as

\[
1-p^{-2}r^2=(1-p^{-1}r)(1+p^{-1}r).
\tag{18}
\]

The two factors are the original signed color edges of a paired alphabet. This factorization is made with their original auxiliary color parameter before its wall specialization. It is not an inversion followed by a new compact-contour expansion. The continued flow remains the one inherited from (15)--(16).

After (18), every denominator is a binomial on an ordinary directed ratio, with fixed color and sign. Repeated factors give parallel edge occurrences. The graph has at most \(2d\) variables and a number of edge occurrences bounded by a function of \(d\). The signed fixed-graph proof from batch 49 therefore applies to this entire finite family: insertion degree enters through Laurent translations and polynomial factors, while the finite nome window of each fixed binomial denominator costs only a polynomial.

These are decorated bounded-rank continued currents. They need not equal an undecorated physical current \(\mathcal I_r\). The graph estimate is applied to their explicit rational kernels, without promoting a quotient restriction to a compact measure.

## Full source and abelian jet

The core's complete depth-one source is

\[
\log\mathcal B_n^U
=\sum_{b\ge1}
\frac{z^b(1+p^b)(1-(-s)^b)(1-(-s/p)^b)}
{b(1-(-sz)^b)}X_b(W).
\tag{19}
\]

It has a fixed number of Euler letters when \(n\le2d\). Through source degree \(D\), its nome and gauge bandwidths are \(O_d(D)\); every fixed normal jet costs a polynomial in \(D\). The full coefficient sum of these jets is bounded by

\[
C_d(1+D)^{c_d}e^{C_d\sqrt{D+1}}.
\tag{20}
\]

Only boundedly many normal jets are needed, because the selected-cycle Taylor order is at most \(d\), and every residual graph has bounded pole order before its regularized sum is restored. Combining (17) and (20) retains the whole prescribed source window.

Let \(\mathcal A(h,p,z)\) be the complete abelian current. The normalized paired ratio (6) is identical for \(U\) and \(SU\), since the same \(\mathcal A\) cancels between ranks. For a positive residual rank, the \(SU\) regular core contains \(\mathcal A^{-1}\) before the required normal extraction. Every needed derivative of this inverse is therefore present.

For a zero core, the unitary core is \(1\). The special-unitary term is instead defined by the explicit factor

\[
\mathcal A(h,p,z)^{-1}
\operatorname{CT}_{Y,\mathrm{phys}}
\bigl[\Lambda_c(h)E_{\mathrm{act}}(S;h)\bigr],f(0),
\tag{21}
\]

with its full normal coefficient taken afterward. No gauge group \(SU(0)\) is introduced. The abelian inverse has a fixed number of source letters and a normal-holomorphic scalar factor. Its finite nome-window and normal-jet cost is covered by the same fixed-graph and source estimates.

Thus the zero-core sector \(R+Q=d\) has the same bound as the positive-core sector. This is the fixed-deficit scalar baseline that was left separate in batches 48 and 49.

## Assembly and original insertion

For fixed \(d\), the companion exact reduction sums over finitely many long-cycle types, Taylor orders, and active-center weight types. A representative active type with \(b_\ell\) centers of weight \(\ell\) has the exact multiplicity

\[
\prod_\ell\binom{c_\ell}{b_\ell},
\qquad \sum_\ell b_\ell\le2R.
\tag{22}
\]

It is polynomial in \(N\) at fixed \(d\). The scalar cycle coefficient includes

\[
\frac{(-1)^Qp^{N^2-n^2}}
{\prod_\ell(2\ell)^{c_\ell}c_\ell!},
\qquad
(1-h)^{-\left(\binom N2-\binom n2\right)/2},
\qquad
\prod_{\ell\ge2}
\left(\frac h{1-(1-h)^\ell}\right)^{c_\ell}.
\tag{23}
\]

The last product has only boundedly many factors at fixed \(d\). Its needed Taylor coefficients are bounded in terms of \(d\). The middle factor through order \(d\) costs a polynomial in \(N^2\). The numerical factorial coefficient does not increase the bound. The first factor retains the physical nome translation, which sends the requested window into a core window of radius at most \(P+N^2\).

For an insertion of degree \(k\), every surviving unpaired compact alphabet has \(X_n\in[0,(2d)^2]\). Its Fourier coefficient norm is at most

\[
(2k+1)^{(n-1)/2}M_d(f)
\]

when \(n\ge1\); for \(n=0\) its magnitude is \(|f(0)|\le M_d(f)\). This polynomial support factor, (17), (20), (22), and (23), together with the fixed decorated-graph bound, prove (4).

In particular, the uncentered carriers

\[
\Phi_{d,k}(X)=T_k\left(\frac{2X}{(2d)^2}-1\right)
\tag{24}
\]

have \(M_d(\Phi_{d,k})\le1\), including \(k=0\). Their scalar component is controlled by (21), rather than omitted.

For the literal original filter and mark,

\[
g(X)=\left(\frac X{N^2}\right)^r
B_K\left(1-\frac X{N^2}\right),
\qquad k=K+r,
\qquad \lambda=\frac{(2d)^2}{N^2}<1,
\tag{25}
\]

the compact bound is

\[
M_d(g)\le\lambda^r A,
\qquad
A=\begin{cases}
\min\{1,2^K\lambda^{K-J}\},&B_K=C_K,\\
1,&B_K=D_K.
\end{cases}
\tag{26}
\]

Applying (4) directly with this value preserves the original normalization, the complete degree \(K+r\), and the full central or diffuse filter. All nonnegative marks are allowed, including the unmarked diffuse insertion. No replacement by a lower-degree polynomial is made.

At deficit zero, the formula is scalar-only and explicit:

\[
\boxed{
\mathcal L^U_{N,m}(f)
=\frac{p^{N^2}}{2^m m!}f(0),
\qquad
\mathcal L^{SU}_{N,m}(f)
=\frac{p^{N^2}}{2^m m!\,\mathcal A(0,p,z)}f(0).
}
\tag{27}
\]

This has the same subquadratic finite-window cost, and the central filter vanishes there exactly.

The established scalar-residue weights at charge \(O(N^2)\) add at most \(e^{O(N\log N)}\) to any fixed collection of these layers. The result does not remove the independent-parameter restriction \(u=p^2\) or settle the entropy assertion.

## Existential growing band

The constants in (4) imply a slowly growing raw polar band by diagonalization. Include constants \(C_0,c_0\) for the explicit deficit-zero formula (27), and put

\[
\mathfrak M_j
=\max_{0\le d\le j}
\left(1+C_d+c_d+\log_+ C_d\right),
\qquad
d_N=\max\left\{j\le\sqrt N:
\mathfrak M_j\le\frac{\sqrt N}{\log(N+2)}\right\}.
\tag{28}
\]

The maximum exists for all sufficiently large even \(N\). Since every \(\mathfrak M_j\) is finite, \(d_N\to\infty\); also \(d_N<m=N/2\) eventually, so every selected layer is eligible.

Fix \(L\). Allow insertions \(f_{N,d}\) of degree at most \(LN^2\), with \(M_d(f_{N,d})\le1\) for \(d\ge1\) and \(|f_{N,0}(0)|\le1\), and take \(P,D\le LN^2\). Equation (4) and the deficit-zero bound give

\[
\boxed{
\log\left(
1+\sum_{d=0}^{d_N}
\left\|\mathcal L^G_{N,m-d}(f_{N,d})\right\|_{P,D}
\right)
=O_L\left(\frac{N^{3/2}}{\log(N+2)}+\sqrt N\right)
=o(N^2),
\qquad G=U,SU.
}
\tag{29}
\]

Indeed, the exponential term in (4) costs at most \(O_L(N\mathfrak M_{d_N})\), its polynomial factor costs \(O_L(\mathfrak M_{d_N}\log(N+2))\), and summing the selected layers adds only \(O(\log(N+2))\). This holds through all sufficiently large even ranks, not merely a subsequence.

The corollary supplies no explicit, logarithmic, or macroscopic rate for \(d_N\), and it does not sum the full pole. It concerns raw polar coefficient norms; scalar-residue weights are not included here without a common bound over the selected growing band.
