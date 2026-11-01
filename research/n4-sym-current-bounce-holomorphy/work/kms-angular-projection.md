# KMS crossing and the complete angular projection

The complete current trace determines a combined Cauchy-transform generating function by an explicit angular contour integral. This provides a constructive replacement for separate inversion-measure variation bounds and does not require a fixed-twist trajectory decomposition. A primitive of this projected function reproduces the high-spin retarded germ in its initial convergence region.

KMS crossing improves the geometry of interior residue points near the bounce, but it does not by itself control the transported branch. It also leaves an endpoint obstruction: the known image-OPE patches reach the bounce only as a boundary when the entire integration region is retained. The result below isolates a complete-correlator estimate that would suffice, while identifying where the direct positive norm and KMS identities stop providing that estimate.

## Projection from the actual trace

Use the current trace normalization

\[
g(z,\bar z)=\sum_{\Delta,\ell\ \mathrm{even}}
T_{\Delta,\ell}(z\bar z)^{(\Delta-6)/2}
U_\ell\!\left(\frac{z+\bar z}{2\sqrt{z\bar z}}\right).
\]

The identity

\[
U_\ell\!\left(\frac{z+\bar z}{2\sqrt{z\bar z}}\right)
=\frac{z^{\ell+1}-\bar z^{\ell+1}}
{(z-\bar z)(z\bar z)^{\ell/2}}
\]

gives, at fixed product \(p=z\bar z\),

\[
\Psi_p(w):=(w-p/w)g(w,p/w)
=\sum_{\Delta,\ell}T_{\Delta,\ell}
p^{(\Delta-\ell-6)/2}
\left[w^{\ell+1}-(p/w)^{\ell+1}\right].
\tag{1}
\]

Fix the branch of the power of \(p\). For an even cutoff \(J\), its positive Laurent part of degree at least \(J+1\) is

\[
\boxed{
A_J(p,z)=\frac1{2\pi i}\oint_{|w|=R}
\Psi_p(w)\,
\frac{z^{J+1}}{w^{J+1}(w-z)}\,dw.}
\tag{2}
\]

Initially choose a local OPE radius \(r_0<1\) and

\[
\frac{|p|}{r_0}<R<r_0,
\qquad |z|<R.
\tag{3}
\]

Both lightcone coordinates on the contour then lie in \(|w|,|p/w|<r_0\). The local radial construction supplies the germ on this contour, with its specified branch. Equation (2) extracts

\[
A_J(p,z)=\sum_{\substack{\ell\geq J\\\ell\ \mathrm{even}}}
\sum_\Delta T_{\Delta,\ell}
p^{(\Delta-\ell-6)/2}z^{\ell+1}.
\tag{4}
\]

Thus

\[
\Phi_J(p,s)=\frac{A_J(p,z)}{z^{J+1}},\qquad s=z^2,
\tag{5}
\]

is single-valued in \(s\) near zero. If exact fixed-twist measures happen to exist, then

\[
\Phi_J(p,s)=\sum_\sigma p^{\sigma/2-3}G_\sigma(s),
\qquad
G_\sigma(s)=\int_0^1\frac{d\nu_\sigma(x)}{1-sx}.
\tag{6}
\]

Equation (2) therefore relates the combined analytic functional of those measures to the complete trace. Equation (4), however, remains meaningful when the twist varies with spin; it does not freeze a moving trajectory or require a moment representation for it.

Let \(M(p,R)=\sup_{|w|=R}|g(w,p/w)|\). For \(|z|\leq r<R\), Cauchy's formula gives the explicit bound

\[
|A_J(p,z)|
\leq\left(R+\frac{|p|}{R}\right)M(p,R)
\left(\frac rR\right)^{J+1}\frac{R}{R-r}.
\tag{7}
\]

Differentiating the kernel in (2) gives

\[
|\partial_zA_J(p,z)|
\leq\left(R+\frac{|p|}{R}\right)M(p,R)
\left(\frac rR\right)^J
\left[\frac{J+1}{R-r}+\frac r{(R-r)^2}\right].
\tag{8}
\]

At finite \(N\), the local radial estimate bounds \(M\) by the thermal-exterior norm times the norm of the current-pair state, on the domain (3). This is the actual thermal functional from [radial monodromy](radial-monodromy.md), not a normalized Gibbs trace set equal to one. An \(N\)-uniform version of that norm estimate is additional information.

## A complete-correlator reconstruction

Apply the following primitive to the sector with \(\Delta-\ell>4\); any lower-twist or lightcone-supported contribution must be separated consistently and retained elsewhere, as in [complete inversion](complete-inversion.md). This subtraction need not preserve positivity. Bounds for the full trace and for the subtracted part must both be retained when using (7)–(8).

