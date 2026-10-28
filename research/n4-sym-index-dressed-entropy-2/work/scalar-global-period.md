# Global scalar period after transverse extraction

Date: 2026-10-28. Ninth direct-contour batch. Status: an exact positive-density construction makes the complete four-fugacity phase torus have precisely two conjugate dominant nondegenerate saddles, each satisfying the original four charge equations. All physical modes are retained. The companion [window filter](scalar-window-filter.md) completes their signed scalar-period assembly before gauge modulus. This is an obstruction to a class of coefficient estimators, not a lower bound for the signed gauge integral or a counterexample to the entropy proposition. The new derivation awaits independent review.

The unit entry, current report, [complete transverse theorem](complete-transverse-period.md), and [prospective scalar-response construction](../tmp/scalar-response-proposal.md) were read. The unchanged transverse proof was not rerun. The Markdown style skill was applied. This note leaves the eighth-batch theorem and proposal unchanged.

## Result

Let

\[
B\in\left\{\frac{1035}{21296},\frac{544}{3375}\right\},
\qquad \alpha=(1,B,B,0).
\tag{1}
\]

The gravitational comparison is respectively

\[
S_B=\frac{\pi\sqrt{2115}}{968},
\qquad S_B=\frac{8\pi\sqrt2}{75}.
\tag{2}
\]

Define the rational first-mode base

\[
a_0=\frac{-15+8i}{17},\qquad
x_0=a_0^2=\frac{161-240i}{289},
\]
\[
u_0=v_0=-\frac{1+4i}{15},\qquad
p_0=q_0=\frac{47+52i}{255},\qquad
t_0=\frac{\sqrt{17}}{15},
\tag{3}
\]

and

\[
w_0=B\frac{2197}{2040},\qquad
R_0=B\frac{4913}{2040},\qquad
C_0=1+\frac{322}{289}w_0,
\]
\[
Q_0=\frac{1-R_0}{C_0+1-R_0},\qquad
\eta_0^2=e^{1/10}Q_0.
\tag{4}
\]

Here \(w_0<1/5\), \(R_0<1/2\), \(C_0>1\), and \(0<\eta_0^2<5/9\).

For every sufficiently large integer \(M\), there are parameters

\[
w_M=w_0+O(M^{-1}),\qquad
\eta_M^2=\eta_0^2+O(M^{-1}),
\tag{5}
\]

and three transverse radii tending to \(t_0\), with errors \(O(M^{-1})\), for which the following theorem holds. Keep the strictly interior scalar radius

\[
r_M=e^{-1/(10M)}
\tag{6}
\]

fixed before taking the rank limit. Use the positive probability density

\[
d\rho_M(\varphi)=
\bigl(1+2\sqrt{w_M}\cos\varphi\bigr)
P_{\eta_M}(M\varphi)\frac{d\varphi}{2\pi},
\qquad
P_\eta(s)=\frac{1-\eta^2}{1-2\eta\cos s+\eta^2}.
\tag{7}
\]

Its full mean-field source is

\[
F_M(X)=\sum_{m\ge1}\frac{|z_m|^2}{m}f_m(X),
\qquad
z_m=\int e^{im\varphi}\,d\rho_M(\varphi),
\qquad q=xuv/p.
\tag{8}
\]

On the resulting physical four-fugacity torus, \(\operatorname{Re}F_M\) has **exactly two global maxima**, at \(X_M^+\) and \(X_M^-=\overline{X_M^+}\), with

\[
X_M^+=X_0+O(M^{-1}),\qquad
D F_M(X_M^\pm)=(1,B,B,0).
\tag{9}
\]

The equations in (9) are complex equalities. Both phase Hessians have positive definite negative real part. Every other phase point has strictly lower real action; outside neighborhoods of the two maxima the gap is positive for each fixed \(M\). In particular there is no unassembled competing scalar root or higher phase contribution.

The full Haar-plus-Cauchy action at either maximum is

\[
\begin{aligned}
\mathcal A_M
={}&\operatorname{Re}F_M(X_M^+)
-\sum_{m\ge1}\frac{|z_m|^2}{m}
-\log r_M
-B\log|u_M|-B\log|v_M|\\
={}&
B\left[\log\frac{225}{17}+\frac{208}{255}\right]
+O(M^{-1}).
\end{aligned}
\tag{10}
\]

