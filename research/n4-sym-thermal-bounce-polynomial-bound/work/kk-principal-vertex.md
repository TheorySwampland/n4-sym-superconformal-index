# Principal eight-derivative vertex of the cubic KK scalar

## Result

The actual dimension-three metric–five-form KK mode has a nonzero, explicitly computed four-external-derivative contribution from the protected eight-derivative invariant. The five-form accounts for $2016$ of the total angular coefficient $5760$ and cannot be omitted.

Set the AdS and sphere radii to one. In a Lorentzian orthonormal frame, label external directions by $0,1,2,3,4$, with $0$ time, $1$ radial, and $2,3,4$ boundary spatial. The thermal Weyl scale is $X=(z/z_h)^4$. Let $p_\mu$ be a formal external covector satisfying the leading principal scalar equation $p^2=0$, and put

\[
Q=p_2^2+p_3^2+p_4^2.
\]

For the geometric KK amplitude $q$ and a real degree-three harmonic normalized by $\int_{S^5}Y^2=1$, the result is

\[
\boxed{
\int_{S^5}[\varepsilon^2]\mathcal W
\big|_{\partial^4,\,p^2=0}
=5760\,X^2Q^2q^2.
}
\tag{1}
\]

Here $[\varepsilon^2]$ denotes the quadratic Taylor coefficient, not the second derivative. The Hessian is twice (1). The computation uses the metric and five-form lift of the same $[0,3,0]$ field, including the metric-dependent diffeomorphism of the four-form potential. It does not replace it by a minimally coupled ten-dimensional scalar.

Using the canonical five-dimensional field, the Euclidean action correction has the principal class

\[
\boxed{
\delta I_{[8],\rm pr}^{(2)}
\sim-24\gamma_{[8]}\int\sqrt{g_5}\,
X^2Q^2\varphi_{\rm can}^2,
\qquad
\delta K_{[8],\rm pr}\sim-48\gamma_{[8]}X^2Q^2.
}
\tag{2}
\]

The equivalence sign means equality of the homogeneous degree-four symbol on the leading null cone, modulo terms proportional to $p^2$ and lower external derivatives. This is a computable part of the physical quadratic correction, not its full radial or time-dependent kernel. In particular, it vanishes on a purely radial null ray but is nonzero at generic spatial momentum. The local boundary two-point function integrates those spatial momenta, so the radial cancellation does not eliminate the correction relevant to problem 117.

The calculation is reproduced by [kk-principal-vertex.py](kk-principal-vertex.py). Its exterior-algebra contractions use exact Gaussian integers after constructing the Clifford matrices; the pure-curvature part is also checked directly against the specified Weyl contraction. The new result remains subject to separate review.

## Compact gauge for the actual mode

The geometric $k=3$ lift in [kk-scalar-lift.md](kk-scalar-lift.md), in the convention where the standard IIB background five-form has magnitude four, is

\[
\begin{aligned}
h_{\mu\nu}&=Y(\nabla_\mu\nabla_\nu q-3g_{\mu\nu}q),
&h_{ab}&=6qYg_{ab},&h_{\mu a}&=0,\\
a_4^{\rm std}&=4(Y\,*_5dq-q\,*_SdY).
\end{aligned}
\tag{3}
\]

The indices $a,b=5,\ldots,9$ are spherical, $\Delta_SY=-21Y$, and $(\Box_5+3)q=0$. The external Hessian in (3) can be removed by the ten-dimensional infinitesimal diffeomorphism

\[
\xi_\mu=-\frac12Y\nabla_\mu q,
\qquad \xi_a=\frac12q\nabla_aY.
\tag{4}
\]

The two mixed metric variations cancel. Modulo a four-form gauge transformation, the potential shifts by $\iota_\xi F_5^{(0)}$. Thus the resulting compact representative is

\[
\boxed{
h_{\mu\nu}=-3qYg_{\mu\nu},\qquad
h_{\mu a}=0,\qquad
h_{ab}=qH_{ab},\qquad
a_4^{\rm std}=2(Y\,*_5dq-q\,*_SdY),
}
\tag{5}
\]

where

\[
H_{ab}=6Yg_{ab}+\nabla_a\nabla_bY,
\qquad \operatorname{tr}H=9Y,
\qquad v_a=\nabla_aY.
\tag{6}
\]

