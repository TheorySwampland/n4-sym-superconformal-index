# Native gauge pressure

Date: 2026-10-28. Thirteenth analytic batch, baseline `5ef911a`. **The signed rate of the complete native original-gauge current remains unresolved.** This batch gives a whole-current clock-energy criterion, a concrete obstruction to extending a fixed-strip phase debit to the slow scalar radius, and a complete canonical four-step reference amplitude with its exact unevaluated contact correction. The original current is also related to the newly completed all-contact saddle through its explicit positive error cap. No trace cutoff or assigned quartet amplitude is promoted to a solution of the remaining gauge integral. New derivations await independent review.

The unit entry was reread in full, together with the twelfth continuation. The Markdown style skill remains in use. The work concerns the original gauge current after the first radial field has already been integrated; it does not reopen that completed radial estimate. The exact non-clock incidence and the strict-radius full-amplitude theorem are used only through their stated interfaces. No parameter scan, unchanged-proof review, report edit, or commit was performed.

## Original current

Keep the two physical slices
\[
x=ir,\quad r=e^{-\delta_N},\quad u=v=it,\quad
p=te^{-i\pi/4},\quad q=rp,
\qquad t\in\{1/4,2/9\},
\qquad \delta_N=\frac1{\log(N+e)},
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},\qquad
g_m=(1-x^m)h_m,\qquad f_m=x^m+g_m.
\tag{1}
\]
Every scalar and regular source mode remains. With \(P_m=\operatorname{Tr}U^m\), put
\[
\mathcal G_N^\sigma
=K_N\int_{U(N)}\sigma(U)
\exp\left[\sum_{m\ge1}\frac{f_m}{m}|P_m|^2\right]dU,
\qquad
K_N=\frac{(x;x)_N}{Z_1},\quad
Z_1=\prod_m(1-h_m)^{-1}.
\tag{2}
\]
The physical singlet is retained by
\[
H_N=\frac{e^GD_N I_N}{Z_1},\qquad
G=\sum_m\frac{g_m}{m},\qquad
D_N=\prod_{j=2}^N(1-x^j).
\tag{3}
\]
All factors in (3), in both directions, have subquadratic logarithmic cost.

The [completed native theorem](native-signed-annulus.md), equations (24)–(30), gives
\[
H_N=\mathcal G_N^{\mathbf1_{\mathcal R_N}}+\mathcal E_N,
\qquad \log(1+|\mathcal E_N|)=o(N^2),
\tag{4}
\]
where
\[
\mathcal R_N=
\{\delta_N^{1/4}N<|P_1|<b_tN,\ Q_N(U)\in\mathcal W_t\},
\quad b_{1/4}=9/10,\quad b_{2/9}=4/5,
\]
\[
Q_N(U)=\sum_{m\ {\rm odd}}\frac{g_m}{m}|P_m|^2.
\tag{5}
\]
The wedge \(\mathcal W_t\) is the complete original-gauge odd-source wedge of the [signed-boundary theorem](signed-boundary-current.md). Thus (4) is one exact gauge carrier with a completed zero-rate error. It has no auxiliary first field left to estimate.

## Whole-current energy criterion

The [clock-energy companion](native-clock-energy.md) uses
\[
M_N=\lfloor\delta_N^{-1/2}\rfloor,\qquad
\mu_m=P_m/N,
\qquad
\mathcal A_N(U)=\sum_{m=1}^{M_N}
\frac{\operatorname{Re}f_m-1}{m}|\mu_m|^2.
\tag{6}
\]
It proves an estimate uniform under every bounded original-gauge multiplier:
\[
\boxed{
\sup_{\substack{|\sigma|\le1\\
\operatorname{supp}\sigma\subset\{\mathcal A_N<-\delta_N\}}}
|\mathcal G_N^\sigma|
\le e^{-\delta_NN^2/2}.
}
\tag{7}
\]
The proof keeps all higher modes in a positive character product, rather than truncating the source. For the first \(M_N\) modes it inserts the comparison activity \(1-N^{-2}\); for the remaining modes it uses \([\operatorname{Re}f_m]_+\le e^{-m\delta_N/2}\). The entire comparison cost is
\[
N^{2M_N}\exp[\pi^2/(3\delta_N)],
\]
which is negligible compared with the negative exponent in (7).

