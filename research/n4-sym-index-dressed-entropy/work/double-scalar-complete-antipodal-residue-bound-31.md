# Complete complex normal bound at the antipodal wall

Date: 2026-10-23. On an explicit open complex parameter region, the complete antipodal current has a sharp upper quadratic-rank rate on a full complex normal circle. This bounds the actual scalar residue at normal order \(N/2-1\), including the original central and diffuse filters. No restriction to a positive normal ray or to a sublinear normal band is used.

The proof uses an exact one-sided Hall identity, nested original-root tori of total radial width \(O(N^{-1})\), and a positive Toeplitz matrix which absorbs the full odd-mode source. The even source retains precisely the polygon pressure. Together with the known nonzero highest coefficient, the estimate determines the exponential rate of the complete Laurent principal-part envelope. It does not prove a matching lower bound for the single signed scalar residue or for the full index. The deduction awaits independent review.

## Physical parameter and result

Fix \(a\ge1\) and a real base point with

\[
0<p,q<1,\qquad u>1,\qquad qu<p^{2a},
\qquad
\mathfrak b=
\frac{2\,[pq+pu+qu+u^{-1}]}{(1-p)(1-q)}<1.
\tag{1}
\]

Exclude the other simultaneous physical divisor coincidences. This region is nonempty: \(a=1\), \(p=1/50\), \(q=10^{-6}\), \(u=3\) is an example. The inequalities imply \(u>2\), \(pu<1\), and \((p+q)(u+1)<1\), so this is a strict subregion of [the positive antipodal pressure domain](double-scalar-antipodal-normal-pressure-30.md).

Let the physical parameters range in a sufficiently small fixed complex neighborhood \(\mathcal U\) of this base point, and use

\[
t_0=-p^{-a},\qquad
t=t_0(1-h)^{1/2},\qquad
\lambda=-(1-h)^{1/2},\qquad w=pq/(tu).
\tag{2}
\]

The original pair factor is \(\mathfrak K(z;t,u)=U(z,h)Q_\lambda(z)\). For \(N=2m\), put

\[
J_N[B](h)=h^m\mathcal I_N^{\rm cl}(h;B),\qquad
s(\mathbf p)=\frac14\operatorname{Re}\log K_2(1;\mathbf p),
\tag{3}
\]

where \(K_2\) is the complete powered polygon kernel. The notation \(\mathbf p\) denotes the physical parameter triple \((p,q,u)\), not a replacement source. All bounds below are uniform on compact subsets of \(\mathcal U\).

Let \(B\) be one, or either original binomial filter \(C_{K_N}(Q_N)\), \(D_{K_N}(Q_N)\), with \(K_N\le C_*N^2\) and the original fixed threshold \(0<\tau<1\). Define

\[
r_N=\frac1{16N^2}.
\]

Then

\[
\boxed{
\sup_{|h|\le r_N}|J_N[B](h)|
\le\exp\!\left[s(\mathbf p)N^2+C N\log(N+1)\right].
}
\tag{4}
\]

Consequently every required normal coefficient, including the endpoint order, obeys

\[
\boxed{
\max_{0\le j\le m-1}
\left|[h^j]\frac{J_N[B](h)}{1-h}\right|
\le\exp\!\left[s(\mathbf p)N^2+C N\log(N+1)\right].
}
\tag{5}
\]

In particular the actual logarithmic scalar residue satisfies the same upper bound, up to its fixed factor \(1/2\):

\[
\operatorname*{Res}_{t=t_0}\mathcal I_N^{\rm cl}(t;B)\frac{dt}{t}
=-\frac12[h^{m-1}]\frac{J_N[B](h)}{1-h}.
\tag{6}
\]

This is the complete macroscopic normal operation, with all original roots and physical factors retained.

## Exact one-sided Hall identity

For a symmetric analytic source \(F\), define the closed reference functional

\[
\mathcal A_{N,\lambda}(F)
=\frac1{N!}\int_{\mathbb T^N}F(Z)
\prod_{i<j}Q_\lambda(z_i/z_j)\,d\mu(Z).
\tag{7}
\]

For \(|\lambda|<1\), finite symmetrization gives

\[
\boxed{
\mathcal A_{N,\lambda}(F)
=\frac1{[N]_\lambda!}
\operatorname{CT}_{\rm ord}\left[
F(Z)\prod_{i<j}\frac{1-z_j/z_i}{1-\lambda z_j/z_i}
\right],
\qquad
[N]_\lambda!=\prod_{j=1}^N\frac{1-\lambda^j}{1-\lambda}.
}
\tag{8}
\]

