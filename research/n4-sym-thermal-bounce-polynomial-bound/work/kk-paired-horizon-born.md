# First protected-order paired-horizon insertion

The completed radial kernel gives a finite first-order Born formula for the actual paired-horizon response. It uses only classical incoming solutions on the two inherited contours from $r=1$ and $r=-i$ to the central boundary. Both contours avoid the origin. No regular-origin condition is imposed on the singular corrected equation.

At fixed horizon units and wall parameters $\omega=e^{i\pi/4}W$, $k=e^{-i\pi/4}K$, let $\Phi_+$ be the classical physical incoming solution normalized to unit source in the real central boundary basis. Let $\Phi_- =\Phi_+^\sharp$ be its adjacent-horizon reflection, with the inherited normalization. Define

\[
I_\pm=\int_{\mathcal C_\pm}
\left[p_1(\Phi_\pm')^2+q_1\Phi_\pm^2\right]dx,
\tag{1}
\]

where the central coefficients $p_1,q_1$ are displayed below, and $\mathcal C_\pm$ run from $x=e^{\pm i\pi/4}$ to the same positive-real boundary ray. Then

\[
\boxed{
\left.\partial_\gamma\mathcal G_{\mathrm{odd}}\right|_0
=-\frac{i\pi^2}{8}(I_+-I_-)
=\frac{\pi^2}{4}\operatorname{Im}I_+.}
\tag{2}
\]

The square in (1) is bilinear, without complex conjugation. Formula (2) retains the complete first protected-order kernel and unit-vacuum normalization. It is an exact first derivative at $\gamma=0$, not a claim that the truncated effective equation defines a controlled finite-$\gamma$ interior problem.

## Radial operator and central coefficient

Use the completed equation and field convention of [kk-radial-normal-form.md](kk-radial-normal-form.md) and [kk-lower-kernel.md](kk-lower-kernel.md):

\[
L_\gamma\phi=-(P_\gamma\phi')'+R_\gamma\phi=0,
\qquad P_\gamma=P_0+\gamma P_1,
\qquad R_\gamma=R_0+\gamma R_1,
\]

\[
P_0=r^3F,\quad P_1=r^3Fa(w),\quad
R_0=r^3\left(\frac{k^2}{r^2}-3-\frac{\omega^2}{F}\right),
\]

\[
R_1=r^3\left[
c(w)\frac{k^2}{r^2}+d(w)-48w^2\frac{k^4}{r^4}
-b(w)\frac{\omega^2}{F}\right],
\quad F=r^2-r^{-2},\quad w=r^{-4},
\tag{3}
\]

\[
\begin{aligned}
a&=-75w-165w^2+501w^3,&
b&=75w+129w^2+27w^3,\\
c&=1014w^2-1720w^3,&
d&=-4050w^2+3816w^3+\frac{135}{4}w^4.
\end{aligned}
\tag{4}
\]

The temporal sign in $R_1$ is Lorentzian. The supplied background shift, metric/five-form completion, equation reduction and source field convention are already included in (4); none is added again here.

Put $c_0=e^{-i\pi/4}$, $r=c_0x$, and $D=1+x^4$. Multiplying the rotated equation by its common nonzero factor gives

\[
-(p_\gamma\psi')'+q_\gamma\psi=0,
\quad p_\gamma=p_0+\gamma p_1,\quad q_\gamma=q_0+\gamma q_1,
\]

\[
p_0=xD,\qquad q_0=K^2x+\frac{W^2x^5}{D}-3x^3,
\tag{5}
\]

\[
\boxed{p_1=75x-90x^{-3}-666x^{-7}-501x^{-11},}
\]

\[
\boxed{\begin{aligned}
q_1={}&K^2(1014x^{-7}+1720x^{-11})-4050x^{-5}\\
&-(3816+48K^4)x^{-9}+\frac{135}{4}x^{-13}\\
&+\frac{W^2}{D}(-75x+129x^{-3}-27x^{-7}).
\end{aligned}}
\tag{6}
\]

All central coefficients are real on $x>0$ for real $W,K,\gamma$. Their high poles at zero make the contour restriction essential. They are harmless on fixed contours bounded away from zero, and remain explicit insertions if an anchor is later allowed to scale toward zero.

## Reflection and horizon datum

For real $\gamma$, the original coefficients obey

\[
P_\gamma^\sharp=iP_\gamma,\qquad
R_\gamma^\sharp=-iR_\gamma,
\qquad u^\sharp(r)=\overline{u(-i\bar r)}.
\tag{7}
\]

Accounting for the derivative in this antilinear map shows that it preserves the equation. In the central coordinate it is ordinary conjugation, both for the classical solution and its first variation.

Let $h_\gamma$ have physical incoming Frobenius coefficient one. Since $a(1)=261$ and $b(1)=231$,

\[
h_\gamma\sim(r-1)^{\alpha_+(\gamma)},\qquad
\alpha_+(\gamma)=-\frac{i\omega}{4}(1-15\gamma)+O(\gamma^2).
\tag{8}
\]

Its reflected solution must retain the local coordinate induced by (7):

\[
h_\gamma^\sharp(r)\sim[i(r+i)]^{\alpha_-(\gamma)},\qquad
\alpha_-(\gamma)=\frac{\omega}{4}(1-15\gamma)+O(\gamma^2).
\tag{9}
\]

Thus $\dot\alpha_\pm=-15\alpha_\pm$ at fixed horizon frequency. In (9), replacing $\log[i(r+i)]$ by $\log(r+i)$ while independently resetting the leading coefficient would change the inherited first-order phase.

At the wall, $\operatorname{Re}\alpha_\pm=W/(4\sqrt2)>0$. The horizon variations contain $\dot\alpha_\pm\log\zeta_\pm$ but remain controlled by these positive exponents. This is why the self-bilinear integrals in (1) converge even when the mixed horizon integral discussed below needs a finite-part prescription.

## Lagrange variation with its endpoint term

For any solution $y_\gamma$ of a Sturm–Liouville family

\[
-(p_\gamma y_\gamma')'+q_\gamma y_\gamma=0,
\]

write $\dot y=\partial_\gamma y_\gamma|_0$. Direct differentiation gives the exact identity

\[
\boxed{
\frac d{dx}\left[
p_0(y\dot y'-y'\dot y)+p_1yy'\right]
=p_1(y')^2+q_1y^2.}
\tag{10}
\]

The term $p_1yy'$ is part of the varied boundary flux. It must be retained before taking endpoint limits or splitting a contour.

Choose the real central boundary pair with zero finite source coefficient,

\[
S=x^{-1}-\frac{W^2+K^2}{2}x^{-3}\log x+\cdots,
\qquad N=x^{-3}+\cdots,
\qquad \mathscr W(S,N)=-2.
\tag{11}
\]

The insertion decays sufficiently rapidly at infinity that the coefficients shown in (11) are unchanged through first order. If $h_\gamma=A_\gamma S+B_\gamma N+\cdots$, then

\[
\lim_{x\to\infty}
\left[p_0(h\dot h'-h'\dot h)+p_1hh'\right]
=-2(A\dot B-B\dot A).
\tag{12}
\]

Indeed, $p_1=O(x)$, $h=O(x^{-1})$, and $h'=O(x^{-2})$, so the added flux vanishes as $O(x^{-2})$. The insertion density is $O(x^{-3})$ or smaller and is integrable. There is no new ultraviolet divergence from (3).

At either incoming endpoint, write $y_\gamma=C_\gamma\zeta^{\alpha(\gamma)}(1+O(\zeta))$. The two pieces of the flux in (10) are $O(\zeta^{2\alpha})$, including the exponent variation; the logarithm cancels in the antisymmetric Wronskian. They tend to zero because $\operatorname{Re}\alpha>0$. The density is $O(\zeta^{2\alpha-1})$ and is locally integrable. A changing horizon normalization $C_\gamma$ does not change this conclusion.

Integrating (10) therefore yields the quotient formula

\[
\boxed{
\dot m_c:=\partial_\gamma\left(\frac{B_\gamma}{A_\gamma}\right)_0
=-\frac1{2A^2}\int_{\mathcal C}
\left[p_1(h')^2+q_1h^2\right]dx
=-\frac12\int_{\mathcal C}
\left[p_1(\Phi')^2+q_1\Phi^2\right]dx,}
\tag{13}
\]

where $\Phi=h/A$ has unit central source. In particular, the variation of the physical source denominator is already included in (13). No separate unknown $\dot A/A$ appears. The classical source is nonzero on the wall by the established open-connection estimate.

## Paired contour and outer cancellation

Choose any positive anchor $d$ reached by the inherited upper central contour from $x=e^{i\pi/4}$, with its conjugate lower contour from $x=e^{-i\pi/4}$. Both avoid zero and the other horizon singularities. Continue each along the common positive real ray from $d$ to infinity. The classical normalized solutions obey

\[
\Phi_-(x)=\overline{\Phi_+(x)}\quad(x>0),\qquad
I_-=\overline{I_+}.
\tag{14}
\]

For the reflection-odd half-difference in [kk-central-ray-connection.md](kk-central-ray-connection.md), the unit-vacuum coefficient is $\kappa_3=\pi^2/4$ and

\[
\mathcal G_{\mathrm{odd}}
=\frac{i\pi^2}{4}(m_{c,+}-m_{c,-}).
\tag{15}
\]

Applying (13) to each column proves (2). A useful form keeps the common outer cancellation explicit. With

\[
\mathcal B[f,g]=p_1f'g'+q_1fg,
\]

one has

\[
\begin{aligned}
I_+-I_-={}&
\int_{\mathcal C_+^{\rm in}}\mathcal B[\Phi_+,\Phi_+]dx
-\int_{\mathcal C_-^{\rm in}}\mathcal B[\Phi_-,\Phi_-]dx\\
&+\int_d^\infty
\mathcal B[\Phi_+-\Phi_-,\Phi_++\Phi_-]dx.
\end{aligned}
\tag{16}
\]

This is an exact algebraic cancellation in the actual first variation. Estimating the two outer squares independently would discard it. If (10) is applied separately to the inner and outer pieces, their finite-anchor flux terms cancel; omitting them on either piece would change (16).

Formula (16) is the appropriate starting point for an inner impedance estimate and a positive outer transfer estimate. It does not assume that the whole paired difference equals a single bounce sector, and it does not establish a weighted momentum bound for its first variation by itself.

## Mixed horizon Wronskian and finite part

There is a second representation, useful for tracking horizon normalization. It also shows why an unqualified mixed Born integral is incorrect. Work in the original variable with $u_\gamma=h_\gamma$, $v_\gamma=h_\gamma^\sharp$, and

\[
J_\gamma=P_\gamma(u_\gamma v_\gamma'-u_\gamma'v_\gamma).
\]

At finite cutoff points $a$ and $b$ on a contour oriented from $r=1$ to $r=-i$, direct Lagrange identities give

\[
\begin{aligned}
\dot J={}&
\left[P_0(\dot u v'-\dot u'v)-P_1u'v\right]_{a}\\
&+\left[P_0(u\dot v'-u'\dot v)+P_1uv'\right]_{b}\\
&-\int_a^b\left[P_1u'v'+R_1uv\right]dr.
\end{aligned}
\tag{17}
\]

This finite-cutoff identity is exact. Unlike (13), the mixed integrand has a $1/\zeta$ endpoint term because the other horizon solution generally contains an outgoing local component.

Use the inherited local coordinates

\[
\zeta_+=r-1,\qquad \zeta_-=i(r+i).
\]

For the horizon normalizations (8)–(9), the two endpoint brackets in (17) have the asymptotics

\[
J_0[\dot\alpha_+\log\zeta_++123]+o(1),\qquad
J_0[\dot\alpha_-\log\zeta_-+123]+o(1),
\tag{18}
\]

respectively. Each $123$ is $(a(1)+b(1))/4$. Thus define

\[
\begin{aligned}
\operatorname{FP}\!\int_{1}^{-i}\mathcal B_r[u,v]dr
={}&\lim_{a\to1,\,b\to-i}\Bigg\{
\int_a^b[P_1u'v'+R_1uv]dr\\
&\hspace{15mm}-J_0\left[
\dot\alpha_+\log\zeta_+(a)
+\dot\alpha_-\log\zeta_-(b)\right]\Bigg\}.
\end{aligned}
\tag{19}
\]

All logarithms and the path in (19) are inherited from the same horizon continuations. Equations (17)–(19) give the closed classical bilinear identity

\[
\boxed{
\dot J=246J_0-
\operatorname{FP}\!\int_{1}^{-i}[P_1u'v'+R_1uv]dr.}
\tag{20}
\]

The coefficient $246$ is consistent with the local incoming/outgoing normalization

\[
P_\gamma\operatorname{Wr}(h_{\rm in},h_{\rm out})
=2i\omega(1+246\gamma)+O(\gamma^2).
\tag{21}
\]

It is not an extra multiplicative correction to (2). Dividing $J_\gamma$ by the two boundary sources introduces their variations as well. Formula (13) performs that quotient differentiation directly and avoids the mixed finite-part integral. If the horizons are normalized differently, their logarithmic normalization derivatives must also be added to (18); the source-normalized response remains unchanged.

## Original basis, resonance and fixed temperature

The original boundary basis retains

\[
S_r=r^{-1}+Lr^{-3}\log r+\cdots,\qquad
N_r=r^{-3}+\cdots,\qquad L=\frac{\omega^2-k^2}{2}.
\]

The source pair is chosen with zero finite $r^{-3}$ coefficient, and $\log c_0=-i\pi/4$ is transported. The relation to the central ratio remains

\[
m_r=-im_c-\frac\pi8(W^2+K^2),\qquad
\dot m_r=-i\dot m_c.
\tag{22}
\]

There is no direct first-order change in this resonance coefficient. Consequently

\[
G_R=-2\kappa_3m_r
=\frac{i\pi^2}{2}m_c+\frac{\pi^3}{16}(W^2+K^2),
\qquad
\dot G_R=-\frac{i\pi^2}{4}I_+.
\tag{23}
\]

In original radial coordinates the unit-original-source profile is $c_0^{-1}\Phi_+$. Its insertion integral is $I_r=-iI_+$, so $\dot G_R=\kappa_3 I_r$, agreeing with (23). This checks the rotation phase without changing the unit-vacuum normalization.

The displayed formulas hold at fixed horizon radius. For the observable at fixed physical temperature, put $r_0=\pi T$ and use

\[
r_h=r_0(1-15\gamma)+O(\gamma^2),\qquad
\hat p=p/r_h=(p/r_0)(1+15\gamma)+O(\gamma^2).
\]

For the paired response, the full first derivative is therefore

\[
\boxed{
\left.\partial_\gamma\mathcal G_{\mathrm{odd}}^{\rm phys}\right|_{T,0}
=r_0^2\left[
\dot{\mathcal G}_{\mathrm{odd}}^{\rm hor}
+15(W\partial_W+K\partial_K-2)
\mathcal G_{\mathrm{odd},0}^{\rm hor}\right],}
\tag{24}
\]

evaluated at $W=|\omega_{\rm phys}|/r_0$, $K=|k_{\rm phys}|/r_0$ on the wall. The same dilation acts on the nonlocal full response. The phase contact in (22) is homogeneous of degree two, so this dilation annihilates it. The horizon exponent is also consistent: $\hat\omega(1-15\gamma)=\omega_{\rm phys}/r_0+O(\gamma^2)$, so its first variation cancels when physical temperature and frequency are held fixed.

If the full radial ratio is tracked at a fixed physical subtraction scale, restoring units additionally gives

\[
m_{\rm phys}=r_h^2m_{\rm hor}-L_{\rm phys}\log r_h.
\tag{25}
\]

The fixed-temperature derivative of the last term is the common contact $+15L_{\rm phys}$, or $-30\kappa_3L_{\rm phys}$ in $G_R$. It cancels in the paired difference. This is the existing resonant scale term, not a new divergence of the Born insertion.

At fixed dimensionless frequency, conversion to the formal core insertion parameter $\Gamma=\gamma\omega^4$ is simply $\partial_\Gamma=\omega^{-4}\partial_\gamma$. Equation (24) specifies when the fixed-temperature dilation must be included before making that conversion.

## Scope

Equations (2), (13), (16) and (20) are actual first-order contour identities for the completed scalar kernel. Every integral is evaluated on classical solutions. The single-horizon squares have convergent horizon and boundary limits; the mixed horizon formula has the explicit finite part (19). Neither construction approaches the origin or selects a new finite-$\gamma$ solution there.

The remaining estimate is to control the paired inner insertion and the outer density difference with the required frequency and momentum weights, then match the exponentially normalized fixed-core limit to its selected sector. Classical positivity is an input to such estimates, not a theorem about the singular corrected operator. No first-order tail bound, all-order remainder bound or finite-rank SYM conclusion is claimed in this note. The kernel itself was not recomputed or retested.

The two finite-cutoff Lagrange identities underlying (17) were checked symbolically for arbitrary coefficient functions with SymPy through `uv run --no-project --with sympy python`; both residuals were exactly zero. The endpoint limits and normalization factors are derived above. All local links resolve and the note has no trailing whitespace.
