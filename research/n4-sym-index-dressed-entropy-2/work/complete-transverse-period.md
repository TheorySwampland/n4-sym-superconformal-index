# Complete transverse coefficient period

Date: 2026-10-28. Eighth direct-contour batch. Status: a complete signed three-fugacity period and its gauge-total-variation lower rate are evaluated at both small-charge targets. Every physical mode and the scalar factor are retained. The scalar coefficient is **not** extracted, so this is not an obstruction to arbitrary four-fugacity/gauge contours and is not a coefficient-entropy lower bound. The new derivation awaits independent review.

The unit entry, authoritative problem, current report, [modular calculation](modular-signed-pressure.md), and [previous angular-fiber result](small-charge-contour.md) were read. The Markdown style skill was applied. The proof below is analytic; short symbolic calculations simplified its algebraic constants and checked rational interval signs. No numerical optimization was used.

## Result

Use either of the pairs

\[
(t,B)=\left(\frac29,\frac{1035}{21296}\right),
\qquad
(t,B)=\left(\frac14,\frac{544}{3375}\right),
\tag{1}
\]

whose gravitational comparison at \((1,B,B,0)\) is respectively

\[
S_{2/9}=\frac{\pi\sqrt{2115}}{968},
\qquad
S_{1/4}=\frac{8\pi\sqrt2}{75}.
\tag{2}
\]

Let \(\lambda\in(0,1)\) be the unique root in that interval of

\[
\lambda^3-3\lambda+\frac{4t}{1+t^2}=0,
\tag{3}
\]

and define

\[
a=\frac{\lambda+i}{\lambda-i},\qquad
x_*=a^2,\qquad u_*=v_*=-it,\qquad p_*=q_*=-iat,
\tag{4}
\]

\[
d_t=\frac{2\lambda^2(3-\lambda^2)}{(1-\lambda^2)^3},
\qquad
e_t=\frac{4\lambda^2(1-t^2)}{(1-\lambda^2)^3(1+t^2)},
\qquad w=\frac{B}{d_t}.
\tag{5}
\]

The trial probability density

\[
d\rho(\varphi)=\left(1+2\sqrt w\cos\varphi\right)
\frac{d\varphi}{2\pi}
\tag{6}
\]

is smooth and bounded below by a positive constant: in fact \(w<1/5\) at both targets. Its only nonzero positive Fourier moment is \(z_1=\sqrt w\).

For \(n=N^2\), choose any integer \(L_N\) with \(L_N/n\to B\), and any scalar radii \(r_N\to1\), \(0<r_N<1\). Put \(x_N=r_Nx_*\). Define the **entire transverse coefficient**, at a fixed gauge matrix, by

\[
\mathcal T_{N,L_N}(U;x_N)
=[u^{L_N}v^{L_N}p^0]
\exp\left[\sum_{m\ge1}\frac{f_m(x_N,u,v,p)}m
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)\right],
\qquad q=x_Nuv/p.
\tag{7}
\]

Then

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\int_{SU(N)}dU\,
|\mathcal T_{N,L_N}(U;x_N)|
\ge
\mathcal H_t:=B\left[
2\log\frac1t+
\frac{2(1-t^2)}{(1+t^2)(3-\lambda^2)}
\right]>S_t.}
\tag{8}
\]

The exact constants and approximate values are

| \(t\) | \(w\) | \(w e_t\) | \(\mathcal H_t\) |
| --- | --- | --- | --- |
| \(2/9\) | \(0.0757916\ldots\) | \(0.0302007\ldots\) | \(0.1763990\ldots\) |
| \(1/4\) | \(0.1883086\ldots\) | \(0.0982790\ldots\) | \(0.5451792\ldots\) |

Equation (8) is invariant under every homologous deformation of the three transverse fugacity contours, including contours depending on the gauge matrix. Completing those three integrals before taking gauge modulus therefore does not close the small-charge estimate. The earlier angular-only obstruction did not complete these two electric coefficient integrals. In particular, the old fixed-witness finite-radius escape does not evade (8): changing a transverse radius leaves the complete period (7) unchanged.

The proof supplies a unique dominant saddle of the whole transverse period, an explicit nonzero finite-rank amplitude, and its analytic finite-rank displacement. It does not substitute a saddle action for the period. The scalar factor remains exact throughout, including all of its pair poles.

