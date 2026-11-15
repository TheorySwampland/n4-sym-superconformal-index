# Small-ball Rényi and escort response in thermal SYM

The dimension-four thermal stress and marginal contributions have an explicit sandwiched Rényi dependence. Their quadratic small-ball coefficient is multiplied, relative to ordinary relative entropy, by

\[
\boxed{F_4(q)=\frac{q(q+1)(3q^6+43q^4+337q^2+2497)}{5760}.}
\tag{1}
\]

The corresponding sandwiched escort relative entropy has multiplier

\[
\boxed{E_4(q)=\frac{q^3(q^6+10q^4+49q^2+180)}{240}.}
\tag{2}
\]

In particular, $F_4(1)=E_4(1)=1$, $F_4(2)=315/64$, and $E_4(2)=20$. This computes an actual above-one paired response coefficient rather than replacing the escort by a thermal state at another temperature. The result is a quadratic kernel theorem for the specified OPE tangent, followed by its application to the selected thermal SYM sectors. It does not control the full state-OPE remainder or the separate cross-cut term.

## The midpoint OPE tangent

Under the conformal ball-to-hyperbolic-cylinder map, the vacuum restriction is represented by $\sigma=e^{-2\pi H_{\mathbb H}}/Z$. At leading scalar order in the small-ball state OPE, a homogeneous one-point difference gives the centered tangent

\[
\delta\rho_O=\alpha_O\,\sigma^{1/2}O_{\mathbb H}\sigma^{1/2},
\qquad
\alpha_O=(2R)^\Delta\frac{\delta\langle O\rangle}{C_O},
\qquad\langle O_{\mathbb H}\rangle_\sigma=0.
\tag{3}
\]

