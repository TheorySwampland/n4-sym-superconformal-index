# A continuum Rényi bound for Gaussian displacement noise

A finite-mode Gaussian calculation can be passed to a local type-III CCR algebra with a uniform bound. The key is an operator-concavity property of the powered-vacuum covariance margin. It controls every finite symplectic compression by the same trace-class operator. Martingale convergence for sandwiched Rényi divergence then supplies the continuum statement without assuming that a formal determinant has a limit.

## Convention and statement

Let $K$ be the real Hilbert space of local one-particle test vectors completed in the vacuum covariance norm. Choose the Weyl convention

\[
W(f)W(g)=e^{-i\sigma(f,g)/2}W(f+g),
\qquad
\omega(W(f))=e^{-\|f\|_K^2/2}.
\tag{1}
\]

The real antisymmetric polarizer $D$ is defined by

\[
\sigma(f,g)=2(f,Dg)_K,
\qquad \|D\|\leq1.
\]

On the complexification $K_{\mathbb C}$ write $d=iD$, a self-adjoint contraction. The sign convention for $d$ will not matter below because all its scalar functions are even. Assume the symplectic form is nondegenerate and the reference has no pure one-mode summand; both hold for the factorial standard real subspace associated with a free-field ball.

Let $R\geq0$ be the added covariance relative to the vacuum metric, so that the compared centered quasifree state has characteristic function

\[
\rho(W(f))=
\exp\!\left[-\frac12(f,(I+R)f)_K\right].
\tag{2}
\]

For $0<\gamma<1$ set

\[
q=\frac1{1-\gamma},
\qquad
F_\gamma(x)=x\coth\!\bigl(\gamma\operatorname{artanh}x\bigr)-1,
\quad -1<x<1,
\tag{3}
\]

with $F_\gamma(0)=(1-\gamma)/\gamma$ and $F_\gamma(\pm1)=0$ by continuous extension. Define the positive weighted-noise operator, initially as a quadratic form,

\[
T_\gamma=F_\gamma(d)^{-1/2}R F_\gamma(d)^{-1/2}.
\tag{4}
\]

All determinants and traces below use the underlying real covariance Hilbert space. Equivalently one can complexify that real space: its complex trace equals the real trace. This convention is different from taking a trace on only one positive-frequency half of a doubled Araki–Woods representation; such a half-space trace can introduce a factor of two.

**Theorem.** If $T_\gamma$ extends to a positive trace-class operator and $\|T_\gamma\|<1$, then the state (2) is normal on the vacuum local von Neumann algebra and

\[
\boxed{
\widetilde D_q(\rho\Vert\omega)
\leq-\frac1{2\gamma}\log\det_K(I-T_\gamma)
\leq\frac{\operatorname{Tr}_K T_\gamma}
{2\gamma(1-\|T_\gamma\|)}.
}
\tag{5}
\]

In particular, if $\operatorname{Tr}T_\gamma\leq C\gamma$ and $C\gamma\leq1/2$, then

\[
\boxed{\widetilde D_{1/(1-\gamma)}(\rho\Vert\omega)\leq C.}
\tag{6}
\]

The theorem is a genuine quantum Gaussian statement. It is not obtained by identifying the field with a commuting Gaussian variable; only the added displacement noise is classical.

## Finite-mode displacement calculation

For one canonical oscillator put $\sigma_t=(1-e^{-t})e^{-tN}$ with $t>0$, and let $D(\alpha)$ be its displacement operator. Its physical quadrature covariance is $V_t=\frac12\coth(t/2)I_2$. Set $\rho_\alpha=D(\alpha)\sigma_tD(\alpha)^*$, where the mean vector has squared Euclidean length $|m|^2=2|\alpha|^2$.

A direct Weyl-algebra computation gives

\[
\sigma_t^{-\gamma/2}\rho_\alpha\sigma_t^{-\gamma/2}
=e^{b_\gamma(t,\alpha)}
D(\alpha')\sigma_t^{1/q}D(\alpha')^*,
\tag{7}
\]

where

\[
\alpha'=\alpha\frac{\sinh(t/2)}{\sinh((1-\gamma)t/2)},
\qquad
b_\gamma(t,\alpha)=
2|\alpha|^2
\frac{\sinh(t/2)\sinh(\gamma t/2)}
{\sinh((1-\gamma)t/2)}.
\tag{8}
\]

To check the scalar, commute the inverse powers of $e^{-tN}$ through the two displacement exponentials, use their scalar commutator, and compare with the displaced Gaussian at inverse temperature $(1-\gamma)t$. Taking the Schatten $q$ norm in (7), the remaining factor has norm one. With $x=\tanh(t/2)$, algebra gives

\[
b_\gamma(t,\alpha)
=\frac12 m^T V_t^{-1}F_\gamma(x)^{-1}m.
\tag{9}
\]

Williamson diagonalization proves the same formula for any finite nondegenerate symplectic space. In coordinates orthonormal for the vacuum covariance metric, a coherent mean represented by $z$ therefore satisfies

