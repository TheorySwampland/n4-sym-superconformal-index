# Full physical confined seed

For the exact strong physical parameters below, adding a real first-harmonic strength \(\tau\ge65536\) produces an actual small inversion-symmetric one-cut stationary measure with positive filling. The complete original bath is retained, and every vector-divisor multiplicity remains one. A contraction for the infinite analytic density, together with an explicit holomorphic mass transport, proves the result. One outward scalar certificate instantiates the bounds; no finite-mode saddle or numerical force residual is used as the existence proof.

The auxiliary source is not the original balanced source at \(\tau=0\). This result supplies a rigorous starting saddle for continuation. It does not establish continuation to zero boost or original-cycle incidence.

## Exact source and theorem

Fix

\[
p=e^{-1/17-i/10},\qquad x_1=x_2=x_3=x=e^{-1+17i/10},
\qquad q=x^3/p,
\]
\[
P=|p|=e^{-1/17},\qquad Q=|q|=e^{-50/17},\qquad X=|x|=e^{-1}.
\tag{1}
\]

Let \(W,K\) be the complete balanced physical pair and force. Change only the first source coefficient:
\[
f_1\longmapsto f_1+\tau,\qquad f_m\longmapsto f_m\ (m\ge2).
\]
The auxiliary pair and force are exactly
\[
W_\tau(z)=W(z)e^{\tau(z+z^{-1})},\qquad
K_\tau(z)=K(z)+\tau(z-z^{-1}).
\tag{2}
\]
The exponential factor creates no new pair divisor.

For every real \(\tau\ge65536\), there is a normalized even small-cut solution of
\[
\operatorname{PV}\int K_\tau(z/w)\,d\mu_\tau(w)=0
\]
on its occupied arc, with the following properties.

* The arc has a positive mass parametrization, is invariant under \(z\mapsto z^{-1}\), and has two regular square-root soft endpoints.
* With \(\eta=\tau^{-1}\), the endpoints are \(z_\pm=e^{\pm i\sqrt\eta A(\eta)}\), where \(A^2=2(1+\delta)\), \(A\to\sqrt2\), and \(\delta\to0\).
* The complete density coefficients and \(A\) depend holomorphically on \(\eta\) near zero. The solution is unique in the normalized even coefficient ball specified below, with the common rotation fixed by centering at \(z=1\).
* Every pair of points on the positive arc has logarithmic separation below \(0.011800131\), whereas the first non-Haar physical divisor is at distance greater than \(0.116018134\).

## Protected logarithmic kernel

Write
\[
k(u)=K(e^u)=\frac2u+L(u).
\tag{3}
\]
The remainder \(L\) is odd and holomorphic for
\[
|u|<d_p,\qquad
d_p=\left|-\frac1{17}-\frac i{10}\right|
=\frac{\sqrt{389}}{170}.
\tag{4}
\]
Indeed the first vector poles are at \(u=\pm\log p\). For \(|n|\ge2\), every logarithm of \(p^n\) has real part of magnitude at least \(2/17>d_p\); adding \(2\pi i\) cannot change this bound. Nonzero Haar periods are farther away, \(q\)-vector poles have real part of magnitude at least \(50/17\), and the nearest chiral divisor has real part of magnitude at least one.

Choose \(0<r<d_p\), and let
\[
C(r)\ge\sup_{|u|\le r}|L'(u)|.
\tag{5}
\]
Then \(|L(u)|\le C(r)|u|\) on this disk. The following formula makes \(C(r)\) computable with every omitted source term retained.

Use the exact split
\[
g_m=-\frac{q^m}{1-q^m}
+\frac{3(x^m-x^{2m})}{(1-p^m)(1-q^m)}.
\]
For a retained vector order \(L_p\), define
\[
d_n(r)=|1-p^n|-P^n(e^r-1),\qquad 1\le n\le L_p,
\tag{6}
\]
and require these numbers to be positive and \(e^rP^{L_p+1}<1\). A complete vector derivative bound is
\[
C_{\rm vec}(r)=
\sum_{n=1}^{L_p}\frac{2P^ne^r}{d_n(r)^2}
+\frac{2e^rP^{L_p+1}}
{(1-P)(1-e^rP^{L_p+1})^2}.
\tag{7}
\]