The ordered constant term means integration on nested tori with
\(|\lambda z_j/z_i|<1\) for \(i<j\), inside the source's common annulus. To derive (8), use

\[
\sum_{\sigma\in S_N}
\prod_{i<j}\frac{1-\lambda z_{\sigma(i)}/z_{\sigma(j)}}
{1-z_{\sigma(i)}/z_{\sigma(j)}}
=[N]_\lambda!.
\tag{9}
\]

The symmetric rational expression on the left has all its potential collision poles canceled and has degree zero, so it is constant. A hierarchy of distinct variable magnitudes evaluates that constant as \(\sum_\sigma\lambda^{\operatorname{inv}\sigma}=[N]_\lambda!\). Multiply (9) by the symmetric full two-sided reference density and \(F\), then integrate. Every permutation has the same integral; one orientation of each pair cancels. This yields (8), including its exact Weyl normalization.

The actual source is

\[
F_N(Z;h)=\mathfrak c(h)^N\prod_{i<j}U(z_i/z_j,h)\,B_N(Z).
\tag{10}
\]

Equation (8) is applied to this entire source. It does not replace it by independent one-body factors or a reduced-rank source.

## A full complex normal disk

For \(|h|\le r_N\), choose the fixed root contours

\[
z_i=R_i e^{i\theta_i},\qquad
R_i=\exp\!\left(\frac{N+1-2i}{2N^2}\right),
\qquad 1\le i\le N.
\tag{11}
\]

Their total logarithmic spread is less than \(N^{-1}\). For \(i<j\),

\[
|z_j/z_i|=e^{-(j-i)/N^2},\qquad
|\lambda z_j/z_i|<1.
\tag{12}
\]

Thus no one-sided denominator meets these contours anywhere in the full disk. The regular physical source is holomorphic on the same nested tori for large rank. Starting in the original \(|\lambda|<1\) sector, the deformation from the unit torus crosses no one-sided pole. Analytic continuation then makes (8) an identity for the actual completed contact current on the entire disk after its pole has been cleared.

The radii in (11) obey \(\prod_iR_i=1\). The full source, kernel, and stated filters are invariant under common gauge rotation, so their complete determinant-one projection and single abelian division can be retained as in the preceding closed-current construction. No local mean chart is identified with this closed period without its original branch and face completion.

The clearing scalar is explicit:

\[
P_N(h):=\frac{h^m}{[N]_\lambda!}
=\frac{(1-\lambda)^{2m}}
{\displaystyle\prod_{s=1}^m[s]_{1-h}
\prod_{s=1}^m(1-\lambda^{2s-1})}.
\tag{13}
\]

Each factor has a fixed logarithm on this disk, and

\[
P_N(0)=\frac{2^m}{m!},\qquad
\sup_{|h|\le r_N}\left|\frac{P_N(h)}{P_N(0)}\right|\le C.
\tag{14}
\]

Indeed, the logarithmic change of a factor indexed by \(s\) is \(O(s|h|)\); summing through \(m\) costs \(O(N^2|h|)=O(1)\). No other root-of-unity denominator enters this disk.

Let

\[
W_\lambda(Z)=\prod_{i<j}\frac{1-z_j/z_i}{1-\lambda z_j/z_i}.
\]

On (11), changing \(\lambda\) to \(-1\) costs only a subquadratic factor:

\[
\boxed{
|W_\lambda(Z)|\le e^{C N\log(N+1)}|W_{-1}(Z)|.
}
\tag{15}
\]

For proof, \(|\lambda+1|\le C/N^2\), while for a pair with \(j-i=k\),
\(|1+z_j/z_i|\ge1-e^{-k/N^2}\ge k/(2N^2)\). The relative denominator perturbation is at most \(C/k\), with a constant below \(1/2\) under the chosen radius. Its logarithm is bounded by \(C/k\). The sum is
\(\sum_{k=1}^{N-1}(N-k)/k=O(N\log N)\). This estimate holds at the antipodal angular contact itself; no angular gap is inserted.

## Strict odd-source range

On the unit ratio circle at \(h=0\), write

\[
\log U(e^{i\phi},0)
=2c_0+2\sum_{n\ge1}\frac{v_n}{n}\cos(n\phi).
\tag{16}
\]

The coefficient sequence is exponentially decaying on a common annulus. At the real base point, the exact odd formula in the preceding pressure note gives, for odd \(n\),

