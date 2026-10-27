# Regularized collective flow and a complete finite upper certificate

Date: 2026-10-27. Batch 60, baseline `7cf92a3`. The exploration entry was read in full. This note constructs a collective flow for the complete physical product, including its vector zeros. It gives an exact finite-rank upper certificate with no positive quadratic-rank Taylor remainder. A mobility preserving the SU constraint keeps the entire flow in the matter-pole-free tube for every finite time. The final certificate is a finite cubic optimization on a simplex, with an explicit convergent algebraic upper bound. No numerical threshold crossing is claimed.

The distinction from the [small graph deformation](one-nome-adaptive-signed-cycle-58.md) is that the present flow follows the instantaneous complete regularized force for a finite time. The distinction from an unregularized logarithmic-force claim is essential: the descending quantity is an explicit smooth upper bound for the complete log modulus. Smoothing separate pair factors does not automatically make the unsmoothed log modulus decrease.

## Complete physical product

Keep all four original independent phases, with

\[
p=e^{-1/17+i\alpha},\qquad x_j=e^{-1+i\beta_j},\qquad
q=e^{-50/17+i(\beta_1+\beta_2+\beta_3-\alpha)}.
\]
\[
f_m=1-\frac{\prod_j(1-x_j^m)}{(1-p^m)(1-q^m)},\qquad
\mathcal C=\exp\sum_{m\ge1}\frac{f_m}{m},
\]
\[
K(z)=W(e^{iz}),\qquad
W(w)=-w^{-1}\theta(w;p)\theta(w;q)
\prod_{j=1}^3\Gamma_e(x_jw;p,q)\Gamma_e(x_j/w;p,q).
\tag{1}
\]

Thus \(K\) is even and \(2\pi\)-periodic. It is holomorphic on \(|\operatorname{Im}z|<1\), and it has a double zero at zero. It also has vector zeros away from zero; none is removed. The exact normalization is

\[
\mathcal I_N=\frac{\mathcal C^{N-1}}{N!}
\int_{[0,2\pi]^N}\prod_{j<k}K(\theta_j-\theta_k)
\prod_j\frac{d\theta_j}{2\pi}.
\tag{2}
\]

Fix \(\eta>0\), and introduce the real smooth pair function

\[
\ell_\eta(x,y)=\frac12\log\bigl(|K(x+iy)|^2+\eta^2\bigr).
\tag{3}
\]

It satisfies \(\log|K|\le\ell_\eta\), including at every vector zero, and \(\ell_\eta(0,0)=\log\eta\). On a fixed closed tube \(|y|\le\omega<1\), choose certified constants

\[
\|\nabla\ell_\eta\|_\infty\le C_1,
\qquad \|\nabla^2\ell_\eta\|_{\rm op,\infty}\le C_2.
\tag{4}
\]

An explicit complete-product construction of these constants is given below. There is no zero-free assumption in (4).

## Collective vertical gradient flow

For fixed original angles \(\theta\), write \(z_j=\theta_j+iy_j\), and set

\[
U_{N,\eta}(\theta,y)=\sum_{j<k}
\ell_\eta(\theta_j-\theta_k,y_j-y_k),\qquad
p_j=\frac1N\frac{\partial U_{N,\eta}}{\partial y_j}
=\frac1N\sum_k\partial_y\ell_\eta(\theta_j-\theta_k,y_j-y_k).
\tag{5}
\]

The diagonal term in the last sum is zero. Evenness of \(\ell_\eta\) gives \(\sum_jp_j=0\). Consider first

\[
\dot y_j=-p_j,\qquad y_j(0)=0.
\tag{6}
\]

The field is smooth, periodic in each original angle, permutation-equivariant, and invariant under common translation of the angles. It preserves \(\sum_jy_j=0\). The bounds \(|p_j|\le C_1\) imply that the whole flow lies in the chosen tube through time \(T\) whenever \(2C_1T<\omega\).

