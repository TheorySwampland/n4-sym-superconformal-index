# A signed Gaussian Petz margin and its compression

The finite-mode Gaussian inverse-trace theorem gives a useful criterion for a signed covariance comparison. It includes changes in squeezing and does not require one covariance to dominate the other. The powered covariance function also has an operator-convexity property for orders between one and two. This yields a compression theorem for the positive convergence margin. Uniform control of the normalized determinant is still a separate requirement, so these facts alone do not settle the fixed-region continuum collar problem.

The operator-convexity and compression arguments below are derivations in this research unit and remain subject to independent review.

## What the Gaussian trace theorem states

For a faithful centered Gaussian density matrix $\rho$ on finitely many oscillators, let $V_\rho(u)$ be the covariance of $\rho^u/\operatorname{Tr}\rho^u$, for $u>0$. Fix $q>1$ and put

\[
M_q=V_\sigma(q-1)-V_\sigma(q)>0,
\qquad
T_q=M_q^{-1/2}
\bigl[V_\rho(q)-V_\sigma(q)\bigr]M_q^{-1/2}.
\tag{1}
\]

The matrix $T_q$ is self-adjoint but can have either sign. [Seshadreesan, Lami and Wilde, arXiv:1706.09885v2, Theorem 19](https://arxiv.org/html/1706.09885v2#S4) proves finiteness and a Gaussian formula under

\[
V_\sigma(q-1)>V_\rho(q),
\quad\text{equivalently}\quad I-T_q>0.
\tag{2}
\]

Dividing their formula by the same formula at $\rho=\sigma$ cancels every reference-only determinant and gives

\[
\boxed{
\operatorname{Tr}\rho^q\sigma^{1-q}
=\frac{\operatorname{Tr}\rho^q}{\operatorname{Tr}\sigma^q}
\det(I-T_q)^{-1/2}.
}
\tag{3}
\]

Equation (3) is independent of whether quadrature covariance is normalized so that the vacuum is $I$ or $I/2$, provided the same convention is used throughout. The normalization ratio on its right is essential.

The cited theorem gives a **sufficient** condition. The authors explicitly leave necessity of (2) open in their conclusion. It should not be described as an if-and-only-if characterization for general noncommuting Gaussian pairs. The oscillator Hilbert space is infinite dimensional, but the phase space in that theorem has a finite number of modes; it is not an infinite-mode CCR Fredholm theorem.

For later use, if $T_q$ is trace class and $T_q\leq\eta I$ with $\eta<1$, the elementary spectral inequality gives

\[
-\log\det(I-T_q)
\leq\frac{\operatorname{Tr}(T_q)_+}{1-\eta}.
\tag{4}
\]

Negative eigenvalues improve this upper bound. A uniform upper bound for the logarithm of the power-trace ratio in (3), together with (4), would bound the Petz divergence and hence the sandwiched divergence. Mere finiteness of each finite-mode determinant is insufficient for a continuum conclusion.

For an increasing family of finite restrictions, a full trace-class limiting $T_q$ is a convenient Fredholm formulation, but it is not necessary for the upper-bound argument: a uniform bound on $\operatorname{Tr}(T_{q,j})_+$, together with $T_{q,j}\leq\eta I$ and a uniform upper power-trace-ratio bound, suffices directly at every finite stage. The complete finite-restriction criterion and its normalization estimate are developed in [signed-gaussian-renyi.md](signed-gaussian-renyi.md).

## A useful operator-convex function

Define

\[
f_u(x)=x\coth\!\bigl(u\operatorname{artanh}x\bigr),
\qquad -1<x<1,
\qquad f_u(0)=u^{-1}.
\tag{5}
\]

For $0<u<1$, the operator concavity of $f_u$ follows from the Kubo–Ando representation in [quasifree-renyi-continuum.md](quasifree-renyi-continuum.md). The complementary fact is

\[
\boxed{f_q\text{ is operator convex on }[-1,1]
\quad\text{for }1<q\leq2.}
\tag{6}
\]

Here is a direct positive-resolvent proof. For $1<q<2$ and $t>1$, set

\[
w_q(t)=
\frac{-\sin(\pi q)}{
\pi\left[
\cosh\!\left(q\log\frac{t+1}{t-1}\right)
-\cos(\pi q)\right]}>0.
\tag{7}
\]

Then

\[
\boxed{
f_q(x)=\frac1q+
2\int_1^\infty w_q(t)\frac{x^2}{t^2-x^2}\,dt.
}
\tag{8}
\]

To verify the representation, put

\[
g_q(z)=\frac{f_q(z)-1/q}{z}
=\coth(q\operatorname{artanh}z)-\frac1{qz}.
\]

The singularity at zero is removable. On the upper half-plane the principal $\operatorname{artanh}$ has imaginary part between zero and $\pi/2$. Thus $\sinh(q\operatorname{artanh}z)$ has no zero there for $1<q<2$. The boundary imaginary part of $g_q$ vanishes on $(-1,1)$ and equals $\pi w_q(|t|)$ on the two outer real intervals. Also $g_q(iy)\to-i\cot(\pi q/2)$ as $y\to\infty$, with positive imaginary part. The harmonic maximum principle makes $g_q$ a Pick function. Its Herglotz measure has the displayed density, is even, and has no atoms at $\pm1$; its linear coefficient is zero because $g_q(iy)/(iy)\to0$. Pairing the positive and negative halves of the measure gives (8).

For each $t>1$,

\[
\frac{x^2}{t^2-x^2}
=\frac t2\bigl[(t-x)^{-1}+(t+x)^{-1}\bigr]-1.
\tag{9}
\]

Both resolvents are operator convex on $(-t,t)$. Equation (8) is a positive integral of these functions, proving (6) for $q<2$. Endpoint values at $x=\pm1$ follow by monotone convergence of the positive integrand. At $q=2$, the identity $f_2(x)=(1+x^2)/2$ proves the claim directly. As a normalization check, the scalar integral (8) was evaluated at three pairs $(q,x)$ spanning $1<q<2$ and agreed with (5) to numerical precision; the proof is the analytic representation above.

Consequently the reference margin

\[
m_q(d)=f_{q-1}(d)-f_q(d)
\tag{10}
\]

is operator concave for $1<q\leq2$. It is positive on $(-1,1)$ but vanishes as the modular spectral parameter approaches a pure mode. Positivity is not a uniform lower bound.

## Compression of the full convergence gap

Use the reference covariance to complete the real test space to a Hilbert space $K$. On its complexification let $d$ be the reference self-adjoint polarizer, so $-I\leq d\leq I$. Write $B>0$ for the compared covariance relative to that metric. Physicality means that

\[
d_B=B^{-1/2}dB^{-1/2}
\]

is also a self-adjoint contraction. The powered compared covariance, expressed in the reference metric, is the perspective

\[
P_q(B,d)=B^{1/2}f_q(d_B)B^{1/2}.
\tag{11}
\]

On a finite symplectic subspace this is precisely the normalized $q$th-power covariance in (1). In the continuum, (11) is defined by one-particle functional calculus; it does not assert the existence of a normalized power of a type-III density matrix.

Let $V:K_0\to K$ be an isometric inclusion of a finite real symplectic subspace, and set $B_0=V^*BV$, $d_0=V^*dV$. The operator

\[
C=B^{1/2}V B_0^{-1/2}
\]

is an isometry, and $C^*d_BC=B_0^{-1/2}d_0B_0^{-1/2}$. Operator Jensen applied to (6) gives

\[
\boxed{
P_q(B_0,d_0)\leq V^*P_q(B,d)V.
}
\tag{12}
\]

The general compression form of Jensen is [Hansen and Pedersen, arXiv:math/0204049, Theorem 2.1](https://arxiv.org/html/math/0204049#S2). Concavity of $f_{q-1}$ gives the opposite inequality for the reference inverse-power covariance. Subtracting these two compatible inequalities yields

\[
\boxed{
f_{q-1}(d_0)-P_q(B_0,d_0)
\geq V^*\bigl[f_{q-1}(d)-P_q(B,d)\bigr]V.
}
\tag{13}
\]

Thus a positive full one-particle convergence gap gives the sufficient finite-mode domain condition on every restriction. If the full gap is strictly positive as a quadratic form, its compression to each finite-dimensional subspace is positive definite.

This does **not** prove a uniform determinant bound. The finite reference margin is

\[
m_q(d_0)=f_{q-1}(d_0)-f_q(d_0),
\]

which itself has a Jensen defect relative to $V^*m_q(d)V$. The numerator of the normalized perturbation in (1) has a different defect. Subtracting two operator-convex compression inequalities does not give an order bound for their difference. Consequently a trace bound for a formal full-space normalized perturbation cannot be passed to all finite restrictions by (13) alone. Controlling that normalized difference, or establishing a compatible Fredholm formula with its power-trace cancellation, remains necessary.

## Scope of the other primary results

[Araki and Yamagami, *On Quasi-equivalence of Quasifree States of the Canonical Commutation Relations*](https://doi.org/10.2977/PRIMS/1195183576) characterize quasi-equivalence by agreement of covariance topologies and a Hilbert–Schmidt difference of square-root two-point operators. This establishes a representation comparison, not a finite interval of Rényi orders above one. It does not estimate the inverse modular weights in (1).

[Androulakis and John, arXiv:2303.03380v2, Theorems 3.1 and 3.9](https://arxiv.org/html/2303.03380v2#S3) determine the exact Petz finiteness interval for finite products of thermal states and their displacements. Their result proves necessity in that special class. A general signed squeezing comparison between two regional Gaussian marginals is outside that common-mode thermal form.

[Bhat, John and Srinivasan, arXiv:1804.05049v2, Theorem 3.17](https://arxiv.org/html/1804.05049v2#S3) characterize covariance operators of normal Gaussian density matrices on a fixed bosonic Fock space. The theorem includes Hilbert–Schmidt and trace-class conditions. It is useful for type-I infinite-mode preparations, but a local type-III CCR restriction is not thereby represented by a thermal density matrix on that same mode tensor product.

No primary result located in this source pass supplies a uniform signed-covariance Fredholm bound for the infinite-volume thermal state versus a Dirichlet-collar thermal state on a fixed continuum inner region. The new compression lemma (13) is a positive domain result toward that problem; it neither proves nor disproves sufficiency of a positive physical collar.
