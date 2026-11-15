# A covariant vector source at the Rindler horizon

A covariant derivative source can have a stronger massive-resolvent expansion than its individual orthonormal components suggest. On the Euclidean Rindler cigar, a regular scalar mode has \(d\phi_n=O(\rho^{n-1})\). For \(0<\operatorname{Re}n<1\), the ordinary component gradient norm diverges, but the physical vector branch has finite de Rham graph energy. The missing tip boundary term accounts exactly for the discrepancy.

For a massive Proca field, the longitudinal source \(J=d\phi_n\) has the exactly local response \(J/M^2\). A conserved source \(J=*d\phi_n\) reduces to a scalar Bessel resolvent. More generally the correction to the local inverse depends only on the scalar curl \(dJ\), not on the separate component gradients. A regular curvature multiplier in the two-form coupling \(B\cdot(tF)\) gives a concrete application on a product Rindler geometry: \(d(tF)=dt\wedge F\) is regular enough to yield an \(O(M^{-4}\operatorname{poly}|n|)\) exchange remainder.

These are exact covariant model results. They show why the fractional-power sharpness example in [the scalar cutoff estimate](horizon-source-cutoff.md) cannot be assigned to a physical tensor source solely from its component power law. They do not establish the kinetic or source map for a warped type-IIB black brane.

The subsequent [warped two-form theorem](warped-two-form-source.md) extends the specified model to the actual AdS black-brane exterior, with its weighted curl domain, source lift, and boundary response retained. Its identification with an allowed physical IIB channel remains separate.

## Geometry and analytic pairing

Use

\[
ds^2=d\rho^2+\rho^2d\theta^2,
\qquad 0<\rho<\infty,
\qquad \operatorname{vol}=d\rho\wedge\rho d\theta.
\tag{1}
\]

Initially \(n\) is a positive integer Euclidean frequency. Its continuation lies in \(\operatorname{Re}n>0\), with radial regular branch \(\rho^n\). The factors \(e^{\pm in\theta}\) below label the two separated modes; for noninteger complex \(n\) they are bookkeeping for an analytically continued radial problem, not single-valued fields on a smooth periodic disk.

For radial functions write

\[
d_{\pm n}f=f'\,d\rho\pm\frac{in}{\rho}f\,\rho d\theta,
\qquad
K_n=-\partial_\rho^2-\rho^{-1}\partial_\rho+n^2\rho^{-2}.
\tag{2}
\]

The angular factors are suppressed after multiplication. The star operator obeys \(*d\rho=\rho d\theta\), \(*(\rho d\theta)=-d\rho\). We use a transpose bilinear pairing between opposite angular labels:

\[
B_0(f,g)=\int_0^\infty\rho f g\,d\rho,
\]

\[
B_n(f,g)=\int_0^\infty
\left(\rho f'g'+\frac{n^2}{\rho}fg\right)d\rho
=\mathcal B(d_{-n}f,d_{+n}g).
\tag{3}
\]

Here \(\mathcal B\) contracts the orthonormal vector components and integrates with \(\rho d\rho\). Both arguments depend holomorphically on the same variable \(n\); there is no complex conjugation in a response formula. Ordinary Hilbert norms and sesquilinear pairings are used only to estimate its absolute value. They relate the adjoint scalar pencil to \(K_{\bar n}\).

Choose a real smooth cutoff \(\chi\), equal to one near zero and zero outside a fixed compact interval, and set

\[
f_n(\rho)=\chi(\rho)\rho^n.
\tag{4}
\]

On a fixed strip \(0<\sigma_0\leq\operatorname{Re}n\leq\sigma_1\), put \(N=1+|n|\). Then \(f_n\) belongs to the scalar form domain and \(d_{\pm n}f_n\) is in proper-volume \(L^2\), with

\[
\|f_n\|\leq C,\qquad
\|d_{\pm n}f_n\|\leq CN.
\tag{5}
\]

Crucially,

\[
K_nf_n=-\chi''\rho^n-(2n+1)\chi'\rho^{n-1}
\tag{6}
\]

is supported on the cutoff annulus. For every fixed \(q\geq1\),

\[
\|K_n^qf_n\|\leq C_qN^{2q-1}.
\tag{7}
\]

The annulus is separated from the tip, and every further application of \(K_n\) increases the polynomial degree in \(n\) by at most two. No analyticity of \(\chi\), or all-order Gevrey estimate for its derivatives, is asserted.