Consequently \(\mathcal A_M>S_B\) once \(M\) is sufficiently large. The scalar cost \(1/(10M)\) is included in (10); it is not discarded because the scalar radius is fixed below one.

The signed full-period consequence is supplied by [the conjugate-pair transfer](scalar-window-filter.md). At quantile gauge configurations for (7), the two dominant full four-fugacity amplitudes can cancel in one exact coefficient, but cannot cancel in both that coefficient and its adjacent scalar-charge coefficient. This gives a complete conditional four-charge window lower rate at least \(\mathcal A_M\) after gauge modulus, through all integer ranks. The signed gauge integral remains uncontrolled.

The construction changes the base parameters of the prospective proposal. Its old fixed transverse witness was not a global scalar-phase maximum. A small adjustment of the positive density, together with the global base (3), is essential to the argument below.

## Why the old local scalar repair was insufficient

After completing the old transverse coefficient, its slow scalar action has

\[
\partial_{\theta_x}\operatorname{Re}H_0
=-\operatorname{Im}\bigl(wD_x f_1\bigr)>0
\tag{11}
\]

at the old witness; the complete transverse note records the nonzero imaginary response. Moving the scalar phase by a fixed sufficiently small amount therefore raises the low-mode real action by a fixed positive amount. The added Poisson-mode action is uniformly \(O(M^{-1})\), so for large \(M\) it cannot make that old local scalar saddle the global maximum of the constant-radius torus.

This is a competing-phase obstruction to the local proof, not a proof that its selected saddle has zero thimble coefficient. The construction below instead starts from a global four-phase maximum and aligns the full high-mode contribution with it.

## Global first-mode maximum

The following algebraic lemma concerns the first-mode rational function only. It does not evaluate an original scalar integral on \(|x|=1\).

Fix \(0<t<1\), and consider

\[
|x|=1,\qquad |u|=|v|=|p|=|q|=t,\qquad pq=xuv.
\tag{12}
\]

One can regard the phases of \(u,v,p,q\) as independent, with \(x=pq/(uv)\). For fixed \(p,q\) and fixed product \(uv\), the real part of \(f_1-1\) is affine in the cosine of the relative \(u/v\) phase. A global maximum can therefore be chosen at \(u=v=s\).

For fixed \(s\), put \(h(z)=z/(1-z)\). The image of \(|z|=t\) is the circle with center \(t^2/(1-t^2)\) and radius \(t/(1-t^2)\). Moreover,

\[
f_1-1
=(1-s)^2
\left[(s^{-2}-1)h(p)h(q)-h(p)-h(q)-1\right].
\tag{13}
\]

Writing the two \(h\)-circle angles as their mean plus or minus a relative angle makes the real part of (13) affine in the cosine of that relative angle. Thus a global maximum can also be chosen at \(p=q=as\), with \(|a|=1\).

Use the Cayley parameters

\[
a=\frac{\lambda+i}{\lambda-i},
\qquad
z=\frac{1+s}{1-s}=h+ik,\qquad h>0.
\]

Then

\[
f_1-1=-\frac{4i\lambda}{(z+i\lambda)^2},
\qquad
E:=\operatorname{Re}(f_1-1)
=-\frac{8\lambda h(k+\lambda)}
{\bigl[h^2+(k+\lambda)^2\bigr]^2}.
\tag{14}
\]

The zero values at \(\lambda=0,\infty\) cannot be the positive global maximum. Conjugation allows \(\lambda>0\); positivity then gives \(y:=k+\lambda<0\). At a stationary maximum both \(D_xf_1\) and \(D_uf_1\) are real. In these coordinates,

\[
D_xf_1=(1+\lambda^2)\frac{z-i\lambda}{(z+i\lambda)^3},
\qquad
D_uf_1=2i\lambda\frac{z^2-1}{(z+i\lambda)^3}.
\tag{15}
\]

Their imaginary parts vanish precisely when

\[
y(h^2+y^2)+\lambda(h^2-3y^2)=0,
\tag{16}
\]
\[
(h^2-k^2-1)(h^2-3y^2)
+2ky(3h^2-y^2)=0.
\tag{17}
\]

