# Cyclic Bethe period and boundary completion

Date: 2026-10-28. Status: exact full-source current identities and a completed period formula for specified component chains, awaiting independent review. The entry, current report, and [continuous-family construction](residue-noncancellation.md) were reread for this continuation. The original gauge-cycle incidence is not evaluated.

The cyclic sum of the three reduced rank-three Bethe denominators has only a simple normal pole. Its residue is a globally defined rational one-form on the elliptic-fiber parameter sphere, and every specified closed period is an explicit finite residue sum. Reciprocal critical points cancel when their winding numbers agree. This does not automatically give the contribution of the original gauge torus: averaging the three complete contour identities retains three assigned component chains and their caps. The exact difference between those data and a common incidence is recorded below.

## Physical fiber

Use the complete reduced kernel at effective nome \(P\), with electric fugacities \(\mathbf T\) satisfying \(T_1T_2T_3=P^2\). This includes \(P=p^m\), \(\mathbf T=\mathbf t^m\) on the actual cyclic rank-\(3m\) family. Write

\[
R(z)=-z\prod_{a=1}^3\frac{\theta_P(T_a z)}{\theta_P(T_a/z)},
\qquad
K(z)=z\partial_z\log R(z),
\tag{1}
\]

and let \(W\) be the complete unordered-pair elliptic-gamma kernel. Retain

\[
W(Pz)=R(z)W(z),\qquad
R(Pz)=R(z),\qquad
R(z^{-1})=R(z)^{-1},\qquad W(z^{-1})=W(z).
\tag{2}
\]

For a generic degree-three fiber, choose representatives

\[
R(A)=R(B)=R(C)=\xi,\qquad ABC=1,
\tag{3}
\]

and reduced quotient coordinates \((Z_1,Z_2)=(AB,A)\). The physical Bethe multipliers are

\[
A_1=R(AB)R(B),\qquad A_2=R(A)/R(B),
\qquad A_0=(A_1A_2)^{-1}.
\tag{4}
\]

All three equal one on the continuous component. Put \(F_i=1-A_i\) and

\[
\Omega=\frac{d\log Z_1\,d\log Z_2}{(2\pi i)^2},
\qquad \mathcal W=W(A)W(B)W(AB).
\]

The complete-fiber norm identity in [the cyclic pressure calculation](cyclic-bethe-pressure.md) is

\[
\boxed{
\mathcal W\big|_{\mathcal C}=\Xi(\xi)
=C_W\frac{(\xi+1)^2}{\xi},
\qquad
C_W=\frac14W(-1)W(\sqrt P)W(-\sqrt P)\ne0.
}
\tag{5}
\]

The square-root sign does not affect the product. The representative shifts needed to maintain \(ABC=1\) have total exponent zero, so (2) makes (5) single-valued. This note develops its current consequences; it does not identify a norm of the numerator with the completed residue weight.

The displayed forms use the pinned quotient-kernel normalization. Their contribution to the original SU(3) index retains the common factor \(\mathcal I_1(P,\mathbf T)^2/3!\). For the cyclic rank-\(3m\) lift the common physical factor is \(\mathcal I_1(p,\mathbf t)^{3m-1}/(3m)!\), together with the exact intra-orbit factor in the companion note. These nonzero factors multiply every period and cap identity below; none is replaced by an auxiliary U(1) theory or omitted from a physical weight.

On every regular fiber define inverse logarithmic velocities

\[
v_A=K(A)^{-1},\qquad v_B=K(B)^{-1},\qquad v_C=K(C)^{-1}.
\]

Differentiating (3) gives

\[
d\log A=v_A d\log\xi,\quad
d\log B=v_B d\log\xi,\quad
d\log C=v_C d\log\xi,
\qquad v_A+v_B+v_C=0.
\tag{6}
\]

Every displayed identity extends meromorphically after normalization of the ordered fiber curve. Physical divisor points, ramification intersections, and vanishing normal determinants must be treated as boundary points of a current, rather than discarded.

