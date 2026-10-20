# Canonical capture algebra for a dense five-string cloud

Date: 2026-10-20. Adjacent $R$-pole captures in the five-string cloud admit an exact rank-lowering algebra. A captured particle shifts a primitive zero or pole by one factor of $R$, and all interactions between complete capture chains telescope to a Cauchy–Vandermonde quotient. No inverse powers of the balanced regulator remain as separate edge estimates. For a dense family of primitive anchors on the same side of the center circle, the complete scalar canonical insertion resums exactly to a winding factor, including an explicit alternating cancellation identity for pole chains.

The result uses the finite-difference interaction from [finite-beta-mixed-five-string-cloud.md](finite-beta-mixed-five-string-cloud.md) as input. The capture algebra retains the original multibody source by evaluation, but the closed canonical winding identity below has no additional source insertion. This note does not determine the contour incidence of all capture histories, prove a lower bound for a general mixed interior/exterior physical primitive, or replace confluence by a bound on separate divergent terms. These new deductions await independent review.

## Canonical weight and primitive

Set

$$
t=\zeta e^{-\beta/N^2},\qquad
\zeta=e^{2\pi i/5},\qquad
R=t^5=e^{-5\beta/N^2}\in(0,1).
\tag{1}
$$

After scalar five-string contraction, the center gas is the ordinary rank-$m$ scalar gas at fugacity $R$, apart from the already known factor $t^{-10m^2}$. Its physical scalar density is

$$
\frac1{m!}(1-R)^{-m}
\prod_{\alpha<\gamma}S_R(u_\alpha/u_\gamma)
\prod_{\alpha=1}^m\frac{du_\alpha}{2\pi i u_\alpha},
$$
$$
S_R(x)=\frac{(1-x)(1-x^{-1})}{(1-Rx)(1-R/x)}.
\tag{2}
$$

The vacuum integral on a common circle is

$$
Z_m^0=\frac1{(R;R)_m},\qquad
(R;R)_m=\prod_{j=1}^m(1-R^j).
\tag{3}
$$

The full interaction with the core has the form

$$
R^{-mK}\prod_{\alpha=1}^m
\frac{A(u_\alpha)}{A(Ru_\alpha)},
\qquad
A(u)=\prod_{j=1}^K A_{\delta,J}(u/z_j).
\tag{4}
$$

Here $A_{\delta,J}$ is the physical meromorphic primitive already defined in the mixed-cloud note, with $J=\{2,3,\ldots\}$ for the conditional integral. Its entire higher-mode source is included in $A$. The factor $R^{-mK}$ is independent of the cloud variables and is suppressed during the capture calculation.

On the region used for capture, factor the selected finite set of primitive anchors as

$$
A(u)=G(u)
\frac{\prod_{i=1}^d(u-a_i)}
{\prod_{j=1}^e(u-b_j)}.
\tag{5}
$$

Initially assume simple anchors and no collisions among the finitely many points involved. The remainder $G$ is holomorphic and nonzero near every retained chain. It may retain the entire meromorphic physical tail outside this region. Repeated anchors are handled by confluence only after combining the relevant residue terms.

Write

$$
f_a(u)=\frac{u-a}{Ru-a},\qquad
g_b(u)=\frac{Ru-b}{u-b}=f_b(u)^{-1}.
\tag{6}
$$

Thus $A(u)/A(Ru)$ is the product of the factors in (6) and $G(u)/G(Ru)$.

## One canonical capture

A primitive zero at $a$ creates a pole of $f_a$ at $c=a/R$. The exact identity

$$
\boxed{f_a(u)S_R(u/c)=R^{-1}f_c(u),\qquad c=a/R}
\tag{7}
$$

absorbs the interaction of the captured cloud particle with every remaining particle. Its logarithmic residue is

$$
\mathop{\rm Res}_{u=c}f_a(u)\frac{du}{u}
=\frac{1-R}{R}.
\tag{8}
$$

The factor $(1-R)$ cancels the captured particle's scalar self-factor in (2). Summing the equivalent residues over the $m$ possible labels cancels the ratio $m!/(m-1)!$. Therefore the exact canonical capture operation is

$$
\boxed{
(m,a)\longmapsto(m-1,a/R),
\qquad\text{scalar multiplier }R^{-m}.}
\tag{9}
$$

Every other insertion is evaluated at the captured point $a/R$ and retained on the remaining variables.

For a primitive pole at $b$, the pole of $g_b$ is at $u=b$, and

$$
\boxed{g_b(u)S_R(u/b)=R^{-1}g_{Rb}(u),}
\qquad
\mathop{\rm Res}_{u=b}g_b(u)\frac{du}{u}=-(1-R).
\tag{10}
$$

Hence

$$
\boxed{
(m,b)\longmapsto(m-1,Rb),
\qquad\text{scalar multiplier }-R^{-(m-1)}.}
\tag{11}
$$

