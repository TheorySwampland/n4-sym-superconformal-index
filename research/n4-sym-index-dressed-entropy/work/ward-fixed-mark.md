# Fixed marked Ward trace

Every fixed transverse Taylor coefficient of the physical Ward trace is absolutely summable in the thermal degree at all strict radii. The proof estimates paired Macdonald coefficients on a larger parameter torus whose logarithmic radii have a quadratic irrational ratio, then transfers the estimate to the desired joint coefficient norm by Cauchy's formula. Equal-length row blocks telescope before absolute values are taken. The resulting growth in the external degree is subexponential.

This does not establish a positive transverse radius: the constants and exponents below depend on the fixed marked degree. The derivation is new and awaits independent review.

## Statement

Retain the modified Macdonald operator of [ward-gaussian.md](ward-gaussian.md),

$$
\mathsf R_\xi\widetilde H_\lambda
=R_\lambda\widetilde H_\lambda,\qquad
R_\lambda=\prod_{(i,j)\in\lambda}
\frac{1-\xi q^{j-1}u^{i-1}}{1-\xi q^ju^i}.
$$

For a finitely supported multi-index $\gamma$, put

$$
b=\sum_{m\ge1}m\gamma_m,\qquad
p^\gamma=\prod_mp_m^{\gamma_m},\qquad
\partial^\gamma=\prod_m\partial_{p_m}^{\gamma_m},
$$

$$
F_{d,\gamma}(\xi,q,u)
=\operatorname{Tr}_{\Lambda_d}
\left(p^\gamma\partial^\gamma\mathsf R_\xi\right).
$$

For every fixed $\gamma$ and every $\rho,Q,U<1$, there are finite constants $K_\gamma,C_\gamma$ such that

$$
\boxed{
\|F_{d,\gamma}\|_{\rho,Q,U}
\le K_\gamma
\exp\!\left[C_\gamma\sqrt{d+1}\log(d+2)\right].
}
\tag{1}
$$

The norm is the absolute Taylor coefficient norm jointly in $\xi,q,u$. In particular, for every $H<1$,

$$
\boxed{
\left\|
\operatorname{Tr}\left(h^D p^\gamma\partial^\gamma\mathsf R_\xi\right)
\right\|_{\rho,Q,U,H}
<\infty.
}
\tag{2}
$$

The trace vanishes in degrees $d<b$, so division by $h^b$ also gives an analytic, absolutely summable series. All four radii may be chosen independently below one.

## Parameter torus

Choose larger radii

$$
Q<Q_1<1,\qquad U<U_1<1,\qquad
\alpha=-\log Q_1,\qquad \beta=-\log U_1
$$

so that $\alpha/\beta$ is a positive quadratic irrational. Such a choice is possible in any open pair of intervals for $\alpha,\beta$. The elementary quadratic irrational estimate gives a constant $c>0$ such that

$$
|\alpha r+\beta s|
\ge\frac{c}{|r|+|s|}
\quad\text{for }(r,s)\in\mathbb Z^2\setminus\{(0,0)\}.
\tag{3}
$$

For completeness, after clearing the rational coefficients of the quadratic equation, the product of $r\alpha/\beta+s$ with its algebraic conjugate is a nonzero rational number whose denominator has a fixed bound. The conjugate factor is at most a fixed multiple of $|r|+|s|$, proving (3).

On $|q|=Q_1$, $|u|=U_1$, let $v=q^ru^s$ with $0<|r|+|s|\le N$. Then

$$
\frac{|1-v|}{\max(1,|v|)}
\ge 1-\exp(-|\alpha r+\beta s|)
\ge\frac{c_1}{N+1}.
\tag{4}
$$

Consequently, for any one of a fixed finite set of monomials $c_0(q,u)$,

$$
\left|\frac{1-c_0v}{1-v}\right|
\le C(N+1).
\tag{5}
$$

The same estimate applies to the reversed quotient, after replacing $v$ by $c_0v$, provided its denominator exponent vector is nonzero. The constant is uniform in the phases of $q,u$. Large ratios cause no separate loss: the numerator and denominator in (5) contain the same monomial $v$, up to the fixed multiplier $c_0$.

## Corner residue

The first-mode case already follows from the corner current of [ward-physical-firstmark.md](ward-physical-firstmark.md). Write $a_0=qu$, let $\mathcal A_\lambda,\mathcal R_\lambda$ be the addable and removable contents, and recall