For every \(0\le t\le T\), the map \(\theta\mapsto\theta+iy(t,\theta)\) is an embedded real graph. The time homotopy is contained in the holomorphic matter tube, so Stokes applied to the complete top form proves exact equality with (2). A zero of a vector factor or of the holomorphic pullback Jacobian is harmless. The real graph remains an immersion because its real differential is the identity. The sum constraint and center direction are preserved exactly.

Both matrices \(p_y\) and \(p_\theta\) have operator norm at most \(2C_2\): each is a complete-graph Laplacian with edge weights bounded in absolute value by \(C_2/N\). If \(A(t)=\partial_\theta y(t,\theta)\), then

\[
\dot A=-p_yA-p_\theta,\qquad A(0)=0,
\qquad \|A(t)\|_2\le e^{2C_2t}-1.
\]
\[
|\det(I+iA(t))|
\le\bigl(1+\|A(t)\|_2^2\bigr)^{N/2}
\le e^{2NC_2t}.
\tag{7}
\]

The first determinant inequality is Hadamard's inequality applied to the columns \(e_j+iA_j\). It does not require a symmetric graph derivative. The trace-zero restriction obeys the same bound because the center eigenvalue is one.

## Exact descent without a quadratic-rank Taylor cost

Along (6),

\[
\frac{d}{dt}\frac{U_{N,\eta}}{N^2}=-D_N(t),\qquad
D_N(t)=\frac1N\sum_jp_j(t)^2.
\tag{8}
\]

Since \(\dot p=-p_yp\), the same Hessian bound gives

\[
D_N'(t)\ge-4C_2D_N(t),\qquad
\frac{U_{N,\eta}(T)}{N^2}
\le\frac{U_{N,\eta}(0)}{N^2}-c_TD_N(0),
\]
\[
c_T=\frac{1-e^{-4C_2T}}{4C_2},
\tag{9}
\]

with the continuous convention \(c_T=T\) if \(C_2=0\). There is no positive \(N^2T^2\) remainder. The cost of using a certified Hessian bound appears in the explicit dissipation coefficient and in the linear-rank Jacobian cost.

For a probability measure \(\rho\) on the original real circle, define

\[
E_\eta(\rho)=\frac12\iint\ell_\eta(t-s,0)d\rho(t)d\rho(s),\qquad
a_\eta(t)=\partial_y\ell_\eta(t,0),
\]
\[
D_\eta(\rho)=\int\left[\int a_\eta(t-s)d\rho(s)\right]^2d\rho(t),
\qquad
V_{\eta,T}=\sup_{\rho\in\mathcal P(\mathbb T)}
\bigl[E_\eta(\rho)-c_TD_\eta(\rho)\bigr].
\tag{10}
\]

For the empirical initial measure, the exact self-term identity is

\[
U_{N,\eta}(0)=N^2E_\eta(\rho_N)-\frac N2\log\eta,
\qquad D_N(0)=D_\eta(\rho_N).
\tag{11}
\]

Combining the exact cycle identity, the product upper bound (3), and (7)--(11) proves

\[
\boxed{\quad
|\mathcal I_N|\le\frac{|\mathcal C|^{N-1}}{N!}
\exp\left[N^2V_{\eta,T}
+N\left(2C_2T-\frac12\log\eta\right)\right].
\quad}
\tag{12}
\]

This is a complete finite-rank statement. It does not replace the Cartan factor, discard the factorial, or omit the collision self-term.

## Mobility protecting the tube for every finite time

A smooth mobility removes the small-time tube restriction. Fix \(0<b<1/2\), use (4) on \(|y|\le2b\), and define

\[
m_j=1-\frac{y_j^2}{b^2},\qquad
\lambda=\frac{\sum_jm_jp_j}{\sum_jm_j},\qquad
\dot y_j=-m_j(p_j-\lambda),\qquad y_j(0)=0.
\tag{13}
\]

Inside \(|y_j|<b\), the mobilities are positive. The weighted projection in (13) gives \(\sum_j\dot y_j=0\), so the SU constraint is still exact. Since \(|\lambda|\le C_1\), comparison with the scalar equation \(\dot u=2C_1(1-u^2/b^2)\) proves