Consequently the complete physical slice pressure is carried by
\[
\boxed{
\mathcal R_N^{\rm energy}
=\mathcal R_N\cap\{\mathcal A_N\ge-\delta_N\}.
}
\tag{8}
\]
This is a criterion on the whole original current. No hard gauge mask has been transported through a scalar contour.

There is quantitative coercivity in the part of an empirical measure changed by a quarter rotation. Let \(R\) rotate the circle by \(\pi/2\), and define
\[
\mathcal C_0(\mu)
=\sum_{m\ {\rm odd}}\frac{|\mu_m|^2}{m}
+2\sum_{m\equiv2\ (4)}\frac{|\mu_m|^2}{m}
=\frac12\sum_{m\ge1}\frac{|(\mu-R_*\mu)_m|^2}{m}.
\tag{9}
\]
Every weak limit of a sequence from (8) satisfies
\[
\mathcal C_0(\mu)\le
\begin{cases}
(41/30)|\mu_1|^2,&t=1/4,\\
(16/15)|\mu_1|^2,&t=2/9.
\end{cases}
\tag{10}
\]
The resulting limiting class is weakly compact. Its possible atoms have equal mass at all four points of each quarter orbit. This is a quotient-energy bound, not a bound on a probability density.

The negative exact second activity supplies a genuine force criterion. On the whole retained current, eventually \(|\mu_2|<1/2\) for \(t=1/4\), and \(|\mu_2|<1/4\) for \(t=2/9\). Therefore every first-harmonic phase \(W(\theta)=A\cos(\theta-\phi)\) satisfies
\[
\boxed{
\int|W'|^2d\mu\ge A^2/4\quad(t=1/4),
\qquad
\int|W'|^2d\mu\ge3A^2/8\quad(t=2/9).
}
\tag{11}
\]
The direction \(\phi\) is arbitrary. These estimates concern the specified harmonic; they do not assert a lower bound for the entire nonlinear physical phase derivative.

## Concentration survives a nonzero force

The same companion constructs a legal family inside the trace band, odd-source wedge, and positive real-energy region. Let \(P_w\) be the Poisson probability measure with Fourier coefficients \(e^{-w|m|}\), set
\[
\omega_w=\frac14\sum_{j=0}^3R_*^jP_w,
\]
and fix \(0<a<1/2\). Then
\[
\mu_{a,N}
=(1-2a)\omega_{\sqrt{\delta_N}}
+2a(1+\cos\theta)\frac{d\theta}{2\pi}
\tag{12}
\]
has \(\mu_1=a\), \(\mu_2=0\), and no other nonresonant moment. Its complete real Coulomb action obeys
\[
\boxed{
\sum_{m\ge1}\frac{\operatorname{Re}f_m-1}{m}
|(\mu_{a,N})_m|^2
\longrightarrow
(\operatorname{Re}g_1^{(0)}-1)a^2>0.
}
\tag{13}
\]
The entire resonant scalar debit is
\[
\frac{(1-2a)^2}{4}
\log\frac{1-r_N^4e^{-8\sqrt{\delta_N}}}
{1-e^{-8\sqrt{\delta_N}}}
=O(\sqrt{\delta_N}),
\tag{14}
\]
and the regular resonant correction is \(O(\delta_N)\). Every source mode is included in this calculation.

The weak limit of (12) contains the neutral atomic mass
\[
\frac{1-2a}{4}\sum_{j=0}^3\delta_{j\pi/2},
\]
while its first-harmonic force variance is exactly \(A^2/2\). Quantile discretization supplies actual distinct unitary eigenangles with the same strict trace, wedge, and low-energy conditions. Thus this obstruction is compatible with the retained original current; it is not an assertion about an unrelated enlarged measure class or a signed lower bound.

For the non-clock graph \(z=e^{i\theta+\epsilon\sin\theta}\), every quarter orbit has
\[
\max_j\{\sin(\theta+j\pi/2)-\sin(\theta+(j+1)\pi/2)\}\ge1.
\]
Consequently a genuine scalar pole is crossed by \(\epsilon\le\delta_N\) on such an orbit. The regular source does not cancel that strict pole. A fixed phase-force debit cannot therefore be applied to (8) by assuming that concentration or scalar crossings have disappeared.

This also identifies the exact limitation of the new [strict-radius amplitude patch](weak-strength-pressure.md). That theorem completes the whole original current near a point with \(\operatorname{Re}f_1=1\), using a fixed higher-field margin and a fixed analytic strip. At the native slow radius, both the resonant margin and the available full-letter strip shrink with \(\delta_N\). Equations (12)–(14) show why a uniform extension needs additional cycle control. The fixed-radius theorem is not contradicted or silently transferred to this different radius.

