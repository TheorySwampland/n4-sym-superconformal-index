# Theta circuit for the full Ward ratio

The full Ward ratio has a finite-gate Theta representation that is well-defined coefficientwise in the grand fugacity. The regular specialization of the Theta operator at its auxiliary parameter one removes the singular auxiliary evaluation operator encountered in [ward-resolvent.md](ward-resolvent.md). A complementary finite-binomial identity keeps one factor for every distinct added cell. These are exact algebraic reductions; neither supplies the missing bound for the paired trace. The derivations below are new and await review.

## Convention

Use the modified Macdonald basis and write

$$
M=(1-q)(1-u),\qquad c=qu,\qquad
\chi(i,j)=q^{j-1}u^{i-1}.
$$

The diagonal evaluation operator and the complete ratio are

$$
\Delta_v\widetilde H_\lambda
=\prod_{\square\in\lambda}(1-v\chi(\square))\widetilde H_\lambda,
\qquad
\mathsf R_\xi=\Delta_\xi\Delta_{c\xi}^{-1}.
\tag{1}
$$

For plethystic translation and multiplication, set

$$
T_A f[X]=f[X+A],\qquad
P_A f[X]=\Omega[AX]f[X].
$$

A minus sign inside a plethystic alphabet is virtual: $p_m[-A]=-p_m[A]$. Identities first hold over $\mathbb Q(q,u)$, with the indicated source variables formal. Their homogeneous blocks have the rational continuation used in [ward-gaussian.md](ward-gaussian.md).

## Regular Theta specialization

Introduce

$$
\Theta(z,v)=\Delta_vP_{-z/M}\Delta_v^{-1}.
\tag{2}
$$

