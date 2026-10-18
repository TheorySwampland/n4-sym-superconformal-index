# Whole-Schur quotient and commutator source

The complete near-row character trace admits a finite reduction to the scalar trace and one whole-operator commutator source. The character tail becomes a single symmetric polynomial of degree at most its size, with explicit rational coefficients depending only on the degree fugacity. The reduction keeps the entire $\mathsf R_\xi$ before any spectral estimate; its ordinary Macdonald expansion consequently retains the differences $R_\lambda-R_\kappa$. This is a new derivation awaiting review. It does not yet bound the completed source.

## Hall kernel

Let $\mathsf R=\mathsf R_\xi$ be the degree-preserving operator in [the Gaussian Ward identity](ward-gaussian.md), and introduce the independent degree fugacity $h$. All auxiliary scalar products in this section are the bilinear Hall product. On symmetric functions in $Z$, define

$$
\Gamma_+(X)F[Z]=F[Z+X],\qquad
\Gamma_-(Y)F[Z]=\operatorname{Exp}[YZ]F[Z].
\tag{1}
$$

Thus $\Gamma_+$ lowers degree and $\Gamma_-$ raises degree. Their commutation relation is

$$
\Gamma_+(X)\Gamma_-(Y)
=\operatorname{Exp}[XY]\Gamma_-(Y)\Gamma_+(X).
\tag{2}
$$

Define the scalar trace and two paired kernels by

$$
\begin{aligned}
Z_{\mathsf R}(h)&=\operatorname{Tr}_{\Lambda}(h^D\mathsf R),\\
\mathcal A_h(X,Y)&=\operatorname{Tr}_{\Lambda}
\bigl(h^D\Gamma_+(X)\mathsf R\Gamma_-(Y)\bigr),\\
\mathcal E_h(X,Y)&=\operatorname{Tr}_{\Lambda}
\bigl(h^D\Gamma_+(X)[\mathsf R,\Gamma_-(Y)]\bigr),
\end{aligned}
\tag{3}
$$

with $[\mathsf R,\Gamma_-]=\mathsf R\Gamma_--\Gamma_-\mathsf R$. Both kernels have equal degree in $X$ and $Y$; write their bidegree-$(n,n)$ components as $\mathcal A_{h,n}$ and $\mathcal E_{h,n}$. Every coefficient in $h$ and the auxiliary variables involves a finite-dimensional trace. In particular,

$$
\mathcal A_{h,0}=Z_{\mathsf R}(h),\qquad
\mathcal E_{h,0}=0.
\tag{4}
$$

The vertex operators (1) contain no $q,u$ parameters. Hence, in the modified realization, each finite-degree coefficient of the source inherits the parameter regularity of the whole operator $\mathsf R$, without introducing a Macdonald transition denominator.

## Finite quotient resummation

Using (2), the commutator in (3), and cyclicity of the degree-weighted trace gives

$$
\boxed{
\mathcal A_h(X,Y)
=\operatorname{Exp}[XY]\mathcal A_h(X,hY)
+\mathcal E_h(X,Y).
}
\tag{5}
$$

For the cyclic step, $h^D\Gamma_-(Y)=\Gamma_-(hY)h^D$. Introduce

$$
\Pi_h(X,Y)=\operatorname{Exp}\!\left[\frac{XY}{1-h}\right],
\qquad
p_m\!\left[\frac1{1-h}\right]=\frac1{1-h^m}.
\tag{6}
$$

Then $\Pi_h(X,Y)=\operatorname{Exp}[XY]\Pi_h(X,hY)$. Dividing (5) by this kernel and extracting bidegree gives the exact solution

$$
\boxed{
\mathcal A_h
=\Pi_h\left[
Z_{\mathsf R}(h)
+\sum_{n\geq1}\frac{(\mathcal E_h/\Pi_h)_{n}}{1-h^n}
\right].
}
\tag{7}
$$

