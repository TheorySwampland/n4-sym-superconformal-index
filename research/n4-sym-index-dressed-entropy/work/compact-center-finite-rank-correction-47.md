# Finite correction to the signed Gaussian center integral

Date: 2026-10-25. Batch 47, baseline `6ef4c95`. The exploration entry was reread in full. The actual normalized physical index can be reduced to one finite projection of the constrained Haar shape functional on a compact center region. The projection retains $P_1=0$, the coarea factor, and every physical source phase. Its error can be made smaller than any prescribed $e^{-\eta N^2}$ using a Laurent degree cutoff $O(N^2)$ and a finite Fourier radius $\exp(O(N))$.

Subtracting the exactly contracted Gaussian model gives an explicit finite correction $\Delta_N^{\mathrm{fin}}$ for which

$$
R_N-1=\Delta_N^{\mathrm{fin}}+O(e^{-\kappa N^2}),\qquad \kappa>0.
\tag{1}
$$

The finite correction's signed size is not bounded here. Equation (1) is an actual exponentially accurate constrained projection, rather than a formal delta-function expansion or a Gaussian replacement of the shape measure. It isolates the remaining physical cancellation in a specified finite family. The derivation awaits separate review.

## Exact normalized compact period

Keep the physical parameters, normalization, and complete height-$49/100$ profile of [batch 46](centered-gaussian-profile-46.md):

$$
p=e^{-13/170-5\pi i/102},\quad q=p^{50},\quad
\xi=ie^{-13/10},\quad
f_k=1-\frac{(1-\xi^k)^3}{(1-p^k)(1-q^k)},\quad
C_*=\prod_{k\ge1}(1-f_k),
$$
$$
R_N=C_*\int_{U(N)}\exp\left(\sum_{k\ge1}\frac{f_k}{k}|P_k(U)|^2\right)dU,
\qquad c(r)=re^{i\psi(r)},\qquad Y=\frac{49}{100}.
\tag{2}
$$

For centered shape eigenvalues $w_j$ define

$$
d\sigma_N(w)=(N^2-|P_2(w)|^2)\delta^{(2)}(P_1(w))\,d\mu_N(w).
\tag{3}
$$

Let $F_N(c;w)$ be the full normalized transported insertion: it includes $C_*$, the complete physical product evaluated at $M_c(w_j)$, and

$$
(1-c^2)^{N^2-2}\prod_{j=1}^N(1+cw_j)^{-N}(1+c/w_j)^{-N}.
\tag{4}
$$

The complete product interpretation is used when the original mode series is outside its first convergence annulus. The established nesting domain gives its holomorphic continuation and preserves the physical observable. Set

