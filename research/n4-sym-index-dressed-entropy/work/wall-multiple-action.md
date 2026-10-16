# Physical multiple-wall action

Date: 2026-10-17. The pure completed hyperbolic model with \(h\) physical wall outliers is exponentially suppressed by \(e^{-cNh/\beta^2}\), uniformly for \(1\le h\le\kappa_\rho N\), with a sufficiently small fixed \(\kappa_\rho>0\). Both wall orientations, the original \(SU(N)\) center, the external hyperbolic vector, all magnetic pole continuations, and the exact external–external elliptic pairs can be retained.

The proof keeps the dependence on \(\beta\) explicit. The leading magnetic growth is \(O(Nh/\beta^2)\) with a smaller geometric coefficient than the external Gaussian cost. Every other quadratic mass cost is \(O(h^2/\beta^2)\); the external-vector insertion costs \(O(Nh/\beta)\). A small fixed fraction of outliers and then a small fixed \(\beta\) therefore give a strict gap. No estimate of the form \(C_\beta Nh\), with uncontrolled \(C_\beta\), is used.

The theorem concerns the model obtained after extracting the light hyperbolic factors and completing the core. It does not include the heavy core modular defect or identify this completion with the original compact elliptic cycle. Those two steps remain necessary for an actual-index estimate.

## Physical variable

Fix \(0<\rho<1/6\), put \(t_0=1/3-\rho\), and use

\[
\tau=b(-1/\sqrt3+i),\qquad b=\frac{\beta}{2\pi},\qquad
\Delta=\frac{1+2\tau}{3}.
\tag{1}
\]

Let \(h\) external holonomies satisfy

\[
t_e\in[-1/2,-t_0]\cup[t_0,1/2],\qquad
n=N-h,\qquad c=-\frac{\sum_et_e}{n}.
\tag{2}
\]

The core is \(u_j=c-i\tau x_j\), \(\sum_jx_j=0\). Define

\[
\sigma_e=\operatorname{sgn}t_e,\qquad
d_e=\sigma_e(t_e-c),\qquad
r_e=d_e-\frac13,\qquad
U=\sum_e\sigma_ed_e.
\tag{3}
\]

For sufficiently small \(h/N\), all \(d_e\) are positive and the sign in (3) is also the sign of \(t_e-c\). In particular,

\[
|c|\le\frac{h}{2n},\qquad
d_-\le d_e\le d_+,\qquad
d_-=t_0-\frac{h}{2n},\qquad
d_+=\frac12+\frac{h}{2n},
\tag{4}
\]
\[
|r_e|\le R:=\frac16+\frac{h}{2n}.
\tag{5}
\]

The last inequality uses \(\rho<1/6\). The external polynomial action, with the trace constraint already imposed, is exactly

\[
\boxed{
E_{\rm cl}
=\frac{\pi i}{\tau^2}
\left[N\sum_ed_e^2-U^2\right]
=\frac{\pi iN}{\tau^2}
\left[\sum_et_e^2+\frac{(\sum_et_e)^2}{n}\right].
}
\tag{6}
\]

The negative sign in front of \(U^2\) is merely the result of using distances from the conditional core center. The second expression exhibits the positive trace-center correction in the original external coordinates. No new center saddle is introduced.

Let \(h_\pm\) count the two orientations, and put

\[
p=3h_+,\qquad q=3h_-,\qquad f=p+q=3h,\qquad
\chi=p-q,\qquad K=N-\frac32h.
\tag{7}
\]

Each external holonomy supplies three identical masses,

\[
m_e=\frac{2i}{3}-\frac{ir_e}{\tau}
=-a_e+i\left(\frac23+\frac{a_e}{\sqrt3}\right),
\qquad a_e=\frac{3r_e}{4b}.
\tag{8}
\]

For a positive wall these are fundamental masses \(\mu_a\); for a negative wall they are antifundamental masses \(\nu_b\). The identities below first allow all \(p+q\) masses to be generic and then specialize them to these triples.

## Exact scalar cancellation

Use \(S_\pm,T_\pm,S,D\) from [wall-rank.md, equation (8)](wall-rank.md), so \(S_\pm\) are sums of masses, \(T_\pm\) are sums of squared masses, \(S=S_++S_-\), and \(D=S_+-S_-\). The scalar from extracting all light factors is

