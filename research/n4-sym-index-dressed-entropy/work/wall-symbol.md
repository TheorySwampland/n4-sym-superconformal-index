# Periodic wall symbol

Date: 2026-10-17. The trace-projected hyperbolic wall core admits an all-mode periodic insertion estimate. The estimate uses the exact rank-one insertion identity, a virtual alphabet, and a bounded magnetic contour. It does not require separated quadrature roots, a Fourier-mode cutoff, or a positive electric measure. It does not yet control the linear-times-periodic part of the elliptic correction.

## Setup

Put \(n=N-1\), with \(N\ge5\), and consider the equal-mass trace-free hyperbolic core from [wall-duality.md](wall-duality.md). Its electric weight has Gaussian level \(N-3/2\), three factors \(\Gamma_h(x_j+\mu;i,i)\) per variable, and the squared hyperbolic Vandermonde. Write

\[
z_j=e^{2\pi x_j},\qquad p_m(z)=\sum_{j=1}^{n}z_j^m,
\qquad a=e^{-2\pi\mu}.
\tag{1}
\]

The trace constraint is \(\sum_jx_j=0\). We use the completed pole-safe trace contour described in [wall-contour.md](wall-contour.md). A sufficient mass domain is a compact subset of

\[
\operatorname{Re}\mu\ge0,\qquad 0<r_0\le\operatorname{Im}\mu\le r_1<1.
\tag{2}
\]

The restrictions in (2) belong to the electric-contour continuation, rather than to the algebraic polynomial identities below. Normalized expectation with respect to this core is denoted by \(\langle\cdot\rangle_{N,\mu}^{\mathrm e}\), whenever its denominator is nonzero. It is nonzero for all sufficiently large \(N\), uniformly on the chosen compact mass set.

The trace-projected magnetic weight is

\[
M_{N,\mu}(y)=
e^{\pi i(N-\frac52)y^2-3\pi i\mu y}
\Gamma_h(i-\mu-y;i,i)^3.
\tag{3}
\]

Its contour can be bent from a ray of angle \(0<\theta<\pi/4\) to two vertical tails with bounded real part. The positive tail has positive real part and positive imaginary part; the negative tail has both parts negative. Fix a contour of this kind with

\[
|\operatorname{Re}y|\le A_0,\qquad
v=e^{2\pi y},\qquad v_-\le|v|\le v_+,
\quad v_\pm=e^{\pm2\pi A_0}.
\tag{4}
\]

The contour avoids the magnetic gamma poles. Its normalized functional will be written \(\langle\cdot\rangle_{N,\mu}^{\mathrm m}\). The contact factor relating the electric and magnetic integrals cancels in normalized expectations.

## Trace symbol

For a nonzero parameter \(R\), introduce the degree-\(N\) polynomial

\[
Q_R(z)=z^{N-3}(z-a)^3-(-1)^{N+1}R,
\tag{5}
\]

and let \(S_m(R)\) be the sum of the \(m\)th powers of all its roots, counted with multiplicity. Negative integer powers are allowed because the constant coefficient is nonzero. Newton identities show that each \(S_m\) is a Laurent polynomial in \(R\) and a polynomial or Laurent polynomial in the nonzero mass parameter \(a\).

The exact inserted duality in [wall-insertion.md](wall-insertion.md) gives the following trace symbol for every \(m\ne0\):

\[
\boxed{\quad \mathcal P_m(v)=S_m(v)-v^m.\quad}
\tag{6}
\]

For any polynomial expression \(F\) in finitely many of the power sums,

\[
\boxed{
\langle F((p_m)_{m\ne0})\rangle_{N,\mu}^{\mathrm e}
=\langle F((\mathcal P_m(v))_{m\ne0})\rangle_{N,\mu}^{\mathrm m}.
}
\tag{7}
\]

The derivation keeps the FI projection. Before that projection, a symmetric electric insertion is represented by the alphabet consisting of all roots of \(Q_R\) except a root \(v\), with \(R=e^{-\pi(L+3\mu)}\). In the projected magnetic Gaussian, the coefficient of \(L\) is \(\pi iL[y+3(\mu-i)/2]\). Multiplying by \(R^j\), for any integer \(j\), therefore changes the FI Gaussian integral by

\[
e^{-3\pi j\mu}
\exp\!\left[-\pi i\left(y+\frac32(\mu-i)+ij\right)^2
+\pi i\left(y+\frac32(\mu-i)\right)^2\right]
=v^j e^{\pi i(j^2-3j)}=v^j.
\tag{8}
\]

This proves the substitution \(R\mapsto v\) for every Laurent coefficient, including the high-mode coefficients that depend on \(R\).

