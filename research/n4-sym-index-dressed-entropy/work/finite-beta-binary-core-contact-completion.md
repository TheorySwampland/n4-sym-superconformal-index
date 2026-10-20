# Exact contact completion of the binary core packet

Date: 2026-10-20. The one-outlier physical current of the complete binary core packet admits an exact decomposition into its naive product current, scalar fusion residues, and contacted-core box-boundary connectors. The remaining core lifts stay factorized in every term. The two lifts of the contacted core do not by themselves cancel its connectors. This is a finite-regulator current identity, not an asymptotic estimate or a nonvanishing theorem. The new deduction awaits independent review.

The geometric input is the isolated-edge calculation in [the one-cap contact note](finite-beta-one-cap-contact-gap.md). The naive binary source is the one used in [the binary-core strip calculation](finite-beta-binary-core-strip-saddle.md). Unlike the triangular-core potential estimate, the formulas below sum the spectator binary lifts before any bound. The companion [signed cap-slab calculation](finite-beta-binary-core-cap-growth.md) proves exponential growth relative to that strip on a short contact-free slab; its open endpoint still requires the completion below before a full-angle conclusion.

## Parameter and current

Use the complete kernel

$$
\begin{gathered}
\beta=\frac{\pi}{\sqrt{15}},\quad
\gamma=\frac{\pi}{5},\quad
L=-\beta-i\gamma,\quad p=e^L,\quad
\delta=\frac{\beta}{N^2},\quad K=N-1,\\
t=e^{-\delta+2i\gamma},\qquad
v=p e^{4i\gamma+\delta/2},\\
W(x)=
\frac{\Gamma_e(tx;p,p)\Gamma_e(t/x;p,p)
\Gamma_e(vx;p,p)^2\Gamma_e(v/x;p,p)^2}
{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)},\\
W(px)=R(x)W(x),\qquad R(px)=R(x),\qquad
R(x^{-1})=R(x)^{-1}.
\end{gathered}
\tag{1}
$$

Let \(q_j\) vary in a box of width \(O(N^{-5})\) around
\(s_j=(j+1/2)/K\). Put \(w_j=p^{q_j}\) and
\(\xi_j=-\gamma q_j\). The two physical core lifts have angles
\(x_j=\xi_j+\eta_j\gamma\), \(\eta_j=0,1\), and values
\(p^{-\eta_j}w_j\). Both carry the positive increasing-angle orientation.
Set

$$
b=\frac{\beta}{\gamma},\qquad
a=-\frac{\beta}{4\gamma},\qquad
z_D(y)=\exp\!\left[\frac{\beta(5-y/\gamma)}4+iy\right],
\quad \gamma\le y\le9\gamma.
\tag{2}
$$

The physical heights use the same shortest-path construction with
\(C=C_0N^4\). Its selected bases are \(t,v,tp,vp\), and its edge cost is
\(\lambda/2+C|\varepsilon|\) in a local selected-phase band.

All formulas below omit only the unchanged fugacity and Weyl prefactor.
For a fixed contacted label \(j\), they also omit the spectator tangent
measure

$$
\prod_{k\ne j}\frac{(b+i)\,d\xi_k}{2\pi i}.
\tag{3}
$$

Multiplying by (3), and then integrating all spectator boxes, restores
the full physical top form. No factor from the contacted core measure is
omitted.

## Exact spectator sum

Write \(S=\{0,\ldots,K-1\}\setminus\{j\}\) and define the hole Bethe factors

$$
\mathcal W_S(\mathbf w)=\prod_{\substack{k<\ell\\k,\ell\in S}}
W(w_k/w_\ell),\qquad
A_k^S=\prod_{\substack{\ell\in S\\\ell\ne k}}R(w_k/w_\ell).
\tag{4}
$$

Keep the contacted core value \(z\) and outlier value \(z_o\) arbitrary.
Summing all \(2^{K-1}\) spectator lifts gives exactly

$$
\boxed{
\begin{aligned}
\Phi_j(z,z_o)
={}&\mathcal W_S(\mathbf w)\,W(z/z_o)\\
&\times\prod_{k\in S}
W(z/w_k)W(z_o/w_k)
\left[
1+\frac{R(z/w_k)R(z_o/w_k)}{A_k^S}
\right].
\end{aligned}}
\tag{5}
$$

