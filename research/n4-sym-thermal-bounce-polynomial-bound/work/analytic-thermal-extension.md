# Exact local thermality excludes exponential energy moments

For the free massless scalar in four-dimensional Minkowski space, no globally normal state with a positive exponential moment of the Minkowski Hamiltonian can agree exactly with the ordinary thermal state on a nonempty ball. This obstruction does not require any condition on the exterior state. It therefore excludes a broader preparation strategy than the exactly localized construction treated in [split-collar-renyi.md](split-collar-renyi.md).

The proof uses bounded Weyl operators, spatial translation analyticity, and an explicit vacuum limit at spatial infinity. No point-field product, Gaussian assumption on the candidate state, or inverse local density matrix is needed. The conclusion is an obstruction to transferring the [full Minkowski heat-map estimate](bosonic-ou-transfer.md) through an exact global extension; it is consistent with the direct [finite local thermal Rényi bound](free-local-renyi-upper.md).

## Statement

Let

\[
\mathfrak h=L^2(\mathbb R^3,d^3k),\qquad
\mathcal H=\mathcal F_s(\mathfrak h),\qquad
H=d\Gamma(\omega),\qquad \omega(k)=|k|,
\]

and let $\omega_0$ and $\omega_\beta$, $0<\beta<\infty$, denote the vacuum and translation-invariant ordinary thermal states. Write $\mathcal A(B_R)$ for the algebra of the causal completion of a ball of radius $R>0$. If a density operator $\rho$ on $\mathcal H$ satisfies

\[
\operatorname{Tr}(\rho A)=\omega_\beta(A)
\quad\text{for every }A\in\mathcal A(B_R),
\tag{1}
\]

then

\[
\boxed{\operatorname{Tr}\rho e^{2bH}=\infty
\quad\text{for every }b>0.}
\tag{2}
\]

Here the trace of the unbounded positive observable is its usual extended positive expectation. The same statement holds for every finite positive number of independent scalar species, by using a Weyl operator of one species.

## Translation analyticity

Suppose, toward a contradiction, that

\[
M_b:=\operatorname{Tr}\rho e^{2bH}<\infty.
\tag{3}
\]

There is a positive trace-class operator $T$ with

\[
\rho=e^{-bH}Te^{-bH},\qquad \operatorname{Tr}T=M_b.
\tag{4}
\]

To define it without an unbounded cyclic-trace manipulation, diagonalize $\rho=\sum_j\lambda_j|\psi_j\rangle\langle\psi_j|$. Equation (3) says $\sum_j\lambda_j\|e^{bH}\psi_j\|^2<\infty$. Hence

\[
T=\sum_j\lambda_j
|e^{bH}\psi_j\rangle\langle e^{bH}\psi_j|
\]

converges in trace norm and gives (4).

Let $P=d\Gamma(k)$ be the total spatial momentum and choose the translation convention $U(x)=e^{iP\cdot x}$, $\alpha_x(A)=U(x)AU(x)^*$. The joint spectrum obeys $|P|\leq H$. For $z\in\mathbb C^3$ with $|\operatorname{Im}z|<b$, define directly by joint spectral calculus

\[
L(z)=e^{-bH+iP\cdot z},\qquad
R(z)=e^{-bH-iP\cdot z}.
\tag{5}
\]

Both operators have norm at most one. They are holomorphic in operator norm on this tube: on every smaller closed tube the derivatives are bounded by the finite quantities $\sup_{E\geq0}E^n e^{-\delta E}$ for some $\delta>0$. These are bounded spectral functions; no separately unbounded complex-translation operator is being multiplied into an arbitrary observable.

Consequently, for every bounded $A$, the scalar function

\[
F_A(z)=\operatorname{Tr}[T L(z)A R(z)]
\tag{6}
\]

is holomorphic on the tube and satisfies

\[
|F_A(z)|\leq M_b\|A\|,
\qquad
F_A(x)=\operatorname{Tr}(\rho\alpha_x(A)),
\quad x\in\mathbb R^3.
\tag{7}
\]

The second identity uses only cyclicity for trace-class and bounded factors in (4)–(6).

Choose a Weyl operator $A=W(f)$ localized strictly inside $B_R$. Its sufficiently small real spatial translates also belong to $\mathcal A(B_R)$. Equations (1) and spatial translation invariance of the thermal state therefore give

\[
F_{W(f)}(x)=\omega_\beta(W(f))
\quad\text{for }|x|<\varepsilon
\tag{8}
\]

for some $\varepsilon>0$. Analyticity implies

\[
F_{W(f)}(x)=\omega_\beta(W(f))
\quad\text{for every }x\in\mathbb R^3.
\tag{9}
\]

For example, restrict (6) to the complex line $z=\zeta v$ for any real unit vector $v$. The one-variable identity theorem on $|\operatorname{Im}\zeta|<b$ extends (8) along that entire real line. This proves (9) in every direction.

## The normal-state limit at spatial infinity

Use the Weyl convention $\omega_0(W(f))=e^{-\|f\|^2/2}$. One-particle translation acts by

\[
f_x(k)=e^{ik\cdot x}f(k),\qquad
\alpha_x(W(f))=W(f_x).
\tag{10}
\]

