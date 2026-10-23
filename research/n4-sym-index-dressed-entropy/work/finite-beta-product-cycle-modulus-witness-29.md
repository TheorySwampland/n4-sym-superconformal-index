# A strict modulus excess on the physical product cycle

Date: 2026-10-23. The new independent common contour contains a positive, reflection-symmetric density whose complete physical pair energy is strictly larger than the triangular pressure. The excess is explicit:

$$
\chi=8.2496084606935122000467012569\ldots\times10^{-9}>0.
\tag{1}
$$

Midpoint quantiles and a polynomially small determinant-one box turn this density into an actual nonzero signed local integral of rate \(P_*+\chi\), where \(P_*=\pi\sqrt{15}/10\). Its box lies on the same full-source physical cycle as the triangular box and is disjoint from that box for large rank. Consequently an absolute estimate of the latter's complete complement cannot have rate \(P_*\) or smaller. The result also gives a trace-norm obstruction for a contour-adapted operator with the actual physical diagonal.

This is an obstruction to absolute complementary control, not a counterexample to the signed index prediction. The complete integral may cancel the local signal. No stationary point or asymptotic rank fit is used. The new derivation and calculation await separate independent review.

## An admissible Fourier perturbation

Use the physical parameters and the exact folded coefficients \(S_\delta,C_m(\delta),V_m(\delta)\) in [the affine pair form](finite-beta-affine-pair-normal-form.md) and [the complete complex folded action](finite-beta-complex-folded-action-27.md). The original regulator remains

$$
\beta=\frac\pi{\sqrt{15}},\qquad
\gamma=\frac\pi5,\qquad
\delta_N=\frac\beta{N^2},\qquad
p=e^{-\beta-i\gamma}.
\tag{2}
$$

At zero regulator set

$$
A=1-\Re V_1(0),\qquad
d=-\Im C_1(0),\qquad
b=\frac1{4\pi},\qquad
a=\frac{db}{A}.
\tag{3}
$$

The exact coefficient bound \(\sum_m|V_m|<0.02\) gives \(A>0.98\). The physical formula for \(C_1(0)\) gives \(d>0\), and the coefficient majorants imply \(a<0.01\). The accompanying [Arb program](finite_beta_product_cycle_modulus_witness.py) and [certificate](finite_beta_product_cycle_modulus_witness.json) evaluate only these closed coefficient formulas. They retain

$$
\begin{aligned}
A&=0.9974452727660259094083109564\ldots,\\
d&=0.0022798226615840139962354798\ldots,\\
a&=0.0001818871951529770237400358\ldots.
\end{aligned}
\tag{4}
$$

On the folded interval \(0<x<1\), choose

$$
\rho(x)=1+a\cos(2\pi x),\qquad
\nu(x)=b\sin(2\pi x).
\tag{5}
$$

The physical density \(\mu\) on \((-1,1)\) has branches

$$
\begin{aligned}
\mu(x)&=(1-x)\rho(x)+\nu(x),\\
\mu(x-1)&=x\rho(x)-\nu(x).
\end{aligned}
\tag{6}
$$

It has mass one and physical first moment zero, since \(\int_0^1\rho=1\) and \(\int_0^1\nu=0\). It is even: \(\rho(1-x)=\rho(x)\), \(\nu(1-x)=-\nu(x)\), and (6) therefore gives \(\mu(-s)=\mu(s)\).

Positivity holds all the way to both outer edges. The elementary bound

$$
|\sin(2\pi x)|\le2\pi\min(x,1-x)
\tag{7}
$$

and \(2\pi b=1/2\) show that, with \(T(s)=(1-|s|)_+\),

$$
\boxed{
\left(\frac12-a\right)T(s)
\le\mu(s)\le
\left(\frac32+a\right)T(s),\qquad -1<s<1.}
\tag{8}
$$

In particular \(\mu>0\) in the interior, \(\mu\le2\), and its endpoint vanishing is linear. This is an admissible two-sided density variation, not a formal direction that makes one branch negative near an endpoint.

## Exact full-source energy

For any real \(\rho-1=A_1\cos(2\pi x)\), \(\nu=D_1\sin(2\pi x)\), the exact quadratic identity of the complex folded action gives

$$
\Re\mathcal S_\delta-\Re S_\delta
=\frac{\Re V_1(\delta)-1}{4}A_1^2
-\frac{\Im C_1(\delta)}2A_1D_1.
\tag{9}
$$

The sawtooth seam affects the imaginary part of this expression but has zero real part. All higher physical modes are still present in the kernel: their pairing with the specified density is exactly zero by Fourier orthogonality. Equation (9) is therefore the value of the complete source, not a first-mode truncation of the index.

At \(\delta=0\), substituting (3) gives

$$
\boxed{
\Re\mathcal S_0(\mu)
=P_*+\chi,\qquad
\chi=-\frac A4a^2+\frac d2ab
=\frac{d^2b^2}{4A}>0.}
\tag{10}
$$

The coefficients are analytic in a common neighborhood of the real regulator interval near zero. The same fixed density thus satisfies