Indeed, the spectator-only core weight for a lift pattern is
\(\mathcal W_S\prod_k(A_k^S)^{-\eta_k}\), and its two interactions with
\(z,z_o\) acquire \(R(z/w_k)^{\eta_k}R(z_o/w_k)^{\eta_k}\).
Summing each \(\eta_k\) proves (5). In particular, (5) remains exact
throughout all core boxes.

At the exact midpoint grid the complete core Bethe factors are one, so

$$
A_k^S=R(w_j/w_k).
\tag{6}
$$

Away from the grid, (4), rather than (6), must be used. For fixed
spectator coordinates, \(\Phi_j\) has no dependence on the contacted
angle other than through its two displayed arguments. This property
will be essential in the connector identity.

The relevant two-form is

$$
\Omega_j=\Phi_j(z,z_o)
\frac{d\log z\wedge d\log z_o}{(2\pi i)^2},
\tag{7}
$$

in core-then-outlier order. Apparent poles introduced by writing a
multiplier \(R\) separately in (5) are interpreted by meromorphic
continuation of the exact finite sum; they are not additional divisors.

## Which lift moves

Core angles remain separated modulo \(\gamma\) by \(c/K\).
Consequently a physical configuration has at most one cheap directed
edge involving the outlier. Core-to-core edges have cost greater than
the entire height span. The possible active bands are therefore
independent of the spectator lift choices.

For sufficiently large \(N\), uniformly throughout the boxes, their
classification is

$$
\begin{array}{c|c|c|c|c}
\text{band}&\eta_j&\text{center }y/\gamma&
\text{folded interval}&\text{moving coordinate}\\ \hline
\text{left scalar}&1&3-q_j&q_j<2/5&z\\
\text{left }v&1&4-q_j&q_j<1/5&z\\
\text{right scalar}&0&8-q_j&q_j>3/5&z_o\\
\text{right }v&0&7-q_j&q_j>4/5&z_o.
\end{array}
\tag{8}
$$

The midpoint grid is at distance at least \(1/(10K)\) from these
rational thresholds. This is larger than both the regulator shifts
\(O(N^{-2})\) and the box perturbations. In the scalar bands, every
active box in (8) also crosses the scalar pole during the radial
homotopy. The \(v\) homotopy crosses no pole. The \(tp\) constraint is
inactive, and \(vp\) is dominated by \(t\).

At each band in (8), the other lift of the contacted core is
uncorrected. For example, at the left scalar center the companion
\(\eta_j=0\) has the \(v\)-phase incidence but insufficient height
difference to activate it.

For either direction choose an outlier interval \(J\) that contains
the whole band for every contacted core angle \(x\in I=[x_-,x_+]\),
and whose endpoints have no correction. Such intervals can be chosen
disjoint because their widths are \(O(C^{-1})+O(N^{-5})\ll K^{-1}\).

## Full two-coordinate Jacobian

In a left band put
\(\varepsilon=x-y+m\gamma\), with \(m=2\) or \(3\), and write

$$
\ell_0(x)=(b+i)x,\qquad
\ell(x,y)=\ell_0(x)-d(x,y),\qquad
d=[bx-h_D(y)-\lambda/2-C|\varepsilon|]_+.
\tag{9}
$$

Here \(z=e^\ell\) is the actual core, and \(z_o=z_D(y)\) is unchanged.
On the active portion the logarithmic Jacobian block is

$$
\begin{pmatrix}
C\operatorname{sgn}\varepsilon+i&
a-C\operatorname{sgn}\varepsilon\\
0&a+i
\end{pmatrix}.
\tag{10}
$$

Thus the pullback coefficient of (7) is
\(\Phi_j(e^\ell,z_D)(a+i)(C\operatorname{sgn}\varepsilon+i)\).
On the inactive portion it is
\(\Phi_j(e^{\ell_0},z_D)(a+i)(b+i)\).

In a right band the core stays \(z=e^{(b+i)x}\), while
\(\varepsilon=y-x+m\gamma-10\gamma\) and