These are ordinary complex residues. A contour-crossing orientation can add its own sign. Equations (9) and (11) themselves are independent of the chosen homotopy.

In particular, zero captures extend outward through $a/R,a/R^2,\ldots$, and pole captures extend inward through $b,Rb,R^2b,\ldots$. The scalar pole in the opposite direction cancels against the corresponding numerator zero in (7) or (10). Adjacent cloud poles are therefore included in the parameter shift, rather than differentiated or bounded individually.

## Several interacting chains

Choose nonnegative capture lengths $\ell_i$ for the zero anchors and $k_j$ for the pole anchors, and put

$$
L=\sum_i\ell_i+\sum_jk_j\le m,\qquad
Q=\sum_jk_j,\qquad
a_i'=a_iR^{-\ell_i},\qquad
b_j'=b_jR^{k_j}.
\tag{12}
$$

The captured cloud centers are

$$
\mathcal C=
\bigcup_i\{a_i/R,\ldots,a_i/R^{\ell_i}\}
\ \cup\
\bigcup_j\{b_j,Rb_j,\ldots,R^{k_j-1}b_j\}.
\tag{13}
$$

Define

$$
\mathcal D(\mathbf a,\mathbf b)
=
\frac{\displaystyle
\prod_{i<i'}(a_i-a_{i'})
\prod_{j<j'}(b_j-b_{j'})}
{\displaystyle\prod_{i,j}(a_i-b_j)}.
\tag{14}
$$

Empty products equal one. Iterating (9) and (11), in any order compatible with each individual chain, gives the same exact scalar coefficient

