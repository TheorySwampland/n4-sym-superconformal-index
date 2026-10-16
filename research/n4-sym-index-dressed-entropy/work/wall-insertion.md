# Chiral-wall insertion duality

Date: 2026-10-17. This note extends the rank-one identity in [wall-duality.md](wall-duality.md) to every symmetric Laurent-polynomial insertion. The map is polynomial in the complementary-root coordinate and remains regular when Bethe roots collide. Fourier projection retains the trace constraint and gives an explicit substitution rule for all modes. A bounded magnetic contour then supplies a rank-uniform annular norm for the inserted functional.

The exact elliptic remainder also contains eigenvalue-linear terms. Those terms are outside the Laurent insertion algebra treated here. The periodic part can be addressed using the companion symbol estimate in [wall-symbol.md](wall-symbol.md) and a justified bounded electric trace contour; the latter is constructed in [wall-contour.md](wall-contour.md). No full-index lower bound follows from the insertion theorem alone.

## Integral convention

Put \(n=N-1\ge3\), \(K=n-1/2\), \(\Gamma_h(z)=\Gamma_h(z;i,i)\), and

\[
\begin{gathered}
S=\sum_{a=1}^3\mu_a,\qquad a_a=e^{-2\pi\mu_a},
\qquad z_j=e^{2\pi x_j},\qquad v=e^{2\pi y},\\
D_n(x)^2=\prod_{j<k}4\sinh^2\pi(x_j-x_k),\\
w_L(x)=e^{-\pi iKx^2-\pi iLx}\prod_{a=1}^3\Gamma_h(x+\mu_a),\\
M_L(y)=e^{\pi iKy^2-\pi i(3i-L)y}
\prod_{a=1}^3\Gamma_h(i-\mu_a-y).
\end{gathered}
\tag{1}
\]

For a symmetric Laurent polynomial \(F\), define

\[
Z_n[F](\boldsymbol\mu,L)=\frac1{n!}\int_{\mathcal C_e^n}
\prod_jw_L(x_j)D_n(x)^2F(z_1,\ldots,z_n)\,d^nx.
\tag{2}
\]

Initially take \(\mu_a\) near \(ir_a\), \(0<r_a<1\), \(\mathcal C_e=e^{-i\theta}\mathbb R\), and \(\mathcal C_m=e^{i\theta}\mathbb R\), with \(0<\theta<\pi/4\). These contours avoid all chiral poles and give Gaussian decay for every fixed Laurent insertion. The formulas then continue meromorphically with the corresponding contour prescription.

The generic-mass form of the checked scalar duality is

\[
Z_n[1]=\mathcal P_n(\boldsymbol\mu,L)
\int_{\mathcal C_m}M_L(y)\,dy,
\qquad
\mathcal P_n=\zeta^{n(n-1)}e^{\pi iA_n/2},
\quad \zeta=e^{\pi i/12},
\tag{3}
\]

where

\[
\begin{aligned}
A_n={}&-(n+1)\sum_a\mu_a^2+\frac12S^2+(2n-3)iS
-n^2+3n-\frac{11}{2}\\
&+\frac12L^2+L(S-3i).
\end{aligned}
\tag{4}
\]