## Exact transverse saddle

At \(u=v=s\), \(p=q=as\), \(x=a^2\), the first physical mode is

\[
f_1=1-\frac{(1-a^2)(1-s)^2}{(1-as)^2}.
\tag{9}
\]

With \(q=xuv/p\) imposed before differentiation,

\[
D_uf_1=D_vf_1
=\frac{(1-a)^2(1+a)s(1-s)}{(1-as)^3},
\qquad D_pf_1=0.
\tag{10}
\]

At \(s=-it\), equation (3) makes the quantity in (10) real and positive. Direct simplification gives

\[
D_uf_1=D_vf_1=d_t>0,\qquad
\operatorname{Re}(f_1-1)=e_t>0.
\tag{11}
\]

One useful identity in this simplification is

\[
(1+\lambda^2)(1+t^2)-4\lambda t
=(1-\lambda^2)^2(1+t^2),
\tag{12}
\]

which follows immediately from (3). Thus the complete limiting charge equations are

\[
w(D_uf_1,D_vf_1,D_pf_1)=(B,B,0),
\tag{13}
\]

as complex equalities, not merely after taking real parts. The preceding radial witness did not have this property in its common electric direction.

At \(t=2/9\), rational substitution in (3) gives \(29/100<\lambda<291/1000\); at \(t=1/4\), it gives \(13/40<\lambda<163/500\). Formula (5) then gives \(w<1/5\). Also

\[
\frac{e_t}{d_t}
=\frac{2(1-t^2)}{(1+t^2)(3-\lambda^2)}
>\frac35
\tag{14}
\]

at both targets. For example, \(t\le1/4\) and \(\lambda>29/100\) bound the left side below by \(300000/495703>3/5\).

These elementary bounds already prove the last inequality in (8). Indeed, \(\log4>4/3\), from the first term of the positive atanh series for \(\log2\), and

\[
\frac{S_{2/9}}B
=\frac{22\pi\sqrt{2115}}{1035}
<\frac{22264}{7245}
<\frac{49}{15},
\]
\[
\frac{S_{1/4}}B
=\frac{45\pi\sqrt2}{68}
<\frac{2475}{833}
<\frac{49}{15}.
\tag{15}
\]

Here \(\pi<22/7\), \(\sqrt{2115}<46\), and \(\sqrt2<10/7\) suffice. At both radii, (14) and \(2\log(1/t)>8/3\) give \(\mathcal H_t/B>49/15\). The approximate values in the table are not needed for the separation.

## Global transverse dominance

Write

\[
a=C+iS,\qquad
C=\frac{\lambda^2-1}{1+\lambda^2}<0,\qquad
S=\frac{2\lambda}{1+\lambda^2}>0,
\]
\[
u=t e^{i(\sigma+\delta)},\quad
v=t e^{i(\sigma-\delta)},\quad
p=at e^{i(\sigma+\chi)},\quad
q=at e^{i(\sigma-\chi)}.
\tag{16}
\]

This is a twofold covering of the physical three-torus. The simultaneous shift \((\sigma,\delta,\chi)\mapsto(\sigma+\pi,\delta+\pi,\chi+\pi)\) represents the same physical point. With \(s=t e^{i\sigma}\), \(c=\cos\delta\), and \(d=\cos\chi\),

\[
f_1-1
=-\frac{(1-a^2)(1-2sc+s^2)}{1-2asd+a^2s^2}.
\tag{17}
\]

The real part is affine in \(c\), so its maximum occurs at \(c=\pm1\). Using the covering symmetry, take \(c=1\). Put

\[
K=t+t^{-1},\qquad L=t^{-1}-t,\qquad
\psi=\sigma+\arg a.
\]

Before maximizing \(c\), its coefficient in \(\operatorname{Re}(f_1-1)\) has the sign of \(\sin\psi\). Consequently the choice \(c=1\) can be made with \(\sin\psi\ge0\). The real part now has the exact form

\[
\operatorname{Re}(f_1-1)
=2LS\frac{A_0+dB_0}{D(d)},
\tag{18}
\]
\[
A_0=2\sin\psi-SK,\qquad
B_0=2(S\cos\psi-C\sin\psi),
\]
\[
D(d)=K^2-4Kd\cos\psi+4d^2-4\sin^2\psi>0.
\tag{19}
\]

