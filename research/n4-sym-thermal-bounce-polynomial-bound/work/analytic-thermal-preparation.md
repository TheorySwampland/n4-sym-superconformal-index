# An analytic preparation of the free local thermal state

The free four-dimensional thermal state can be approximated on a fixed ball by global normal states with finite exponential moments of Minkowski energy. The construction below controls the approximation in sandwiched Rényi divergence at orders strictly above one, while its logarithmic preparation cost is additive in the number of scalar species and independent of an exterior volume. Exact local agreement is excluded by [analytic-thermal-extension.md](analytic-thermal-extension.md); the approximation keeps the positive weighted error that exact preparation would discard.

The proof uses a positive conformal cutoff in the one-particle thermal covariance. A Gaussian coherent-state mixture gives the global preparation and its energy budget. A normal additive-noise channel gives the local comparison by data processing. Combined with the full free heat map and the reference-change inequality in [thermal-reference-transfer.md](thermal-reference-transfer.md), this supplies a complete free-field realization of the preparation/comparison mechanism. No interacting SYM preparation is inferred.

## Construction and statement

Let $\mathfrak h$ be the one-particle Hilbert space of a real free massless conformal scalar in four spacetime dimensions. Write

\[
p\geq0,\qquad H=d\Gamma(p),\qquad
l_R=\frac{Rp+c/R}{2},\qquad
n_\beta(p)=\frac1{e^{\beta p}-1},
\tag{1}
\]

where $c$ is the positive one-particle special-conformal generator and $R>0$ is the radius of the ball. Thus $l_R$ is the **one-particle** compact conformal generator. Its scalar character is

\[
\chi_1(t)=\operatorname{Tr}_{\mathfrak h}e^{-t l_R}
=\sum_{j\geq1}j^2e^{-tj}
=\frac{e^{-t}(1+e^{-t})}{(1-e^{-t})^3}.
\tag{2}
\]

For $\epsilon>0$ define

\[
Q_\epsilon=e^{-\epsilon l_R},\qquad
N_\epsilon=n_\beta(p)^{1/2}Q_\epsilon n_\beta(p)^{1/2}.
\tag{3}
\]

The second expression starts as a positive form; the next section proves that it has a trace-class realization. It obeys $0\leq N_\epsilon\leq n_\beta(p)$ in form order, although $n_\beta(p)$ itself is unbounded at zero momentum.

Use the Weyl convention $\omega_0(W(f))=e^{-\|f\|^2/2}$. Let $h$ be a centered circular complex Gaussian variable on $\mathfrak h$ with covariance $N_\epsilon$, and put

\[
\chi_\epsilon
=\mathbb E_h\,|W(h)\Omega\rangle\langle W(h)\Omega|.
\tag{4}
\]

This is a normalized global normal state. Its characteristic function is

\[
\chi_\epsilon(W(f))
=\exp\!\left[-\frac12\langle f,(I+2N_\epsilon)f\rangle\right].
\tag{5}
\]

For $m$ independent scalar fields, take the tensor product of $m$ copies of (4), denoted $\chi_\epsilon^{(m)}$. Fix $0<2b<\beta$ and set $u=2b/\beta$. Then

\[
\boxed{
\log\operatorname{Tr}\bigl(\chi_\epsilon^{(m)}e^{2bH}\bigr)
\leq m\frac{u}{1-u}\chi_1(\epsilon)<\infty.
}
\tag{6}
\]

Let $M=\mathcal A(B_R)$ be the full ball algebra, including the field and its conjugate momentum. On the species-independent interval of orders $s>1$ in [free-local-renyi-upper.md](free-local-renyi-upper.md), there is an explicit positive weighted-covariance trace $b_s(\epsilon)$ defined in (25) such that

\[
\boxed{
\widetilde D_s^M
\bigl(\omega_\beta^{(m)}\Vert\chi_\epsilon^{(m)}\bigr)
\leq m b_s(\epsilon),\qquad
b_s(\epsilon)\longrightarrow0
\quad(\epsilon\downarrow0).
}
\tag{7}
\]

All states, traces and local restrictions are defined directly in the continuum. There is no spatial box, global thermal partition denominator or ultraviolet regulator in (6)–(7).

## Trace-class occupation operator

Define the positive conformal heat trace

\[
C_\epsilon(t)
=\operatorname{Tr}\!\left(
e^{-\epsilon l_R/2}e^{-tp}e^{-\epsilon l_R/2}
\right),\qquad t\geq0.
\tag{8}
\]

The conformal heat-product identity gives

