# Optimized equal-angular Cardy asymptotic

Date: 2026-10-17. The complete-index asymptotic of [cardy-global.md](cardy-global.md) extends to a fixed angular sector around its original ray, with constants uniform in rank. This includes the exact finite-temperature maximizing phase of [cardy-phase-localization.md](cardy-phase-localization.md). The extension uses explicit physical mass geometry, a co-rotating FI contour, and uniform versions of the selected-root and actual-boundary estimates. It does not use continuity at a fixed rank.

## Statement

Fix a closed interval \(I\) whose interior contains \(\pi/6\), with \(I\Subset(0,\pi/4)\). Write

\[
\tau=-b\tan\theta+ib=i\varrho e^{i\theta},
\qquad b=\frac\beta{2\pi},\qquad
\varrho=\frac b{\cos\theta},\qquad \theta\in I,
\qquad \Delta=\frac{1+2\tau}{3}.
\tag{1}
\]

Use the original equal-angular index with \(p=q=e^{2\pi i\tau}\) and \(x_1=x_2=x_3=e^{2\pi i\Delta}\). There is \(\beta_0(I)>0\) such that, for each fixed \(0<\beta<\beta_0(I)\), uniformly in \(\theta\in I\),

\[
\boxed{
I_{SU(N)}(\tau)
=N e^{(N^2-1)F(\tau)}F_\infty(\tau)
\left[1+O_{\beta,I}(e^{-c_{\beta,I}N})\right],
\qquad
F(\tau)=-\frac{\pi i(1+2\tau)^3}{27\tau^2}.
}
\tag{2}
\]

Here \(F_\infty\) is the nonzero analytic product in [cardy-lower.md, equation (21)](cardy-lower.md). The phase convention is the direct transport of the original contour and complex trace measure. A different fixed Chern–Simons orientation multiplies the right side by the corresponding rank-dependent unit phase; it changes none of the modulus or logarithmic-derivative conclusions. The estimates are also uniform when \(\beta\) ranges over a compact subinterval of \((0,\beta_0(I))\).

Let \(\xi=\xi(\beta)\) be the small positive solution of

\[
b=\frac{\sqrt3\,\xi}{2}
\sqrt{\frac{1-\xi}{1+3\xi}},
\qquad
\tau_*=-\frac\xi2+ib.
\tag{3}
\]

For sufficiently small fixed \(\beta\), this point lies in (1). In particular, the full index is nonzero for all sufficiently large ranks and

\[
\boxed{
\log|I_{SU(N)}(\tau_*)|
=(N^2-1)P_*(\beta)+\log N
+\log|F_\infty(\tau_*)|
+O_\beta(e^{-c_\beta N}),
\quad
P_*(\beta)=\frac{\pi b}{27}
\left(8-\frac9\xi+\frac1{\xi^3}\right).
}
\tag{4}
\]

Thus this is a full-index canonical value at the exact optimized scalar pressure, with the temperature fixed before taking the rank large. It remains a value on one equal-angular phase branch. It supplies no upper bound over the rest of the four-dimensional fugacity torus.

## Physical geometry

For \(u=-i\tau x\), the modular bracket coordinate is

\[
\mathcal B_\theta(u)
:=\operatorname{Re}u+\tan\theta\operatorname{Im}u
=\frac{\varrho}{\cos\theta}\operatorname{Re}x.
\tag{5}
\]

Consequently the original real segment maps under \(x=iu/\tau\) to the line \(x=t-i t\tan\theta\). A physical real width \(\delta\) corresponds to real endpoint

\[
A(\delta)=\frac{\delta\cos\theta}{\varrho}
=\frac{2\pi\cos^2\theta}{\beta}\delta.
\tag{6}
\]

The exact near-wall mass at a physical displacement \(r=d-1/3\) is

\[
\mu(r,\tau)=\frac{2i}{3}-\frac{ir}{\tau}
=-a_r+i\left(\frac23+a_r\tan\theta\right),
\qquad
a_r=\frac{r\cos\theta}{\varrho}
=\frac{2\pi\cos^2\theta}{\beta}r.
\tag{7}
\]