The cubic gives

\[
SK=\frac{8}{(1+\lambda^2)(3-\lambda^2)}>2.
\tag{20}
\]

Thus \(A_0<0\) for every \(\psi\). Wherever (18) is positive, \(dB_0>0\). Hold the sign of \(d\) fixed and increase \(e=|d|\). The numerator becomes \(A_0+e\widetilde B_0>0\), with \(\widetilde B_0>0\), and

\[
D-eD'=K^2-4\sin^2\psi-4e^2
\ge K^2-8>0.
\tag{21}
\]

If \(D'\le0\), differentiation of the quotient in (18) is immediately positive. If \(D'>0\), its numerator is \(\widetilde B_0(D-eD')-A_0D'>0\). Every positive value therefore increases strictly towards \(d=1\) or \(d=-1\). No interior angular maximum with positive energy is missed.

The endpoint \(d=-1\) is strictly negative everywhere. To see this, use the Cayley coordinate

\[
z=\frac{1+s}{1-s}=h+ik,\qquad
\left(h-\frac{1+t^2}{1-t^2}\right)^2+k^2
=\left(\frac{2t}{1-t^2}\right)^2.
\tag{22}
\]

For \(a'=(\lambda'+i)/(\lambda'-i)\), the corresponding branch satisfies

\[
f_1-1=-\frac{4i\lambda'}{(z+i\lambda')^2},
\qquad
\operatorname{Re}(f_1-1)
=-\frac{8\lambda'h(k+\lambda')}
{[h^2+(k+\lambda')^2]^2}.
\tag{23}
\]

The branch \(d=-1\) has \(a'=-a\), hence \(\lambda'=-1/\lambda\). Since \(1/\lambda>1>2t/(1-t^2)\), both \(\lambda'\) and \(k+\lambda'\) are negative. This proves the claim. The global positive maximum must therefore have \(d=1\).

On \(c=d=1\), let \(c_\sigma=\cos\sigma\), \(s_\sigma=\sin\sigma\). The remaining real function is

\[
E(\sigma)=\operatorname{Re}(f_1-1)
=\frac{N(\sigma)}{D(\sigma)^2},
\tag{24}
\]
\[
D(\sigma)=1+t^2-2t(Cc_\sigma-Ss_\sigma),
\]
\[
N(\sigma)=
4t(1-t^2)S^2c_\sigma
+4t(1-t^2)S(C-1)s_\sigma
-2(1-t^4)S^2.
\tag{25}
\]

Set \(\sigma_0=-\pi/2\), \(D_0=D(\sigma_0)\), and \(E_0=e_t\). Write

\[
D(\sigma)=D_0+D_c c_\sigma+D_s(1+s_\sigma),
\quad D_c=-2tC>0,\quad D_s=2tS>0,
\]
\[
N(\sigma)=E_0D_0^2+N_c c_\sigma+N_s(1+s_\sigma),
\quad N_s=4t(1-t^2)S(C-1)<0.
\tag{26}
\]

The stationary condition \(N_c=2E_0D_0D_c\) is exactly (3). Consequently

\[
\boxed{
E_0D(\sigma)^2-N(\sigma)
=E_0\bigl[D_c c_\sigma+D_s(1+s_\sigma)\bigr]^2
+(1+s_\sigma)\bigl[2E_0D_0D_s-N_s\bigr].}
\tag{27}
\]

Every coefficient on the right is positive. Equality holds only at \(\sigma=-\pi/2\). This completes the global maximum proof without a phase scan or a truncated-source estimate.

The maximum is nondegenerate in all three phase directions. In the \(\sigma\) direction this follows from (27). In the \(\delta\) direction, the affine coefficient is strictly positive at the maximum, since \(\sin\psi=-C>0\). In the \(\chi\) direction it follows from the strict endpoint derivative in (21). The exact evenness in \(\delta\) and \(\chi\) makes all mixed second derivatives with those variables vanish at the saddle. The negative real Hessian is therefore positive definite. After identifying the two covering representatives, the physical three-torus has one dominant saddle.

## Full finite-rank period

Choose well-spaced quantile eigenangles for (6), and let \(\mathcal B_N\) be a box of width \(N^{-5}\) around them. Its spacings are bounded above and below by positive multiples of \(N^{-1}\). On every such box, uniformly for each fixed \(m\),

\[
\frac{|\operatorname{Tr}U^m|^2-1}{n}
\longrightarrow
\begin{cases}w,&m=1,\\0,&m\ge2.\end{cases}
\tag{28}
\]

Separate the original scalar factor exactly:

\[
S_N^{\rm sc}(U;x_N)
=\sum_{m\ge1}\frac{x_N^m}{m}
\bigl(|\operatorname{Tr}U^m|^2-1\bigr),
\]
\[
R_N(U;X)
=\sum_{m\ge1}\frac{g_m(X)}m
\bigl(|\operatorname{Tr}U^m|^2-1\bigr),
\qquad f_m=x_N^m+g_m.
\tag{29}
\]

For the transverse integral, use the legal paired radii

\[
|u|=|v|=t,\qquad |p|=\sqrt{r_N}\,t,\qquad
|q|=\sqrt{r_N}\,t.
\tag{30}
\]

They are homotopic to the original angular Cauchy circle within its strict annulus. A fixed complex neighborhood of this torus remains in \(|u|,|v|,|p|,|q|<T<1\) for all sufficiently large \(N\). On that neighborhood every fixed transverse derivative of the complete regular source has an absolutely convergent geometric majorant. Hence (28), finite-mode convergence, and this majorant imply

\[
\frac1nR_N\longrightarrow w g_1
\tag{31}
\]

uniformly with every fixed number of derivatives, uniformly on \(\mathcal B_N\). The full regular source is retained in (31); finite Fourier support is a property of the trial density only.

Let \(\theta=(\theta_u,\theta_v,\theta_p)\) be the original physical phase coordinates, with a local lift containing the limiting saddle \(\theta_*\), and define

\[
\Psi_N(\theta;U)
=\frac1nR_N(U;\theta)
-i\frac{L_N}{n}(\theta_u+\theta_v).
\tag{32}
\]

Its limiting phase function has an exact critical point at \(\theta_*\), by (13), and a complex symmetric Hessian whose negative real part is positive definite. The holomorphic implicit-function theorem therefore gives an **exact** critical point

\[
\theta_N(U)=\theta_*+o(1),\qquad
\partial_\theta\Psi_N(\theta_N;U)=0,
\tag{33}
\]

uniformly for \(U\in\mathcal B_N\). In particular, take \(L_N\) to be the nearest integer to \(Bn\); rounding changes (32) and its first derivative by \(O(n^{-1})\). Arbitrary \(L_N/n\to B\) works as well. The exact \(p\leftrightarrow q\) symmetry fixes the paired angular coordinate, but is not used as a substitute for the electric equations in (33).

Translate the entire transverse torus by the constant imaginary displacement \(i\operatorname{Im}\theta_N\). This is a legal homotopy within the fixed strict complex neighborhood; it crosses no regular or scalar pole. On the translated torus the saddle is at \(\operatorname{Re}\theta_N\). Uniform convergence in (31), the global maximum gap, and the positive definite real Hessian show that the entire complement of a fixed saddle neighborhood is exponentially smaller. Local analytic Taylor expansion gives the complex Gaussian amplitude. Its cubic term integrates to zero, and the uniformly bounded higher derivatives give a relative \(O(n^{-1})\) error. No other saddle contributes at this rate.

Put \(H_N(U)=-\partial_\theta^2\Psi_N(\theta_N(U);U)\). Then \(\operatorname{Re}H_N\) is uniformly positive definite, and the **complete signed coefficient** (7) satisfies

\[
\boxed{
\mathcal T_{N,L_N}(U;x_N)
=e^{S_N^{\rm sc}(U;x_N)}t^{-2L_N}
\frac{e^{n\Psi_N(\theta_N(U);U)}}
{(2\pi n)^{3/2}\sqrt{\det H_N(U)}}
\left[1+O(n^{-1})\right].}
\tag{34}
\]

The square root is the continuous Gaussian branch on matrices with positive definite real part. The determinant uses the original physical phase coordinates, so no factor from the covering (16) is omitted. The error is relative and uniform over the boxes for every sequence \(r_N\to1\). In particular, the complete period is eventually nonzero throughout each box. This evaluates the whole conditional coefficient, rather than a selected integrand term.

## Haar and scalar factor in the conditional period

The scalar factor in (34) has never been replaced by a finite-mode approximation. At the fixed nontrivial phase \(x_*\), its pair kernel is

\[
-\log|1-r_Nx_*e^{i(\varphi-\varphi')}|.
\tag{35}
\]

It is bounded below by \(-\log2\), uniformly in \(r_N\). Truncate it above, pass to the empirical-density limit uniformly on the quantile boxes, and then remove the truncation. This gives

\[
\liminf_N\inf_{U\in\mathcal B_N}
\frac1n\operatorname{Re}S_N^{\rm sc}(U;x_N)
\ge w\operatorname{Re}x_*.
\tag{36}
\]

The limiting integral equals this value because (6) has only its first Fourier moment. This lower estimate allows arbitrarily fast or slow approaches \(r_N\to1\); possible near-contacts in (35) only increase the scalar logarithm. The \(-1\) subtraction contributes \(\log|1-x_N|=O(1)\), and the diagonal scalar factors contribute only \(O(N)\) at this nontrivial scalar phase.

The full Vandermonde on the same well-spaced boxes has

\[
\frac1n\log|\Delta(U)|^2\longrightarrow -w,
\tag{37}
\]

uniformly, with a diagonal error \(O(\log N/N)\). The Weyl normalization and box volume cost \(O(N\log N)\) in the logarithm. Combining (31), (34), (36), and (37) gives

\[
-w+w\operatorname{Re}x_*+w\operatorname{Re}g_1
-2B\log t
=w e_t-2B\log t=\mathcal H_t,
\]

proving (8) through all integer ranks. The \(U(N)\) eigenangle coordinates are only the usual lift of a ratio-invariant SU observable; the common center circle integrates to one and does not add a U(1) theory.

The complete saddle and its strict action gap persist when the scalar phase moves in a sufficiently small fixed arc around \(\arg x_*\). The critical point is again supplied by (33), and its value varies continuously. Thus the obstruction also applies when the remaining scalar phase is integrated **after** taking the modulus of the complete transverse coefficient. It is not confined to a measure-zero scalar phase.

## Scalar coefficient and gauge cancellation remain separate

The full transverse coefficient is invariant under homologous transverse contour changes, including changes depending on \(U\). If a deformation crosses poles and retains their complete oriented residue current, it returns the same coefficient (7). Equation (8) consequently rules out closing this estimate by completing only those three fugacity integrals and then taking gauge modulus. At \(a_1/N^2\to1\), the scalar Cauchy factor has zero rate for every \(r_N\to1\).

It does **not** follow that extracting the scalar coefficient first, or completing the joint four-fugacity period before gauge modulus, has the same rate. The scalar equation is explicitly unfulfilled:

\[
D_xf_1=\frac{a(a+it)(1+it)^2}{(1+iat)^3},
\]
\[
\boxed{
wD_xf_1
=B\left[
\frac{(1+\lambda^2)(1+t^2+2\lambda t)}{8\lambda t}
-i\frac{(1+\lambda^2)(1-t^2)}{8t}
\right].}
\tag{38}
\]

Its imaginary part is strictly negative, so it cannot equal the scalar target \(\alpha_1=1\). The two values are approximately \(0.12025-0.02818i\) and \(0.33573-0.08355i\). Also

\[
\operatorname{Im}(f_1-1)
=-\frac{2\lambda(2-\lambda^2)}{(1-\lambda^2)^2}<0.
\tag{39}
\]

The one-mode density (6) is therefore not a saddle of the signed gauge integral: the imaginary first variation is a nonconstant first Fourier harmonic. Taking gauge modulus is an essential part of the obstruction.

The missing scalar phase cancellation and the completed scalar pole current can still change the exponential rate of the full conditional four-charge coefficient. No conclusion about that current, the original signed gauge integral, or the original local entropy is inferred from (8). A global obstruction to all coupled fugacity contours would still require the scalar coefficient or an equivalent four-charge localized current; a successful coupled gauge contour remains outside this result's scope.
