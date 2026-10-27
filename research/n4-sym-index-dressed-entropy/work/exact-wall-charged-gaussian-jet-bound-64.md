# Exact-wall charged Gaussian jet bound

Batch 64. Baseline: `74733d0`.

The full analytic Taylor insertion of a nonneutral physical cluster can be absorbed into one Gaussian oscillator functional. Its number of color coordinates is fixed at 100. Pairing this functional with the actual iterated current state bounds the complete physical internal residue by \(\exp[O(m^2)]\), including a Taylor order proportional to \(m^2\). No expansion into separate high-degree marked monomials is required.

Together with the bounded independent-anchor projection, this gives a finite quadratic upper-pressure bound for the complete averaged seedless sector, with an explicit constant defined below. The constant has not been shown to lie below the gravitational rate. The remaining charged center integrals in mixed seeded forests are still outside this uniform estimate.

## Exact normalized physical jet

Use the full wall pair \(W\), torsion group \(G\), and divisor matrix \(V\) of the preceding batches. At every \(g\in G\), write

\[
 W(ge^t)=c_g t^{v(g)}h_g(t),\qquad
 c_g\ne0,\qquad h_g(0)=1.
 \tag{1}
\]

Choose a common \(0<\rho\le1\) on whose closed disc every \(h_g\) is holomorphic and nonzero. Fix its analytic logarithm with value zero at the origin:

\[
 \log h_g(t)=\sum_{k\ge1}\ell_{g,k}t^k,
 \qquad (L_k)_{gh}=\ell_{g/h,k}.
 \tag{2}
\]

The complete neutral orbit identity implies \(L_k\nu=0\) for every \(\nu\in\ker V\). The extension from integral nonnegative neutral occupations to the entire kernel is the same rational-kernel argument used in [the matching analysis](exact-wall-neutral-block-matching-62.md). Inversion symmetry gives

\[
 L_k^{\mathsf T}=(-1)^kL_k.
 \tag{3}
\]

Keep the rank-100 complex charge matrix \(A\) from [the oscillator construction](exact-wall-neutral-flag-oscillator-bound-63.md): its columns are \(\alpha_g\), with \(A^{\mathsf T}A=V\) and \(\ker A=\ker V\). Fix any right inverse \(T\), so \(AT=1\), and set

\[
 K_k=T^{\mathsf T}L_kT,
 \qquad L_k=A^{\mathsf T}K_kA,
 \qquad K_k^{\mathsf T}=(-1)^kK_k.
 \tag{4}
\]

These are identities of the complete analytic pair, including all regular jets. They do not require the occupation being studied to be neutral.

For a cluster of \(m\) original particles, define its charge moments

\[
 q_r=\sum_{i=1}^m\alpha_{g_i}t_i^r\quad(r\ge1),
 \qquad q=q_0=\sum_{i=1}^m\alpha_{g_i},\qquad t_m=0.
 \tag{5}
\]

Its normalized analytic factor \(U(t)=\prod_{i<j}h_{g_i/g_j}(t_i-t_j)\) satisfies the exact convergent germ identity

\[
 \boxed{
 \log U(t)=
 \sum_{r\ge1}q_r^{\mathsf T}K_rq
 +\frac12\sum_{r,s\ge1}
 (-1)^s\binom{r+s}{r}
 q_r^{\mathsf T}K_{r+s}q_s.
 }
 \tag{6}
\]

To check (6), express the logarithm as one half of the ordered pair sum and expand \((t_i-t_j)^k\). The terms with one power-sum index zero combine into the first sum by (3). The apparent diagonal particle terms cancel because \((t_i-t_i)^k=0\). Thus every analytic interaction is retained; only its variables have been grouped into charge moments.

## Gaussian oscillator functional

Use the ordinary positive oscillator adjoints and energy \(H=\sum_{r\ge1}r a_r^{\dagger}a_r\) of batch 63. The bilinear charge form remains complex and indefinite. Define the following formal functional in charge sector \(q\):

\[
 \langle\mathcal G_q|=
 \langle q|\exp\!\left[
 \sum_{r\ge1}\sqrt r\,(K_rq)^{\mathsf T}a_r
 +\frac12\sum_{r,s\ge1}
 (-1)^s\sqrt{rs}\binom{r+s}{r}
 a_r^{\mathsf T}K_{r+s}a_s
 \right].
 \tag{7}
\]

