# Local charge lower bound for the actual signed scalar residue

Date: 2026-10-23. The actual scalar residue, after every required normal order has been contracted, has a nonzero leading polynomial coefficient in its scalar Laurent charge. An exact finite-difference identity prevents cancellation throughout any block of \(O(N)\) consecutive integer charges. On the antipodal parameter region controlled in batch 31, this proves a matching local scalar-charge-window rate for the fully signed residue, with the original diffuse filter retained.

This lower bound concerns actual residues at varying scalar charges, not the previously bounded envelope of Laurent principal-part coefficients. A single prescribed charge may still have a zero or a smaller rate. Other wall components and the remaining three charge projections are not controlled by this result. The deduction awaits independent review.

## Actual scalar coefficient contribution

Use an isolated primitive \(d\)-th cyclotomic wall,

\[
t=t_0(1-h)^{1/d},\qquad N=dm,\qquad D=m-1,
\qquad J_N[B](h)=h^m\mathcal I_N^{\rm cl}(h;B).
\tag{1}
\]

The complete physical source, original scalar balance, and closed-current prescription are those of [cyclotomic theta contact](double-scalar-cyclotomic-theta-current.md). The insertion \(B\) is independent of the scalar Laurent charge. In particular it may be one or the original diffuse filter, whose rank-dependent degree and threshold are kept unchanged.

Write

\[
J_N[B](h)=\sum_{j\ge0}C_{N,j}[B]h^j.
\]

For an integer scalar charge \(k\), the actual weighted logarithmic residue is

\[
\begin{aligned}
R_N[B](k)
&=\operatorname*{Res}_{t=t_0}
t^{-k}\mathcal I_N^{\rm cl}(t;B)\frac{dt}{t}\\
&=-\frac{t_0^{-k}}d
[h^D]J_N[B](h)(1-h)^{-k/d-1}.
\end{aligned}
\tag{2}
\]

Equation (2) includes every coefficient \(C_{N,j}\), \(0\le j\le D\), required by the full scalar residue. Define its stripped polynomial

\[
P_N[B](k)=-d\,t_0^kR_N[B](k).
\tag{3}
\]

The exact binomial expansion gives

\[
\boxed{
P_N[B](k)
=\sum_{j=0}^{D}
C_{N,j}[B]\,
\frac{(k/d+1)^{\overline{D-j}}}{(D-j)!}.
}
\tag{4}
\]

Here \(x^{\overline r}=x(x+1)\cdots(x+r-1)\). This identity holds for every complex \(k\); at integer \(k\) it is the original Laurent coefficient weight. The polynomial has degree at most \(D\), and its leading coefficient is

\[
\frac{C_{N,0}[B]}{d^D D!}.
\tag{5}
\]

No sign assumption on any normal coefficient is used.

## Exact finite difference

Let \(\Delta P(k)=P(k+1)-P(k)\). A polynomial of degree \(D\) has constant \(D\)-th difference equal to \(D!\) times its leading coefficient. Hence, at every integer starting charge \(k_0\),

\[
\boxed{
\sum_{l=0}^{D}(-1)^{D-l}\binom Dl P_N[B](k_0+l)
=\frac{C_{N,0}[B]}{d^D}.
}
\tag{6}
\]

Equivalently, this is a linear identity among the fully contracted physical residues:

\[
\sum_{l=0}^{D}(-1)^{D-l}\binom Dl
t_0^{k_0+l}R_N[B](k_0+l)
=-\frac{C_{N,0}[B]}{d^{D+1}}.
\tag{7}
\]

Taking absolute values only after this exact signed identity proves

\[
\boxed{
\max_{0\le l\le D}|P_N[B](k_0+l)|
\ge\frac{|C_{N,0}[B]|}{(2d)^D}.
}
\tag{8}
\]

In terms of the actual residue,

\[
\max_{0\le l\le D}|R_N[B](k_0+l)|
\ge\frac{|C_{N,0}[B]|}{d(2d)^D}
\min_{0\le l\le D}|t_0|^{-k_0-l}.
\tag{9}
\]

The loss in (9), apart from the original scalar Cauchy weight, is only exponential in \(N\). Thus normal-order cancellation cannot make every actual residue in this consecutive charge block quadratically smaller than the highest coefficient. The result holds even if an individual charge is an exact polynomial root.