For any character tail of size $b$, all products and sums in (7) may be truncated to auxiliary degree $n\leq b$. Thus the geometric iteration in the large ambient degree has become a finite rational operation. The operator $\mathsf R_\xi$ has not been expanded in $\xi$ or replaced by separate spectral projectors.

## Whole-tail Bernstein symbol

For a homogeneous $f\in\Lambda_n$, retain the notation

$$
\mathsf K_f p_\nu=z_\nu[p_\nu]f\;p_\nu.
\tag{8}
$$

The auxiliary Hall pairing gives

$$
\left\langle\mathcal A_{h,n}(X,Y),f[XY]\right\rangle_{X,Y}
=\sum_{N\geq0}h^N
\operatorname{Tr}_{\Lambda_{N+n}}
\bigl(\mathsf K_{h_Nf}\mathsf R\bigr).
\tag{9}
$$

For example, on a power-sum component $p_\alpha(X)p_\beta(Y)$, the pairing against $f[XY]$ is $\delta_{\alpha\beta}z_\alpha^2[p_\alpha]f$. This is the ordinary trace normalization, not a character sum with an extra $z_\alpha^{-1}$.

Fix a partition $\tau\vdash b$. For an arbitrary integer $m$, define the generalized first-row expression by the Bernstein operator

$$
B_m s_\tau
=\sum_{j=0}^{b}(-1)^j h_{m+j}e_j^{\perp_{\mathrm H}}s_\tau,
\qquad h_a=0\quad(a<0),
\tag{10}
$$

where $\perp_{\mathrm H}$ is the Hall adjoint. When $m\geq\tau_1$, this is $s_{(m,\tau)}$. The complete tail polynomial is the single plethystic Schur value

$$
f_{\tau,h}[V]:=s_\tau[hV-1]
=\sum_{j=0}^{b}(-1)^j h^{b-j}
\bigl(e_j^{\perp_{\mathrm H}}s_\tau\bigr)[V].
\tag{11}
$$

Here $-1$ is a virtual single letter, so $p_m[-1]=-1$. Define the extended character series

$$
\mathcal X_\tau^{\mathrm{ext}}(h)
=\sum_{d\geq0}h^d
\operatorname{Tr}_{\Lambda_d}
\bigl(\mathsf K_{B_{d-b}s_\tau}\mathsf R\bigr).
\tag{12}
$$

Equations (9)–(11) give

$$
\boxed{
\mathcal X_\tau^{\mathrm{ext}}(h)
=\left\langle\mathcal A_h(X,Y),f_{\tau,h}[XY]\right\rangle_{X,Y}.
}
\tag{13}
$$

The genuine near-row series starts at $d_0=b+\tau_1$ and is obtained by subtracting the finite polynomial formed by the terms $0\leq d<d_0$ in (12). These boundary degrees are less than $2b$ when $b>0$. They cannot simply be dropped: for $\tau=(1)$, the degree-zero term of (12) is $-1$.

## Explicit universal source polynomial

Work in the finite vector space $\Lambda_{\leq b}$. Define a strictly degree-lowering differential operator and a degree-diagonal operator by

$$
\mathcal D_h
=\sum_{m=1}^{b}\frac{m}{1-h^m}
\left(p_m\frac{\partial^2}{\partial p_m^2}
+\frac{\partial}{\partial p_m}\right),
\qquad
\mathcal J_h f_n=
\begin{cases}
f_n/(1-h^n),&n\geq1,\\
0,&n=0.
\end{cases}
\tag{14}
$$

All exponential series in $\mathcal D_h$ terminate on this space. Put

$$
a_\tau(h)=[1]e^{\mathcal D_h}f_{\tau,h},
\qquad
w_{\tau,h}
=e^{-\mathcal D_h}\mathcal J_he^{\mathcal D_h}f_{\tau,h}.
\tag{15}
$$

The whole-tail identity is

$$
\boxed{
\mathcal X_\tau^{\mathrm{ext}}(h)
=a_\tau(h)Z_{\mathsf R}(h)
+\left\langle\mathcal E_h(X,Y),w_{\tau,h}[XY]\right\rangle_{X,Y}.
}
\tag{16}
$$