Set \(v=y/h<0\). Equation (16) gives

\[
\frac{\lambda}{h}
=-\frac{v(1+v^2)}{1-3v^2},
\]

so \(1-3v^2>0\). Substitution in (17) gives

\[
h^2=\frac{(1-3v^2)^2}{(1+v^2)^2}.
\]

It follows that \(v=-\lambda\), \(0<\lambda<1/\sqrt3\), and

\[
h=\frac{1-3\lambda^2}{1+\lambda^2},
\qquad
k=-\frac{2\lambda(1-\lambda^2)}{1+\lambda^2},
\qquad
s=-\frac{\lambda(\lambda+i)}{1-\lambda^2}.
\tag{18}
\]

The fixed radius equation becomes

\[
t^2=\frac{\lambda^2(1+\lambda^2)}{(1-\lambda^2)^2}.
\tag{19}
\]

Its right side is strictly increasing from zero to one as \(\lambda\) increases from zero to \(1/\sqrt3\). There is therefore one positive stationary maximum on the symmetric subspace, and its conjugate. At it,

\[
d(\lambda):=D_uf_1=D_vf_1
=\frac{8\lambda^2(1-\lambda^4)}{(1-3\lambda^2)^3}>0,
\]
\[
R(\lambda):=D_xf_1
=\frac{(1+\lambda^2)^3}{(1-3\lambda^2)^3},
\qquad D_pf_1=0,
\]
\[
f_1-1=
\frac{8\lambda^2-4i\lambda(1-\lambda^2)}
{(1-3\lambda^2)^2}.
\tag{20}
\]

At \(\lambda_0=1/4\), these are exactly (3) and

\[
d_0=\frac{2040}{2197},\qquad
R_0^{\rm letter}=\frac{4913}{2197},\qquad
f_1-1=\frac{128-240i}{169}.
\tag{21}
\]

There is no residual flat family hidden by the two relative-angle reductions. In the original logarithmic coordinates \((x,u,v,p)\), direct differentiation gives

\[
\operatorname{Re}D^2f_1(X_0)
=\frac1{28561}
\begin{pmatrix}
83521&34680&34680&-17340\\
34680&34680&24540&-17340\\
34680&24540&34680&-17340\\
-17340&-17340&-17340&34680
\end{pmatrix}>0.
\tag{22}
\]

Its leading principal minors are

\[
\frac{83521}{28561},\quad
\frac{10022520}{4826809},\quad
\frac{902026800}{815730721},\quad
\frac{21937291776000}{23298085122481},
\]

all positive. A flat equality in either relative-angle reduction would give a zero phase curvature at its symmetric endpoint, contradicting (22). Hence the full four-phase torus at the base has exactly the two conjugate global maxima. Compactness and the implicit-function theorem preserve precisely two global nondegenerate maxima for all nearby positive radii and \(w>0\). This open neighborhood is all that the later construction uses.

## Exact extension by a fast scalar phase

The moments of (7), with parameters \(w,\eta\) temporarily free, are exactly

\[
z_1=\sqrt w,\qquad
z_{kM}=\eta^k,\qquad
z_{kM-1}=z_{kM+1}=\sqrt w\,\eta^k
\quad(k\ge1),
\tag{23}
\]

and zero otherwise. For \(M\ge3\) the families do not overlap.

Introduce an auxiliary complex variable \(Y\), and define the **complete** extended source

\[
\widehat F_M(x,u,v,p;Y)
=w f(x,u,v,p)
+\sum_{k\ge1}\sum_{j=-1}^{1}
\frac{\gamma_j\eta^{2k}}{kM+j}
f\!\left(x^jY^k,u^{kM+j},v^{kM+j},p^{kM+j}\right),
\tag{24}
\]

where \(\gamma_0=1\), \(\gamma_{-1}=\gamma_1=w\). In each displayed physical letter, its dependent angular argument is the product of its first three arguments divided by its fourth. Thus the full physical rational letter, including every regular term, is used. The actual mean-field source is the exact pullback

\[
F_M(x,u,v,p)=\widehat F_M(x,u,v,p;x^M).
\tag{25}
\]