The insertion is at the center of $\mathbb H^{d-1}$ and at the Euclidean midpoint of the vacuum preparation. This is the linear density-matrix form of the pairwise OPE at hyperbolic time $\pi$ in [Sárosi and Ugajin, arXiv:1611.02959, sections 2–3](https://arxiv.org/html/1611.02959#S3). Its use for a state with several nonzero one-point functions is understood componentwise; it does not assume that the resulting truncated density matrix is positive for finite amplitude.

The connected midpoint modular correlator is fixed by the vacuum primary two-point function:

\[
\operatorname{Tr}[\sigma^{1/2}O_{\mathbb H}(s)\sigma^{1/2}O_{\mathbb H}]
=\frac{C_O}{[2\cosh(\pi s)]^{2\Delta}},
\qquad O_{\mathbb H}(s)=\sigma^{is}O_{\mathbb H}\sigma^{-is}.
\tag{4}
\]

For stress insertions, the connected hyperbolic $T_{\tau\tau}$ correlator has the same shape with $\Delta=d$ and coefficient $(d-1)C_T/d$, as given in that source's appendix B, equation (B.7). Its anomalous one-point term is subtracted before forming the tangent.

The operator calculation below can first be performed at a faithful finite regulator. The continuum quadratic coefficient is determined by the convergent spectral integral of (4). It is not obtained by presuming finite-displacement Rényi finiteness.

## Exact sandwiched Hessian integral

Use the convention

\[
\widetilde D_q(\sigma+t\delta\rho\Vert\sigma)
=\frac{t^2}{2}I_q(\sigma;\delta\rho)+o(t^2).
\tag{5}
\]

The exact matrix kernel from [vacuum-renyi-tangent.md](vacuum-renyi-tangent.md) is

\[
I_q=\sum_{i,j}\frac1{p_j}h_q(p_i/p_j)|\delta\rho_{ij}|^2,
\qquad
h_q(x)=\frac q{q-1}\frac{1-x^{-(q-1)/q}}{x^{1/q}-1}.
\tag{6}
\]

Write $\gamma=(q-1)/q$ and $\delta=1/q$. For (3), the symmetrically weighted spectral measure is

\[
d\mu_\Delta(\epsilon)
=\sum_{i,j}\sqrt{p_ip_j}|(O_{\mathbb H})_{ij}|^2
\delta\!\left(\epsilon-\log\frac{p_i}{p_j}\right)d\epsilon.
\]

Fourier transforming (4) gives exactly

\[
\boxed{d\mu_\Delta(\epsilon)
=\frac{C_O}{4\pi^2\Gamma(2\Delta)}
\left|\Gamma\!\left(\Delta+\frac{i\epsilon}{2\pi}\right)\right|^2d\epsilon.}
\tag{7}
\]

The Hessian multiplier against this even measure is

\[
e^{\epsilon/2}h_q(e^\epsilon)
=\frac1\gamma\frac{\sinh(\gamma\epsilon/2)}{\sinh(\delta\epsilon/2)}.
\tag{8}
\]

Thus, with $u=\epsilon/(2\pi)$,

\[
\boxed{
\frac{I_q}{\alpha_O^2C_O}
=\frac1{2\pi\Gamma(2\Delta)}
\int_{\mathbb R}du\,|\Gamma(\Delta+iu)|^2
\frac{\sinh(\pi\gamma u)}{\gamma\sinh(\pi\delta u)}.
}
\tag{9}
\]

At $q=1$, interpret the last factor as $\pi u/\sinh(\pi u)$. At any finite $q>1$ and $\Delta>0$, the integrand is regular at zero and decreases exponentially as $e^{-2\pi|u|/q}$ times a polynomial at infinity. Consequently the quadratic kernel is finite and smooth on every compact positive $q$ interval. The apparent $1/(q-1)$ is removable at order one.

More generally, define $k_\Delta(q)$ by

\[
D_{q,[O]}^{(2)}=k_\Delta(q)R^{2\Delta}
\frac{(\delta\langle O\rangle)^2}{C_O}.
\tag{10}
\]

Equations (3), (5), and (9) determine it. Two exact values are

\[
\boxed{k_\Delta(1)=\frac{\sqrt\pi\Gamma(\Delta+1)}{4\Gamma(\Delta+3/2)},
\qquad k_\Delta(2)=1.}
\tag{11}
\]

For $q=2$, (8) is the constant two and $I_2=2\alpha_O^2\operatorname{Tr}(\sigma^{1/2}O\sigma^{1/2}O)=2\alpha_O^2C_O/2^{2\Delta}$, proving the second identity without a replica continuation. Monotonicity in Rényi order, applied at quadratic order, also gives

\[
k_\Delta(1)\leq k_\Delta(q)\leq1,\qquad1\leq q\leq2.
\tag{12}
\]

Thus each scalar OPE tangent has a dimension-independent upper coefficient at order two. This statement does not sum an uncontrolled collection of actual thermal one-point functions.

## Dimension-four evaluation

For $\Delta=4$,

\[
|\Gamma(4+iu)|^2
=\frac{\pi u}{\sinh(\pi u)}(u^2+1)(u^2+4)(u^2+9).
\tag{13}
\]

Because $\gamma+\delta=1$,

\[
\frac{\sinh(\pi\gamma u)}{\sinh(\pi\delta u)\sinh(\pi u)}
=\coth(\pi\delta u)-\coth(\pi u).
\tag{14}
\]

Equation (9) consequently reduces to four ordinary Bose integrals. Their combination is

\[
\frac{I_q}{\alpha_O^2C_O}
=\frac2{5040\gamma}\left[
\frac{q^8-1}{480}+\frac{q^6-1}{36}
+\frac{49(q^4-1)}{240}+\frac32(q^2-1)
\right]
=\frac{F_4(q)}{630}.
\tag{15}
\]

At $q=1$, the bracket divided by $\gamma$ tends to four. With the $(2R)^4$ source factor, this reproduces $k_4(1)=64/315$. Polynomial simplification gives (1), equivalently

\[
F_4(q)=\frac{q(q+1)(q^2+11)(3q^4+10q^2+227)}{5760}.
\tag{16}
\]

The exact rational simplifications and direct high-precision integral evaluations at $q=1,1.2,2$ are recorded in [small-ball-renyi-kernel.py](small-ball-renyi-kernel.py). Run it with `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/small-ball-renyi-kernel.py`.

## Stress and scalar in the actual thermal pair

For an isotropic stress one-point difference in $d=4$, the midpoint source amplitude and its two-point coefficient are

\[
\alpha_T=-\frac43(2R)^4\frac{\delta\varepsilon}{C_T},
\qquad C_{T_{\tau\tau}}=\frac34C_T.
\tag{17}
\]

Their product supplies the usual $4/3$ relative to a dimension-four scalar. Therefore the selected stress and marginal contributions to the thermal-vacuum pair obey

\[
\boxed{
D_{q,[T,M]}^{(2)}=F_4(q)R^8\left[
\frac{256}{945}\frac{\varepsilon_N^2}{C_T}
+\frac{64}{315}\frac{\langle M_s\rangle_\beta^2}{C_M}
\right].
}
\tag{18}
\]

Here $C_T=40c_N/\pi^4$, $C_M=12c_N/\pi^4$, and both states are at the same coupling. Distinct conformal spin sectors have no quadratic cross term. This is the full paired coefficient in these two sectors; it is not a decomposition into a separately bounded conditional thermal, vacuum, or boundary connection term.

Writing $p_N=T^4a_N(s)$, $s=\log\lambda$, and $r=RT$, as in [small-ball-marginal-response.md](small-ball-marginal-response.md), gives

\[
D_{q,[T,M]}^{(2)}=F_4(q)r^8\left[
\frac{256a_N^2}{105C_T}+\frac{64(a_N')^2}{315C_M}\right].
\tag{19}
\]

Since the coefficients and $F_4$ are coupling independent, the selected paired coupling derivative is exactly

\[
\boxed{\mathcal J_{q,[T,M]}^{(2)}
=F_4(q)r^8\left[
\frac{512a_Na_N'}{105C_T}
+\frac{128a_N'a_N''}{315C_M}\right].}
\tag{20}
\]

This concerns coefficients in the state expansion. It does not assert that an uncontrolled state-OPE remainder can be differentiated uniformly.

## Actual escort coefficient

Let

\[
X_q=\sigma^{-(q-1)/(2q)}\rho\sigma^{-(q-1)/(2q)},
\qquad\eta_q=X_q^q/\operatorname{Tr}X_q^q.
\]

The exact refined identity in [marginal-renyi-transport.md](marginal-renyi-transport.md) is

\[
D(\eta_q\Vert\sigma)
=q^2\partial_q\left[\frac{q-1}{q}\widetilde D_q(\rho\Vert\sigma)\right].
\tag{21}
\]

Applying it to the quadratic coefficient produces (2), since

\[
E_4(q)=F_4(q)+q(q-1)F_4'(q).
\tag{22}
\]

Hence the selected escort relative-entropy response is

\[
\boxed{
\partial_sD(\eta_q\Vert\sigma)\big|_{[T,M]}^{(2)}
=E_4(q)\,\mathcal J_{1,[T,M]}^{(2)}.
}
\tag{23}
\]

All coefficients of the polynomial $E_4$ are positive. In particular,

\[
\boxed{
\sup_{1\leq q\leq2}\left|
\partial_sD(\eta_q\Vert\sigma)\big|_{[T,M]}^{(2)}\right|
\leq20\,|\mathcal J_{1,[T,M]}^{(2)}|.
}
\tag{24}
\]

This retains the true inverse-reference escort deformation. It contains no $1/(q-1)$ loss and uses no changed-temperature interpretation.

At the leading planar strong-coupling orders already normalized in the earlier small-ball note,

\[
\mathcal J_{1,[T]}^{(2)}
=-\frac{3\pi^8\zeta(3)}{140}N^2r^8\lambda^{-3/2}+\cdots,
\]

\[
\mathcal J_{1,[M]}^{(2)}
=-\frac{45\pi^8\zeta(3)^2}{1792}N^2r^8\lambda^{-3}+\cdots.
\tag{25}
\]

Thus the actual selected escort coefficients acquire precisely $E_4(q)$ times these terms. Along $\lambda_N=\sqrt N$, their displayed scales remain $N^{5/4}r^8$ and $N^{1/2}r^8$, uniformly over $1\leq q\leq2$ at coefficient level.

## What this estimate does not close

The calculation proves the quadratic kernel for the centered midpoint tangent and evaluates the ordinary thermal stress/marginal coefficients in it. It uses the standard small-ball state-OPE identification (3), which is stronger than merely knowing the problem's dimension-ordered two-point thermal OPE. It does not independently prove a regulator- and rank-uniform state-OPE expansion for the full thermal restriction.

Other singlet primaries, including actual unprotected scalar families, can contribute at comparable or lower small-radius powers. The full above-one domain, the nonlinear state remainder, and its coupling derivative still require control. The cancellation of one-side contacts from [paired-boundary-ope.md](paired-boundary-ope.md) remains exact, but (24) bounds a complete selected paired coefficient, not every signed boundary shell separately.

The useful new result is a finite, explicit above-one escort response in actual SYM channels, with a uniform coefficient on $[1,2]$ and a general scalar order-two endpoint. These provide quantitative targets for the missing thermal/defect estimates and demonstrate how the paired cancellation can survive a true escort deformation at leading local order. They do not establish the polynomial bounce proposition.
