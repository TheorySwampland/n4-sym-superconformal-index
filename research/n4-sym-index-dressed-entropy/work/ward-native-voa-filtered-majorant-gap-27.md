# Vertex-algebra character bound and physical identification gap

Date: 2026-10-23. The proved Hilbert-scheme BRST construction has a rank-independent ordinary-character bound, obtained by retaining its ghost Euler cancellation. Transferring this bound to the physical Macdonald vacuum requires an ordinary-state-space identification or domination that does not follow from the proved signed Schur-character match. A separate filtered spanning hypothesis would also give an explicit joint coefficient bound throughout the strict native polydisk. The proposed small generators have positive native weights even after imposing $h=quw$. No paired-source bound or full-index conclusion follows. The character bound, conditional implications, and fixed-annulus observation below are new deductions awaiting separate review.

## Exact vacuum and variable map

Use the complete contracted integral from [the native thermal packet](ward-native-accretive-thermal-packet.md#complete-cauchy-contraction), without its scalar factor:

$$
\begin{aligned}
I_N(q,u,h)
&=\mathbb E_{U(N)}\exp\!\left[
\sum_{m\ge1}\frac{f(q^m,u^m,h^m)}m|p_m(U)|^2
\right],\\
f(q,u,h)&=\frac{q+u-qu-h}{1-h},\\
\mathcal S_{N,0}&=(h;h)_\infty^{-1}I_N.
\end{aligned}
\tag{1}
$$

The single-letter function in equation (4.26) of [Bonetti–Meneghelli, arXiv:2506.15678v1](https://arxiv.org/pdf/2506.15678v1) becomes precisely $f$ under

$$
t=h,\qquad a^2=q/u,\qquad \xi=qu/h.
\tag{2}
$$

Here $t$ denotes that paper's conformal fugacity, avoiding conflict with native $q$. Its Schur supercharacter weight is $t^{L_0}a^{2m}\xi^{R+r}$. Square roots in (2) cancel in the generator weights listed below. Equation (1) is a Macdonald vacuum, not the full superconformal index away from the Macdonald sector.

## Precise conditional spanning statement

Consider the following hypothesis for every $N$:

* The physical $R$-filtered Schur space for $SU(N)$ has associated graded equal to a quotient of the supercommutative differential algebra on the short multiplets of degrees $p=2,\ldots,N$ proposed in arXiv:2506.15678.
* The quotient respects conformal, flavor, parity, and $R+r$ gradings, with derivative weight $h$ and generator weights given in (3).
* The refined supercharacter of this associated graded is the exact $SU(N)$ Macdonald integral.

The first item is stronger than unfiltered generation: it requires every filtered class to admit a representative of the corresponding assigned generator degree. It is this strict filtered spanning statement, rather than the existence of a vertex algebra alone, that makes coefficientwise comparison available.

The proposed multiplet weights, derived from the table in §1, the $R$-weights in §2.4, and equations (4.16), (4.20), and (4.22) of that paper, are

$$
\begin{array}{c|c|c}
\text{family}&\text{native monomial}&\text{range}\\ \hline
W_p&q^a u^b&a,b\ge0,\ a+b=p\\
T_{W_p}&h q^a u^b&a,b\ge1,\ a+b=p\\
G_{W_p}^{+}&qu q^a u^b&a,b\ge0,\ a+b=p-1\\
G_{W_p}^{-}&h q^a u^b&a,b\ge0,\ a+b=p-1
\end{array}
\tag{3}
$$

Each row also has every derivative $h^n$, $n\ge0$. The two $G$ rows are odd. Their labels may be interchanged by convention without affecting the bound. For $U(N)$ append the decoupled degree-one multiplet: even letters $q,u$, odd letters $qu,h$, and all their derivatives. This agrees with the exact factorization $I_{U(N)}=\operatorname{PE}[f]I_{SU(N)}$.

Define the positive joint coefficient norm by

$$
\|F\|_{Q,U,H}=\sum_{a,b,c\ge0}|[q^au^bh^c]F|Q^aU^bH^c,
\qquad 0<Q,U,H<1.
\tag{4}
$$

Under the hypothesis above, forgetting parity bounds the absolute superdimension in each multidegree by the ordinary dimension of the free differential algebra. Replacing every exterior generator by a polynomial generator only increases that dimension. Finally extend the generator range to every $p\ge1$. Consequently

$$
\boxed{
\|I_N\|_{Q,U,H}\le M_\infty(Q,U,H)
:=\exp\!\left[
\sum_{k\ge1}\frac{g(Q^k,U^k,H^k)}k
\right],
}
\tag{5}
$$

where

$$
\boxed{
g(Q,U,H)
=\frac1{1-H}
\left[
\frac{(1+H)(1+QU)}{(1-Q)(1-U)}-1
\right].
}
\tag{6}
$$

For clarity, the count in the square brackets is the sum of four nonnegative series:

$$
\begin{aligned}
&\sum_{a+b\ge1}Q^aU^b
\;+H\sum_{a,b\ge1}Q^aU^b\\
&\qquad+QU\sum_{a,b\ge0}Q^aU^b
\;+H\sum_{a,b\ge0}Q^aU^b.
\end{aligned}
\tag{7}
$$

The factor $(1-H)^{-1}$ counts derivatives. No generator of weight one occurs. For fixed strict radii, $g(Q^k,U^k,H^k)=O(Q^k+U^k+H^k)$, so the series in (5) converges. Thus its bound is independent of $N$, and (1) would give

$$
\|\mathcal S_{N,0}\|_{Q,H,U}
\le\frac{M_\infty(Q,U,H)}{(H;H)_\infty}.
\tag{8}
$$

The order of arguments in the left side of (8) matches the packet notation. This is a joint Taylor coefficient estimate, conditional on the stated filtered quotient; it does not come from taking an absolute value of the Haar integrand.

All monomials in (3) have nonnegative native exponents. After $h=quw$, coefficient collection can only decrease the absolute coefficient norm. Therefore the same conditional conclusion applies at every strict $Q,U,W$ with $H=QUW$, including nonaccretive radii. No restriction $|\xi|<1$ is needed: the proposed generators have already been expressed in their actual positive native weights.

## What the primary theorem establishes

[Bonetti–Meneghelli](https://arxiv.org/pdf/2506.15678v1), §3, explicitly leaves its universal-algebra truncation and strong-generator identification without rigorous proof; §2.4 does the same for filtration compatibility. The BRST comparison in §4.5.2 reaches conformal weight four. These checks do not establish the hypothesis above at arbitrary degree and rank.

[Arakawa–Kuwabara–Möller, arXiv:2309.17308v2](https://arxiv.org/pdf/2309.17308v2), Theorems 6.7 and 6.11, prove the Hilbert-scheme construction, associated variety, and an embedding into $N-1$ copies of a $\beta\gamma bc$ system. Proposition 7.2 proves the unrefined Schur supercharacter identity. Those statements do not give the physically filtered small-generator quotient required in (5). In particular, a finite-rank construction is distinct from a bound on the number and multidegrees of strong generators uniform in rank.

The related [Gaberdiel–Li analysis, arXiv:2506.14655v2](https://arxiv.org/pdf/2506.14655v2), studies the OPE consistency and truncation pattern of the assumed short-multiplet spectrum. It does not supply the missing physical filtration theorem.

## A proved auxiliary ordinary-character bound

There is a stronger usable consequence of the Hilbert-scheme theorem than its free-field embedding. Write $V_N^{\mathrm{AKM}}$ for the global-section algebra denoted $V_{S_N}$ in arXiv:2309.17308, and remove the central-charge shift:

$$
Z_N^{\mathrm{AKM}}(T)
=\operatorname{Tr}_{V_N^{\mathrm{AKM}}}T^{L_0},
\qquad 0<T<1.
\tag{9}
$$

The no-ghost result used in §7.1 concentrates its BRST cohomology in degree zero. Consequently the ordinary, unsigned dimension of its cohomology equals the Euler character of the complex with matter fermions counted positively and gauge ghosts counted with their signs. Applying Lemma 7.1 and gauge projection therefore gives

$$
Z_N^{\mathrm{AKM}}(T)
=\mathbb E_{U(N)}\exp\!\left[
\sum_{m\ge1}\frac{d_m}{m}|p_m|^2
+\sum_{m\ge1}a_m(p_m+p_{-m})
\right],
\tag{10}
$$

where, with $s=\sqrt T$,

$$
d_m=\frac{2s^m}{1+s^m},\qquad
a_m=\frac{(1-(-1)^m)s^m}{m(1-s^{2m})}.
\tag{11}
$$

Indeed, the adjoint bosons and signed adjoint ghosts contribute $(2s^m-2s^{2m})/(1-s^{2m})=d_m$. The two fundamental bosonic towers and their two positively counted fermionic partners contribute $a_m(p_m+p_{-m})$. Thus the full adjoint cancellation remains inside (10); replacing all cochain ghosts by positive letters would lose the result.

For any finite set of modes with $0\le d_m<1$ and complex $a_m$, the following Haar-to-Hall bound holds:

$$
\mathbb E_{U(N)}\exp\!\left[
\sum_m\frac{d_m}{m}|p_m|^2
+2\operatorname{Re}\sum_m a_mp_m
\right]
\le
\prod_m(1-d_m)^{-1}
\exp\!\left[\sum_m\frac{m|a_m|^2}{1-d_m}\right].
\tag{12}
$$

To prove it, introduce independent centered complex Gaussians $z_m$ with variance $d_m/m$. Gaussian integration converts the integrand on the left to the expectation of $|\exp\sum_m(z_m+a_m)p_m|^2$. The finite-variable Haar norm of a symmetric function is the sum of its squared Schur coefficients over partitions of length at most $N$, so it is bounded by its full Hall norm. For this exponential, the full Hall norm squared is $\exp\sum_m m|z_m+a_m|^2$. Integrating the Gaussians yields (12). The argument includes $d_m=0$ by taking a deterministic zero Gaussian. Infinite-mode limits are justified here by uniform convergence on $U(N)$ and convergence of the right side.

Combining (10)–(12) proves the rank-independent bound

$$
\boxed{
Z_N^{\mathrm{AKM}}(T)\le B(T)
:=\prod_{m\ge1}\frac{1+s^m}{1-s^m}
\exp\!\left[
\sum_{\substack{m\ge1\\m\text{ odd}}}
\frac{4s^{2m}}{m(1-s^m)^3(1+s^m)}
\right]<\infty.
}
\tag{13}
$$

The same bound holds for the ordinary character of the factor $W_{S_N}$, since $V_{S_N}=W_{S_N}\otimes\beta\gamma\otimes\mathrm{SF}$ and the vacuum-normalized ordinary character of the extra tensor factor is at least one. This is an unconditional statement about the constructed algebra, using the cited mathematical BRST theorem.

Its potential physical implication needs less than the filtered small-generator hypothesis. Suppose the physical Schur space is graded-dimension dominated by $V_N^{\mathrm{AKM}}$ at each $L_0$, and that its Macdonald character is supported on native monomials $q^au^bh^c$ with $a,b,c\ge0$. The charge map (2) gives $a+b+2c=2L_0$. Put

$$
R=\max(Q,U,\sqrt H)<1.
\tag{14}
$$

Then $Q^aU^bH^c\le R^{2L_0}$, so the absolute multigraded supercharacter is bounded by the ordinary Schur dimension at $T=R^2$. The hypothesized domination would imply $\|I_N\|_{Q,U,H}\le B(R^2)$, without any small-generator theorem or detailed identification of the $R$-filtration.

The remaining hypothesis is substantive. The AKM construction uses a framed BRST complex, and its proof of equality with the gauge-theory Schur index establishes equality of signed characters. An equality of signed characters does not bound ordinary dimensions or identify the physical refinement: cancelling even/odd pairs are invisible to it. The source papers examined here do not give the required dimension-domination map. Thus (13) is proved for the constructed algebra; its proposed physical consequence is conditional.

## Why the proved free-field embedding is insufficient

The free fields in the established embedding have conformal and flavor weights

$$
\beta_p:(L_0,m)=(p/2,p/2),\qquad
\gamma_p:(L_0,m)=(1-p/2,-p/2),
\qquad 2\le p\le N.
\tag{15}
$$

These are the weights displayed in equation (B.5) of arXiv:2506.15678 and follow also from the conformal structures in Theorem 6.7 of arXiv:2309.17308. At unrefined flavor the boson $\gamma_2$ has weight zero, and $\gamma_p$ has negative conformal weight for $p>2$. The ambient unsigned character therefore diverges, although the embedded global-section algebra is of CFT type.

Even adding a flavor modulus does not produce a fixed annulus uniform in rank. Let $0<T<1$ be the conformal radius, $A>0$ the flavor modulus, and $s=T^{1/2}A$. The two bosonic zero-derivative weights are

$$
B_p=s^p,\qquad C_p=T s^{-p}.
\tag{16}
$$

Convergence of their polynomial partition functions requires $B_p,C_p<1$ for every $p\le N$, equivalently

$$
T^{1/N}<s<1.
\tag{17}
$$

No fixed $s$ satisfies (17) for arbitrarily large $N$. Hence the statement that the ambient realization has only $O(N)$ field systems cannot by itself yield an $\exp(O(N))$ bound at fixed fugacities. The signed Euler calculation (10)–(13) succeeds precisely by using the global BRST construction instead. This obstruction concerns the direct unsigned embedding estimate, not the character of the physical subalgebra.

## Paired source and residue alternative

The target packet contains $|p_1(U)|^{2r}$ inside the complete signed contraction. A vacuum filtered quotient would prove (8), but it gives no inequality for that insertion. To obtain the desired source base from this route, one additionally needs an identified filtered source space whose supercharacter is the inserted integral, together with a graded spanning map from the vacuum differential algebra tensored with a source space of controlled dimension and weight. Neither the vacuum character identity nor the pointwise inequality $|p_1(U)|\le N$ supplies such a map for a signed coefficient norm.

For the auxiliary real Euler contraction itself, the paired insertion does obey the exact bound

$$
\begin{aligned}
\mathfrak Z_{N,r}^{\mathrm{AKM}}(T)
&:=\mathbb E_{U(N)}|p_1|^{2r}
\exp\!\left[
\sum_{m\ge1}\frac{d_m}{m}|p_m|^2
+\sum_{m\ge1}a_m(p_m+p_{-m})
\right]\\
&\le N^{2r}B(T).
\end{aligned}
\tag{18}
$$

Here the exponential is positive on the unitary contour because the $d_m,a_m$ are real, so $|p_1|^{2r}\le N^{2r}$ is legitimate after the ghost Euler contraction has been completed. This identifies a possible source-domination target with the desired base one. Equation (18) does not identify the integral as an ordinary source cohomology character: an appropriate no-ghost statement with source coefficients, and a physical comparison map, would still have to be proved before that interpretation could be used.

The alternative [residue paper, arXiv:2511.10732v4](https://arxiv.org/html/2511.10732v4), proves low-rank closed forms, with the $SU(3)$ result in (6.14); its all-rank specialization (6.17) is conjectural. Its first integration convergence mechanism in §3.2 does not transfer directly to arbitrary source degree: [the source-tower calculation](ward-native-residue-source-convergence-obstruction.md) gives generic inserted residue asymptotics proportional to $h^{(N-1-r)k}$ along the $k$th tower in native notation. This loss is now addressed exactly by [the signed source completion](ward-native-residue-source-signed-completion.md), which subtracts finitely many source jets, retains the resonant theta period, and restores the complete original contour. That completion is an identity for arbitrary source power; a uniform coefficient-norm estimate for its fully contracted expression remains open.

The useful new target is therefore exact: establish a physical graded-dimension domination by the constructed algebra, or prove the stronger filtered spanning hypothesis, then find a source-space analogue retaining the complete paired insertion. None of the examined theorems presently closes those physical all-degree requirements.
