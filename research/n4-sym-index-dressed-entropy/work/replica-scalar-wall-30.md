# Replica scalar wall

This note isolates a possible analytical handle for the positive replica route. It does not establish factorization of the exact signed index into a black-hole core and a scalar partition factor.

## Wall forcing

Use the established geometric one-scalar plateau around the target
\(\alpha=(5,3,3,0)\): the scalar core endpoint is \((4,3,3,0)\), and the leading entropy is independent of the first charge while the other three charges are fixed. Write \(q=(q_1,q_\perp)\), and denote the local endpoint by \(h(q_\perp)\).

Conditionally on that entropy describing the exact index, the positive squared-coefficient ensemble has the candidate exponent
\[
N^2\{2s(q)-2\beta\cdot q-\lambda\|q-\alpha\|^2\},
\]
an interior saddle satisfies
\[
\beta_{\rm eff}=\beta+\lambda(q-\alpha)=\nabla s(q).
\]
Every interior plateau saddle therefore obeys \(\beta_{{\rm eff},1}=0\). This conclusion is independent of the transverse saddle equation.

On the fixed transverse slice \(q_\perp=(3,3,0)\), the plateau maximizer is
\[
q_1^*=5-\beta_1/\lambda\qquad(\lambda>\beta_1>0).
\]
It lies strictly above the core endpoint and tends to the target as \(\lambda\to\infty\), but its effective first fugacity remains on \(x_1=1\) at order \(N^2\). The deformation reaches the convergence wall; it is not forced beyond it. If \(\lambda\leq\beta_1\), the constrained plateau maximum is at the endpoint, and the ordinary side can compete.

More generally, replacing the quadratic penalty by a differentiable \(V(q-\alpha)\) gives
\[
\beta_{\rm eff}=\beta+\tfrac12\nabla V(q-\alpha)=\nabla s(q),
\]
so no smooth localization potential eliminates scalar-wall pinning at an interior plateau saddle. A contour treatment needs a boundary layer or residue analysis even after positivity and charge localization have been obtained.

## Positive scalar model

Consider the exact SU(N) scalar partition factor
\[
D_N(x)=\prod_{k=2}^N(1-x^k)^{-1}
      =\sum_{m\geq0}p_N(m)x^m.
\]
For fixed \(t>0\), define
\[
P(t)=-\int_0^1\log(1-e^{-tu})\,du,
\qquad
r(t)=\int_0^1\frac{u}{e^{tu}-1}\,du=-P'(t).
\]
The map \(r(t)\) decreases continuously from infinity to zero, so it has an inverse \(t(r)>0\). Put
\[
g(r)=P(t(r))+r\,t(r).
\]
Then, for every fixed \(r>0\),
\[
\log p_N(\lfloor rN^2\rfloor)=N g(r)+o(N),
\qquad g'(r)=t(r)>0.
\]
The error may be chosen uniformly on a compact interval of positive \(r\). No local central limit theorem is needed for this leading statement.