Set \(|x|=r_M\), \(|Y|=r_M^M=e^{-1/10}\), and keep the three transverse radii near \(t_0\). The extended dependent arguments have exactly the same strict modulus bound as their physical counterparts: for \(m=kM+j\),

\[
|x^jY^k u^m v^m/p^m|
=\bigl(r_M|uv/p|\bigr)^m.
\tag{26}
\]

The extension is therefore holomorphic on a fixed strict transverse neighborhood, and introduces no unaccounted pole or dropped mode.

Write \(Q=\eta^2Y\) and

\[
C(x,w)=1+w(x+x^{-1}).
\]

The high pure-scalar part in (24) is exactly

\[
S_M(x,Y)
=\sum_{k\ge1}\eta^{2k}Y^k
\left[\frac1{kM}
+\frac{wx^{-1}}{kM-1}
+\frac{wx}{kM+1}\right].
\tag{27}
\]

For parameters in a fixed neighborhood of (4),

\[
S_M(x,Y)
=-\frac{C(x,w)}M\log(1-Q)+O(M^{-2}).
\tag{28}
\]

This estimate holds with every fixed number of derivatives in the slow logarithmic variables, the fast phase, and the parameters \(w,\eta\). It follows by expanding the three denominators in powers of \(1/(kM)\); \(|Q|\) stays in a compact subdisk of one.

The full regular high-mode contribution is bounded, with \(K\) fixed logarithmic derivatives, by

\[
O_K\!\left(M^{K-1}T^{M-1}\right)
\tag{29}
\]

for a fixed \(T<1\). Formula (26) permits the same complete geometric letter bounds as on the original chamber. In particular, every regular high mode remains in (24); (29) is a bound on their summed contribution.

## The extended torus has one conjugate pair

Let \(\theta\) denote the four slow physical phases and \(\phi=\arg Y\) the independent fast phase. Since \(|x|=e^{-1/(10M)}\),

\[
\operatorname{Re}C(x,w)\ge 1-2w\cosh(1/(10M))>c_0>0,
\qquad
\operatorname{Im}C(x,w)=O(M^{-1}),
\tag{30}
\]

uniformly over every slow phase. Also \(q_\eta:=\eta^2e^{-1/10}\) stays in a compact subset of \((0,1)\).

For each fixed slow phase, (28)–(30) show that the real fast-phase action, multiplied by \(M\), is a small \(C^K\) perturbation of

\[
-\operatorname{Re}C(x,w)\,
\log|1-q_\eta e^{i\phi}|.
\tag{31}
\]

This function has a unique global maximum at \(\phi=0\), with strictly negative second derivative there. The gap away from a fixed neighborhood of zero and the local curvature are uniform. Hence the **entire** extended fast circle has a unique maximizing phase

\[
\phi_M(\theta)=O(M^{-1}),
\tag{32}
\]

smoothly depending on the slow phases and parameters. This is a complete-circle assertion, not a selected fast-root approximation.

Substitution of (32) into the full extended real source gives a reduced slow-phase function that is \(C^K\)-close, with error \(O(M^{-1})\), to \(w\operatorname{Re}f_1\) on the nearby four-torus. The global first-mode theorem and (22) therefore give exactly two conjugate global maxima of the extended five-phase torus. Its full negative real Hessian is positive definite: the fast curvature is of order \(M^{-1}\), and its slow Schur complement is the nondegenerate Hessian of the reduced function. The slow positions are the first-mode positions plus \(O(M^{-1})\), and the two fast positions are conjugate and \(O(M^{-1})\).

All assertions in this paragraph concern the full source (24). In particular, the off-diagonal auxiliary extension need not preserve the original single-fugacity \(p\leftrightarrow q\) parametrization. No such symmetry is assumed to set a charge equation to zero.

## Four exact charge equations with one free density parameter

Let \(\mathbf b=(\log|u|,\log|v|,\log|p|)\), and use \(v_\eta=\eta^2\) as the fourth tunable real parameter. Evaluate the following responses at one of the two extended global maxima:

\[
\mathcal Q_{M,u}=\operatorname{Re}D_u\widehat F_M,\quad
\mathcal Q_{M,v}=\operatorname{Re}D_v\widehat F_M,\quad
\mathcal Q_{M,p}=\operatorname{Re}D_p\widehat F_M,
\]
\[
\mathcal Q_{M,x}
=\operatorname{Re}(D_x+M D_Y)\widehat F_M.
\tag{33}
\]

The imaginary parts of every slow derivative and of \(D_Y\widehat F_M\) vanish at an extended phase maximum. Thus solving the four real equations

\[
(\mathcal Q_{M,x},\mathcal Q_{M,u},
\mathcal Q_{M,v},\mathcal Q_{M,p})=(1,B,B,0)
\tag{34}
\]

will supply the four complex physical charge equations after the pullback (25).

The transverse charge Jacobian is invertible at the limiting base. The reason does not require positivity of any coefficient. If the logarithmic Hessian of the analytic source at a phase maximum is \(\mathsf A+i\mathsf B\), with real symmetric \(\mathsf A>0\), then the radial Hessian of its phase-maximized real part is

\[
\mathsf A+\mathsf B\mathsf A^{-1}\mathsf B>0.
\tag{35}
\]

This follows by differentiating the phase critical-point equation. Its transverse principal block is positive definite. Apply it to \(wf_1\), using (22).

As \(M\to\infty\), the transverse responses in (33) tend to those of the phase-maximized \(wf_1\), independently of \(v_\eta\). The scalar response tends to

\[
wD_xf_1+
C(x,w)\frac{v_\eta e^{-1/10}}
{1-v_\eta e^{-1/10}},
\tag{36}
\]

at the limiting first-mode maximum, where \(C(x,w)\) is real and positive. Its derivative in \(v_\eta\) is

\[
\frac{C(x,w)e^{-1/10}}
{(1-v_\eta e^{-1/10})^2}>0.
\tag{37}
\]

The limiting four-by-four Jacobian of (34) in \((\mathbf b,v_\eta)\) is therefore block triangular with invertible transverse block and positive scalar last entry. Equations (4) give its solution at \(w=w_0\).

The uniform implicit-function theorem now solves (34), for every \(w\) in a fixed neighborhood of \(w_0\), as

\[
\mathbf b_M(w)=\mathbf b_0(w)+O(M^{-1}),\qquad
v_{\eta,M}(w)=v_{\eta,0}(w)+O(M^{-1}),
\tag{38}
\]

with the same bounds for their first derivatives in \(w\). This uses the complete source and all four equations; the three transverse radii are independent variables in the proof.

At the limiting solution, the three radii are equal to the radius in (19), with \(\lambda=\lambda(w)\) determined by

\[
w\,d(\lambda(w))=B.
\tag{39}
\]

The function \(d(\lambda)\) is strictly increasing near \(1/4\). For example, with \(y=\lambda^2\),

\[
\frac{d}{dy}\frac{8y(1-y^2)}{(1-3y)^3}
=\frac{8(1+6y-3y^2)}{(1-3y)^4}>0.
\]

The scalar phase of the chosen limiting maximum is