The scalar $a_\tau$ and every coefficient of the single source polynomial $w_{\tau,h}$ are rational functions of $h$, independent of $q,u,\xi$. The polynomial has degree at most $b$. Its construction combines every Bernstein sign before any source estimate.

For a direct finite coefficient formula, each mode satisfies

$$
\exp\left(\frac{m}{1-h^m}(p_m\partial_{p_m}^2+\partial_{p_m})\right)p_m^a
=\sum_{j=0}^{a}
\frac{(a!)^2}{(j!)^2(a-j)!}
\left(\frac{m}{1-h^m}\right)^{a-j}p_m^j.
$$

The inverse exponential has an additional sign $(-1)^{a-j}$. Every pole of the resulting universal coefficients is a root of unity. Their pole orders are at most $b$ for $a_\tau$ and $b+1$ for $w_{\tau,h}$: every differential contraction lowers weighted degree by at least one, and $\mathcal J_h$ supplies only one additional denominator. Consequently, for fixed $\tau$, the coefficients in $h$ of the universal weights grow at most polynomially, with degree at most $b$ for the source weights. This statement does not bound their dependence on the tail shape as $b$ increases.

To prove (16), the adjoint of multiplication by $\Pi_h$ in the paired Hall product is

$$
\mathcal H_h
=\exp\left(\sum_{m\geq1}\frac{m}{1-h^m}
\frac{\partial^2}{\partial p_m(X)\partial p_m(Y)}\right).
\tag{17}
$$

On a symbol $f[XY]$, this is exactly $(e^{\mathcal D_h}f)[XY]$, since

$$
\frac{\partial^2}{\partial x\partial y}g(xy)
=g'(xy)+xyg''(xy).
$$

Pair (7) with $f_{\tau,h}[XY]$. Move the multiplication by $\Pi_h$ to the other side using (17), apply the self-adjoint degree multiplier $\mathcal J_h$, and move the multiplication by $\Pi_h^{-1}$ back. This gives $\mathcal H_h^{-1}\mathcal J_h\mathcal H_h$, proving (15)–(16).

As a normalization example, for $\tau=(1)$,

$$
a_{(1)}(h)=\frac{h}{1-h}-1,
\qquad
w_{(1),h}=\frac{h}{1-h}p_1-\frac{h}{(1-h)^2}.
\tag{18}
$$

The constant part of $w_{(1),h}$ does not contribute because $\mathcal E_{h,0}=0$.

## Retained spectral difference

Formula (16) is defined in the Hall realization before diagonalization. Its source can nevertheless be related exactly to the ordinary skew formula in [the localized contraction note](ward-localized-skew-contraction.md).

Let $P_\lambda,Q_\lambda=b_\lambda P_\lambda$ use ordinary parameters $(q,t)=(q,u^{-1})$, with

$$
P_{\lambda/\kappa}=Q_\kappa^{\perp_{q,t}}P_\lambda.
$$

For any homogeneous $f\in\Lambda_n$, the source contraction is

$$
\boxed{
\left\langle\mathcal E_{h,n},f[XY]\right\rangle_{X,Y}
=\sum_{N\geq0}h^N
\sum_{\substack{\kappa\vdash N,\ \lambda\vdash N+n\\\kappa\subseteq\lambda}}
(R_\lambda-R_\kappa)
\frac{b_\lambda}{b_\kappa}
\left\langle
\mathsf K_fP_{\lambda/\kappa},P_{\lambda/\kappa}
\right\rangle_{q,t}.
}
\tag{19}
$$

One derivation uses Macdonald creation $\operatorname{Exp}[A YZ]$ and translation $Z\mapsto Z+X$, where $p_m[A]=(1-t^m)/(1-q^m)$. The two transition coefficients are $Q_{\lambda/\kappa}(Y)$ and $P_{\lambda/\kappa}(X)$, while the commutator supplies $R_\lambda-R_\kappa$. Contracting the two auxiliary power-sum copies gives (19). The power-sum diagonal conjugation between ordinary and modified realizations cancels between each matched raising and lowering word, so the resulting contracted source is the Hall source on the left.