$$
P_\lambda(t)
=a_0\,
\frac{\prod_{\chi\in\mathcal A_\lambda}(1-t\chi/a_0)
      \prod_{\chi\in\mathcal R_\lambda}(1-a_0t\chi)}
     {\prod_{\chi\in\mathcal A_\lambda}(1-t\chi)
      \prod_{\chi\in\mathcal R_\lambda}(1-t\chi)}.
$$

The coefficients of $(1-t\chi)^{-1}$ in $(1-P_\lambda(t))/(1-a_0)$ are the signed paired one-cell Pieri coefficients. At an addable content $x$, the paired coefficient is

$$
\prod_{\chi\in\mathcal A_\lambda\setminus\{x\}}
\frac{1-\chi/(a_0x)}{1-\chi/x}
\prod_{\chi\in\mathcal R_\lambda}
\frac{1-a_0\chi/x}{1-\chi/x}.
\tag{6}
$$

For a removable content the same product with that corner omitted has the extra factor $a_0$. Every factor in (6) has form (5), with exponent differences bounded by $2(|\lambda|+1)$.

If $\lambda$ has $k$ distinct positive row lengths, its two corner sets contain $2k+1$ cells in total. Both

$$
k(k+1)/2\le|\lambda|,
\qquad
k\le2\,\operatorname{Dur}(\lambda)
\tag{7}
$$

hold, where $\operatorname{Dur}$ is the Durfee-square side. The second inequality follows by splitting the row lengths into values greater than the Durfee side and values at most that side. Thus paired one-cell coefficients are bounded by a power of $C(d+1)$ with exponent at most $4\operatorname{Dur}(\lambda)+1$, hence by $\exp(O(\sqrt d\log d))$.

Macdonald adjointness can then normalize each one-cell edge. The paired $p_1^b,\partial_{p_1}^b$ coefficient is the square of a sum of products of these normalized edge coefficients. Only finitely many paths of length $b$ occur, giving (1) for repeated first-mode marks. The next argument supplies all modes and an explicit Durfee-dependent estimate.

## Elementary strip

Use ordinary Macdonald parameters $(q,t)=(q,u^{-1})$, then duality and conjugate partitions to pass to

$$
(a,s)=(u^{-1},q).
$$

The rational Pieri formulas remain valid even though $|a|>1$. In a row cutoff $L$, let $\kappa=\nu+\mathbf1_A$ be a legal vertical strip with $|A|=r$. From equations (2)–(3) of [ward-macdonald-skew.md](ward-macdonald-skew.md),

$$
[P_\kappa]e_rP_\nu
=\prod_{\substack{i<j\\i\notin A,\ j\in A}}
F(\nu_i-\nu_j,j-i),
\tag{8}
$$

$$
[Q_\kappa]e_rQ_\nu
=\prod_{i\in A}H_i(\nu_i)
 \prod_{\substack{i<j\\i\in A,\ j\notin A}}
F(\nu_i-\nu_j+1,j-i),
\tag{9}
$$

where

$$
F(\delta,\ell)
=\frac{(1-a^\delta s^{\ell-1})(1-a^{\delta-1}s^{\ell+1})}
       {(1-a^\delta s^\ell)(1-a^{\delta-1}s^\ell)},
\qquad
H_i(n)=\frac{1-a^{n+1}s^{L-i}}{1-a^ns^{L-i+1}}.
$$

Fix an active row, and group its inactive interaction partners into consecutive blocks having one common row length. Within such a block, $\delta$ is constant and the distances range from $v$ to $w$. The product telescopes:

$$
\prod_{\ell=v}^wF(\delta,\ell)
=
\frac{(1-a^\delta s^{v-1})(1-a^{\delta-1}s^{w+1})}
     {(1-a^\delta s^w)(1-a^{\delta-1}s^v)}.
\tag{10}
$$

It is essential to regroup these four endpoints before estimating. With

$$
x=a^{\delta-1}s^v,\qquad
y=s^{w-v+1}x,\qquad c_0=a/s,
$$

equation (10) becomes

$$
\boxed{
\prod_{\ell=v}^wF(\delta,\ell)
=\frac{1-c_0x}{1-x}\,
 \frac{1-y}{1-c_0y}.
}
\tag{11}
$$

Thus a block contributes only two quotients covered by (5), irrespective of its length. Also $H_i(n)=(1-c_0v_i)/(1-v_i)$ with $v_i=a^ns^{L-i+1}$.

All these denominator exponent vectors are nonzero: every denominator in (8)–(11) has a positive power of $s$ before converting to $(q,u)$. Their exponents are bounded by $O(d+1)$ if all partitions have size at most $d$ and $L\le d+1$.

