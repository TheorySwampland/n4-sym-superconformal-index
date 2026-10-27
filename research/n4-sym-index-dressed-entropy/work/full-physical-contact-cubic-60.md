# Full physical contact cubic and positive filling

Date: 2026-10-27. Batch 60, baseline `7cf92a3`. The exploration entry was reread in full. This note incorporates the inherited-sheet issue into the actual full-source contour equation. An isolated reciprocal vector contact couples two portions of the same positive counting measure. Its local force equations have reflection monodromy; at the physical vector multiplicity they give a cubic spectral relation. A regular positive power-law filling through both portions is much more restrictive: the translated tangents must be perpendicular, and the density must vanish with exponent \(1/3\).

These are necessary local conditions for a contributing full-source saddle. They do not construct that saddle or establish its incidence or signed pressure. No numerical action, source scan, rank experiment, or old calculation is rerun. The complementary [common-current derivation](full-physical-sheet-current-60.md) explains why the sheet correction cannot be chosen independently at different shifted resolvent arguments.

## Physical contour and reciprocal contact

Let \(W\) be the complete balanced pair weight, \(K(z)=z\partial_z\log W(z)\), and let \(\mu\) be one positive eigenvalue counting measure on its actual support \(C\). Its ordinary force is

\[
F_\mu(z)=\int_C K(z/w)\,d\mu(w).
\tag{1}
\]

For the complete physical source, the Haar collision has logarithmic residue \(2\), and an uncancelled vector zero at \(p^{\pm n}\) has logarithmic residue \(1\). Suppose two distinct interior support points satisfy

\[
z_A=\zeta z_B,\qquad \zeta=p^n,
\tag{2}
\]

and the reciprocal contact is isolated at both outer points: apart from the Haar self-interaction and this pair, no other translated support or chiral divisor passes through either local neighborhood. The two local arcs are also separated from support endpoints. This is a local hypothesis; the full source outside these neighborhoods remains present.

Introduce logarithmic coordinates

\[
z=z_Ae^s\quad\hbox{near }z_A,\qquad
z=z_Be^s\quad\hbox{near }z_B.
\tag{3}
\]

Both contacting arcs now pass through \(s=0\). Denote them by \(C_A,C_B\), and write their measure forms as \(r_A(u)\,du,r_B(u)\,du\). Their local Cauchy transforms are

\[
R_A(s)=\int_{C_A}\frac{r_A(u)}{s-u}\,du,\qquad
R_B(s)=\int_{C_B}\frac{r_B(u)}{s-u}\,du.
\tag{4}
\]

The integrations in (4) stop at fixed points outside a smaller contact neighborhood. The omitted pieces only change the holomorphic backgrounds below.

More generally, give the contacting vector divisor a real strength \(0<b<2\). The physical value is \(b=1\). The source path used in Batch 59, which keeps \(f_1\) fixed and multiplies \(f_m\), \(m\ge2\), by \(\lambda\), has \(b=\lambda\); its remaining first-mode adjustment is holomorphic at this non-Haar contact. Locally,

\[
K(e^v)=\frac2v+\text{holomorphic},\qquad
K(\zeta^{\pm1}e^v)=\frac b v+\text{holomorphic}.
\tag{5}
\]

Consequently the actual ordinary stationarity equations become

\[
\boxed{\quad
2R_{A,\mathrm{av}}+bR_B+A=0\quad\hbox{on }C_A,
\qquad
bR_A+2R_{B,\mathrm{av}}+B=0\quad\hbox{on }C_B.
\quad}
\tag{6}
\]

Here \(A(s),B(s)\) are holomorphic in the smaller common neighborhood. They contain the complete remaining physical bath and the remote support. The average is the Haar boundary average on the indicated occupied arc. Away from the intersection the other Cauchy transform is evaluated on its ordinary physical side. Equation (6) is not a replacement of the bath by a constant: only its locally holomorphic contribution has been grouped into \(A,B\).

In applying (6) to a finite-rank saddle sequence, one must additionally justify convergence of the discrete force to these boundary equations away from the contact. Weak convergence of empirical measures by itself does not justify singular-force convergence.

## Reflection and contact exponent

Remove the analytic background by setting

