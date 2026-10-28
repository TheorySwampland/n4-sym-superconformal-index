# Complete outside-center current

Date: 2026-10-28. Twelfth analytic batch. Status: the **entire** first-mode outside-center current is exponentially small on an open strict physical patch that includes points with \(\operatorname{Re}f_1>1\). The complete tail-filtered gauge amplitude is consequently evaluated there. Every physical source mode and the original SU subtraction remain; the separate higher-filter complement \(1-T_N\) is retained. This is not an original four-charge coefficient theorem or a bound on a complete external phase torus. The new derivation awaits independent review.

The unit entry and eleventh continuation were reread. The [moderate-filter disk theorem](moderate-filter-amplitude.md) supplies the already-completed small-center amplitude. The new argument below completes every larger center, using one phase-gradient graph for the entire gauge cycle on each bounded center annulus and an integrated bound for the entire far-center region. The Markdown style skill is applied. No parameter scan, independent review, or filter identification is used.

## Exact strict physical reference

Write \(X=(x,u,v,p)\), always with \(q=xuv/p\), and retain

\[
f_m(X)=1-\frac{(1-x^m)(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad
\Gamma(X)=\sum_{m\ge1}\frac{f_m(X)}m.
\tag{1}
\]

The following reference lies strictly inside the original physical chamber:

\[
\boxed{
x_* =\frac{52673-43628i}{108001},\quad
u_*=v_*=-\frac{1+4i}{15},\quad
p_* =\frac{47+52i}{255},\quad
q_* =\frac{7167+14960i}{95295}.}
\tag{2}
\]

Direct exact algebra gives

\[
q_*=x_*u_*v_*/p_*,\qquad
|x_*|^2=\frac{43313}{108001}<1,
\]
\[
|u_*|^2=|v_*|^2=|p_*|^2=\frac{17}{225}<1,
\qquad |q_*|^2=\frac{43313}{1429425}<1,
\qquad \boxed{f_1(X_*)=1-i.}
\tag{3}
\]

One way to obtain (2) is to hold \(u,v,p\) at their displayed values, put \(h=(1-u)^2/(1-p)\), \(k=u^2/p\), and solve \(h(1-x)/(1-kx)=i\). This is an exact point, not a boundary limit.

Choose an initial compact holomorphic neighborhood \(\mathcal K_0\) of \(X_*\) in the strict chamber. There are \(C<\infty\) and \(r_f<1\) with \(|f_m(X)|\le Cr_f^m\) uniformly there. Fix

\[
a_1=2,\qquad a_m=\Lambda\mathfrak q^m\quad(m\ge2),
\qquad r_f<\mathfrak q<1,
\tag{4}
\]

and choose a sufficiently large fixed \(\Lambda\) so that \(|f_m|\le a_m/2\) for every \(m\ge2\) on \(\mathcal K_0\). All constants, centers, and filters in this note are independent of rank and of the external fugacity.

## Current and completed amplitude

Put \(n=N^2\), \(p_m(U)=\operatorname{Tr}U^m\), and

\[
F_N(X,U)=\exp\left[\sum_{m\ge1}\frac{f_m(X)}m(p_mp_{-m}-1)\right],
\qquad
T_N(U)=\exp\left[-\sum_{m\ge2}\frac{a_m}{m}p_mp_{-m}\right].
\tag{5}
\]

The first-mode center filter and normalized disk are exactly

\[
\Phi_{N,z}(U)=T_N(U)\int_0^{2\pi}
\exp[-2(p_1-Nze^{i\psi})(p_{-1}-N\overline z e^{-i\psi})]
\frac{d\psi}{2\pi},
\]
\[
\Theta_N^R(U)=\frac{2n}{\pi}\int_{|z|\le R}\Phi_{N,z}(U)\,d^2z.
\tag{6}
\]

Their full-plane Gaussian identity is exact:

\[
\frac{2n}{\pi}\int_{\mathbb C}\Phi_{N,z}(U)\,d^2z=T_N(U),
\qquad 0\le\Theta_N^R\le T_N\le1
\quad(U\text{ unitary}).
\tag{7}
\]

Define \(I_N^A(X)=\int_{SU(N)}F_N(X,U)A(U)\,dU\). There are a fixed \(R>0\), an open holomorphic neighborhood \(\mathcal K\) of \(X_*\), and constants \(c,d>0\) such that, uniformly on a slightly smaller compact patch,

\[
\boxed{|I_N^{\,T-\Theta^R}(X)|\le C e^{-dN^2}.}
\tag{8}
\]

Consequently the **complete** tail-filtered amplitude is

\[
\boxed{
I_N^T(X)=\mathcal C_a(X)\{1+O(e^{-cN})\},\qquad
\mathcal C_a(X)=\frac{e^{-\Gamma(X)}}{1-f_1(X)}
\prod_{m\ge2}(1+a_m-f_m(X))^{-1}\ne0.}
\tag{9}
\]

In particular its signed quadratic pressure is zero through all integer ranks. The neighborhood \(\mathcal K\) contains a nonempty open subset with \(\operatorname{Re}f_1>1\); thus (8) is not confined to the absolute first-mode condition \(\operatorname{Re}f_1<1\).

The complete original decomposition remains

\[
\boxed{
I_N=I_N^{\Theta^R}+I_N^{\,T-\Theta^R}+I_N^{\,1-T}.
}
\tag{10}
\]

All three multipliers in (10) are independent of \(X\), so the identity holds coefficientwise before any modulus or charge-window limit. Estimate (8) applies only on the stated external patch. The current \(I_N^{1-T}\), the other external phases, and the full original coefficient period are not estimated by (8)–(9). In particular \(T_N\) is not the all-mode zero-center filter or the finite neutral-insertion band used in [the reconstruction theorem](filter-strength-reconstruction.md).

## Signed energy on the entire bounded center annulus

For a fixed center, common-rotation averaging in (6) converts its SU integral to the normalized U integral

\[
I_N^{\Phi_z}(X)=\int_{U(N)}F_N(X,U)T_N(U)
e^{-2(p_1-Nz)(p_{-1}-N\overline z)}\,dU.
\tag{11}
\]

This identity does not identify an unaveraged SU conditional integral with a U integral. Fix \(0<R<B<\infty\). For now take \(X=X_*\) and every center in the **complete** annulus \(R\le|z|\le B\).

For a probability measure \(\mu\) with moments \(s_m=\int e^{im\theta}\,d\mu\), its real source-plus-Haar energy in (11) is formally

\[
-2|s_1-z|^2-
\sum_{m\ge2}\frac{1+a_m-\operatorname{Re}f_m(X_*)}{m}|s_m|^2\le0.
\tag{12}
\]

Its zero-energy measure, when admissible, has density \(1+2\operatorname{Re}(ze^{-i\theta})\), and exists exactly for \(|z|\le1/2\). The proof does not assume a positive density margin or discard the edge \(|z|=1/2\). Instead it uses the following finite-rank estimate on every gauge configuration.

Let \(r_N=e^{-1/N}\) and \(s_m=p_m/N\). The Weyl Vandermonde satisfies

\[
|\Delta(U)|^2\le A_N
\exp\left[-n\sum_{m\ge1}\frac{r_N^m}{m}|s_m|^2\right],
\qquad \log A_N=O(N\log(N+1)).
\tag{13}
\]

Completing the first-mode real square, define

\[
\widetilde z_N=\frac{2z}{1+r_N},\qquad
c_{m,N}=a_m-\operatorname{Re}f_m(X_*)+r_N^m>0\quad(m\ge2),
\]
\[
\boxed{
D_N=(1+r_N)|s_1-\widetilde z_N|^2
+\sum_{m\ge2}\frac{c_{m,N}}m|s_m|^2.}
\tag{14}
\]

The logarithm of the full real modulus of the Weyl integrand in (11) is at most

\[
-nD_N+O_B(N\log(N+1)).
\tag{15}
\]

Indeed the remaining first-mode constant is
\(2|z|^2(1-r_N)/(1+r_N)=O_B(N^{-1})\) in units of \(n\). The original singlet term \(-\Gamma\) contributes only \(O(1)\). The infinite smoothed Haar sum in (14) is retained; no divergent unsmoothed empirical-measure energy is substituted into (15).

## Uniform imaginary force at every near-maximal configuration

For an empirical measure \(\mu_N=N^{-1}\sum_i\delta_{\theta_i}\), put

\[
u_\mu(\theta)=-2\sum_{m\ge1}\operatorname{Im}f_m(X_*)
\operatorname{Im}(\overline{s_m}e^{im\theta}),
\qquad Q_N=\frac1N\sum_i u_{\mu_N}(\theta_i)^2.
\tag{16}
\]

The series and all needed derivatives converge uniformly on a fixed strip. On the unitary cycle the filter and its center terms are real, so

\[
u_{\mu_N}(\theta_i)
=\frac1N\partial_{\theta_i}\operatorname{Im}\log F_N(X_*,U).
\tag{17}
\]

Since \(\operatorname{Im}f_1(X_*)=-1\), the force at the zero-energy moment sequence is \(v_z(\theta)=2\operatorname{Im}(\overline z e^{i\theta})\). There is a fixed \(C_B\) such that

\[
\boxed{\big|Q_N-2|z|^2\big|
\le C_B\sqrt{D_N}+\frac{C_B}{N}.}
\tag{18}
\]

Here is a direct estimate. First, \(|s_1-z|\le\sqrt{D_N}+B/N\). For the remaining force modes, Cauchy–Schwarz gives

\[
\sum_{m\ge2}|\operatorname{Im}f_m|\,|s_m|
\le\sqrt{D_N}
\left(\sum_{m\ge2}\frac{m|f_m|^2}{c_{m,N}}\right)^{1/2}
\le C\sqrt{D_N}.
\tag{19}
\]

The last constant is uniform for large \(N\), because \(c_{m,N}\ge r_N^m\) and the physical modes decay geometrically. Thus \(\|u_{\mu_N}-v_z\|_\infty\le C\sqrt{D_N}+O_B(N^{-1})\). Both forces are uniformly bounded, while

\[
\int v_z^2\,d\mu_N
=2|z|^2-2\operatorname{Re}(\overline z^{\,2}s_2),
\qquad |s_2|\le\sqrt{2D_N/c_{2,N}}.
\tag{20}
\]

Equations (19)–(20) prove (18). Therefore some fixed \(\epsilon>0\) and \(N_0\) obey

\[
\boxed{D_N\le\epsilon\quad\Longrightarrow\quad Q_N\ge R^2}
\qquad(N\ge N_0,\ R\le|z|\le B).
\tag{21}
\]

This statement covers every actual near-maximal gauge configuration, including a possible closing real-density gap. No local density packet has been selected.

## One complete gauge graph

Use the real vector field \(u_i=u_{\mu_N}(\theta_i)\) at the reference point and deform the full eigenangle torus by

\[
\theta_i\longmapsto\theta_i+i t u_i.
\tag{22}
\]

The vector field is held fixed during this straight homotopy. The complete source, all filter modes, and the center terms are holomorphic on a uniform strip: choose \(\tau>0\) with \(\max(r_f,\mathfrak q)e^{2\tau}<1\), then take \(t\sup|u_i|<\tau\). Consequently the homotopy crosses no source pole. The holomorphic Haar Vandermonde has only zeros there.

The first variation of the full real source-plus-filter action is exactly

\[
-N\sum_i u_i^2=-nQ_N.
\tag{23}
\]

Its Taylor remainder is at most \(C_Bnt^2\). This follows directly from the uniformly convergent source derivative sums and \(|z|\le B\). The Haar cost also has this form. For a fixed empirical measure, \(u_\mu\) has a uniform Lipschitz bound, so
\(|u_i-u_j|\le L\operatorname{dist}_{\mathbb T}(\theta_i,\theta_j)\). The exact pair-modulus ratio under (22) is

\[
1+\frac{\sinh^2(t(u_i-u_j)/2)}{\sin^2((\theta_i-\theta_j)/2)},
\tag{24}
\]

and its logarithm is \(O(t^2)\) uniformly, including by continuity at coincident eigenvalues. A coincident pair has equal force values and remains coincident.

There is no extensive Jacobian penalty. By (17), the real derivative matrix \(Du\) is symmetric. Its operator norm is bounded independently of \(N\), since it is the Hessian of the analytic double-trace phase divided by \(N\). Hence

\[
|\det(I+i tDu)|\le e^{C Nt^2}.
\tag{25}
\]

Combining (15) and (23)–(25), the complete pulled-back Weyl integrand has logarithmic modulus at most

\[
n\{-D_N-tQ_N+C_2t^2\}+O_B(N\log(N+1)).
\tag{26}
\]

Choose a fixed positive \(t\) small enough for the strip condition and for

\[
C_2t\le R^2/4,\qquad C_2t^2\le\epsilon/4.
\tag{27}
\]

On \(D_N\le\epsilon\), (21) makes the braces in (26) at most \(-3tR^2/4\). On its entire complement, \(Q_N\ge0\) makes them at most \(-3\epsilon/4\). It follows that

\[
\boxed{
\sup_{R\le|z|\le B}|I_N^{\Phi_z}(X_*)|
\le\exp[-d_0n+C_BN\log(N+1)],\qquad d_0>0.}
\tag{28}
\]

Both regions are used only to estimate the pullback of one complete homologous cycle. The graph does not deform the boundary of a selected gauge region.

The same graph gives an open external patch. On it the difference between the complete source at \(X\) and at \(X_*\), including the singlet term, is bounded by \(C\|X-X_*\|n\). Shrinking a holomorphic neighborhood once absorbs this perturbation into \(d_0\). Thus for some fixed \(d_1>0\),

\[
\sup_{X\in\mathcal K,\ R\le|z|\le B}|I_N^{\Phi_z}(X)|
\le C e^{-d_1n}.
\tag{29}
\]

The original relation \(q=xuv/p\) remains imposed in this perturbation. Moreover
\(\partial_x f_1=h(1-k)/(1-kx)^2\ne0\) at (2), so this neighborhood genuinely crosses the hypersurface \(\operatorname{Re}f_1=1\).

## Entire far-center region

Let \(C_F=\sum_m\sup_{X\in\mathcal K_0}|f_m(X)|/m<\infty\). On the original unitary cycle, \(|p_1|\le N\), \(T_N\le1\), and \(|F_N|\le e^{C_Fn}\). Consequently

\[
|I_N^{\Phi_z}(X)|\le
\exp[n\{C_F-2(|z|-1)^2\}].
\tag{30}
\]

Choose the fixed \(B\ge2\) initially large enough that \(2(B-1)^2-C_F\ge1\). The full normalized exterior integral obeys

\[
\begin{aligned}
\frac{2n}{\pi}\int_{|z|>B}|I_N^{\Phi_z}(X)|\,d^2z
&\le4n e^{C_Fn}\int_B^\infty r e^{-2n(r-1)^2}\,dr\\
&\le2e^{-n}.
\end{aligned}
\tag{31}
\]

No center beyond this boundary is omitted. Integrating (29) over the entire remaining annulus, with its normalization \(2n/\pi\), adds only a polynomial factor. Equations (7), (29), and (31) prove (8).

## Small disk and complete tail amplitude

At the strict reference,

\[
b_1=2-f_1=1+i,\quad D_1=1+b_1=2+i,\quad
\operatorname{Re}(1/b_1)=\frac12.
\tag{32}
\]

The two first-mode covariance constants required by the completed conditional theorem are

\[
\frac{1+\{\operatorname{Re}(1/b_1)\}^{-1}}{|D_1|^2}
=\frac35<3,
\qquad
\frac1{|D_1|\operatorname{Re}(1/b_1)}=\frac2{\sqrt5}<9.
\tag{33}
\]

Together with (4), these are strict versions of the hypotheses in the [moderate-filter theorem](moderate-filter-amplitude.md). Its complete small-center argument therefore applies on a neighborhood of (2), giving, for some \(r_0>0\),

\[
I_N^{\Phi_z}(X)=G_a(X)e^{nK_1(X)|z|^2}
\{1+O(e^{-cN})\},\quad |z|\le r_0,
\]
\[
G_a=e^{-\Gamma}\prod_{m\ge1}(1+a_m-f_m)^{-1},
\qquad K_1=\frac4{3-f_1}-2,
\qquad K_1(X_*)=\frac{-2-4i}{5}.
\tag{34}
\]

Fix any sufficiently small \(0<R\le r_0\) before constructing (21)–(29), and shrink the patch so that \(\operatorname{Re}K_1\le-1/3\). Integrating the entire disk gives

\[
I_N^{\Theta^R}(X)
=\frac{2G_a(X)}{K_1(X)}\{e^{nK_1(X)R^2}-1\}
+O(e^{-cN})
=\mathcal C_a(X)\{1+O(e^{-c'N})\}.
\tag{35}
\]

The product in (9) converges normally, and its factors and \(1-f_1\) stay nonzero on the chosen patch. Adding the **entire** outside-center estimate (8) to (35) proves (9). The sole remaining gauge-filter current in (10) is \(I_N^{1-T}\); its signed amplitude and the original four-charge assembly require separate control.
