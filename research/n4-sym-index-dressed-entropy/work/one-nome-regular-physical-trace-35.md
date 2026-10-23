# Regular Bethe trace and global incidence

Date: 2026-10-23. The regular Bethe cap sum has an explicit finite expression over subgroups of the elliptic curve. Every regular subgroup root is simple by the new Hesse rigidity theorem. Exact subdivision puts all $50^{N-1}$ color summands on one common physical cycle, so a common cap incidence multiplies their complete clock trace. Thus the exponential collection of separate color incidences reduces to a finite incidence vector indexed by the regular subgroup configurations. These coefficients remain undetermined; they are not set to one.

The unit-incidence version combines the full $N^2$ SU central covering with the $N^2$ Jacobian factor and all $\gcd(N,50)$ charge sectors. It is distinguished below from the actual incidence-weighted physical sum.

The [global wall calculation](one-nome-global-wall-pairing-35.md) proves that own-coordinate upper and lower pole crossings cancel pointwise and that the complete finite fiber trace removes ordinary ramification. It fixes the normalization of a chosen transverse cap, but does not prove its global incidence is one. The distinction is explicit in [Cabo-Bizet and Li, equations (25)–(28)](https://arxiv.org/html/2411.12018v1#S2.SS2): the full contour constrains the multivariate residue choices. Neither the remaining incidence nor the exceptional periods or large-rank pressure are evaluated here.

## Parameter and subgroup

Let

$$
E=\mathbb C/(\mathbb Z+\omega\mathbb Z),\qquad
L=50,\qquad \Delta=17\omega+\frac23,
\qquad a=\frac13\in E,
\tag{1}
$$

and keep the physical functions

$$
S(z)=-\left[\frac{\theta_0(z+a;\omega)}{\theta_0(z-a;\omega)}\right]^3,
\quad
W(z)=\frac{\Gamma_e(\Delta+z;\omega,L\omega)^3
\Gamma_e(\Delta-z;\omega,L\omega)^3}
{\Gamma_e(z;\omega,L\omega)\Gamma_e(-z;\omega,L\omega)}.
\tag{2}
$$

Set

$$
\mathcal C=(p;p)_\infty(q;q)_\infty
\Gamma_e(\Delta;\omega,L\omega)^3,
\qquad p=e^{2\pi i\omega},\quad q=e^{2\pi iL\omega}.
\tag{3}
$$

The physical prefactor is $\mathcal C^{N-1}/N!$. The anchored integral and its exact relation to the SU integral were proved in [batch 34](one-nome-physical-incidence-34.md).

Let $\mathfrak H_N$ be the finite set of order-$N$ subgroups $H\subset E$ with $a\notin H$. For a fixed subgroup, label its identity by $0$ and its other points by $g\in H\setminus\{0\}$. Regularity is exactly $a\notin H$: no two distinct group points coincide, and a chiral difference $\pm a$ occurs precisely when $a$ belongs to the subgroup.

Every such configuration satisfies the reduced equations $\chi_i=1$. Indeed, pair the nonzero $g\in H$ with $-g$ and use $S(g)S(-g)=1$. At a nonzero point of order two, theta inversion gives $S(g)=-1$. There are either zero, one, or three such nonzero points; their parity equals $N-1$ modulo two. Hence $\prod_{g\ne0}S(g)=(-1)^{N-1}$, which cancels the defining sign of $\chi_i$.

The [Hesse classification](one-nome-hesse-classification-31.md) proves the converse on the regular locus: when $3\nmid N$ every regular solution is of this type; when $3\mid N$ the only additional regular solutions belong to the three specified projective linear families. Anchoring one particle at zero removes the coset translation. A subgroup gives exactly $(N-1)!$ labelings of its free points.

The number of subgroups is

$$
|\mathfrak H_N|=\sigma_1(N)-\mathbf1_{3\mid N}\sigma_1(N/3),
\qquad \sigma_1(n)=\sum_{d\mid n}d.
\tag{4}
$$

The usual index-$N$ sublattice count gives $\sigma_1(N)$. Subgroups containing $a$ correspond bijectively to order-$N/3$ subgroups of $E/\langle a\rangle$, giving the subtraction. All of these regular configurations are transverse by the rigidity result used below.

## Complete relative-color trace

Choose any lifts of the elements of $H$ and put $m_0=0$. Define

$$
\boxed{
\mathcal T_H=
\sum_{\{m_g\}_{g\ne0}\in\mathbb Z_L^{N-1}}
\prod_{\{g,h\}\subset H}
W\bigl(g-h-(m_g-m_h)\omega\bigr).
}
\tag{5}
$$

The product is over unordered pairs; $W$ is even, so its orientation is immaterial. Every term is finite at a regular subgroup, because the physical gamma divisors reduce modulo $E$ to the excluded vector or chiral differences. A change of a lift by $\omega$ permutes the finite sum, with the wrapping factor equal to $\chi_g=1$. Thus (5) is independent of the lift choice.

The anchored physical annulus has height $L\omega$ in each free coordinate. Each reduced root on $E^{N-1}$ has exactly $L^{N-1}$ lifts in that annulus. Changing which lift is included on an edge changes no normalized summand, again by $\chi_g=1$. Thus (5) is the complete unit-incidence color trace. Ordinary wall pairing alone does not prove that the globally transported contour assigns this same unit incidence to every cap.

## Fourier Jacobian on an arbitrary subgroup

Define the even elliptic kernel

$$
h(z)=\frac1{2\pi i}\partial_z\log S(z).
\tag{6}
$$

The full $N\times N$ logarithmic Bethe derivative at $H$ is the group-convolution Laplacian

$$
\mathsf L_{g,h}=\begin{cases}
\displaystyle\sum_{k\ne g}h(g-k),&g=h,\\
-h(g-h),&g\ne h.
\end{cases}
\tag{7}
$$

Its constant vector has eigenvalue zero. For each nontrivial character $\psi\in\widehat H$, the Fourier eigenvalue is

$$
\boxed{\lambda_\psi(H)=\sum_{g\in H}h(g)\bigl(1-\psi(g)\bigr).}
\tag{8}
$$

The term $g=0$ vanishes. Replacing $\psi(g)$ by $\psi(-g)$ gives the same eigenvalue because $h$ is even. Deleting the anchored row and column gives the normalized anchored Jacobian $J_H$. Diagonalizing (7), or taking the rank-one augmentation of its constant mode, gives

$$
\boxed{\det J_H=\frac1N\prod_{\psi\ne1}\lambda_\psi(H).}
\tag{9}
$$

This is an exact finite-rank identity for every finite abelian subgroup, not only the cyclic root studied earlier. The [Hesse rigidity theorem](one-nome-hesse-rigidity-35.md) proves that the full Bethe derivative has only the common-translation kernel at every regular HL root, for every rank and every allowed modulus. Therefore every factor in (9) is nonzero. Its proof extends the theta-divisor saturation over dual numbers, rules out deformation of the target Hesse cubic by the trace of the étale covering, and removes the remaining translation by the fixed Abel sum. This is a new exact derivation awaiting separate review, not a quantitative lower bound on the determinant.

## Normalized cap sum and physical incidence

A positively oriented transverse cap has its usual reciprocal-Jacobian residue. Giving every color lift and every labeling coefficient one, and combining the $(N-1)!$ labelings with (9), yields the normalized sum

$$
\boxed{
\mathcal B_N^{\rm reg}
=\mathcal C^{N-1}
\sum_{H\in\mathfrak H_N}
\frac{\mathcal T_H}{\displaystyle\prod_{\psi\in\widehat H\setminus\{1\}}
\lambda_\psi(H)}.
}
\tag{10}
$$

The sign of one chosen cap is positive: each negative annulus orientation contributes a factor $-2\pi i$, while each denominator $1-\chi_i$ contributes the matching minus sign to its local derivative. This fixes the normalization of a cap that is present. It does not determine how many copies of that cap occur in a global homology decomposition. The standard isolated-root formula in [Aharony et al., equation (2.13)](https://arxiv.org/html/2402.03977v2) uses the unit prescription; the present wall argument does not independently prove that prescription in the presence of the retained exceptional strata.

There is, however, a global reduction of the color-dependent incidence problem. Write $T_i$ for translation by $-\omega$ in the $i$th free coordinate. The exact chain subdivision gives

$$
\prod_i(1-T_i^L)C_0
=\prod_i(1-T_i)\prod_i\left(\sum_{m_i=0}^{L-1}T_i^{m_i}\right)C_0.
\tag{10a}
$$

Pull the finite translation sum onto the integrand. Every color then has the same denominator $\prod_i(1-\chi_i)$ on the same short-strip cycle $C_\omega=\prod_i(1-T_i)C_0$. All additional gamma poles lie in the common deleted collision set $z_i-z_j\in\{0,\pm a\}$ modulo $E$. Choose one excision and one relative-cycle decomposition in this common complement. Its integer cap coefficient $\mu_{H,\ell}$ is geometric and independent of the color numerator. Linearity therefore factors the complete color trace (5) out of that coefficient. This remains true when an individual color numerator vanishes at a cap.

Let $\ell$ run over the $(N-1)!$ labelings and put

$$
\bar\mu_H=\frac1{(N-1)!}\sum_\ell\mu_{H,\ell}.
\tag{10b}
$$

The actual regular cap contribution in this common short-strip decomposition is consequently

$$
\boxed{
\mathcal I_N^{\rm reg}(\mu)
=\mathcal C^{N-1}\sum_{H\in\mathfrak H_N}
\bar\mu_H\frac{\mathcal T_H}{\prod_{\psi\ne1}\lambda_\psi(H)}.
}
\tag{10c}
$$

The averaging in (10b) is bookkeeping; it does not assume that every labeling has the same integer incidence. If all cap incidences are one, (10c) reduces to (10). The proof is the exact common-cycle reorganization, not an identification of separately transported long-strip lift incidences. Its residual collision caps and continuous periods must be reorganized at the same time. No unit incidence is inferred from the Hesse rigidity theorem.

## Exact SU covering and the gcd sector

The absence of a gcd restriction in the normalized sum (5) follows from the complete central covering. The following algebra does not assign the unknown cap incidences in (10b). Let $n=N-1$ and

$$
A=I_n+\boldsymbol1\boldsymbol1^{\mathsf T},\qquad z=Au.
\tag{11}
$$

On the complex elliptic torus, this map has degree $N^2$. Its preimages of an anchored root are labeled by

$$
(\alpha,\beta)\in\mathbb Z_N^2,
\qquad u_i\longmapsto u_i+\frac{\alpha+\beta\omega}{N}\quad(i<N),
\tag{12}
$$

with the compensating change of $u_N$. The relative coordinates change by the periods $\alpha+\beta\omega$, so their point in $E^n$ is unchanged.

Because $\prod_i\chi_i=1$, the physical SU logarithmic operators satisfy, at the derivative level,

$$
\log\widehat Q=A\log\chi_{\rm free},\qquad
J_{\rm SU}=A J_H A,
\qquad
\det J_{\rm SU}=N^2\det J_H.
\tag{13}
$$

The finite color map is equally explicit. With $m_N=-\sum_{i<N}m_i$, the relative colors are

$$
b_i=m_i-m_N=(Am)_i\pmod L.
$$

Set $g=\gcd(N,L)$. The kernel of $A$ on $\mathbb Z_L^n$ has order $g$, and its image is

$$
\operatorname{im}A=\left\{b\in\mathbb Z_L^n:
\sum_i b_i=0\pmod g\right\}.
\tag{14}
$$

To verify this directly, write $s=\sum_i m_i$. The equation $Am=0$ implies $m_i=-s$ and $Ns=0\pmod L$, giving exactly $g$ solutions. Also $\sum_i(Am)_i=Ns$, so the image lies in the displayed charge class; the cardinalities agree.

The central lift $\beta$ changes the relative colors to $b_i=(Am)_i-\beta$. Their total charge modulo $g$ becomes $\beta$, since $N\equiv0\pmod g$. Thus $\beta=0,\ldots,N-1$ visits every one of the $g$ charge classes exactly $N/g$ times. The $N$ values of $\alpha$ give the same weight, because the physical integrand is period one. Therefore

$$
\boxed{
\sum_{\alpha,\beta\in\mathbb Z_N}
\sum_{m\in\mathbb Z_L^n}
f_H(Am-\beta\boldsymbol1)
=N^2\sum_{b\in\mathbb Z_L^n}f_H(b).
}
\tag{15}
$$

The $N^2$ in (15) cancels exactly the $N^2$ in (13). This proves the unrestricted relative-color form of the unit-incidence trace (10) at every rank, including $2\mid N$ or $5\mid N$. For a physical cap decomposition, its incidence weights must be transported through the same covering before making this cancellation; an unweighted identity is not a proof that those weights are one. A single central lift retains (14), with its multiplicity $g$. The argument also explains why a rank-$N$ charge sector cannot be silently replaced by a rank-$N-3$ sector during fusion.

## Parameter transport

For a fixed subgroup label, its coordinates are rational linear combinations of $1$ and $\omega$. Along the allowed $\theta$ path, their imaginary fractions in an $\omega$ strip are fixed. Choose the normalized contour offsets $\eta_i/\operatorname{Im}\omega$ away from those fractions. Then no regular subgroup root crosses a strip edge. Membership of $a$ in the subgroup is arithmetic and cannot change, and the rigidity theorem rules out a Jacobian degeneration. Hence the local regular caps continue without a local collision on every compact parameter interval.

This does not by itself make $\bar\mu_H$ globally constant. A proof would still need to transport the entire common relative cycle and its collision and continuous caps, retaining any singular endpoint encountered during the auxiliary projector continuation. The elliptic curve degenerates at the confined cusp $\theta\to\infty$, so that limiting point is not automatically a valid incidence base point. No cusp value of $\bar\mu_H$ is assigned here.

## Remaining physical current

With the actual incidence-weighted cap term (10c), the global construction has the form

$$
\mathcal I_N=\mathcal I_N^{\rm reg}(\mu)+\mathcal P_N.
\tag{16}
$$

Here $\mathcal P_N$ retains the actual transported current on the excluded locus. If the unit-incidence sum (10) is used instead, the difference $\mathcal I_N^{\rm reg}(\mu)-\mathcal B_N^{\rm reg}$ must also be retained. The own-coordinate map has degree $3(N-1)$ and is proper finite over regular spectator configurations. Consequently ordinary projection ramification is already included in the complete trace and is not an additional unknown contribution. A constant fiber can occur only when the spectator divisor is invariant under translation by $1/3$, hence is a union of complete three-strings and lies on the chiral collision locus.

The remaining support consists of collision or exceptional strata where the regular finite-fiber argument fails, and regular continuous components. There is no degenerate regular HL remainder, by Hesse rigidity. By the classification, regular continuous components occur only at $3\mid N$, where the three projective linear families are explicit. Their fused boundaries, partial-intersection periods not yet eliminated by the remaining projectors, and free-anchor exceptions remain part of the same physical remainder. The absence of regular continuous families for $3\nmid N$ does not imply $\mathcal P_N=0$.

The exact completed work is the cancellation of complete ordinary wall families, common-cycle factorization of every color into a complete clock trace, the nonvanishing Fourier-Jacobian reduction, and the SU covering and charge identity (15). Equations (10) and (10c) separate the normalized finite cap trace from its finite global incidence vector. Determining that vector and the exceptional period $\mathcal P_N$, or proving a sum rule that bypasses them, remains necessary before extracting the full pressure.