\[
\begin{split}
a(s)&=R_A(s)+\frac{2A(s)-bB(s)}{4-b^2},\\
c(s)&=R_B(s)+\frac{2B(s)-bA(s)}{4-b^2}.
\end{split}
\tag{7}
\]

On \(C_A\setminus\{0\}\), the two values of \(a\) obey \(a_++a_-=-bc\); on \(C_B\setminus\{0\}\), \(c_++c_-=-ba\). Thus continuation across each arc is the reflection

\[
S_A=
\begin{pmatrix}-1&-b\\0&1\end{pmatrix},\qquad
S_B=
\begin{pmatrix}1&0\\-b&-1\end{pmatrix}
\quad\hbox{on }\binom a c.
\tag{8}
\]

Their product has determinant one and trace \(b^2-2\). A small loop around a transverse intersection of two full arcs crosses them in alternating order, twice each. Its gluing monodromy is conjugate to \((S_AS_B)^2\) or its inverse. The two eigenvalues are

\[
e^{\pm2\pi i\nu(b)},\qquad
\boxed{\quad
\nu(b)=\frac2\pi\arcsin\frac b2,\qquad 0<\nu(b)<1.
\quad}
\tag{9}
\]

Accordingly, when the local solution admits a power expansion, its noninteger exponents lie in \(\mathbb Z\pm\nu(b)\). This is a gluing statement for the coupled Cauchy problem. It does not supply independently selectable physical sheets: the two transforms still arise from the same actual measure as in (1).

For small bath strength,

\[
\nu(b)=\frac b\pi+O(b^3),\qquad
|s|^{\nu(b)}
=1+\frac b\pi\log|s|+O\!\left(b^2\log^2|s|\right)
\tag{10}
\]

at fixed nonzero \(s\). Thus a nonanalytic contact correction is already visible at first order as a logarithmic density term. An expansion in an analytic Chebyshev density misses this term. The expansion in (10) is nonuniform when \(b|\log|s||\) becomes order one; this observation is not a quantitative estimate of an actual saddle's contact-layer size.

## Cubic relation at the physical source

At \(b=1\), define three branches

\[
\ell_1=a,\qquad \ell_2=-a-c,\qquad \ell_3=c.
\tag{11}
\]

Crossing \(C_A\) exchanges \(\ell_1,\ell_2\), while crossing \(C_B\) exchanges \(\ell_2,\ell_3\). Their symmetric functions therefore have no jump across either arc:

\[
P(s)=-(a^2+ac+c^2),\qquad
Q(s)=ac(a+c).
\tag{12}
\]

They are holomorphic in the punctured contact neighborhood, and each branch satisfies the exact local relation

\[
\boxed{\qquad \ell^3+P(s)\ell+Q(s)=0.\qquad}
\tag{13}
\]

This local cubic does not assert that the complete physical force or global spectral problem is algebraic. The full elliptic bath determines \(P,Q\), the global matching, and the actual support.

For a regular bounded contact, assume the Cauchy transforms have at most logarithmic growth uniformly up to their one-sided arc boundaries. This holds, for example, for bounded piecewise Hölder density germs with the usual boundary control. Then \(P,Q\) have at most powers of logarithmic growth, so their isolated singularities at zero are removable. The local gluing monodromy is a three-cycle. A cubic with a simple root and one double root at zero could only have a transposition as its local root monodromy. Hence all three roots must coalesce here. Their sum is zero, giving

\[
P(0)=Q(0)=0,\qquad \ell_j(0)=0.
\tag{14}
\]

