# Gaussian Ward trace and shuffle operator

The full modewise Gaussian correction in [ward-transfer.md](ward-transfer.md) has an exact spectral representation in the modified Macdonald basis. Its operator is the ratio of two Macdonald evaluation operators. This proves an all-order identity in the original $|q|,|u|<1$ constant-term chamber; it is stronger than the stationary specialization and does not pass through a bounded finite-alphabet approximation. All parameter-resonance denominators cancel in every homogeneous degree. The identity and regularity theorem do not by themselves give the required fixed-radius joint Wiener estimate. A subsequent [finite-time bound](ward-finite-time.md) proves an exponential diagonal estimate on $Q^2+U^2<1$; the uniform extension to independent $Q,U\uparrow1$ remains open.

## Convention

This note stays at zero second Macdonald parameter, as in [ward-particle.md](ward-particle.md). Put

$$
\phi_N=(q;q)_N,\qquad M=(1-q)(1-u),\qquad M_m=(1-q^m)(1-u^m),
$$

and let $B_N$ act diagonally on the $q$-Whittaker basis by

$$
B_NP_\lambda(X;q,0)
=\frac{\phi_N}{\phi_{N-\lambda_1}}
\mathbf1_{\{\lambda_1\le N\}}P_\lambda(X;q,0).
$$

For independent formal activities $b_m$ set

$$
a_m=\frac{b_m}{1+b_m},\qquad
F(\mathbf b)=\prod_{m\ge1}(1+b_m)^{-1}.
$$

The Ward correction and the unperturbed grand series are

$$
\begin{aligned}
\mathcal C_N(\mathbf b;q,u)
&=\sum_{\mathbf k\ge0}\prod_m\frac{b_m^{k_m}}{k_m!}
\operatorname{Tr}\left[u^D
\left(\prod_m\partial_{p_m}^{k_m}\right)
\left(\prod_m\operatorname{ad}_{M_{p_m}}^{k_m}\right)B_N\right],\\
G(\xi;q,u)
&=\frac1{(\xi;q)_\infty(\xi u;u)_\infty}
=\operatorname{Exp}\left[\frac{\xi(1-qu)}{(1-q)(1-u)}\right],\\
\overline{\mathcal C}(\xi;\mathbf b;q,u)
&=G(\xi;q,u)^{-1}\sum_{N\ge0}\frac{\xi^N}{\phi_N}\mathcal C_N(\mathbf b;q,u).
\end{aligned}
$$

Here $\operatorname{ad}_M(B)=[B,M]$, and $\operatorname{Exp}[A]=\exp(\sum_{m\ge1}p_m[A]/m)$ denotes the plethystic exponential. In particular, $p_m[M]=M_m$, rather than $M^m$.

Use the modified Macdonald basis $\widetilde H_\lambda(X;q,u)$ and define its cell alphabet

$$
\mathsf B_\lambda=\sum_{(i,j)\in\lambda}q^{j-1}u^{i-1}.
$$

The evaluation operator $\boldsymbol\Delta_x$ and the ratio $\mathsf R_\xi$ are

$$
\begin{aligned}
\boldsymbol\Delta_x\widetilde H_\lambda
&=\widetilde H_\lambda[1-x]\,\widetilde H_\lambda
=\prod_{(i,j)\in\lambda}(1-xq^{j-1}u^{i-1})\widetilde H_\lambda,\\
\mathsf R_\xi
&=\boldsymbol\Delta_\xi\boldsymbol\Delta_{qu\xi}^{-1}.
\end{aligned}
$$

Finally, $\Psi_{-\mathbf b}$ is the algebra homomorphism determined by $p_m\mapsto-b_mp_m$. The minus sign is attached to each power-sum generator; it is not $(-1)^m$.

## Exact identity

The full Gaussian Ward identity is

$$
\boxed{\quad
\overline{\mathcal C}(\xi;\mathbf b;q,u)
=\operatorname{Tr}_{\Lambda}
\left(\Psi_{-\mathbf b}\,\mathsf R_\xi\right).
\quad}
$$

The trace on the right is well defined formally: the coefficient of an activity monomial $\prod_m b_m^{k_m}$ only involves the finite-dimensional symmetric-function space of degree $\sum_mmk_m$. Its spectral eigenvalue is

$$
R_\lambda(\xi;q,u)
=\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}
{1-\xi q^ju^i}.
$$