The identity of [D'Adderio–Romero, Theorem 2.1](https://arxiv.org/pdf/2012.06402) is

$$
\boxed{
\Theta(z,v)^{-1}T_x\Theta(z,v)
=\Omega[xz(v-1)/M]\,\Delta_{xzv}T_x.
}
\tag{3}
$$

Their paper explicitly establishes the regular coefficientwise limit $v\to1$. To see the cancellation at a matrix entry, a degree-$k$ creation coefficient from $\mu$ to $\lambda\supseteq\mu$ is multiplied in (2) by

$$
\frac{\Delta_v(\lambda)}{\Delta_v(\mu)}
=\prod_{\square\in\lambda/\mu}(1-v\chi(\square)).
\tag{4}
$$

For nonempty $\mu$, the common origin factor cancels. For $\mu=\varnothing$ and $k>0$, the origin factor in the numerator makes the limit zero. Thus, with

$$
\Pi_\lambda=
\prod_{\square\in\lambda\setminus\{(1,1)\}}(1-\chi(\square))
\qquad(\lambda\ne\varnothing),
$$

the regular operator

$$
\Theta_z:=\Theta(z,1)
=I+\sum_{k\geq1}(-z)^k\Theta_{e_k}
\tag{5}
$$

fixes the vacuum, and on the positive-degree subspace it equals

$$
\Theta_z=\Pi P_{-z/M}\Pi^{-1}.
\tag{6}
$$

Each coefficient of $z^k$ raises degree by $k$. Since the constant term is the identity, $\Theta_z$ has a formal inverse with the same finite-degree property. Equation (3) becomes

$$
\boxed{
\Theta_z^{-1}T_x\Theta_z=\Delta_{xz}T_x.
}
\tag{7}
$$

The specialization applies to the conjugated operator (2), not to a separately inverted $\Delta_1$.

## Full-ratio circuit

Set $x=1$ in (7). The inverse of the identity with $z=c\xi$ is

$$
\Theta_{c\xi}^{-1}T_{-1}\Theta_{c\xi}
=T_{-1}\Delta_{c\xi}^{-1}.
$$

Multiplying it by the identity with $z=\xi$ gives

$$
\boxed{
\mathsf R_\xi
=\Theta_\xi^{-1}T_1\Theta_\xi
\Theta_{c\xi}^{-1}T_{-1}\Theta_{c\xi}.
}
\tag{8}
$$

All gates in (8) act on $\Lambda[[\xi]]$, whose coefficients are polynomial symmetric functions. At a fixed power $\xi^n$, the Theta gates make only finitely many shifts, of total creation degree at most $n$. Translations then act on polynomials. This justifies their composition without applying a translation to an unrestricted completion in symmetric-function degree.

There is also a version with one common creation source. For formal monomials $a,b$, multiply (3) at $v=a$ by the inverse identity at $v=b$ to obtain

$$
\begin{aligned}
&\Theta(z,a)^{-1}T_x\Theta(z,a)
\Theta(z,b)^{-1}T_{-x}\Theta(z,b)\\
&\hspace{15mm}=
\Omega[xz(a-b)/M]\,
\Delta_{axz}\Delta_{bxz}^{-1}.
\end{aligned}
\tag{9}
$$

At $a=1$, $b=c$, and $xz=\xi$, the scalar factor is

$$
\Omega[\xi(1-c)/M]
=\frac1{(\xi;q)_\infty(\xi u;u)_\infty}.
\tag{10}
$$

Thus (9) also represents the normalized ratio appearing in the coherent transform of [ward-resolvent.md](ward-resolvent.md), with coefficientwise regular Theta gates.

## Finite-binomial creator

Use the unsigned nabla convention of [ward-physical-firstmark.md](ward-physical-firstmark.md):

$$
\nabla\widetilde H_\lambda
=\left(\prod_{\square\in\lambda}\chi(\square)\right)
\widetilde H_\lambda.
$$

Let $p$ denote multiplication by $p_1$, and set

$$
E_j=\nabla^jp\nabla^{-j},\qquad j\geq0.
$$

An $E_j$ matrix entry that adds one cell of content $\chi$ is the ordinary $p$ entry multiplied by $\chi^j$. Consequently

$$
\boxed{
\Delta_vp\Delta_v^{-1}=p-vE_1,
\qquad
\Delta_vp^k\Delta_v^{-1}=(p-vE_1)^k.
}
\tag{11}
$$

The power on the right is noncommutative; no commutation of $p$ and $E_1$ is assumed. For a monotone path from $\mu$ to $\lambda$ adding $k$ cells, its multiplier is

$$
\prod_{\square\in\lambda/\mu}(1-v\chi(\square)).
\tag{12}
$$

This product is independent of the order of additions, so it factors out of the complete sum over paths. Its coefficient of $(-v)^r$ is the elementary symmetric function of the $k$ distinct cell contents. Distinct grid positions remain distinct letters when their numerical contents coincide.

Since $\Delta_v$ commutes with nabla, (11) also gives

$$
\Delta_vE_j\Delta_v^{-1}=E_j-vE_{j+1}.
$$

Writing $a=\xi$ and $b=c\xi$, the complete ratio therefore satisfies the finite intertwining

$$
\boxed{
\mathsf R_\xi(E_j-bE_{j+1})
=(E_j-aE_{j+1})\mathsf R_\xi.
}
\tag{13}
$$

In particular,

$$
\mathsf R_\xi(p-bE_1)^k
=(p-aE_1)^k\mathsf R_\xi.
\tag{14}
$$

This form retains both evaluation factors with a finite number of creator words at each mark count.

Solving (13) as a formal $\xi$ series gives the equivalent dressed creator

$$
\boxed{
\mathsf R_\xi p\mathsf R_\xi^{-1}
=p-(1-c)\xi\sum_{j\geq0}(c\xi)^jE_{j+1}.
}
\tag{15}
$$

The ordinary exponential source consequently obeys

$$
\mathsf R_\xi e^{sp}\mathsf R_\xi^{-1}
=\exp\left(
s\left[p-(1-c)\xi\sum_{j\geq0}(c\xi)^jE_{j+1}\right]
\right),
\tag{16}
$$

as a formal series in $s,\xi$. Its $s^k$ coefficient contains exactly $k$ one-cell creations. Before summing the Pieri paths, the complete multiplier is

$$
\prod_{\square\in\lambda/\mu}
\frac{1-\xi\chi(\square)}{1-c\xi\chi(\square)}.
\tag{17}
$$

For $\rho,Q,U<1$, its joint coefficient norm is at most $[(1+\rho)/(1-\rho)]^k$. The stronger distinct-content estimate of [ward-content-envelope.md](ward-content-envelope.md) bounds one such product by a single whole-grid prefactor independent of $k$. These statements bound the scalar multiplier; they do not bound the remaining paired Pieri sum.

The convention in the Theta source paper uses a nabla operator with an additional sign $(-1)^{|\lambda|}$. Its conjugate of $p$ is therefore $-E_1$. With the unsigned convention above,

$$
\Theta_{e_1}=\frac{p-E_1}{M},\qquad
[\partial_{p_1},E_1]=D_0,
\qquad
[\partial_{p_1},\Theta_{e_1}]=\Delta_{e_1}.
\tag{18}
$$

The last identity also follows by extracting the coefficient of $xz$ in (7), and is consistent with $D_0=1-M\Delta_{e_1}$.

## Missing paired estimate

The circuit (8) resolves a formal-domain issue; it is not a Gaussian normal-ordering formula. The Theta gates retain the diagonal conjugation $\Pi$ and the factors $1/M_m$ in their ordinary creation sources. Separately majorizing those gates loses parameter cancellations. Equation (16) likewise replaces a creator by weighted currents, without evaluating its contraction with annihilation operators under the complete thermal trace.

A useful remaining statement would preserve the distinct active contents of (12) or (17) after all unmarked contractions and normalization-pole cancellations. The sufficient bound formulated in [ward-content-envelope.md](ward-content-envelope.md) permits a fixed factorial power in the active-set size and polynomial dependence on the total mark count per active cell. Its distinct-content summability theorem would then turn that cost into one tangential-radius-dependent prefactor and an arbitrarily small additional exponential rate in the mark count.

No such Theta-pair or paired normal-order bound is proved here. In particular, the finite-binomial identity does not justify assigning an independent norm to every Pieri edge, and the first-mode factorial does not replace the separate occupation factorials required for general modes. The full physical transverse neighborhood and the entropy proposition remain unresolved by this reduction.