Define, initially by continuation from positive real \(q\),

\[
\mathcal P_J(q,z)=\frac1{2i}
\left[
\int_0^{e^{i\pi}q}A_J(p,z)\,dp
-\int_0^{e^{-i\pi}q}A_J(p,z)\,dp
\right].
\tag{9}
\]

The paths retain their different winding in \(p\), even when their endpoints have the same coordinate. With

\[
q=4u^2t(1-t),\qquad z=2iut,
\]

the high-spin spatial-current retarded germ is

\[
\boxed{
R_{\mathrm{high}}(u)
=-\frac{4\pi u}{3}\int_0^1dt\,
\left.\partial_z\mathcal P_J(q,z)\right|_{z=2iut}.}
\tag{10}
\]

The derivative holds \(q\) fixed before the displayed substitution. This identity is first justified where the local OPE, angular projection, and beta integral converge absolutely, for example on sufficiently small compact subsets of \(|u|<1/2\) in the right half-plane with the stated low-twist control.

To check the normalization on one term, put \(\sigma=\Delta-\ell\) and \(b=(\sigma-4)/2>0\). Equation (4) contributes \(Tp^{b-1}z^{\ell+1}\), so (9) contributes

\[
T\frac{\sin(\pi b)}b q^b z^{\ell+1}.
\]

Inserting this into (10) gives the beta-integral coefficient \(TW_{\Delta,\ell}u^{\Delta-3}/3\) of the current trace reduction. The sign uses \(\sin[\pi(\sigma/2-3)]=-\sin(\pi b)\), and \(i^\ell=(-1)^{\ell/2}\). No inverse Mellin integral with uncontrolled vertical growth has been introduced.

This formula can retain cancellations between twists and families. Logarithmic terms obtained as controlled dimension derivatives are retained as well. It is a reconstruction of the initial germ; its use after continuation still requires a bound on the two branches in (9).

## A sufficient contour estimate

For a compact target set \(K\), parametrize the two paths in (9) by

\[
p_\pm(s)=e^{\pm i\pi}s q,
\qquad 0<s\leq1.
\]

Suppose the required transported branches of \(A_J\) are holomorphic in \(u\) there and admit a bound

\[
\frac{|q|}{2}
\left(
|\partial_z A_J^{+}(p_+(s),2iut)|
+|\partial_z A_J^{-}(p_-(s),2iut)|
\right)
\leq B_K(t,s),
\tag{11}
\]

with \(B_K\in L^1((0,1)^2)\). Then (10) defines a holomorphic function on the target domain by local dominated integration. Equations (2), (7), and (8) turn (11) into a sufficient estimate on actual trace correlators along explicitly chosen angular contours, provided the contours and their sheets can be transported without leaving the controlled domain.

For a planar conclusion, the majorant must be uniform in \(N\), and the initial germ must have the convergence and identification with the prescribed observable needed to pass to that limit. The stipulated integrated physical-strip limit alone supplies neither the local trace bounds nor this branch transport. Constants may depend on finite coupling; the geometry must have a shared margin along the coupling tail.

## Where the direct angular domain stops

The tempting deformation takes an inversion contour around the positive \(v\)-cut to a circle satisfying (3). At fixed product

\[
p=-4u^2t(1-t),
\]

the spin kernel has poles at \(v=\pm2iut\). Their residues evaluate the trace at

\[
z=2iut,\qquad \bar z=2iu(1-t),
\tag{12}
\]

or at the simultaneously reversed coordinates. In the primitive (9), the second coordinate is more generally \(\bar z=2iu b\), with

\[
t>0,\qquad b>0,\qquad t+b\leq1.
\tag{13}
\]

These points cannot be placed in a direct positive KK tube by KMS alone. For \(\operatorname{Re}u>0\), their two imaginary parts have the same sign. Every simultaneous thermal image or reflection acts on the coordinates as

\[
(z,\bar z)\longmapsto(n\pm z,n\pm\bar z),
\]

possibly followed by interchange of \(z\) and \(\bar z\). Such maps preserve the sign of \(\operatorname{Im}z\operatorname{Im}\bar z\). The direct KK representation instead requires opposite imaginary signs. KMS can improve a local radial patch, but cannot convert these residues into directly damped screening matrix elements.

There is also an explicit angular gap. Let \(0<\theta=\arg u<\pi/2\), choose \(\arg p=-\pi+2\theta\), and write \(\phi=\arg v\). The two directly controlled KK wedges are

\[
0<\phi<2\theta,
\qquad
-\pi<\phi<-\pi+2\theta.
\tag{14}
\]