$$
\ell_o(x,y)=\log z_D(y)-
[h_D(y)-bx-\lambda/2-C|\varepsilon|]_+.
\tag{11}
$$

The determinant is
\((b+i)(C\operatorname{sgn}\varepsilon+i)\) on the active portion.
These are the full two-coordinate Jacobians. In particular, a left
correction cannot be represented by changing only the outlier
one-form.

## Scalar fusion source

Define the finite, nonzero scalar coefficient

$$
\begin{aligned}
r_\delta
&=\lim_{x\to t}(1-t/x)W(x)\\
&=
\frac{\Gamma_e(t^2;p,p)\,
\Gamma_e(vt;p,p)^2\Gamma_e(v/t;p,p)^2}
{(p;p)_\infty^2\,
\Gamma_e(t;p,p)\Gamma_e(1/t;p,p)}.
\end{aligned}
\tag{12}
$$

The scalar fusion source, still with all spectator lifts summed, is

$$
\boxed{
\begin{aligned}
\Psi_j(z)
={}&\mathcal W_S(\mathbf w)
\prod_{k\in S}\Biggl\{W(z/w_k)W(z/(t w_k))\\
&\times
\left[
1+\frac{R(z/w_k)R(z/(t w_k))}{A_k^S}
\right]\Biggr\}.
\end{aligned}}
\tag{13}
$$

Symmetry \(W(x)=W(x^{-1})\) fixes both residue signs:

$$
\operatorname*{Res}_{z=z_o/t}
\left[\Phi_j(z,z_o)\frac{dz}{z}\right]
=-r_\delta\Psi_j(z_o),
\tag{14}
$$
$$
\operatorname*{Res}_{z_o=z/t}
\left[\Phi_j(z,z_o)\frac{dz_o}{z_o}\right]
=-r_\delta\Psi_j(z).
\tag{15}
$$

For example, near the left pole, with
\(\upsilon=\log(tz/z_o)\), the singular pair is
\(-r_\delta/\upsilon+O(1)\). All interactions of the moved core with
the spectators remain in (13).

## Left connector identity

For a left band define the radial primitive, for
\(\varepsilon\ne0\),

$$
Q_j(x,y)=
\int_{\ell_0(x)}^{\ell(x,y)}
\Phi_j(e^s,z_D(y))\,ds.
\tag{16}
$$

The path is the straight height segment at the fixed core angle.
It avoids every divisor when \(\varepsilon\ne0\). Its one-sided limits
at a scalar crossing are locally integrable in \(y\). Define the
endpoint connector integral

$$
B_j(x;J)=
\frac1{(2\pi i)^2}
\int_J Q_j(x,y)\,d\log z_D(y).
\tag{17}
$$

This integral retains the scalar puncture through its two one-sided
values. Equivalently it is obtained by excising a small tube around
the divisor in the homotopy current and taking the limit. The
associated residue is displayed separately below; an unpunctured
surface through the divisor is not asserted to be a legal chain.

Away from the scalar cut, differentiation under the integral gives

$$
\partial_xQ_j=
\Phi_j(e^\ell,z_D)\,\partial_x\ell
-
\Phi_j(e^{\ell_0},z_D)(b+i).
\tag{18}
$$

There is no additional source derivative: the spectator coordinates
and \(A_k^S\) are fixed. Multiplying (18) by
\(d x\,d\log z_D/(2\pi i)^2\) gives exactly physical minus naive
pullback, including (10).

For a scalar band, the height segment runs from the positive to the
negative side of \(\operatorname{Re}\upsilon=0\). Its upper-minus-lower
primitive jump is

$$
Q_j\big|_{\varepsilon=0+}
-Q_j\big|_{\varepsilon=0-}
=-2\pi i\,r_\delta\Psi_j(z_D(y)).
\tag{19}
$$

Thus the classical derivative in (18) equals its distributional
derivative plus
\(2\pi i\,r_\delta\Psi_j(z_D(y))\delta(x-y+2\gamma)\).
Integrating yields the oriented identity

$$
\boxed{
\begin{aligned}
\int_{I\times J}
(\Omega_j^{\rm phys}-\Omega_j^{\rm naive})
={}&B_j(x_+;J)-B_j(x_-;J)\\
&+
r_\delta\int_{I+2\gamma}
\Psi_j(z_D(y))\,\frac{d\log z_D(y)}{2\pi i}.
\end{aligned}}
\tag{20}
$$

