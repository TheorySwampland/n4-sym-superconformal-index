# Full physical one cut positive filling

A complex endpoint and Chebyshev density become a positive filling on a complex eigenvalue arc when the cumulative mass has an inverse branch over the real interval \([0,1]\). That branch has a cubic soft-endpoint coordinate and can be continued locally from the pure first-mode density. The continuation must retain the full physical kernel, its vector-zero separation, and the chiral analytic domain. A positive filling arc is an empirical eigenvalue-counting contour; it does not by itself establish incidence of the original \(N\)-body integration cycle.

## Cumulative mass

Use the folded normalization of the [complete one-cut equation](full-physical-one-cut-equation-58.md):

\[
x(t)=1-d+dt,\qquad a=1-2d,\qquad
d\sigma=q(t)\frac{dt}{\pi\sqrt{1-t^2}},
\]

\[
q(t)=1+2\sum_{n\ge1}c_nT_n(t),\qquad q(-1)=0.
\tag{1}
\]

Assume that this is the full density and that its Chebyshev series converges normally on the protected complex neighborhood under consideration. Introduce

\[
t=-\cos u,\qquad x(u)=1-d-d\cos u
=1-2d\cos^2(u/2).
\tag{2}
\]

On the branch inherited from \(0<u<\pi\), the mass differential has no square root:

\[
d\sigma=\frac{q(-\cos u)}{\pi}\,du.
\]

Its exact primitive is

\[
\boxed{\quad
\mathcal M(u)=\frac{u}{\pi}
+\frac2\pi\sum_{n\ge1}\frac{(-1)^n c_n}{n}\sin(nu),
\qquad
\mathcal M'(u)=\frac{q(-\cos u)}{\pi}.
\quad}
\tag{3}
\]

In particular \(\mathcal M(0)=0\) and \(\mathcal M(\pi)=1\), even when the coefficients are complex.

The positive-filling condition is the existence of a continuous inverse branch

\[
\boxed{\quad
\mathcal M(u(s))=s,\quad 0\le s\le1,\qquad
u(0)=0,\quad u(1)=\pi,
\quad}
\tag{4}
\]

with \(q(-\cos u(s))\ne0\) for \(0<s\le1\), the prescribed soft behavior at zero, and the geometric and analytic guards below. On this contour \(d\sigma=ds\) is a positive measure. Equivalently, its interior follows \(\operatorname{Im}\mathcal M=0\) with strictly increasing real mass. Positivity of \(q\) on the undeformed real \(t\)-interval is not required.

## Soft endpoint and regular inverse

Suppose

\[
q'(-1)\ne0,\qquad q(1)\ne0.
\tag{5}
\]

Since \(q(-1)=0\), the soft-endpoint expansion is

\[
q(-\cos u)=\frac{q'(-1)}2u^2+O(u^4),\qquad
\mathcal M(u)=\frac{q'(-1)}{6\pi}u^3+O(u^5).
\tag{6}
\]

Set \(s=r^3\) and denote the regularized inverse by \(U(r)=u(r^3)\). It obeys

\[
\boxed{\quad
\frac{dU}{dr}=\frac{3\pi r^2}{q(-\cos U)},\qquad
U'(0)=\left(\frac{6\pi}{q'(-1)}\right)^{1/3}.
\quad}
\tag{7}
\]

The cube-root branch must be inherited continuously from the reference density; choosing it independently at successive parameter values can select a different outgoing trajectory.

An equivalent regular formulation avoids the apparent \(0/0\) in (7). The function

\[
A(u)=\mathcal M(u)/u^3,\qquad A(0)=q'(-1)/(6\pi)
\]

is analytic near zero. Choose its inherited cube root and solve

\[
U\,A(U)^{1/3}=r.
\tag{8}
\]

The derivative of the left side with respect to \(U\) at zero is nonzero. Thus \(U(r)\) is analytic there, with the expansion selected in (7).

For stable evaluation one may factor the exact soft condition:

\[
q(t)=(1+t)h(t),\qquad h(-1)=q'(-1).
\]

Then

\[
q(-\cos u)=2\sin^2(u/2)h(-\cos u),
\]