For every $g\in\mathfrak h$, the product $\overline{g(k)}f(k)$ is integrable. The Riemann–Lebesgue lemma thus gives $f_x\rightharpoonup0$ as $|x|\to\infty$, while $\|f_x\|=\|f\|$. If $\operatorname{Exp}(h)=\bigoplus_{n\geq0}h^{\otimes n}/\sqrt{n!}$ is an unnormalized exponential vector and the complex inner product is linear in its second entry, then

\[
\langle\operatorname{Exp}(h),W(f_x)\operatorname{Exp}(g)\rangle
=\exp\left[-\frac{\|f\|^2}{2}
+i\langle h,f_x\rangle+i\langle f_x,g\rangle
+\langle h,g\rangle\right].
\tag{11}
\]

The terms linear in $f_x$ tend to zero. Exponential vectors have dense linear span and $\|W(f_x)\|=1$, so (11) proves

\[
W(f_x)\longrightarrow \omega_0(W(f))I
\quad\text{in the weak operator topology}.
\tag{12}
\]

Uniform boundedness and finite-rank approximation of a trace-class operator then imply, for every density operator $\rho$,

\[
\lim_{|x|\to\infty}\operatorname{Tr}(\rho W(f_x))
=\omega_0(W(f)).
\tag{13}
\]

This step needs global normality but no energy bound and no exterior localization. Combining (9) with (13) forces

\[
\omega_\beta(W(f))=\omega_0(W(f)).
\tag{14}
\]

## The thermal contradiction

The ordinary quasifree thermal state has

\[
\omega_\beta(W(f))
=\exp\left[-\frac12\|f\|^2
-\langle f,n_\beta(\omega)f\rangle\right],
\qquad
n_\beta(\omega)=\frac1{e^{\beta\omega}-1}.
\tag{15}
\]

The primary general formula, including the massless form-domain condition, is [Gérard–Jäkel, arXiv:math-ph/0307053, section 4.1, Eq. (4.1)](https://arxiv.org/html/math-ph/0307053#S4.SS1). Their Weyl normalization has vacuum exponent $-\|x\|^2/4$; setting $x=\sqrt2f$ gives (15). The application here is the three-dimensional massless one-particle space specified above.

Take a nonzero real $g\in C_c^\infty(B_r)$, $r<R$, and let $f(k)$ be the time-zero field vector proportional to $\widehat g(k)/\sqrt{2|k|}$. Then $W(f)$ is localized in $B_r$. Moreover,

\[
0<\langle f,n_\beta(\omega)f\rangle<\infty.
\tag{16}
\]

At small momentum, the integrand is of order $|k|^{-2}|\widehat g(k)|^2$, which is locally integrable in $d^3k$; at large momentum, the thermal factor decays exponentially. Strict positivity follows because $g\neq0$ and $n_\beta(|k|)>0$ almost everywhere. Equations (15)–(16) contradict (14). This proves (2).

## Consequence for a heat-map transfer

The result applies to arbitrary global normal extensions, including mixed, squeezed, and non-Gaussian states. Every exact extension of the local thermal state has infinite cost in the global positive exponential-energy norm at every $b>0$. Choosing a smaller but nonempty ball or a smaller positive $b$ at each rank does not change this conclusion.

In particular, the heat-map theorem cannot yield the actual local thermal bound simply by choosing a more favorable exact global extension and applying its exponential-energy estimate. An approximate preparation needs a separate quantitative local comparison. Such a construction is completed for the free scalar in [analytic-thermal-preparation.md](analytic-thermal-preparation.md): global normal Gaussian preparations have a finite exponential-energy budget and converge to the actual local thermal state in sandwiched Rényi divergence. The present no-go theorem itself gives no lower bound on the cost as that approximation error tends to zero.

There is no conflict with local normality of the thermal state or with its finite near-one local Rényi divergence. Those are properties of the local restriction; the additional global positive exponential-energy moment is what is impossible. The proof is specific enough to establish the free four-dimensional statement in full, while the next observation identifies its broader assumptions.

## Conditional extension beyond the free field

The same argument works for a translation-covariant local theory whenever $|P|\leq H$ and a bounded local observable $A$ satisfies

\[
\alpha_x(A)\longrightarrow\omega_0(A)I
\quad\text{weakly along a spacelike ray},
\qquad
\omega_\beta(A)\neq\omega_0(A).
\tag{17}
\]

Under vacuum spacelike clustering, locality, and cyclicity of the vacuum for the quasilocal algebra, the first property follows directly. For local $B$ and $C$, sufficiently distant $\alpha_x(A)$ commutes with $C$, and hence

\[
\langle B\Omega,\alpha_x(A)C\Omega\rangle
=\omega_0(B^*C\alpha_x(A))
\longrightarrow\omega_0(B^*C)\omega_0(A).
\]

Density and boundedness then give the weak limit in (17). A spatially homogeneous state that differs locally from the vacuum cannot have an exact local extension satisfying (3) in such a vacuum representation. This conditional statement is not a construction of the interacting SYM thermal state or a proof of the thermal-bounce bound. The no-go argument above is a new derivation in this research unit and remains subject to independent mathematical review.