The highest physical polygon coefficient is eventually nonzero on the attractive complex neighborhood in [the complete polygon saddle](double-scalar-polygon-complex-saddle.md), for insertion one and for the original diffuse filter. Consequently (9) is an unconditional lower estimate there for these actual closed-current residues. For a general \(d\), it is a lower estimate only; the sharp complex-circle upper bound currently available is antipodal.

## Matching antipodal charge-window rate

Now take \(d=2\) on a compact subset of the physical complex parameter region in [the complete antipodal residue bound](double-scalar-complete-antipodal-residue-bound-31.md). Let

\[
s=\frac14\operatorname{Re}\log K_2(1),
\qquad B=1\ \text{or}\ D_{K_N}(Q_N),\qquad K_N=O(N^2).
\tag{10}
\]

That theorem gives, uniformly for \(|k|\le C N^2\),

\[
|R_N[B](k)|
\le |t_0|^{-k}e^{sN^2+O(N\log N)},
\qquad
|C_{N,0}[B]|=e^{sN^2+O(N\log N)}.
\tag{11}
\]

The second formula follows from the complete nonzero polygon asymptotic; the diffuse filter is exactly one on its highest coefficient. If \(k_N/N^2\to\kappa\), equations (9), (11) imply the all-even-rank block limit

\[
\boxed{
\lim_{\substack{N\to\infty\\2\mid N}}
\frac1{N^2}\log\max_{0\le l\le N/2-1}
|R_N[B](k_N+l)|
=s-\kappa\log|t_0|.
}
\tag{12}
\]

The charge block has width \(O(N)\), so its width in intensive scalar charge tends to zero. It may start at any integer sequence with the indicated intensive limit. The residue which realizes the bound need not occur at a fixed offset or along a selected rank subsequence.

For the usual fixed-window order of limits, define

\[
\mathcal W_{N,\epsilon}(\kappa)
=\{k\in\mathbb Z:|k/N^2-\kappa|<\epsilon\}.
\]

Every such window contains a block used in (12) for all sufficiently large even ranks. Its number of integers is \(O_\epsilon(N^2)\), and (11) bounds all of them. Therefore

\[
\boxed{
\lim_{\epsilon\downarrow0}\liminf_{\substack{N\to\infty\\2\mid N}}
\frac1{N^2}\log\sum_{k\in\mathcal W_{N,\epsilon}(\kappa)}|R_N[B](k)|
=
\lim_{\epsilon\downarrow0}\limsup_{\substack{N\to\infty\\2\mid N}}
\frac1{N^2}\log\sum_{k\in\mathcal W_{N,\epsilon}(\kappa)}|R_N[B](k)|
=s-\kappa\log|t_0|.
}
\tag{13}
\]

Adding one inside the logarithm replaces the last expression by its positive part. The window summands in (13) are absolute values of already-signed, fully contracted residues. They are not absolute values of separate normal coefficients.

## Charge and full-wall scope

The balanced scalar chart is compatible with the original integer index lattice. With \(x_1=t\), \(x_2=u\), \(x_3=pq/(tu)\), and \(y=p\), an original monomial becomes

\[
x_1^{a_1}x_2^{a_2}x_3^{a_3}y^{a_4}
=t^{a_1-a_3}u^{a_2-a_3}q^{a_3}p^{a_3+a_4}.
\tag{14}
\]

This is an invertible integer change of coordinates. Thus varying the integer \(k\) in (2) is a legitimate scalar charge variation at fixed remaining chart charges, rather than an artificial continuous source interpolation. The remaining three coordinates are still fugacities in the present theorem; their microcanonical coefficient projection has not been performed.

The finite-difference argument cannot be replaced by a claim about one prescribed \(k_N\): a degree-\(D\) polynomial can vanish at that charge. It instead matches the local-window prescription relevant to the research problem at this single-component, single-charge stage. For the central filter, \(C_{N,0}=0\), so (6) supplies no lower bound; its batch-31 upper estimate remains valid.

Finally, other wall components can cancel (2) at the same scalar charge, and a complete contour deformation must determine their actual incidence. Equation (13) does not establish the four-charge index statement or its gravitational comparison. It closes a specific prior gap: cancellation among all macroscopic normal orders of this retained physical component cannot erase its scalar-charge-window rate. The remaining assembly must retain this exact signed residue and control the competing components and transverse charge projection.
