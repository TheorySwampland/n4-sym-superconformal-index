# A uniform norm for the row-boundary operator

The Hall–Littlewood all-mode theorem gives a uniform operator bound for the Macdonald row-boundary operator after a diagonal change of Hilbert metric. The same metric works for every grand-fugacity argument. Consequently, every fixed finite product of boundary operators has a complete power-sum diagonal bound exponential in the external degree, uniformly over the parameter torus and over root orders. Applied on $u=q^{-k}$, this proves the corresponding complete Ward bound for each fixed positive integer $k$.

For equal primitive roots of arbitrary order, an exact cyclotomic identity reduces the long product to two inverse boundary operators. The needed inverse bound is not established here. The argument below uses the all-mode estimate of [ward-hall-allmode.md](ward-hall-allmode.md); the resulting deductions are new and await independent review.

## Convention

Use the ordinary realization of [ward-baxter-finite.md](ward-baxter-finite.md):

$$
E_zP_\lambda(q^{-1},u)
=\prod_{i\ge1}\frac{1-zq^{\lambda_i}u^{i-1}}{1-zu^{i-1}}P_\lambda(q^{-1},u).
$$

Its power-sum diagonals agree with those in the corresponding modified realization. Write $P_\mu(X;u),Q_\mu(X;u)$ for Hall–Littlewood functions and

$$
Q_\mu=b_\mu(u)P_\mu,
\qquad b_\mu(u)=\prod_{r\ge1}\prod_{j=1}^{m_r(\mu)}(1-u^j).
$$

For $\beta\vdash n$, set

$$
\pi_{\mu\beta}(u)
=[P_\mu]p_\beta\,[p_\beta]P_\mu.
$$

The arbitrary-cycle conclusion of [ward-hall-allmode.md](ward-hall-allmode.md) is

$$
\boxed{\quad
\sum_{\mu\vdash n}|\pi_{\mu\beta}(u)|\le C_0^n,
\qquad |u|=1,
\quad C_0=2\cdot2048^2.
\quad}
$$

First work at generic points of the parameter torus, so all relevant scalar factors are nonzero. Degenerate points are addressed by limits of the complete diagonals.

## One metric for the whole boundary family