\[
|y_j(t)|\le b\tanh\frac{2C_1t}{b},\qquad
m_j(t)\ge\operatorname{sech}^2\frac{2C_1t}{b}>0
\quad(t<\infty).
\tag{14}
\]

These estimates prove existence for every finite time, keep the denominator in (13) uniformly positive after division by \(N\), and keep every pair strictly inside \(|\operatorname{Im}(z_j-z_k)|<2b<1\). They also justify the same exact whole-cycle homotopy as above. This mobility depends on the complete configuration and retains all four physical phases through \(p\).

The new dissipation is

\[
\mathcal D_N(t)=\frac1N\sum_jm_j(p_j-\lambda)^2,
\qquad
\frac{d}{dt}\frac{U_{N,\eta}}{N^2}=-\mathcal D_N(t).
\tag{15}
\]

At time zero it equals \(D_N(0)\). Differentiate the weighted variance; the derivative of \(\lambda\) cancels because \(\sum_jm_j(p_j-\lambda)=0\). The term differentiating the force is bounded below by \(-4C_2\mathcal D_N\), using \(m_j^2\le m_j\). The mobility term is
\(-N^{-1}\sum_jm_j'm_j(p_j-\lambda)^3\), where \(|m_j'|\le2/b\) and \(|p_j-\lambda|\le2C_1\). Hence

\[
\mathcal D_N'(t)\ge-\Lambda\mathcal D_N(t),\qquad
\Lambda=4C_2+\frac{4C_1}{b},\qquad
c_T^{\rm mob}=\frac{1-e^{-\Lambda T}}\Lambda.
\tag{16}
\]

Thus (9)--(11) remain valid for every finite \(T\) when \(c_T\) is replaced by \(c_T^{\rm mob}\).

There is also an explicit rank-uniform Jacobian bound. Put
\(M=\operatorname{diag}(m)\), \(S=\sum_jm_j\),
\(B=M-mm^{\mathsf T}/S\), and \(q=p-\lambda\mathbf1\).
Then \(0\preceq B\preceq I\), and the derivatives of the field \(F=-Mq\) satisfy