\[
E_{\rm light}
=\pi i\left[
\frac n2(T_++T_-)-ni(S_++S_-)-\frac{5nh}{4}
\right].
\tag{9}
\]

Adding the exact trace-duality contact \(\pi iB\) of [wall-rank.md, equation (16)](wall-rank.md) gives

\[
\boxed{
E_{\rm light}+\pi iB
=\pi i C_h+
\pi i\left[-\frac{n^2}{2}+\frac{nh}{4}
-\frac{h^2}{2}-\frac{pq}{2}\right],
}
\tag{10}
\]
\[
\boxed{
C_h=
\frac{h-\chi}{4}T_+
+\frac{h+\chi}{4}T_-
+S_+S_-
-i(qS_++pS_-).
}
\tag{11}
\]

Thus every mass term with coefficient proportional to \(n\) cancels. The second term in (10), the \(\zeta\) factor in the duality, and the FI Gaussian phase have modulus one. For \(h=1,p=3,q=0\), (11) is \(-3\mu^2/2\), the cancellation in [wall-scalar.md, equation (7)](wall-scalar.md).

The physical masses obey \(|m_e|\le C(1+R/b)\). Therefore

\[
|\operatorname{Re}(\pi iC_h)|
\le C h^2(1+R^2/b^2),
\tag{12}
\]

where \(C\) is independent of \(N,h,b\). This is an \(h^2\) cost, rather than an \(Nh\) cost.

For \(z_j=e^{2\pi x_j}\), the complete core–external vector splits as

\[
\begin{aligned}
\prod_{e,j}4\sinh^2\frac{\pi i(t_e-u_j)}{\tau}
&=\exp\left(\frac{2\pi in}{\tau}\sum_ed_e\right)F_{\rm vec}(z),\\
F_{\rm vec}(z)
&=\prod_{e=1}^h\prod_{j=1}^n
(1-\eta_e z_j^{\sigma_e})^2,\qquad
\eta_e=e^{-2\pi id_e/\tau}.
\end{aligned}
\tag{13}
\]

The factors \(e^{-2\pi\sigma_e\sum_jx_j}\) are one because of the trace constraint. Also

\[
\operatorname{Re}\left(\frac{2\pi in}{\tau}\sum_ed_e\right)
=\frac{3\pi n}{2b}\sum_ed_e
\le C\frac{Nh}{b}.
\tag{14}
\]

Equations (6), (11), and (13) specify every non-phase scalar retained in the completed core.

## Magnetic contour

The trace-projected magnetic integral has rank \(h\) and weight

\[
\begin{aligned}
\mathcal M(y)
={}&e^{\pi i[K\sum_jy_j^2-Y^2]-\pi iDY}
D_h(y)^2\\
&\times
\prod_{j,a}\Gamma_h(i-\mu_a-y_j;i,i)
\prod_{j,b}\Gamma_h(i-\nu_b+y_j;i,i),
\qquad Y=\sum_jy_j.
\end{aligned}
\tag{15}
\]

Its positive-wall poles and negative-wall poles are respectively

\[
y=a_e+i\left(m+\frac13-\frac{a_e}{\sqrt3}\right),
\qquad
y=-a_e-i\left(m+\frac13-\frac{a_e}{\sqrt3}\right),
\qquad m\ge0.
\tag{16}
\]

The crucial invariant is

\[
\ell(y):=\operatorname{Im}y+\frac{\operatorname{Re}y}{\sqrt3}
=\begin{cases}
m+1/3,&\text{positive-wall pole},\\
-m-1/3,&\text{negative-wall pole}.
\end{cases}
\tag{17}
\]

Fix a padding \(\delta>0\), independent of every rank and of \(b\), and choose

\[
A=\frac{3R}{4b}+\delta.
\tag{18}
\]

Let \(\mathcal C_A\) consist of the segment

\[
y=x-\frac{ix}{\sqrt3},\qquad -A\le x\le A,
\tag{19}
\]

with vertical tails at \(\operatorname{Re}y=\pm A\), extending to \(\pm i\infty\). The central segment has \(\ell=0\) and stays at distance at least \(\sqrt3/6\) from every pole line. Both tails are horizontally at least \(\delta\) from every pole.