\[
\theta_0(w)=-4\arctan\lambda(w),
\qquad
\theta_0'(w)
=\frac{4d(\lambda)}
{w(1+\lambda^2)d'(\lambda)}>0.
\tag{40}
\]

The density parameter \(w\) is consequently still free after all four charge equations have been solved, and it moves the slow scalar phase with nonzero speed.

## Exact alignment with the physical scalar circle

Along the charge-matched family (38), choose continuous lifts of the scalar phase \(\Theta_M(w)\) and the fast phase \(\Phi_M(w)\) of the selected extended maximum. The preceding estimates give, uniformly with one \(w\)-derivative,

\[
\Theta_M(w)=\theta_0(w)+O(M^{-1}),
\qquad
\Phi_M(w)=O(M^{-1}).
\tag{41}
\]

The actual physical phase torus is the subtorus \(\phi=M\theta_x\) modulo \(2\pi\). Define

\[
\mathcal L_M(w)=M\Theta_M(w)-\Phi_M(w).
\]

By (40)–(41),

\[
\mathcal L_M'(w)=M\theta_0'(w)+O(1)>0
\tag{42}
\]

for all sufficiently large \(M\). Choose the integer \(k\) nearest to \(\mathcal L_M(w_0)/(2\pi)\). The intermediate-value theorem on an interval of width \(O(M^{-1})\) around \(w_0\) gives an exact solution

\[
w_M=w_0+O(M^{-1}),\qquad
\mathcal L_M(w_M)=2\pi k.
\tag{43}
\]

Thus the physical four-torus passes through the selected extended global maximum. It passes through its conjugate as well. Conversely, every physical phase point is an extended phase point by (25). The physical global maximum therefore equals the extended global maximum, and the two physical points just found are its **only** maximizers. There is no remaining root packet whose contribution has been silently excluded.

This argument works for every sufficiently large \(M\). It needs no irrationality or Diophantine assumption about \(\arg x_0\).

Let \(\widehat H_M>0\) denote the negative real phase Hessian on the extended torus. The physical Hessian is

\[
H_M=J_M^{\mathsf T}\widehat H_MJ_M>0,
\qquad
J_M=
\begin{pmatrix}
I_4\\
M&0&0&0
\end{pmatrix}.
\tag{44}
\]

The last row records \(\phi=M\theta_x\). The scalar curvature is of order \(M\), the transverse curvatures stay of order one, and the mixed entries are bounded. In particular the full physical saddle is nondegenerate.

Equations (33)–(34) and the chain rule in (25) give exactly \(DF_M=(1,B,B,0)\) at both maximizers. This proves the global statement (9), including complete scalar-phase competition.

## Action and original full-period scope

The high-mode Haar energy is bounded by

\[
\sum_{k\ge1}\eta_M^{2k}
\left[\frac1{kM}+\frac{w_M}{kM-1}
+\frac{w_M}{kM+1}\right]
=O(M^{-1}).
\tag{45}
\]

The high source action is also \(O(M^{-1})\), with every regular term retained. The parameter and fugacity changes in (5), (38), and (43) cost \(O(M^{-1})\), and the scalar Cauchy cost is exactly \(1/(10M)\). At the rational base,

\[
w_0\operatorname{Re}(f_1-1)
=B\frac{208}{255},\qquad
-2B\log t_0=B\log\frac{225}{17},
\]

which proves (10).

For a fully rational separation, \(\log(225/17)>\log12>12/5\), so

\[
\frac{\mathcal A_0}{B}
:=\log\frac{225}{17}+\frac{208}{255}
>\frac{164}{51}.
\tag{46}
\]

The elementary bounds \(\pi<22/7\), \(\sqrt{2115}<46\), and \(\sqrt2<10/7\) give

\[
\frac{S_{1035/21296}}B<\frac{31}{10},
\qquad
\frac{S_{544/3375}}B<3.
\]

Therefore the base margins exceed \(59B/510\) and \(11B/51\), respectively. Choose \(M\) large but fixed so that the \(O(M^{-1})\) action change is smaller than the desired part of this margin.

For that fixed \(M\), the density (7) is smooth and strictly positive. The scalar radius is strictly below one. The original finite-rank source, including its \(-1\) SU subtraction and all physical modes, converges uniformly with derivatives to (8) on quantile gauge boxes and a fixed complex fugacity neighborhood. The global gap and the exact charge equations therefore supply the finite-rank IFT saddles required by [the complete scalar-window filter](scalar-window-filter.md). Their conjugate relation permits one common small complex torus displacement through both saddles. This displacement eventually remains inside the scalar pole boundary because \(r_M<1\) is fixed. No scalar residue is discarded.

The companion then evaluates the complete signed four-fugacity periods and uses two adjacent original scalar charges to prevent conjugate cancellation throughout a charge window. It retains the whole period before gauge modulus, rather than applying a local phase cutoff. The resulting window contains only bounded charge offsets and is compatible with the original order of limits through all integer ranks.

Gauge cancellation remains essential: the density still has a nonzero first moment and the nearby physical point retains \(\operatorname{Im}f_1\ne0\). None of this construction makes the signed gauge action stationary or proves a lower bound after the gauge integral is performed. The conclusion is the complete conditional four-charge obstruction to fugacity-contour estimates followed by gauge modulus, with the original scalar phase and pole boundary fully accounted for.