\[
A(u)=\frac1{2\pi}\int_0^1
v^2\operatorname{sinc}^2(uv/2)\,h(-\cos(uv))\,dv.
\tag{9}
\]

A nonzero residual in \(q(-1)=0\) changes the leading mass law to a linear one. It must be bounded as an endpoint error; silently subtracting that residual changes the density and is not a proof of the cubic law.

For the pure first-mode seed, \(q_0(t)=1+t\). Therefore

\[
\mathcal M_0(u)=\frac{u-\sin u}{\pi},
\tag{10}
\]

which maps the real interval \([0,\pi]\) increasingly onto \([0,1]\). This positive folded filling is available for any protected complex seed endpoint \(d_0\). Its existence does not require \(d_0\) to be real.

## Unfolded eigenvalue arc

Choose \(\sqrt d\) by continuation, and on a neighborhood of the mass trajectory choose

\[
b(u)=\sqrt{1-d\cos^2(u/2)},\qquad b(\pi)=1.
\]

Define

\[
z_\pm(u)=
\left(b(u)\pm i\sqrt d\,\cos(u/2)\right)^2.
\tag{11}
\]

Then \(z_+z_-=1\) and \((z_\pm+z_\pm^{-1})/2=x(u)\). At the soft endpoint,

\[
z_\pm(0)=\left(\sqrt{1-d}\pm i\sqrt d\right)^2,
\]

while \(z_\pm(\pi)=1\).

The normalized positive unfolded measure is the equal pushforward of \(ds/2\) onto the two branches. A single mass parameter \(m\in[0,1]\) is

\[
Z(m)=
\begin{cases}
z_-(u(2m)),&0\le m\le1/2,\\
z_+(u(2-2m)),&1/2\le m\le1.
\end{cases}
\tag{12}
\]

It satisfies \(Z(1-m)=Z(m)^{-1}\). Because \(q(1)\ne0\), both derivatives at the joining point agree:

\[
Z'(1/2)=\frac{2\pi i\sqrt d}{q(1)}.
\tag{13}
\]

The soft endpoints have \(Z(m)-Z(0)=O(m^{2/3})\), as required for a regular square-root density. Inverse-paired mass quantiles give finite configurations with unit determinant; at odd rank the central eigenvalue can be placed at \(1\). This constructs admissible eigenvalue positions, not an original-cycle saddle contribution.

## Local continuation from a positive seed

Let \(d_\lambda\) and the full \(q_\lambda\) be holomorphic in a source parameter \(\lambda\), with the normalization and exact soft condition in (1). Such holomorphy can follow from an invertible analytic Fredholm operator and a simple endpoint root, but those hypotheses must be supplied for the candidate family.

Suppose a reference filling satisfies (4), (5), and strict versions of the compact guards below. Near its soft endpoint, (8) gives an analytic inverse in \((r,\lambda)\). Near the folded midpoint, \(\mathcal M_\lambda'(\pi)=q_\lambda(1)/\pi\ne0\) gives the ordinary analytic inverse, with \(u_\lambda(1)=\pi\). On the compact interior of the reference trajectory, \(\mathcal M_\lambda'\ne0\) gives overlapping implicit-function neighborhoods. Uniqueness patches these local inverses into the same branch.

Consequently, for sufficiently small \(\lambda\)-variation, the positive filling and its unfolded arc persist holomorphically and retain all strict guards. This applies in particular to the explicit seed (10). It can be iterated along a source path as long as a compact protected inverse branch remains available. It does not assert continuation to the full bath merely from the existence of a formal endpoint root.

For a proposed endpoint of a long continuation, (4) still requires checking the connection to \(u=\pi\). An inverse branch that escapes the protected domain, meets another zero of \(q(-\cos u)\), or reaches a different preimage of mass one does not establish the desired regular filling.

## Compact geometric and physical guard

The following conditions are sufficient for the local continuation just described and are directly testable on a compact contour or protected homotopy.

