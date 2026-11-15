# Finite local-coordinate dependence of the RR ghost source

The newly evaluated double-$\partial\phi$ RR source test detects a finite change of the four-point local-coordinate section which leaves the previously calculated physical RR matrix unchanged. The dependence is on the section in the interior of moduli space, not only on the collision radii. This identifies concrete additional field-representative data needed before the ghost coefficient can be inserted into the shifted-state equation.

The result does not make the physical mass ambiguous. The change is a string-field redefinition and must be accompanied by the corresponding descendant part of the shifted field. It does show that the old physical four-point matrix and its logarithmic subtraction data do not determine this ghost coefficient by themselves.

## Exact descendant transformation

Let the outgoing chiral test and its lower-level partner be

\[
D=c\partial\phi\,e^{-\phi/2}S_Ae^{-ipX},
\qquad G=ce^{-\phi/2}S_Ae^{-ipX},
\qquad \alpha'p^2/4=-1.
\tag{1}
\]

They have total weights zero and minus one respectively. The superghost stress tensor gives

\[
L_1D=-\frac32G,\qquad L_1G=0.
\tag{2}
\]

Consequently the exact CCY puncture-map action on this test is

\[
e^{-sL_1}r^{L_0}D=D+\frac32sG.
\tag{3}
\]

The order in (3) matters: the scale acts on the original weight-zero test before $L_1$ produces $G$. There is no additional $r^{-1}$ multiplying that generated term. The right factor has the corresponding $\widetilde s$ transformation.

Use the four-point ordering $(\text{test},F,F,R)=(\infty,1,z,0)$. Exact inversion of the outgoing superghost descendant, including its nonprimary compensation, gives the factor

\[
g(z)=-\frac{1+z}{2}
\tag{4}
\]

relative to the ground test $G$. Let $\mathcal B(z,\bar z)$ denote that lower-test matter/superghost kernel with all specified spinor contractions retained. The new calculation in [rr-phi-ghost-four-point.md](rr-phi-ghost-four-point.md) therefore has $\mathcal K_0=g(z)g(\bar z)\mathcal B$. For a general puncture section its exact replacement is

\[
\boxed{
\mathcal K_{s,\widetilde s}
=\left[g(z)+\frac32s(z,\bar z)\right]
\left[g(\bar z)+\frac32\widetilde s(z,\bar z)\right]
\mathcal B(z,\bar z).}
\tag{5}
\]

This is a finite polynomial in the section parameters. It includes the single-$\partial\phi$ and ground-test kernels that a change of local coordinate requires. It does not approximate the matter correlator or change the external physical ket.

## A nonzero deformation away from every collision

In the full $K_++K_-$ source convention of the new kernel, evaluation of its exact rational matrix at $z=\bar z=2$ gives

\[
\mathcal K_0(2,2)=-\frac{162}{\sqrt2},
\qquad g(2)^2=\frac94,
\qquad \mathcal B(2,2)=-\frac{72}{\sqrt2}.
\tag{6}
\]

These numbers retain the specified unphysical outgoing spinor-test normalization. They do not use the physical two-RR-leg normalization factor.

Choose a smooth nonnegative bump $\chi$ supported in a sufficiently small disc about $z=2$, with support disjoint from $0,1,\infty$. Change the puncture section by

\[
s=\widetilde s=\epsilon\chi.
\tag{7}
\]

At the center of the disc, the first variation of (5) is

\[
\boxed{
\left.\partial_\epsilon\mathcal K_{s,\widetilde s}(2,2)\right|_0
=\frac{324}{\sqrt2}\chi(2)>0.}
\tag{8}
\]

By continuity the integrated variation is nonzero if the support is small enough and $\chi$ is not identically zero. Since (7) vanishes near every degeneration, it leaves the plumbing limit, collision power counterterms, logarithmic residues and collision-radius subtraction unchanged. The finite change is the ordinary convergent integral

\[
\delta\mathcal A_{\rm ghost}
=\int_{\operatorname{supp}\chi}d^2z\,
\left[\frac{3\epsilon\chi}{2}(g(z)+g(\bar z))
+\frac{9\epsilon^2\chi^2}{4}\right]\mathcal B(z,\bar z),
\tag{9}
\]

times the common amplitude prefactor. The section can be made permutation symmetric by extending this interior deformation over the permutation-related coordinate patches. The corresponding copies describe the same nonzero ghost-test change; the other external fields are weight-zero primaries and their local-coordinate changes act trivially.

For the previously used physical outgoing RR state, $L_1=\widetilde L_1=0$ and $L_0=\widetilde L_0=0$. Its four-point integrand is unchanged by (7). Thus a finite source representative can vary in the new ghost sector while every old physical kernel and boundary subtraction datum remains fixed.

## Consequence for the quadratic solve

The actual shifted-field equation remains the vector equality in [rr-closed-jordan-image.md](rr-closed-jordan-image.md),

\[
S_{R,2}=-\ell_2J_0-\ell_1(D_aJ_0+J_1)-Q\rho_2.
\tag{10}
\]

The newly calculated ordered kernel supplies a concrete nonzero matrix element of its interaction source. To use it in (10), one must specify the full four-point local-coordinate section, or explicitly transport the source and $\rho_2$ between sections. A collision-radius choice alone does not accomplish this, as (7)–(9) leave those radii unchanged.

An interior section change is part of the usual CCY string-field redefinition freedom; the accompanying field/descendant change is required, rather than an extra physical scalar counterterm. The first-order NS84 superghost companion in [flux-threeform-ghost.md](flux-threeform-ghost.md), the actual cubic source blocks, and both Jordan companions must be retained during that transport. No numerical mass coefficient follows from the finite raw ghost integral alone.