## The vector domain differs from a component Friedrichs domain

For \(A=e^{in\theta}(a\,d\rho+b\,\rho d\theta)\), direct calculation gives

\[
*dA=b'+b/\rho-in a/\rho,
\qquad
\delta A=-a'-a/\rho-in b/\rho.
\tag{8}
\]

With \(c_\pm=a\pm ib\), the Hodge Laplacian diagonalizes as

\[
\Delta_1A\longleftrightarrow
(K_{n+1}c_+,K_{n-1}c_-).
\tag{9}
\]

For the regular scalar \(\rho^ne^{in\theta}\),

\[
c_+[d\phi_n]=0,
\qquad c_-[d\phi_n]=2n\rho^{n-1},
\qquad d(d\phi_n)=\delta(d\phi_n)=0
\tag{10}
\]

near the tip. Thus it is a square-integrable vector for \(\operatorname{Re}n>0\), despite its singular component at \(0<\operatorname{Re}n<1\).

For real \(0<n<1\), put \(\mu=1-n\). The selected helicity is \(\rho^{-\mu}\), whereas the scalar Friedrichs realization of \(K_{n-1}=K_\mu\) selects \(\rho^\mu\). Replacing the covariant field by two independent scalar Friedrichs components therefore changes the branch inherited from positive integer Euclidean frequency.

The actual cancellation is visible without a naming convention for self-adjoint extensions. For real \(n\), with \(D_\nu=\partial_\rho+\nu/\rho\),

\[
q_H(A):=\|dA\|^2+\|\delta A\|^2
=\frac12\int_0^\infty\rho
\left(|D_{n+1}c_+|^2+|D_{1-n}c_-|^2\right)d\rho.
\tag{11}
\]

Take the maximal graph form with these first-order expressions square-integrable. A helicity expansion \(c_-=A_0\rho^{-\mu}+B_0\rho^\mu+\cdots\) has \(D_\mu c_-=2\mu B_0\rho^{\mu-1}+\cdots\). Integration against a test vector with arbitrary irregular trace forces \(B_0=0\) in the associated natural operator domain. Thus this nonnegative realization retains the branch (10). Its component Friedrichs counterpart instead forces \(A_0=0\). At \(n=1\) the regular continuation selects the constant helicity branch and excludes its logarithmic partner.

The boundary term omitted by a component-gradient argument is explicit:

\[
\int_\epsilon^R\rho
\left(|dA|^2+|\delta A|^2-|\nabla A|^2\right)d\rho
=\left[|a|^2+|b|^2+2\operatorname{Re}(in b\bar a)\right]_\epsilon^R.
\tag{12}
\]

For (10), the bracket equals \(2n^2(1-n)\rho^{2n-2}\); it cancels exactly the divergent component-gradient integral. For \(d f_n\), the de Rham derivatives away from the tip are controlled by (6). The same conclusion holds for \(*d f_n\).

At complex \(n\), the squared graph norm (11) is not itself the analytic pencil. The domain and the first-order cancellation depend on \(n\), so the common scalar form \(a+n^2b\) cannot simply be assigned to the two helicities. The source-specific continuation below instead uses scalar intertwining and preserves the regular branch explicitly.

## Scalar inverse and its polynomial bound

Let \(m=M>0\), \(h=m^{-2}\), and

\[
R_n=(m^2+K_n)^{-1}
\tag{13}
\]

with the scalar \(\rho^n\) branch at zero and decay at infinity. Its exact Green formula is

\[
\begin{aligned}
(R_nf)(\rho)={}&I_n(m\rho)
\int_\rho^\infty K_n^{\rm Bes}(mr)f(r)r\,dr\\
&+K_n^{\rm Bes}(m\rho)
\int_0^\rho I_n(mr)f(r)r\,dr.
\end{aligned}
\tag{14}
\]