For a retained \(g\)-source order \(M_g\), put
\[
T_1(z)=z^{M_g+1}
\left(\frac{M_g+1}{1-z}+\frac{z}{(1-z)^2}\right),
\]
\[
G_1(B)=
\frac{3\{T_1(XB)+T_1(X^2B)\}}
{(1-P^{M_g+1})(1-Q^{M_g+1})}
+\frac{T_1(QB)}{1-Q^{M_g+1}}.
\tag{8}
\]
All arguments in (8) are below one when \(Xe^r<1\). Then
\[
C_g(r)=2\sum_{m=1}^{M_g}m|g_m|e^{mr}+2G_1(e^r)
\tag{9}
\]
bounds the complete remaining source derivative. Finally, the partial fraction expansion
\(\coth(u/2)-2/u=4u\sum_{n\ge1}(u^2+4\pi^2n^2)^{-1}\)
gives, with \(\alpha=r^2/(4\pi^2)\),
\[
C_{\rm Haar}(r)=\frac{1+\alpha}{6(1-\alpha)^2}.
\]
Thus
\[
\boxed{\quad C(r)=C_{\rm Haar}(r)+C_{\rm vec}(r)+C_g(r)\quad}
\tag{10}
\]
is a sufficient full-kernel bound. The gaps in (6) retain the actual \(p\)-phase. Equations (7)–(9) are complete tails, not a change of the source.

## Scaled semicircle equation