* Keep \(d\ne0,1\), and keep \(1-d\cos^2(u/2)\ne0\) throughout the chosen simply connected neighborhood. These conditions preserve the unfolded square-root branch and the distinct soft endpoints.
* Require a simple mass path, with \(q(-\cos u)\ne0\) away from the soft endpoint and \(q'(-1)q(1)\ne0\). A convenient sufficient geometric condition is \(0<\operatorname{Re}u<\pi\) in the interior. Within this strip, \(u\mapsto-\cos u\) is injective. Together with the preceding square-root guard, the two unfolded arcs meet only at \(z=1\).
* Keep the full Chebyshev continuation analytic on a neighborhood containing the mass path and the homotopy used to reach it. Evaluating a finite polynomial outside a domain controlled for the full series does not supply this condition.
* Retain the chiral and vector guards for every pair of unfolded points, including the opposite branches at the same folded parameter.

For an exact whole-contour modulus test, define

\[
S(u)=\frac{|x(u)-1|+|x(u)+1|}{2}
=|d|\,|\cos(u/2)|^2+
|1-d\cos^2(u/2)|\ge1.
\]

The two solutions of \(z+z^{-1}=2x\) satisfy

\[
|x-1|+|x+1|=|z|+|z|^{-1}.
\]

Hence if \(S_*=\sup S(u)\) over the complete protected contour or homotopy, the exact associated bound is

\[
B_0=S_*+\sqrt{S_*^2-1},\qquad
|z_\pm|,\ |z_\pm|^{-1}\le B_0.
\tag{14}
\]

On the undeformed straight folded segment the supremum is \(S_*=|d|+|1-d|\), by convexity of the focal-distance sum. For a curved positive-filling path, its actual supremum must be controlled; checking only finitely many mass nodes does not establish it.

The sufficient complete chiral condition is

\[
XB_0^2<1.
\tag{15}
\]

It places every unfolded pair ratio in \(X<|\zeta|<X^{-1}\), where the full \(g_m\) source in the [complete kernel](full-physical-one-cut-equation-58.md) converges normally and the physical chiral poles are absent.

For the close-\(p\) vector family choose \(L\) with

\[
B_0^2P^{L+1}<1.
\tag{16}
\]

Every omitted vector factor is then uniformly nonzero. The finitely retained factors require the separate guard

\[
\inf_{\substack{1\le n\le L\\u,v\ \mathrm{on\ the\ protected\ contour}}}
|\mathcal D_{p^n}(x(u),x(v))|>0,
\]

\[
\mathcal D_{p^n}(x,y)
=(1-p^nz/w)(1-p^nw/z)(1-p^nzw)(1-p^n/(zw)).
\tag{17}
\]

For parameter continuation or action transport, these infima must hold on the entire relevant homotopy. A vector zero is not a pole of the original integrand, but it is a singularity of its logarithmic force and of this Fredholm representation. Crossing one requires an explicit continuation and residue prescription; avoiding it only on the final mass curve does not justify a prior unprotected straight-cut solve.

## Transported moment and saddle equality

Suppose the real \(u\)-interval and the inverse-mass contour are homotopic with fixed endpoints inside a domain where \(q(-\cos u)\) and the required observable are holomorphic. Cauchy's theorem gives, for every \(m\),

\[
\boxed{\quad
\rho_m
=\int_0^\pi T_m(x(u))\frac{q(-\cos u)}{\pi}\,du
=\int_0^1T_m(x(u(s)))\,ds
=\int_0^1 3r^2T_m(x(U(r)))\,dr.
\quad}
\tag{18}
\]

Thus the positive measure must reproduce the original full Fredholm moments. Equation (18) is a useful post-transport equality test, rather than a new moment ansatz. The folded positive measure has total variation one.

To transport the full saddle equation, also require the complete kernel and vector guards along the homotopy. Its regular kernel integral then transports by Cauchy's theorem. The Haar mean boundary term has analytic continuation

\[
-\frac2d\sum_{n\ge1}c_nU_{n-1}(t),
\]

from the exact Hilbert-transform identity. The full Fredholm identity therefore continues to the deformed cut, with its inherited Cauchy-transform sheets. This supplies equality of the full saddle force, provided the normally convergent density and the protected kernel are the same ones used in the original solve.

For the candidate action, the logarithms of the Haar and vector pair factors must also be continued along the same homotopy, with the diagonal regularization retained. Replacing them by new principal logarithms is not an action-transport argument. Once this protected transport is established, the complete action-tail bound from the kernel note can use total variation \(V=1\) and the actual curved-contour bound (14).

These criteria establish a positive continuum filling and its equality to the full-source formal saddle under explicit hypotheses. They do not establish that the original \(N\)-body cycle reaches this contour, that the saddle has nonzero incidence, or that other contributions do not cancel it.

## Inherited vector crossing correction

A vector-zero crossing need not be discarded if its continuation data are retained. The following correction is exact for a transverse crossing of a retained vector pole, separated from the density endpoints and other divisors. It is a residue of the continuum density integral, not an asserted residue contribution to the original \(N\)-body integral.

Write \(d\sigma(y)=w(y)\,dy\), where the density is analytically continued on its inherited sheet. For (1),

\[
w(y)=\frac{q((y-1+d)/d)}
{\pi d\sqrt{1-((y-1+d)/d)^2}}.
\tag{19}
\]

Fix one retained vector factor \(v=p^n\), and put

\[
s_x=\sqrt{x^2-1},\qquad
y_\epsilon(x)=
\frac{(1+v^2)x+\epsilon(1-v^2)s_x}{2v},
\qquad \epsilon=\pm1.
\tag{20}
\]

The choice of \(s_x\) exchanges the two labels; the pole paths and their contour data must be followed with that choice. For \(x^2\ne1\), exact partial fractions give

\[
\mathcal K_v(x,y)
=-\frac{2v\{(1+v^2)y-2vx\}}{\mathcal D_v(x,y)}
=-\frac12\sum_{\epsilon=\pm1}
\frac{y_\epsilon'(x)}{y-y_\epsilon(x)},
\]

\[
y_\epsilon'(x)=
\frac{1+v^2+\epsilon(1-v^2)x/s_x}{2v}.
\tag{21}
\]

In particular,

\[
\boxed{\quad
\operatorname*{Res}_{y=y_\epsilon(x)}
\mathcal K_v(x,y)w(y)\,dy
=-\frac12 y_\epsilon'(x)w(y_\epsilon(x)).
\quad}
\tag{22}
\]

Define the ordinary folded Cauchy transform on an oriented reference contour \(C_{\rm ref}\), directed from the soft endpoint to \(1\):

\[
G_{\rm ref}(z)=\int_{C_{\rm ref}}\frac{w(y)}{z-y}\,dy.
\]

Without a crossing,

\[
\int_{C_{\rm ref}}\mathcal K_v(x,y)\,d\sigma(y)
=\frac12\sum_{\epsilon=\pm1}
y_\epsilon'(x)G_{\rm ref}(y_\epsilon(x)).
\tag{23}
\]

At a fixed source parameter and on a fixed open piece of the \(x\)-contour, suppose the inherited contour difference on the density sheet is

\[
C_{\rm inh}-C_{\rm ref}
\ \sim\
\sum_{\epsilon=\pm1}\kappa_{v,\epsilon}\,
\partial B_{\rm CCW}(y_\epsilon(x)),
\qquad \kappa_{v,\epsilon}\in\mathbb Z.
\tag{24}
\]

Here a positive loop is counterclockwise. The homology comparison excludes density branch endpoints and all other pole classes. The integers in (24) are determined by the actual oriented continuation; neither the endpoint \(d\) nor the final pole locations determine them.

The inherited vector contribution is exactly

\[
\boxed{\quad
\int_{C_{\rm inh}}\mathcal K_v(x,y)\,d\sigma(y)
=\frac12\sum_\epsilon y_\epsilon'(x)
\left[
G_{\rm ref}(y_\epsilon(x))
-2\pi i\kappa_{v,\epsilon}w(y_\epsilon(x))
\right].
\quad}
\tag{25}
\]

Thus the correction is
\(-\pi i\sum_\epsilon\kappa_{v,\epsilon}y_\epsilon'w(y_\epsilon)\).
It is a density-evaluation term at a finite multiplicative shift, not a replacement of the correlated bath by a constant.

With the plus side defined as the left side of the oriented contour, the corresponding Plemelj convention is

\[
G_+(y)-G_-(y)=-2\pi i\,w(y),\qquad
\frac{G_+(y)+G_-(y)}2=\operatorname{PV}G(y).
\tag{26}
\]

Equations (24)–(26) fix the sign convention without guessing which side an actual continuation selects.

The contour must be partitioned into pieces on which the crossed pole paths and their integers \(\kappa_{v,\epsilon}\) are fixed. At piece boundaries where a shifted pole reaches the reference contour, use the inherited boundary value in (26). A pole meeting a soft endpoint requires a separate local branch-point analysis. Simultaneous pinches cannot be replaced by independent uncorrelated sign choices. All unrecorded vector factors and the complete chiral source remain protected as above.

At fixed \(d\), (25) is still linear in the full analytic density. It can therefore be added to the Fredholm equation, provided the density continuation at every shifted point is controlled. The corrected operator must be solved again; inserting a density obtained from an unprotected uncorrected solve does not establish the continued saddle.

### Multiplicative shifted cut equation

Let

\[
J(z)=\frac{z+z^{-1}}2,\qquad
h(z)=\frac{z-z^{-1}}2,\qquad
\Omega(z)=h(z)G(J(z)).
\]

For \(x=J(z)\) and the compatible choice \(s_x=h(z)\), the two roots are

\[
y_+(x)=J(z/v),\qquad y_-(x)=J(vz),
\qquad
y_\pm'(x)=\frac{h(v^{\mp1}z)}{h(z)}.
\tag{27}
\]

Multiplying the full folded saddle equation by \(h(z)\) therefore gives

\[
\boxed{\quad
\Omega_{\rm av}(z)
+\frac12\sum_{n\ge1}
\left[
\Omega^{[\kappa_{n,+}]}(z/p^n)
+\Omega^{[\kappa_{n,-}]}(p^nz)
\right]
+\sum_{m\ge1}g_m\rho_m(z^m-z^{-m})=0,
\quad}
\tag{28}
\]

with the complete \(g_m\) of the physical source. The notation in the vector terms means the inherited sheet

\[
\Omega^{[\kappa]}(\zeta)
=h(\zeta)\left[
G_{\rm ref}(J(\zeta))-2\pi i\kappa\,w(J(\zeta))
\right]
\tag{29}
\]

on the specified piece, with the density branch also inherited. Initially \(\kappa=0\). Only the finitely many crossed retained factors acquire the explicit correction; the complete tail remains present. The opposite large and small shift constants cancel in each paired term of (28).

Thus a recorded crossing produces a coupled equation between the physical cut and its \(p^{\pm n}\)-translates. The sheet and matching data are part of this equation. Formula (28) does not identify them automatically or assert that the translated cuts have independent physical fillings.

### Confluent folded midpoint

At \(x=1\) the two roots in (20) coalesce. Their separate derivatives diverge, although their common-sheet sum has a finite limit. Put

\[
Y=\frac{1+v^2}{2v}.
\]

Then the exact confluent formula is

\[
\boxed{\quad
\int\mathcal K_v(1,y)\,d\sigma(y)
=\frac{1+v^2}{2v}G(Y)
+\frac{(1-v^2)^2}{4v^2}G'(Y).
\quad}
\tag{30}
\]

For a common inherited winding \(\kappa\) around the coalesced pole, substitute
\(G\mapsto G-2\pi i\kappa w\) and
\(G'\mapsto G'-2\pi i\kappa w'\).
Equivalently, its residue against the density is

\[
-\frac{1+v^2}{2v}w(Y)
-\frac{(1-v^2)^2}{4v^2}w'(Y).
\tag{31}
\]

If the two pole paths have different inherited sheets as they approach this point, the common-sheet limit (30) cannot be imposed: the contour is passing between coalescing poles and its local pinch data must first be resolved.

These formulas allow a recorded vector crossing to modify the full-source linear density problem explicitly. They do not convert a strong pure cut that already meets vector zeros into a protected seed. A continuation from a last protected density can instead follow its curved filling contour before the crossing, or retain the actual correction (25) when the topology is known.

## Local obstruction at a transverse vector contact

The residue formula also gives a local obstruction to an uncorrected analytic-density saddle. Let \(C=\gamma(I)\) be a simple analytic oriented cut, and suppose one vector pole path from (20) has

\[
x_*=\gamma(t_*),\qquad
y_\epsilon(x_*)=y_*=\gamma(s_*),\qquad
t_*\ne s_*,
\tag{32}
\]

at two interior regular points. Assume \(x_*^2\ne1\), \(\gamma'(t_*)\gamma'(s_*)\ne0\), and

\[
\operatorname{Im}
\left(\frac{y_\epsilon'(x_*)\gamma'(t_*)}{\gamma'(s_*)}\right)\ne0.
\tag{33}
\]

This is the transverse-crossing condition: the shifted pole passes through the target cut rather than moving tangentially along it. Let \(\sigma=\pm1\) be the sign of the imaginary part in (33). Assume that \(w\) extends analytically near \(y_*\), \(w(y_*)\ne0\), and no other vector or chiral contact occurs at the same outer point \(x_*\).

Let \(\mathcal F_{\rm ref}(\gamma(t))\) be the ordinary reference-contour force, with no inherited sheet correction. The side after the crossing is the left side of the target contour when \(\sigma=+1\), and the right side when \(\sigma=-1\). Equations (23) and (26) therefore give

\[
\boxed{\quad
\lim_{t\downarrow t_*}\mathcal F_{\rm ref}(\gamma(t))
-\lim_{t\uparrow t_*}\mathcal F_{\rm ref}(\gamma(t))
=-\pi i\,\sigma\,y_\epsilon'(x_*)w(y_*).
\quad}
\tag{34}
\]

In the first limit \(t>t_*\), and in the second \(t<t_*\). The right side is nonzero: transversality implies \(y_\epsilon'(x_*)\ne0\). The Haar principal value is continuous at this interior regular point for an analytic density, and every other force term is continuous by the isolation hypothesis. Thus no other term supplies this jump.

It follows that the ordinary uncorrected force cannot vanish on both adjacent open pieces of the cut. Taking a principal value at the single contact point does not fix the obstruction, because it changes neither one-sided limit. An inherited sheet term such as (25), or other explicitly resolved contact data, is necessary if the same analytic density is to continue through this crossing.

This lemma does not apply when the density vanishes at the target, the crossing is tangential, a branch endpoint participates, or simultaneous contacts produce compensating jumps. Those cases require their own local equation.

### Consequence for an analytic bath continuation

Suppose a bath parameter \(\lambda\) multiplies this vector contribution by \(b(\lambda)\), with \(b(0)=0\) and \(b'(0)\ne0\). Let the seed cut and density have the contact (32)–(33), and suppose a proposed family \(\gamma_\lambda,w_\lambda\) varies analytically, with the density jointly analytic across the contact neighborhoods. A transverse contact persists for small real \(\lambda\): the real implicit-function theorem applied to

\[
y_{\epsilon,\lambda}(\gamma_\lambda(t))
-\gamma_\lambda(s)=0
\]

produces nearby interior contact parameters \(t_\lambda,s_\lambda\). The density and crossing derivative remain nonzero. Consequently the ordinary force has, for sufficiently small nonzero \(\lambda\), the nonzero jump

\[
-\pi i\,\sigma_\lambda b(\lambda)
y_{\epsilon,\lambda}'(\gamma_\lambda(t_\lambda))
w_\lambda(\gamma_\lambda(s_\lambda)).
\tag{35}
\]

Such a family cannot satisfy the uncorrected stationarity equation on both sides of the persisting contact.

Equivalently, away from \(t_*\), differentiate the proposed stationarity equation at \(\lambda=0\). Variations of the analytic seed density, endpoint, and regular pure-mode force are continuous in the outer coordinate. The first bath forcing has the jump

\[
-\pi i\,\sigma\,b'(0)y_\epsilon'(x_*)w_0(y_*),
\tag{36}
\]

so no jointly analytic density variation can solve that uncorrected first-order equation across the contact.

For the pure first-mode density \(q_0(t)=1+t\), \(w_0\) is nonzero at every interior regular folded point. Therefore any independently established isolated transverse vector contact of that seed satisfies the density hypothesis automatically. This gives a conditional obstruction to an ordinary analytic bath continuation from that seed; it is not an obstruction to a continuation that includes the required sheet/contact term, and it makes no claim that a vector zero is a pole of the original finite-rank integrand.
