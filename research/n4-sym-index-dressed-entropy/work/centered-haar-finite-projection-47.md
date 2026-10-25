# A controlled finite projection of the centered Haar functional

Date: 2026-10-25. Batch 47, baseline `6ef4c95`. The exploration entry was reread in full. On every fixed compact part $0\le r\le r_0<1$ of the actual center profile, the complete normalized physical insertion admits a finite constrained Haar projection with arbitrary error $e^{-\eta N^2}$. The projection retains the exact coarea polynomial and finite-rank Schur restriction. It is a finite sum of Toeplitz minors of ordinary Bessel functions, integrated over an explicitly bounded Fourier interval. The required balanced polynomial degree is $O(N^2)$ and the Fourier endpoint is $\exp[O(N)]$ at fixed $r_0,\eta$.

The construction is analytical and introduces no Gaussian replacement. Its remaining finite signed value is not bounded here. A structural calculation also locates the actual Schur restriction: the weighted Möbius generator commutes with the length cutoff exactly, whereas ordinary source multiplication has a nonzero boundary commutator. No computation, old rerun, or independent review was performed. The new derivation awaits separate review.

## Normalized compact insertion

Use the physical parameters and complete product from [global center transport](one-nome-global-center-transport-45.md):

$$
p=e^{-13/170-5\pi i/102},\quad q=p^{50},\quad
\xi=ie^{-13/10},\quad \theta=13/10,\quad Y=49/100,
$$
$$
f_m=1-\frac{(1-\xi^m)^3}{(1-p^m)(1-q^m)},\qquad
C_* =\prod_{m\ge1}(1-f_m).
$$

Let $c(r)=re^{i\psi(r)}$ be the actual profile of that note, and write $M_c(w)=(w+c)/(1+cw)$. Its image-circle height is at most $Y$. On the centered-shape space, define

$$
\begin{aligned}
F_N(c;w)={}&C_*(1-c^2)^{N^2-2}
\prod_{j=1}^N(1+cw_j)^{-N}(1+c/w_j)^{-N}\\
&\hspace{8mm}\cdot G_{\rm full}(M_c(w_1),\ldots,M_c(w_N)).
\end{aligned}
\tag{1}
$$

Here $G_{\rm full}$ is the complete product continuation of $\exp[\sum_{m\ge1}f_mP_mP_{-m}/m]$. In particular, $C_*$ is included in (1). The exact normalized index is

