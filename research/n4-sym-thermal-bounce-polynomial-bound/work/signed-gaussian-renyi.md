# A signed Gaussian criterion for a continuum collar

The full-region collar problem can be reduced to a normalized Gaussian determinant with a signed covariance perturbation. The reference normalization can be controlled without a cost proportional to the number of modes. The remaining ultraviolet estimate is a trace bound on the positive part of a perturbation weighted by the reference's modular purity margin. Ordinary covariance comparability and smoothness do not themselves supply that estimate.

This note gives the exact finite-mode reduction, a dimension-independent bound on its normalization factor, and a sufficient continuum criterion using actual finite CCR restrictions. It does not prove the required weighted estimate for the Dirichlet collar geometry. Its new derivations remain subject to independent review.

## Finite-mode normalized identity

Use physical quadrature covariances with vacuum value $I/2$. For a faithful centered Gaussian state $\eta$ with covariance $V_\eta$, let $V_\eta(u)$ be the covariance of its normalized positive power $\eta^u/\operatorname{Tr}\eta^u$, for $u>0$. Fix

\[
1<q\leq2,\qquad \epsilon=q-1.
\]

Define

\[
M_q=V_\sigma(\epsilon)-V_\sigma(q)>0,
\qquad
T_q=M_q^{-1/2}
\bigl[V_\rho(q)-V_\sigma(q)\bigr]M_q^{-1/2}.
\tag{1}
\]

The matrix $T_q$ is self-adjoint and may have either sign. The sufficient convergence condition is $I-T_q>0$. Under that condition,

\[
\boxed{
\operatorname{Tr}\rho^q\sigma^{1-q}
=\frac{\operatorname{Tr}\rho^q}{\operatorname{Tr}\sigma^q}
\det(I-T_q)^{-1/2}.
}
\tag{2}
\]

