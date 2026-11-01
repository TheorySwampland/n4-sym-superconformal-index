# A sharp finite-mode bosonic hypercontractive curve

Two recent primary results combine to supply the sharp finite-mode symmetric hypercontractive curve needed by the Minkowski heat-map route. The relevant finite model is a product of thermal qubits. Thus no passage through the excluded bosonic endpoint of a $q$-Araki–Woods theorem is required. The finite-mode statement below permits different temperatures and damping parameters, and applies to all input operators, including operators entangling the modes. The separate [continuum argument](continuum-bosonic-curve.md) extends this result to the ball's continuous modular spectrum.

## Statement

For $j=1,\ldots,m$, let

\[
\tau_j=(1-e^{-\beta_j})e^{-\beta_jN_j},\qquad \beta_j>0,
\qquad \tau=\bigotimes_{j=1}^m\tau_j.
\tag{1}
\]

Let $\Phi_j$ be the thermal attenuator whose dual Weyl action is

\[
\Phi_j^*(W(z))=
\exp\!\left[-\frac{1-d_j^2}{2}\coth(\beta_j/2)|z|^2\right]W(d_jz),
\qquad 0\leq d_j\leq1.
\tag{2}
\]

For $r\geq2$ define

\[
B_r(\beta)=\frac{\sinh((1-1/r)\beta/2)}{\sinh(\beta/(2r))}.
\tag{3}
\]

Then

\[
\boxed{
d_j^2\leq B_r(\beta_j)^{-1}\quad(1\leq j\leq m)
\quad\Longrightarrow\quad
\left\|(\Phi_1^*\otimes\cdots\otimes\Phi_m^*)(A)\right\|_{r,\tau}
\leq\|A\|_{2,\tau},
}
\tag{4}
\]

where

\[
\|A\|_{s,\tau}=\|\tau^{1/(2s)}A\tau^{1/(2s)}\|_s.
\]

The estimate holds for every bounded $A$ and extends to the weighted $L^2$ completion. The constant is one, independent of $m$. Setting $r=2q$ and $\gamma=(q-1)/q$ gives precisely

\[
\boxed{
d_j\leq d_q(\beta_j):=
\left[\frac{\sinh((1-\gamma)\beta_j/4)}
{\sinh((1+\gamma)\beta_j/4)}\right]^{1/2}.
}
\tag{5}
\]

## Product-qubit estimate