$$
R_N=2\pi\int_0^1 r e^{2i\psi(r)}(1+ir\psi'(r))
\left[\int F_N(c(r);w)\,d\sigma_N(w)\right]dr,
\tag{2}
$$

where

$$
d\sigma_N=(N^2-|P_2|^2)\delta^{(2)}(P_1)\,d\mu_N.
$$

The common rotation was integrated using rotational invariance of $\sigma_N$. Its mass bound is [equation (9a) of the centered-shape construction](one-nome-conformal-center-cycle-44.md), with every bath coefficient set to zero:

$$
\sigma_N(1)\le K_N:=\frac{4e^2}{\pi}N^4.
\tag{3}
$$

## Explicit uniform annulus

Fix $r_0<1$ and set

$$
\Lambda=Y+\sqrt{1+Y^2},\qquad
\epsilon_0=\frac{e^\theta/\Lambda-\Lambda}{2(1+e^\theta)}>0,
$$
$$
\rho=1+\min\left\{\frac{1-r_0}{2(1+r_0)},
\frac{\epsilon_0(1-r_0)^2}{8}\right\}>1,
\qquad
A=\frac{\Lambda+\epsilon_0}{\Lambda^{-1}-\epsilon_0}<e^\theta.
\tag{4}
$$

For $0\le r\le r_0$ and $\rho^{-1}\le|w|\le\rho$,

$$
\Lambda^{-1}-\epsilon_0\le|M_{c(r)}(w)|
\le\Lambda+\epsilon_0.
\tag{5}
$$

Indeed, the unit-circle image has radii between $\Lambda^{-1}$ and $\Lambda$. Along the radial segment from $w/|w|$ to $w$, one has $|1+cz|\ge1-r_0\rho\ge(1-r_0)/2$ and therefore $|M_c'(z)|\le8/(1-r_0)^2$. Equation (4) bounds the change in $M_c$ by $\epsilon_0$. The definition of $\epsilon_0$ gives the strict inequalities in (4)--(5).

All transformed particle ratios and their inverses have modulus at most $A$. Since $A|\xi|<1$, every chiral denominator is separated from zero. Thus (1) is holomorphic on a neighborhood of the full closed polyannulus in (5), uniformly for the specified center interval.

Here is a completely explicit bound for its modulus. Put $s=|p|$, $t=|q|$, $v=|\xi|$, and

$$
b_m=\frac{s^m}{1-s^m}+\frac{t^m}{1-t^m}
+\frac{3(v^m+v^{2m})}{(1-s^m)(1-t^m)}\ge|f_m|,
$$
$$
c_0=\sum_{m\ge1}\log(1+b_m),\qquad
c_1=\sum_{m\ge1}\frac{b_m}{m},
$$
$$
V_A=\prod_{a\ge1}(1+As^a)^2\prod_{b\ge1}(1+At^b)^2
\prod_{a,b\ge0}
\left[\frac{1+Av^2s^at^b}{1-Avs^at^b}\right]^6.
\tag{6}
$$

All these positive sums and products converge. The complete vector and chiral product gives

$$
\boxed{
\sup_{\substack{0\le r\le r_0\\\rho^{-1}\le|w_j|\le\rho}}
|F_N(c(r);w)|\le M_N,
\quad
M_N=\exp\left[c_0+c_1N+
N^2\log\frac{1+r_0^2}{(1-r_0\rho)^2}
+\frac{N^2}{2}\log V_A\right].
}
\tag{7}
$$

The self-pair factor is bounded by $e^{c_1N}$, the normalization by $e^{c_0}$, and every unordered pair by $V_A$. This bound is used only for truncation errors; the finite coefficients below retain their complex physical values.

## Finite balanced Laurent projection

Expand (1) on its polyannulus:

$$
F_N(c;w)=\sum_{\alpha\in\mathbb Z^N}a_\alpha(c)w^\alpha,
\qquad |a_\alpha(c)|\le M_N\rho^{-|\alpha|_1}.
\tag{8}
$$

The coefficients are the ordinary Laurent coefficients, or equivalently the finite-dimensional Cauchy integrals on the unit torus. Only $\sum_j\alpha_j=0$ contributes against $\sigma_N$. Define

$$
P_{N,D}(c;w)=
\sum_{\substack{\alpha\in\mathbb Z^N\\\sum_j\alpha_j=0\\|\alpha|_1\le2D}}
a_\alpha(c)w^\alpha.
\tag{9}
$$

It is symmetric and balanced, with positive and negative degree at most $D$. Write $S_u=(u+1)/(u-1)$ for $u>1$. Summing (8) gives

$$
\|P_{N,D}\|_{\mathrm{Laurent},1}\le M_NS_\rho^N,
$$
$$
\left|\int[F_N-P_{N,D}]\,d\sigma_N\right|
\le K_NM_NS_{\sqrt\rho}^N\rho^{-D}.
\tag{10}
$$

For the remainder, split $\rho^{-|\alpha|_1}$ into two equal powers and use $|\alpha|_1>2D$. The estimate applies to the rotational average of $F_N$, which has the same $\sigma_N$ integral.

For a requested $\eta>0$, the explicit integer

$$
\boxed{
D_N^{\mathrm{shape}}=
\left\lceil\frac{\eta N^2+\log(2K_NM_N)+N\log S_{\sqrt\rho}}
{\log\rho}\right\rceil
}
\tag{11}
$$

makes this first error at most $e^{-\eta N^2}/2$. At fixed $r_0,\eta$, this is $O(N^2)$. It is a new shape-variable cutoff, not a change to the native cutoff $348N^2$ or the previously retained canonical bath degrees.

## Exact constrained finite-rank functional

For a balanced Laurent polynomial $P$, let

$$
B_P(w)=(N^2-P_2(w)P_{-2}(w))P(w).
$$

Its coefficient norm is at most $2N^2\|P\|_{\mathrm{Laurent},1}$. Define its ordinary Haar Fourier transform

$$
\mathscr B_P(t)=\int_{U(N)}B_P(U)
e^{it(P_1(U)+P_{-1}(U))/2}\,d\mu_N(U).
\tag{12}
$$

For $N\ge7$ the exact coarea functional is the absolutely convergent one-dimensional integral

$$
\boxed{
\int P\,d\sigma_N=\frac1{2\pi}\int_0^\infty t\,\mathscr B_P(t)\,dt.
}
\tag{13}
$$

This is the radial Fourier inversion of $\delta^{(2)}(P_1)$; rotational invariance of $B_P$ makes the Fourier direction immaterial. The decay proved below justifies inversion by an initial Gaussian regularization followed by dominated convergence. It gives the continuous density at zero and agrees with the coarea interpretation used in (3), including its vanishing weight at the exceptional balanced antipodal configurations.

There is a finite Schur implementation of (12). A symmetric balanced Laurent polynomial of positive and negative degree at most $D$ is a linear combination of $s_\lambda(w)s_\mu(w^{-1})$ with $|\lambda|=|\mu|\le D$. One may obtain this expansion by inclusion-exclusion on coinciding indices of symmetric Laurent monomials, then Frobenius expansion of the resulting positive and negative power sums. Thus write

$$
B_P(w)=\sum_{\substack{|\lambda|=|\mu|\le D+2\\
\ell(\lambda),\ell(\mu)\le N}}
\beta_{\lambda\mu}\,s_\lambda(w)s_\mu(w^{-1}).
$$

Weyl integration and the determinant identity give exactly

$$
\boxed{
\mathscr B_P(t)=\sum_{\lambda,\mu}\beta_{\lambda\mu}
\det\left[J_{\lambda_i-\mu_j-i+j}(t)\right]_{i,j=1}^N.
}
\tag{14}
$$

The intermediate entries are $I_k(it)=i^kJ_k(t)$. Their row and column phases cancel because $|\lambda|=|\mu|$. The partitions are restricted to length at most $N$ throughout; no Hall/Gaussian replacement occurs.

## Uniform Fourier tail and finite cutoff

For every integer $n$ and $t\ge1$, the elementary uniform estimate

$$
|J_n(t)|\le4t^{-1/3}
\tag{15}
$$

suffices. One proof starts from the integral with phase $t\sin\theta-n\theta$. For $t\ge8$, remove the set $|\sin\theta|<t^{-1/3}$, whose length is at most $8t^{-1/3}$. On the two remaining intervals the second derivative has magnitude at least $t^{2/3}$ and constant sign. The elementary second-derivative oscillatory estimate $8\lambda^{-1/2}$ on each interval bounds their total by $16t^{-1/3}$. Division by $2\pi$ gives (15). That second-derivative estimate follows by separating $|\phi'|\le\sqrt\lambda$ and integrating by parts on the two remaining monotone pieces. For $1\le t\le8$, use $|J_n(t)|\le1$.

Expanding the two Weyl determinants for a Laurent monomial gives $N!$ after the Haar factor $1/N!$ is included. Therefore, without estimating any Schur change-of-basis coefficients,

$$
|\mathscr B_P(t)|\le
2N^2\|P\|_{\mathrm{Laurent},1}\,N!\,4^Nt^{-N/3}.
\tag{16}
$$

For $N\ge7$ and $T\ge1$, equations (13) and (16) prove

$$
\left|\int P\,d\sigma_N-
\frac1{2\pi}\int_0^Tt\mathscr B_P(t)dt\right|
\le\frac{N!N^24^N\|P\|_{\mathrm{Laurent},1}}
{\pi(N/3-2)}T^{2-N/3}.
\tag{17}
$$

Set

$$
B_N^{\mathrm{tail}}=
\frac{N!N^24^NM_NS_\rho^N}{\pi(N/3-2)},
\qquad
\boxed{
T_N=\max\left\{1,
\left(2B_N^{\mathrm{tail}}e^{\eta N^2}\right)^{1/(N/3-2)}\right\}.
}
\tag{18}
$$

Then the Fourier error is at most $e^{-\eta N^2}/2$. At fixed $r_0,\eta$, $\log T_N=O(N)$.

Combining the two projections, with $D=D_N^{\mathrm{shape}}$, gives the actual finite constrained operator

$$
\boxed{
\mathcal T_{N,D,T}(c)=\frac1{2\pi}\int_0^{T_N}
t\sum_{\lambda,\mu}\beta_{\lambda\mu}(c)
\det[J_{\lambda_i-\mu_j-i+j}(t)]\,dt,
}
\tag{19}
$$

where $\beta(c)$ is obtained from $B_{P_{N,D}(c)}$. Its uniform physical error is

$$
\boxed{
\sup_{0\le r\le r_0}
\left|\int F_N(c(r);w)d\sigma_N(w)
-\mathcal T_{N,D,T}(c(r))\right|
\le e^{-\eta N^2},\qquad N\ge7.
}
\tag{20}
$$

There is no unbounded auxiliary integral in (19). Integer Bessel recurrences place its integrand in the same finite module as the earlier Toeplitz-minor seed, with ordinary $J$ in place of $I$. In the variable $z=t^2/4$, set $a=J_0(2\sqrt z)$, $b=J_1(2\sqrt z)/\sqrt z$. Then $a'=-b$, $b'=(a-b)/z$, so their degree-$N$ monomials span an $(N+1)$-component system. One antiderivative component computes (19), giving a finite $(N+2)$-component system. Apparent Laurent poles at zero cancel in the complete entire integrand.

The Laurent coefficients in (8) are exact specified coefficients, not free inputs. If finite sampling is preferred, a tensor grid of $L$ roots of unity gives their trapezoidal approximations with alias error

$$
\sum_{\substack{|\alpha|_1\le2D\\\sum\alpha_j=0}}
|\widehat a_\alpha-a_\alpha|
\le(4D+1)^NM_N\rho^{2D}
\left(S_{\rho^L}^N-1\right).
\tag{21}
$$

This follows by summing $a_{\alpha+L\gamma}$ for $\gamma\ne0$ and using (8). It gives an explicit additional error budget for a wholly finite coefficient evaluation; the convergent physical products in the samples have direct geometric tail enclosures. No assertion of practical complexity is made: constants worsen as $r_0\uparrow1$, and the finite coefficient count can be very large.

## Where the finite-rank restriction enters

Let $\Pi_N$ be the Hall-space projector onto Schur functions of length at most $N$. The holomorphic half-Jacobian of the Möbius transformation gives, on $N$ variables,

$$
\mathscr U_c^{(N)}F(w)
=(1-c^2)^{N^2/2}\prod_j(1+cw_j)^{-N}F(M_cw).
$$

Its generator at zero is

$$
\mathscr D_N=\sum_j(1-w_j^2)\partial_{w_j}-NP_1.
$$

If $\operatorname{ct}(\square)$ denotes column minus row, the Schur branching identities give

$$
\mathscr D_Ns_\lambda
=\sum_{\square\text{ removable}}(N+\operatorname{ct}\square)s_{\lambda-\square}
-\sum_{\square\text{ addable}}(N+\operatorname{ct}\square)s_{\lambda+\square}.
\tag{22}
$$

Every crossing from length $N$ to length $N+1$ uses the box $(N+1,1)$ and has coefficient $N+\operatorname{ct}\square=0$. The reverse crossing also vanishes. Hence $[\Pi_N,\mathscr D_N]=0$, and the same holds for its separate weighted raising and lowering parts. There is no Möbius commutator anomaly at this wall.

Ordinary source multiplication behaves differently. On the finite-length Hall subspace put $A_N=\Pi_Np_1\Pi_N$ and $A_N^*=\Pi_N\partial_{p_1}\Pi_N$. Pieri branching gives the exact defect

$$
\boxed{[A_N^*,A_N]=I_{\operatorname{ran}\Pi_N}-\Pi_{\ell(\lambda)=N}.}
\tag{23}
$$

Indeed, $p_1$ adds the forbidden box with coefficient one whenever $\ell(\lambda)=N$, and removing that box is the only way to return in one step. Thus source multiplication, rather than the weighted Möbius generator, supplies the actual boundary correction. The determinants in (19) retain this finite-rank restriction instead of replacing the commutator by the canonical Gaussian value.

## Relation to the physical endpoint

The separate [actual boundary suppression](one-nome-center-boundary-suppression-46.md) permits $r_0=1-\delta$ with fixed $\delta>0$ chosen so that the omitted physical outer center region is smaller than any prescribed $e^{-\eta N^2}$. Equation (20) then controls the entire retained compact center integral by a finite operator. If $J=\sup_{0\le r\le r_0}|1+ir\psi'(r)|$, its integrated error is at most $\pi r_0^2J e^{-\eta N^2}$.

The [signed Gaussian calculation](conformal-dirichlet-signed-gaussian-46.md) evaluates the corresponding compact Gaussian center integral exactly as one minus an exponentially small endpoint term. Subtracting that known value from the finite compact integral of (19) therefore produces a concrete finite constrained Haar correction, with explicit exponential errors. The established approximation by the retained native family $d<72N^2$ remains available for the same physical endpoint; it is not used to replace the shape measure or its trace constraint.

The new result controls the finite projection and all of its truncation errors. It does not bound the signed size of the resulting compact Haar correction. That remaining quantity is the actual physical comparison with the Gaussian benchmark.