$$
\mathcal C_N(c)=\int F_N(c;w)\,d\sigma_N(w),\qquad
j(r)=re^{2i\psi(r)}(1+ir\psi'(r)).
\tag{5}
$$

The exact global transport gives

$$
R_N=2\pi\int_0^1j(r)\mathcal C_N(c(r))\,dr.
\tag{6}
$$

The factor $2\pi$ is the common physical rotation. The shape constraint in (3) is not a condition on the physical trace after applying $M_c$.

Fix a target exponent $\eta>0$. The [actual boundary estimate](one-nome-center-boundary-suppression-46.md) supplies a fixed $\delta_\eta>0$, independent of rank, such that with $r_0=1-\delta_\eta$,

$$
\left|R_N-2\pi\int_0^{r_0}j(r)\mathcal C_N(c(r))\,dr\right|
\le e^{-\eta N^2},\qquad N\ge6.
\tag{7}
$$

Include the fixed modulus $|C_*|$ in its comparison constant when choosing $\delta_\eta$, so that (7) has exactly the displayed normalization. The width can be very small. Only its positivity and independence of $N$ are used here.

## A finite projection retaining the exact constraint

The new [constrained projection theorem](centered-haar-finite-projection-47.md) applies uniformly on $0\le r\le r_0$. It first takes the balanced Laurent part of $F_N$ and truncates its total Laurent degree at $2D_N$, producing $P_{N,D_N}(c;w)$. Balance is obtained by common rotation of the shape variables; this leaves the integral against (3) unchanged. Uniform holomorphy on a fixed shape annulus gives a cutoff

$$
D_N=O_{r_0,\eta}(N^2)
\tag{8}
$$

with exponentially small error after integration against the actual positive measure $\sigma_N$. The coarea factor remains outside this first truncation.

Expand the resulting balanced insertion in finite Schur pairs:

$$
(N^2-P_2P_{-2})P_{N,D_N}(c;w)
=\sum_{\lambda,\mu}\beta^{(N)}_{\lambda\mu}(c)
s_\lambda(w)s_\mu(w^{-1}),
$$
$$
|\lambda|=|\mu|\le D_N+2,\qquad
\ell(\lambda),\ell(\mu)\le N.
\tag{9}
$$

Fourier inversion of the two-dimensional delta function, followed by rotation invariance and Andreief's identity, gives the finite Fourier-disk projection

$$
\boxed{
\mathcal T_N(c)
=\frac1{2\pi}\int_0^{T_N}t
\sum_{\lambda,\mu}\beta^{(N)}_{\lambda\mu}(c)
\det\left[J_{\lambda_i-\mu_j-i+j}(t)\right]_{i,j=1}^N\,dt.
}
\tag{10}
$$

The Bessel phases cancel because the two partitions have equal size. The theorem bounds the discarded Fourier integral using an order-uniform bound on $J_n(t)$. It chooses

$$
T_N=\exp(O_{r_0,\eta}(N))
\tag{11}
$$

and proves the actual, uniform coarea estimate

$$
\boxed{
\sup_{0\le r\le r_0}
|\mathcal C_N(c(r))-\mathcal T_N(c(r))|
\le e^{-\eta N^2},\qquad N\ge7.
}
\tag{12}
$$

All constants and cutoff choices are explicit in the projection note. In particular, (12) is not obtained by leaving a Gaussian smoothing width in the constraint. It bounds the ordinary unsmoothed delta functional itself. The Fourier integral in (10) is over a compact interval and a finite sum of Toeplitz minors. After $z=t^2/4$, its endpoint evaluation belongs to a finite Bessel module with one antiderivative component. There is no assertion that the number or size of the coefficient functions in (9) is polynomial in rank.

Put

$$
\mathcal I_N^{\mathrm{fin}}(r_0)
=2\pi\int_0^{r_0}j(r)\mathcal T_N(c(r))\,dr,
\qquad
J_0=\sup_{0\le r\le1}|1+ir\psi'(r)|.
\tag{13}
$$

The center integral is over a fixed compact interval. Equations (7) and (12) yield the explicit full-period error

$$
\boxed{
|R_N-\mathcal I_N^{\mathrm{fin}}(r_0)|
\le(1+\pi J_0r_0^2)e^{-\eta N^2},\qquad N\ge7.
}
\tag{14}
$$

The source has not been replaced by a finite collection of modes. The finite coefficients in (9) come from the complete holomorphic physical product.

## Finite correction to the contracted Gaussian model

The signed Gaussian model on the same profile is already known exactly. Write $x=c^2$ and

$$
a(x)=1+(1-x)^2\sum_{m\ge1}m
\left(\frac1{1-f_m}-1\right)x^{m-1},
$$
$$
F(x)=\frac{x}{a(x)},\qquad
H(x)=\frac{1+x}{1-x}+x\frac{a'(x)}{a(x)}.
\tag{15}
$$

Its complete coarea-weighted center integral is

$$
\mathcal I_N^{\mathrm G}(r_0)
=1-H(c(r_0)^2)e^{-N^2F(c(r_0)^2)}.
\tag{16}
$$

The complete-profile certificate from batch 46 proves $|a|>1/8$ and $\operatorname{Re}F(c(r)^2)>4r^2/5$. No certificate is rerun here.

Define the finite, source-dependent correction

$$
\boxed{
\Delta_N^{\mathrm{fin}}
=\mathcal I_N^{\mathrm{fin}}(r_0)-\mathcal I_N^{\mathrm G}(r_0).
}
\tag{17}
$$

Combining (14)--(17) gives the quantitative version of (1):

$$
\boxed{
|R_N-1-\Delta_N^{\mathrm{fin}}|
\le(1+\pi J_0r_0^2)e^{-\eta N^2}
+|H(c(r_0)^2)|e^{-4r_0^2N^2/5},\qquad N\ge7.
}
\tag{18}
$$

The two prefactors are fixed independently of rank. Thus the error is exponentially small with any rate strictly smaller than $\min(\eta,4r_0^2/5)$. This isolates the entire remaining difference from the stable Gaussian value in a finite constrained Haar projection. It also applies to the physical finite bath operator: [batch 45](frozen-first-mode-degree-exclusion-45.md) bounds $|R_N-\widetilde{\mathcal Y}_N(g_*,0)|$ by $82e^{64+67N-17N^2/5}$, which can simply be added to the right side of (18).

## Location of the rank boundary term

The projection note also identifies which algebra can produce the difference in (17). The charge-$N$ Möbius generator, including the Haar half-Jacobian, acts on Schur functions by adding or removing a box with coefficient $N+\operatorname{content}(\square)$. A box crossing into row $N+1$ has content $-N$, so this coefficient vanishes. Consequently that generator commutes exactly with the Schur cutoff $\ell(\lambda)\le N$.

In contrast, for the compressed Hall creation and annihilation operators $A_N=\Pi_Np_1\Pi_N$ and $A_N^\dagger=\Pi_N\partial_{p_1}\Pi_N$,

$$
\boxed{[A_N^\dagger,A_N]=I_{\mathcal H_N}-\Pi_{\ell(\lambda)=N}.}
\tag{19}
$$

Thus source multiplication has an explicit boundary term even though the exact Möbius change of variables preserves the rank cutoff. This distinction prevents attributing the finite correction to a spurious failure of the center transport itself.

Equation (18) is the new controlled reduction. It does not show that $\Delta_N^{\mathrm{fin}}$ is small, establish a zero gap, or settle the physical pressure. The remaining task is a signed estimate of this actual source-dependent finite correction, or an all-shape bound on the compact intervals where it has not yet been controlled. No additional numerical scan, old certificate rerun, or separate review is used in this construction.