\[
\boxed{
C_\epsilon(t)=\chi_1(2\operatorname{arcosh}x_\epsilon(t))
=\frac{x_\epsilon(t)}{4[x_\epsilon(t)^2-1]^{3/2}},
\quad
x_\epsilon(t)=\cosh\frac\epsilon2
+\frac{t}{2R}\sinh\frac\epsilon2.
}
\tag{9}
\]

For completeness, this is a positive-product calculation, with no unbounded similarity inside a trace. Set

\[
v=R\tanh(\epsilon/4),\qquad
w=R^{-1}\sinh(\epsilon/2).
\]

The compact-heat factorization is

\[
e^{-\epsilon l_R}=e^{-vp}e^{-wc}e^{-vp}.
\tag{10}
\]

Consequently (8) is the trace of $e^{-(v+t/2)p}e^{-wc}e^{-(v+t/2)p}$. The positive conformal semigroup product has the character parameter $2\operatorname{arcosh}(1+(v+t/2)w)$, which is exactly (9). The representation-theoretic inputs are [Buchholz, D'Antoni and Longo, arXiv:math-ph/0603083v2, Propositions 3.1–3.2 and Theorem 3.3](https://arxiv.org/html/math-ph/0603083v2#S3.SS2); the unit's normalization and extension to the four-dimensional time-axis conformal subgroup are detailed in [local-modular-renyi.md](local-modular-renyi.md).

Using $n_\beta(p)=\sum_{j\geq1}e^{-j\beta p}$ in positive form order,

\[
\operatorname{Tr}N_\epsilon
=\|n_\beta(p)^{1/2}Q_\epsilon^{1/2}\|_{\rm HS}^2
=\sum_{j\geq1}C_\epsilon(j\beta).
\tag{11}
\]

Set

\[
x_1=\cosh\frac\epsilon2
+\frac{\beta}{2R}\sinh\frac\epsilon2>1,
\qquad
v_\epsilon=\frac{\beta}{2R}\sinh\frac\epsilon2>0.
\]

Since $x_\epsilon(j\beta)=x_1+(j-1)v_\epsilon$ and $x/(x^2-1)^{3/2}$ decreases for $x>1$, summing the first term and bounding the rest by an integral gives

\[
\boxed{
\operatorname{Tr}N_\epsilon
\leq
\frac{x_1}{4(x_1^2-1)^{3/2}}
+\frac1{4v_\epsilon\sqrt{x_1^2-1}}<\infty.
}
\tag{12}
\]

One can define $A_\epsilon=n_\beta(p)^{1/2}Q_\epsilon^{1/2}$ by the Hilbert–Schmidt closure supplied by (11), and then set $N_\epsilon=A_\epsilon A_\epsilon^*$. This agrees with the form (3) on its natural core. In particular, the massless infrared singularity does not obstruct the global normal preparation.

## Exponential-energy budget

Let

\[
A_b=e^{2bp}-I,\qquad
g_b(p)=A_b n_\beta(p)
=\frac{e^{2bp}-1}{e^{\beta p}-1}.
\tag{13}
\]

Convexity of the exponential gives $e^{ux}\leq1-u+ue^x$ for $0<u<1$. Therefore

\[
0\leq g_b(p)\leq uI,
\qquad u=\frac{2b}{\beta}<1.
\tag{14}
\]

The covariance of the Gaussian vector $A_b^{1/2}h$ in (4) is

\[
T_{b,\epsilon}
=A_b^{1/2}N_\epsilon A_b^{1/2}
=g_b(p)^{1/2}Q_\epsilon g_b(p)^{1/2}.
\tag{15}
\]

The last expression defines its positive trace-class closure and gives

\[
\|T_{b,\epsilon}\|\leq u,
\qquad
\operatorname{Tr}T_{b,\epsilon}\leq u\chi_1(\epsilon).
\tag{16}
\]

These domain statements can also be checked directly on the Gaussian construction: $A_b^{1/2}A_\epsilon=g_b(p)^{1/2}Q_\epsilon^{1/2}$ is Hilbert–Schmidt. Finite-dimensional Gaussian truncations and closedness of $A_b^{1/2}$ imply $h\in\operatorname{Dom}A_b^{1/2}=\operatorname{Dom}e^{bp}$ almost surely.

Second quantization on a normalized coherent vector gives

\[
\langle W(h)\Omega,e^{2bH}W(h)\Omega\rangle
=\exp\langle h,A_bh\rangle.
\tag{17}
\]

Diagonalizing the covariance $T_{b,\epsilon}$ of $A_b^{1/2}h$ and performing the circular complex Gaussian integral yields the exact determinant

\[
\boxed{
\operatorname{Tr}(\chi_\epsilon e^{2bH})
=\det_{\mathfrak h}(I-T_{b,\epsilon})^{-1}.
}
\tag{18}
\]

The exponent is $-1$ because this determinant is on the complex one-particle space: each circular Gaussian coordinate contributes $(1-t_j)^{-1}$. The corresponding local real-covariance determinant below has exponent $-1/2$. Monotone convergence of spectral truncations of $H$ justifies exchanging the positive energy expectation and the mixture. Since $-\log(1-x)\leq x/(1-u)$ for $0\leq x\leq u$, equations (16)–(18) prove (6), with tensor products giving the factor $m$.

## A normal local comparison channel

Write $K=H_B$ for the closed real ball standard subspace, with its vacuum covariance metric, and let $E_B$ be the real orthogonal projection onto $K$. The full thermal and prepared added covariances on $K$ are

\[
R_\beta=2E_Bn_\beta(p)E_B,\qquad
R_\epsilon=2E_BN_\epsilon E_B,\qquad
R_{{\rm res},\epsilon}=R_\beta-R_\epsilon\geq0.
\tag{19}
\]

All three are positive trace-class real operators. For $R_\beta$, this is a consequence of the weighted trace estimate in [free-local-renyi-upper.md](free-local-renyi-upper.md); the other two are dominated by $R_\beta$. The expressions in (19) are understood through the closed forms established there.

For any positive real trace-class covariance $C$ on $K$, let $z$ be a centered real Gaussian variable with covariance $C$. The Weyl displacement

\[
\alpha_z(W(f))=e^{i(z,f)_K}W(f),\qquad f\in K,
\]

extends to a normal automorphism of $M$: it is implemented in the global Fock space by $W(iz/2)$, up to the irrelevant sign fixed by the Weyl convention. Its image of each local Weyl generator is again a local Weyl generator times a scalar. Thus

\[
\Lambda_C(A)=\mathbb E_z\,\alpha_z(A),\qquad A\in M,
\tag{20}
\]

is a normal unital completely positive map. Normality follows by monotone convergence against normal positive functionals; strong continuity of the Weyl implementers supplies measurability. Gaussian addition gives $\Lambda_C\Lambda_D=\Lambda_{C+D}$.

For the vacuum restriction $\omega$, the state $\omega\circ\Lambda_C$ has added covariance $C$. Define $\nu_\epsilon=\omega\circ\Lambda_{R_{{\rm res},\epsilon}}$. Equations (19)–(20) imply the exact identities

\[
\omega_\beta|_M=\nu_\epsilon\circ\Lambda_{R_\epsilon},
\qquad
\chi_\epsilon|_M=\omega\circ\Lambda_{R_\epsilon}.
\tag{21}
\]

Data processing for normal maps on a von Neumann algebra therefore gives

\[
\boxed{
\widetilde D_s^M(\omega_\beta\Vert\chi_\epsilon)
\leq\widetilde D_s^M(\nu_\epsilon\Vert\omega),
\qquad s>1.
}
\tag{22}
\]

The applicable continuum data-processing theorem is [Jenčová, arXiv:1609.08462v4, section 3.3 and Theorem 3.14](https://arxiv.org/html/1609.08462#S3.SS3). Equation (22) is an inequality for the full noncommutative local algebra, obtained by an actual normal channel; it does not identify the local quantum state with a classical Gaussian distribution.

## Vanishing weighted error

Put $d=(s-1)/s$ and let

\[
k=-\log\delta_B,\qquad
f_d(k)=\tanh(k/2)\coth(dk/2)-1.
\]

The free local covariance theorem proves that the real-linear operator

\[
V_d=n_\beta(p)^{1/2}E_Bf_d(k)^{-1/2}:K\longrightarrow\mathfrak h_{\mathbb R}
\]

has a Hilbert–Schmidt extension on its natural quadratic-form core. Its full thermal weighted noise is $T_d=2V_d^*V_d$. The residual weighted noise is exactly

\[
\boxed{
T_{d,\epsilon}^{\rm res}
=f_d(k)^{-1/2}R_{{\rm res},\epsilon}f_d(k)^{-1/2}
=2V_d^*(I-Q_\epsilon)V_d.
}
\tag{23}
\]

Since $Q_\epsilon\to I$ strongly as $\epsilon\downarrow0$ and $V_d$ is Hilbert–Schmidt,

\[
0\leq T_{d,\epsilon}^{\rm res}\leq T_d,
\qquad
t_d(\epsilon):=\operatorname{Tr}_{K,\mathbb R}T_{d,\epsilon}^{\rm res}
=2\|(I-Q_\epsilon)^{1/2}V_d\|_{\rm HS,\mathbb R}^2
\longrightarrow0.
\tag{24}
\]

In particular, this is convergence in trace norm of the **weighted** residual covariance. Ordinary unweighted covariance convergence would not supply the required Rényi estimate.

The continuum Gaussian theorem in [quasifree-renyi-continuum.md](quasifree-renyi-continuum.md), followed by (22), proves (7) with the explicit choice

\[
\boxed{
b_s(\epsilon)=
\frac{t_d(\epsilon)}{2d[1-\|T_{d,\epsilon}^{\rm res}\|]}.
}
\tag{25}
\]

For the stated interval, let

\[
z=\frac{\beta}{2R},\qquad
\eta=\frac{\arctan z}{2\pi},\qquad
K(z)=8\left(1+\frac1\eta\right)\frac{\sqrt{1+z^2}}{z^3},
\qquad
0<d\leq d_*:=\min\{\eta,[2K(z)]^{-1}\}.
\tag{26}
\]

Then $\operatorname{Tr}T_d\leq K(z)d\leq1/2$. Hence the denominator in (25) is positive, $b_s(\epsilon)\leq t_d(\epsilon)/d\leq K(z)$, and $b_s(\epsilon)\to0$. For $m$ species the noises are direct sums, so their operator norm is unchanged and their determinant logarithm is multiplied by $m$. This proves (7) without shrinking the order interval as $m$ grows.

The trace formula (25) is quantitative, and (26) gives an explicit finite bound at every fixed $\epsilon$. The argument does not provide a closed rate relating $b_s(\epsilon)$ to $\epsilon$; in particular, it does not claim a rank-uniform accuracy target $m b_s(\epsilon_m)\to0$ with a specified polynomial cost. Such an accuracy target is unnecessary for the fixed-order $O(m)$ application below.

## A sharper preparation cost

The simple character bound (6) is sufficient for the local thermal application. The exact energy trace also shows how its cost diverges when exact agreement is approached. Expanding the positive function $g_b$ in (13) gives

\[
\operatorname{Tr}T_{b,\epsilon}
=\sum_{j\geq1}
\left[C_\epsilon(j\beta-2b)-C_\epsilon(j\beta)\right].
\tag{27}
\]

At every fixed $t>0$, equation (9) yields

\[
\epsilon^{3/2}C_\epsilon(t)
\longrightarrow\frac{R^{3/2}}{\sqrt2\,t^{3/2}}.
\]

The bound $x_\epsilon(t)-1\geq\epsilon t/(4R)$ gives a summable majorant proportional to $t^{-3/2}$, so dominated convergence in (27) proves

\[
\operatorname{Tr}T_{b,\epsilon}
\sim\frac{R^{3/2}}{\sqrt2\,\epsilon^{3/2}}
\sum_{j\geq1}
\left[(j\beta-2b)^{-3/2}-(j\beta)^{-3/2}\right].
\tag{28}
\]

The coefficient is finite and strictly positive. Since

\[
\operatorname{Tr}T_{b,\epsilon}
\leq-\operatorname{Tr}\log(I-T_{b,\epsilon})
\leq\frac{\operatorname{Tr}T_{b,\epsilon}}{1-u},
\]

the actual logarithmic energy moment is $\Theta(m\epsilon^{-3/2})$ at fixed $b,\beta,R$, whereas the convenient upper bound (6) grows as $O(m\epsilon^{-3})$. Neither estimate has a spectator-volume factor.

## Combining the two budgets

Choose an order $t>1$ in the full free heat-map interval for the fixed ratio $b/R$, and choose $s>1$ in (26). Put $a=(t-1)/t$, $d=(s-1)/s$ and $r=(1-ad)^{-1}$. The heat map has constant one and (6) controls the preparation, while (7) controls the local comparison. The exact reference-change inequality proved in [thermal-reference-transfer.md](thermal-reference-transfer.md) therefore gives

\[
\boxed{
\widetilde D_r^{B_R}(\omega_\beta^{(m)}\Vert\omega_0^{(m)})
\leq\frac m a\left[
\frac{u}{1-u}\chi_1(\epsilon)+b_s(\epsilon)
\right].
}
\tag{29}
\]

Every parameter may be fixed independently of $m$. Thus (29) is an $O(m)$ local thermal Rényi bound at an order strictly above one, obtained through a global analytic preparation and a controlled local comparison. The direct Gaussian covariance proof in [free-local-renyi-upper.md](free-local-renyi-upper.md) remains shorter and has better constants; (29) establishes the distinct preparation mechanism and identifies its two transferable inputs.

The state (4) is not localized exactly in the ball and never equals the exact thermal restriction at finite $\epsilon$. Its construction uses the free CCR covariance and a positive coherent-state representation. An interacting analogue would require its own global preparation, exponential-energy budget and weighted local comparison; the general reference-change inequality alone does not provide those estimates. The derivations in this note are new work in the unit and remain subject to independent mathematical review.
