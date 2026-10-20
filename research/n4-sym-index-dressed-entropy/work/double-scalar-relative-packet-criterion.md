# Relative packet criterion

Date: 2026-10-20. An actual whole normal sweep supplies a sufficient criterion for identifying an interior affine packet with a broad exterior cycle. Its complete inner term and every polar incidence must be retained. A closed affine cycle by itself does not satisfy that criterion.

For a clipped packet, the boundary class in relative homology is an additional obstruction. Even when clipping faces have fixed complex hyperplane realizations, topology alone does not give the required packet norm. The actual endpoint period or primitive remains a quantitative input. The short scope example below concerns an abstract arrangement, not the full physical kernel.

The actual current is the stopped current of [damping-side exceptional prism](double-scalar-damping-prism.md). Its fixed-width source pairing is [clipped source transfer](double-scalar-clipped-source-transfer.md), and the central tree-flag estimate is [normalized merged jet](double-scalar-normalized-merged-jet.md). Those results are used without reopening their construction or source estimates.

## Whole-sweep interior criterion

Work in a fixed physical normal chart of complex dimension \(d=O(D)\), with affine polar arrangement
\[
\mathcal A_c=\bigcup_{e}\{\ell_e(z)=c_e\},
\qquad
X_c=\mathcal U\setminus\mathcal A_c.
\tag{1}
\]
The coefficient of the meromorphic top form retains the full physical kernel. Pole multiplicities affect that form but not the following chain identity.

Suppose an actual oriented normal prism \(P\), of real dimension \(d+1\), has unpunctured boundary
\[
\partial P=\Gamma_{\rm out}-\Gamma_{\rm in}.
\tag{2}
\]
There is no clipping or endpoint side face in this interior statement. Excise every polar sheet met by \(P\), using the inherited orientations and retaining all higher-incidence pieces. Define \(L_{\rm tot}\) to be the resulting complete polar boundary with the sign convention
\[
\partial P_{\rm exc}
=\Gamma_{\rm out}-\Gamma_{\rm in}-L_{\rm tot}.
\tag{3}
\]
At a multiple intersection this is one grouped punctured-prism boundary; independently chosen simple-residue indentations are not its definition. The boundary of the entire punctured chain fixes its corner incidences.

Consequently the complete packet
\[
\Gamma_{\rm pkt}:=\Gamma_{\rm in}+L_{\rm tot}
\tag{4}
\]
satisfies
\[
\boxed{[\Gamma_{\rm pkt}]=[\Gamma_{\rm out}]
\quad\hbox{in }H_d(X_c).}
\tag{5}
\]
For a closed holomorphic top form on \(X_c\), their periods agree by Stokes. Equation (5) uses the actual supplied prism, not merely the assertion that \(\Gamma_{\rm pkt}\) is closed.

The polar sum \(L_{\rm tot}\) alone is the exterior packet only when the inner term in (4) is included elsewhere with the required sign, is null homologous, or is proved to have zero period for the exact form under consideration. Having crossed all visible poles does not eliminate \(\Gamma_{\rm in}\).

For the broad star comparison, suppose
\[
\Gamma_{\rm out}=\sum_\sigma a_\sigma T_\sigma
\tag{6}
\]
as an actual cycle or through a supplied central tree-flag conversion. Here \(T_\sigma\) are the uniformly clear broad star tori used in the central coefficient theorem. If the affine offsets are small enough that these tori stay clear throughout
\[
c_e\longmapsto \tau c_e,\qquad 0\le\tau\le1,
\tag{7}
\]
the same exterior representatives and coefficients \(a_\sigma\) can be used throughout that contraction.

For example, for the pair arrangement \(z_i=0\), \(z_i-z_j=c_{ij}\), take
\[
r_{\sigma(j)}
=\rho\left(\frac12+\frac{j}{4d}\right),
\qquad
|c_{ij}|\le\frac{\rho}{8d}.
\tag{8}
\]
Then
\[
|z_{\sigma(j)}-z_{\sigma(i)}-\tau c_{ij}|
\ge\frac{\rho|j-i|}{8d}
\tag{9}
\]
on every \(T_\sigma\), uniformly in \(\tau\). Coordinate poles have their corresponding fixed radial clearance. This verifies the exterior comparison directly, even though the full affine complements can change topology when offsets collide.

If one outer component is a central tree flag, its accepted conversion has coefficient mass at most \(d!\). If the actual construction supplies \(H\) such whole sweeps, with the original signed coefficient mass bounded by \(H\), then
\[
\sum_\sigma|a_\sigma|\le H\,d!.
\tag{10}
\]
The history allowance \(H=\exp[O(D\log(N+D))]\), together with \(d=O(D)\), is compatible with the requested coefficient budget. The broad full-kernel estimate is then applicable to this exterior class. Equation (10) is conditional on the complete whole-sweep representation (2)–(4); it does not construct that representation for an arbitrary stopped component.

Even in one complex dimension, the loop around one of two nearby affine poles is closed but need not be the loop around their full packet. The missing pole is an independent affine homology class. Thus “interior and closed” cannot replace the supplied outer boundary in (6).

## Relative boundary class