Every intermediate $\kappa\subseteq\lambda$ is retained, irrespective of its Durfee side. No super norm of $\kappa$ appears. Individual summands on the right can have Macdonald resonance poles; the left side is the recombined whole-operator definition and retains their cancellation.

In (16), apply (19) only to the finitely many homogeneous components of $w_{\tau,h}$, whose degrees lie in $1,\ldots,b$. This is a finite character-tail dependence with the entire scalar bath already summed.

## Whole-Schur normal-current source

There is also a finite whole-Schur description of the translation source in the original constant-term representation. Let $\mathsf N_Z=:\!\prod_{i=1}^N\mathscr D(z_i)\!:$ be the normal current of the Gaussian Ward note, and write $M=(1-q)(1-u)$ plethystically. Its translation part gives, for multiplication by a Schur function,

$$
[\mathsf N_Z,M_{s_\eta}]
=\sum_{\nu\subsetneq\eta}
M_{s_\nu}\,s_{\eta/\nu}[MZ^{-1}]\,\mathsf N_Z.
\tag{20}
$$

For $k=|\eta/\nu|$, every $|z_i|=1$, and the joint coefficient norm on $|q|,|u|\leq1$,

$$
\left\|s_{\eta/\nu}[MZ^{-1}]\right\|
\leq f^{\eta/\nu}\binom{4N+k-1}{k}.
\tag{21}
$$

Indeed, the skew Frobenius formula, $|\chi^{\eta/\nu}(\rho)|\leq f^{\eta/\nu}$, and $\|p_m[MZ^{-1}]\|\leq4N$ reduce the bound to $\sum_{\rho\vdash k}(4N)^{\ell(\rho)}/z_\rho$.

This counting factor alone has a universal exponential degree bound after geometric summation: for $0<\rho<1$ and any $0<s<1-\rho^{1/4}$,

$$
\sum_{N\geq0}\rho^N\binom{4N+k-1}{k}
\leq\frac{s^{-k}}{1-\rho(1-s)^{-4}}.
\tag{22}
$$

For $N=0$, use the generating-function convention that the binomial is zero for $k>0$ and one for $k=0$. Equation (22) follows by bounding coefficients of $(1-s)^{-4N}$.

The remaining normal-current constant-term trace and its weights are not estimated by (21)–(22). These equations control the finite Schur translation factor, not the completed source in (16).

## Remaining estimate

The scalar trace $Z_{\mathsf R}$, the universal tail polynomial $w_{\tau,h}$, and the whole commutator source are now separated by an exact finite identity. No positivity of the power-sum diagonal, independent-projector estimate, or expansion into individual grand-fugacity marks is used. A useful bound on the recombined pairing $\langle\mathcal E_h,w_{\tau,h}[XY]\rangle$ remains necessary; taking absolute values term by term in (19) would lose the cancellation this representation was designed to retain.

## Appendix: dimension-weighted source bound

Let $0<H<1$, $\delta=1-H$, and let $\|\cdot\|_H$ denote the coefficient norm in $h$ at radius $H$. Write $\mathcal Z(x)=\prod_{m\geq1}(1-x^m)^{-1}$. For $g=\sum_{n,\nu\vdash n}g_\nu(h)s_\nu$, define

$$
\|g\|_{H,\delta}^{\mathrm{dim}}
=\sum_{n\geq0}\delta^{-n}\sum_{\nu\vdash n}f^\nu\|g_\nu\|_H.
$$

The finite source has the universal bound

$$
\boxed{
\|w_{\tau,h}\|_{H,\delta}^{\mathrm{dim}}
\leq C\,3^b f^\tau\delta^{-b-1},\qquad
C=\mathcal P_2(1/3)\mathcal P_2(1/2),\qquad
\mathcal P_2(x)=\prod_{m\geq2}(1-x^m)^{-1}.
}
\tag{23}
$$