This is the complete physical continuation. At \(a_e=0\), deform the standard upward magnetic ray to \(\mathcal C_A\); the right and left deformations contain no pole because all poles then lie on the imaginary axis. The closing pieces at infinity lie in Gaussian decay sectors. Keep this same contour while replacing \(a_e\) by \(s a_e\), \(0\le s\le1\). Equations (17)–(18) keep it pole-free throughout. Thus it transports the original cycle and includes every residue that a fixed upward line would have crossed. No enumeration of pole orders or residue derivatives is necessary.

Write a point of the contour as

\[
y_j=x_j-\frac{ix_j}{\sqrt3}+is_j,\qquad |x_j|\le A.
\tag{20}
\]

On the segment \(s_j=0\); on a tail \(x_j=A\,\operatorname{sgn}s_j\). Set \(X=\sum_jx_j\), \(S_0=\sum_js_j\). Directly,

\[
\begin{aligned}
\operatorname{Re}\{\pi i[K\sum_jy_j^2-Y^2]\}
={}&\frac{2\pi}{\sqrt3}
\left[K\sum_jx_j^2-X^2\right]\\
&-2\pi\left[K\sum_jx_js_j-XS_0\right]\\
\le{}&\frac{2\pi}{\sqrt3}KhA^2
-2\pi A(K-h)\sum_j|s_j|.
\end{aligned}
\tag{21}
\]

The trace term is retained in this estimate.

## Bound along the physical continuation

All constants in this section are independent of \(b,N,h\). On the central segment, every magnetic gamma argument is

\[
z(u)=u+i\left(\frac13-\frac{u}{\sqrt3}\right),
\qquad |u|\le2A.
\tag{22}
\]

The logarithmic derivative of \(\Gamma_h(z;i,i)\) is

\[
\frac{d}{dz}\log\Gamma_h(z;i,i)
=-\pi(1+iz)\coth(\pi z).
\tag{23}
\]

Along (22), \(\coth(\pi z)\) is uniformly bounded. Integrating from \(i/3\) proves \(\log|\Gamma_h(z(u))|\le C(1+u^2)\). On a vertical tail the real part of the gamma argument is \(u=a_e\pm A\), with \(|u|\ge\delta\). Its recurrence

\[
\Gamma_h(z+i)=-2i\sinh(\pi z)\Gamma_h(z),\qquad
\left|\log|2\sinh(\pi z)|\right|
\le\pi|\operatorname{Re}z|+C_\delta
\tag{24}
\]

therefore gives

\[
\log|\Gamma_h(z(u)\pm is)|
\le C_\delta(1+A^2)+C_\delta A|s|.
\tag{25}
\]

There are \(3h^2\) magnetic gamma factors. The source in (15) contributes at most \(C h^2(1+A^2)+ChA\sum_j|s_j|\). Since all real parts of \(y_j\) remain in \([-A,A]\), the hyperbolic Vandermonde costs at most \(e^{Ch^2(1+A)}\), independently of the tail heights. For sufficiently small fixed \(h/N\), (21) absorbs all tail growth. Integrating the remaining tails and segment yields

\[
\boxed{
\frac1{h!}\int_{\mathcal C_A^h}|\mathcal M(y)|\,|d^hy|
\le
\exp\left[
\frac{2\pi}{\sqrt3}KhA^2
+C_\delta h^2(1+A^2)
+C_\delta h\log(2+A)
\right].
}
\tag{26}
\]

There is no \(h^2\log N\) loss. The contour length contributes only \([C_\delta(1+A)]^h/h!\).

The mixed mesons in the duality have arguments

\[
\mu_a+\nu_b=-v+i\left(\frac43+\frac{v}{\sqrt3}\right),
\qquad v=a_e+a_f.
\tag{27}
\]

This line is pole-free, and the same logarithmic-derivative argument gives a total meson cost \(e^{Ch^2(1+A^2)}\). Combining (12), (18), and (26), the total magnetic and contact growth, before the external-vector insertion, is

\[
\boxed{
\frac{3\sqrt3\pi}{8b^2}KhR^2
+O\left(\frac{Nh}{b}+\frac{h^2}{b^2}
+h\log(2+b^{-1})\right).
}
\tag{28}
\]

Here and below an \(O\)-constant may depend on \(\rho,\delta\), but not on \(b,N,h\).