The residue arc uses increasing \(y\). It is the intersection of
the scalar center line with the contacted core box, not the whole
contact band. The sign in (20) follows from (19), rather than from
an assumed orientation of a frozen-core outlier pole.

For a left \(v\) band there is no primitive jump, hence

$$
\boxed{
\int_{I\times J}
(\Omega_j^{\rm phys}-\Omega_j^{\rm naive})
=B_j(x_+;J)-B_j(x_-;J).}
\tag{21}
$$

The \(y\)-endpoint faces contribute nothing because \(d=0\) there.
The two surviving connectors are the faces of the contacted core
box. They cannot be dropped on the ground that the angular contact
width tends to zero.

## Right residue identity

In a right band define instead

$$
\widetilde Q_j(x,y)=
\int_{\log z_D(y)}^{\ell_o(x,y)}
\Phi_j(e^{(b+i)x},e^s)\,ds.
\tag{22}
$$

The physical-minus-naive coefficient is
\((b+i)\partial_y\widetilde Q_j\). The primitive vanishes at both
endpoints of \(J\). In a scalar band its jump across
\(\varepsilon=y-x+2\gamma-10\gamma=0\) is
\(-2\pi i r_\delta\Psi_j(e^{(b+i)x})\). Therefore

$$
\boxed{
\int_{I\times J}
(\Omega_j^{\rm phys}-\Omega_j^{\rm naive})
=r_\delta\int_I
\Psi_j(e^{(b+i)x})\,\frac{(b+i)\,dx}{2\pi i}.}
\tag{23}
$$

Here the fused root is the unchanged unlifted strip core.
For a right \(v\) band the primitive has no jump, and

$$
\boxed{
\int_{I\times J}
(\Omega_j^{\rm phys}-\Omega_j^{\rm naive})=0.}
\tag{24}
$$

Equation (24) is an exact integrated identity at each fixed core
configuration, not a pointwise equality of physical and naive
densities.

## Recombination of the contacted lifts

Let

$$
A_j^{\rm core}=\prod_{k\ne j}R(w_j/w_k).
\tag{25}
$$

On the two uncorrected sheets, (5) gives

$$
\Phi_j(p^{-1}w_j,z_o)
=
\Phi_j(w_j,z_o)\,
\frac{R(z_o/w_j)}{A_j^{\rm core}}.
\tag{26}
$$

Consequently the complete naive binary source is exactly

$$
\boxed{
\mathcal W_K(\mathbf w)
\prod_{j=0}^{K-1}
W(z_o/w_j)
\left[1+\frac{R(z_o/w_j)}{A_j^{\rm core}}\right].}
\tag{27}
$$

The physical sum of the same two sheets is (27), together with
the applicable correction (20), (21), or (23), after the spectator
measure (3) is restored. The inactive companion contributes no
opposite connector.

More explicitly, at arbitrary \(z\),

$$
\Phi_j(pz,z_o)=M_j(z,z_o)\Phi_j(z,z_o),\qquad
M_j(z,z_o)=R(z/z_o)\prod_{k\in S}R(z/w_k).
\tag{28}
$$

Mapping a corrected lifted core back by \(z\mapsto pz\) preserves
\(d\log z\), but it changes the complete source by the nonconstant
multiplier (28). On a radial connector this multiplier cannot be
replaced by its value at \(w_j\). Hence the two corrected sheets do
not become a single ordinary contour with the naive binary source
merely by identifying their folded angles.

Summing over the disjoint bands and labels gives the promised
three-term full-angle decomposition:

1. The complete naive strip-plus-cap binary product (27).
2. The scalar fusion integrals in (20) and (23).
3. The differences of contacted-core boundary connectors in (20)
   and (21).

Every term retains the exact spectator product (5) or (13), the
finite regulator, and the full physical Jacobian. This decomposition
does not estimate the residue or connector terms relative to a
signed saddle. Proving such an estimate, or finding a further
identity among these terms after all core boxes are integrated,
remains necessary before a full-angle nonvanishing conclusion.