Here $b=|\tau|$; there is no factorial loss. This bounds the source polynomial alone.

First, every homogeneous component of $e^{\mathcal D_h}s_\tau$ is Schur-positive coefficientwise in $h$. Indeed, its paired-alphabet lift is $\Pi_h^\perp s_\tau[XY]$. Both factors are Schur-positive in $X,Y,h$ by Cauchy and Kronecker positivity; specialization $X=1$ recovers the single-alphabet component. If $\iota p_m=-p_m$, then $\iota \mathcal D_h\iota=-\mathcal D_h$ and $\iota|_{\Lambda_b}=(-1)^b\omega$. Consequently

$$
[e^{-\mathcal D_h}f_b]_n
=(-1)^{b-n}\omega[e^{\mathcal D_h}\omega f_b]_n.
\tag{24}
$$

Thus the degree-$n$ component of $e^{-\mathcal D_h}s_\tau$ has the uniform sign $(-1)^{b-n}$ times a Schur-positive series. This sign assertion concerns an individual heat step, not the complete translated source $w_{\tau,h}$.

Put $c_m=(1-H^m)^{-1}$. Applying the dimension functional $n![p_1^n]$ to the explicit oscillator action gives

$$
\dim_n(e^{\mathcal D_H}s_\tau)
=\sum_{\beta\vdash b-n}
\chi^\tau(\beta\cup1^n)
\binom{m_1(\beta)+n}{n}\prod_m c_m^{m_m(\beta)}.
\tag{25}
$$

Character boundedness therefore bounds this by $f^\tau M_{b,n}(H)$, where $M_{b,n}$ is the same sum with the character replaced by one. The bound is attained by a row; by (24), the analogous absolute bound for negative heat is attained by a column. Since $c_m\leq\delta^{-m}$,

$$
M_{b,n}(H)\leq\delta^{-(b-n)}Q_{b,n},\qquad
Q_{b,n}=[x^{b-n}]\frac{\mathcal Z(x)}{(1-x)^n}.
\tag{26}
$$

The powers of $\delta$ telescope through two heat steps: they charge the total removed degree, not twice the initial degree. The intermediate $\mathcal J_h$ costs at most $\delta^{-1}$, because $\|(1-h^n)^{-1}\|_H\leq\delta^{-1}$ for $n\geq1$. The lower-triangular matrix $Q$ has column generating series $\mathcal Z(x)(x/(1-x))^n$. Multiplying these series gives the exact row-sum identity

$$
\sum_{b\geq0}x^b\sum_{n=0}^b(Q^2)_{b,n}
=\frac{\mathcal P_2(x)\mathcal P_2(x/(1-x))}{1-3x}.
\tag{27}
$$

Its numerator has nonnegative coefficients, so the degree-$b$ coefficient is at most $C3^b$. Finally, $s_\tau[hZ-1]=\sum_j(-1)^jh^{b-j}s_{\tau/(1^j)}[Z]$, with $f^{\tau/(1^j)}\leq f^\tau$, and
$\sum_{j=0}^bH^{b-j}\delta^j\leq(H+\delta)^b=1$.
Combining this with (26)–(27) proves (23).

The pole order in (23) is necessary even after complete source cancellation. For every $\tau\vdash b>0$,

$$
[1]w_{\tau,h}
=-f^\tau\mathcal H_b(1-h)^{-b-1}
+O((1-h)^{-b}),\qquad
\mathcal H_b=\sum_{n=1}^b\frac1n.
\tag{28}
$$

Only the top $p_1^b$ term contributes to this order. Its constant output is
$f^\tau h^b(1-h)^{-b}\sum_{n=1}^b(-1)^n\binom bn/(1-h^n)$;
the identity $\sum_{n=1}^b(-1)^n\binom bn/n=-\mathcal H_b$ proves (28). No completed current-trace estimate follows from this appendix.
