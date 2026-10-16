# Canonical norm and constant-phase obstruction

This note records two deductions from the exact index: equivalence of three canonical norms at exponential accuracy, and an obstruction to obtaining positive \(N^2\)-scale free energy from a gauge integrand of constant phase. Neither deduction evaluates the required local coefficient entropy. The Gaussian–Toeplitz representation itself is an established result, not a new solution of the cancellation problem.

## Canonical norm equivalence

Use the cone, physical grading, and chamber from [envelope.md](envelope.md):

\[
C=\{a:a_i\geq0,\ a_i+a_4\geq0\},\qquad
h(a)=2(a_1+a_2+a_3)+3a_4,\qquad n=N^2.
\]

For a fixed \(\beta\in K\), define

\[
\begin{aligned}
A_N(\beta)&=\sum_a|c_N(a)|e^{-\beta\cdot a},\\
Q_N(\beta)&=\left(\sum_a|c_N(a)|^2e^{-2\beta\cdot a}\right)^{1/2},\\
M_N(\beta)&=\max_{\theta\in\mathbb T^4}
\left|\mathcal I_N(e^{-\beta+i\theta})\right|.
\end{aligned}
\]

All three are at least one. Parseval and the triangle inequality give

\[
Q_N\leq M_N\leq A_N.
\tag{1}
\]

In fact, there is a constant \(C_\beta\), independent of rank, such that

\[
A_N(\beta)\leq C_\beta(1+n)^2Q_N(\beta)+e^{-n}.
\tag{2}
\]