To prove it, take independent geometric variables \(G_k\), \(2\leq k\leq N\), with
\[
\Pr(G_k=\ell)=(1-e^{-tk/N})e^{-tk\ell/N},
\qquad S_N=\sum_{k=2}^N kG_k.
\]
Then
\[
\Pr(S_N=m)=p_N(m)e^{-tm/N}/D_N(e^{-t/N}),
\]
and Riemann sums, including the integrable logarithmic endpoint singularity, give
\[
\log D_N(e^{-t/N})=NP(t)+o(N),\quad
\mathbb E S_N=N^2r(t)+o(N^2),
\]
\[
\operatorname{Var}(S_N)=N^3v(t)+o(N^3),\quad
v(t)=\int_0^1\frac{u^2e^{tu}}{(e^{tu}-1)^2}\,du>0.
\]
The coefficient upper bound is immediate from positivity. For the lower bound at \(m_N=\lfloor rN^2\rfloor\), choose \(t_N\to t(r)\) so that
\(\mathbb E_{t_N}S_N=m_N-2N^{7/4}\). Chebyshev's inequality puts probability \(1-o(1)\) in
\([m_N-3N^{7/4},m_N-N^{7/4}]\). One integer \(m'_N\) there has probability at least an inverse polynomial in \(N\). Hence
\[
\log p_N(m'_N)\geq N g(r)-o(N).
\]
For \(N\geq3\), every integer \(m_N-m'_N\geq2\) is a nonnegative combination of 2 and 3. Adding those fixed parts is an injection from partitions counted by \(p_N(m'_N)\) into those counted by \(p_N(m_N)\). This transfers the lower bound to the exact requested coefficient. The argument is uniform when \(r\) stays in a compact subset of \((0,\infty)\).

Thus scalar dressing at an extensive surplus \(m\asymp N^2\) has only \(O(N)\) entropy. It cannot change the leading plateau height, but it selects a source on the scale \(N^{-1}\).

## Replica boundary layer

Define the scalar squared-coefficient pressure
\[
R_N(\gamma)=\sum_{m\geq0}p_N(m)^2e^{-2\gamma m}.
\]
At \(\gamma=t/N\), positivity gives
\(R_N(t/N)\leq D_N(e^{-t/N})^2\). The preceding coefficient asymptotic at \(r=r(t)\) supplies a matching exponential lower bound. Therefore
\[
\lim_{N\to\infty}\frac1N\log R_N(t/N)=2P(t).
\]
Convexity and differentiability of this limiting pressure imply that the mean surplus under its positive squared-coefficient measure satisfies
\[
\frac{\mathbb E m}{N^2}\longrightarrow r(t).
\]
Indeed \(\partial_t[N^{-1}\log R_N(t/N)]=-2\mathbb E m/N^2\), and derivatives of convergent convex functions converge where the limit is differentiable. Consequently the positive replica scalar model realizes any fixed surplus \(r>0\) with a strictly inward source
\[
\gamma_N=t(r)/N,
\qquad x_1=e^{-t(r)/N}<1.
\]
At the target surplus \(r=1\), [elementary Simpson quadrature and bisection](replica_scalar_wall_30.py) give
\[
t(1)=0.814651136747611\ldots.
\]
This is a controlled boundary layer in the scalar model. It is compatible with wall pinning at order \(N^2\), since \(\gamma_N\to0\), and does not require a contour crossing.

A scalar Gaussian filter centered at \(\rho N^2\), \(\rho>0\), also obeys
\[
\log\sum_m p_N(m)^2
 \exp[-\lambda(m-\rho N^2)^2/N^2]
 =2N g(\rho)+o(N).
\]
The lower bound uses the term nearest \(\rho N^2\). For the upper bound, the coefficient estimate from any fixed inward \(t/N\) controls the tails; a shrinking neighborhood of \(\rho\) then uses the uniform coefficient asymptotic. The quadratic factor localizes the charge without creating an \(N^2\) entropy cost.

A formal differentiable saddle expansion for the canonically tilted Gaussian ensemble gives
\[
\beta_{{\rm eff},1}=t(r_0)/N+o(N^{-1}),
\qquad r_0=1-\beta_1/\lambda>0.
\]
The pointwise \(o(N)\) coefficient estimate above alone does not justify this more precise saddle-location error. The exact squared-pressure result does justify the source scale, its inward sign, and its density-source relation without that refinement.

## Remaining implication

The proposed analytical handle is a two-scale replica asymptotic: retain the exact Gaussian charge localization, analyze the black-hole core at speed \(N^2\), and resolve the scalar fugacity within \(1-x_1\asymp N^{-1}\). The positive scalar model proves this scale and shows why setting \(x_1=1\) before taking the finite-rank asymptotic discards relevant information.

For the actual signed SU(N) index, one must still prove that the scalar boundary factor has this effective role after the full signed core integral, including its interaction with the other fugacities and possible competing residues. Neither the entropy plateau nor the replica transformation implies that factorization. This note supplies a tractable model and an unavoidable saddle geometry, not the missing cancellation estimate.