$$
\boxed{
\mathcal C_{\boldsymbol\ell,\mathbf k}
=(-1)^Q R^{-mL+L(L-1)/2+Q}
\frac{\mathcal D(\mathbf a',\mathbf b')}
{\mathcal D(\mathbf a,\mathbf b)}
\prod_i\frac{G(a_i')}{G(a_i)}
\prod_j\frac{G(b_j)}{G(b_j')}.}
\tag{15}
$$

The remaining rank is $m-L$, and its primitive is

$$
A'(u)=G(u)
\frac{\prod_i(u-a_i')}{\prod_j(u-b_j')}.
\tag{16}
$$

Here is the telescoping calculation. Two zero chains contribute

$$
\frac{a_i'-a_{i'}'}{a_i-a_{i'}};
\tag{17}
$$

two pole chains contribute the analogous quotient with $b$. One zero chain and one pole chain contribute

$$
\frac{a_i-b_j}{a_i'-b_j'}.
\tag{18}
$$

For example, capture the zero chain first. Evaluation of $g_{b_j}$ along it gives $(a_i-b_j)/(a_i'-b_j)$. Evaluation of the shifted $f_{a_i'}$ along the pole chain then gives $(a_i'-b_j)/(a_i'-b_j')$. This proves (18), and the reverse order gives the same answer. The products of these pair quotients give (14)–(15).

Each step contributes $R^{-m_{\rm current}}$, with one additional factor $-R$ for a pole capture. Since the ranks are $m,m-1,\ldots,m-L+1$, their product is the first factor in (15). Finally, $G(u)/G(Ru)$ telescopes to the displayed endpoint ratios along each chain.

If $\mathcal U(u_1,\ldots,u_m)$ is the original symmetric multibody insertion, the residual integral contains exactly

$$
\mathcal U(\mathcal C,u_1,\ldots,u_{m-L}).
\tag{19}
$$

This includes the original first-mode field, the physical internal cloud source, its cross-terms with captured centers, and every diagonal term. No factorization or weak-source approximation is required for (19). The only analyticity requirement is that this insertion introduce no additional divisor through the specified residue calculation; additional divisors must be included in the chosen anchor analysis.

On the balanced scale, the explicit power of $R$ in (15) is uniformly bounded above and below by constants for $L\le m\le N$. All potential growth left by dense capture is therefore visible in the Cauchy–Vandermonde and endpoint factors, rather than hidden in a product of $O(\delta^{-1})$ scalar edge bounds.

## Exact canonical cancellation on one side

There is a closed signed resummation when the primitive is rational and all its finite zero and pole anchors lie inside $|u|<R\rho$, while the cloud centers are integrated over $|u|=\rho$. Let

$$
\nu=\deg(\text{numerator of }A)
-\deg(\text{denominator of }A).
\tag{20}
$$

Then the Laurent expansion of $A(u)/A(Ru)$ on the center circle contains only nonpositive powers of $u$, and its constant coefficient is $R^{-\nu}$. The positive scalar measure is invariant under a common rotation of all centers. Every product term with a negative total degree integrates to zero. Consequently, at every rank,

$$
\boxed{
Z_m[A]
:=\frac1{m!}\oint
(1-R)^{-m}\prod_{\alpha<\gamma}S_R(u_\alpha/u_\gamma)
\prod_\alpha\frac{A(u_\alpha)}{A(Ru_\alpha)}
\frac{du_\alpha}{2\pi i u_\alpha}
=\frac{R^{-m\nu}}{(R;R)_m}.}
\tag{21}
$$

The formula is independent of the locations and mutual distances of all anchors. It remains valid under confluence, after canceling common numerator and denominator factors. It requires no lower bound on their distance from each other or from the shrinking $R$ collar, except that the contour itself must avoid the insertion poles. Thus it is uniform for $m,|\nu|=O(N)$, including a dense anchor family. Its relative factor satisfies $\log R^{-m\nu}=O(1)$ on (1).

If instead every anchor lies outside the center circle, the insertion has only nonnegative powers with constant one, and $Z_m[A]=Z_m^0$. A mixture of interior and exterior factors generally has both Fourier signs, so neither selection argument applies to it.

The statement (21) has no additional source $\mathcal U$. It must not be read as replacing the evaluated full source in (19) by one.

## Grand determinant and the alternating pole chain

Use the determinant-normalized generating series

$$
\Xi_A(s)=\sum_{m\ge0}s^m R^{m(m-1)/2}Z_m[A],
\qquad
\Xi_0(s)=\prod_{n\ge0}(1+sR^n).
\tag{22}
$$

Equation (21) gives $\Xi_A(s)=\Xi_0(sR^{-\nu})$. For positive integer $\nu$ this means

$$
\boxed{
\frac{\Xi_A(s)}{\Xi_0(s)}
=\prod_{j=1}^{\nu}(1+sR^{-j}),}
\tag{23}
$$

while for $\nu=-d<0$ it means

$$
\boxed{
\frac{\Xi_A(s)}{\Xi_0(s)}
=\prod_{j=0}^{d-1}(1+sR^j)^{-1}.}
\tag{24}
$$

These are exact finite defect factors, not asymptotic determinant estimates. Coefficient extraction remains canonical.

For one primitive pole, $\nu=-1$, expanding the factor $(1+s)^{-1}$ and then undoing the determinant normalization gives

$$
\boxed{
\sum_{\ell=0}^{m}
(-1)^\ell
R^{-m\ell+\ell(\ell+1)/2}
\frac1{(R;R)_{m-\ell}}
=\frac{R^m}{(R;R)_m}.}
\tag{25}
$$

The coefficient on the left is exactly the repeated inward pole-capture coefficient from (11). Equation (25) is an actual signed canonical cancellation, uniform for macroscopic $m$. Bounding the absolute value of each chain before summing would lose this identity.

For $d$ primitive poles, let $h_\ell$ denote the complete homogeneous symmetric polynomial. Expansion of (24) gives the more general identity

$$
\boxed{
\sum_{\ell=0}^{m}
(-1)^\ell h_\ell(1,R,\ldots,R^{d-1})
R^{-m\ell+\ell(\ell+1)/2}
\frac1{(R;R)_{m-\ell}}
=\frac{R^{md}}{(R;R)_m}.}
\tag{26}
$$

For $\nu=d>0$, the analogous finite sum uses the elementary symmetric polynomial $e_\ell(R^{-1},\ldots,R^{-d})$, with $\ell\le\min(d,m)$, and equals $R^{-md}/(R;R)_m$. These formulas resum the dense chain algebra into finite shifts of the scalar determinant spectrum. A same-side family with net winding zero has $\Xi_A=\Xi_0$ exactly.

## Incidence, confluence, and the physical limit

Equations (7)–(19) are residue identities. A global contour deformation must still specify which chains occur and with which incidence coefficients. In particular, an arbitrary sum over all ordered capture histories would overcount the same multidimensional residue. The commuting coefficient (15) identifies the result of a given collection of chains; it does not itself assign a homotopy coefficient to that collection.

For the physical primitive, nearest regular anchors can have multiplicity two, and distinct core eigenvalues can make same-type anchors approach one another. The original meromorphic integral and its grouped residues admit confluent limits when the resulting contour is valid. Individual factors such as $\mathcal D(\mathbf a,\mathbf b)^{-1}$ may diverge before the appropriate terms are combined. Thus (15) should be used as a divided-difference or grouped determinant expression at confluence, not as a separate absolute bound on each split anchor.

The physical primitive generally has anchors on both sides of a center circle, as well as the retained physical source in (19). The complete cancellation (21)–(26) therefore proves a uniform mechanism for a significant canonical subproblem, rather than a lower bound for the physical mixed cloud. For that remaining problem the exact capture algebra keeps all phases and reduces adjacent $R$-pole chains to shifted primitive data. The unresolved step is to control the grouped mixed-anchor expression and its actual contour incidence with the full source retained.