$$
\Re\mathcal S_{\delta_N}(\mu)
=\Re S_{\delta_N}+\chi+O(\delta_N)
=P_*+\chi+O(N^{-2}).
\tag{11}
$$

The small but strictly positive constant (1) is independent of rank. The proof does not require extrapolating a sequence of numerically observed energies.

## Inclusion in the same common graph

Use the simple explicit tilt and graph of [the physical product-cycle theorem](finite-beta-triangular-product-cycle-28.md):

$$
\eta_N=\frac{\gamma}{2\beta\sqrt N},\qquad
D_N=\gamma\cos\eta_N+\beta\sin\eta_N,
$$
$$
k_N=\frac{\beta\cos\eta_N-\gamma\sin\eta_N}{D_N},\qquad
A_N'=D_N(1-N^{-1/2})+\frac{\gamma}{8\sqrt N}.
\tag{12}
$$

That graph is exactly \(h_N(\theta)=k_N\theta\) for \(|\theta|\le A_N'\), is \(2\gamma\)-periodic, and has a full chiral half-period margin of order \(N^{-1/2}\). Its original-regulator homotopy and determinant-one projection are already fixed; no contour enlargement is made here.

Let \(Q_\mu\) denote the quantile of (6), and take

$$
s_i=Q_\mu\!\left(\frac{i-1/2}{N}\right),\qquad
r_i=e^{i\eta_N}s_i,\qquad z_i^*=p^{r_i}.
\tag{13}
$$

Evenness makes these arrays reflection symmetric at every integer rank, including the central zero at odd rank. Hence \(\sum_i r_i=0\) and \(\prod_i z_i^*=1\) exactly.

The outermost witness quantiles lie strictly inside the graph's linear arc. For \(s\in[1/2,1]\), the sine term in the positive branch is nonpositive, so

$$
\mu(s)\le(1+a)(1-s).
\tag{14}
$$

The largest quantile belongs to this interval for all sufficiently large \(N\), by the lower bound (8). Its tail mass is \(1/(2N)\), whence

$$
1-s_N\ge\frac1{\sqrt{(1+a)N}}
>\frac{0.99}{\sqrt N}.
\tag{15}
$$

The coefficient \(1/\sqrt{1+a}>0.99\) is also enclosed by the certificate. Meanwhile \(D_N\le3\gamma/2\), so

$$
\frac{A_N'}{D_N}
=1-\frac{1-\gamma/(8D_N)}{\sqrt N}
\ge1-\frac{11}{12\sqrt N}.
\tag{16}
$$

Because \(0.99>11/12\), equations (15)--(16) put every node at angular distance at least \(cN^{-1/2}\) inside the existing linear arc. Reflection gives the same margin at the other edge. The smoothing near its connector corners can be left unchanged.

## The original-regulator discrete energy

The empirical measure \(\mu_N=N^{-1}\sum_i\delta_{s_i}\) has midpoint discrepancy at most \(1/(2N)\) and \(W_1(\mu_N,\mu)\le2/N\). Since \(\mu\le2\),

$$
|s_i-s_j|\ge\frac{|i-j|}{2N}.
\tag{17}
$$

These two facts give the same logarithmic quadrature argument used in the triangular construction. For clarity, separate \(2\log|s|\) from the tilted pair logarithm. The remainder has derivative bounded by \(C/\eta_N\) on the real difference interval, with a uniformly bounded removable value at zero. Its double-integral quadrature error is \(O((N\eta_N)^{-1}+N^{-1})\).

Truncate the diagonal logarithm at \(N^{-1/2}\). The bounded density and (17) bound its continuum and empirical truncation errors by \(O(N^{-1/2}+N^{-1}\log N)\). The truncated quadrature error is \(O(N^{-1/2})\). Finally, the finitely many nonzero integer logarithmic factors have integrated positive-tilt error \(O(\eta_N\log(1/\eta_N))\); the convolution \(\mu*\mu\) is bounded by (8), and the remainder is uniformly holomorphic. Every estimate is uniform along the original \(\delta_N\).

Consequently the actual full pair product at (13) obeys

$$
\boxed{
\frac1{N^2}\log\left|
\prod_{i<j}W_{\delta_N}(z_i^*/z_j^*)\right|
=P_*+\chi+O(N^{-1/2}\log N).}
\tag{18}
$$

This is a continuum-to-discrete transfer for the stated positive density. It makes no claim that (13) solves a force equation.

## An integrated witness

The energy excess survives integration, including the exact determinant-one measure. Let \(\theta_i^*=-D_Ns_i\) and take the same independent trace coordinates as in the product-cycle theorem:

$$
\theta_i=\theta_i^*+\xi_i\quad(i<N),\qquad
\theta_N=\theta_N^*-\sum_{i<N}\xi_i,\qquad
|\xi_i|\le\varepsilon_N=N^{-5}.
\tag{19}
$$

By (15)--(16), this entire patch stays in the linear part of the same graph. Its trace projection has \(\bar h_N=0\), and its holomorphic volume has the exact constant factor

$$
\prod_{i<N}\frac{dZ_i}{2\pi iZ_i}
=\left(\frac{k_N+i}{2\pi i}\right)^{N-1}
\prod_{i<N}d\xi_i.
\tag{20}
$$

The vector-zero clearance is at least \(c/N\). Indeed (17) controls the diagonal, while the distance of \(e^{i\eta_N}\mathbb R\) from a nonzero integer \(k\) is \(|k|\sin\eta_N\). The full chiral divisors remain outside a fixed horizontal strip for large rank. These clearances persist under the \(O(N\varepsilon_N)\) pair perturbations of (19).

The exact full logarithmic force is therefore bounded by \(CN\) on the complex coordinate box around (19). Each independent coordinate changes two particles, so the full logarithmic pair-product derivative is bounded by \(CN^2\). Integrating those derivatives along the box gives

$$
\sup_{\rm box}\left|
\log\frac{\mathcal W_N(\boldsymbol Z)}
{\mathcal W_N(\boldsymbol z^*)}\right|
\le CN^3\varepsilon_N=O(N^{-2}).
\tag{21}
$$

No zero is crossed when taking this local logarithm. Let \(\mathcal Q_N^\mu\) be the resulting physical subcurrent, and let
\(I_{1,\delta_N}=(p;p)_\infty^2\Gamma_e(t;p,p)\Gamma_e(v;p,p)^2\).
Equations (20)--(21) give the signed evaluation

$$
\boxed{
\int_{\mathcal Q_N^\mu}\Omega_{N,\delta_N}
=\frac{I_{1,\delta_N}^{N-1}}{N!}
\mathcal W_N(\boldsymbol z^*)
\left(\frac{k_N+i}{2\pi i}\right)^{N-1}
(2N^{-5})^{N-1}[1+O(N^{-2})].}
\tag{22}
$$

The leading factor is nonzero. The Cartan factor has a finite nonzero limit, and every factor outside \(\mathcal W_N\) has logarithmic modulus \(O(N\log N)\). Thus

$$
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log\left|\int_{\mathcal Q_N^\mu}\Omega_{N,\delta_N}\right|
=P_*+\chi.}
\tag{23}
$$

In particular the total variation on this patch has at least the same rate. The patch is not a closed integration cycle, so (23) is not a lower bound for the full index.

For an operator written on the unprojected \(N\)-fold product contour, take instead \(N\) independent intervals \(|\theta_i-\theta_i^*|\le N^{-5}\). All nodes remain in the same linear arc, and the identical logarithmic-variation proof applies. Its volume factor is \((2N^{-5})^N[(k_N+i)/(2\pi i)]^N\), with the corresponding \(U(N)\) Cartan normalization. The added center interval changes the logarithm only by \(O(\log N)\), so this full-dimensional product patch also has rate \(P_*+\chi\). No positive \(N\)-dimensional measure is inferred from the trace-zero slice alone.

## Absolute-complement obstruction

The density (6) is different from \(T\), since \(b>0\). The empirical measures of its midpoint arrays converge to \(\mu\), while every point in the triangular \(N^{-5}\) box of the preceding batch converges to \(T\). A fixed continuous test function separates these two limits. Therefore the two boxes, including their Weyl translates, are disjoint for all sufficiently large \(N\).

Let \(\mathcal C_N\) denote the full physical determinant-one common cycle and \(\mathcal Q_N^\triangle\) that triangular box. Equation (23) proves

$$
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\int_{\mathcal C_N\setminus\mathcal Q_N^\triangle}
|\Omega_{N,\delta_N}|
\ge P_*+\chi>P_*.}
\tag{24}
$$