Let $D$ bound the Durfee side of every partition under consideration. There are at most $2D$ distinct positive row lengths and one zero length. Removing the other active rows splits the constant-length blocks at most $r$ additional times. Each active row therefore sees at most $2D+1+r$ blocks. Equations (8)–(11) give, in both bases,

$$
\boxed{
|[P_\kappa]e_rP_\nu|,
\ |[Q_\kappa]e_rQ_\nu|
\le [C(d+1)]^{\,4rD+3r+2r^2}.
}
\tag{12}
$$

The cutoff recovers the stable coefficients: a degree-increasing path leaving it cannot return to the prescribed endpoint.

## General fixed mark

Newton's identities express any fixed $p^\gamma$ of degree $b$ as a finite linear combination of products $e_{r_1}\cdots e_{r_j}$ with $\sum r_i=b$. Write $A_\gamma$ for the sum of the absolute values of these fixed scalar coefficients.

For a fixed pair $\mu\subseteq\lambda$ of sizes $d-b,d$, every contributing intermediate partition lies inside $\lambda$. Thus its Durfee side is at most $D=\operatorname{Dur}(\lambda)$. With $L=d+1$, the number of row choices in all strip steps is at most $(d+1)^b$. Multiplying (12), using $\sum r_i^2\le b^2$, gives

$$
|a_P^\gamma|,\ |a_Q^\gamma|
\le A_\gamma[C(d+1)]^{\,4bD+4b+2b^2},
\tag{13}
$$

where