It is initially a well-defined functional on finite oscillator polynomials. The quadratic coefficient is symmetric under transposition of the combined oscillator indices, by (4). Pairing (7) with the coherent creation factor \(\exp(\sum_r q_r^{\mathsf T}a_r^{\dagger}/\sqrt r)|q\rangle\) gives exactly \(U(t)\) from (6).

Let \(u_\gamma\) be the actual iterated 0-product state of the cluster's inherited internal collision flag. No neutral-block factorization is assumed. Its charge is \(q\) and its conformal weight is one. Hence it lies entirely at oscillator level

\[
 \boxed{J=1-\frac{q^2}{2}.}
 \tag{8}
\]

If \(J<0\), the state and the internal residue vanish. Otherwise the complete internal physical residue is

\[
 \boxed{
 \operatorname{Res}_{\gamma}
 \left[\prod_{i<j}W\!\left((g_i/g_j)e^{t_i-t_j}\right)
 \prod_{i<m}dt_i\right]
 =a(n)\,\epsilon_\gamma
 \langle\mathcal G_q|u_\gamma\rangle,
 \qquad a(n)=\prod_{i<j}c_{g_i/g_j},\quad
 |\epsilon_\gamma|=1.
 }
 \tag{9}
\]

The unit cocycle phase is the one carried by the ordered lattice-current correlation. Equation (9) follows before taking residues by normal ordering the full product of elementary currents: its creation part has moments (5), its rational factor is the complete homogeneous divisor product, and (7) supplies precisely the full analytic factor. The original flag, all high-order residues, and the leading physical scalar remain unchanged.

In particular (9) avoids replacing a Taylor insertion of degree \(J\) by a sum of separate marked flags. When \(q=0\), the linear term in (7) vanishes and the functional has only even oscillator levels. Its level-one pairing is zero, recovering the unmarked neutral cancellation.

## Explicit damping bound

The constants needed to make (7) bounded depend only on fixed physical data. Set

\[
 L_0=\max_{g\in G,\ |t|=\rho}|\log h_g(t)|,
 \qquad K=200L_0\|T\|^2.
 \tag{10}
\]

Cauchy's estimate and (4) give \(\|K_k\|\le K\rho^{-k}\). Introduce

\[
 u=\frac1{4\sqrt{K+1}},\qquad
 s=\frac{\rho u}{2},\qquad v=\frac{s}{\rho}=\frac u2.
 \tag{11}
\]

The damped functional \(\langle\mathcal G_q|s^H\) has quadratic oscillator matrix \(B_s\) and linear vector \(\eta_s\). Their blocks are those in (7), multiplied by \(s^{r+s}\) and \(s^r\), respectively. Since \(\binom{r+s}{r}\le2^{r+s}\),

\[
 \begin{aligned}
 \|B_s\|&\le
 b:=K\left[\frac{u}{(1-u)^2}\right]^2<\frac12,\\
 \|B_s\|_{\mathrm{HS}}^2&\le
 H_2:=100K^2
 \left[\frac{u^2}{(1-u^2)^2}\right]^2,\\
 \|\eta_s\|^2&\le
 E_2\|q\|^2,
 \qquad E_2=K^2\frac{v^2}{(1-v^2)^2}.
 \end{aligned}
 \tag{12}
\]

For the first line use \(\sum_{r\ge1}\sqrt r\,u^r\le u/(1-u)^2\). Since \(u\le1/4\), its right side is at most \(16/81\), strictly below one half. The Hilbert--Schmidt bound uses the fixed oscillator color dimension 100.

A complex symmetric Gaussian matrix with operator norm at most \(b<1\) defines a Fock functional. Diagonalizing its compact symmetric matrix into one-mode Gaussian factors gives

\[
 \log\|\langle\mathcal G_q|s^H\|
 \le\frac{\|B_s\|_{\mathrm{HS}}^2}{4(1-b^2)}
     +\frac{\|\eta_s\|^2}{2(1-b)}
 \le C_0+C_1\|q\|^2,
 \tag{13}
\]

\[
 C_0=\frac{H_2}{4(1-b^2)},\qquad
 C_1=\frac{E_2}{2(1-b)}.
 \tag{14}
\]

