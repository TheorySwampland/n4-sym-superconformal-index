# Literature and abelian-factor analysis

This note records primary-source inspection on 2026-10-16, with further sources added on 2026-10-20 and 2026-10-25. It does not establish or refute the proposition in the input. The precise distinction between a strict coefficientwise infinite-rank limit and coefficients at charges of order $N^2$ is essential throughout.

## Source assessment

* [Choi et al., 2501.17217v2, §1.3 and §4](https://arxiv.org/html/2501.17217v2#S1.SS3) formulate the unobstructed-saddle relation as a conjecture. Their phase diagram is conditional on that relation and dressed concentration. Appendix A explicitly demonstrates exponentially severe alternating-sum cancellation in a binomial example. Thus smooth entropy data along an index line are insufficient to prove the desired lower bound. Their comparison is finite rank. The present four-dimensional window is a separate regularization and is not a result of that paper.
* [Deddo–Pando Zayas–Zhou, 2502.01614v2, §4.3 and §5](https://arxiv.org/html/2502.01614v2#S4.SS3) use $U(N)$. Their two-giant calculation reaches $N=15$ through grading $j=107$ and observes deviations from ordinary black-hole entropy. This is evidence for additional contributions, not a controlled sequence with all charges proportional to $N^2$. Their equal-potential specialization also sums over electric-charge differences.
* [Cabo-Bizet, 2512.19946v2, §3.3](https://arxiv.org/html/2512.19946v2#S3.SS3) computes an explicit dressed correction to an orbifold action in a small-angular-potential expansion. Its function is $\gamma=-(\delta\omega_1+\delta\omega_2)^2/(16\delta\omega_1\delta\omega_2)$, entering as $\pi i sN^2\gamma$. The paper leaves generic saddle actions and gravitational identification unfinished. The displayed correction becomes a pure phase when the angular potentials coincide. Consequently that family alone does not yield the entropy enhancement required by unequal-electric-charge DDBH phases at equal angular momenta. This last inference concerns only the displayed family. No conclusion about all index saddles follows. The paper's broader unsigned-localization claims are not used here.
* [Tierz, 2607.03735v1](https://arxiv.org/html/2607.03735v1) proves a diagonal-extraction formula for the strict infinite-rank multigraviton index and supplies exact $U(3)$ coefficients with selected $SU(3)$ checks. The method retains two electric-charge-difference fugacities and takes their constant term, so the data are more directly relevant than equal-potential sums. The exact infinite-rank product gives $\prod_{k\ge1}(1-p^kx^{3k})(1-p^{-k}x^{3k})\sum_{n\ge0}\mathsf p(n)^3x^{6n}$ after this projection. Its zero intervals diagnose finite-rank corrections; they do not imply zero windows when $N$ and grading grow together. The boundary and adjacent-line identities concern vanishing intensive distance from the outer boundary, outside the interior claim.
* [Ren–Huang, 2604.00924v2, §4–§6](https://arxiv.org/html/2604.00924v2) express the full $U(N)$ index through elliptic Macdonald functions and generalized partitions. The structure and normalization constants do not yet have closed formulas. Their perturbation in the elliptic fugacity is developed mainly at $N=2$, and the infinite-rank check reproduces the multigraviton product. This offers a possible future partition variational formulation but presently supplies no uniform estimate at partition sizes and coefficient gradings of order $N^2$.
* [Arabi Ardehali–Hong–Liu, 1912.04169v3, §3](https://arxiv.org/html/1912.04169v3#S3) study partial deconfinement through $C$ clusters of holonomy eigenvalues. Their asymptotic analysis takes the Cardy limit before large rank. Conjecture 1 proposes a sum over cluster actions; its infinite sum is explicitly an asymptotic prescription, not a convergent expansion. The formal Legendre transform of the $C$-cluster contribution gives $S_C(Q,J)=S_{\mathrm{BH}}(Q,J)/C$, subject to the same charge relation and dominance assumptions. These known cluster saddles therefore do not supply the conjectured linear small-charge entropy from a variable-size deconfined block. Their ensemble, order of limits, and lack of a signed-coefficient estimate also preclude using them as a proof of the proposition here.
* [Holden, 2604.00095v1, §5–§6](https://arxiv.org/html/2604.00095v1#S5) finds evidence for an instanton instability of the small-black-hole saddle in the equal-fugacity index, suggesting an additional phase. The calculation truncates the matrix-model Fourier action to one, two, or three modes. In the three-mode calculation the onset is near $q=0.46$ in the paper's normalization; the next omitted coupling is small, but no uniform truncation bound is proved. The proposed endpoint is a multicut phase, possibly related to partial deconfinement or brane nucleation. This is a concrete reason not to assume that the ordinary single-cut saddle is globally sufficient. It is not an exact counterexample here: the full multicut entropy, relevant contour participation, and four-variable signed local coefficient asymptotics remain undetermined.

### Lorentzian saddle prescription

[Kolanowski–Marolf–Wang–Zheng, 2608.07660v1](https://arxiv.org/html/2608.07660v1), inspected on 2026-10-20, proposes a Lorentzian bulk prescription that removes large black-hole contributions through Stokes transitions at low fugacity. Its explicit analysis restricts potentials and charges to a symmetric sector. The authors leave brane effects, dressed phases, and a corresponding contour analysis of the growing-dimensional CFT integral open. Appendix A proves vacuum convergence as $\operatorname{Im}\tau\to\infty$ at fixed rank; that expansion alone is not a rank-uniform estimate. Thus this paper does not decide the four-variable coefficient-window proposition. Independently, [uniform-cusp.md](uniform-cusp.md) supplies a rank-uniform, zero-free low-fugacity bound directly from the exact character expansion. It constrains a complete saddle sum but does not identify individual contour coefficients.

### Hyperbolic endpoint

A possible analytic connection for the complex endpoint is [Eynard–Kristjansen, hep-th/9512052](https://arxiv.org/abs/hep-th/9512052). They express the auxiliary function of the random-lattice \(O(n)\) model using theta functions and study \(|n|>2\). This suggests a method worth testing against the hyperbolic collision monodromy in [complex-gap-monodromy.md](complex-gap-monodromy.md): infinite algebraic branching does not itself prevent a transcendental uniformization. No identification of that model with the present three-component rotated-resolvent problem has been established.

### Giant-graviton continuation

[Chen–Mahajan–Tang, 2407.08155v1](https://arxiv.org/html/2407.08155), inspected on 2026-10-25, derives the double-contour Fredholm sectors from eigenvalue instantons without the intermediate Hubbard–Stratonovich transformation. The discussion explicitly restricts the instanton analysis to the confining phase and uses formal large-rank expansions. The abstract's convergence description does not supply the marked-Gaussian integrability or macroscopic-sector estimate needed at the complex points considered here. The [finite physical-degree resummation](global-fredholm-resummation-37.md) provides a separate reconstruction that does not exchange the infinite sector sum and the Gaussian integral.

[Ezroura–Liu–Rajappa, 2408.02759v1](https://arxiv.org/html/2408.02759), also inspected on 2026-10-25, relates Murthy sectors to wrapped D3-brane contributions while retaining the distinction between analytic continuation and a fixed unit-circle prescription. A wrapped rank-$m$ contribution generally receives several sector sizes up to $m$. The paper gives explicit half-BPS and Schur calculations; its full $1/16$-BPS pole-family identification remains incomplete without the additional continuation terms. This is a useful model for regrouping physical currents before estimating them, rather than a theorem bounding the complete source current or the entropy in the present problem.

### Variable-rank block check

One might try to replace an $N$-color black hole of small intensive charge $\lambda v$ by an $M$-color deconfined block with $M\sim\sqrt\lambda N$. A positive state-counting model can motivate an entropy proportional to $\lambda$, which would exceed a $\lambda^{3/2}$ branch at sufficiently small $\lambda$. That argument is not a signed-index lower bound. In the large-rank double-trace action, writing the normalized holonomy density as a uniform density plus a fraction $\nu=M/N$ of a nonuniform component scales its nonzero Fourier modes by $\nu$, and hence its action by $\nu^2$. Varying $\nu$ introduces an additional stationarity condition; one cannot freely choose a rank and keep the original chemical-potential saddle. Furthermore, a rank-$M$ cohomology class does not automatically inject into rank $N$ with its signed degeneracy preserved. A useful counterexample would therefore require an actual contributing saddle with its filling fraction determined, or direct coefficient estimates, rather than a Maxwell construction or block-counting analogy.

## Exact abelian-factor result

The following derivation uses the specified integral directly, independently of the literature's gravitational interpretation.

Write $X=x_1x_2x_3=pq$ and let $\Gamma\subset\mathbb Z^4$ be the additive semigroup generated by

$$
e_1,e_2,e_3,e_4,(1,1,1,-1).
$$

Its real cone is $C=\pi(\mathbb R_{\ge0}^5)$. The grading $j(a)=2(a_1+a_2+a_3)+3a_4$ takes values $2,2,2,3,3$ on those generators and is strictly positive on $C\setminus\{0\}$. In particular each bounded-grade subset of $\Gamma$ is finite. Since

$$
f=\frac{x_1+x_2+x_3-x_1x_2-x_1x_3-x_2x_3-p-q+2pq}{(1-p)(1-q)},
$$

the indices and the formal factors below have support in $\Gamma$.

Set $F=\operatorname{PE}[f]$. The adjoint integrand is invariant under the common central $U(1)$ of $U(N)$, so normalized Haar integration of that integrand agrees on $SU(N)$ and $U(N)$. Removing the singlet character therefore gives exactly

$$
\mathcal I_{U(N)}=F\mathcal I_{SU(N)},\qquad
\mathcal I_{SU(N)}=F^{-1}\mathcal I_{U(N)},\qquad
F^{-1}=\operatorname{PE}[-f].
$$

Both $F$ and $F^{-1}$ are independent of $N$ and have constant coefficient one.

### Subexponential coefficient mass

For a series $H=\sum h_a x^a$ supported on $\Gamma$, define

$$
M_K(H)=\sum_{a\in\Gamma:\,j(a)\le K}|h_a|.
$$

Under $x_i=t^2$, $p=q=t^3$, a coefficientwise absolute majorant for the single-letter series is

$$
g(t)=\frac{3t^2+2t^3+3t^4+2t^6}{(1-t^3)^2}.
$$

Taking absolute values in the formal exponential gives, for either $H=F$ or $F^{-1}$,

$$
\sum_a|h_a|t^{j(a)}\le\exp\left(\sum_{m\ge1}\frac{g(t^m)}m\right),\qquad 0<t<1.
$$

There is a numerical constant $c$ with $g(e^{-u})\le cu^{-2}$ for all $u>0$. Hence the logarithm on the right is at most $c\zeta(3)\beta^{-2}$ when $t=e^{-\beta}$. It follows that

$$
\log M_K(F),\ \log M_K(F^{-1})
\le\inf_{\beta>0}\left(\beta K+c\zeta(3)\beta^{-2}\right)
=O(K^{2/3}).
$$

This is a uniform bound with no appeal to saddle points. In particular, an abelian factor can carry charge of order $N^2$ but contributes only $O(N^{4/3})$ to its own logarithmic coefficient mass.

### Equality for a lower set

A finite set $A\subset\Gamma$ is a lower set if $u+v\in A$, $u,v\in\Gamma$ imply $v\in A$. Suppose all its points have grading at most $K$, and put $M_A(H)=\sum_{a\in A}|h_a|$. Convolution and the lower-set condition give

$$
M_A(\mathcal I_{U(N)})\le M_K(F)M_A(\mathcal I_{SU(N)}),\qquad
M_A(\mathcal I_{SU(N)})\le M_K(F^{-1})M_A(\mathcal I_{U(N)}).
$$

For nonempty lower sets the vacuum ensures that the masses are at least one. Thus

$$
\left|\log M_A(\mathcal I_{U(N)})-\log M_A(\mathcal I_{SU(N)})\right|=O(K^{2/3}).
$$

For any sequence of such sets with $K=O(N^2)$ the normalized difference tends to zero. This includes grading truncations and bounded cone lower sets $\Gamma\cap(N^2\alpha-C)$. The same two convolution inequalities, with fixed positive weights instead of a truncation, prove equality of any existing $N^{-2}\log$ limits of the absolute-coefficient grand-canonical norms for $U(N)$ and $SU(N)$.

### Why this does not prove local equality

An interior window is not a lower set. Its convolution receives terms from macroscopic lower charges. A subexponential kernel can transport an exponential coefficient over a macroscopic distance without paying exponential cost.

For an explicit one-variable example, let

$$
S_N(z)=1+2^{N^2}z^{N^2},\qquad F(z)=\frac1{1-z},\qquad U_N(z)=F(z)S_N(z).
$$

The absolute coefficient masses of both $F$ and $F^{-1}=1-z$ are subexponential. Around degree $2N^2$, however, $S_N$ has zero local rate while $U_N$ has rate $\log2$. Their cumulative rates agree. This example is only a logical obstruction to an inference, not a counterexample for the SYM index.

The dressed comparison function is monotone under addition of $C$, directly because feasible dressing vectors can be enlarged. That fact assists an upper-bound argument once global uniform coefficient estimates are available, but alone does not prove a local lower bound or prevent cancellation in the abelian convolution. Exact division by $F$ is therefore required when using finite-rank $U(N)$ data for the specified $SU(N)$ observable.