In the generic case \(Q'(0)\ne0\),

\[
\ell_j(s)=\omega_j[-Q'(0)s]^{1/3}+O(s^{2/3}),
\qquad \omega_j^3=1.
\tag{15}
\]

The density jumps then vanish with exponent \(1/3\). A bounded nonzero analytic density cannot simply pass through this physical transverse contact. Degenerate cubic coefficients or unbounded density require their own local analysis.

## Positive filling on all four half-arcs

There is a stronger condition if both contacting pieces are occupied on both sides. Suppose the actual arcs are \(C^{1,\alpha}\), transverse, and, after a common rotation of the local logarithmic coordinate, have unit tangents \(1\) and \(e^{i\theta}\), with \(0<\theta<\pi\). Suppose their positive line densities have controlled leading power expansions

\[
\begin{array}{ll}
d\mu_A=A_+t^\beta\,dt\ (t>0),&
d\mu_A=A_-|t|^\beta\,dt\ (t<0),\\
d\mu_B=B_+u^\beta\,du\ (u>0),&
d\mu_B=B_-|u|^\beta\,du\ (u<0),
\end{array}
\tag{16}
\]

to leading order, where all four amplitudes are strictly positive and

\[
-1<\beta<1,\qquad \beta\ne0.
\tag{17}
\]

The \(B\)-arc has coordinate \(s=e^{i\theta}u+O(|u|^{1+\alpha})\); the \(A\)-arc has \(s=t+O(|t|^{1+\alpha})\). Assume the remainder and boundary regularity allow the corresponding leading Cauchy asymptotics. The interval (17) includes integrable divergent powers and the generic bounded vanishing powers. It is an explicit local hypothesis, not a classification of every possible contact singularity.

For a straight reference arc, modulo a holomorphic germ, its leading Cauchy transform is

\[
\int_{-\varepsilon}^{\varepsilon}
\frac{A_{\operatorname{sgn}t}|t|^\beta}{s-t}\,dt
\equiv
\frac\pi{\sin\pi\beta}
\left[A_+(-s)^\beta-A_-s^\beta\right].
\tag{18}
\]

The branch is chosen separately in the upper and lower half-planes. Formula (18) follows first by the convergent Mellin integrals for \(-1<\beta<0\), then by subtracting the analytic cutoff term and continuing to \(0<\beta<1\). Curvature changes higher orders, not the displayed noninteger leading term.

Write \(C=\cos\pi\beta\), \(E=e^{i\pi\beta}\), and \(\phi=(1+\beta)\theta\). Equating the four noninteger force coefficients in (6) gives

\[
\begin{split}
2(A_+C-A_-)+b e^{-i\phi}(B_+E-B_-)&=0,\\
2(A_+-A_-C)+b e^{-i\phi}(B_+-B_-E)&=0,\\
2(B_+C-B_-)+b e^{i\phi}(A_+E^{-1}-A_-)&=0,\\
2(B_+-B_-C)+b e^{i\phi}(A_+-A_-E^{-1})&=0.
\end{split}
\tag{19}
\]

These equations retain the complex phases of the cross interaction. Dropping those phases would lose the positive-filling restriction.

The imaginary parts of the first two equations imply

\[
B_+\sin(\phi-\pi\beta)=B_-\sin\phi,
\qquad
B_+\sin\phi=B_-\sin(\phi-\pi\beta).
\tag{20}
\]

The two sines cannot both vanish because \(\beta\notin\mathbb Z\). Positivity then gives \(B_+=B_-\) and

\[
\phi=(1+\beta)\frac\pi2+k\pi.
\]

Since \(0<\theta<\pi\) and \(0<1+\beta<2\), only \(k=0\) is possible. The last two equations similarly give \(A_+=A_-\). Therefore the translated tangents must be perpendicular. With \(A=A_+=A_-\), \(B=B_+=B_-\), the real equations reduce to

\[
2A\sin\frac{\pi\beta}{2}=bB,
\qquad
2B\sin\frac{\pi\beta}{2}=bA.
\tag{21}
\]

Because \(A,B,b>0\), the sine is positive, \(A=B\), and its value is \(b/2\). We obtain the local necessary condition

\[
\boxed{\quad
\theta=\frac\pi2,\qquad
A_+=A_-=B_+=B_->0,\qquad
\beta=\nu(b)=\frac2\pi\arcsin\frac b2.
\quad}
\tag{22}
\]

In particular, the physical multiplicity \(b=1\) selects

\[
\boxed{\qquad \beta=\frac13.\qquad}
\tag{23}
\]

Thus an integrably divergent leading power cannot realize this positive four-half-arc crossing. Neither can the alternative bounded exponent \(2/3\) in the cubic monodromy class. The assertion is restricted to the controlled common-power setting (16)–(17). It leaves open endpoint contacts, missing half-arcs, several simultaneous divisor contacts, non-power singularities, and support without the assumed tangents.

The logarithmic coordinates matter in (22). In the original holonomy plane, the two vectors to compare are the tangent at \(z_A\) divided by \(z_A\) and the tangent at \(z_B\) divided by \(z_B\). They are the tangents after multiplication by the vector shift has aligned the two contacts.

## Contact mass coordinate

Under (22), let \(m_*\) be the mass at either contact and let \(t\) be its signed unit-tangent coordinate. Then

\[
m-m_*
=\frac{A}{1+\nu(b)}\operatorname{sgn}(t)|t|^{1+\nu(b)}
\,[1+o(1)].
\tag{24}
\]

The inverse positive-filling coordinate has exponent \(1/(1+\nu(b))\). At the full physical source this becomes

\[
t=\operatorname{sgn}(m-m_*)
\left(\frac{4|m-m_*|}{3A}\right)^{3/4}[1+o(1)].
\tag{25}
\]

This is distinct from the \(2/3\) inverse-mass exponent at an ordinary square-root soft endpoint. A contact-aware quantile discretization must resolve this interior \(3/4\) law and the two coupled arcs; an analytic one-cut density basis does not impose it.

## Consequence for the certified strong seed

The [Batch 59 certificate](full-physical-one-cut-vector-contact-59.md) proves an isolated transverse folded \(p\)-contact of the exact strong-phase pure seed. Its displayed pole derivative is

\[
y_+'(x_*)=
1.526748242256044\ldots
+0.01068035206957556\ldots i.
\tag{26}
\]

The folded cut is \(x(t)=1-d+dt\). Write \(J(z)=(z+z^{-1})/2\), \(h(z)=(z-z^{-1})/2\), and choose the contacting unfolded points with \(y_+(x)=J(z/p)\). Their logarithmic tangent ratio is exactly

\[
\frac{(d/h(z_A))}{(d/h(z_B))}
=\frac{h(z_B)}{h(z_A)}
=y_+'(x_*).
\tag{27}
\]

The two tangents are therefore nearly parallel, not perpendicular. The new [reciprocal-neighborhood certificate](full-physical-reciprocal-contact-60.py), with [outward output](full-physical-reciprocal-contact-60.json), uses the saved Batch 59 enclosures as input and checks the previously unchecked outer point. It excludes all eleven other pole branches for \(1\le n\le6\); the existing whole-cut bound excludes every \(n\ge7\). Thus the contact is isolated at both outer points. The chiral source remains analytic by the same whole-cut annulus guard. This is an additional local certificate, not a rerun of the old endpoint or contact solve.

The new certificate also encloses the tangent angle in
\[
0.006995375896337471
<\arg y_+'(x_*)<
0.006995375896337479
\]
and its real part above \(1.5267482422560432\).

Consequently, any proposed small-bath family that retains this transverse contact, converges to the seed in \(C^1\), and has positive four-half-arc power fillings of the type (16) cannot solve the ordinary full force equation for positive bath strength. Transverse contact persists under a small \(C^1\) perturbation, whereas (22) would require its tangent ratio to be purely imaginary. The nonzero real part in (26) stays separated from zero under such a perturbation. Both local isolation hypotheses of (6) are now certified for this exact seed.

This extends the earlier analytic-density obstruction to a specific nonanalytic positive-filling class. It does not exclude a continuation whose local geometry changes nonuniformly, whose support breaks or gains another component, or whose contact structure lies outside (16). In particular, the fractional exponent tending to zero as \(b\downarrow0\) explains why a smooth seed can be a singular limit without admitting an analytic density perturbation.

## Role of the inherited current

The residue correction from Batch 59 is exact as a comparison of contours. For a common contour difference \(J=C_{\mathrm{inh}}-C_{\mathrm{ref}}\), every folded integer has the form

\[
\kappa_{n,\pm}(x)=n_J(y_{n,\pm}(x)),
\tag{28}
\]

on a common analytic density chart. The [exact current equation](full-physical-sheet-current-60.md) further requires every divisor translate to carry a copy of one positive counting measure. These constraints prevent choosing local sheet integers merely to cancel the force jump of an unchanged smooth physical contour.

Equations (6), (13), and (22) describe one possible physical resolution: a coupled contact problem with vanishing density and constrained local geometry. A usable global construction would still need the actual common contour/current, endpoint and contact matching, positive mass trajectories, and the complete bath. It would then need original-cycle incidence and control of competing signed contributions before its action could become an index-pressure statement. Those global data are not supplied by the local cubic, and no pressure comparison is claimed here.