$$
a_P^\gamma=[P_{\lambda'}(u^{-1},q)]p^\gamma P_{\mu'}(u^{-1},q),
\qquad
a_Q^\gamma=[Q_{\lambda'}(u^{-1},q)]p^\gamma Q_{\mu'}(u^{-1},q).
$$

The pairing must be taken before any hook normalization is estimated. Define the modified paired coefficient

$$
\beta^\gamma_{\lambda\mu}
=(p^\gamma)_{\lambda\mu}
(\partial^\gamma)_{\mu\lambda}.
$$

Its exact expression is

$$
\boxed{
\beta^\gamma_{\lambda\mu}
=
\left[
\prod_m
\left(\frac{1-q^m}{m(1-u^{-m})}\right)^{\gamma_m}
\right]a_P^\gamma a_Q^\gamma.
}
\tag{14}
$$

Here is a derivation. The modified basis is obtained from the ordinary basis at $(q,t)=(q,u^{-1})$ by $Y=X/(1-t)$ and diagonal normalization. In a paired coefficient, both the diagonal normalization and the factors $(1-t^m)^{\gamma_m}$ from this plethystic substitution cancel. In the ordinary scalar product,

$$
(p^\gamma)^*
=\prod_m\left(m\frac{1-q^m}{1-t^m}\right)^{\gamma_m}\partial^\gamma,
\qquad
\langle P_\lambda,P_\lambda\rangle=b_\lambda^{-1}.
$$

Hence the ordinary pair is $A_P^\gamma A_Q^\gamma$ divided by the displayed adjoint factor. Macdonald duality multiplies each $p_m$ by $(-1)^{m-1}(1-q^m)/(1-t^m)$ and exchanges $P$ with conjugate $Q$. The squared duality factor cancels one copy of the adjoint factor, leaving (14). This is the multi-mode form of equation (1) in [ward-macdonald-skew.md](ward-macdonald-skew.md).

The prefactor in (14) is bounded on the chosen torus by a constant depending on $\gamma,Q_1,U_1$ only. Combining (13)–(14),

$$
|\beta^\gamma_{\lambda\mu}|
\le B_\gamma[C(d+1)]^{\,8bD+8b+4b^2}.
\tag{15}
$$

No monomial depending on the background size or $n(\lambda)$ remains.

## Thermal sum

Choose $\rho<\rho_1<1$. The spectral eigenvalues have the uniform torus bound

$$
|R_\lambda|
\le L_{\rm grid}
:=\prod_{i,j\ge0}
\frac{1+\rho_1 Q_1^jU_1^i}
     {1-\rho_1 Q_1^{j+1}U_1^{i+1}}
<\infty.
\tag{16}
$$

There are at most $(d+1)^b$ possible $\mu\subseteq\lambda$ with $|\lambda\setminus\mu|=b$. Using $D\le\sqrt d$ in (15), the spectral trace gives

$$
\sup_{\substack{|\xi|=\rho_1\\|q|=Q_1,\ |u|=U_1}}
|F_{d,\gamma}|
\le L_{\rm grid}B_\gamma p(d)
[C(d+1)]^{\,8b\sqrt d+9b+4b^2}.
\tag{17}
$$

The partition count $p(d)=\exp(O(\sqrt d))$ makes (17) subexponential in $d$ for every fixed $\gamma$. For $\gamma=0$, the simpler bound $L_{\rm grid}p(d)$ applies.

The resonance-cancellation theorem of [ward-gaussian.md](ward-gaussian.md#all-degree-resonance-cancellation) says

$$
\mathcal D_d\mathsf R_\xi|_{\Lambda_d}
\in\operatorname{Mat}\mathbb Q[q,u,\xi],
\qquad
\mathcal D_d
=\prod_{\substack{i,j\ge1\\ij\le d}}(1-\xi q^ju^i).
$$

Multiplication by $p^\gamma\partial^\gamma$ and taking a finite trace preserve this regularity. Therefore $F_{d,\gamma}$ is holomorphic throughout $|\xi|,|q|,|u|<1$, including the resonance loci inside the chosen torus. Cauchy's formula gives

$$
\|F_{d,\gamma}\|_{\rho,Q,U}
\le
\frac{
\displaystyle\sup_{|\xi|=\rho_1,\ |q|=Q_1,\ |u|=U_1}
|F_{d,\gamma}|
}{
(1-\rho/\rho_1)(1-Q/Q_1)(1-U/U_1)
}.
\tag{18}
$$

Equations (17)–(18) prove (1). Since $H^d\exp(o(d))$ is summable for every $H<1$, they also prove (2).

## Physical coefficient

For the activity of [ward-physical-trace.md](ward-physical-trace.md),

$$
A_m=h^m+\delta_m,\qquad
\delta_m=(1-h^m)\frac{s^m-z^m}{1-z^m},
$$

the exact occupation expansion is

$$
T(s,h,z)
=\sum_\gamma
\frac{\delta^\gamma}{\gamma!}\,
h^{-b}
\operatorname{Tr}
\left(h^D p^\gamma\partial^\gamma\mathsf R_\xi\right).
\tag{19}
$$

A fixed coefficient $[s^rz^\ell]$ in (19) involves only finitely many multi-indices with $b\le r+\ell$. Every such coefficient therefore has finite joint norm at every $\rho,Q,U,H<1$. In particular, the first marked coefficient converges even outside the sufficient Cartan-expansion region imposed in [ward-physical-firstmark.md](ward-physical-firstmark.md).

This is a coefficientwise statement in the transverse variables. The powers $4b^2$ in (17), the Newton constants, and the thermal summation have not been controlled by one exponential base in $b$. Thus this result does not sum all marks or establish the positive physical transverse neighborhood needed for the entropy problem.

## Small Durfee sector

Before replacing $D$ by $\sqrt d$, equation (15) gives the sharper bound

$$
|\beta^\gamma_{\lambda\mu}|
\le B_\gamma[C(d+1)]^{\,8bD+8b+4b^2}.
\tag{20}
$$

For a fixed Durfee cutoff $D_0$, the dependence on $d$ is only polynomial. Moreover, the partitions with Durfee side at most $D_0$ have generating series

$$
\sum_{\operatorname{Dur}(\lambda)\le D_0}H^{|\lambda|}
=\sum_{D=0}^{D_0}\frac{H^{D^2}}{(H;H)_D^2}.
\tag{21}
$$

Thus their marked contribution can also be bounded using finitely many derivatives of this rational thermal series. Equation (20) may be useful when separating small-Durfee exceptional shapes from a sector where newly added contents are small. No all-mark estimate for that separation is asserted here.

## Decorated finite word

The same estimate applies to finite words with bounded scalar decorations on their Pieri edges. This is useful for a thermal identity with a spectral cutoff.

Fix a word of multiplication and differentiation operators $p_m,\partial_{p_m}$, having total degree change zero, and let $B$ bound the sum of its positive degree changes. Only finitely many modes and letters are allowed; $B$ is fixed. Multiply each nonzero matrix coefficient by an arbitrary scalar edge function whose absolute value on the chosen parameter torus is at most $M\ge1$. Diagonal scalar insertions with the same bound are allowed. Let $J$ be the number of scalar insertions.

Take an external partition $\lambda$ of degree $d$ and Durfee side at most $L$. Every partition on a contributing path has degree at most $d+B$ and Durfee side at most $L+B$. The paired estimate (15), with a single-mode multi-index, also bounds each normalized multiplication or differentiation coefficient. More explicitly, in the modified Macdonald scalar product,

$$
p_m^*=c_m\partial_{p_m},\qquad
c_m=(-1)^{m-1}m(1-q^m)(1-u^m).
$$

The normalized multiplication coefficient has magnitude $\sqrt{|c_m\beta^{(m)}|}$; the reverse differentiation coefficient has magnitude $\sqrt{|\beta^{(m)}/c_m|}$. The constants $c_m$ are nonzero and bounded above and below on the fixed torus. Equivalently, all partition norm factors telescope around a closed path. No absolute estimate of a complete background hook quotient is needed.

There are at most a fixed power of $d+B+1$ possible paths. Therefore a constant $C_B$ depending on the fixed word and torus, but not on $d,L,M$, gives

$$
\sum_{\substack{\text{closed paths}\\\text{starting at }\lambda}}
|\text{decorated path weight}|
\le M^J[C_B(d+B+1)]^{C_B(L+B+1)}.
\tag{22}
$$

This assertion does not require the decorations to be identical on different paths, or to preserve an exact multiplication operator. Absolute values of spectral-cutoff indicators and their commutator differences are at most one and can be inserted for free. The same bound applies to a strip $L-c\le\operatorname{Dur}(\lambda)\le L+c$, with any fixed $c$, by enlarging the upper cutoff.

Put $H=e^{-\varepsilon}$ with $0<\varepsilon\le1$, and assume $1\le L\le\varepsilon^{-1}$. Include $\mathsf R_\xi$ in the trace and use its uniform bound (16). The absolute thermal contribution of the sector $\operatorname{Dur}(\lambda)\le L$ then obeys

$$
\boxed{
\sum_{\operatorname{Dur}(\lambda)\le L}
H^{|\lambda|}|R_\lambda|
\sum_{\text{closed paths at }\lambda}
|\text{decorated path weight}|
\le
K_BM^J
\exp\!\left[
K_B(L+B+1)\log\frac{L+B+2}{\varepsilon}
\right].
}
\tag{23}
$$

To see this directly, let $a=C_B(L+B+1)$. Absorb the degree polynomial by splitting the thermal weight:

$$
(d+B+1)^ae^{-\varepsilon d}
\le e^{\varepsilon(B+1)/2}
\left(\frac{2a}{e\varepsilon}\right)^a
e^{-\varepsilon d/2}.
$$

For $\varepsilon L\le1$, the Durfee generating formula (21) gives

$$
\sum_{\operatorname{Dur}(\lambda)\le L}e^{-\varepsilon|\lambda|/2}
\le
(L+1)\frac{(4/\varepsilon)^{2L}}{(L!)^2}
\le
(L+1)\left(\frac{4e}{\varepsilon L}\right)^{2L}.
\tag{24}
$$

Equations (22)–(24) imply (23). A fixed enlargement of the cutoff only changes its constants. A further factor $e^{\eta\varepsilon d}$ is also allowed for any fixed $\eta<1$, by replacing $\varepsilon$ with $(1-\eta)\varepsilon$.

In particular, if $M$ is polynomial in $\varepsilon^{-1}$ and

$$
L=\lceil\varepsilon^{-1/2}\rceil,
$$

then (23) is

$$
\exp\!\left[O_B\!\left(\varepsilon^{-1/2}
\log\varepsilon^{-1}\right)\right]
=\exp(o(\varepsilon^{-1})).
\tag{25}
$$

The full partition function satisfies $\log Z(e^{-\varepsilon})\ge c/\varepsilon$ for some $c>0$: retain the factors with $1\le m\le\varepsilon^{-1}$ in its product. Thus the absolute cutoff contribution in (25), divided by $Z(e^{-\varepsilon})$, tends to zero exponentially on the $1/\varepsilon$ scale.

For an additional summation index $n$, (23) still applies after summing scalar majorants of the form

$$
\varepsilon^{-A}(n+1)^A
e^{c n\varepsilon}H^{2n},
\qquad c<2,
$$

because their sum is polynomial in $\varepsilon^{-1}$. This covers a fixed number of edges dressed by a thermal geometric series whenever its residual exponential rate has the displayed strict margin.

The cutoff assertion is pointwise, uniformly in the phases on the selected larger torus. A spectral Durfee projector can itself have Macdonald resonance poles inside that torus. Cauchy's formula may therefore be applied only after the cutoff terms have been recombined into an operator or trace for which resonance regularity has been established. Equation (23) alone is not a joint coefficient bound for the separated cutoff trace.