The same conclusion holds after deleting any shrinking empirical neighborhood of the triangular density that does not contain \(\mu\). Hence a triangle-versus-complement argument based on absolute domination cannot close the signed pressure on this contour.

There is also a direct operator consequence. Suppose a trace-class contour representation \(\mathsf A_N\) has the actual full physical diagonal density, so that diagonal trace duality applies as in [the elliptic trace note](finite-beta-elliptic-trace-complement.md). Then

$$
\|\mathsf A_N\|_1
\ge\int |a_N(\theta,\theta)|\,d\theta,
\qquad
\liminf_{N\to\infty}N^{-2}\log\|\mathsf A_N\|_1
\ge P_*+\chi.
\tag{25}
$$

For every trace-class subtraction \(\mathsf B_N\) with
\(\limsup N^{-2}\log\|\mathsf B_N\|_1\le P_*\), the reverse triangle inequality gives the same lower rate \(P_*+\chi\) for
\(\|\mathsf A_N-\mathsf B_N\|_1\).
The bounded abelian factor in the \(U(N)\) trace convention does not change these rates.

The new product-cycle geometry removes a contour obstruction, but it does not turn the complete physical source into an absolutely dominated triangular saddle. Even within its original straight sector there is the explicit integrated excess above. A successful completion must sum the corresponding oscillations or identify their cancellation on a different signed representative.