For clarity, the norm squared of a one-mode factor with real singular value \(0\le\sigma<1\) and linear parameter \(\eta\) is
\((1-\sigma^2)^{-1/2}\exp[(|\eta|^2+\sigma\operatorname{Re}\eta^2)/(1-\sigma^2)]\).
Bounding its exponent by \(|\eta|^2/(1-\sigma)\), then using the Hilbert--Schmidt sum, proves (13). Thus no positivity of the physical charge form or of the analytic pair coefficients is assumed.

For a vector at the actual level (8), the damping gives the finite bound

\[
 \boxed{
 |\langle\mathcal G_q|u_\gamma\rangle|
 \le s^{-J}e^{C_0+C_1\|q\|^2}\|u_\gamma\|.
 }
 \tag{15}
\]

The penalty is linear in the Taylor order \(J\), not \(J\log J\).

## Complete internal-residue estimate

An arbitrary 0-product tree expands into at most \(2^m\) words of elementary 0-modes. They all preserve total conformal weight one. At the stage containing \(j\) original labels, the complete divisor inequality gives

\[
 L_j\le1+cj^2,\qquad c=\frac{33}{68}.
 \tag{16}
\]

Apply the exact damped elementary-mode estimate from batch 63. Here no complementary neutral charge is available, so \(j\) replaces \(\min(j,m-j)\). Its optimized sum yields

\[
 \|u_\gamma\|
 \le\exp\!\left[2\beta m^2+O(m\log(m+1))\right],
 \qquad \beta=0.758611233820773150\ldots.
 \tag{17}
\]

The auxiliary Hermitian charge norm satisfies \(\|q\|^2\le\kappa m^2\), where \(\kappa=\kappa_++\kappa_-=7.767332683925874\ldots\), while \(J\le1+cm^2\). Consequently every complete physical internal flag obeys

\[
 \boxed{
 |\operatorname{Res}_{\gamma}F_m|
 \le |a(n)|\,
 \exp\!\left[C_{\mathrm{int}}m^2+O(m\log(m+1))\right],
 \quad
 C_{\mathrm{int}}=2\beta+\kappa C_1+c\log(1/s)<\infty.
 }
 \tag{18}
\]

Every constant in (18) is defined by the fixed complete pair, a fixed charge right inverse, and a fixed analytic disc. In particular it is uniform over all occupations and primitive flags. The constant has not been optimized or certified below the gravitational rate.

## Actual sector and remaining center

In the [independent-anchor projection](exact-wall-independent-anchor-projection-63.md), a seedless terminal path has a single physical-root component. Its projected insertion is a scalar of size \(\exp[O(N\log N)]\). Thus (18) applies directly to that full path, including its macroscopic nonneutral Taylor order. The number of paths has the same subquadratic logarithmic cost.

For example, with
\(L_c=\max_{g\in G}\log^+|c_g|\), one has \(|a(n)|\le\exp[L_cN(N-1)/2]\). Restoring \(C^{N-1}/N!\) therefore gives the complete signed-sector estimate

\[
 \boxed{
 \limsup_{N\to\infty}\frac1{N^2}
 \log\left|
 \mathbb A_{\mathbf b}\mathcal I_N^{\mathrm{seedless}}
 \right|
 \le C_{\mathrm{int}}+\frac{L_c}{2}<\infty.
 }
 \tag{19}
\]

This is an upper bound for the complete averaged seedless sector, including its nonneutral occupations. It is neither a claim that the bound is sharp nor a proof that it lies below the target rate.

For a seeded mixed forest, internal derivatives also strike the full cross-component physical factors. Those factors must remain inside the center-dependent functional; (18) cannot be applied after deleting them. When other centers stay a fixed distance from the divisor, their analytic insertions can be included as further linear terms in the charge moments, with constants depending on that distance. The actual separated center circles can approach divisor classes as rank grows, so this observation alone is not a uniform full-period estimate.

The [neutral-center winding reduction](exact-wall-neutral-center-winding-64.md) integrates seeded neutral components exactly and retains their scalar pairing with the charged remainder. General charged center components, including the all-singleton projected forest, still require an actual estimate of their complete center integral. The present endpoint closes the generic high-order Taylor-cost issue for an isolated full physical internal flag and for the complete averaged seedless sector; it does not close that remaining center problem.