Now suppose each actual clipping face has a specified fixed complex hyperplane realization. Let
\[
B_c=\left(\bigcup_\nu B_\nu\right)\cap X_c
\tag{11}
\]
be their union with its polar intersections removed. A clipped \(d\)-chain \(\Gamma\) with \(\partial\Gamma\subset B_c\) defines a class in \(H_d(X_c,B_c)\).

The long exact sequence of the pair contains
\[
H_d(X_c)\longrightarrow H_d(X_c,B_c)
\mathop{\longrightarrow}^{\delta}H_{d-1}(B_c)
\longrightarrow H_{d-1}(X_c),
\qquad
\delta[\Gamma]=[\partial\Gamma].
\tag{12}
\]
In particular, a relative class comes from an absolute class exactly when its incidence boundary vanishes in \(H_{d-1}(B_c)\). This is the standard pair-sequence criterion; see [Hatcher, Algebraic Topology, Section 2.1](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf).

The criterion also has a direct chain meaning. If \(\partial\Gamma=\partial S\) for a \(d\)-chain \(S\) lying in \(B_c\), then \(\Gamma-S\) is closed. Conversely, an absolute representative of the same relative class provides such a filling after the corresponding chain correction.

For a meromorphic holomorphic \(d\)-form \(\Omega\), regular on \(X_c\), its pullback to every smooth complex clipping hyperplane is zero. Thus a filling \(S\subset B_c\) has
\[
\int_S\Omega=0,
\qquad
\int_\Gamma\Omega=\int_{\Gamma-S}\Omega.
\tag{13}
\]
Use a stratified chain in the union of hyperplanes; their lower intersections cause no exception to this degree argument. This statement requires the clipping faces to lie in the supplied fixed complex hyperplanes. A real clipping inequality or a moving endpoint does not by itself provide that realization.

Two independent conditions are therefore required before invoking a closed broad packet estimate:

* The actual relative incidence class must admit the filling in (13), or the endpoint contribution must remain explicitly present.
* The resulting absolute class must belong to the exterior full-packet class in (5)–(6).

The first condition does not imply the second. An absolute affine residue can still isolate only part of a confluent packet.

For a prism with side face \(F\), the actual identity is
\[
\partial P_{\rm exc}
=\Gamma_{\rm out}-\Gamma_{\rm in}+F-L_{\rm tot},
\qquad
[\Gamma_{\rm in}+L_{\rm tot}]
=[\Gamma_{\rm out}+F].
\tag{14}
\]
If \(F\) is contained in \(B_c\), it is a relative chain correction and its top-form period vanishes as in (13). If it is not, its period remains. Neither circumstance permits deleting the Leray incidence pieces where a polar sheet meets that side face. They are part of \(L_{\rm tot}\) and of the boundary equality.

In particular a nonzero class \(\delta[\Gamma]\) rules out a prism ending at an absolute outer cycle with all its side correction confined to \(B_c\). Such a prism would itself furnish the forbidden filling.

## Norm scope

The partial-face obstruction in [clipped cluster jet](double-scalar-clipped-cluster-jet.md) already rules out an arrangement-only norm theorem. A compact growing-rank example is
\[
J_{\varepsilon,D}[1]
=\frac1{(D!)^2}\int_{[0,L]^{2D}}
\frac{\Delta(P)^2\Delta(Q)^2}
{\prod_{i,j}(P_i+Q_j+\varepsilon)^3}\,dP\,dQ
\ge
\varepsilon^{-D^2}e^{-CD^2-CD\log(D+1)}.
\tag{15}
\]
For the lower bound, restrict \(P_i/\varepsilon,Q_i/\varepsilon\) to intervals of length \(1/[4(D+1)]\) centered at \(i/(D+1)\). The scaling degree is \(-D^2\), and the product of their normalized pair gaps costs only \(e^{-O(D^2)}\). The Weyl factors and interval widths cost \(e^{-O(D\log(D+1))}\). At positive \(\varepsilon\), no pole crosses the cube; its complete clipping boundary has the usual unit incidence coefficients. The norm-one source is constant. Thus \(\varepsilon\asymp N^{-2}\) produces a \(D^2\log N\) loss despite those topological data. This is an abstract fixed-multiplicity example, not the physical full \(Q\)-kernel. Its extra physical zeros or endpoint cancellations must be examined in the actual endpoint operator.

## Required endpoint input

A fixed complexification of the clipping faces is useful: it makes the incidence class and the allowed Stokes corrections precise. It is not a norm theorem. For a nontrivial endpoint packet, one must additionally identify the actual boundary period or primitive, including its coefficient, and estimate it in the same Cauchy-dual norm.

Such a primitive can contain a logarithmic or power singularity when a polar hyperplane approaches the clipping face. Its presence is compatible with finite-dimensional relative homology. Replacing it by an unspecified closing cap hides rather than bounds that singularity.

The useful separation is therefore exact. A complete interior whole sweep with a known exterior boundary can use the broad full-packet estimate. A clipped component must first retain its relative incidence class and any nonvanishing endpoint operator. The physical endpoint calculation, including any cancellation or subtraction, supplies information that neither the arrangement topology nor the interior central-jet theorem contains.