The kernel poles have angles \(\pi/2+\theta\) and \(-\pi/2+\theta\), outside the respective wedges by \(\pi/2-\theta\). At the bounce the controlled wedges are the first and third quadrants, while the poles lie in the second and fourth. Thus this cut-to-circle deformation cannot be justified using only the established direct angular norm bound. This is an obstruction to that proposed proof, not a theorem excluding every possible contour representation.

## The geometric improvement from KMS

KMS crossing relates the physical thermal germ to its image-channel expansion; the standard form is \(g(z,\bar z)=g(1-z,1-\bar z)\) on their common initial domain. The thermal bootstrap uses precisely this image-channel OPE; see [Iliesiu et al., equation (6.2)](https://arxiv.org/html/1802.10266v2). For the current trace, its established tensor reduction retains this scalar-valued crossing relation with the appropriate path convention.

At \(u_b=(1+i)/2\), put \(a=2iu_b=-1+i\). The coordinates in (13), translated by one, obey

\[
|1+at|^2=1-2t+2t^2<1,
\qquad
|1+ab|^2=1-2b+2b^2<1
\tag{15}
\]

for interior parameters. This is a genuine improvement over their unshifted magnitudes. On the trimmed triangle

\[
t\geq\delta,\qquad b\geq\delta,\qquad t+b\leq1,
\qquad0<\delta<\tfrac12,
\]

both magnitudes are bounded by

\[
r_\delta=\sqrt{1-2\delta+2\delta^2}<1.
\tag{16}
\]

Perturbing \(u\) changes either coordinate by at most \(2|u-u_b|\). Consequently the trimmed image coordinates stay in a common local OPE bidisk on

\[
\boxed{|u-u_b|<\frac{1-r_\delta}{2}.}
\tag{17}
\]

If the transported residue branch has been identified with a controlled image-channel germ, (17) and its thermal-exterior norm give a constructive bound for this interior contribution. The branch identification is an additional requirement, not a consequence of the coordinate inequality.

The full triangle loses this margin at its endpoints. A sufficient image-coordinate condition for every \(0<t,b<1\) is

\[
|1+2iu|<1,
\qquad\text{equivalently}\qquad
|u-i/2|<\tfrac12.
\tag{18}
\]

This follows by convexity of the unit disk along the segment from \(1\) to \(1+2iu\). It is a larger coordinate patch than the original \(|u|<1/2\) disk in some directions, but the bounce lies on its boundary. Immediately beyond \(|1+2iu|=1\), an endpoint interval leaves the image patch. The neighboring original patch does not repair it, since the other coordinate approaches \(2iu_b=-1+i\), whose modulus is \(\sqrt2\).

Low-twist subtraction or beta powers can make an already-controlled endpoint singularity integrable. They do not establish holomorphic continuation of the endpoint branch outside the known patch. Equation (11) therefore still needs a crossed lightcone endpoint estimate.

## KMS transports the winding

Coordinates alone do not specify the values in (9). If \(K\) is the crossing map \((z,\bar z)\mapsto(1-z,1-\bar z)\), analytic continuation of its identity conjugates a loop around \(\bar z=0\) into a loop around \(\bar z=1\):

\[
K M_{\bar z=0}K^{-1}=M_{\bar z=1}.
\tag{19}
\]

It does not turn that loop into the identity. The two-image word involving the original \(z=1\) cut and the extra \(\bar z=0\) winding remains a two-image word after crossing. Replacing a transported value by the principal image-OPE value would discard that word.

At finite \(N\), a radial unitary bounds a local monodromy only on the radial state and thermal functional for which it is defined. Passing from one image channel to another still needs the thermal-to-radial comparison described in [radial monodromy](radial-monodromy.md). Its norm is not supplied by the direct KK inequality. At planar order, even a valid finite-\(N\) channel estimate needs a common \(N\)-bound before it can be used in (11).

## Result of the constructive attempt

Equations (2) and (10) provide an exact initial-germ representation in terms of a projection of the complete trace, retaining moving twists and complete-family cancellations. They replace a separate-measure problem by the concrete contour majorant (11).

KMS supplies the strict interior geometric margin (17), conditional on identifying the transported branch. It supplies neither that identification nor a uniform endpoint estimate, and its image group cannot map the relevant residues into a direct positive KK tube. The full known image patch touches the bounce without providing an open neighborhood around it.

The useful next input is therefore a bound on the specified image-channel transport and its crossed lightcone endpoint, strong enough for (11), with planar uniformity. Repeating the direct angular estimate or applying KMS only to endpoint coordinates does not furnish that input. No affirmative or negative result for the SYM proposition is obtained from this contour deformation alone.