After (8), the integration variable \(v\) need not be a root of \(Q_v\) pointwise. Formula (6) is a **virtual alphabet**: all roots of \(Q_v\), minus the additional letter \(v\). It must not be described as a literal occupied root subset on the magnetic contour. Polynomial relations between \(n\)-variable power sums hold after applying the magnetic functional; different polynomial representatives can differ by a multiple of its annihilating relation. Formula (7) is valid for each chosen polynomial expression. In particular it applies to the specified products and exponentials of power sums used below.

The construction remains regular when roots of \(Q_R\) collide. It involves their symmetric power sums and not individual simple-root weights.

## Uniform root annulus

The following estimate also holds with three unequal mass parameters \(a_1,a_2,a_3\), replacing \((z-a)^3\) in (5) by \(\prod_{b=1}^3(z-a_b)\). Suppose

\[
|a_b|\le A,\qquad v_-\le|v|\le v_+,
\qquad 0<v_-\le v_+<\infty.
\tag{9}
\]

There are constants \(0<r_*<1<R_*\), independent of \(N\ge4\), such that every root of \(Q_v\) lies in \(r_*<|z|<R_*\). Explicit sufficient choices are

\[
r_*=\min\left\{\frac12,\frac{v_-}{2(1+A)^3}\right\},
\qquad
R_*=\max\{2,2A,2v_+^{1/4}\}.
\tag{10}
\]

Indeed, if \(|z|\le r_*\), then

\[
|z|^{N-3}\prod_{b=1}^3|z-a_b|
\le r_*(1+A)^3<v_-.
\tag{11}
\]

If \(|z|\ge R_*\), then

\[
|z|^{N-3}\prod_{b=1}^3|z-a_b|
\ge\frac{|z|^N}{8}\ge\frac{R_*^4}{8}>v_+.
\tag{12}
\]

Neither case satisfies \(Q_v(z)=0\). These arguments do not require simple roots.

Choose

\[
C=\max\{1,R_*,r_*^{-1},A,v_+,v_-^{-1}\}.
\tag{13}
\]

All positive and negative virtual power sums satisfy

\[
|\mathcal P_{\pm m}(v)|\le(N+1)C^m\qquad(m\ge1).
\tag{14}
\]

The low-mode bounds are much better. Newton identities for (5) and its reversed polynomial give

\[
S_m(v)=\sum_{b=1}^3a_b^m\quad(1\le m<N),
\qquad S_{-m}(v)=0\quad(1\le m<N-3).
\tag{15}
\]

Thus, for \(1\le m<N-3\),

\[
\mathcal P_m(v)=\sum_{b=1}^3a_b^m-v^m,
\qquad \mathcal P_{-m}(v)=-v^{-m},
\qquad |\mathcal P_{\pm m}(v)|\le4C^m.
\tag{16}
\]

For example,

\[
\mathcal P_m(v)\mathcal P_{-m}(v)
=1-\sum_{b=1}^3a_b^m v^{-m}\qquad(1\le m<N-3).
\tag{17}
\]

There is also a rank-independent exponential bound for all virtual power sums at once. Set \(D=2C\). In the high-mode range, \(N+1\le m+4\), so \((N+1)2^{-m}\le4\); in the low-mode range use (16). Hence

\[
|\mathcal P_{\pm m}(v)|\le4D^m\qquad(m\ge1,\ N\ge5).
\tag{17a}
\]

Thus the complete virtual alphabet lies in one power-sum domain of fixed exponential radius, with the distinguished zeroth power sum \(p_0=n\) retained separately. This observation is useful for differential operations on periodic insertions. It does not replace the separate convergence requirement on the electric contour.

## Full Fourier estimate

Consider a periodic correction specified by the normally convergent power-sum expression

\[
\mathcal A_N(z)=c_N+
\sum_{m\ge1}\left[
\alpha_m p_m(z)p_{-m}(z)
+\beta_m^+p_m(z)+\beta_m^-p_{-m}(z)
\right].
\tag{18}
\]

The coefficients may depend on the external parameters and on \(N\). Fix \(R>C^2\), and suppose

\[
\eta=\sum_{m\ge1}R^m
\bigl(|\alpha_m|+|\beta_m^+|+|\beta_m^-|\bigr)<\infty,
\qquad \kappa=\frac{C^2}{R}<1.
\tag{19}
\]

The magnetic symbol of (18) is the normally convergent series

\[
\widetilde{\mathcal A}_N(v)=c_N+
\sum_{m\ge1}\left[
\alpha_m\mathcal P_m(v)\mathcal P_{-m}(v)
+\beta_m^+\mathcal P_m(v)+\beta_m^-\mathcal P_{-m}(v)
\right].
\tag{20}
\]

Equations (14) and (16) give, uniformly on the magnetic annulus,