## Exact period cocycle

Start with the unsymmetrized full form

\[
\Psi_{12}=\frac{\mathcal W\Omega}{F_1F_2}.
\tag{7}
\]

Let \(T_j\) multiply \(Z_j\) by \(P\). Every \(A_i\) is invariant under these translations, while \(T_j^*(\mathcal W\Omega)=A_j\mathcal W\Omega\). Hence the complete forms obey

\[
\boxed{
(T_1^*-1)\Psi_{12}=-\frac{\mathcal W\Omega}{F_2},
\qquad
(T_2^*-1)\Psi_{12}=-\frac{\mathcal W\Omega}{F_1}.
}
\tag{8}
\]

Choose a normal-circle prescription on a regular lifted component path, and denote the resulting normal residue one-form by \(\eta_{12}\). Changes of the normal coordinate can add an exact tangential differential; the closed-period statements below use the actual prescribed normal tubes. The simple-pole residues on the right of (8) are intrinsic and give

\[
T_j^*\eta_{12}-\eta_{12}=\nu_j,
\tag{9}
\]

with the equality understood for the translated normal prescription. The explicit physical one-forms are

\[
\boxed{
\nu_1=-\Xi(\xi)v_Av_B\frac{d\log\xi}{2\pi i},
\qquad
\nu_2=-\Xi(\xi)v_Bv_C\frac{d\log\xi}{2\pi i}.
}
\tag{10}
\]

To check the first formula, take \(h=F_2=1-R(A)/R(B)\). On the component,

\[
dh=-K(A)d\log A+K(B)d\log B,
\qquad
d\log Z_1\,d\log Z_2
=\frac{dh\,d\log A}{K(B)}.
\]

This gives \(\operatorname{Res}_{\mathcal C}(\mathcal W\Omega/F_2)=\Xi v_Av_B\,d\log\xi/(2\pi i)\). For the second formula,

\[
\left.\frac{F_1}{F_2}\right|_{\mathcal C}
=\frac{K(C)}{K(A)}=\frac{v_A}{v_C},
\tag{11}
\]

using (6). This proves (10). Since (8) has only a simple normal pole, its residue is unchanged by further gauge-period shifts: the factor \(A_j\) restricts to one. Thus \(\nu_j\) are genuine meromorphic forms on the component, even though \(\eta_{12}\) itself need not descend.

There is a nonzero exact cap at the actual doubled-flavor base point. Use the full physical notation of [the local group](residue-group.md): \(T=a^2\), \(V=P/a\), \(A=ae^w\), \(B=ae^{-w+cw^2+O(w^3)}\), and \(C=(AB)^{-1}\). Then

\[
\xi=c_aw^2+O(w^3),\qquad
\mathcal W=\frac{p_*}{cw^2}[1+O(w)],
\qquad K(A)K(B)=-\frac4{w^2}[1+O(w)].
\]

Consequently

\[
\boxed{
\operatorname{Res}_{w=0}\nu_1=\frac{p_*}{2c}\ne0,
\qquad \nu_2\text{ is regular there}.
}
\tag{12}
\]

Here residue means the coefficient of \(dw/(2\pi i w)\). For a small positively oriented component loop \(\gamma\) around this point and its actual normal tube, one gauge-period representative shift therefore changes the tube integral by exactly \(p_*/(2c)\). The original untwisted normal residue is regular at this point, as proved in the companion note; the shifted tube has this nonzero period. This is an actual physical boundary discrepancy, not an abstract ambiguity of a toy curve.

## A representative-invariant completion

The cocycle permits an explicit completion once a chain prescription is specified. On the logarithmic gauge cover put

\[
H_j=\frac{\log|Z_j|}{\log|P|},\qquad j=1,2.
\tag{13}
\]

Under \(T_j\), \(H_j\) increases by one; the other \(H\) is unchanged. Therefore