\[
v_n=
\frac{2\,[xy+(v-1)(x+y-xy)+(1-x-y)/v]}
{(1-x)(1-y)}-b_n,
\tag{17}
\]

where \(x=p^n\), \(y=q^n\), \(v=u^n\), and \(b_n>0\) is the full theta coefficient. In particular

\[
v_n\le
\frac{2[(pq)^n+(pu)^n+(qu)^n+u^{-n}]}
{(1-p)(1-q)}\le\mathfrak b<1.
\tag{18}
\]

The strict margin and common annular convergence permit a fixed complex parameter neighborhood on which

\[
V_n:=\operatorname{Re}v_n\le\eta<1
\quad(n\text{ odd}),\qquad
|v_n|\le C\rho^n,
\quad 0<\rho<1.
\tag{19}
\]

Only the upper bound on the real odd coefficient is needed; a negative coefficient is harmless in the matrix inequality below.

The even part retains the exact physical pressure. Define

\[
E(\phi)=2c_0+2\sum_{n\text{ even}}\frac{v_n}{n}\cos(n\phi)
=\frac12\log K_2(e^{2i\phi}).
\tag{20}
\]

The strict attractive polygon maximum at the real point persists on the fixed complex neighborhood, as established in [the complete complex polygon saddle](double-scalar-polygon-complex-saddle.md). Hence

\[
\operatorname{Re}E(\phi)\le\frac12\operatorname{Re}\log K_2(1)
\quad(\phi\in\mathbb R).
\tag{21}
\]

This uses the whole even potential, rather than taking the absolute value of its individual Fourier coefficients.

## Toeplitz domination of every odd mode

For each positive odd \(n\), set

\[
q_n=e^{-n/N^2},\qquad
\mathsf T_n=(q_n^{|i-j|})_{i,j=1}^N.
\tag{22}
\]

This positive definite matrix has the elementary tridiagonal inverse of a geometric covariance matrix. Summing that inverse against the all-ones vector gives

\[
S_n:=\mathbf1^T\mathsf T_n^{-1}\mathbf1
=\frac{N(1-q_n)+2q_n}{1+q_n}
\le1+\frac nN.
\tag{23}
\]

Also \(S_n\le N\). Weighted Cauchy–Schwarz therefore proves

\[
\mathsf T_n-V_n\mathbf1\mathbf1^T\succeq0
\quad\text{whenever}\quad V_n\le S_n^{-1}.
\tag{24}
\]

The condition holds for every odd mode simultaneously at all sufficiently large ranks. Choose a fixed \(\varepsilon>0\) with \((1+\varepsilon)^{-1}>\eta\). For \(n\le\varepsilon N\), equations (19), (23) suffice. For \(n>\varepsilon N\), exponential decay gives \(V_n\le C\rho^{\varepsilon N}<1/N\le S_n^{-1}\). Negative \(V_n\) satisfy (24) automatically.

Put \(z^{(n)}=(e^{in\theta_1},\ldots,e^{in\theta_N})\). On the nested tori, the one-sided kernel has the exact absolutely convergent expansion

\[
\log|W_{-1}(Z)|
=-\sum_{n\text{ odd}}\frac1n
\left[(z^{(n)})^*\mathsf T_n z^{(n)}-N\right].
\tag{25}
\]

Meanwhile the real odd part of the regular physical source on the corresponding unit-angle configuration is

\[
\sum_{n\text{ odd}}\frac{V_n}{n}
\left[|p_n(e^{i\theta})|^2-N\right].
\tag{26}
\]

One must not split the infinite diagonal term \(N\sum 1/n\) from (25). Truncate both formulas at \(M=N^3\) first. By (24), their combined truncated contribution is at most

\[
N\sum_{\substack{n\le M\\n\text{ odd}}}\frac{1-V_n}{n}
\le C N\log(N+1).
\tag{27}
\]

The omitted regular-source tail is exponentially small. The omitted one-sided-kernel tail is also bounded uniformly:

\[
\begin{aligned}
2\sum_{n>M}\frac1n\sum_{k=1}^{N-1}(N-k)e^{-nk/N^2}
&\le2N\sum_{n>M}\frac{e^{-n/N^2}}{n(1-e^{-n/N^2})}\\
&\le C e^{-cN}.
\end{aligned}
\tag{28}
\]

Thus (27) bounds the full odd contraction. The matrix argument retains the repulsion of all root pairs before estimating the physical odd source; it does not replace that source by its unrestricted supremum.

## Source and original filter on the nested tori