The operator trace does not reduce to $\sum_\lambda R_\lambda\prod_m(-b_m)^{n_m(\lambda)}$: $\Psi_{-\mathbf b}$ is diagonal in the power-sum basis, whereas $\mathsf R_\xi$ is diagonal in the modified Macdonald basis. More explicitly, writing $[p_\rho]A p_\rho$ for a matrix diagonal entry,

$$
\overline{\mathcal C}
=\sum_\rho\prod_m(-b_m)^{n_m(\rho)}
[p_\rho]\mathsf R_\xi p_\rho.
$$

### Constant-term realization

Define a vertex operator by

$$
\mathscr D(z)f[X]=\operatorname{Exp}[-zX]\,f[X+M/z].
$$

The normally ordered product is

$$
:\prod_{i=1}^N\mathscr D(z_i):
=\exp\left(-\sum_{m\ge1}\frac{p_m(z)}m p_m(X)\right)
\exp\left(\sum_{m\ge1}M_mp_m(z^{-1})\partial_{p_m(X)}\right).
$$

Put

$$
\begin{aligned}
\mathscr F(x)&=\frac{(1-x)(1-qux)}{(1-qx)(1-ux)},\\
\Delta_N(z)&=\prod_{i\ne j}\mathscr F(z_i/z_j),\\
\mathsf A_N&=\frac1{N!}\left(\frac{1-qu}{M}\right)^N
\operatorname{CT}_{z_1,\ldots,z_N}
\left[\Delta_N(z):\prod_i\mathscr D(z_i):\right].
\end{aligned}
$$

Every denominator is expanded in $q,u$ with $|q|,|u|<1$ and the $z_i$ on circles of equal radius. The coefficientwise constant term is therefore the original chamber of the periodic $q$-Whittaker integral.