The imported single-qubit result is [Wu, arXiv:2610.33686v1, Corollary 3.2](https://arxiv.org/html/2610.33686v1#S3.SS2). With reference $\sigma_j=\operatorname{diag}(a_j,b_j)$, $a_j/b_j=e^{\beta_j}$, the channel

\[
\Theta_j\!\begin{pmatrix}x&y\\z&w\end{pmatrix}
=\begin{pmatrix}
(a_j+d_j^2b_j)x+b_j(1-d_j^2)w&d_jy\\
d_jz&a_j(1-d_j^2)x+(b_j+d_j^2a_j)w
\end{pmatrix}
\tag{6}
\]

contracts symmetric weighted $L^2$ into $L^r$ exactly when $d_j^2B_r(\beta_j)\leq1$. Wu's Proposition 3.3 proves a tensor estimate for every sign choice in a finite baby-Fock model. Choosing every sign $+1$ gives ordinary commuting qubit factors. Its block proof also gives the following version with different parameters, as can be seen directly.

Suppose a completely positive map $\Psi$ on the first $n-1$ factors contracts weighted $L^2(\psi)$ into $L^r(\psi)$. For

\[
X=\begin{pmatrix}X_0&C\\C^*&X_1\end{pmatrix}\geq0,
\qquad
Q_2(X)=\begin{pmatrix}
\|X_0\|_{2,\psi}&\|C\|_{2,\psi}\\
\|C\|_{2,\psi}&\|X_1\|_{2,\psi}
\end{pmatrix},
\tag{7}
\]

positive block factorization implies $Q_2(X)\geq0$. The positive $2\times2$ block Schatten inequality and the induction hypothesis give

\[
\| (\Theta_n\otimes\Psi)(X)\|_{r,\sigma_n\otimes\psi}
\leq\|\Theta_n(Q_2(X))\|_{r,\sigma_n}.
\tag{8}
\]

In detail, the two diagonal block norms are bounded by the corresponding nonnegative linear combinations of $\|X_0\|_{2,\psi}$ and $\|X_1\|_{2,\psi}$; the off-diagonal norm is at most $d_n\|C\|_{2,\psi}$. The resulting positive scalar $2\times2$ matrix is bounded entry by entry by $\Theta_n(Q_2(X))$. Its weighted Schatten norm is monotone under this entrywise comparison. The block inequality used here is [King, *Inequalities for trace norms of 2 by 2 block matrices*, Theorem 1](https://doi.org/10.1007/s00220-003-0955-9); it has the required upper-bound direction for $r\geq2$.

Apply the single-qubit estimate to (8). The exact Hilbert–Schmidt identity

\[
\|Q_2(X)\|_{2,\sigma_n}^2
=a_n\|X_0\|_{2,\psi}^2+b_n\|X_1\|_{2,\psi}^2
+2\sqrt{a_nb_n}\|C\|_{2,\psi}^2
=\|X\|_{2,\sigma_n\otimes\psi}^2
\tag{9}
\]

closes the induction. Nothing in this induction requires $\beta_j$ or $d_j$ to coincide.

The extension from positive to arbitrary inputs is the general completely positive map argument: after removing the two reference weights, apply the map to the positive block matrix with diagonal entries $|Y^*|,|Y|$ and off-diagonal entry $Y$. Positive block factorization and Schatten Hölder bound the output norm by the geometric mean of the two positive-input bounds. This preserves the constant one. We therefore obtain

\[
\left\|(\Theta_1\otimes\cdots\otimes\Theta_n)(X)\right\|_{r,\otimes_j\sigma_j}
\leq\|X\|_{2,\otimes_j\sigma_j}
\tag{10}
\]

for every finite list of admissible pairs $(\beta_j,d_j)$ and every $X$.

## Bosonic fluctuation limit

The required nonlinear convergence theorem is [Beigi and Mehrabi, arXiv:2610.28902v1, Theorems 5 and 7](https://arxiv.org/html/2610.28902v1#S3). It transfers a qubit inequality valid for all tensor powers to bosonic weighted norms. Its stated form uses one common temperature and channel. For a fixed finite list of temperatures, its proof extends coordinate by coordinate: each oscillator is replaced by $M$ qubits with its own thermal reference, all mixed thermal correlations factor over those blocks, and the finite sum of channel errors still tends to zero. The modular smoothing argument uses the resulting product reference and the same bounded Fourier cutoff, so equality of the frequencies is not needed. This is a finite-list extension of the proof, not a claim that the theorem is stated with arbitrary temperatures.

Here the matching can be checked without identifying generators. Let $b=|0\rangle\langle1|$, $\kappa_j=a_j-b_j=\tanh(\beta_j/2)$ and

\[
V_z=(zb^*-\bar zb)/|z|,\qquad V_z^2=-I.
\]

The $j$th pseudo-Weyl block is $[\exp(\theta_{j,M}V_z)]^{\otimes M}$, with $\theta_{j,M}=|z|/\sqrt{M\kappa_j}$. Equation (6) gives

\[
\Theta_j(e^{\theta V_z})=\cos\theta\,I+d_j\sin\theta\,V_z.
\tag{11}
\]

Its scalar magnitude satisfies

\[
\bigl(1-(1-d_j^2)\sin^2\theta_{j,M}\bigr)^{M/2}
\longrightarrow
\exp[-(1-d_j^2)|z|^2/(2\kappa_j)],
\]

while its angle is $d_j\theta_{j,M}+O(M^{-3/2})$. This is exactly the Weyl channel in (2). In particular, the longitudinal coefficient $d_j^2$ on qubit populations causes no mismatch: only the transverse action in (11) enters this channel limit.

Apply (10) to the $mM$-qubit lift of any finite Weyl sum. Weighted norm convergence at exponents $2$ and $r$ gives (4). Uniformly bounded strong-$*$ approximation by finite Weyl sums extends the result to bounded oscillator operators; weighted $L^2$ completion then extends it to all input vectors in that realization.

## Standard implementation and continuum limit

The thermal attenuator in (2) preserves $\tau$ and commutes with its modular group. Its standard $L^2$ implementation is bosonic second quantization of the contraction that multiplies both members of the $j$th modular pair by $d_j$. Consequently (4) is a genuine all-vector inequality for the symmetric weighted norm, rather than a bound only on Gaussian states.

For modular generator $k$ with finitely many frequencies, the damping in (5) is the functional-calculus operator $d_q(|k|)$. Its cold asymptotic is $d_q(\beta)\sim e^{-\gamma\beta/4}$, which has the exact exponential rate required by the asymmetric-norm conversion. The $2$-log-Sobolev Gross curve alone gives a stronger cold damping and does not supply the same transfer.

This note establishes the finite-mode curve by combining the stated primary inputs with the displayed parameter-by-parameter derivation. [The continuum note](continuum-bosonic-curve.md) supplies the additional approximation argument preserving the weighted target norm for the standard CCR algebra with continuous unbounded modular spectrum. The final $q$-Araki–Woods theorem in Wu's paper is not cited as such an endpoint theorem: its deformation parameter range is $-1<q<1$, whereas the bosonic step here uses the independent qubit fluctuation limit.

Both 2026 primary inputs are recent preprints; the derived finite-mode result and its use in this research unit remain subject to independent mathematical review.