## Completed non-clock interface

The constructive route now supplies the complete relative-chain incidence, not a conjectural first-return truncation. On
\[
z_\epsilon(\theta)=e^{i\theta+\epsilon\sin\theta},
\qquad\epsilon_N=\min(1/200,\sqrt{\delta_N}),
\]
its length-\(L\) root domains are
\[
A_L(\epsilon)=
\{\theta:\epsilon[\sin\theta-\sin(\theta+j\pi/2)]>j\delta_N,
\ 1\le j<L\},
\quad A_1=\mathbb T,
\quad L\le4.
\tag{15}
\]
Every prefix contact, birth face, and terminal endpoint is retained. The [mixed scalar theorem](mixed-singleton-current.md), equations (9) and (16), completes their absolute integral and all terminal limits, with total scalar cost
\[
\exp\{CN\log[(\epsilon_N\delta_N)^{-1}]+CN+\delta_NN^2/2\}.
\tag{16}
\]
This is subquadratic and includes every singleton occupation. It remains true for a fixed \(0<\epsilon\le1/200\), within that theorem's stated scope; no estimate at a larger graph size is assumed.

The new [signed endpoint theorem](singleton-resummation.md) first reassembles the whole original unmasked current and completes every higher Gaussian field. If \(\mathcal P_{\boldsymbol L}\) is its complete string alphabet, define
\[
P_\pm=\sum_{z\in\mathcal P_{\boldsymbol L}}z^{\pm1},
\qquad w=\sqrt{g_1}(P_++P_-),
\]
\[
R(w)=\int_0^\infty2s e^{-s^2+ws}ds.
\]
The exact identity
\[
R(w)-R(-w)=\sqrt\pi w e^{w^2/4}
\tag{17}
\]
gives a complete endpoint/saddle partition by reflecting the endpoint whenever \(\operatorname{Re}w>0\). Its endpoint has modulus at most one before the remaining source and complete contact sum are integrated.

Thus the entire original index has the exact split
\[
I_N=E_N^{\rm end}+S_N^{\rm rad},
\tag{18}
\]
where \(S_N^{\rm rad}\) retains the factor
\[
\sqrt\pi w e^{w^2/4}\mathbf1_{\{\operatorname{Re}w>0\}},
\]
every prefix domain, and every scalar contact endpoint. At the native phase the complete endpoint has upper quadratic rate
\[
B_{\rm end}=\sum_{m\ge2}\frac{[\operatorname{Re}g_m^{(0)}]_+}{m}
\le\frac{191}{14400}.
\tag{19}
\]
In particular, the exponent in the retained saddle is
\(g_1(P_++P_-)^2/4\); it is not replaced by \(g_1P_+P_-\) on these complex arcs.

The exact original-gauge reassembly (4), followed by (7), now relates (8) to (18). Their difference has the positive cap (19), after the unchanged normalization (3). Only rates above that cap transfer. This is not the previous zero-pressure equivalence, and the hard trace, wedge, or energy mask has not been deformed through the contact construction.

The retained all-contact saddle has no evaluated signed rate. Replacing it by a positive majorant, or deleting the lower-dimensional contact terms because they are lower dimensional, would lose precisely the required cancellation.

## Canonical four-step route

The [gauge-loop companion](native-gauge-loop.md) evaluates a complete canonical reference, distinct from an assigned quartet residue. With the original Gaussian source
\[
V(z)=\sum_{m\ge1}\sqrt{g_m/m}
(Z_mz^m+\overline Z_mz^{-m}),
\quad K_Z=D_xT(e^V),\quad X=x^4=r^4,
\]
set \(V_j(z)=V(x^{-j}z)\), \(W=\sum_{j=0}^3V_j\), and
\[
\mathcal C_4=
T(e^{V_3})T(e^{V_2})T(e^{V_1})T(e^{V_0})T(e^W)^{-1}.
\tag{20}
\]
Here \(T\) is the Hardy Toeplitz operator and \(D_xe_k=x^ke_k\). The exact identity
\[
K_Z^4=D_X\mathcal C_4T(e^W)
\tag{21}
\]
retains every lower-Hardy contact. The operator \(\mathcal C_4-I\) is trace class; it has not been set to zero.