In this gauge the metric contains no external derivative of $q$. It makes the external derivative counting of the eight-derivative Hessian transparent.

At principal order, insert $\partial_\mu\partial_\nu q=p_\mu p_\nu q$. The linear Riemann tensor is

\[
R^{(1)}_{ABCD}=\frac12
\left(h_{AD,BC}+h_{BC,AD}-h_{AC,BD}-h_{BD,AC}\right).
\tag{7}
\]

Its Ricci contraction vanishes when $p^2=0$, using $\operatorname{tr}H=9Y$. In particular, the traceless external Hessian coefficient is $[-3(-3Y)-\operatorname{tr}H]/2=0$. Thus $C^{(1)}=R^{(1)}$ at the null principal order.

The five-form pieces containing one external derivative are

\[
\begin{aligned}
F^{(1)}_{\mu\nu\rho\sigma a}
&=2v_a\epsilon_{\mu\nu\rho\sigma\lambda}p^\lambda q,\\
F^{(1)}_{\mu abcd}
&=-2p_\mu\epsilon_{abcde}v^eq.
\end{aligned}
\tag{8}
\]

The five-external-index component is proportional to $\Box q$ and has no leading null principal contribution. Equations (8) are self-dual at this order. Their next external derivative is retained in the supercurvature; the background condition $\mathcal T^{(0)}=0$ does not remove it. Variations of $F_5^2$, the connection multiplying $F_5^{(0)}$, and the Clifford/frame factors have fewer external derivatives in the compact gauge and do not contribute to the degree-four part calculated here.

## Finite superspace contraction