No approximation in \(\beta\) is used in (5)–(7). In particular, the physical light range \(|r|\le4D\) and auxiliary cut range \([D/8,D/4]\) from cardy-global.md give

\[
A\in[A_0,2A_0],\qquad
A_0=\frac{\pi D\cos^2\theta}{4\beta},\qquad
a_*:=\max|a_r|\le32A_0.
\tag{8}
\]

The ratios between actual compact endpoints, auxiliary endpoints, and mass ranges are exactly the original ratios. Only their common scale changes.

The modular exponential is

\[
\left|e^{-2\pi i/\tau}\right|
=e^{-\mathfrak h_\theta},\qquad
\mathfrak h_\theta=\frac{2\pi\cos\theta}{\varrho}
=\frac{4\pi^2\cos^2\theta}{\beta}.
\tag{9}
\]

Physical branch margins of order \(D\) therefore give the same weighted Fourier bound

\[
\epsilon_{\beta,D,\theta}
\le C_I\beta^{-P}e^{-c_ID/\beta}.
\tag{10}
\]

Spare source strips and Fourier-degree weights consume a fixed fraction of the physical margin. Their constants can be chosen before \(D\) and independently of \(\theta\in I\). Polynomial factors such as \(1+a_*\) are included in \(\epsilon_{\rm eff}\) of the same form as (10).

## Selected-root estimate

Retain the notation of [wall-chamber.md](wall-chamber.md): the complete polynomial degree is \(M\asymp N\), the actual light flavor count is \(f=p+q=3w\), the electric rank is \(m=M-H\), and \(K=M-f/2\). These are independent counts. In particular, releasing a coordinate increases \(H\) without increasing \(f\).

Replace the mass line in that note by (7), the physical electric segment by \(x=t-it\tan\theta\), and the FI line by

\[
L=e^{i\theta}\ell,\qquad \ell\in\mathbb R.
\tag{11}
\]

The exact shift multiplier, polynomial, reflection identity, root complement, and capacity identity are unchanged. They are algebraic identities in the masses and \(L\). To verify the analytic estimates uniformly, write a logarithmic magnetic lift as

\[
y=x+i(v-x\tan\theta),\qquad
-1-\delta<v<\delta,\qquad 0<\delta<1/6.
\tag{12}
\]

For a mass \(-a+i(2/3+a\tan\theta)\), a fundamental magnetic gamma argument is

\[
(a-x)+i\left[\frac13-v-(a-x)\tan\theta\right].
\tag{13}
\]

After the exact \(P_-\) regularization and one gamma shift, an antifundamental argument is

\[
(a+x)+i\left[\frac43+v-(a+x)\tan\theta\right].
\tag{14}
\]

Their heights when their real parts vanish lie in the same fixed compact subinterval of \((0,2)\), independently of \(\theta\). Thus the numerator is holomorphic and nonzero on the same enlarged logarithmic strip. Uniform oblique-sector gamma estimates give the numerator bound of wall-chamber.md with a constant depending only on \(I\). Also,

\[
\operatorname{Re}(\pi iLy)=-\pi\ell v\cos\theta.
\tag{15}
\]

There is no \(x\ell\) term.

The flavor moduli depend only on \(a\), and the FI radial center depends on \(\operatorname{Re}L=\ell\cos\theta\). Therefore the centered Mahler bounds, two-chart Cartan construction, and cluster capacity argument retain their form. In particular, the raw residue norm has exponent at most

\[
C_I[MH+Mf(1+a_*^2)]
+C_I\frac{H+f}{M}\ell^2
+C_I|\ell|[H+f(1+a_*)].
\tag{16}
\]

There is no \(MH a_*^2\) loss. The zero-FI contact is bounded by \(\exp[C_IMf(1+a_*^2)]\): its mass-free rank terms are phases, its mass polynomials have this bound, and its mesons cost at most \(C_If^2(1+a_*^2)\).

The FI contact is especially useful. Put \(\chi=p-q\), let \(D_{\rm mass}=\sum_a\mu_a-\sum_b\nu_b\), and let \(A_\sigma\) be the fundamental mass-displacement sum minus the antifundamental sum. Then