## Mixed polynomial insertion

The external-vector factor can be retained exactly. This requires the mixed counterpart of the complementary-root construction in [wall-insertion.md](wall-insertion.md).

First work with generic masses near \(i(0,1)\), where both tilted contours and the FI projection converge absolutely. Define

\[
\begin{gathered}
\alpha_a=e^{-2\pi\mu_a},\qquad
\gamma_b=e^{2\pi\nu_b},\qquad z=e^{2\pi x},\\
P_+(z)=\prod_a(z-\alpha_a),\qquad
P_-(z)=\prod_b(z-\gamma_b),\\
C=(-1)^{N-p}e^{\pi(L+S)},\qquad
Q(z)=z^{N-p}P_+(z)-C^{-1}P_-(z).
\end{gathered}
\tag{29}
\]

The electric one-body weight \(w_L\) and the magnetic one-body weight \(M_L\) satisfy

\[
\frac{w_L(x+i)}{w_L(x)}
=\frac{M_L(x-i)}{M_L(x)}
=H(x):=Cz^{N-p}\frac{P_+(z)}{P_-(z)}.
\tag{30}
\]

The equality of the two multipliers uses \(K+\chi/2=N-q\in\mathbb Z\). For the electric strip, \(g=w_L/(1-H)\) has no extra gamma pole: each first antifundamental pole in that strip is canceled by the pole of \(H\). The corresponding cancellation holds in the downward magnetic strip. The remaining end pieces vanish by Gaussian decay. Thus, at a simple root \(z_j\) of \(Q\), the two quadrature weights are \(A_j/Q'(z_j)\) and \(B_j/Q'(z_j)\), where

\[
A_j=-\frac{i\,w_L(x_j)P_-(z_j)}{Cz_j},
\qquad
B_j=\frac{i\,M_L(x_j)P_-(z_j)}{Cz_j}.
\tag{31}
\]

Reflection gives

\[
w_L(x)M_L(x)
=i^\chi e^{-\pi D}
\frac{z^p}{P_+(z)P_-(z)}.
\tag{32}
\]

At a root of \(Q\), this implies

\[
\boxed{A_jB_j=i^\chi C^{-1}e^{-\pi D}\,z_j^{N-2}.}
\tag{33}
\]