Its entire Fredholm determinant is evaluated before averaging:
\[
\boxed{
\det\mathcal C_4=
\exp\left[\sum_{m\ge1}A_m|Z_m|^2\right],
\qquad A_m=h_m(3-x^{-m}-x^{-2m}-x^{-3m}).
}
\tag{22}
\]
The physical source satisfies \(\operatorname{Re}A_1<3/5\), \(\operatorname{Re}A_2\le0\), and \(|A_m|<9/20\) for \(m\ge3\), with a complete geometric envelope. Thus its full original Gaussian integral is the nonzero bounded product
\[
\int\det\mathcal C_4\,d\gamma
=\prod_m(1-A_m)^{-1}.
\tag{23}
\]
This includes every contact in (20), not a first-commutator approximation.

The four-step bulk activity is
\[
H_m=h_m(1+x^{-m}+x^{-2m}+x^{-3m}),
\qquad A_m+H_m=4h_m.
\tag{24}
\]
The canonically extracted reference retains the same fields in both factors:
\[
\mathfrak B_n=(X;X)_nX^{-n(n-1)/2}
\int\det\mathcal C_4\,
e_n(D_XT(e^W))\,d\gamma.
\tag{25}
\]
Exact Gaussian completion gives a positive-scalar Hall–Littlewood trace with activities \(H_m/(1-A_m)\). Their complete weighted bound is
\[
\left|\frac{H_m}{1-A_m}\right|(6/5)^m<15/16
\]
with geometric decay. The finite-row evaluation operator and its entire degree tail are consequently controlled. The full signed reference amplitude is
\[
\boxed{
\mathfrak B_n=
\prod_{m\ge1}(1-4h_m)^{-1}
+O_t\!\left(\delta_N^{-1}e^{-2n\delta_N}+e^{-cn}\right),
\qquad c=\tfrac12\log(6/5).
}
\tag{26}
\]
The product is nonzero and bounded with bounded inverse on both physical slices. The statement holds through every canonical rank; when \(n\) is proportional to \(N\), it evaluates a complete zero-pressure canonical amplitude with all physical Gaussian modes integrated. It is an auxiliary reference, not the original index.

There is an exact, nonzero correction to replacing the weighted contact operator by this determinant. The actual fourth-power canonical expression differs from (25) by
\[
\boxed{
\begin{split}
\mathfrak E_n=(X;X)_nX^{-n(n-1)/2}\int
\bigl[&e_n(D_X\mathcal C_4T(e^W))\\
&-\det\mathcal C_4\,e_n(D_XT(e^W))\bigr]d\gamma.
\end{split}
}
\tag{27}
\]
The whole operator remains inside its canonical coefficient. At the actual conditional first-mode source \(V=u z+v z^{-1}\), the normalized coefficient of \(uv\) in the bracket is
\[
\boxed{(3x^{-1}+2x^{-2}+x^{-3})X^n\ne0.}
\tag{28}
\]
It comes from the canonical probability \(1-X^n\) of occupying the lowest Hardy level. Thus (27) is not identically zero, even within the original conditional field family. Its complete macroscopic-field integral has no proved quadratic bound.

There is a second rank issue. For \(\Xi_Z(s)=\det(1+sK_Z)\),
\[
\prod_{j=0}^3\Xi_Z(i^js)=\det(1-s^4K_Z^4).
\tag{29}
\]
The coefficient on the left mixes four ranks whose sum is fixed and uses the same Gaussian fields. It is not the original one-rank coefficient, and separately averaging or taking a fourth root does not recover that coefficient.

Equations (26)–(29) isolate the exact remaining canonical task. The complete contact determinant and the canonical positive-base reference are evaluated; the weighted contact operator and correlated rank extraction still carry the missing information. No scalar gauge pole, Hardy contact, inverse factor, or canonical coefficient is dropped to claim an original amplitude.

## Remaining task

The whole-current energy cone (8) and force criterion (11) are proved, with a complete error. They do not solve the signed pressure: the explicit positive-energy concentration (12) lies inside all retained constraints and forces scalar contact transport. The complete non-clock incidence is now available, and its endpoint has the evaluated cap (19), but its full saddle remains.

No extension of the strict-radius original-amplitude theorem to the native slow radius is proved here. No new full native signed rate, nonzero full gauge amplitude, original four-charge coefficient-window result, or entropy conclusion follows. The unresolved quantity is the coherent all-contact gauge saddle, or equivalently the original current in (8), with its entire competing cycle retained.