Set \(\eta=\tau^{-1}\) and use logarithmic coordinates \(\log z=i\sqrt\eta\,y\). After dividing the force by \(2i/\sqrt\eta\), the exact saddle equation becomes
\[
\operatorname{PV}\int\frac{d\nu(v)}{y-v}
=\int B_\eta(y-v)\,d\nu(v),
\]
\[
B_\eta(v)
=\frac{\sin(\sqrt\eta\,v)}{\sqrt\eta}
+\frac{\sqrt\eta}{2i}L(i\sqrt\eta\,v)
=v+\eta E_\eta(v).
\tag{11}
\]
The apparent square roots cancel in the power series for \(B_\eta\) and \(E_\eta\). They are analytic in \(\eta\), and
\[
E_0(v)=-\frac{v^3}{6}+\frac{L'(0)}2v.
\]
The limiting equation has the normalized positive semicircle of radius \(\sqrt2\).

Parameterize the complete even density by \(y=At\), \(-1<t<1\):
\[
d\nu(At)=\frac2\pi\sqrt{1-t^2}\,h(t)\,dt,\qquad
h(t)=1+\sum_{\substack{n\ge2\\n\ {\rm even}}}b_nU_n(t),
\qquad A=\sqrt{2(1+\delta)}.
\tag{12}
\]
Normalization is automatic because the \(U_n\) are orthogonal for the semicircle weight. The exact finite Hilbert transform identity is
\[
\operatorname{PV}\int_{-1}^1
\frac{\sqrt{1-s^2}U_n(s)}{t-s}\,ds
=\pi T_{n+1}(t).
\tag{13}
\]
Let
\[
g_{\eta,A,b}(t)=
\int_{-1}^1 E_\eta(A(t-s))
\frac2\pi\sqrt{1-s^2}\,h(s)\,ds
=\sum_{\substack{m\ge1\\m\ {\rm odd}}}g_m^{\,*}T_m(t).
\]
The coefficients \(g_m^{\,*}\) here belong to this scaled analytic function; they are not the physical source coefficients \(g_m\). Equations (11)–(13) are equivalent to the exact fixed point
\[
\boxed{\quad
\delta=-\frac{A\eta}{2}g_1^{\,*},\qquad
b_n=\frac{A\eta}{2}g_{n+1}^{\,*},
\quad n\ge2\ {\rm even}.
\quad}
\tag{14}
\]
In particular, the soft endpoint and normalization are solved together. No coefficient cutoff is introduced in (14).

## Explicit contraction

Use the Banach norm
\[
\|(\delta,b)\|
=|\delta|+\sum_{\substack{n\ge2\\n\ {\rm even}}}(5/4)^n|b_n|,
\qquad \|(\delta,b)\|\le\frac18.
\tag{15}
\]
On this ball \(|A|\le3/2\) and \(|dA/d\delta|\le1\). On the Bernstein ellipse \(E_{3/2}\), one has \(|t|\le13/12\), so
\[
|A(t-s)|\le \ell:=\frac{25}{8},\qquad -1\le s\le1.
\]
Require \(\eta\ell^2\le r^2\). From (5) and (11),
\[
|E_\eta(v)|\le M:=
\frac{e^r\ell^3}{6}+\frac{C(r)\ell}{2},
\qquad
|E_\eta'(v)|\le M_1:=
\frac{e^r\ell^2}{2}+\frac{C(r)}2
\quad (|v|\le\ell).
\tag{16}
\]
The complex measure in (12) has total variation at most \(1+\|b\|\le9/8\). This follows from the \(U_n\) orthonormality and Cauchy–Schwarz, which give semicircle-weighted \(L^1\) norm at most one for each \(U_n\).

For an odd function bounded by \(G\) on \(E_{3/2}\), its Chebyshev coefficients satisfy
\[
|g_1^{\,*}|+
\sum_{n\ge2,\ n\ {\rm even}}(5/4)^n|g_{n+1}^{\,*}|
\le\frac{48}{11}G.
\tag{17}
\]
Consequently the map in (14) has image norm at most
\[
\frac{81M}{22\tau},
\tag{18}
\]
and Lipschitz constant at most
\[
\frac{24}{11\tau}
\max\left\{
\frac98(M+\ell M_1),\frac32M
\right\}.
\tag{19}
\]
For (19), variation of the density costs at most its coefficient-norm variation; variation of \(A\) in the kernel costs at most \((25/12)M_1|dA|\), and \(|dA|\le|d\delta|\).

A sufficient explicit threshold is therefore
\[
\boxed{\quad
\tau\ge
\max\left\{
\frac{\ell^2}{r^2},\quad
\frac{648M}{11},\quad
\frac{48}{11}
\max\!\left[\frac98(M+\ell M_1),\frac32M\right]
\right\}.
\quad}
\tag{20}
\]
It makes the map contractive with constant at most \(1/2\), and places its fixed point in the smaller ball of norm at most \(1/16\). Banach's theorem proves existence and uniqueness in (15). The analytic parameter version, or uniform convergence of analytic iterates, gives holomorphic dependence on \(\eta\) near zero.

## Exact positive mass transport

The complex density in (12) can be transported to a positive filling without changing its moments or stationary force. Let
\[
h_s(t)=1+s(h(t)-1),\qquad
V(t)=\sum_{n\ge2,\ n\ {\rm even}}
\frac{b_nU_n'(t)}{n(n+2)},\qquad 0\le s\le1.
\]
Solve the holomorphic flow
\[
\boxed{\quad
\frac{dt_s}{ds}
=\frac{(1-t_s^2)V(t_s)}{h_s(t_s)},
\qquad t_0=x\in[-1,1].
\quad}
\tag{21}
\]
The Sturm–Liouville identity
\[
\frac d{dt}\left[(1-t^2)^{3/2}U_n'(t)\right]
=-n(n+2)\sqrt{1-t^2}\,U_n(t)
\]
implies that the cumulative mass of \(h_s\) at \(t_s(x)\) is exactly the unperturbed semicircle mass at \(x\). Thus, at \(s=1\),
\[
\frac2\pi\sqrt{1-t_1(x)^2}\,h(t_1(x))\,dt_1(x)
=\frac2\pi\sqrt{1-x^2}\,dx.
\tag{22}
\]
The endpoint factors in (21) fix \(t=\pm1\), and parity makes the flow odd.

The interpolation \(h_s\) is used only to construct the contour map. At the final time, deformation of the original full-density form \(h(t)\sqrt{1-t^2}\,dt\) preserves its analytic moments. No intermediate \(h_s\) is asserted to solve the physical force equation.

Here are quantitative guards for this transport. Put \(\rho=9/8\) and \(\beta=\sum(5/4)^n|b_n|\le1/16\). On \(E_\rho\),
\[
|h-1|\le\frac{6561}{1700}\beta,\qquad
|V|\le\frac{32}{27}\beta.
\tag{23}
\]
The first bound uses the Laurent representation of \(U_n\). For the second, the Gegenbauer expansion gives
\[
|U_n'(t)|\le
\frac{n(n+1)(n+2)}3\,\rho^{n-1},
\]
and \(\sup_{n\ge2}(n+1)(9/10)^n<4\).

Writing \(t=\cos v\), the flow has speed bounded by
\[
\left|\frac{dv}{ds}\right|
\le
\frac{145}{144}
\frac{(32/27)\beta}{1-(6561/1700)\beta}.
\tag{24}
\]
At \(\beta=1/16\), the right side is below \(1/9<\log(9/8)\). A bootstrap in the strip \(|\operatorname{Im}v|<\log(9/8)\) therefore keeps the entire transport inside \(E_{9/8}\). The denominator never vanishes. Uniqueness of the holomorphic flow makes the transported interval an embedded arc, with no self-intersection.

The actual eigenvalue curve is
\[
z(x)=\exp\!\left(i\sqrt\eta\,A\,t_1(x)\right),
\qquad -1\le x\le1,
\tag{25}
\]
carrying the positive measure on the right of (22). It is inversion-symmetric and has regular soft endpoints since \(h(\pm1)\ne0\). Its logarithmic pair diameter is at most
\[
\frac{2(3/2)(145/144)}{\sqrt\tau}
=\frac{145}{48\sqrt\tau}.
\tag{26}
\]
Under (20), this is smaller than \(r<d_p\). Thus the entire transport is protected from every non-Haar pair divisor. Cauchy deformation transports the complete regular interaction and the analytically continued Haar boundary identity to (25). The resulting positive measure solves the full auxiliary force equation, not merely its polynomial moment equations.

Its folded endpoint parameter is
\[
d(\eta)=\sin^2\!\left(\frac{\sqrt\eta A(\eta)}2\right)
=\frac{\eta}{2}+O(\eta^2).
\tag{27}
\]

## Outward scalar certificate

The [reproducible Arb runner](full-physical-confined-seed-bound-62.py) was executed once at 192-bit precision. The [saved outward output](full-physical-confined-seed-bound-62.json) uses \(r=3/100\), \(L_p=256\), and \(M_g=96\).

| Quantity | Certified bound |
| --- | --- |
| Retained vector gap | \(d_n(r)>0.0839100773337\) |
| Complete \(C(r)\) | \(C(r)<432.228292312\) |
| \(M\) | \(M<680.597869528\) |
| \(M_1\) | \(M_1<221.145662435\) |
| Fixed-point image norm at \(\tau=65536\) | \(<0.038236048<1/16\) |
| Fixed-point Lipschitz constant | \(<0.051373996<1/2\) |
| Density deviation on \(E_{9/8}\) | \(<0.147568652\) |
| Mass-transport speed | \(<0.053530994<\log(9/8)\) |
| Full positive-curve pair log diameter | \(<0.011800131<r\) |

The retained vector derivative bound is below \(395.223874803\), with complete omitted tail below \(9.810882\times10^{-6}\). The retained \(g\)-source derivative bound is below \(36.837729633\), with complete omitted tail below \(1.299\times10^{-38}\). The infinite density equation (14) was not truncated in this certificate.

Every inequality improves as the real \(\tau\) increases while these kernel bounds remain fixed. The proof therefore covers the entire interval \([65536,\infty)\), not just one numerical parameter value. It does not certify smaller continuation values.

## Relation to the matching problem and physical target

The certified logarithmic support is small enough to fit the finite lift chart of the [global matching problem](full-physical-global-matching-61.md), using the two representatives \(k=-1,0\) and empty remaining lifts. Its positive measure supplies the seam matching and mass normalization there. The first-harmonic boost augments the analytic remainder but changes no vector residue or transposition. Thus this is an actual solution of the auxiliary full-bath matching problem in a protected, contact-free topology.

The auxiliary force is not itself balanced. If \(\rho_m=\int w^m\,d\mu(w)\), its exact four-shift equation is
\[
\begin{aligned}
(1-T_p)(1-T_q)F_{\tau,\mu}(z)
={}&\tau\bigl[
(1-p)(1-q)z\rho_{-1}\\
&\hspace{12mm}
-(1-p^{-1})(1-q^{-1})z^{-1}\rho_1
\bigr].
\end{aligned}
\tag{28}
\]
The divisor-current identity is unchanged because the boost is a nonvanishing exponential. The balanced force equation is restored only at \(\tau=0\).

Continuing the positive saddle from this certified region toward zero boost can encounter contact formation, loss of invertibility, or a topology change. No such continuation is proved here. The seed establishes neither a contributing saddle of the original unboosted index nor an index-pressure comparison.