The paired-kernel integral of [He and Wheeler, Theorem 3.1](https://arxiv.org/abs/2310.03527), followed by the Gaussian contraction used in [ward-transfer.md](ward-transfer.md), gives

$$
\frac{\mathcal C_N}{\phi_N}
=F(\mathbf b)\frac1{N!}\left(\frac{1-qu}{M}\right)^N
\operatorname{CT}_z\left[
\Delta_N(z)
\exp\left(\sum_{m\ge1}\frac{M_ma_m}{m}p_m(z)p_m(z^{-1})\right)
\right].
$$

One can also obtain this identity directly from the normal-ordered trace in [ward-kernel.md](ward-kernel.md). It is a Gaussian contraction of the coherent kernel, with covariance $mM_ma_m$; it is not a specialization of a bounded alphabet.

For one polynomial variable $p$, the elementary oscillator trace is

$$
\operatorname{Tr}\left[c^{p\partial_p}e^{Ap}e^{B\partial_p}\right]
=\frac1{1-c}\exp\left(\frac{ABc}{1-c}\right).
$$

Apply it with $c=-b_m$, $A=-p_m(z)/m$, and $B=M_mp_m(z^{-1})$. Multiplication over the modes proves

$$
\frac{\mathcal C_N}{\phi_N}
=\operatorname{Tr}(\Psi_{-\mathbf b}\mathsf A_N).
$$

It remains to identify the commuting operators $\mathsf A_N$.

### Shuffle identification

For a scalar $c$, write

$$
\varepsilon_N(c;z)
=\prod_{i<j}\frac{(z_i-cz_j)(z_i-c^{-1}z_j)}{(z_i-z_j)^2}.
$$

Set $t=u^{-1}$. The vertex operator $\eta(z)$ of [Garbali and Zinn-Justin, Section 3.3](https://arxiv.org/abs/2110.07155) becomes $\mathscr D(z)$ under the plethystic change $p_m(Y)=-p_m(X)/(1-u^m)$. The corresponding ordinary Macdonald basis becomes $\widetilde H_\lambda(X;q,u)$ up to nonzero diagonal normalizations and homogeneous scalar substitutions, which do not affect the eigenvalue calculation.

Their normally ordered shuffle map, in this convention, is

$$
\mathcal O(f)
=\frac1{(t-1)^N N!}\operatorname{CT}_z
\left[
\frac{f(z)}{\varepsilon_N(q^{-1};z)\varepsilon_N(t;z)}
:\prod_i\mathscr D(z_i):\right].
$$

Pair by pair, a direct rational identity gives

$$
\frac{\varepsilon_N(qu;z)}
{\varepsilon_N(q^{-1};z)\varepsilon_N(u^{-1};z)}
=\Delta_N(z).
$$

Consequently

$$
\mathsf A_N
=\left(\frac{1-qu}{u(1-q)}\right)^N\mathcal O(\varepsilon_N(qu)).
$$

For clarity, the chamber can be fixed without continuing a contour across $|t|=1$. In $|u|<1$, Hall–Littlewood symmetrization rewrites the first epsilon operator as

$$
\mathcal O(\varepsilon_N(q^{-1}))
=\frac{u^{N(N+1)/2}}{(u;u)_N}
\operatorname{CT}_z\left[
\prod_{i<j}\frac{1-z_j/z_i}{1-u z_j/z_i}
:\prod_i\mathscr D(z_i):\right].
$$

This is the higher Macdonald elementary operator proved by the Cauchy-kernel residue calculation in [Feigin, Hashizume, Hoshino, Shiraishi and Yanagida, Section 3.3](https://arxiv.org/abs/0904.2291). Its eigenvalue is $e_N[S_\lambda]$, where

$$
S_\lambda=\sum_{i\ge1}u^i q^{\lambda_i}.
$$

In particular, its vacuum eigenvalue is $u^{N(N+1)/2}/(u;u)_N=e_N[u+u^2+\cdots]$, fixing the normalization in this chamber. The shuffle Wronski relation then determines the third epsilon from the first in the same formal expansion.

Here is the resulting scalar calculation explicitly. Use the automorphism

$$
\sigma_c(p_m)=\frac{(1-c)^m}{1-c^m}p_m.
$$

The third-epsilon eigenfunction is $\sigma_{q^{-1}}\sigma_{qu}^{-1}(e_N)$; the inverse is on the second automorphism. Since

$$
\sigma_{q^{-1}}\sigma_{qu}^{-1}(p_m)
=(-1)^{m-1}\left(\frac{1-q}{1-qu}\right)^m
\frac{1-(qu)^m}{1-q^m}p_m,
$$

the eigenvalue of $\mathsf A_N$ is

$$
\begin{aligned}
\mathsf A_N\widetilde H_\lambda
&=h_N\left[\frac{1-qu}{1-q}\sum_{i\ge1}u^{i-1}q^{\lambda_i}\right]
\widetilde H_\lambda\\
&=h_N\left[(1-qu)\left(\frac1M-\mathsf B_\lambda\right)\right]
\widetilde H_\lambda.
\end{aligned}
$$

The second line follows by summing $q$ along each row. Summing $N$ now gives the operator identity

$$
\boxed{\quad
\sum_{N\ge0}\xi^N\mathsf A_N
=G(\xi;q,u)\,\mathsf R_\xi.
\quad}
$$

Combining it with the oscillator trace proves the full Ward identity.

## Consequence and precise norm question

The stationary identity in [ward-transfer.md](ward-transfer.md) is recovered by specializing this trace after cancellation. It remains

$$
\left.\overline{\mathcal C}\right|_{u=1}
=\prod_{m\ge1}\left(1+b_m\frac{1-\xi}{1-\xi q^m}\right)^{-1}.
$$

The specialization is a trace statement. The modified Macdonald eigenvectors may degenerate at $u=1$, so it must not be justified by replacing the operator by its limiting diagonal eigenvalues in a fixed basis.

For the joint coefficient norm on $|\xi|=\rho<1$, $|q|,|u|\le1$, each eigenvalue separately obeys

$$
\|R_\lambda\|\le
\left(\frac{1+\rho}{1-\rho}\right)^{|\lambda|}.
$$

This follows factor by factor and has the desired exponential degree growth. It does not control the power-sum diagonal entries of $\mathsf R_\xi$: the modified Macdonald change of basis is singular on parameter-resonance loci inside this closed bidisc. Taking absolute values of its spectral projectors therefore loses the cancellations that make the operator regular.

A sufficient remaining estimate is a constant $K(\rho)$, independent of $q,u$ in their unit disks and of the partition $\rho_0$, such that

$$
\left\|[p_{\rho_0}]\mathsf R_\xi p_{\rho_0}\right\|_{\rho,1,1}
\le K(\rho)^{|\rho_0|}.
$$

It would imply absolute convergence of the full activity trace whenever

$$
K(\rho)^m\|b_m\|<1\quad\hbox{for every }m,
\qquad \sum_{m\ge1}K(\rho)^m\|b_m\|<\infty.
$$

Then extracting $\xi^N$ and restoring $G$ and $\phi_N$ gives a coefficient bound of order $\rho^{-N}$ times a prefactor depending on the fixed tangential radii. This is the required type of $\exp(O(N))$ estimate at zero second Macdonald parameter. It would still need a separate extension to positive second parameter before implying the physical fixed-$z$ statement.

A weaker trace estimate follows immediately on the special one-parameter line $b_m=-r^m$. There $\Psi_{-\mathbf b}=r^D$ commutes with $\mathsf R_\xi$, and

$$
\left\|\overline{\mathcal C}(\xi;(-r^m)_m;q,u)\right\|
\le\sum_\lambda
\left(|r|\frac{1+\rho}{1-\rho}\right)^{|\lambda|}
=Z\left(|r|\frac{1+\rho}{1-\rho}\right).
$$

This is a genuine all-order joint coefficient estimate when $|r|(1+\rho)/(1-\rho)<1$, but it merges the distinct mode activities and does not majorize the physical activity specialization.

## All-degree resonance cancellation

There is an exact regularity theorem stronger than the preceding low-degree evidence. On the homogeneous space $\Lambda_h$, set

$$
\mathcal D_h(\xi;q,u)
=\prod_{\substack{a,b\ge1\\ab\le h}}(1-\xi q^a u^b).
$$

Then, in any fixed rational basis of $\Lambda_h$, including the power-sum basis,

$$
\boxed{\qquad
\mathcal D_h\,\mathsf R_\xi\big|_{\Lambda_h}
\text{ is a matrix over }\mathbb Q[q,u,\xi].
\qquad}
$$

In particular, no factor depending only on $q,u$ remains in its denominator. Each matrix entry is holomorphic on the full closed parameter bidisc $|q|,|u|\le1$ whenever $|\xi|<1$.

To prove this, let $H_h$ be the transition matrix from $\widetilde H_\lambda$ to any fixed rational symmetric-function basis in degree $h$, and put $d_h=\dim\Lambda_h$. The integral-form definition gives

$$
\widetilde H_\lambda[X;q,u]
=u^{n(\lambda)}J_\lambda\left[\frac{X}{1-u^{-1}};q,u^{-1}\right].
$$

The monic $P$ basis has triangular determinant one relative to monomials. Scaling it to $J$ multiplies its column by $c_\lambda=\prod_{s\in\lambda}(1-q^{a(s)}u^{-l(s)-1})$. Since $\sum_s(l(s)+1)=n(\lambda)+h$,

$$
u^{n(\lambda)}c_\lambda(q,u^{-1})
=u^{-h}\prod_{s\in\lambda}(u^{l(s)+1}-q^{a(s)}).
$$

The plethystic map $X\mapsto X/(1-u^{-1})$ has degree-$h$ determinant

$$
\frac{u^{hd_h}}{\displaystyle\prod_{\rho_0\vdash h}\prod_{m\in\rho_0}(u^m-1)}.
$$

Thus the powers of $u$ cancel. The factors with $a(s)=0$ also cancel the entire displayed denominator. Indeed, if $m_r(\lambda)$ is the number of parts equal to $r$, the arm-zero contribution of $\lambda$ is

$$
\prod_{r\ge1}\prod_{k=1}^{m_r(\lambda)}(u^k-1).
$$

For fixed $k$, its aggregate multiplicity over all partitions of $h$ is $\sum_{\lambda\vdash h,r\ge1}\mathbf1_{m_r(\lambda)\ge k}$. Its generating series in $h$ equals

$$
Z(x)\sum_{r\ge1}x^{rk}=Z(x)\frac{x^k}{1-x^k},
$$

which is exactly the generating series for $\sum_{\rho_0\vdash h}m_k(\rho_0)$. Consequently

$$
\det H_h=C_h
\prod_{\substack{\lambda\vdash h,\ s\in\lambda\\a(s)>0}}
(u^{l(s)+1}-q^{a(s)}),
\qquad C_h\in\mathbb Q^\times.
$$

All possible denominators of $H_h^{-1}$ are therefore mixed resonance factors $q^a-u^b$, with $a,b>0$. Modified Macdonald polynomials have polynomial coefficients, for example directly from the [Haglund–Haiman–Loehr filling formula](https://arxiv.org/abs/math/0409538), so there are no additional denominators in $H_h$ itself.

The already proved identity $\mathsf R_\xi=G^{-1}\sum_N\xi^N\mathsf A_N$ shows that every coefficient of $\xi$ is holomorphic for $|q|,|u|<1$: its constant-term integrals have only the denominators $1-qz_i/z_j$, $1-uz_i/z_j$, $1-q$, and $1-u$. Each irreducible component of every mixed resonance factor meets this open bidisc. Hence none can remain as a pole in a rational matrix entry of $\mathsf R_\xi$; otherwise some coefficient of its Taylor expansion in $\xi$ would retain that pole. This removes every transition-matrix denominator, with its full multiplicity.

The remaining eigenvalue denominator is a product over cells $(i,j)$ of $1-\xi q^ju^i$. A cell in a partition of size $h$ satisfies $ij\le h$, and each cell occurs once. The common product $\mathcal D_h$ therefore clears all remaining denominators, proving the theorem.

This regularity theorem reduces the analytic obstruction substantially. For fixed $Q,U<1$ and $\rho<1$,

$$
\|\mathcal D_h^{-1}\|_{\rho,Q,U}
\le\prod_{a,b\ge1}(1-\rho Q^aU^b)^{-1}<\infty,
$$

uniformly in $h$. The product may diverge as $Q,U\uparrow1$; that is an allowed prefactor when the large-rank limit is taken first. Thus an estimate of the form

$$
\bigl\|[p_{\rho_0}]\mathcal D_h\mathsf R_\xi p_{\rho_0}\bigr\|_{\rho,Q,U}
\le A(\rho,Q,U)K(\rho)^h,
\qquad h=|\rho_0|,
$$

with $K$ independent of $Q,U$, would suffice for a fixed activity radius. The numerator bound must retain the strict-radius weights or a suitable factorization. A raw bound at $Q=U=1$ after multiplication by this common denominator is too strong even for the identity operator:

$$
\|\mathcal D_h\|_{\rho,1,1}
=(1+\rho)^{\sum_{a=1}^h\lfloor h/a\rfloor}
=\exp(O_\rho(h\log h)).
$$

By contrast, $\|\mathcal D_h\|_{\rho,Q,U}\le\prod_{a,b\ge1}(1+\rho Q^aU^b)$ is bounded independently of $h$. The artificial common-denominator growth must not be confused with growth of the actual operator diagonal.

The first grand-rank coefficient does have an exponential bound uniform on the closed $q,u$ bidisc. For $\rho_0=(1^{c_1}2^{c_2}\cdots)$, normal ordering gives

$$
[p_{\rho_0}]\mathscr D_0p_{\rho_0}
=\prod_{m\ge1}L_{c_m}(M_m/m),
\qquad
L_c(x)=\sum_{j=0}^c\binom cj\frac{(-x)^j}{j!}.
$$

Since $[\xi]\mathsf R_\xi=-(1-qu)(1-\mathscr D_0)/M$,

$$
[\xi]\,[p_{\rho_0}]\mathsf R_\xi p_{\rho_0}
=-\frac{1-qu}{M}\left(1-\prod_mL_{c_m}(M_m/m)\right).
$$

This quotient is polynomial. The estimates $\|M_m\|_{1,1}\le4$ and $\|M_m/M\|_{1,1}\le m^2$, followed by telescoping the product and marking one nonconstant Laguerre term, yield

$$
\left\|[\xi]\,[p_{\rho_0}]\mathsf R_\xi p_{\rho_0}\right\|_{1,1}
\le2\left(\sum_mmc_m\right)
\exp\left(4\sum_m\frac{c_m}{m}\right)
\le2h e^{4h}.
$$

The estimate is uniform in both tangential radii, but extending it to the full $\xi$ disk still requires the missing all-rank cancellation bound.

## Low-degree example and positivity failure

Degree two illustrates both the needed cancellation and the failure of a simple coefficient-positivity shortcut. Write

$$
\mathcal D_2=(1-\xi qu)(1-\xi q^2u)(1-\xi qu^2).
$$

Since $\widetilde H_{(2)}=s_2+q s_{11}$ and $\widetilde H_{(11)}=s_2+u s_{11}$, direct diagonalization gives

$$
\begin{aligned}
[p_1^2]\mathsf R_\xi p_1^2
&=\frac{1-\xi}{2\mathcal D_2}
\left[2+\xi(-q^2u^2-q^2u-qu^2+2qu-q-u-1)+2\xi^2q^2u^2\right],\\
[p_2]\mathsf R_\xi p_2
&=\frac{1-\xi}{2\mathcal D_2}
\left[2+\xi(q^2u^2-q^2u-qu^2-2qu-q-u+1)+2\xi^2q^2u^2\right].
\end{aligned}
$$

The apparent $q-u$ denominator from the basis inverse has canceled, as the general theorem requires. The remaining denominators stay away from zero when $|\xi|<1$ and $|q|,|u|\le1$. An exponential numerator bound in arbitrary degree does not follow from this example.

At $u=0$ the second diagonal becomes

$$
[p_2]\mathsf R_\xi p_2
=(1-\xi)(1+\xi/2-\xi q/2).
$$

For fixed real $0<\xi<1$, its coefficient of $q$ is negative. Thus even the required power-sum diagonal entries are not coefficientwise nonnegative in $q,u$; evaluating them at $q=u=1$ does not provide their joint Wiener norm.

## Why bounded coherent alphabets cannot perform the Gaussian sewing

The finite-alphabet estimate in [ward-transfer.md](ward-transfer.md) controls a product of alphabet $\ell^1$ norms. It cannot be integrated against a finite-variation Gaussian representation supported in a bounded product ball. Already in mode one, such a representation would require

$$
\int p_1(A)^k p_1(B)^k\,d\mu(A,B)=k!\,\tau^k
$$

for every $k$. Put $P(A,B)=\|A\|_1\|B\|_1$. Total variation then satisfies

$$
\int P^k\,d|\mu|\ge k!|\tau|^k.
$$

For $\tau\ne0$ this is incompatible with bounded support in $P$. Moreover, $\int e^{sP}d|\mu|$ diverges for $s\ge|\tau|^{-1}$. Thus the problem is not repaired merely by allowing arbitrarily many small coherent lines; the full Gaussian needs its own cancellation mechanism. The shuffle trace supplies an exact representation for that mechanism, but not yet the missing norm estimate.

## Failure of a naive fixed-point insertion

The unperturbed scalar $G$ is also a Hilbert-scheme fixed-point sum. Matching that scalar identity does not authorize insertion of a Laurent eigenvalue observable into the same fixed-point formula. A rank-two calculation shows the failure directly.

Let $G_1=(1-qu)/M$. The two scalar fixed-point weights are

$$
w_{(2)}=\frac{(1-qu)(1-q^2u)}{(1-u/q)(1-q^2)M},
\qquad
w_{(11)}=\frac{(1-qu)(1-qu^2)}{(1-q/u)(1-u^2)M}.
$$

They correctly satisfy $w_{(2)}+w_{(11)}=[\xi^2]G$. A tempting replacement for the unitary observable $p_1(z)p_1(z^{-1})$ is

$$
\mathsf B_\lambda\mathsf B_\lambda^*,\qquad
\mathsf B_\lambda^*=\sum_{(i,j)\in\lambda}q^{1-j}u^{1-i}.
$$

It has values $2+q+q^{-1}$ and $2+u+u^{-1}$ on the two partitions. However, the actual rank-two constant-term insertion equals

$$
I_{2,1}=G_1(G_1+qu),
$$

whereas

$$
w_{(2)}(2+q+q^{-1})+w_{(11)}(2+u+u^{-1})
=I_{2,1}+G_1^2.
$$

The discrepancy is already $2$ versus $1$ at $q=u=0$. In a residue derivation, the added Laurent insertion creates additional contributions at partial-cluster boundaries. The valid shuffle identity keeps the full operator before taking the Gaussian trace, and so does not make this invalid substitution.

## Status

The all-order Gaussian correction is now exactly a modified Macdonald evaluation-ratio trace, in the relevant constant-term chamber. Every mixed parameter-resonance denominator cancels in every homogeneous degree; the remaining grand-fugacity denominator has a degree-independent Wiener bound at fixed strict tangential radii. The finite-alphabet Gaussian-sewing obstruction and the rank-two fixed-point counterexample delimit two failed shortcuts. The subsequent [full-ratio estimate](ward-finite-time.md) covers $Q^2+U^2<1$. An exponential joint coefficient bound uniform as both tangential radii approach one, and an extension to positive second Macdonald parameter, remain open. The current result does not establish fixed-radius confinement or decide the proposed interior entropy formula.