\[
\left\|\sigma^{-\gamma/2}\rho_z\sigma^{-\gamma/2}\right\|_q
=\exp\!\left[\frac12(z,F_\gamma(d)^{-1}z)_K\right].
\tag{10}
\]

The finite Gaussian formula also follows from [Seshadreesan, Lami and Wilde, arXiv:1706.09885, Theorem 22, equation (314)](https://arxiv.org/html/1706.09885#S6): set the two covariance matrices equal and retain the displacement. Their covariance convention is twice $V_t$, which accounts for the $1/2$ in (9)–(10). No general infinite-mode determinant theorem is imported from that source.

Now let $z$ be a centered classical Gaussian vector with covariance $R$, and average $\rho_z$. Characteristic functions show that the mixture is exactly the Gaussian state with covariance $I+R$. The triangle inequality for the Schatten norm and the Gaussian quadratic-exponential integral give

\[
\begin{aligned}
\left\|\sigma^{-\gamma/2}\rho\sigma^{-\gamma/2}\right\|_q
&\leq\mathbb E_z
\left\|\sigma^{-\gamma/2}\rho_z\sigma^{-\gamma/2}\right\|_q\\
&\leq\mathbb E_z\exp\!\left[\frac12(z,F_\gamma(d)^{-1}z)\right]\\
&=\det(I-T_\gamma)^{-1/2},
\end{aligned}
\tag{11}
\]

provided $\|T_\gamma\|<1$. Since $\widetilde D_q=(1/\gamma)\log\|\sigma^{-\gamma/2}\rho\sigma^{-\gamma/2}\|_q$, this proves (5) in finite dimension. A Gaussian classical center, if present in a finite CCR algebra, has the same formula by the $x\to0$ limit; it is not needed when the finite subspaces below are chosen symplectically nondegenerate.

## The covariance margin is operator concave

For $0<\gamma<1$ define

\[
r_\gamma(t)=\frac{t^\gamma-1}{t-1},
\qquad
m_\gamma(t)=\frac\gamma{1-\gamma}
\left[r_\gamma(t)^{-1}-1\right]
=\frac\gamma{1-\gamma}\frac{t-t^\gamma}{t^\gamma-1}.
\tag{12}
\]

The integral identity

\[
r_\gamma(t)=\frac{\sin(\pi\gamma)}\pi
\int_0^\infty
\frac{\lambda^\gamma}{(\lambda+t)(\lambda+1)}\,d\lambda
\tag{13}
\]

shows directly that $r_\gamma$ is positive and operator monotone decreasing: each resolvent $(\lambda+t)^{-1}$ has that property. Inversion reverses operator order. Thus $m_\gamma$ is operator monotone increasing. It is positive on $(0,\infty)$ and $m_\gamma(1)=1$.

Consequently $m_\gamma$ represents a Kubo–Ando operator mean, whose perspective

\[
M_\gamma(A,B)=A^{1/2}
 m_\gamma(A^{-1/2}BA^{-1/2})A^{1/2}
\tag{14}
\]

is jointly operator concave. These are the defining representation and concavity results of [Kubo and Ando, *Means of positive linear operators*](https://doi.org/10.1007/BF01371042). In the present special case, scalar algebra gives

\[
F_\gamma(x)
=\frac{1-\gamma}{\gamma}
M_\gamma(1+x,1-x).
\tag{15}
\]

Applying joint concavity to the affine pair $(I+d,I-d)$ proves that $F_\gamma$ is operator concave on $[-1,1]$. Its endpoint values are understood by continuity. In particular,

\[
0\leq F_\gamma(d)\leq F_\gamma(0)I
=\frac{1-\gamma}{\gamma}I.
\tag{16}
\]

For an isometric inclusion $V:K_0\hookrightarrow K$ of a finite real subspace, complexified when applying functional calculus, the compression form of Jensen's inequality gives

\[
\boxed{
F_\gamma(V^*dV)\geq V^*F_\gamma(d)V.
}
\tag{17}
\]

The compression inequality is also an immediate consequence of the transformer inequality for operator means. For a primary proof of the general Jensen formulation see [Hansen and Pedersen, arXiv:math/0204049, Theorem 2.1](https://arxiv.org/html/math/0204049#S2). Equation (13) supplies the needed operator-mean membership in this application, rather than relying on scalar concavity alone.

## Uniform control of every finite CCR restriction

The reference restricted to $K_0$ has polarizer $d_0=V^*dV$ and the added covariance is $R_0=V^*RV$. Define

\[
F=F_\gamma(d),\qquad F_0=F_\gamma(d_0),\qquad
C=F_0^{-1/2}V^*F^{1/2}.
\]

The finite reference is faithful because it contains no pure oscillator mode, so $F_0>0$. Equation (17) gives

\[
CC^*=F_0^{-1/2}V^*F V F_0^{-1/2}\leq I.
\tag{18}
\]

Using the quadratic-form factorization $R=F^{1/2}T_\gamma F^{1/2}$, one obtains

\[
\boxed{
T_{\gamma,0}=F_0^{-1/2}R_0F_0^{-1/2}
=C T_\gamma C^*.
}
\tag{19}
\]

Hence $\|T_{\gamma,0}\|\leq\|T_\gamma\|$, and the eigenvalues of the finite positive operator $T_{\gamma,0}$ are termwise bounded by those of $T_\gamma$. Equivalently, apply singular-value monotonicity to $CT_\gamma^{1/2}$. Therefore

\[
-\log\det(I-T_{\gamma,0})
\leq-\log\det(I-T_\gamma).
\tag{20}
\]

The same inequality follows by expanding the logarithm and using the Schatten contraction bounds on every positive power. Equations (11) and (20) give one finite bound for the divergence on every finite symplectic subspace. No assumption that the modular generator commutes with a finite-rank projection has been made.

## Normality and passage to the local algebra

First, the weighted trace hypothesis itself implies ordinary trace-class added covariance. From (16) and $R=F^{1/2}T_\gamma F^{1/2}$,

\[
\operatorname{Tr}R\leq\frac{1-\gamma}{\gamma}\operatorname{Tr}T_\gamma<\infty.
\tag{21}
\]

There is therefore a centered Gaussian probability measure on the real Hilbert space $K$ with covariance $R$. For each sample $z\in K$, the shifted state

\[
\omega_z(W(f))=e^{i(z,f)_K}\omega(W(f))
\]

is normal in the vacuum local representation. To see this concretely, embed $K$ as the standard real subspace of the global one-particle complex Hilbert space. A coherent vector with displacement proportional to $iz$ produces exactly the real-linear mean $(z,f)_K$; in convention (1) the proportionality has modulus $1/2$, with its sign fixed by the Weyl conjugation convention. Thus $\omega_z$ is the restriction of a global normal coherent-vector state. The map from $z$ to that vector is continuous, so integrating these states against the Gaussian measure gives a normal state on the local algebra. Its Weyl characteristic function is exactly (2). This proves the normality needed for the next theorem; it is not an extra local-equivalence assumption.

Choose the directed family of finite-dimensional, symplectically nondegenerate real subspaces of $K$. Nondegeneracy of the full symplectic form permits any finite set of vectors to be extended to such a subspace by adding finitely many conjugate partners. Consequently these subspaces form a cofinal directed family, and their Weyl von Neumann algebras $\mathcal M_0$ increase to generate the full local algebra $\mathcal M$.

The vacuum vector makes $\mathcal M$ $\sigma$-finite. [Hiai and Mosonyi, arXiv:2110.07320v2, Theorem 3.1](https://arxiv.org/html/2110.07320#S3.SS1) proves, for an increasing generating family of von Neumann subalgebras and normal states,

\[
\widetilde D_q^{\mathcal M}(\rho\Vert\omega)
=\sup_{\mathcal M_0}
\widetilde D_q^{\mathcal M_0}(\rho\Vert\omega),
\qquad q>1.
\tag{22}
\]

This theorem concerns the actual restrictions of the two states. Together with the uniform bounds (11) and (20), it proves the first inequality in (5). The second follows from $-\log(1-x)\leq x/(1-r)$ for $0\leq x\leq r<1$. This completes the continuum argument.

## Additivity and the remaining field estimate

For $m$ independent identical scalar fields, the reference and compared states are tensor products, and the real covariance operators are direct sums. Hence

\[
T_\gamma^{(m)}=\bigoplus_{a=1}^mT_\gamma^{(1)},
\qquad
\|T_\gamma^{(m)}\|=\|T_\gamma^{(1)}\|,
\qquad
-\log\det(I-T_\gamma^{(m)})
=m\bigl[-\log\det(I-T_\gamma^{(1)})\bigr].
\tag{23}
\]

The allowed Rényi interval therefore does not shrink with the number of independent species, while the upper bound is additive. A trace estimate $\operatorname{Tr}T_\gamma^{(1)}\leq C\gamma$ valid on a fixed interval immediately yields $\widetilde D_q^{(m)}\leq mC$ there. It is essential to use the one-species operator norm or the direct-sum structure in choosing the interval; imposing $mC\gamma\leq1/2$ would introduce an unnecessary species-dependent restriction.

This note proves the Gaussian functional-analytic implication. The actual weighted covariance estimate (4), including the correct real-space trace normalization, is established for the four-dimensional free thermal scalar in [free-local-renyi-upper.md](free-local-renyi-upper.md). For interacting SYM, the exact Gaussian displacement representation (2) is unavailable; transferring (5) would require a proved non-Gaussian comparison that controls the relevant local weighted $L^q$ norm or an appropriate mixture by states with established coherent-type norm bounds. A bound on ordinary relative entropy or the vacuum modular energy alone is not such a comparison.