Apply the electric quadrature to \(n=N-h\) variables and the magnetic quadrature to \(h\) variables. Complementary subsets partition the \(N\) roots. Their two Vandermonde factors cancel against the products of \(Q'\); equation (33) then makes their weight ratio independent of the subset. The scalar uninserted duality of [wall-rank.md, equation (10)](wall-rank.md) fixes that common ratio. Consequently every symmetric Laurent-polynomial insertion is carried to the formal difference between the complete root alphabet of \(Q\) and the \(h\) magnetic letters. This argument does not divide by a root discriminant or by a normalized partition function. Root collisions are handled by grouped residues and meromorphic continuation.

The product of all roots is

\[
P=(-1)^{\chi+1}e^{-\pi(L+D)}.
\tag{34}
\]

If \(V=\prod_{j=1}^hv_j\), \(v_j=e^{2\pi y_j}\), the electric determinant maps to \(P/V\). For every integer \(m\), direct FI Gaussian integration gives \(P^m\mapsto V^m\); the phase is
\((-1)^{(\chi+1)m+m^2-\chi m}=1\). Thus the exact trace substitution is \(P=V\), and the polynomial governing the complete root alphabet becomes

\[
\boxed{
Q_V(z)=z^{N-p}P_+(z)
-(-1)^{N+q+1}\frac{V}{\prod_b\gamma_b}P_-(z).
}
\tag{35}
\]

The electric elementary coefficient \(e_j\), \(0\le j\le n\), has representative

\[
\mathsf e_j(v)
=[t^j]\frac{\prod_{Q_V(\zeta)=0}(1+t\zeta)}
{\prod_{\ell=1}^h(1+tv_\ell)}.
\tag{36}
\]

This is a polynomial coefficient identity, including when roots collide. It does not assert that the off-shell magnetic variables are roots of \(Q_V\). Negative elementary coefficients may be represented through the electric determinant, which becomes one after trace projection. The resulting inserted duality continues to the physical contour \(\mathcal C_A^h\).

## External-vector norm

On \(\mathcal C_A\), all \(\alpha_a,\gamma_b,v_j\) lie in

\[
e^{-H_0}\le|z|\le e^{H_0},\qquad H_0=2\pi A.
\tag{37}
\]

For \(h/N<1/4\), every root of (35) lies in

\[
e^{-H_1}\le|\zeta|\le e^{H_1},\qquad
H_1=5H_0+\log4.
\tag{38}
\]

For the outer bound, on \(|z|=4e^{5H_0}\) compare \(z^{N-p}P_+\) with the second term of (35), using
\(\left|V/\prod_b\gamma_b\right|\le e^{(h+q)H_0}\).
The first term dominates because \(N-q\ge N-3h\) and \(h+q\le4h\). For the inner bound, compare the same two terms on \(|z|=e^{-5H_0}/4\); the second has no root inside and dominates because \(N-p\ge N-3h\) and \(h+p\le4h\). This proves (38) by Rouché's theorem with constants independent of the flavor split.

Applying Cauchy's coefficient bound to (36) on \(|t|=e^{-H_1}/2\) gives

\[
|\mathsf e_j(v)|
\le(3/2)^N2^h(2e^{H_1})^j.
\tag{39}
\]

The \(\eta_e\) in (13) obey \(0<|\eta_e|<1\). A positive characteristic factor uses \(\sum_{j=0}^n(-\eta_e)^j\mathsf e_j\). For a negative factor, use

\[
\prod_{j=1}^n(1-\eta_e z_j^{-1})
=(-\eta_e)^n\left(\prod_jz_j\right)^{-1}
\prod_{j=1}^n(1-\eta_e^{-1}z_j).
\tag{40}
\]

After trace projection the determinant is one; the \(|\eta_e|^n\) cancels the largest inverse power in the coefficient bound. Multiplication of these chosen representatives gives an entire exponential-polynomial magnetic symbol \(\Phi_{\rm vec}(v)\) satisfying

\[
\boxed{
\sup_{\mathcal C_A^h}|\Phi_{\rm vec}|
\le\exp[C Nh(1+A)]
\le\exp\left(C\frac{Nh}{b}\right),
\qquad 0<b\le b_0.
}
\tag{41}
\]

This retains the full external vector and introduces no new pole. The bound is deliberately coarse; its \(b^{-1}\) scale suffices for the action gap.

## Exact external pair

External–external differences may cross the opposite wall or approach coincidence. They can be retained as exact elliptic pairs rather than assigned a single chiral branch. Define

\[
F_\tau(d)=
\frac{\Gamma_{\rm e}(\Delta+d)^3\Gamma_{\rm e}(\Delta-d)^3}
{\Gamma_{\rm e}(d)\Gamma_{\rm e}(-d)},\qquad
K_\tau=\exp\left[-\frac{2\pi i\Delta^3}{\tau^2}+\frac{5\pi i}{6}\right].
\tag{42}
\]

For every real \(d\),

\[
|F_\tau(d)|
\le4\exp\left[\frac{3\zeta(3)}{\pi^2b^2}+\frac{\pi}{6b}\right].
\tag{43}
\]

Indeed, with \(r=e^{-2\pi b}\), the six chiral logarithms are bounded by
\[
6\sum_{m\ge1}
\frac{r^{2m/3}+r^{4m/3}}{m(1-r^m)^2}
\le\frac{3\zeta(3)}{\pi^2b^2}.
\]
The inequality follows from
\[
\frac{e^{-2x/3}+e^{-4x/3}}{(1-e^{-x})^2}\le\frac2{x^2}.
\]
The exact vector factor is \(\theta_0(d;\tau)\theta_0(-d;\tau)\), bounded by
\[
4\prod_{m\ge1}(1+r^m)^4\le4e^{\pi/(6b)}.
\]
These are uniform upper bounds, including zeros at coincidence.

The baseline quadratic in (6) already includes the external pairs. Replacing their baseline by the exact pair therefore multiplies the model by

\[
\mathcal R_{\rm ext}
=\prod_{e<f}
\frac{F_\tau(t_e-t_f)}
{K_\tau e^{\pi i(t_e-t_f)^2/\tau^2}}.
\tag{44}
\]

Since \(|t_e-t_f|\le1\), equations (42)–(43) give

\[
|\mathcal R_{\rm ext}|\le
\exp\left(C\frac{h^2}{b^2}+C\frac{h^2}{b}\right),
\qquad 0<b\le b_0.
\tag{45}
\]

Thus opposite-wall pairs do not create an \(Nh/b^2\) error. If only the external hyperbolic vectors are retained instead, their cost is smaller and the same conclusion holds.

## Combined action gap

Put \(c_*=3\sqrt3\pi/8\). Combining (6), (10)–(15), (26), (41), and (45), the absolute completed scalar-magnetic factor is bounded by

\[
\exp\left[
-\frac{c_*}{b^2}
\left(N\sum_ed_e^2-U^2-KhR^2\right)
+C\frac{h^2}{b^2}
+C\frac{Nh}{b}
+Ch\log(2+b^{-1})
\right].
\tag{46}
\]

All constants in (46) are independent of \(b,N,h\). In particular, the first magnetic term in (28) has not been hidden inside the error.

By (4), \(U^2\le h^2d_+^2\), and \(K\le N\). Hence

\[
N\sum_ed_e^2-U^2-KhR^2
\ge Nh\left[d_-^2-R^2-\frac hN d_+^2\right].
\tag{47}
\]

At \(h/N=0\), the bracket tends to

\[
g_\rho:=\left(\frac13-\rho\right)^2-\frac1{36}>0.
\tag{48}
\]

Choose a sufficiently small fixed \(\kappa_\rho>0\). Continuity of (47) makes its bracket at least \(g_\rho/2\) for \(h/N\le\kappa_\rho\), and decreasing \(\kappa_\rho\) again absorbs the \(Ch^2/b^2\) term in (46). This choice can also satisfy the tail-convergence and root-annulus restrictions above. Next choose \(b_0(\rho)>0\) sufficiently small to absorb \(CNh/b+Ch\log(2+b^{-1})\).

It follows that there are \(c_\rho>0\) and \(N_0(\rho)\), independent of \(b,h\), such that

\[
\boxed{
\left|
e^{E_{\rm cl}+2\pi in\sum_ed_e/\tau+\pi iC_h}
\prod_{a,b}\Gamma_h(\mu_a+\nu_b)\,
\frac1{h!}\int_{\mathcal C_A^h}
\mathcal M(y)\Phi_{\rm vec}(e^{2\pi y})\,d^hy\,
\mathcal R_{\rm ext}
\right|
\le e^{-c_\rho Nh/\beta^2}
}
\tag{49}
\]

for \(N\ge N_0(\rho)\), \(1\le h\le\kappa_\rho N\), \(0<\beta\le2\pi b_0(\rho)\), and every external configuration in (2). The harmless pure phases from the duality are omitted from the left side.

## Measure and scope

The induced trace measure decomposes as

\[
d_{H_N}\lambda
=\sqrt{\frac Nn}\,
\prod_{e=1}^h d\lambda_e\,d_{H_n}x,
\qquad d\lambda_e=\frac{i}{\tau}\,dt_e.
\tag{50}
\]

The core integral with induced measure is \(n!\sqrt n\,Z^{\rm tr}_{n,K}\). In the \(1/N!\)-normalized full integral, division by the central pure-sector modulus \(\sqrt N\) therefore leaves the measure factor

\[
\frac{n!}{N!}|\tau|^{-h}\prod_e|dt_e|.
\tag{51}
\]

Summing over the \(\binom Nh\) choices of external labels converts \(n!/N!\) to \(1/h!\). The physical external domain has bounded length in every coordinate, and \(|\tau|^{-h}\) is absorbed by a further fixed fraction of the exponent in (49). Thus the complete family of these pure completed contributions, summed over \(1\le h\le\kappa_\rho N\), is also exponentially small compared with the central pure sector.

This is a bound on the specified completed model, with the external vector and exact external pairs present. It is uniform through collisions of magnetic pole families and requires no separation of individual Bethe roots. The heavy core modular insertion and the equality between an original compact elliptic contribution and this continued completion remain outside this theorem. The separate [wall-mass-system.md](wall-mass-system.md) now treats the heavy insertion using the fixed contour margin in (17)–(19) and a sharper physical root annulus. The compact-to-completed identification remains open.