\[
\boxed{
\alpha_{12}=\eta_{12}-H_1\nu_1-H_2\nu_2
}
\tag{14}
\]

is independent of the gauge-period representative on the punctured component, with the normal-prescription exact differentials retained in periods. It is a smooth complex one-form, not generally a meromorphic one. Its curvature is explicit:

\[
d\alpha_{12}=-\mathcal K,
\qquad
\mathcal K=dH_1\wedge\nu_1+dH_2\wedge\nu_2.
\tag{15}
\]

Both \(dH_j\) and \(\nu_j\) descend, so \(\mathcal K\) is globally defined away from the stated punctures. For a specified oriented two-chain \(\Sigma\) with \(\partial\Sigma=\gamma_1-\gamma_0\), the completed relative period is

\[
\boxed{
\int_{\gamma_1}\alpha_{12}
+\int_\Sigma\mathcal K
=\int_{\gamma_0}\alpha_{12}.
}
\tag{16}
\]

When \(\Sigma\) meets punctures, excise small disks and add their oriented boundary periods to (16). At the physical base point (12), that boundary contribution is fixed by \(p_*/(2c)\), together with the chosen representative height \(H_1\). A change by one period requires the compensating cap \(-p_*/(2c)\).

Equations (14)–(16) specify a representative-invariant current from a reference component path, its swept two-chain, and its puncture caps. They do not choose those data for the original gauge torus. In particular, dropping the surface term in (16) would change the prescribed current. Nor is (14) declared to be a canonical bare Bethe contribution: it is the displayed completion associated with the physical logarithmic heights and the specified chain.

## Exact cyclic removal of the excess pole

The reduced rank-three cyclic denominator sum is especially useful:

\[
S=\frac1{F_1F_2}+\frac1{F_2F_0}+\frac1{F_0F_1}.
\]

The identity \(A_0A_1A_2=1\), with \(A_i=1-F_i\), gives the exact rational identity

\[
\boxed{
S=\frac1{F_0}+\frac1{F_1}+\frac1{F_2}-1.
}
\tag{17}
\]

Thus

\[
\Psi_{\rm cyc}=\mathcal W\Omega S
\tag{18}
\]

has only a simple pole along a smooth part of the continuous component. This is a full meromorphic identity, not a truncated normal expansion. Its residue is unaffected by a gauge-period shift, since multiplying a simple-pole form by \(A_j-1\) removes that component pole.

Using (10)–(11), the residue is

\[
\boxed{
\omega=\operatorname{Res}_{\mathcal C}\Psi_{\rm cyc}
=-\frac12\Xi(\xi)
\bigl(v_A^2+v_B^2+v_C^2\bigr)
\frac{d\log\xi}{2\pi i}.
}
\tag{19}
\]

For example, with \(h=F_2\) and \(L=F_1/F_2=v_A/v_C\), the simple-pole coefficient in (17) is \(1+L^{-1}-(1+L)^{-1}\). Multiplying it by \(\Xi v_Av_B\) and using \(v_A+v_B+v_C=0\) gives (19).

The symmetric function \(v_A^2+v_B^2+v_C^2\) is single-valued and meromorphic on the fiber-parameter sphere. Hence \(\omega\) is a genuine rational one-form in \(\xi\), rather than a form with the period cocycle (9). The complete source enters through the exact norm (5) and the full elliptic derivative \(K\).

## Explicit rational period

The rational form can be written without selecting inverse branches of \(R\). Use the additive coordinate \(u=\log z\) on the elliptic lattice generated by \(2\pi i\) and \(\log P\), with Weierstrass functions

\[
X=\wp(u),\qquad Y=\wp'(u),\qquad
Y^2=4X^3-g_2X-g_3.
\]

On the generic chart where the identity is a simple point of the fiber \(R=-1\), oddness under \(z\mapsto z^{-1}\) gives