\[
D_{\rm mass}-\chi i
=-A_\sigma(1-i\tan\theta)-\frac{i\chi}{3},
\qquad
e^{i\theta}(1-i\tan\theta)=\frac1{\cos\theta}.
\tag{17}
\]

The exact contact ratio consequently satisfies

\[
\boxed{
\log\left|\frac{\mathcal D_{m,H}(L)}{\mathcal D_{m,H}(0)}\right|
=-\frac{\pi\sin2\theta}{4}\ell^2
+\frac{\pi\chi\cos\theta}{6}\ell.
}
\tag{18}
\]

The displacement–FI term cancels for every angle in \(I\). Keeping the original FI angle while changing the mass slope would lose this cancellation. Choose the sparse-rank constant using \(\min_I\sin2\theta>0\). Equation (18) then absorbs the quadratic and linear FI losses in (16), uniformly in rank.

The selected-root one-body deformation in wall-chamber.md keeps the physical masses fixed. Its cancellation of the moving-root \(x\alpha'\) term, the Wiener projection formula, and the bounded operator translation are algebraic or use the same radial margins. The only mass magnitude used there is \(|\mu|\le C_I(1+a_*)\). Thus its full periodic and semilinear conclusion, including an explicit external-tail source cost \(\Lambda_{\rm ext}\), becomes

\[
\boxed{
|Z^L_{A,m}[e^{R_b+\mathcal A}]|
\le C_I\exp\left\{\Lambda_{\rm ext}
+C_I[MH+Mf(1+a_*^2)+Ms(1+a_*)\epsilon]\right\}
e^{-c_I\ell^2}.
}
\tag{19}
\]

Here \(\mathcal A\) is the periodic source, \(s\ge1+f+H\) is the source-count parameter, and the low-FI and source smallness conditions are those of wall-chamber.md, with constants uniform on \(I\). The bound is pointwise before FI-dependent exterior integrations. Root collisions, omitted roots beyond the cutoff, and identically vanishing overfilled completions are included exactly as before.

## Boundary and global gap

The actual-contour estimates needed to apply (19) are detailed in [optimized-boundary.md](optimized-boundary.md). Their main coercive identities are explicit. A right electric tail has \(x=A-i(A\tan\theta+v)\), \(v\ge0\), and

\[
\operatorname{Re}(-\pi iKx^2)
=-2\pi K A^2\tan\theta-2\pi KAv,
\qquad
|e^{-\pi iLx}|\le e^{\pi|\ell|\cos\theta\,v}.
\tag{20}
\]

The left tail has the same bound. The FI factor has modulus one at the physical endpoint. Physical bridges have the quadratic damping \(-2\pi Kt^2\tan\theta\). The finite gamma-strip estimates, recurrence on the tails, and endpoint curtains use the same crossing heights as (13)–(14). Since \(\tan\theta\), \(\cos\theta\), and \(\sin2\theta\) have fixed positive bounds on \(I\), the sparse, dense, and high-FI estimates are uniform. Every adaptive-history identity, factorial, and trace coarea factor is unchanged.

For central compact contours, the two endpoint scales are \(A=\delta\cos\theta/\varrho\) and \(B=\delta\sin\theta/\varrho\). The normal-cone completion in [clump-contour.md](clump-contour.md) has loss proportional to \(NAB\), where

\[
AB=\frac{\delta^2\sin2\theta}{2\varrho^2}
\asymp_I\frac{\delta^2}{\beta^2}.
\tag{21}
\]

Its projection, Schur-increment, and coarea identities do not depend on the angle. Therefore its comparison with the nonzero analytic sector is uniform on \(I\), including the asymmetric cubes of the exact mean-conditioned cover.

For the external action, define

\[
g_\theta=4\pi^3\cos^2\theta\sin2\theta>0,
\qquad Q=\sum_e d_e^2.
\tag{22}
\]

The algebraic mixed-action inequality gives

\[
\operatorname{Re}E_{\rm heavy}
\le-\frac{2g_\theta}{5}\frac{NQ}{\beta^2}.
\tag{23}
\]

The exact physical light correction is

\[
\operatorname{Re}(E_{\rm mix,pol}+E_{\rm light}-E_{\rm heavy})
=\frac{3g_\theta n}{2\beta^2}
\sum_{e\in W}\bigl[(r_e)_-^2-(r_e)_+^2\bigr]
+\frac{2\pi^2n\cos^2\theta}{\beta}
\sum_{e\in W}|r_e|.
\tag{24}
\]

Thus the permitted quadratic light cost remains \(C_INwD^2/\beta^2\), while \(Q\ge(h-w)(D/2)^2+w/16\). The compact core estimate from (19) and the boundary argument retains

\[
\log\frac{|\mathcal J_{\rm cmp}|}{\sqrt n}
\le C_I\frac{Nw(4D)^2}{\beta^2}
+C_I\frac{N(h+1)}\beta
+C_IN(h+1)\epsilon_{\rm eff}.
\tag{25}
\]

The exact external pair cost is \(C_Ih^2/\beta^2+C_Ih^2/\beta\), and the exact conditional measure contributes \(|\tau|^{-h}/h!\). Choose \(D\) small using the constants \(C_I\) and \(\min_I g_\theta\), then the sparse fractions small relative to \(D^2\), and finally \(\beta\) small. This is the same consistent hierarchy as in cardy-global.md. It gives

\[
|\rho_h|
\le\frac{|\tau|^{-h}}{h!}
\exp\left[-\frac{c_IN}{\beta^2}
\bigl((h-w)D^2+w\bigr)\right],\qquad h\ge1.
\tag{26}
\]

Every constant in this hierarchy is fixed before \(N\). The quadratic mass cost counts only light flavors, so summing further releases introduces no new \(N jD^2/\beta^2\) cost that could compete with their endpoint damping.

For completeness, the leading real single-letter coefficient on the original torus is

\[
\operatorname{Re}f_m
=\frac{6\sin2\theta\cos^2\theta}{\beta^2m^2}
\sin\frac{2\pi m}{3}+r_m,
\qquad
\sum_{m\ge1}\frac{|r_m|}{m}\le\frac{C_I}{\beta}.
\tag{27}
\]

The positive gap kernel of [clump-gap.md](clump-gap.md) is unchanged; its coefficient becomes \(g_\theta/(3\beta^2)\). Hence the diffuse region still has a uniform macroscopic \(N^2D^2/\beta^2\) gap. Summing (26) over the exact cover suppresses every noncentral sparse term by \(O_{\beta,I}(e^{-c_{\beta,I}N})\). The zero-external terms are exactly the same \(N\) center copies with coefficient one and the same phase. This proves the global comparison with the analytic central sector throughout (1).

## Exact central normalization

The modular identities in [clump-contour.md, equations (33)–(37)](clump-contour.md) hold for general \(\tau\) in this chamber. With the directly transported measure, the pure Chern–Simons factor is

\[
\mathcal Z_{SU(N),N}^{-}[1]
=\sqrt N\,e^{-5\pi i(N^2-1)/12}.
\tag{28}
\]

For example, the Gaussian moment determinant gives \(Z_{U(N),N}^{-}=e^{-\pi i(5N^2-2)/12}\); division by the center Gaussian \(e^{-\pi i/4}/\sqrt N\) gives (28). Its phase cancels the modular phase and its modulus cancels the trace normalization. Consequently

\[
I_{N,\rm an}^{(1)}(\tau)
=e^{(N^2-1)F(\tau)}F_N(\tau).
\tag{29}
\]

The uniform remainder estimates of cardy-lower.md give

\[
F_N=F_\infty\bigl[1+O_I(N e^{-c_IN/\beta})\bigr],
\qquad
F_N=1+O_I(\beta^{-1}e^{-c_I/\beta}),
\tag{30}
\]

with the same bounds locally uniformly in the complex variable \(\tau\). No positive factor depending on rank remains outside \(F_N\). Equations (26)–(30) prove (2).

The exact real scalar throughout the angle sector is

\[
\operatorname{Re}F(\tau)
=\frac{4\pi^3\sin2\theta\cos^2\theta}{27\beta^2}
-\frac{4\pi^2\cos^2\theta}{9\beta}
+\frac{4\beta}{27}.
\tag{31}
\]

This reduces to the fixed-ray pressure at \(\theta=\pi/6\), but the proof keeps (31) exact.

## Optimized phase and derivative

The branch (3) satisfies

\[
\operatorname{Re}\tau_*
=-\frac b{\sqrt3}-\frac43b^2+O(b^3),
\qquad
\theta_*:=\arctan\frac{-\operatorname{Re}\tau_*}{b}
=\frac\pi6+b+\sqrt3b^2+O(b^3).
\tag{32}
\]

It therefore lies in the fixed sector for all sufficiently small \(\beta\), independently of rank. Substituting the exact branch into (31) gives (4). Its pressure gain is

\[
P_*(\beta)-P_{\rm ray}(\beta)
=\frac{\pi}{6\sqrt3}+\frac{2\beta}{27}+O(\beta^2).
\tag{33}
\]

At fixed \(\beta\), even this bounded gain multiplies \(N^2-1\). A truncated temperature series is therefore not substituted for the exact pressure in the theorem.

There is also a limiting derivative consequence. A sufficiently small complex \(\tau\)-disk around \(\tau_*\) stays inside the open sector covered by the proof. Equation (2) holds uniformly on its closure, and both the original index and \(F_\infty\) are holomorphic there. Cauchy's estimate, applied to the holomorphic relative error, gives

\[
\frac{d}{d\tau}\log I_{SU(N)}(\tau)
=(N^2-1)F'(\tau)
+\frac{d}{d\tau}\log F_\infty(\tau)
+O_\beta(e^{-c_\beta N})
\tag{34}
\]

on a smaller disk. This differentiates the original holomorphic integral, not the adaptive contour selector.

To express its four-coordinate meaning, use independent additive coordinates \((\Delta_1,\Delta_2,\Delta_3,\sigma)\) and \(\tau=\sum_i\Delta_i-\sigma-1\). Define the logarithmic index gradient at the symmetric point by

\[
\mathcal A_{N,i}=\frac1{2\pi i}\partial_{\Delta_i}\log I_{SU(N)},
\qquad
\mathcal A_{N,4}=\frac1{2\pi i}\partial_\sigma\log I_{SU(N)}.
\tag{35}
\]

Electric permutation symmetry makes the first three components equal. Angular exchange sends \(\sigma\leftrightarrow\tau\) at fixed \(\Delta_i\), so the fourth component vanishes when \(\sigma=\tau\). Along the symmetric path, \(d\Delta_i/d\tau=2/3\) and \(d\sigma/d\tau=1\). Therefore the common component is exactly \((4\pi i)^{-1}d\log I/d\tau\). Since

\[
F'(\tau)=4\pi i\,u(\tau),\qquad
u(\tau_*)=u_*=
\frac{(1-\xi)(1+2\xi)^2}{54\xi^3}>0,
\tag{36}
\]

equation (34) proves

\[
\boxed{
\frac{\mathcal A_N(\tau_*)}{N^2-1}
=(u_*,u_*,u_*,0)+O_\beta(N^{-2}).
}
\tag{37}
\]

The limiting gradient is real. The finite-rank correction can be complex; \(\tau_*\) optimizes the scalar pressure, not necessarily the exact finite-rank index. Equation (37) uses the one-complex-dimensional uniform asymptotic and exact symmetries at the symmetric point. It does not assert a four-variable asymptotic in a neighborhood.

## Coefficient scope

The full canonical value (4) supplies the optimized phase lower input previously left open in cardy-phase-localization.md. Its limiting projected charge is \((u_*,u_*,u_*,0)\), and the exact geometric Legendre identity there is

\[
P_*(\beta)+2\beta u_*
=\widehat s_{\rm dress}(u_*,u_*,u_*,0).
\tag{38}
\]

Neither this identity nor (37) localizes the signed index coefficients. A matching upper bound over the complete fugacity torus under independent four-dimensional radius tilts remains missing. In particular, the countermodels in [local-wkb-window.md](local-wkb-window.md) still prevent replacing that input by a local complex asymptotic or a real limiting gradient alone. No four-charge microcanonical window theorem follows from the present result.