The metric/five-form supercurvature form of [Paulos, arXiv:0804.0763v2, equations (9)–(11)](https://arxiv.org/html/0804.0763v2#S2.SS1) is

\[
\mathscr Q(\vartheta)
=(\vartheta\Gamma^{MNP}\vartheta)
(\vartheta\Gamma^{QRS}\vartheta)
\left[\frac18g_{PS}R_{MNQR}
+\frac{i}{48}\nabla_MF_{NPQRS}
+\frac1{384}F_{MNPTU}F_{QRS}{}^{TU}\right].
\tag{9}
\]

The invariant is proportional to the top component of $\mathscr Q^4+\mathrm{c.c.}$. The Grassmann contraction performs the requisite irreducible projection; a separate assumption that the unprojected $\nabla F$ tensor equals $\mathcal T$ is not needed.

For the present degree-four symbol, write $\mathscr Q=\mathscr Q_0+\varepsilon\mathscr Q_1+\cdots$, with

\[
\mathscr Q_1=\mathscr Q_{C^{(1)}}+
\mathscr Q_{i\partial F^{(1)}}.
\]

Its quadratic coefficient is the top component of $6\mathscr Q_0^2\mathscr Q_1^2+\mathrm{c.c.}$, calibrated so that the background is $\mathcal W_0=180X^4$. Terms with a nonlinear metric curvature variation, the determinant variation, or the corrected background have fewer external derivatives in this representative. They remain necessary for the full quadratic action.

For reproducibility the script uses ten-dimensional Clifford matrices with $\eta=(-,+,\ldots,+)$ and sixteen positive-chirality Grassmann variables. Each bilinear is a degree-two polynomial; each monomial is represented by a sixteen-bit mask. Multiplication counts permutation parity and removes intersecting masks. The intermediate polynomial $4\mathscr Q_0$ has 36 nonzero coefficients and its square has 140. Its fourth-power top coefficient is $11741366845440$ at $X=1$ in the chosen Grassmann orientation.

The thermal background curvature entries are

\[
C_{0101}=-3X,\quad
C_{0i0i}=X,\quad C_{1i1i}=-X,\quad
C_{ijij}=X\quad(i,j=2,3,4;\ i<j),
\tag{10}
\]

with their Riemann symmetries. All other independent components vanish. The calibration is checked with the direct invariant

\[
\mathcal W_C=
C^{hmnk}C_{pmnq}C_h{}^{rsp}C^q{}_{rsk}
+\frac12C^{hkmn}C_{pqmn}C_h{}^{rsp}C^q{}_{rsk},
\tag{11}
\]

in [Gubser, Klebanov and Tseytlin, hep-th/9805156v4, equations (17)–(20)](https://arxiv.org/html/hep-th/9805156v4). The direct contraction gives $180$ on (10) and $1296$ for the first curvature test below, agreeing with the superform normalization.

## Coefficient reduction

The background has algebraic $SO(1,1)\times SO(3)$ invariance in the time/radial and boundary-spatial planes. A homogeneous degree-four scalar on the external null cone can therefore depend only on $Q^2$. Internal rotational invariance reduces the metric part to $Y^2$ and $\|H\|^2$, because $\operatorname{tr}H=9Y$; the five-form part depends on $\|v\|^2$. There is no internal scalar bilinear involving one symmetric $H$ and one vector $v$, so the mixed principal contribution vanishes.

The exact basis contractions for $p=(1,0,1,0,0)$, $X=1$, are

| Internal datum | Curvature contribution | Five-form contribution |
| --- | ---: | ---: |
| $Y=1$, $H=\operatorname{diag}(9,0,0,0,0)$, $v=0$ | $1296$ | $0$ |
| $Y=0$, $H=\operatorname{diag}(1,-1,0,0,0)$, $v=0$ | $24$ | $0$ |
| $Y=0$, $H=0$, $v=(1,0,0,0,0)$ | $0$ | $96$ |

They fix the complete invariant result

\[
\boxed{
[\varepsilon^2]\mathcal W\big|_{\partial^4,\,p^2=0}
=X^2Q^2q^2
\left(12\|H\|^2+324Y^2+96\|v\|^2\right).
}
\tag{12}
\]

A mixed null direction $p=(5,3,4,0,0)$ is also evaluated with $Y=5$, $H=\operatorname{diag}(3,6,9,12,15)$ and $v=(3,0,4,0,0)$. The exact curvature and five-form results are $3594240$ and $614400$, respectively, matching the factor $Q^2=256$ in (12). The script separately checks an off-diagonal traceless $H$, a rotated gradient, the null Ricci condition, and linear five-form self-duality. These are finite checks of the stated invariant basis, not a sampling argument for an unrestricted tensor kernel.

On the unit sphere, integration by parts and the Bochner identity give

\[
\int|\nabla Y|^2=21,\qquad
\int|\nabla\nabla Y|^2=21(21-4)=357.
\]

Consequently

\[
\int\|H\|^2=180-252+357=285,
\]

and the two contributions to (1) are

\[
12(285)+324=3744,\qquad
96(21)=2016,
\qquad3744+2016=5760.
\tag{13}
\]

## Field normalization and limitation

With orthonormal spherical harmonics, the two-derivative action of the geometric $q$ field is

\[
I_0^{(2)}=\frac{240P}{2}\int\sqrt{g_5}
\left[(\nabla q)^2-3q^2\right],
\qquad P=\frac{N^2}{8\pi^5}.
\tag{14}
\]

This is the $k=3$ specialization of [Arutyunov and Frolov, hep-th/9907085v2, equation (3.20)](https://arxiv.org/html/hep-th/9907085v2#S3). The protected invariant enters the Euclidean action as $-P\gamma_{[8]}\mathcal W$. Taking $\varphi_{\rm can}=\sqrt{240P}\,q$ gives (2). The boundary-source field for the unit vacuum two-point function instead has action coefficient $\kappa_{\rm unit}=\pi^2/4$; its quadratic principal density is $-24\kappa_{\rm unit}\gamma_{[8]}X^2Q^2\varphi^2$.

The covector in this computation is the local orthonormal **five-dimensional external principal covector**. The actual field still has mass squared $-3$; that mass enters at lower derivative order, so its characteristic principal cone is $p^2=0$. No different ten-dimensional massless probe has been substituted. The finite symbol does not justify replacing the complete corrected differential operator by $Q^2$ away from that cone. Terms proportional to $p^2$ can be removed by equation-based field redefinitions, but their induced lower-derivative and boundary terms must be tracked in a full computation. The two-derivative background shift, the remaining direct Hessian terms, and the normalization/contact terms are not computed by (12).

At $Q=0$ the displayed degree-four correction vanishes. This is compatible with a nonzero lower-derivative correction at zero spatial momentum, and with a nonzero full local correction after integration over momentum. The coefficient does not establish a smoothing width or a controlled frequency cutoff. No rank-uniform continuation estimate or finite endpoint correction to the exact SYM correlator follows from this single effective-order symbol.

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/kk-principal-vertex.py` to reproduce the exact contractions and normalization checks.
