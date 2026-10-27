# Proper support, contact overlap, and the remaining force

Date: 2026-10-27. Batch 60, baseline `7cf92a3`. The exploration entry was read in full. This note continues the actual standard \(x\)-ordered half-Haar equation in [the complete areal force calculation](gravitational-areal-contact-force-59.md), retaining all 21 divisor locations and the row-marginal term. It uses the saved chemical enclosure; no chemical certificate is rerun.

The local contact equation has explicit smooth nonnegative solutions on proper vertical strips, so it cannot by itself exclude every proper support. The full force nevertheless excludes all densities that are uniform in the vertical coordinate, including those contact-equation solutions. Combining the two equations also excludes every candidate whose horizontal support fits in an interval of width less than \(.197\). A separate quantitative condition requires both positive and negative contact overlap when the support omits a positive amount of vertical row length. None of these results determines the remaining nonseparable support or original-cycle contribution.

## Exact cylinder equation

Write \(I=(-1/2,1/2)\), \(Q=I^2\), and \(u=x\sigma+y\tau\). Retain the chemical notation

\[
\delta=a\sigma+b\tau,\qquad
1=h\sigma+k\tau,\qquad
h=3a-1,\quad k=3b-1,
\tag{1}
\]

with the existing enclosure

\[
-6.601<a<-6.599,\qquad .4719<b<.4721,
\qquad A_0=\operatorname{Im}(\sigma\overline\tau)>0.
\tag{2}
\]

Every nonzero horizontal row of the physical divisor consists of two representatives whose horizontal coordinates differ by one. Their zero-extended density contributions are exactly one periodically translated contribution on \(\mathbb T_x\times\mathbb R_y\). Only the horizontal coordinate is periodized; the vertical density remains zero outside \(I\). This combines representatives without discarding a divisor or imposing a new physical periodic boundary condition.

For a vector \(w=(w_x,w_y)\), let

\[
T_w\rho(x,y)=\rho(x-w_x\bmod1,y-w_y),\qquad
v=(a,b),\quad q=(h,k).
\]

Define the nonnegative translation operators

\[
\begin{aligned}
P\rho&=(T_q+T_{-q}+T_{2q}+T_{-2q}
             +3T_{2v}+3T_{-2v})\rho,\\
B\rho&=(T_v+T_{-v}+T_{v+q}+T_{-v-q})\rho,
\qquad M(x)=\int_I\rho(x,y)\,dy.
\end{aligned}
\tag{3}
\]

The four vector rows carry weight \(+1\), the two chiral-zero rows weight \(+3\), and the four chiral-pole rows weight \(-3\). The origin has weight \(+2\). Thus the exact standard half-Haar contact equation is

\[
\boxed{
\partial_{\bar u}F_{\mathrm{half},\rho}
=\frac\pi{A_0}L\rho,\qquad
L\rho=\rho+P\rho-3B\rho-M.
}
\tag{4}
\]

The coefficient of \(\rho\) in \(L\) includes subtraction of the removed origin contact. The second subtraction, \(M\), comes from the ordered half-Haar jump and must be kept. A necessary local condition on an ordinary stationary support \(\Omega=\{\rho>0\}\) is \(L\rho=0\) there; the equality is assumed almost everywhere in the support statements below.

## Explicit proper-support solution of the contact equation

The enclosure (2) gives the following lower bounds for the distance of each horizontal shift from the nearest integer:

| Shift class | Horizontal coordinate | Circular distance lower bound |
| --- | --- | --- |
| \(q\) | \(3a-1\) | \(.197\) |
| \(2q\) | \(6a-2\) | \(.394\) |
| \(v\) | \(a\) | \(.399\) |
| \(v+q\) | \(4a-1\) | \(.396\) |
| \(2v\) | \(2a\) | \(.198\) |

All bounds are strict and apply to opposite shifts as well. Take any nonnegative smooth function \(g\) on the horizontal circle, of integral one, supported in an interval of width at most \(1/10\). For example, a normalized multiple of