The normal form from [Nazarov–Sklyanin, equations (25)–(26)](https://arxiv.org/html/1212.2960v3#S1.SS6) reads

$$
E_z=\sum_\mu c_{\ell(\mu)}(z;u)q^{|\mu|}Q_\mu P_\mu^{*_{q^{-1},u}},
\qquad
c_j(z;u)=\frac{(-z)^ju^{\binom j2}}{(z;u)_j}.
$$

Homogeneity absorbs the factor $q^{|\mu|}$ into the differential variables. Put

$$
a_m=\frac{q^m-1}{1-u^m}.
$$

Then the complete normal term is exactly

$$
q^{|\mu|}Q_\mu P_\mu^{*_{q^{-1},u}}
=b_\mu P_\mu(p)P_\mu\bigl(p_m=ma_m\partial_{p_m};u\bigr).
$$

Choose any square root $v_m$ of $a_m$, and define the algebra automorphism

$$
S_v(p_m)=v_mp_m.
$$

Let $\|\cdot\|_{\mathrm H}$ be the positive Hermitian Hall norm, $\|p_\beta\|_{\mathrm H}^2=z_\beta$. The parameter-dependent Hilbert norm is

$$
\|f\|_v=\|S_vf\|_{\mathrm H}.
$$

If $F_\mu=S_vP_\mu$, conjugating a normal term gives

$$
S_v\bigl(q^{|\mu|}Q_\mu P_\mu^{*_{q^{-1},u}}\bigr)S_v^{-1}
=b_\mu M_{F_\mu}F_\mu^{\perp},
$$

where $F_\mu^{\perp}$ denotes substitution $p_m\mapsto m\partial_{p_m}$ without conjugating the coefficients. Its Hermitian adjoint is multiplication by $\overline{F_\mu}$, so its norm is controlled by the same Hall norm as $F_\mu$. The arbitrary choices of square-root phase do not affect $\|F_\mu\|_{\mathrm H}$.

This similarity depends on $q,u$ but not on $z$. It therefore balances every factor in a product of boundary operators simultaneously.

## Summed normal coefficient

Write $c_{\mu\beta}=[p_\beta]P_\mu(X;u)$. Hall–Littlewood adjunction gives

$$
[P_\mu]p_\beta
=\frac{z_\beta b_\mu c_{\mu\beta}}
{\prod_{m\in\beta}(1-u^m)}.
$$

Consequently

$$
|b_\mu|\|F_\mu\|_{\mathrm H}^2
=\sum_{\beta\vdash n}\prod_{m\in\beta}|q^m-1|
\,|\pi_{\mu\beta}(u)|,
\qquad n=|\mu|.
$$

Summing in $\mu$ before taking any further majorant proves

$$
\boxed{\quad
\sum_{\mu\vdash n}|b_\mu|\|F_\mu\|_{\mathrm H}^2
\le p(n)(2C_0)^n,
\qquad |q|\le1,\ |u|=1.
\quad}
$$

Here $p(n)$ is the partition number. In particular, no reciprocal factor $|1-u^m|^{-1}$ remains in this summed norm. Its cancellation is supplied by the complete Hall–Littlewood projector sum.

## Boundary operator estimate

For a homogeneous polynomial $F\in\Lambda_n$, the Hall multiplication estimate proved in [ward-root-joint.md](ward-root-joint.md) is

$$
\|M_F:\Lambda_{h-n}\to\Lambda_h\|
\le\sqrt{\binom hn}\|F\|_{\mathrm H}.
$$

The same estimate for its adjoint implies

$$
\|M_{F_\mu}F_\mu^\perp:\Lambda_h\to\Lambda_h\|
\le\binom hn\|F_\mu\|_{\mathrm H}^2.
$$

For $0\le\rho<1$, define the operator Wiener norm in this metric by

$$
\|A\|_{\rho,v}
=\sum_{r\ge0}\rho^r\|S_v[\xi^r]AS_v^{-1}\|_{\mathrm H\to\mathrm H},
\qquad
A_\rho=\max\left(1,\frac\rho{1-\rho}\right).
$$

For $|\alpha|\le1$ and $|u|=1$,

$$
\|c_j(\alpha\xi;u)\|_\rho
\le\left(\frac\rho{1-\rho}\right)^j
\le A_\rho^n
\quad(0\le j\le n).
$$

Combining the previous estimates yields

$$
\begin{aligned}
\|E_{\alpha\xi}|_{\Lambda_h}\|_{\rho,v}
&\le\sum_{n=0}^h\binom hn p(n)(2C_0A_\rho)^n\\
&\le\exp\left(\pi\sqrt{2h/3}\right)
\left(1+2C_0A_\rho\right)^h.
\end{aligned}
$$

Thus, with $B_\rho=1+2C_0A_\rho$,

$$
\boxed{\quad
\|E_{\alpha\xi}|_{\Lambda_h}\|_{\rho,v}
\le e^{\pi\sqrt{2h/3}}B_\rho^h.
\quad}
$$

The estimate is uniform in $q,u$ on the indicated set, and in $\alpha$ on its closed unit disk. It is an operator estimate in a diagonal metric; it does not assert a uniform bound for the condition number of that metric relative to the Hall norm.

## Fixed product and complete Ward diagonal

Since the same similarity works for all arguments, submultiplicativity gives, for any fixed number $r$ of factors,

$$
\left\|\prod_{j=1}^rE_{\alpha_j\xi}\big|_{\Lambda_h}\right\|_{\rho,v}
\le e^{r\pi\sqrt{2h/3}}B_\rho^{rh}.
$$

A similarity diagonal in the power-sum basis leaves every matrix diagonal unchanged. Therefore, for every $\nu\vdash h$,

$$
\boxed{\quad
\left\|[p_\nu]\left(\prod_{j=1}^rE_{\alpha_j\xi}\right)p_\nu\right\|_\rho
\le e^{r\pi\sqrt{2h/3}}B_\rho^{rh}.
\quad}
$$

No similarity condition number enters this diagonal estimate.

For a fixed positive integer $k$, the exact nonresonant-curve identity of [ward-root-joint.md](ward-root-joint.md) is

$$
\widehat{\mathsf R}_\xi\big|_{u=q^{-k}}
=\prod_{a=1}^{k-1}E_{\xi/q^a}.
$$

If $|q|=1$, every argument has modulus $|\xi|$. Hence

$$
\boxed{\quad
\|d_\nu(\xi;q,q^{-k})\|_\rho
\le e^{(k-1)\pi\sqrt{2h/3}}B_\rho^{(k-1)h},
\qquad |q|=1.
\quad}
$$

The bound is first obtained at generic points. At a root, regularity of the complete modified Ward diagonal gives coefficientwise convergence, and Fatou's inequality for the nonnegative Wiener sum proves the same bound. Thus the constant is independent of root order along every fixed exponent curve. For $k=1$, the empty product is the identity.

## Reduction to two inverse factors at equal roots

There is a product-specific identity that removes the number of factors algebraically. On the equal-parameter curve,

$$
\boxed{\qquad
\widehat{\mathsf R}_\xi\big|_{u=q}
=(E_\xi E_{q\xi})^{-1}.
\qquad}
$$

The curve $u=q$ is a mixed-resonance locus, so restricting only the scalar eigenvalues would not establish this matrix identity. Instead, at generic independent parameters compare the formal logarithms. The row-boundary eigenvalue gives

$$
\log E_z
=\sum_{m\ge1}\frac{z^m(1-q^m)}m\,\Delta_{p_m[\mathsf B]},
$$

whereas the complete ratio gives

$$
\log\widehat{\mathsf R}_\xi
=-\sum_{m\ge1}\frac{\xi^m(1-(qu)^m)}m\,\Delta_{p_m[\mathsf B]}.
$$

Consequently, as a rational matrix identity coefficient by coefficient,

$$
[\xi^m]\log\widehat{\mathsf R}_\xi
=-\frac{1-(qu)^m}{1-q^m}[z^m]\log E_z.
$$

The normal form makes each coefficient of $\log E_z$ regular across $u=q$ at generic $q$ that is not a root of unity: its parameter denominators are pure factors $1-u^j$, and the displayed additional factor $1-q^m$ is nonzero there. Restriction to $u=q$ is therefore legitimate and gives the scalar factor $1+q^m$. Exponentiating proves the boxed identity, including its nilpotent part.

Now let $q=u=\zeta$ with $\zeta$ primitive of order $L\ge3$. Along $u=q$, the normal-form differential parameters have the finite limit

$$
\frac{1-q^{-m}}{1-u^m}=-q^{-m}\longrightarrow-\zeta^{-m}.
$$

Along $u=q^{-(L-1)}$, the corresponding limit agrees for $L\nmid m$, while its value for $L\mid m$ is $1/(L-1)$. Only $L$-restricted Hall–Littlewood partitions survive either limit. Each surviving $P_\mu(X;\zeta)$ belongs to

$$
\Gamma_L=\mathbb C[p_m:L\nmid m],
$$

because $P_\mu=Q_\mu/b_\mu$ with nonzero $b_\mu$, and $Q_\mu=Q'_\mu[X(1-\zeta)]$ has no divisible power. Thus neither the creation polynomial nor its differential partner uses $p_{Lm}$. The two limits of the ordinary boundary operator coincide and act as the identity on the polynomial algebra in the divisible powers. Denote this common limit by $\mathcal E_z$.

Identify $\Gamma_L$ with the quotient $\Lambda/(p_L,p_{2L},\ldots)$. The modified ratio preserves this radical ideal, as in [ward-root.md](ward-root.md), and the plethystic passage between the two quotient realizations is invertible at the root. The regular modified ratio therefore identifies the two root limits of the complete product on $\Gamma_L$. Comparing the inverse-two-factor formula with the finite $L-2$ factor formula proves

$$
\boxed{\qquad
\prod_{a=0}^{L-1}\mathcal E_{\zeta^a\xi}=I,
\qquad
\mathcal R^{(L)}_\xi=(\mathcal E_\xi\mathcal E_{\zeta\xi})^{-1}.
\qquad}
$$

The identity extends from $\Gamma_L$ to the full symmetric-function algebra because every factor acts trivially on the divisible-power algebra.

## Remaining inverse estimate

The direct boundary estimate is uniform in the root order, but applying it to the long cyclotomic product still costs $L-2$ factors. The exact identity above reduces the missing step to a bound for $E_z^{-1}$ in a common diagonal Hilbert metric. A bound of the form

$$
\|E_{\alpha\xi}^{-1}|_{\Lambda_h}\|_{\rho,v}
\le A(\rho)K(\rho)^h
$$

uniform in the torus parameters would immediately control the equal-root complete diagonal independently of $L$ through two inverse factors. The direct estimate proved here does not imply that inverse estimate. In particular, a Neumann-series argument based only on $\|E_z-I\|$ gives a grand-fugacity radius that can shrink exponentially with $h$.

The remaining useful target is a cancellation-preserving inverse normal form, or a direct estimate for the two-factor inverse. The present note proves the fixed-product and fixed-exponent-curve theorems and the exact cyclotomic reduction; it does not claim a uniform bound for the inverse or for independent complex $q,u$.