The determinant runs over the real quadrature space, with two coordinates per oscillator. Equation (2) follows by applying the inverse-Gaussian trace formula to $\rho^q$ and $\sigma^{1-q}$ and dividing by the same formula at $\rho=\sigma$. Thus the matched-reference determinant cancels before any limit is taken. The primary formula is [Seshadreesan, Lami and Wilde, arXiv:1706.09885v2, Theorem 19](https://arxiv.org/html/1706.09885#S4); its covariance convention is twice the one used here. [signed-gaussian-source.md](signed-gaussian-source.md) records the normalization and source scope.

That source establishes the covariance condition as sufficient and explicitly leaves its general necessity open. Failure of $I-T_q>0$ must therefore not be promoted to a proof of divergent sandwiched Rényi divergence. Even a genuine divergence of the Petz quantity would not imply divergence of the smaller sandwiched quantity.

The advantage of (2) is that both the signed perturbation and the normalization cancellation remain visible. Bounding each oscillator separately by a fixed constant would lose this cancellation as the number of modes increases.

## Reference covariance coordinates

Normalize the real one-particle metric by the covariance of $\sigma$. Write the compared covariance as

\[
B=I+R>0,
\]

and let $d=iD$ be the self-adjoint contraction on the complexification of this real space corresponding to the reference symplectic polarizer. Physicality means $B\pm d\geq0$. The compared state's polarizer, in its own normalized covariance metric, is unitarily equivalent to

\[
d_\rho=B^{-1/2}dB^{-1/2},\qquad \|d_\rho\|\leq1.
\tag{3}
\]

The following functions are even, with continuous values at zero:

\[
f_u(x)=x\coth(u\operatorname{artanh}x),
\qquad f_u(0)=1/u,
\qquad
P_u(B,d)=B^{1/2}f_u(B^{-1/2}dB^{-1/2})B^{1/2}.
\tag{4}
\]

In these coordinates, the reference powered covariance is $f_u(d)$ and the compared powered covariance is $P_u(B,d)$. Consequently (1) becomes

\[
m_q(d)=f_\epsilon(d)-f_q(d),
\qquad
T_q=m_q(d)^{-1/2}
\bigl[P_q(B,d)-f_q(d)\bigr]m_q(d)^{-1/2}.
\tag{5}
\]

The expressions concern finite-mode Gaussian restrictions at this stage. Their one-particle functions are meaningful in the continuum, but a formal normalized power of a type-III density matrix is not being asserted.

For a reference Williamson mode with inverse-temperature parameter $t$, $|d|=\tanh(t/2)$. Its margin obeys

\[
m_q(d)=d\bigl[\coth(\epsilon t/2)-\coth(qt/2)\bigr]
\sim2e^{-\epsilon t}\qquad(t\to\infty).
\tag{6}
\]

Thus near-pure reference modes amplify the signed powered-covariance difference by an exponential weight. A uniform lower bound on the mixing of one central oscillator does not control this full-region margin.

## A dimension-independent normalization bound

Assume $B\geq bI$ and put $b_0=\min\{1,b\}$. In finite dimension,

\[
\boxed{
\left|\log\frac{\operatorname{Tr}\rho^q}
{\operatorname{Tr}\sigma^q}\right|
\leq\frac{q}{4b_0}\|R\|_1,
\qquad1<q\leq2.
}
\tag{7}
\]

The trace norm is on the real covariance space, or equivalently its complexification. In particular, no smallest symplectic mixing margin and no number-of-modes factor appears.

Here is a direct proof. For a symplectic eigenvalue $\nu\geq1/2$, a Gaussian state's purity factor is

\[
\operatorname{Tr}\eta^q
=\prod_j\left[(\nu_j+1/2)^q-(\nu_j-1/2)^q\right]^{-1}.
\tag{8}
\]

Define

\[
g_q(x)=\frac{(1+x)^q-(1-x)^q}{2qx},
\qquad g_q(0)=1.
\tag{9}
\]

Using $\nu=1/(2|d|)$ in (8), and using
$\det|d_\rho|/\det|d|=(\det B)^{-1}$, gives the exact normalization identity

\[
\log\frac{\operatorname{Tr}\rho^q}{\operatorname{Tr}\sigma^q}
=-\frac{q-1}{2}\operatorname{Tr}\log B
-\frac12\operatorname{Tr}
\bigl[\log g_q(d_\rho)-\log g_q(d)\bigr].
\tag{10}
\]

Individual determinants of $d$ in this derivation are finite-mode quantities; equation (10) is the relative expression to retain in a limit.

For $1<q<2$, the binomial coefficients give

\[
g_q(x)=1-\sum_{n\geq1}a_nx^{2n},\quad a_n>0,
\qquad
\log g_q(x)=-\sum_{n\geq1}c_nx^{2n},\quad c_n\geq0.
\tag{11}
\]

The sums converge at $|x|=1$, since $g_q(1)=2^{q-1}/q>0$. Differentiating at one yields

\[
\sum_{n\geq1}2n c_n
=-\frac{g_q'(1)}{g_q(1)}=\frac{2-q}{2}.
\tag{12}
\]

For self-adjoint contractions $X,Y$, telescoping their powers therefore proves

\[
\|\log g_q(X)-\log g_q(Y)\|_1
\leq\frac{2-q}{2}\|X-Y\|_1.
\tag{13}
\]

At $q=2$, $g_2=1$ and the same statement holds with zero right side. The relative polarizer difference satisfies

\[
\|d_\rho-d\|_1\leq b_0^{-1}\|R\|_1.
\tag{14}
\]

Indeed, expand $B^{-1/2}dB^{-1/2}-d$ using $B^{-1/2}-I$, and use

\[
\|B^{-1/2}-I\|_1
\leq\frac{\|R\|_1}{\sqrt{b_0}(1+\sqrt{b_0})},
\qquad \|B^{-1/2}\|\leq b_0^{-1/2}.
\]

These estimates follow directly from the scalar spectral calculus of $B=I+R$. Also $|\operatorname{Tr}\log B|\leq b_0^{-1}\|R\|_1$. Substitution into (10) gives

\[
\frac{q-1}{2b_0}\|R\|_1
+\frac{2-q}{4b_0}\|R\|_1
=\frac q{4b_0}\|R\|_1,
\]

proving (7). The bound is for each fixed $q>1$; it is not claimed to be sharp as $q\downarrow1$.

## A sufficient continuum criterion

Let $\rho,\sigma$ be normal centered quasifree states on a CCR local von Neumann algebra generated by an increasing family of finite nondegenerate symplectic subspaces $K_j$. Suppose the relative covariance in the reference Hilbert metric is $B=I+R\geq bI$, with $R$ trace class. Let $\rho_j,\sigma_j$ be the actual restrictions. Form $T_{q,j}$ from their powered covariances as in (1) or (5).

Assume, at one fixed $q\in(1,2]$, that

\[
\boxed{
\lambda_{\max}(T_{q,j})\leq\eta<1,
\qquad
\operatorname{Tr}(T_{q,j})_+\leq L,
\qquad \text{uniformly in }j.
}
\tag{15}
\]

Then

\[
\boxed{
\widetilde D_q(\rho\Vert\sigma)
\leq\frac1{q-1}
\left[
\frac{q}{4b_0}\|R\|_1+
\frac{L}{2(1-\eta)}
\right]<\infty.
}
\tag{16}
\]

To see this, compress the relative covariance: $R_j$ has trace norm at most $\|R\|_1$, and $B_j\geq bI$. Equation (7) bounds every scalar prefactor in (2). For each finite matrix, the negative eigenvalues of $T_{q,j}$ only decrease $-\log\det(I-T_{q,j})$, while

\[
-\log\det(I-T_{q,j})
\leq\frac{\operatorname{Tr}(T_{q,j})_+}{1-\eta}.
\tag{17}
\]

Use (2), divide its logarithm by $q-1$, and apply $\widetilde D_q\leq D_q^{\mathrm P}$. Increasing-algebra convergence of sandwiched divergence then proves (16); the applicable primary result is [Hiai and Mosonyi, arXiv:2110.07320v2, Theorem 3.1 and Corollary 3.4](https://arxiv.org/html/2110.07320#S3.SS1). This passage uses the actual normal restrictions and a uniform bound, not a formal infinite-mode determinant.

An absolute trace bound $\|T_{q,j}\|_1\leq L$ is a stronger convenient sufficient condition. If a full operator $T_q$ is trace class, has spectrum below one, and the finite restrictions converge in the corresponding normalized trace norm, (2) can instead be expressed by a Fredholm determinant. Positivity of a formal full operator alone does not prove that convergence. The finite-restriction formulation (15) avoids importing it as an assumption.

For independent species, $R$ and every $T_{q,j}$ are direct sums. The spectral margin $\eta<1$ is unchanged, and the two trace budgets add. Thus (16) has the desired extensive species scaling whenever its one-species hypotheses hold.

## A useful domain condition before powering

There is a simpler sufficient test for the first condition in (15). Put

\[
F_\epsilon(d)=f_\epsilon(d)-I.
\]

If the signed relative covariance satisfies

\[
R\leq\zeta F_\epsilon(d),\qquad0\leq\zeta<1,
\qquad0<\epsilon<1,
\tag{18}
\]

then every finite symplectic restriction obeys

\[
\boxed{
T_{q,j}\leq
\bigl[\zeta+(1-\zeta)\epsilon^2\bigr]I<I.
}
\tag{19}
\]

The proof retains the sign of $R$. First $P_q(B,d)\leq B$ because the normalized positive power lowers each Williamson covariance. Hence

\[
P_q(B,d)-f_q(d)
\leq R+(I-f_q(d)).
\]

For $d=\tanh u$, scalar hyperbolic identities give

\[
\frac{1-f_q(d)}{f_\epsilon(d)-f_q(d)}
=\left[\frac{\sinh(\epsilon u)}{\sinh u}\right]^2
\leq\epsilon^2.
\tag{20}
\]

Combining (18)–(20), using $m_q=F_\epsilon+(I-f_q)$, proves (19) in finite dimension. For restrictions, the operator concavity of $F_\epsilon$ proved in [quasifree-renyi-continuum.md](quasifree-renyi-continuum.md) gives $F_\epsilon(d_j)\geq P_jF_\epsilon(d)P_j$, so (18) passes to them. Negative covariance components are allowed throughout.

This test does not prove the trace budget in (15). The crude bound (19) contains a multiple of the identity, whose trace grows with the number of modes. The cancellation in (2) still requires a quantitative trace estimate. The parameter in (18) is $\epsilon=q-1$; it must not be confused with the smaller sandwiched parameter $(q-1)/q$.

There is also a useful compression fact directly for the full gap. [signed-gaussian-source.md](signed-gaussian-source.md) derives operator convexity of $f_q$ for $1<q\leq2$ by a positive paired-resolvent integral. Its perspective $P_q(B,d)$ is jointly convex. Together with concavity of $f_\epsilon$, this gives

\[
f_\epsilon(d_j)-P_q(B_j,d_j)
\geq P_j\bigl[f_\epsilon(d)-P_q(B,d)\bigr]P_j.
\tag{21}
\]

Thus positivity of the full gap survives compression. The separately changing Jensen defects in $m_q(d_j)$ and $P_q(B_j,d_j)$ prevent one from inferring a trace bound for $T_{q,j}$ by subtracting two convexity inequalities. Equation (21) is a domain statement, not the missing Fredholm estimate.

## Consequence for a fixed physical collar

For the massive Dirichlet-collar comparison, the position covariance of the larger-volume thermal state increases while its momentum covariance decreases. A signed criterion is therefore needed. A positive physical separation makes the covariance-kernel difference smooth on the fixed inner region and can support an unweighted trace estimate for $R$. Equation (7) shows exactly why such an estimate controls the otherwise extensive normalization factor.

The unresolved requirement is (15), or a stronger analytically tractable condition implying it, uniformly as the number of modes in the fixed physical region grows. Near-pure reference modes have the exponentially small margin (6). Positive collar distance must be converted into decay measured against that margin. Neither ordinary kernel smoothness, local quasiequivalence, nor an unweighted trace-class difference proves this comparison. The source note records why available finite-mode Gaussian formulas and quasiequivalence theorems do not supply that quantitative implication.

The present result therefore does not decide whether every positive Dirichlet collar preserves a fixed interval of sandwiched Rényi orders in the continuum. It isolates a dimension-independent sufficient condition and removes the normalization obstacle. A negative numerical Petz margin at a larger order diagnoses the failure of this sufficient route at that order; it is not an actual collar counterexample to sandwiched finiteness.