\[
g(x)=
\begin{cases}
\exp[-1/(1-400x^2)],&|x|<1/20,\\
0,&|x|\ge1/20
\end{cases}
\tag{5}
\]

has these properties. Set

\[
\rho(x,y)=g(x)\quad ((x,y)\in Q).
\tag{6}
\]

For every point of \(\Omega=\{g>0\}\times I\), all the nonzero divisor translations land outside the horizontal support, so \(P\rho=B\rho=0\). Meanwhile \(M=\rho=g\). Therefore

\[
\boxed{L\rho=0\quad\hbox{on }\Omega.}
\tag{7}
\]

This is an infinite family of smooth probability densities on the interior of the physical parallelogram. Their support is proper and reaches both vertical edges. Their zero extensions need not be smooth at those edges, which is not an interior regularity requirement. Equation (7) makes the force holomorphic on the occupied strip; it does not make that holomorphic function zero. The full-force argument below excludes these particular densities.

## Required contact overlap when a row has a hole

Let \(\rho\ge0\) be an integrable probability density satisfying \(L\rho=0\) almost everywhere on \(\Omega=\{\rho>0\}\). Define

\[
\ell(x)=|\Omega_x|,\qquad
J=\int_I M(x)\ell(x)\,dx\le1,\qquad
A_+=\int_\Omega P\rho,\quad A_-=\int_\Omega B\rho.
\tag{8}
\]

The quantities \(A_+\) and \(A_-\) count density mass in translated support overlaps, with the positive weights already included in \(P\). Integrating the contact equation over \(\Omega\) gives

\[
3A_-=1-J+A_+.
\tag{9}
\]

There is a further restriction that uses the equation at both endpoints of each negative contact. If \(w\in\{\pm v,\pm(v+q)\}\) and \(s,s-w\in\Omega\), then nonnegativity of the remaining terms gives

\[
\rho(s)+P\rho(s)\ge3\rho(s-w),\qquad
\rho(s-w)+P\rho(s-w)\ge3\rho(s).
\]

Consequently

\[
P\rho(s)+P\rho(s-w)
\ge2\bigl(\rho(s)+\rho(s-w)\bigr).
\tag{10}
\]

Let \(d_-(s)\) be the number of these four negative neighbors that belong to \(\Omega\). Summing and integrating (10) over the oriented contact edges, using symmetry of the four shifts, yields

\[
\int_\Omega d_-(s)P\rho(s)\,ds
\ge2\int_\Omega d_-(s)\rho(s)\,ds
=2A_-.
\tag{11}
\]

The actual vertical geometry gives \(d_-\le2\). Both short neighbors at heights \(y\pm b\) can occur only when \(|y|<1/2-b\). A long neighbor at distance \(b+k\) can occur only when \(|y|>b+k-1/2\). These bands are disjoint, since \(2b+k=5b-1>1\), and at most one long neighbor is present. Hence (11) implies \(A_+\ge A_-\). Combining this with (9) proves

\[
\boxed{
A_+\ge A_-,\qquad
A_-\ge\frac{1-J}{2},\qquad
A_+\ge\frac{1-J}{2}.
}
\tag{12}
\]

For example, if every occupied vertical row has length at most \(\lambda<1\), both overlap quantities are at least \((1-\lambda)/2\). In particular, a contact solution with no positive overlap must have no pole overlap and must satisfy \(J=1\): almost every row carrying positive marginal mass then has full vertical occupancy. The strip family (6) realizes precisely this remaining case. These overlap inequalities are necessary support conditions, not a construction of a nonseparable stationary density.

## Exact vertical average of the full force

Write \(\theta(z;\sigma)\) for the additive theta factor in
\(\Gamma_e(z+\tau;\sigma,\tau)=\theta(z;\sigma)\Gamma_e(z;\sigma,\tau)\), and let

\[
W(z)=\frac{\Gamma_e(\delta+z)^3\Gamma_e(\delta-z)^3}
{\Gamma_e(z)\Gamma_e(-z)},\qquad K=(\log W)'.
\]