\[
\boxed{
|\widetilde{\mathcal A}_N(v)-c_N|
\le\left[16+(N+1)^2\kappa^{N-3}\right]\eta.
}
\tag{21}
\]

To prove (21), use (16) for \(m<N-3\). For \(m\ge N-3\), use (14), insert the weight \(R^m\), and bound the remaining factor by \(\kappa^{N-3}\). The one-body terms obey the same estimate since \(C\ge1\). The quantity in square brackets is bounded independently of \(N\ge5\). This controls all modes and every polynomial degree in their exponential. No additive truncation error is used to infer a lower bound.

The electric series in (18) must separately converge normally on a neighborhood of the bounded electric contour. If \(|\operatorname{Re}x_j|\le A_{\mathrm e}\), a sufficient condition is

\[
\sum_{m\ge1}e^{4\pi(A_{\mathrm e}+\delta)m}
\bigl(|\alpha_m|+|\beta_m^+|+|\beta_m^-|\bigr)<\infty
\quad\text{for some }\delta>0.
\tag{22}
\]

The required radius in (22) can be incorporated into \(R\). A small-Cardy modular Fourier tail has precisely this type of spare-strip condition when the physical compact chart stays inside its modular chamber. Formula (21) concerns its periodic part; no assertion about the remaining linear correction is hidden in this observation.

## Analytic insertion and stability

For the bounded magnetic contour in (4), the pure weight obeys

\[
\int|M_{N,\mu}(y)|\,|dy|\le\frac{C_0}{\sqrt N},
\qquad
\left|\int M_{N,\mu}(y)\,dy\right|\ge\frac{c_0}{\sqrt N}
\tag{23}
\]

for all sufficiently large \(N\), uniformly in the compact mass domain. These estimates are derived in [wall-insertion.md](wall-insertion.md). On the central segment, Gaussian damping gives the first bound. On a vertical tail, the gamma shift relation bounds its modulus by \(\exp[O(|\operatorname{Im}y|)]\), while the Gaussian supplies \(\exp[-2\pi(N-5/2)A_0|\operatorname{Im}y|]\). The second bound follows from the nonzero leading Gaussian coefficient \(\Gamma_h(i-\mu)^3\).

It follows that

\[
|\langle G\rangle_{N,\mu}^{\mathrm m}|
\le\frac{C_0}{c_0}\sup_{v_-\le|v|\le v_+}|G(v)|.
\tag{24}
\]

At each fixed \(N\), the electric bounded trace contour has finite absolute mass. Uniform Laurent approximation on a slightly larger annulus therefore extends (7) by dominated convergence whenever both symbols converge uniformly. No rank-uniform absolute estimate for the electric contour is required for this extension: first establish equality at each fixed rank, then use (23) on its magnetic side.

Apply this procedure first to finite mode sums and finite Taylor polynomials of \(e^{\mathcal A_N-c_N}\), and then pass to both limits using (21) and (22). The result is

\[
\boxed{
\left\langle e^{\mathcal A_N}\right\rangle_{N,\mu}^{\mathrm e}
=\left\langle e^{\widetilde{\mathcal A}_N}\right\rangle_{N,\mu}^{\mathrm m}
=e^{c_N}\,[1+O(\eta)].
}
\tag{25}
\]

The last estimate holds for sufficiently small \(\eta\), with a constant independent of large \(N\). More explicitly, if \(D_\kappa=\sup_{N\ge5}[16+(N+1)^2\kappa^{N-3}]\), then

\[
\left|e^{-c_N}\left\langle e^{\mathcal A_N}\right\rangle_{N,\mu}^{\mathrm e}-1\right|
\le\frac{C_0}{c_0}\left(e^{D_\kappa\eta}-1\right).
\tag{26}
\]

Thus a sufficiently small complete periodic correction cannot cancel the hyperbolic wall core. A constant term \(c_N=O(N\eta)\) is retained exactly in (25); it produces at most an \(O(N\eta)\) change in logarithmic modulus. The conclusion applies to the specified completed core, not to the entire wall contribution of the original index.

## Remaining obstruction

The exact elliptic modular correction also contains terms of the form

\[
\sum_j x_j B_j(z),
\tag{27}
\]

where the \(B_j\) are periodic. Such an insertion is not covered by the Laurent-polynomial identity or by (25). A Gaussian coordinate change alone changes the light gamma determinants and does not turn their ratio into a periodic function. The subsequent common-mass transport in [wall-transport.md](wall-transport.md) controls this term and gives an \(\exp[O(N\epsilon)]\) upper bound for the full completed insertion. It does not extend the nonvanishing conclusion (25) to that deformation. The finite-\(\tau\) compact-contour exterior must still be controlled before the completed-core result becomes an estimate on the actual elliptic wall sector. Neither a full-index lower bound nor an interior coefficient lower bound follows from this note.