\[
F_\theta=-Bp_\theta,\qquad
F_y=-Bp_y-\left(I-\frac{m\mathbf1^{\mathsf T}}S\right)
\operatorname{diag}(m_j'q_j).
\tag{17}
\]

Using (14),
\(\|I-m\mathbf1^{\mathsf T}/S\|\le1+\cosh(2C_1t/b)\).
Therefore \(\|F_\theta\|\le2C_2\) and
\(\|F_y\|\le2C_2+(4C_1/b)[1+\cosh(2C_1t/b)]\).
The graph derivative equation and the same column bound as in (7) yield

\[
|\det(I+i\partial_\theta y(T))|\le e^{NJ_T},\qquad
J_T=2C_2T+\frac{4C_1T}{b}
+2\sinh\frac{2C_1T}{b}.
\tag{18}
\]

Consequently the all-time version of (12) is

\[
\boxed{\quad
|\mathcal I_N|\le\frac{|\mathcal C|^{N-1}}{N!}
\exp\left[N^2V_{\eta,T}^{\rm mob}
+N\left(J_T-\frac12\log\eta\right)\right],
\quad}
\tag{19}
\]

where \(V_{\eta,T}^{\rm mob}\) is (10) with coefficient (16). Every constant in (19) is independent of rank for fixed \(\eta,b,T\).

The mobility has a precise limitation. As \(T\to\infty\), a trajectory may approach \(|y_j|=b\), where its mobility vanishes. Small weighted dissipation then does not imply small unweighted force. No convergence to an exact complex saddle, and no basin exhaustion statement, follows from (13). For each finite time, however, (19) is already a valid upper certificate; no limiting-flow assertion is needed.

## Explicit complete-product derivative bounds

The constants in (4) can be obtained without dividing by a vector factor. If
\(M_j\ge\sup_{|\operatorname{Im}z|\le\omega}|K^{(j)}(z)|\), then

\[
C_1=\frac{M_1}{2\eta},\qquad
C_2=\frac{M_1^2}{\eta^2}+\frac{M_2}{2\eta}
\tag{20}
\]

are valid. To see the second bound, regard (3) as the composition of the holomorphic map \(K\) with \(u\mapsto\frac12\log(|u|^2+\eta^2)\). The Hessian norm of the latter map is at most \(\eta^{-2}\), and its gradient norm is at most \((2\eta)^{-1}\). Holomorphicity gives \(\|DK\|=|K'|\) and the relevant second-derivative norm \(|K''|\). Direct interval evaluation of the derivatives of (3) can be substantially sharper than (20).

The [fast-source decomposition](one-nome-fast-source-translated-auxiliary-58.md) supplies

\[
K(z)=(1-e^{iz})(1-e^{-iz})
\prod_{k\ge1}(1-p^ke^{iz})(1-p^ke^{-iz})
\exp\sum_{m\ge1}\frac{g_m}{m}(e^{imz}+e^{-imz}),
\qquad |g_m|\le130e^{-m}.
\tag{21}
\]

Choose \(\omega<\bar\omega<1\), and truncate the vector product at \(L\) and the fast source at \(M\), obtaining a finite entire expression \(K_{L,M}\). Write \(P=|p|\), \(v=P^{L+1}e^{\bar\omega}<1\), and \(z_*=e^{-1+\bar\omega}<1\). On the larger strip,

\[
K=K_{L,M}e^{R_{L,M}},\qquad
|R_{L,M}|\le B_{L,M}:=
\frac{2e^{\bar\omega}P^{L+1}}{(1-P)(1-v)}
+\frac{260z_*^{M+1}}{(M+1)(1-z_*)}.
\tag{22}
\]

The tail logarithm is analytic even where a retained vector factor vanishes. If \(A\) bounds \(|K_{L,M}|\) on the larger strip and \(d=\bar\omega-\omega\), Cauchy's estimate gives

\[
\sup_{|\operatorname{Im}z|\le\omega}
|K^{(j)}-K_{L,M}^{(j)}|
\le j!d^{-j}A(e^{B_{L,M}}-1),\qquad j=0,1,2.
\tag{23}
\]

Thus finite interval evaluations of \(K_{L,M}\), its first two derivatives, and elementary tail bounds certify (4). A completely explicit conservative choice for \(A\) is

\[
A=(1+e^{\bar\omega})^2
\prod_{k=1}^L(1+P^ke^{\bar\omega})^2
\exp\left(2\sum_{m=1}^M\frac{|g_m|e^{m\bar\omega}}m\right).
\tag{24}
\]

Keeping actual phases in the finite interval evaluation is preferable to this conservative modulus bound. Equations (20)--(24) show that the proposed constants are checkable from a finite complete-source computation; they are not assumptions about an unknown saddle or an unknown infinite-dimensional inverse.

## Finite cubic certificate on the original circle

The variational problem in (10) has an explicit convergent finite upper certificate. Partition the real circle into cells of width at most \(h\), and move each cell's mass to its midpoint \(t_i\). Write \(w_i\ge0\), \(\sum_iw_i=1\), and form the finite matrices

\[
L_{ij}=\ell_\eta(t_i-t_j,0),\qquad
A_{ij}=a_\eta(t_i-t_j),\qquad
P_c(w)=\frac12w^{\mathsf T}Lw
-c\sum_iw_i\left(\sum_jA_{ij}w_j\right)^2.
\tag{25}
\]

Here \(c\) is either (9) or (16). The diagonal entries are exactly \(L_{ii}=\log\eta\) and \(A_{ii}=0\). Each pair difference changes by at most \(h\). Equations (4) then give

\[
\boxed{\quad
V_{\eta,T}\le\max_{w\in\Delta}P_c(w)
+\frac{C_1h}{2}+2cC_1C_2h.
\quad}
\tag{26}
\]

The same statement holds for the mobility version. The energy error is at most \(C_1h/2\). Both original and discretized forces have modulus at most \(C_1\), while their difference is at most \(C_2h\), so the dissipation error is at most \(2C_1C_2h\). Finite interval enclosures of (25) can be added directly to these errors.

No unverified global optimization output is required. Homogenize (25) on the simplex as

\[
P_c(w)=\sum_{i,j,k}C_{ijk}w_iw_jw_k,
\]
\[
C_{ijk}=\frac{L_{ij}+L_{ik}+L_{jk}}6
-\frac c3\left(A_{ij}A_{ik}+A_{ji}A_{jk}+A_{ki}A_{kj}\right).
\tag{27}
\]

This tensor is symmetric. The elementary bound \(P_c(w)\le\max_{i,j,k}C_{ijk}\) is already a finite certificate. If it is too weak, use its degree-\(D\) Bernstein representation, with \(D\ge3\). For nonnegative integer vectors \(\alpha\) satisfying \(\sum_i\alpha_i=D\), its coefficients are

\[
b_\alpha=\frac1{D(D-1)(D-2)}
\sum_{i,j,k}C_{ijk}\alpha_i
(\alpha_j-\delta_{ij})
(\alpha_k-\delta_{ik}-\delta_{jk}).
\tag{28}
\]

The Bernstein basis is nonnegative and sums to one on the simplex, hence

\[
\max_{w\in\Delta}P_c(w)\le\max_{|\alpha|=D}b_\alpha
\le\max_{w\in\Delta}P_c(w)+\frac{6C_*}{D},
\qquad C_*\ge\max_{i,j,k}|C_{ijk}|.
\tag{29}
\]

For the error bound, interpret \(b_\alpha\) as the expected tensor entry from three draws without replacement from a population with counts \(\alpha\). The value \(P_c(\alpha/D)\) uses draws with replacement. The probability of a repeated population label is at most \(3/D\), so coupling the draws changes the expectation by at most \(6C_*/D\). This proves convergence with an explicit error, without assuming success of a numerical optimizer. Subdivision or a moment/SOS bound can be used instead when more efficient, but it is not needed for validity.

Combining (19), (26), and any certified upper coefficient from (28) gives a fully finite upper bound for the actual complete index. Increasing the grid and Bernstein degree improves the certificate for the specified \(\eta,b,T\); it does not presume that this pressure lies below the gravitational comparison value.

## Scope of the monotonicity statement

Away from zeros, the exact relation between the regularized and unregularized pair gradients is

\[
\nabla\ell_\eta
=\frac{|K|^2}{|K|^2+\eta^2}\nabla\log|K|.
\tag{30}
\]

The weight varies from pair to pair. If \(v_e\) denotes a pair's contribution to the full configuration gradient, then the derivative of the true log modulus along the regularized gradient is proportional to
\(-\langle\sum_ev_e,\sum_e\lambda_ev_e\rangle\), which need not be nonpositive merely because all \(\lambda_e>0\). For example, the force vectors \(4(1,-1,0)\) and \((0,1,-1)\), weighted by \(1/100\) and \(1\), have a negative such inner product. This algebraic example diagnoses the missing implication; it is not asserted to be a sampled configuration of the present physical product. The present proof uses only the exact surrogate descent and the pointwise upper bound (3), so it does not depend on that implication.

The choice \(\eta\to0\) also requires care. It improves the surrogate product pointwise, but the derivative bounds and Jacobian constants can deteriorate. No uniform-in-\(\eta\) finite-time estimate is claimed. A useful numerical certificate must balance a fixed positive regularization, the tube width, the finite time, and the explicit finite optimization error.

Finally, any holomorphic insertion obeys the same exact cycle identity. In particular the full coarea factor remains \(N^2-P_2P_{-2}\), with both traces evaluated holomorphically on the deformed cycle. Under (14), its modulus is at most \(N^2(1+e^{4b})\), a polynomial-rank factor. Other insertions, including a regularized coarea exponential, must retain their actual pullbacks and their own bounds. No coarea or scalar normalization is silently replaced by a positive density on the complex cycle.