To prove this, choose \(\delta>0\) such that \(\beta'=\beta-\delta(2,2,2,3)\in K\). The absolute majorant in envelope.md yields

\[
\sum_{h(a)>Kn}|c_N(a)|e^{-\beta\cdot a}
\leq e^{-\delta Kn} A_N(\beta')
\leq\exp\{n[H(\beta')-\delta K]\}.
\]

Fix \(K>(H(\beta')+1)/\delta\). The tail is at most \(e^{-n}\). The remaining support has \(O_\beta((1+n)^4)\) lattice points. Indeed when \(a_4\geq0\), write \(a=(b_1,b_2,b_3,k)\), while when \(a_4<0\), write \(a=(b_1+k,b_2+k,b_3+k,-k)\), where all four parameters are nonnegative. In either case the grading is \(2\sum_i b_i+3k\). Cauchy–Schwarz on this finite set proves (2).

Consequently, without assuming the existence of a limit,

\[
\begin{aligned}
\frac1n\log A_N(\beta)&=F_N(\beta)+O_\beta\!\left(\frac{\log(1+n)}n\right),\\
\frac1n\log M_N(\beta)&=F_N(\beta)+O_\beta\!\left(\frac{\log(1+n)}n\right).
\end{aligned}
\tag{3}
\]

Here \(F_N=n^{-1}\log Q_N\) is the canonical squared-norm pressure of envelope.md. In particular, a large value of the exact index at a fugacity phase cannot occupy an exponentially narrow phase region that invalidates its \(N^2\)-scale comparison with the positive norm. The same estimate holds locally uniformly for \(\beta\) in a compact subset of \(K\), by choosing \(\delta\), \(K\), and the majorant uniformly.

Equation (3) concerns canonical quantities only. It does not establish a local microcanonical rate or recover an unexposed dressed plateau.

## Established Gaussian–Toeplitz representation

Write \(f_m=f(x_1^m,x_2^m,x_3^m,y^m)\), and initially truncate the sequence at \(m=L\). For independent standard circular complex Gaussians \(z_m\), put

\[
V_z(\zeta)=\sum_{m=1}^L\sqrt{\frac{f_m}{m}}
\left(z_m\zeta^m+\overline z_m\zeta^{-m}\right).
\]

Either choice of each square root gives the same Gaussian expectation. The elementary identity \(\mathbb E e^{az+b\bar z}=e^{ab}\), followed by the unitary Heine–Szegő identity, gives

\[
\mathcal I^{U}_{N,L}
=\mathbb E_z\,D_N[e^{V_z}],\qquad
D_N[w]=\det\bigl(\widehat w_{j-k}\bigr)_{j,k=0}^{N-1}.
\tag{4}
\]

The SU(N) answer is \(\exp[-\sum_{m\leq L}f_m/m]\mathcal I^U_{N,L}\). For admissible fixed fugacities, \(f_m=O(r^m)\) for some \(r<1\), so the limit \(L\to\infty\) is justified by Gaussian domination at every fixed rank. For example the absolute Gaussian linear term is bounded by a constant times \(N\sum_m\sqrt{|f_m|/m}\,|z_m|\), whose exponential moment is finite.

This transformation and its subsequent determinant/free-fermion expansion are established in [Murthy, arXiv:2202.06897v2, §§3–4](https://arxiv.org/html/2202.06897v2#S3). It does not supply a positive representation of the original index for generic complex \(f_m\): the two coefficients in \(V_z\) are not complex conjugates. Squaring the Gaussian expectation introduces a second copy, and the fugacity Fourier integral imposes equality of the total charges; it does not turn each Toeplitz contribution into an independent nonnegative term.

## Eventual reality theorem

Let \(x_1,x_2,x_3,p,q\) be any five complex numbers with moduli strictly below one. For this theorem no balancing relation is needed. Define

\[
A_m=1-f_m=\frac{\prod_{i=1}^3(1-x_i^m)}{(1-p^m)(1-q^m)}.
\]

**Claim.** If \(f_m\) is real for every sufficiently large integer \(m\), then \(A_m>0\), equivalently \(f_m<1\), for every positive integer \(m\).

Use the analytic logarithm of \(1-z\) in \(|z|<1\) and set

\[
L_m=\sum_{i=1}^3\Log(1-x_i^m)-\Log(1-p^m)-\Log(1-q^m),
\qquad S_m=\sum_{i=1}^3x_i^m-p^m-q^m.
\]

Then \(L_m=O(r^m)\), \(A_m=e^{L_m}\), and

\[
L_m=-\sum_{k\geq1}\frac{S_{mk}}k,\qquad
S_m=-\sum_{k\geq1}\frac{\mu(k)}k L_{mk}.
\tag{5}
\]

The second identity follows by substituting the first and using \(\sum_{d\mid n}\mu(d)=\mathbf1_{n=1}\). Exponential decay gives absolute convergence of both sums and of their substitution. Since \(L_m\to0\), the reality of \(e^{L_m}\) forces \(L_m\) to be real for all sufficiently large \(m\). Equation (5) therefore makes \(S_m\) real for all sufficiently large \(m\).

Consider the finite signed multiset

\[
\nu=\sum_{i=1}^3\delta_{x_i}-\delta_p-\delta_q.
\]

The difference \(\nu-\overline\nu\) has every sufficiently high power moment zero. List its distinct nonzero support points as \(z_1,\ldots,z_s\), with weights \(w_1,\ldots,w_s\). For some integer \(M\),

\[
\sum_{j=1}^s w_jz_j^{M+k}=0\qquad(0\leq k<s).
\]

The coefficient matrix is a nonsingular Vandermonde matrix times \(\operatorname{diag}(z_j^M)\). Hence all \(w_j=0\). Thus \(\nu\) is invariant under complex conjugation away from zero; a zero fugacity contributes the factor one and is irrelevant.

After cancelling equal numerator and denominator factors, every remaining real fugacity contributes a positive factor \(1-z^m\), or its reciprocal, since \(|z|<1\). Every remaining conjugate pair contributes \(|1-z^m|^2\), or its reciprocal. Their product is strictly positive. This proves the claim.

## Constant-phase gauge integrand

Fix any \(N\geq2\). If the original SU(N) integrand has a constant complex phase throughout the gauge group, then every \(f_m\) is real.

To see this, restrict the gauge variable to

\[
U(\theta)=\operatorname{diag}(e^{i\theta},e^{-i\theta},1,\ldots,1).
\]

On this subgroup,

\[
|\operatorname{Tr}U(\theta)^m|^2-1
=(N-2)^2+1+4(N-2)\cos(m\theta)+2\cos(2m\theta).
\]

Let \(b_m=\operatorname{Im}f_m\). The imaginary part of the exponent is continuous; a constant phase modulo \(2\pi\) therefore makes it constant as a real function. Exponential decay permits termwise Fourier extraction. For \(N\geq3\), its \(k\)-th cosine coefficient gives

\[
(N-2)b_k+\mathbf1_{2\mid k}b_{k/2}=0.
\tag{6}
\]

The odd coefficients vanish, followed by every even coefficient by induction on the power of two dividing \(k\). For \(N=2\), the independent \(\cos(2m\theta)\) coefficients directly imply \(b_m=0\). The eventual reality theorem then applies to all these real couplings.

Thus no choice of admissible fugacity can make the exact gauge integrand everywhere positive, or even of constant phase, while having a coupling greater than or equal to one. This statement concerns positivity of the original gauge integrand; it does not preclude a different auxiliary positive representation or a complex saddle.

## Rank-uniform confinement

For real \(f_m\), the previous theorem gives \(f_m<1\). Set \(a_m=\max(f_m,0)\). The U(N) integral \(J_N=\mathcal I_N^U\) obeys

\[
\exp\left[-\sum_{m\geq1}|f_m|\right]
\leq J_N
\leq\prod_{m\geq1}(1-a_m)^{-1}.
\tag{7}
\]

For the lower bound, Jensen's inequality and the exact Haar moment \(\mathbb E|\operatorname{Tr}U^m|^2=\min(m,N)\) give

\[
J_N\geq\exp\left[\sum_{m\geq1}\frac{f_m\min(m,N)}m\right]
\geq\exp\left[-\sum_{m\geq1}|f_m|\right].
\]

For the upper bound, discard negative couplings, expand the exponential, and use the exact character identity from [coefficient.md](coefficient.md):

\[
\int|p_\lambda(U)|^2dU
=\sum_{\substack{\mu\vdash|\lambda|\\\ell(\mu)\leq N}}
\chi^\mu(\lambda)^2\leq z_\lambda.
\]

Consequently the partition expansion is bounded by

\[
\sum_\lambda\prod_m a_m^{m_m(\lambda)}
=\prod_{m\geq1}(1-a_m)^{-1}.
\]

Both bounds in (7) are finite and independent of rank, because \(f_m=O(r^m)\). Multiplication by the positive rank-independent SU(N) factor \(\exp[-\sum_m f_m/m]\) gives the same conclusion for the specified index:

\[
\lim_{N\to\infty}\frac1{N^2}\log\mathcal I_N=0
\]

at every admissible fugacity where the original integrand has constant phase. Positive \(N^2\)-scale canonical growth, if established, must therefore arise from complex gauge integrands. A stronger upper bound retaining the Haar eigenvalue energy is developed separately in [canonical-bound.md](canonical-bound.md); it remains an upper bound and supplies no cancellation-sensitive lower bound.