\[
\frac{R(z)-1}{R(z)+1}
=k\frac{Y}{X-E}.
\tag{20}
\]

Indeed the left side is odd of degree three, vanishes at the three nonidentity two-torsion points, and has poles at the identity and a reciprocal pair. The right side has precisely that divisor for the corresponding \(E\), so their ratio is the nonzero constant \(k\). The identity triple-pole case is the meromorphic limit \(E\to\infty\) with the appropriate scaling of \(k\); it can also be treated directly with a multiple of \(Y\). No new physical approximation is made in (20).

Put

\[
z=\frac{\xi-1}{k(\xi+1)},\qquad
T=\frac{dz}{d\log\xi}=\frac{2\xi}{k(\xi+1)^2},
\tag{21}
\]

where this \(z\) is a slope coordinate on the parameter sphere, not a gauge eigenvalue. The fiber values \(X_i\) are the roots of

\[
P_z(X)=X^3-\frac{z^2}{4}X^2
+\left(\frac{Ez^2}{2}-\frac{g_2}{4}\right)X
-\frac{E^2z^2+g_3}{4}.
\tag{22}
\]

Define its discriminant and two constants by

\[
D(z)=\operatorname{disc}_X P_z(X),\qquad
\Delta_0=4E^3-g_2E-g_3,
\]
\[
Q(z)=g_2^2+12g_2E^2+36g_3E+3\Delta_0z^2.
\tag{23}
\]

The elliptic map has degree three, so \(\Delta_0\ne0\). The polynomial \(D\) is even of degree six, with leading coefficient \(\Delta_0/64\), on this chart.

Differentiating the line \(Y=z(X-E)\) gives