Every ratio in (11) has logarithmic radial displacement at most \(N^{-1}\), and \(|h|\le r_N\). The actual regular gamma factor has a bounded logarithmic derivative on the common annulus. Consequently replacing \(U(z_i/z_j,h)\) by \(U(e^{i(\theta_i-\theta_j)},0)\) changes the logarithm of the absolute full source by at most \(CN\). Its Cartan factor also has logarithmic cost \(O(N)\).

Sum (21) over all pairs and combine it with (27)–(28). This gives the pointwise full-source estimate

\[
\left|\mathfrak c(h)^N\prod_{i<j}U(z_i/z_j,h)\,W_{-1}(Z)\right|
\le\exp\!\left[s(\mathbf p)N^2+C N\log(N+1)\right].
\tag{29}
\]

For the original collective filter, let \(Z^0=(e^{i\theta_i})\). Then \(Q_N(Z^0)\in[0,1]\), and the exact ratio average defining \(Q_N\) gives

\[
|Q_N(Z)-Q_N(Z^0)|\le e^{1/N}-1\le C/N.
\tag{30}
\]

The defining binomial sum, with no alteration of its degree or threshold, consequently satisfies

\[
|C_{K_N}(Q_N(Z))|,\ |D_{K_N}(Q_N(Z))|
\le(1+C/N)^{K_N}\le e^{C K_N/N}.
\tag{31}
\]

This costs only \(O(N)\) when \(K_N\le C_*N^2\). Thus (29) holds with either original filter retained. There is no change to the original rank normalization in \(Q_N\).

The logarithmic measures of the fixed-radius tori have absolute mass one. Equations (8), (13)–(15), and (29)–(31) therefore prove (4) for the entire completed physical current. All roots remain in the one exact integral; no deficit or normal-order population has been omitted.

## Macroscopic residue and scalar coefficient weight

Cauchy extraction on \(|h|=r_N\) costs

\[
r_N^{-j}=(16N^2)^j
=e^{O(N\log N)}\qquad(0\le j\le m-1).
\tag{32}
\]

The factor \((1-h)^{-1}\) is uniformly bounded. This proves (5), and hence the full residue bound (6).

The same argument retains an actual scalar Laurent-coefficient weight. If \(|k_N|\le C_1N^2\), then

\[
t^{-k_N}=t_0^{-k_N}(1-h)^{-k_N/2},\qquad
\sup_{|h|\le r_N}|(1-h)^{-k_N/2}|\le e^{C_2}.
\tag{33}
\]

Therefore

\[
\boxed{
\left|\operatorname*{Res}_{t=t_0}
t^{-k_N}\mathcal I_N^{\rm cl}(t;B)\frac{dt}{t}\right|
\le |t_0|^{-k_N}
\exp\!\left[s(\mathbf p)N^2+C N\log(N+1)\right].
}
\tag{34}
\]

The source still uses \(w=pq/(tu)\); (33) is the Laurent weight in this actual balanced coordinate chart.

For \(B=1\) or the diffuse filter, the nonzero highest coefficient from the polygon-saddle theorem supplies a matching lower bound for the absolute envelope of the full principal part. With \(C_{N,j}=[h^j]J_N[B](h)\),

\[
\boxed{
\lim_{\substack{N\to\infty\\2\mid N}}
\frac1{N^2}\log\left(\sum_{j=0}^{m-1}|C_{N,j}|\right)
=s(\mathbf p).
}
\tag{35}
\]

This now includes every macroscopic normal order required by the scalar residue. Equation (35) is not a lower bound for their signed sum. The central filter has the upper bound (5), while its highest coefficient vanishes and supplies no matching lower bound.

## Remaining full-index interface

The complex-circle estimate closes the previously missing upper norm of this complete isolated antipodal polar component on the parameter region (1) and its fixed complex neighborhood. It is stronger than the positive-ray pressure theorem and the sublinear defect-band bound. The restriction that the odd regular-source coefficient remain below one is essential to the present one-sided-contour estimate; no conclusion is asserted outside it.

The scalar residue itself may cancel among its normal coefficients. Its nonzero rate has not been proved. Furthermore, the original index continuation contains other wall components, other divisors, and the coupled Abel tail. This componentwise result supplies no new upper or lower bound for the original four-charge coefficient envelope until those contributions are assembled with their original contour incidence and scalar weights. In particular, the exterior scalar values in (1) are not independently valid Cauchy radii for the complete original power series. Equation (34) is the precise bound available for the retained component in such a future assembly.