Balancing \(3\delta=\sigma+\tau+1\), together with
\(\theta(\sigma-z;\sigma)=\theta(z;\sigma)\), gives the exact ratio

\[
R_\tau(z):=\frac{W(z+\tau)}{W(z)}
=\frac{\theta(z+\delta;\sigma)^3\theta(z+3\delta;\sigma)}
{\theta(z;\sigma)\theta(z+2\delta;\sigma)^3}.
\tag{13}
\]

For a vertically uniform product density \(\rho(x,y)=g(x)\), its full force is the one-dimensional average

\[
F_{\mathrm{full},\rho}(u)
=\frac1\tau\int_I g(x')\,
\operatorname{Log}_{\mathrm{seg}}
R_\tau(u-x'\sigma-\tau/2)\,dx'.
\tag{14}
\]

Here the logarithm is fixed by integrating \(K\) along the original vertical segment of length \(\tau\). It is not a freely chosen principal logarithm. The formula holds for almost every segment and as a locally integrable convolution; a segment passing through a divisor is handled by this underlying two-dimensional definition.

Put \(c_\tau=2\pi i/\tau\). The ordered removed force has the vertical average

\[
\int_I R((x-x')\sigma+(y-y')\tau)\,dy'
=-c_\tau\operatorname{sign}(x-x')\qquad (x\ne x').
\tag{15}
\]

Indeed, \(\operatorname{Im}(\sigma/\tau)>0\), so the geometric expansion of the removed factor has constant term \(-c_\tau\) for \(x>x'\) and \(+c_\tau\) for \(x<x'\). All nonconstant vertical Fourier modes integrate to zero. Thus the exact remaining reduced force is

\[
\boxed{
F_{\mathrm{half},\rho}(u)
=\frac1\tau\int_I g(x')\operatorname{Log}_{\mathrm{seg}}
R_\tau(u-x'\sigma-\tau/2)\,dx'
+c_\tau\int_I\operatorname{sign}(x-x')g(x')\,dx'.
}
\tag{16}
\]

Equation (16) retains both the holomorphic force and the branch fixed by the actual convolution.

## Full-force exclusion of every vertically uniform density

The remaining force in (16) cannot vanish on its occupied support for any nonzero nonnegative \(g\in L^1(I)\). The same argument excludes a force equal to any common constant on that support.

To prove this without making a logarithm-branch assumption, differentiate the original convolution in the vertical coordinate. Define

\[
\begin{aligned}
\psi(z)&=\frac{\theta'(z;\sigma)}{\theta(z;\sigma)},\\
H(z)&=(\log R_\tau)'(z)
=-\psi(z)+3\psi(z+\delta)-3\psi(z+2\delta)+\psi(z+3\delta),\\
G(u)&=\int_I g(x')H(u-\tau/2-x'\sigma)\,dx'.
\end{aligned}
\tag{17}
\]

The removed average (15) has no vertical dependence. Differentiating the vertically averaged full kernel gives its endpoint difference, \(K(z+\tau)-K(z)=H(z)\). Therefore, distributionally in the interior,

\[
\partial_y F_{\mathrm{half},\rho}=G.
\tag{18}
\]

The function \(H\) is meromorphic and \(\sigma\)-periodic. Its four pole families have residues \(-1,3,-3,1\) at

\[
z=m\sigma+n-j\delta,\qquad
j=0,1,2,3,\quad m,n\in\mathbb Z.
\]

Set \(\varepsilon=1-2b=b-k\). Replacing \(n\) by \(n-j\) shows that their vertical coordinates are

\[
z_y=nk-j\varepsilon,\qquad j=0,1,2,3.
\tag{19}
\]

The enclosure (2) gives

\[
.0558<\varepsilon<.0562,\qquad
.2471<k-3\varepsilon<.2489.
\tag{20}
\]

In particular, the row \(z_y=-k\) is isolated and belongs only to the \(j=0\) family. In the \(u\) coordinate it lies at

\[
y_0=\frac12-k\in(.0837,.0843).
\]

Let \(\eta=1/100\). The whole horizontal band \(|y-y_0|<\eta\) lies in the physical vertical interval, and its only pole row for \(H(u-\tau/2)\) is \(y=y_0\). Horizontal convolution does not move that row. Consequently \(G\) is holomorphic throughout each connected horizontal band

\[
\mathcal B_+=\{x\sigma+y\tau:x\in\mathbb R, y_0<y<y_0+\eta\},\qquad
\mathcal B_-=\{x\sigma+y\tau:x\in\mathbb R, y_0-\eta<y<y_0\}.
\tag{21}
\]

Suppose the reduced force is constant almost everywhere on
\(\{g>0\}\times I\). Equation (18), restricted to almost every occupied vertical section, then gives \(G=0\) on positive-area subsets of both bands. For \(L^1\) densities this restriction is justified directly: inside either band the right side of (18) is smooth, so the force has an absolutely continuous representative in the vertical variable on almost every horizontal section. The zero-set theorem for a holomorphic function therefore forces \(G\) to vanish on both entire bands.

On the other hand, \(G\) is locally integrable across their intervening row. Its nonzero distributional derivative there is fixed by the residue \(-1\) at \(z=-1+m\sigma\): if \(g_{\mathbb T}\) denotes the horizontal periodization of the zero-extended \(g\), then throughout \(|y-y_0|<\eta\),

\[
\boxed{
\partial_{\bar u}G
=-\frac\pi{A_0}\,g_{\mathbb T}(x+h)\,\delta(y-y_0)\ne0.
}
\tag{22}
\]

Local integrability follows from the local integrability of a simple Cauchy pole and Fubini's theorem. Thus a function zero on both bands is zero almost everywhere across their common row, and its distributional derivative would be zero. This contradicts (22), since \(\int_{\mathbb T}g_{\mathbb T}>0\).

This proves the stated full-force exclusion. It uses the actual theta ratio and ordered removal, including the force left undetermined by the local contact equation. In particular, the smooth strip densities (6) solve the contact equation but cannot be stationary solutions of the original reduced force problem.

## Exclusion of a narrow horizontal support

The product-density theorem also excludes initially nonseparable candidates with a sufficiently narrow horizontal support. Suppose a nonnegative candidate satisfies both the ordinary stationary force equation and its local contact condition on \(\Omega\), and its horizontal projection lies in an interval of width less than \(.197\). Every nonzero divisor shift is then absent on \(\Omega\), by the table following (4), and the contact equation becomes \(\rho=M\) there. Integrating an occupied vertical section gives

\[
M(x)=M(x)\ell(x).
\tag{23}
\]

For almost every \(x\) with \(M(x)>0\), this forces \(\ell(x)=1\) and \(\rho(x,y)=M(x)\) almost everywhere in \(I\). The candidate is therefore a vertically uniform product density and is excluded by the full-force theorem. This corollary uses the contact condition on the occupied set; for smooth densities with open positive set it follows directly from stationarity there.

More generally, no stationary candidate in this ordinary contact-equation class can have \(A_+=0\) or \(A_-=0\). Equations (9) and (12) would force both overlap quantities to vanish and \(J=1\), again reducing the density to the excluded product form. Thus a surviving proper-support candidate must have both positive vector/zero contact overlap and negative chiral-pole contact overlap, even when its occupied vertical rows have full measure.

## Remaining scope

Proper support remains a substantive possibility only beyond the vertically uniform product family and the narrow horizontal support ruled out here. A nonseparable candidate must satisfy the full equation, the overlap bounds (12), both kinds of contact overlap, and its support boundary condition. The isolated-row argument depends on full vertical occupancy with a vertical density independent of \(y\); by itself it does not rule out a density with a variable vertical profile or internal vertical gaps. The accompanying [label-rigidity calculation](gravitational-areal-label-rigidity-60.md) addresses a distinct alternative, namely changing the smooth half-Haar label order while retaining full support. Neither result replaces the unresolved original-cycle incidence and signed-pressure estimate.