\[
v_i=\frac{T}{2}\frac{X_i-E}{P_z'(X_i)}.
\tag{24}
\]

Lagrange interpolation implies \(\sum_i v_i=0\). Its second symmetric sum gives

\[
\boxed{
\sum_i v_i^2=\frac{T^2Q(z)}{32D(z)}.
}
\tag{25}
\]

One direct check uses \(P_z(E)=\Delta_0/4\), \(P_z'(E)=3E^2-g_2/4\), and

\[
\sum_i\frac{(X_i-E)^2}{P_z'(X_i)^2}
=\frac{2}{D(z)}
\left(P_z'(E)^2-3P_z(E)(3E-z^2/4)\right).
\]

The bracket is \(Q(z)/16\), proving (25). Substituting (5), (21), and (25) into (19) yields the explicit completed cyclic form

\[
\boxed{
\omega=-\frac{C_W}{32k}\frac{Q(z)}{D(z)}
\frac{dz}{2\pi i}.
}
\tag{26}
\]

It decays as \(z^{-4}dz\) at infinity. Its finite poles are among the actual ramification roots of \(D\); coincident roots retain their complete Laurent residues. Formula (26) extends meromorphically through limiting Weierstrass charts by the intrinsic expression (19).

For any specified closed component path avoiding these punctures, project it to the slope sphere and let \(n_b\) be its winding number about a distinct pole \(b\). Then its exact cyclic residue period is

\[
\boxed{
\int_\gamma\omega
=\sum_{b}n_b\operatorname{Res}_{z=b}\omega.
}
\tag{27}
\]

For a simple root of \(D\), the residue is explicitly

\[
\operatorname{Res}_{z=b}\omega
=-\frac{C_W}{32k}\frac{Q(b)}{D'(b)}.
\tag{28}
\]

These are actual full-source period formulae once the integer winding chain is supplied. They do not supply that chain's original gauge-contour incidence.

## Boundary cancellation and remaining puncture

The norm divisor \(\{0,\infty,-1\}\) does not exhaust the boundaries of the cyclic residue form. The inverse Jacobian factors in (19) retain the ramification divisor of \(R\).

At the physical doubled-zero fiber, (12) and (19) give

\[
\operatorname{Res}_{\xi=0}\omega
=-\frac{p_*}{4c},\qquad
\operatorname{Res}_{\xi=\infty}\omega
=\frac{p_*}{4c}.
\tag{29}
\]

The first residue doubles when pulled back to the local ordered-fiber coordinate \(w\), since \(\xi=c_aw^2+\cdots\). The fiber \(\xi=-1\) is regular for (26), including the limiting chart with a triple identity point. The norm's quadratic zero there cancels the possible inverse-velocity singularity.

At any simple critical point \(u_c\) with \(\xi_c=R(e^{u_c})\notin\{0,\infty,-1\}\), one instead has

\[
\boxed{
\operatorname{Res}_{\xi=\xi_c}\omega
=-\frac{\Xi(\xi_c)\xi_c}
{2\,\partial_u^2R(e^{u_c})}\ne0.
}
\tag{30}
\]

To obtain it, write \(R=\xi_c+a_2(u-u_c)^2+\cdots\). The two merging inverse branches give
\(\sum v_i^2=\xi_c^2/[2a_2(\xi-\xi_c)]+O(1)\). Equation (19) then gives (30).

Additional ramification is forced for the actual doubled-flavor map. A degree-three elliptic map has total ramification six. Its double-zero and double-pole fibers each account for one, while any single further fiber, including \(\xi=-1\), accounts for at most two. Therefore ramification remains outside \(\{0,\infty,-1\}\). Simple points give the nonzero caps (30); exceptional coalescences require their complete higher Laurent data in (26), not deletion from the boundary chain.

There is nevertheless an exact closed-group cancellation. Inversion of gauge eigenvalues sends \(\xi\) to \(\xi^{-1}\), or \(z\) to \(-z\). Both \(D\) and \(Q\) are even, so paired residues at \(b\) and \(-b\) are opposite. Consequently

\[
\boxed{
n_b=n_{-b}\text{ for every pair}
\quad\Longrightarrow\quad
\int_\gamma\omega=0.
}
\tag{31}
\]

In particular, the complete oriented all-puncture boundary has zero period. This statement includes every ramification boundary, not only the visible poles of the numerator norm.

The full form explains the cap qualification. Exact inversion gives

\[
S(A_0^{-1},A_1^{-1},A_2^{-1})=1-S(A_0,A_1,A_2),
\]

so the pullback of \(\Psi_{\rm cyc}\) is \(\mathcal W\Omega-\Psi_{\rm cyc}\). A closed inversion-invariant normal tube away from physical divisors therefore has zero integral. A completed tube with physical caps retains the explicit integral of \(\mathcal W\Omega\) on those caps. It is not legitimate to remove that term using (31).

## Which chain the original index assigns

The three choices of fixed gauge vertex use the multiplier pairs \((A_1,A_2)\), \((A_2,A_0)\), and \((A_0,A_1)\). Their cyclic logarithmic coordinate changes have determinant \(+1\). Each has the exact twisted period-current identity of the pinned source, including all proper-face caps. Averaging those three complete identities is therefore an exact representation of the same original index.

It does **not**, by itself, replace their three transported component chains by a common chain. Let \(\gamma_{12},\gamma_{20},\gamma_{01}\) be the assigned oriented component currents, with their cap completions retained, and let \(\eta_{ij}\) be the corresponding normal forms. The averaged component pairing is

\[
\frac13\sum_{ij}\langle\eta_{ij},\gamma_{ij}\rangle.
\tag{32}
\]

Put \(\bar\gamma=\tfrac13\sum\gamma_{ij}\) and \(\bar\eta=\omega/3\). The exact algebraic separation is

\[
\boxed{
\frac13\sum_{ij}\langle\eta_{ij},\gamma_{ij}\rangle
=\langle\bar\eta,\bar\gamma\rangle
+\frac13\sum_{ij}
\langle\eta_{ij}-\bar\eta,\gamma_{ij}-\bar\gamma\rangle.
}
\tag{33}
\]

The first term is the explicit rational period (27), divided by three. The second retains the differences of the actual component incidences and their boundary completion. Cyclic covariance carries a chain to its cyclic image; it does not prove equality of the three chains on the punctured ordered-fiber curve. The nonzero cap (12) shows concretely that changing lifts without these data can change a period.

Thus a specified completed component contribution is determined by its projected winding numbers, the differences of the three assigned chains, and the corresponding cap or curvature chains. Equal incidence makes the second term vanish and permits direct use of (27). Equal reciprocal windings then imply the exact cancellation (31). Neither incidence condition has been established for the original gauge torus.

## Cyclic lift and limitation

The effective rational period admits a uniform bound through **all** of its ramification poles at the actual regulated benchmark. This bound does not require a contour to stay in a fixed compact part of the parameter sphere.

Put \(N=3m\), retain the original \(\beta=\pi/\sqrt{15}\), and set

\[
P_m=p^m=e^{-\beta m-i\pi m/5},\qquad
a_m=e^{-4\pi i m/5-\beta/(18m)}.
\tag{34}
\]

The effective electric fugacities are \((a_m^2,P_m/a_m,P_m/a_m)\), so their full physical balance is exact. For the normalized effective cyclic form

\[
\widetilde\omega_m=\omega_{\rm eff}/C_W,
\]

there are fixed \(C,K<\infty\) such that every sufficiently large \(m\) has six simple ramification poles, and

\[
\boxed{
\sum_b\left|\operatorname{Res}_b\widetilde\omega_m\right|
\le C m^K e^{\beta m/2}.
}
\tag{35}
\]

The sum includes the doubled-zero and doubled-pole fibers, both ordinary critical fibers, and both neck fibers. Any complete group of poles approaching one another obeys the same bound by summation. In particular, no uniform pole-separation hypothesis is hidden in (35).

### Complete ramification control

The balanced theta multiplier has the exact full-source rewrite

\[
\boxed{
R_{P,a}(Z)
=\frac{\theta_P(a^2Z)\theta_P(Z/a)^2}
{\theta_P(Z/a^2)\theta_P(aZ)^2}.
}
\tag{36}
\]

This follows from the theta shift and inversion identities applied to (1), not from deleting modes. At \(P=0\) it becomes

\[
R_{0,a}(Z)
=-\frac{(1-a^2Z)(Z-a)^2}
{(Z-a^2)(1-aZ)^2}.
\tag{37}
\]

The nonzero regular critical points of this rational function, apart from its prescribed doubled zero and pole, are the two roots of

\[
q_a(Z)=aZ^2+(a+1)^2Z+a.
\tag{38}
\]

Indeed direct differentiation gives

\[
\partial_ZR_{0,a}(Z)
=-\frac{(Z-a)(a-1)^3(a+1)q_a(Z)}
{(Z-a^2)^2(aZ-1)^3}.
\tag{39}
\]

The discriminant of (38) is

\[
(a^2+1)(a^2+4a+1),
\tag{40}
\]

which stays away from zero near every fifth root of unity. The two roots are nonzero, reciprocal, and separated from the physical zero and pole points there. Their values under (37) are distinct and avoid \(0,\infty,-1\). For the possible collision with one, use the exact identity

\[
R_{0,a}(Z)-1
=\frac{Z(a-1)^3(a+1)(Z+1)}
{(Z-a^2)(aZ-1)^2}.
\tag{41}
\]

At \(a\to1\), the critical roots tend to \(-2\pm\sqrt3\), so their critical values approach one with nonzero opposite coefficients of order \((a-1)^3\). They remain distinct. A direct elimination check for the value \(-1\) gives, up to a nonzero constant, the factor
\(a^2(a^2+1)^2(a^2+4a+1)^3\), which has no zero near the fifth roots. All these statements are elementary polynomial consequences of (37)–(40).

Since \(a_m\) is within \(O(m^{-1})\) of one of five fixed roots,

\[
c m^{-3}\le
|c(a_m)|\le C,
\qquad
c(a)=-\frac{(a-1)^3(a+1)}{a^2}.
\tag{42}
\]

Normal convergence of the theta product and its fixed derivatives makes \(R_{P,a}-R_{0,a}=O(P)\) on fixed neighborhoods of the two roots in (38), uniformly in this parameter family. Their simple critical-point derivatives in (39) are bounded below by a fixed power of \(m^{-1}\). The implicit-function estimate therefore preserves these two critical points and their critical values for \(P=P_m\). Their inverse second derivatives and the normalized residues (30) cost at most a fixed power of \(m\). Their distance from the value one is at least \(c m^{-3}\).

The remaining two critical points are in the elliptic neck. Choose either square root \(\rho=\sqrt P\) and put \(Z=\rho s\), where \(s\) stays in a fixed annulus containing \(\pm i\). The complete product gives, with any fixed number of \(s\)-derivatives,

\[
\theta_P(\rho b)=1-\rho(b+b^{-1})+O(P),
\]

and therefore (36) gives

\[
\boxed{
R_{P,a}(\rho s)
=1+c(a)\rho(s-s^{-1})+O(P).
}
\tag{43}
\]

The error is uniform for \(a\) in the five fixed small neighborhoods above. Dividing the logarithmic derivative by \(c(a)\rho\), its error is \(O(m^3|\rho|)\). Rouché's theorem on fixed small circles about \(\pm i\), followed by the simple-root estimate, gives

\[
Z_\pm=\rho\bigl(\pm i+O(m^K\rho)\bigr),
\]
\[
\xi_\pm=1\pm2i c(a)\rho+O(P),
\qquad
\partial_{\log Z}^2R(Z_\pm)
=\pm2i c(a)\rho\,[1+O(m^K\rho)].
\tag{44}
\]

In particular the neck values are distinct, their separation is bounded below by \(c m^{-3}|P|^{1/2}\), and they stay much closer to one than the two regular critical values. Formula (30), divided by \(C_W\), bounds each neck residue by \(Cm^K|P|^{-1/2}\). This is the exponentially large inverse cost explicitly retained in (35).

The physical double-zero coefficient at \(a\) has rational limit

\[
c_a^{(0)}=-\frac{a(1+a+a^2)}{(1-a^2)^2}.
\tag{45}
\]

Its inverse is bounded by a fixed power of \(m\), and the complete theta products change it by an exponentially small relative error on (34). Equation (29) consequently gives a polynomial bound for the two remaining normalized residues at \(\xi=0,\infty\).

These six points exhaust all ramification by the degree-three elliptic Riemann--Hurwitz count. They are distinct for every sufficiently large \(m\), including \(5\mid m\). Thus the derivation proves the required discriminant nonidentity for the actual regulated family rather than assuming genericity. The exponentially close neck pair is fully included. Any exceptional finite initial rank is handled by its complete local Laurent residue; it does not affect the asymptotic theorem.

There is also a fixed-degree algebraic route to the same size conclusion. On each class of \(m\) modulo ten, the Weierstrass data in (20)–(26) are meromorphic germs in \(\varepsilon=1/m\) and \(P\), after substituting \(a=a_0e^{-\beta\varepsilon/18}\). A nonzero analytic germ has a least nonzero \(P\)-coefficient, which in turn has a finite leading \(\varepsilon\)-order. Along \(P=e^{-\beta m}\) times its fixed phase, that term dominates its convergent tail. Hence such a germ and its inverse, when defined, cost at most \(e^{Cm}m^K\). Applying this to the nonzero discriminant, leading coefficient, and the rational residue coefficients gives the same bound, and allows complete grouped Laurent boundaries if a multiplicity is kept exactly. The explicit neck calculation identifies why a mere polynomial pole-separation estimate would fail.

### Entire specified period

For a closed winding current \(\gamma_m\), let

\[
W_m=1+\sum_b|n_{m,b}|
\]

be the total absolute integer winding weight of its projection about the distinct ramification poles. Equations (27) and (35) give the whole-period bound

\[
\boxed{
\left|\int_{\gamma_m}\widetilde\omega_m\right|
\le C W_m m^K e^{\beta m/2}.
}
\tag{46}
\]

No restriction to a fixed compact contour remains in this statement. It includes arbitrary finite sums of closed paths and complete groups of colliding poles.

The [complete normal-block calculation](cyclic-bethe-pressure.md) gives the actual algebraic scalar quotient

\[
\mathfrak A_m\,\frac{(\xi+1)^2}{\xi},
\qquad
\mathfrak A_m=
\frac{m^3}{(3m)!\,\mathcal I_1(p,\mathbf t)}
\frac{[\mathcal I_1(P_m,\mathbf T)^3C_W]^m}
{\prod_{r=1}^{m-1}d_{m,r}},
\tag{47}
\]

with \(\log|\mathfrak A_m|=O(m\log(m+1))\). Every original SU Cartan and Weyl factor in this quotient is displayed. Define its reduced cyclic density explicitly by

\[
\omega_m=\frac{\mathfrak A_m}{C_W}\omega_{\rm eff}
=\mathfrak A_m\widetilde\omega_m.
\tag{48}
\]

For every specified winding family with \(W_m\le e^{O(m\log(m+1))}\),

\[
\boxed{
\left|\int_{\gamma_m}\omega_m\right|
\le e^{O(m\log(m+1))},
\qquad
\lim_{m\to\infty}\frac1{(3m)^2}
\log\left(1+\left|\int_{\gamma_m}\omega_m\right|\right)=0.
}
\tag{49}
\]

More generally, \(\log W_m=o(m^2)\) still gives the zero added-one upper rate. Possible vanishing periods cause no exception. The bound is on every complete specified rational period, not on an isolated large residue or on a numerator alone.

Equation (48) defines the precise algebraic period being bounded. Its identification with the original rank-\(3m\) component still requires the original zero-mode measure and conormal conversion, the incidence differences in (33), and the physical caps. Those factors are not silently estimated by (49). In particular the original assigned winding numbers have not been proved to obey the displayed bound, and the result is not a four-charge coefficient estimate.

For the original rank \(N=3m\), the exact root-of-unity lift gives the numerator and normal blocks recorded in the companion note. A collective period shift of one moving orbit is a product of \(m\) original gauge-period translations. At the level of the **full original form**, its change is exactly

\[
\left(\prod_{j\in\mathcal O}T_j^*-1\right)\Psi_N
=-\sum_{j\in\mathcal O}
\left(\prod_{k<j}A_k\right)
\frac{\mathcal W_N\Omega_N}
{\prod_{i\ne j}(1-A_i)}.
\tag{50}
\]

Any fixed ordering of the orbit gives the same telescoping identity. It retains every original denominator, physical source, and SU Cartan factor. On a regular part where the component has exactly one tangent direction, the right side has ordinary normal residues and supplies the lifted cap current. Additional zero normal blocks require retaining the larger component current rather than using a simple determinant.

The nonzero Fourier blocks give the scalar quotient (47), but equation (50) and the incidence term in (33) remain. The root-of-unity multiplication identity does not determine them. All statements here preserve the original analytic family; none promotes a local twisted residue or a numerator norm to a coefficient lower bound.

No full original \(N=3m\) component weight, all-rank entropy statement, or four-charge extraction is evaluated. The concrete remaining data are now finite ramification winding numbers together with the actual transported cap, chain differences, and zero-mode measure conversion. The rational differentiation and resultant factorizations used above were checked by a short exact SymPy calculation; no numerical entropy calculation or independent review was performed.