The superscript distinguishes the modified Bessel function from the radial operator. The coefficient follows from [DLMF 10.28.2](https://dlmf.nist.gov/10.28#E2); the endpoint branches follow from [DLMF 10.30.1–2](https://dlmf.nist.gov/10.30). For a source with the behavior of (4), the output has \(R_nf=O(\rho^n)\) and no \(\rho^{-n}\) scalar branch. Its derivative therefore has the vector branch (10).

The scalar rotated energy estimate is

\[
\operatorname{Re}\frac{\langle u,(m^2+K_n)u\rangle}{n}
=\frac{\operatorname{Re}n}{|n|^2}
\left(m^2\|u\|^2+\int\rho|u'|^2d\rho\right)
+\operatorname{Re}n\int\rho^{-1}|u|^2d\rho.
\tag{15}
\]

Hence, uniformly on the fixed right-half-plane strip,

\[
\|R_ng\|\leq C N h\|g\|,
\qquad
\|d_{\pm n}R_ng\|\leq C N\sqrt h\|g\|.
\tag{16}
\]

The second inequality uses the energy equation, not a derivative of the first. Formula (14) supplies the analytic branch; (15)–(16) bound it without estimating large-imaginary-order Bessel functions separately.

## Exact Proca reduction through the scalar curl

The vector Proca pencil is

\[
P_m=m^2+\delta d.
\tag{17}
\]

Let \(J_\pm\) have angular labels \(\pm n\), proper-volume \(L^2\) components, and scalar curl

\[
dJ_\pm=c_\pm\operatorname{vol}.
\]

Assume the curl source has the scalar regular branch, the vector has the inherited regular branch, and the outer decay or compact support makes the integrations below legitimate. On the two-form sector, \(d\delta=\Delta_2\) is exactly the scalar operator \(K_n\) after removing \(\operatorname{vol}\). The differential identity

\[
\boxed{
P_m^{-1}J_+
=hJ_+-h\delta[(R_nc_+)\operatorname{vol}]}
\tag{18}
\]

is exact. Applying \(m^2+\delta d\) verifies it using \((m^2+d\delta)R_n=1\). It chooses the inherited vector branch because differentiating \(R_nc_+=O(\rho^n)\) gives (10). There is no added singular solution at the tip.

Pairing (18) with \(J_-\) and integrating by parts gives

\[
\boxed{
\mathcal B(J_-,P_m^{-1}J_+)
=h\mathcal B(J_-,J_+)
-h B_0(c_-,R_nc_+).}
\tag{19}
\]

The potentially dangerous tip term is proportional to \(\rho\) times a tangential component of \(J_-\) times \(R_nc_+\). For \(J_-=O(\rho^{n-1})\) and \(R_nc_+=O(\rho^n)\), it vanishes as \(\rho^{2\operatorname{Re}n}\). This is the covariant integration-by-parts condition relevant here; it does not require \(\nabla J\in L^2\).

Equation (16) yields

\[
\boxed{
\left|\mathcal B(J_-,(P_m^{-1}-h)J_+)\right|
\leq C N h^2\|c_-\|\|c_+\|.}
\tag{20}
\]

This establishes a polynomial complex-frequency bound for these sources while bypassing a common-form assertion for the full vector pencil.

For \(J_\pm=d_{\pm n}f_n\), the curl is zero and the response is exactly local:

\[
P_m^{-1}d_{\pm n}f_n=h\,d_{\pm n}f_n.
\tag{21}
\]

For the conserved source \(J_\pm=*d_{\pm n}f_n\), \(\delta J_\pm=0\), \(c_\pm=-K_nf_n\), and (18) becomes

\[
P_m^{-1}(*d_{\pm n}f_n)=*d_{\pm n}R_nf_n.
\tag{22}
\]

The full Hodge massive inverse \((m^2+\Delta_1)^{-1}\) likewise sends \(d f_n\) to \(dR_nf_n\) and \(*df_n\) to \(*dR_nf_n\), in the inherited branch. For Proca, however, the exact source uses the algebraic longitudinal formula (21); confusing the two operators would introduce a spurious longitudinal correction.

## Fixed-order exchange expansion

For the conserved source in (22), let \(g_n=K_nf_n\). Then

\[
\mathcal Q_n(h)
:=\mathcal B(*d_{-n}f_n,P_m^{-1}*d_{+n}f_n)
=hB_n(f_n,f_n)-h B_0(g_n,R_ng_n).
\tag{23}
\]

By (7), (16), and scalar transpose symmetry, for every fixed integer \(L\geq1\),

\[
\begin{aligned}
\mathcal Q_n(h)
={}&hB_n(f_n,f_n)
-\sum_{k=0}^{L-1}(-1)^k h^{k+2}
B_0(g_n,K_n^kg_n)\\
&+(-1)^{L+1}h^{L+1}B_0(g_n,R_nK_n^Lg_n),
\end{aligned}
\tag{24}
\]

and the last line has absolute bound

\[
C_L h^{L+2}N^{2L+3}.
\tag{25}
\]

Every integration by parts at the tip is legitimate: \(f_n\) and \(R_nf_n\) have scalar flux \(O(\rho^{2\operatorname{Re}n})\), and \(K_n^qf_n\) is supported away from the tip for \(q\geq1\). Thus (24) is a controlled fixed-order expansion, not only a formal use of \(\Delta_1d=d\Delta_0\).

In particular, the local-inverse remainder is \(O(h^2N^3)\). If each source insertion carries the additional Schur factor \(h\), then

\[
h^2\mathcal Q_n(h)
=h^3B_n(f_n,f_n)+O(h^4N^3).
\tag{26}
\]

This is \(o(h^3)\) on every fixed logarithmic frequency window. No fractional power \(h^{3+\operatorname{Re}n}\) occurs in this covariant example, even though the individual vector components have exactly the power law used in the scalar sharpness example.

## A two-form coupling to a transverse Maxwell field

Consider the exact product metric

\[
ds^2=d\rho^2+\rho^2d\theta^2+dx^2
\tag{27}
\]

and fields independent of \(x\). A transverse Maxwell potential and its field strength are

\[
\mathcal A_\pm=a_n(\rho)e^{\pm in\theta}dx,
\qquad
F_\pm=(d_{\pm n}a_n)\wedge dx.
\]

A massive two-form restricted to \(B=\alpha\wedge dx\) has

\[
(m^2+\delta_3d_3)(\alpha\wedge dx)
=[(m^2+\delta_2d_2)\alpha]\wedge dx.
\tag{28}
\]

Thus the covariant coupling of this two-form to \(J_\pm=t(\rho)F_\pm\) reduces exactly to (18)–(20), with vector source \(t\,d_{\pm n}a_n\). Since \(dF_\pm=0\),

\[
dJ_\pm=dt\wedge F_\pm,
\qquad
c_\pm=\pm in\,\frac{t'(\rho)}\rho a_n(\rho).
\tag{29}
\]

Suppose near the tip

\[
t(\rho)=t_0+\rho^2\widetilde t(\rho^2),
\qquad
a_n(\rho)=\rho^n b_n(\rho^2),
\tag{30}
\]

with regular coefficient bounds polynomial in \(n\), and arrange compact support or adequate decay away from the tip. Then

\[
J_\pm=O(\operatorname{poly}N\,\rho^{n-1}),
\qquad c_\pm=O(\operatorname{poly}N\,\rho^n).
\tag{31}
\]

The proper-volume curl norm is finite throughout \(\operatorname{Re}n>0\). The factor \(t'=O(\rho)\) supplied by a smooth rotational scalar compensates the apparently singular field-strength component. Equation (20) proves an \(O(h^2\operatorname{poly}N)\) local-inverse error, or \(O(h^4\operatorname{poly}N)\) after two \(h\)-weighted mixings. Constant \(t\) gives an exactly local inverse because the source is closed.

If the even profiles in (30) have the required fixed number of derivatives, repeated \(K_n\) applied to \(c_\pm\) preserves the \(\rho^n\) regular branch. A fixed-order remainder follows by expanding the scalar curl resolvent as in (24); its constants depend on those profile derivatives. This observation is not an all-orders analytic or Gevrey claim for unspecified background profiles.

## Scope of the tensor improvement

The common positive scalar component form does not describe the physical vector continuation across \(\operatorname{Re}n=1\). Its failure here is a domain mismatch, rather than evidence for a loss of the proper mass suppression. The covariant Proca problem retains that suppression and improves the source-specific exchange estimate through its scalar curl reduction.

The two-form example retains a current field strength and a smooth radial multiplier, so its cancellation is more directly relevant than assigning a scalar massive operator to a differentiated Maxwell component. Transferring it to the black brane still requires the warped Hodge operator, the compactification mode, nonminimal and RR couplings, the physical constraint domain, and the complete source/contact matching. Some exact differential-form identities survive warping, but the scalar reduction (28), the inherited domains, and the uniform tower estimate must be rederived for that geometry. No such transfer is asserted here, and the bounce proposition remains undecided.