This is the specialization and inversion of the corrected [Benini–Closset–Cremonesi, equation (5.18)](https://arxiv.org/pdf/1108.5373) described in [wall-duality.md](wall-duality.md). Equal masses reduce (4) to its equation (16). The generic phase and independent characteristic-polynomial mass-shift check are also recorded in [mass-shift-insertion.md](mass-shift-insertion.md).

## Complement algebra

Introduce

\[
R=e^{-\pi(L+S)},\qquad
P_0(z)=z^{N-3}\prod_{a=1}^3(z-a_a),\qquad
Q_R(z)=P_0(z)-(-1)^nR.
\tag{5}
\]

The degree-\(N\) polynomial \(Q_R\) is the one-body annihilator of [wall-duality.md, equation (27)](wall-duality.md). Its root product is \(R\). For generic parameters its \(N\) roots are distinct, and the electric rank-\(N-1\) quadrature occupies all roots except one. Write \(v\) for the missing root in this paragraph only.

Let \(e_j(a)\) be the elementary symmetric function of \(a_1,a_2,a_3\), with \(e_0(a)=1\) and \(e_j(a)=0\) for \(j>3\). Define

\[
b_j(v)=\sum_{\ell=0}^j(-v)^\ell e_{j-\ell}(a),
\qquad 1\le j\le n.
\tag{6}
\]

The generating polynomial of the complete root set is

\[
\prod_{Q_R(z)=0}(1+tz)
=\prod_{a=1}^3(1+ta_a)+Rt^N.
\tag{7}
\]

Consequently, on a subset omitting \(v\),

\[
e_j(z_1,\ldots,z_n)=b_j(v),\qquad
D:=\prod_{j=1}^nz_j=R/v.
\tag{8}
\]

In particular the characteristic polynomial has the representative

\[
\boxed{
\prod_{j=1}^{N-1}(t-z_j)
\longmapsto
\frac{P_0(t)-P_0(v)}{t-v}.
}
\tag{9}
\]

The quotient in (9) is a polynomial divided difference, including at \(t=v\). It has no pole there.

Every symmetric Laurent polynomial can be written as

\[
F=D^{-q}P(e_1,\ldots,e_n),\qquad q\ge0,
\tag{10}
\]

for a polynomial \(P\). Choose the representative

\[
\Phi_F(R,v)=\left(\frac vR\right)^q
P(b_1(v),\ldots,b_n(v)).
\tag{11}
\]

Different presentations of \(F\) can give representatives differing by a Laurent multiple of \(Q_R(v)\). This is expected: the natural map is into the quotient Laurent algebra modulo \(Q_R\), rather than an unrestricted algebra of functions of \(v\). The relation behind this ambiguity is

\[
vb_n(v)-R=(-1)^nQ_R(v).
\tag{12}
\]

The complementary-root structure agrees with [Kapustin–Willett, section 5.1](https://arxiv.org/pdf/1302.2164). Their quotient-ring statement is useful corroboration; the chiral sphere expectation identity below follows directly from (3), rather than from an assumed Wilson-loop expectation theorem.

## Exact inserted identity

For every integer \(m\), the determinant insertion shifts only the FI variable:

\[
Z_n[D^m](\boldsymbol\mu,L)
=Z_n[1](\boldsymbol\mu,L+2im).
\tag{13}
\]

The quantities \(R\) and \(Q_R\) are invariant under this shift. Directly from (4),

\[
\frac{\mathcal P_n(\boldsymbol\mu,L+2im)}
{\mathcal P_n(\boldsymbol\mu,L)}
=R^m e^{\pi i(3m-m^2)}=R^m,
\qquad
M_{L+2im}(y)=v^{-m}M_L(y).
\tag{14}
\]

The phase is one because \(3m-m^2\) is even. Thus (3) determines the complete Laurent moment functional of the missing-root coordinate \(R/D\):

\[
Z_n[(R/D)^m]
=\mathcal P_n\int_{\mathcal C_m}M_L(y)v^m\,dy,
\qquad m\in\mathbb Z.
\tag{15}
\]

The electric quadrature identifies \(F\) with \(\Phi_F(R,R/D)\). Applying (15) term by term proves

\[
\boxed{
Z_n[F](\boldsymbol\mu,L)
=\mathcal P_n(\boldsymbol\mu,L)
\int_{\mathcal C_m}M_L(y)\Phi_F(R,e^{2\pi y})\,dy.
}
\tag{16}
\]

No individual quadrature-weight estimate is used. FI shifts leave all chiral poles fixed, so no extra mass-shift residue enters this proof. By contrast, replacing (9) by a rational expression such as \(R/(v-a_a)\) can cross a pole; [mass-shift-insertion.md](mass-shift-insertion.md) computes that residue explicitly.

The magnetic shift also gives a direct check that (16) is independent of the representative:

\[
\frac{M_L(y-i)}{M_L(y)}
=\frac{(-1)^nP_0(v)}{R}
=1+\frac{(-1)^nQ_R(v)}{R}.
\tag{17}
\]

Translating \(\mathcal C_m\) downward by \(i\) crosses no pole and annihilates \(Q_R(v)\) times every Laurent insertion. Equations (11) and (16) contain no root-discriminant denominators. Their equality at multiple roots follows by meromorphic continuation from the distinct-root domain; it does not require assigning divergent weights to individual colliding roots.

## Trace projection

Assume \(n\ge4\). Define the normalized trace integral with the same Gaussian Abel or tilted-hyperplane prescription as [wall-duality.md, equation (19)](wall-duality.md):

\[
Z_n^{\mathrm{tr}}[F]
=\frac1{n!}\int d^nx\,
\delta\!\left(\sum_jx_j\right)
e^{-\pi iK\sum_jx_j^2}D_n(x)^2
\prod_{j,a}\Gamma_h(x_j+\mu_a)F(z) .
\tag{18}
\]

Fourier projection is \(Z_n^{\mathrm{tr}}[F]=\frac12\int dL\,Z_n[F]\). Use \(L=2e^{i\theta}u\), \(u\in\mathbb R\), together with the contours in (2). The joint magnetic Gaussian is absolutely integrable for \(n\ge4\), including every fixed Laurent monomial in \(R\) and \(v\).

Let \(a=y+(S-3i)/2\). For every integer \(m\), inserting \(R^m=e^{-\pi m(L+S)}\) into the FI Gaussian changes its value by

\[
e^{-\pi mS}
\frac{e^{-\pi i(a+im)^2}}{e^{-\pi ia^2}}
=v^m e^{\pi i(m^2-3m)}=v^m.
\tag{19}
\]

Therefore the exact projection rule is

\[
\boxed{\Phi_F(R,v)\longmapsto\phi_F(v):=\Phi_F(v,v).}
\tag{20}
\]

It applies to every integer power, including negative powers. Define

\[
\begin{aligned}
M_n^{\mathrm{tr}}(y)
&=e^{\pi i(n-\frac32)y^2-\pi iSy}
\prod_{a=1}^3\Gamma_h(i-\mu_a-y),\\
\mathcal C_n(\boldsymbol\mu)
&=\zeta^{n(n-1)}e^{i\pi/4}
\exp\left\{\pi i\left[
-\frac{n+1}{2}\sum_a\mu_a^2+niS
-\frac12(n^2-3n+1)\right]\right\}.
\end{aligned}
\tag{21}
\]

The trace insertion theorem is

\[
\boxed{
Z_n^{\mathrm{tr}}[F]
=\mathcal C_n(\boldsymbol\mu)
\int_{\mathcal C_m}M_n^{\mathrm{tr}}(y)
\phi_F(e^{2\pi y})\,dy.
}
\tag{22}
\]

For the induced measure on the trace hyperplane, multiply both sides by \(\sqrt n\). This scalar cancels in normalized insertion ratios.

The trace constraint is also visible algebraically. The choice \(D^m\mapsto(R/v)^m\) becomes one under (20). If another presentation maps \(D\) to \(b_n(v)\), the difference is annihilated because

\[
\frac{M_n^{\mathrm{tr}}(y-i)}{M_n^{\mathrm{tr}}(y)}
=b_n(v)=(-1)^n v^{n-3}\prod_a(v-a_a),
\tag{23}
\]

and the downward contour shift gives \(\int M_n^{\mathrm{tr}}(b_n-1)G=0\) for every Laurent polynomial \(G\). Thus (22) is independent of the chosen presentation of the trace insertion.

One must not interpret (20) as imposing a pointwise Bethe equation on the magnetic integration variable. After substituting \(R=v\), that variable need not be a root of \(Q_v\). Power-sum formulas then describe a formal difference between the complete root alphabet of \(Q_v\) and the single letter \(v\). The difference between representatives is removed by the integrated relation (23).

## Low-mode example

Newton's identities give representatives

\[
p_m\longmapsto\sum_a a_a^m-v^m\quad(1\le m<N),
\qquad
p_{-m}\longmapsto-v^{-m}\quad(1\le m<N-3).
\tag{24}
\]

These particular representatives are independent of \(R\), so the trace projection leaves them unchanged. For example,

\[
p_mp_{-m}\longmapsto
1-\left(\sum_a a_a^m\right)v^{-m},
\qquad 1\le m<N-3.
\tag{25}
\]

Products of arbitrarily many such low-mode expressions remain covered by (16) and (22); there is no restriction on total polynomial degree. Modes above these thresholds use the full polynomial \(Q_R\), and (20) still projects them exactly. The all-mode symbol bound is developed separately in [wall-symbol.md](wall-symbol.md).

## Bounded magnetic contour

Fix a compact mass domain

\[
0\le\operatorname{Re}\mu_a\le M,
\qquad 0<r_0\le\operatorname{Im}\mu_a\le r_1<1.
\tag{26}
\]

Choose \(a>0\), \(0<\theta<\pi/4\), and \(h=a\tan\theta\). Replace the magnetic line by \(\Gamma_a\), consisting of the central segment from \(-a-ih\) to \(a+ih\) and the vertical tails

\[
y=\pm a+it,\qquad \pm t\ge h.
\tag{27}
\]

Every pole \(y=i-\mu_a+im\), \(m\ge0\), is in the upper-left quadrant. The deformation from \(e^{i\theta}\mathbb R\) to \(\Gamma_a\) crosses none. For a Laurent polynomial the endpoint pieces vanish by Gaussian decay, so (22) holds on \(\Gamma_a\) as well.

There are constants \(C,B\), depending on (26), \(a\), and \(\theta\), but not on \(n\), such that

\[
|M_n^{\mathrm{tr}}(\pm a+it)|
\le C\exp\left[-\left(2\pi(n-\tfrac32)a-B\right)|t|\right].
\tag{28}
\]

To see this, use \(\Gamma_h(z+i)=-2i\sinh(\pi z)\Gamma_h(z)\). On the positive tail the gamma arguments have real parts at most \(-a\); the inverse recurrence therefore has denominators bounded away from zero. On the negative tail one uses the forward recurrence, which needs only an upper bound on \(2\sinh(\pi z)\). A bounded base strip with imaginary part in \([1,2]\) avoids poles there, and zeros do not spoil an upper bound. The three gamma factors and the linear exponential together cost at most \(Ce^{B|t|}\). The quadratic exponential supplies the displayed decay. The same recurrence and sector asymptotic control the endpoint pieces in the contour deformation.

On the central segment the remaining factors are uniformly bounded and the Gaussian has modulus \(e^{-\pi(n-3/2)\sin(2\theta)u^2}\), for \(y=e^{i\theta}u\). Hence, for all sufficiently large \(n\),

\[
\boxed{\int_{\Gamma_a}|M_n^{\mathrm{tr}}(y)|\,|dy|
\le Cn^{-1/2}.}
\tag{29}
\]

The vertical tails contribute only \(O(e^{-cn}/n)\). Gaussian expansion at zero also gives

\[
\int_{\Gamma_a}M_n^{\mathrm{tr}}(y)\,dy
=\frac{e^{i\pi/4}}{\sqrt{n-\frac32}}
\prod_a\Gamma_h(i-\mu_a)\,[1+O(n^{-1})].
\tag{30}
\]

The leading product is uniformly nonzero on (26). Let

\[
\mathbb A_a=\{v:e^{-2\pi a}\le|v|\le e^{2\pi a}\}.
\tag{31}
\]

Combining (29) and (30), the normalized magnetic functional satisfies

\[
\boxed{
\left|
\frac{\int_{\Gamma_a}M_n^{\mathrm{tr}}(y)f(e^{2\pi y})\,dy}
{\int_{\Gamma_a}M_n^{\mathrm{tr}}(y)\,dy}
\right|
\le C\|f\|_{\mathbb A_a},
}
\tag{32}
\]

uniformly for large \(n\). Initially (32) applies to Laurent polynomials. Uniform Laurent approximation extends it to functions holomorphic on a neighborhood of the closed annulus. For such functions, Cauchy bounds near \(v=1\) sharpen the statement to

\[
\frac{\int M_n^{\mathrm{tr}}(y)f(e^{2\pi y})\,dy}
{\int M_n^{\mathrm{tr}}(y)\,dy}
=f(1)+O(n^{-1})\|f\|_{\mathbb A_a}.
\tag{33}
\]

In particular, if an insertion has a magnetic representative with \(\|\phi_F-1\|_{\mathbb A_a}\le\varepsilon\), then its normalized trace expectation differs from one by at most \(C\varepsilon\). This estimate does not pass through separate root weights and is unaffected by root collisions.

An annulus-holomorphic function need not be defined on the original magnetic ray, whose real part is unbounded. The argument first deforms polynomial integrals and then completes the bounded-contour functional. To identify that completion with an electric analytic insertion, one also needs a pole-safe electric trace contour with bounded real parts and a fixed-rank integrable majorant. Choose Laurent approximants converging uniformly on that electric contour and whose magnetic representatives converge uniformly on \(\mathbb A_a\). Dominated convergence then proves equality at each rank; no uniform bound on the electric total variation is needed. [wall-contour.md](wall-contour.md) supplies the electric contour in its stated mass domain, while [wall-symbol.md](wall-symbol.md) supplies the magnetic convergence for the periodic insertion considered there.

## Explicit grouped weight

There is a complementary direct derivation of the finite weights. Put

\[
H(x)=\frac{w_L(x+i)}{w_L(x)}
=C_NP_0(z),\qquad C_N=(-1)^n/R.
\tag{34}
\]

For \(g(x)=w_L(x)/(1-H(x))\), periodicity of \(H\) gives \(g(x)-g(x+i)=w_L(x)\). Integrate around the strip between \(\mathcal C_e\) and \(\mathcal C_e+i\). It contains no gamma pole. For generic parameters each root of \(Q_R\) has exactly one logarithmic representative \(x_j\) in this strip, and none lies on its boundary. End pieces vanish; the denominator helps at positive real infinity and tends to one at negative real infinity. The exact one-body weight is therefore

\[
\boxed{W_j=-\frac{i\,w_L(x_j)}{C_Nz_jQ_R'(z_j)},
\qquad z_j=e^{2\pi x_j}.}
\tag{35}
\]

At a root \(H=1\), \(w_L(x_j+i)=w_L(x_j)\), so (35) is independent of the logarithmic representative. A cluster of colliding roots is represented by the residue of the whole cluster contour; no separate diverging weights need be assigned.

The magnetic downward strip gives the corresponding weights \(iM_L(x_j)/(C_Nz_jQ_R'(z_j))\). Reflection and the gamma shift give

\[
w_L(x)M_L(x)
=-i e^{-\pi S}\frac{z^3}{\prod_a(z-a_a)},
\tag{36}
\]

so at a root,

\[
-\frac{i\,w_L(x_j)}{C_Nz_j}
=-e^{-\pi S}\frac{z_j^{N-1}}{M_L(x_j)}.
\tag{37}
\]

Substituting (37) into the electric subset formula cancels its occupied Vandermonde against the product of \(Q_R'\). The remaining one-hole coefficient is a common scalar times the magnetic residue weight. Equation (3) fixes that scalar. This explains directly why a grouped magnetic integral controls the complete insertion even where the individual weights (35) diverge. The FI-shift proof of (16) avoids having to evaluate that common root product.

## Scope of the result

The following statements are exact for the specified hyperbolic contour: the Laurent insertion identity (16), the all-mode trace rule (20), and the trace integral (22). Equations (29)–(33) give a uniform norm on the magnetic completion. The root collision at real FI found in [wall-duality.md](wall-duality.md) introduces no singularity into these formulas.

Application to an elliptic wall contribution still requires its exact contour identification, its external scalar normalization, and control of the nonperiodic eigenvalue-linear part of the modular defect. The present result removes the previous insertion and individual-weight obstruction for the periodic Laurent algebra; it does not discard that remaining defect.
