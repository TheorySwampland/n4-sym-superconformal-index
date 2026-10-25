# Meixner source and rank transfer

Date: 2026-10-25. Batch 46, baseline `91b79cd`. The exploration entry was reread in full. This note gives an exact all-mode source expansion of the two-axis rank-generating trace after stable normalization. Each nonconstant source coefficient is centered before any norm or pole grouping. At a positive real Hall–Littlewood reference, the complete source-to-rank coefficient matrix is a contraction: it is a conditional-expectation operator between two explicit probability spaces. The expansion also has an exact finite physical-jet realization.

The contraction is not asserted at complex reference fugacities, and it is not a physical coefficient Wiener bound. Its role is to keep bulk cancellation and the rank projection together while identifying the additional estimate needed after boundary localization. The previously obstructed uniform bounds for complete Fredholm sectors and relative Cauchy blocks are not revisited. No numerical calculation is used, and the new derivation awaits separate review.

## Source and normalized trace

Write the physical letter as

$$
f_k=t^k+(1-t^k)g_k,
\qquad
g_k=u^k+(1-u^k)h_k,
\qquad
y_k=\frac{h_k}{1-h_k}.
\tag{1}
$$

Initially the $h_k$, or equivalently the $y_k$, are independent source variables. Their exact relation to $g_k$ is

$$
g_k=\frac{u^k+y_k}{1+y_k}.
\tag{2}
$$

For the complete physical source, with $pq=tuv$,

$$
h_k=1-\frac{1-v^k}{(1-p^k)(1-q^k)},
\qquad
\boxed{
y_k=\frac{v^k-p^k-q^k+(pq)^k}{1-v^k}.
}
\tag{3}
$$

Thus the centered source variable has one scalar denominator. Every monomial of $y_k$ has physical height at least $2k$.

Let $\mathsf D$ be symmetric-function degree, let $\Psi_gp_k=g_kp_k$, and let $L_\zeta P_\lambda=\zeta^{\ell(\lambda)}P_\lambda$ in the Hall–Littlewood basis with parameter $t$. The exact rank trace from [the mixed-pole calculation](cumulative-mixed-rank-pole-45.md#source-convention) is

$$
\sum_{N\ge0}Z_N[h]\zeta^N
=\frac1{(\zeta;t)_\infty}\operatorname{Tr}(\Psi_gL_\zeta).
\tag{4}
$$

Its stable factor and normalized coefficient are

$$
Z_\infty[h]
=\prod_{k\ge1}\frac1{(1-t^k)(1-g_k)},
\qquad R_N[h]=\frac{Z_N[h]}{Z_\infty[h]}.
\tag{5}
$$

Put $R_{-1}=0$ and $\Delta R_N=R_N-R_{N-1}$. Multiplying (4) by the complete inverse stable factor and by $1-\zeta$ gives

$$
\sum_{N\ge0}\Delta R_N[h]\zeta^N
=Q_t(\zeta)\left(\prod_{k\ge1}(1-g_k)\right)
\operatorname{Tr}(\Psi_gL_\zeta),
\qquad
Q_t(\zeta)=\frac{(t;t)_\infty}{(\zeta t;t)_\infty}.
\tag{6}
$$

This step removes the bulk normalization for the whole source, rather than subtracting scalar contractions separately in each insertion word.

## Exact occupation expansion

For the positive-reference estimates assume $0<t,u<1$. Power sums are orthogonal in the positive Hall–Littlewood pairing

$$
\langle p_\lambda,p_\mu\rangle_t
=\delta_{\lambda\mu}\frac{z_\lambda}
{\prod_i(1-t^{\lambda_i})}.
\tag{7}
$$

An occupation vector $\mathbf n=(n_1,n_2,\ldots)$ labels the power-sum partition with degree $|\mathbf n|=\sum_kn_k k$. Let $e_{\mathbf n}$ be its normalized vector in (7), and define

$$
\ell_{\mathbf n}(\zeta;t)
=\langle e_{\mathbf n},L_\zeta e_{\mathbf n}\rangle_t.
\tag{8}
$$

This is a diagonal matrix entry, so rescaling the power-sum basis does not change it. The trace in (6) is therefore a sum over independent mode occupations.

Under the reference probability

$$
\pi_u(\mathbf n)
=\prod_{k\ge1}(1-u^k)u^{kn_k},
\tag{9}
$$

only finitely many modes are occupied almost surely. The normalized geometric-density ratio in one mode, with $a=u^k$, is exactly

$$
K_y(n;a)
=\frac{(1-g)g^n}{(1-a)a^n}
=\frac{(1+y/a)^n}{(1+y)^{n+1}},
\qquad g=\frac{a+y}{1+y}.
\tag{10}
$$

Hence (6) becomes the exact all-mode identity

$$
\boxed{
\sum_{N\ge0}\Delta R_N[\mathbf y]\zeta^N
=Q_t(\zeta)\,
\mathbb E_u\left[
\ell_{\mathbf n}(\zeta;t)
\prod_{k\ge1}K_{y_k}(n_k;u^k)
\right].
}
\tag{11}
$$

The source expansion of this identity is formal. It does not require convergence of its infinite source sum at the eventual physical substitution.

## Meixner coefficient and bulk cancellation

Define $M_j(n;a)=[y^j]K_y(n;a)$. Its finite normal-ordered expression is

$$
\boxed{
M_j(n;a)
=\sum_{r=0}^j(-1)^{j-r}\binom jr
\left(\frac{1-a}{a}\right)^r\binom nr.
}
\tag{12}
$$

In the $k$th Fock mode, $\binom{n_k}{r}$ is the eigenvalue of $p_k^r\partial_{p_k}^r/r!$. Thus (12) is a finite linear combination of the exact source insertion words used in the thermal Ward calculation. Its constant term and its lower insertion words must remain included when taking the boundary reduction.

For $n$ geometrically distributed with parameter $a$, direct summation gives

$$
\mathbb E_a[K_y(n;a)K_z(n;a)]
=\frac1{1-yz/a}.
\tag{13}
$$

Comparing coefficients proves the Meixner orthogonality relation

$$
\mathbb E_a[M_jM_l]=\delta_{jl}a^{-j}.
\tag{14}
$$

For a finite multiindex $\alpha$, write

$$
D_\alpha=\sum_{k\ge1}k\alpha_k,
\qquad M_\alpha(\mathbf n)=\prod_kM_{\alpha_k}(n_k;u^k).
\tag{15}
$$

Then

$$
\mathbb E_u[M_\alpha M_\beta]
=\delta_{\alpha\beta}u^{-D_\alpha},
\qquad
\mathbb E_u[M_\alpha]=0\quad(\alpha\ne0).
\tag{16}
$$

Every nonempty source coefficient is consequently centered before pole grouping. In particular, since $L_1=I$, its complete rank increment sums to zero. This is the exact bulk cancellation, including all modes and all products of source insertions.

## Positive rank kernel

Let $\varphi_\lambda$ be the normalized Hall–Littlewood basis in (7). At positive $t$,

$$
\ell_{\mathbf n}(\zeta;t)
=\sum_{|\lambda|=|\mathbf n|}
w_{\mathbf n,\lambda}(t)\zeta^{\ell(\lambda)},
\qquad
w_{\mathbf n,\lambda}
=|\langle e_{\mathbf n},\varphi_\lambda\rangle_t|^2,
\qquad \sum_\lambda w_{\mathbf n,\lambda}=1.
\tag{17}
$$

Also

$$
Q_t(\zeta)=\sum_{r\ge0}q_t(r)\zeta^r,
\qquad
q_t(r)=\frac{(t;t)_\infty t^r}{(t;t)_r},
\qquad \sum_{r\ge0}q_t(r)=1.
\tag{18}
$$

Thus $Q_t\ell_{\mathbf n}$ is a probability generating function. Its rank kernel is explicitly

$$
\beta_{\mathbf n,N}
=\sum_\lambda w_{\mathbf n,\lambda}
q_t(N-\ell(\lambda)),
\qquad q_t(r)=0\quad(r<0).
\tag{19}
$$

The marginal rank distribution under (9) is

$$
q_N^0=\mathbb E_u[\beta_{\mathbf n,N}]
=[\zeta^N]Q_t(\zeta)Q_u(\zeta).
\tag{20}
$$

Indeed, trace invariance gives
$\operatorname{Tr}(u^{\mathsf D}L_\zeta)=(\zeta u;u)_\infty^{-1}$. The cumulative marginal is the normalized two-axis index:

$$
\sum_{j=0}^Nq_j^0=R_N[0].
\tag{21}
$$

Equations (11) and (19) now give every source coefficient of the entire rank current:

$$
a_{N,\alpha}:=[\mathbf y^\alpha]\Delta R_N
=\mathbb E_u[M_\alpha(\mathbf n)\beta_{\mathbf n,N}].
\tag{22}
$$

For $\alpha\ne0$, $\sum_Na_{N,\alpha}=0$ follows directly from (16) and $\sum_N\beta_{\mathbf n,N}=1$.

## Whole-jet contraction and rank window

The functions $u^{D_\alpha/2}M_\alpha$ form an orthonormal family in $L^2(\pi_u)$. Conditional expectation from the joint law $\pi_u(\mathbf n)\beta_{\mathbf n,N}$ to its rank marginal is a contraction. Therefore the complete coefficient matrix

$$
\boxed{
C_{N,\alpha}
=\frac{u^{D_\alpha/2}a_{N,\alpha}}{\sqrt{q_N^0}}
}
\tag{23}
$$

has operator norm at most one from the source $\ell^2$ space to the rank $\ell^2$ space. No absolute value has been taken inside the centered polynomial (12).

For any finite set $\mathcal J$ of source multiindices, let $\Delta R_N^{\mathcal J}$ be the corresponding exact source polynomial. The contraction yields

$$
\boxed{
\sum_{N\ge0}\frac{|\Delta R_N^{\mathcal J}|^2}{q_N^0}
\le\sum_{\alpha\in\mathcal J}
|\mathbf y^\alpha|^2u^{-D_\alpha}.
}
\tag{24}
$$

This statement permits complex values of the independent source variables while keeping $t,u$ positive real.

There is also a coefficient bound that retains the rank window before applying Bessel's inequality. For a rank set $A$, put
$b_A(\mathbf n)=\sum_{N\in A}\beta_{\mathbf n,N}$ and
$p_A=\sum_{N\in A}q_N^0$. Since $0\le b_A\le1$, its variance is at most $p_A(1-p_A)$. Hence

$$
\boxed{
\sum_{\alpha\ne0}u^{D_\alpha}
\left|\sum_{N\in A}a_{N,\alpha}\right|^2
\le p_A(1-p_A).
}
\tag{25}
$$

For $A=\{0,\ldots,N\}$ this bounds all nonconstant source coefficients of $R_N$ simultaneously by
$R_N[0](1-R_N[0])$. Equivalently, one may use the upper rank tail because the complete increment of every nonempty coefficient sums to zero.

For example, at $t=u=r$, (18) gives $q_r(j)\le r^j$, so the reference tail obeys

$$
1-R_N[0]
\le\sum_{j>N}(j+1)r^j
=r^{N+1}\left[\frac{N+2}{1-r}
+\frac r{(1-r)^2}\right].
\tag{26}
$$

This rank dependence belongs to the complete positive-reference contraction; it was not assigned separately to marked source contacts.

## Exact finite physical jet

Let $T_H$ denote physical-height truncation, and set $J=\lfloor H/2\rfloor$. Since (3) has onset $2k$, the actual substitution in the normalized rank coefficient is exactly

$$
\boxed{
T_HR_N[h_{\rm phys}]
=T_H\sum_{D_\alpha\le J}
\mathbf y_{\rm phys}^\alpha[\mathbf y^\alpha]R_N.
}
\tag{27}
$$

The coefficient functions $[\mathbf y^\alpha]R_N$ have no negative powers of $t$ or $u$. One way to see this without a thermal rearrangement is to use the original finite-rank integral with (1), substitute $h_k=y_k/(1+y_k)$, and multiply its inverse stable factor. Every resulting factor is a formal series in nonnegative powers of $t,u,\mathbf y$.

The occupation trace itself can also be made finite for this jet. In a term of (12), the most negative power of $u$ is $u^{-D_\alpha}$, while the thermal weight contributes $u^{|\mathbf n|}$. The falling factorial vanishes unless the necessary occupations are present. Thus after multiplication by $\mathbf y_{\rm phys}^\alpha$, its minimum physical height is at least $2|\mathbf n|$. All other factors have nonnegative physical height. Consequently only

$$
\boxed{D_\alpha\le J,\qquad |\mathbf n|\le J}
\tag{28}
$$

are required to compute (27), with the associated Hall–Littlewood matrices restricted to degrees at most $J$. The source, occupation sum, and degree blocks are therefore all finite before any collective pole grouping. This does not require convergence of the source series beyond the finite jet.

## Finite vertex product at complex phase

There is a separate coefficient-norm estimate that does hold at arbitrary reference phases. It applies to a whole finite product of the local $t$-boson vertices used in the boundary Ward reduction. Let the local occupation basis be orthonormal and set

$$
c|m\rangle=(1-t^m)|m-1\rangle,
\qquad c^\dagger|m\rangle=|m+1\rangle.
\tag{29}
$$

For a bulk bond define

$$
V_j(z)=\sum_{r\ge0}
\frac{z^r(c_{j+1}^\dagger)^rc_j^r}{(t;t)_r}.
\tag{30}
$$

The boundary convention $c_0=1$ gives the same estimate below. For an operator series use the coefficient Wiener norm
$\|F\|_{Q,\mathrm{op}}=\sum_{a\ge0}Q^a\|[t^a]F\|_{\mathrm{op}}$, with $0<Q<1$, and put $\mathcal P(Q)=(Q;Q)_\infty^{-1}$.

The degree-$r$ coefficient of (30) is a partial shift with weight

$$
\frac{(t;t)_m}{(t;t)_{m-r}(t;t)_r}
=\begin{bmatrix}m\\r\end{bmatrix}_t
\quad(m\ge r),
\tag{31}
$$

and is zero for $m<r$. Every Gaussian-binomial coefficient is bounded coefficientwise by $\mathcal P(t)$: it counts partitions inside a rectangle. Since the same majorant holds for all occupations, it bounds the operator coefficient norm without a dimension factor. At the boundary, the weight is $1/(t;t)_r$, which has the same majorant. Therefore

$$
\boxed{\|[z^r]V_j\|_{Q,\mathrm{op}}\le\mathcal P(Q)}
\tag{32}
$$

uniformly in $j,r$, and in the occupation cutoff.

At a fixed bond the powers in (30) are powers of one operator. The formal $q$-binomial inverse consequently gives

$$
V_j(z)^{-1}
=\sum_{r\ge0}
\frac{(-z)^rt^{r(r-1)/2}(c_{j+1}^\dagger)^rc_j^r}{(t;t)_r},
\qquad
\boxed{\|[z^r]V_j^{-1}\|_{Q,\mathrm{op}}
\le Q^{r(r-1)/2}\mathcal P(Q).}
\tag{33}
$$

Thus an arbitrary ordered product $W(z)$ of $B\ge1$ forward or inverse vertices, including repeated or adjacent bonds, satisfies

$$
\boxed{
\begin{aligned}
\|[z^d]W\|_{Q,\mathrm{op}}
&\le\mathcal P(Q)^B\binom{d+B-1}{d},\\
\sum_{d=0}^D\|[z^d]W\|_{Q,\mathrm{op}}
&\le\mathcal P(Q)^B\binom{D+B}{D}.
\end{aligned}
}
\tag{34}
$$

No commutation between distinct bonds is needed: expand the complete product and use submultiplicativity. The binomial factor counts the distributions of the total auxiliary degree among the $B$ factors. For $Q=e^{-2\tau}$, the logarithmic cost of the full jet in (34) is at most

$$
\frac{\pi^2B}{12\tau}
+B\left[1+\log\left(1+\frac DB\right)\right].
\tag{35}
$$

In particular, bounding each annihilation factor by two, which would produce an unnecessary $2^d$ loss, is avoided by keeping its complete Gaussian-binomial coefficient. Equations (34)–(35) control entire finite vertex products through a degree cutoff, including all reference phases. They do not bound an arbitrary sum of such products whose factor count or coefficient norm has not been controlled. A source-to-boundary representation with a suitable bound on that count is still needed for the original physical source jet.

## Inverse Gaussian and every outer shell

The inverse-vertex Gaussian in (33) has a direct filtration consequence. This provides a sufficient form for the missing source identity; it does not establish that the complete Meixner source has that form.

At one occupation site, initially with geometric parameter $|a|<1$, put

$$
C_r(a)
=\mathbb E_a[(c^\dagger)^rc^r]
=\frac{(t;t)_r a^r}{\prod_{d=1}^r(1-at^d)}.
\tag{36}
$$

The formula follows by summing the diagonal value $(t;t)_m/(t;t)_{m-r}$ for $m\ge r$. It is a rational identity and hence specifies its continuation to an outer rank annulus.

Centering this local observable alone does not eliminate the quadratic deficit. With $a=\zeta u^j$, the centered expression is $C_r(\zeta u^j)-C_r(u^j)$. After all $r$ poles in (36) are crossed, the constant term at $\zeta=\infty$ of its first summand is

$$
(-1)^r(t;t)_r\,t^{-r(r+1)/2}.
\tag{37}
$$

The second summand has nonnegative powers of $t,u$ and cannot cancel this negative valuation. Thus centering a general local term is insufficient to infer a linear physical-height deficit.

In contrast, define the Gaussian-weighted normal block

$$
B_r(a)
=\frac{t^{r(r-1)/2}}{(t;t)_r}C_r(a)
=\frac{t^{r(r-1)/2}a^r}{\prod_{d=1}^r(1-at^d)}.
\tag{38}
$$

Its all-crossed constant is only $(-1)^rt^{-r}$. The corresponding entire diagonal generating function has the exact finite-occupation form

$$
\sum_{r\ge0}\frac{(-z)^rt^{r(r-1)/2}}{(t;t)_r}
(c^\dagger)^rc^r\,|m\rangle
=(z;t)_m|m\rangle.
\tag{39}
$$

This is the finite $q$-binomial identity. Accordingly, the all-crossed constant of its thermal trace, expanded in $z$, is $\sum_{r\ge0}(z/t)^r=(1-z/t)^{-1}$: the source degree loses one scalar degree per insertion. Equation (39) is a normal block with the inverse Gaussian, not an assertion that arbitrary products of diagonal normal blocks invert as ordinary operators.

The same linear loss holds at every intermediate shell. Give $t$ and $u$ scalar degree one, so physical height is twice this degree. Let a base outer-rank series have coefficient onset

$$
\operatorname{ord}_\rho[\zeta^n]F^{[K]}(\zeta)
\ge (K+1)n+b_K
\tag{40}
$$

for its integer rank coefficients. Assume the products below are defined in that annulus, as in a finite-source remaining-contour expansion; the onset bound alone is not a definition of such a product. Equation (40) is the linear-in-rank bound supplied by the remaining-contour occupation count. Fix a site $j\ge1$. At shell $K$, invert exactly those denominators of $B_r(\zeta u^j)$ whose pole level $j+d$ is at most $K$. Their number is

$$
s=\min\{r,\max(0,K-j)\}.
\tag{41}
$$

Its prefactor after these flips is

$$
(-1)^s\zeta^{r-s}u^{j(r-s)}
t^{r(r-1)/2-s(s+1)/2}.
\tag{42}
$$

Each remaining inverse low factor has degree at least $-K$ and rank power $-1$; each forward high factor has degree at least $K+1$ and rank power $+1$. Relative to the slope $K+1$ in (40), their occupations cannot lower the bound. Only (42) can do so. Its scalar-degree deficit is exactly

$$
\Delta_{K,j,r}
=(K+1-j)(r-s)
+\frac{s(s+1)}2-\frac{r(r-1)}2.
\tag{43}
$$

If $j>K$, this is nonpositive. If $j\le K$ and $r\le K-j$, it equals $r$. In the remaining case, $s=K-j$ and
$\Delta_{K,j,r}=r-(r-s)(r-s-1)/2\le r$. Therefore

$$
\boxed{
\operatorname{ord}_\rho[\zeta^N]
\left(F^{[K]}(\zeta)\prod_jB_{r_j}(\zeta u^j)\right)
\ge (K+1)N+b_K-\sum_jr_j,
}
\tag{44}
$$

with every factor expanded in its prescribed outer annulus. The finite product may include repeated sites. The bound is uniform in $K$; neither a $K\sum r_j$ loss nor a $\sum r_j^2$ loss remains. Multiplying by a coefficient with nonnegative scalar degree cannot weaken it.

For comparison, deleting the inverse Gaussian from (38) adds $r(r-1)/2$ to (43). The resulting loss can be quadratic when all its poles have crossed, and of order $Kr$ in intermediate ranges. Thus the Gaussian has exactly the strength required by the outer-shell count, rather than merely improving a coefficient norm.

The precise missing identity is now explicit. After taking the complete centered source coefficient and its rank current, one would need a finite representation by blocks of the form (38), or an equivalent whole-vertex representation, such that:

* All rank dependence occurs through the paired occupation parameters $\zeta u^j$; any additional rank power is accompanied by the physical monomial required by the slope in (40).
* The normal factorial of order $r$ carries the inverse Gaussian $t^{r(r-1)/2}$ after the complete coefficient is assembled, or the sum has a demonstrably equivalent valuation cancellation.
* The total normal order $\sum_jr_j$ is bounded by a constant times source weight, and the coefficient norm and vertex-product count of this representation are controlled before taking absolute values.

Under these hypotheses, (44) gives a linear source-weight deficit, and (34) can be used for the product norm. Formula (12) by itself gives none of these three properties after Ward reduction. In particular, neither centering nor a bound on the number of local sites supplies the Gaussian cancellation. No identity enforcing it for the general physical Meixner source has been derived here.

## Exact Gaussian displacement

There is an alternative exact realization of the centered source which retains the full paired conjugation. For one canonical oscillator, write $[b,b^\dagger]=1$ and $\rho_a=(1-a)a^{b^\dagger b}$, $0<a<1$. Let

$$
D(A,B)=e^{Ab^\dagger}e^{Bb},
\qquad
\mathbb E[A^mB^n]=\delta_{mn}m!\kappa^m,
\qquad \kappa=-\frac y{1-a}.
\tag{45}
$$

This Gaussian expectation is formal; no positive measure with negative covariance is assumed. Conjugation gives $D^{-1}bD=b+A$ and $D^{-1}b^\dagger D=b^\dagger-B$. Hence its normal-ordered characteristic is

$$
\begin{aligned}
\mathbb E\operatorname{Tr}
\left(\rho_aD^{-1}e^{\xi b^\dagger}e^{\eta b}D\right)
&=\exp\left[\left(\frac a{1-a}-\kappa\right)\xi\eta\right]\\
&=\exp\left[\frac{a+y}{1-a}\xi\eta\right].
\end{aligned}
\tag{46}
$$

This is precisely the characteristic of $\rho_g$, $g=(a+y)/(1+y)$. Equivalently, the number generating function is $(1-g)/(1-gz)$, so the diagonal density coefficients agree. Thus

$$
\boxed{\mathbb E[D\rho_aD^{-1}]=\rho_g.}
\tag{47}
$$

Independent modes give the full normalized source in (11) as
$\mathbb E\operatorname{Tr}(\rho_uD^{-1}L_\zeta D)$. In Hall–Littlewood coordinates take
$b_k^\dagger=\sqrt{(1-t^k)/k}\,p_k$ and
$b_k=\sqrt{k/(1-t^k)}\,\partial_{p_k}$. If elementary-vertex alphabets are defined by

$$
X_k=(-1)^{k-1}A_k\sqrt{k(1-t^k)},
\qquad
Y_k=(-1)^{k-1}B_k\sqrt{k(1-t^k)},
\tag{48}
$$

their exact covariance is

$$
\boxed{
\mathbb E[X_kY_l]
=-\delta_{kl}\frac{k(1-t^k)y_k}{1-u^k}.
}
\tag{49}
$$

Formula (47) is an exact paired-vertex source identity. Keeping only the separate boundary ratios of its two legs would discard noncommutative conjugation terms.

## Balanced local core and its norm

The distinction is visible in a local block. Put
$V(z)=\sum_{n\ge0}z^n(c^\dagger)^n/(t;t)_n$,
$V^*(w)=\sum_{n\ge0}w^nc^n/(t;t)_n$, and retain their ordered conjugation

$$
\mathcal C_\zeta(z,w)
=V(z)^{-1}V^*(w)^{-1}V^*(\zeta^{-1}w)V(\zeta z).
\tag{50}
$$

Its exact diagonal thermal coefficient is

$$
\boxed{
[z^rw^r]\mathbb E_a[\mathcal C_\zeta]
=\frac{(\zeta;t)_r(a/\zeta;t)_r}
{(t;t)_r(at;t)_r}.
}
\tag{51}
$$

For a direct derivation, the creation split with $l$ powers from $V(z)^{-1}$ has thermal trace
$\mathbb E_a[(c^\dagger)^lc^r(c^\dagger)^{r-l}]=a^l(t;t)_r/(at;t)_r$. Summing its inverse-vertex Gaussian coefficients is the finite $q$-binomial identity. The remaining annihilation ratio supplies $(\zeta;t)_r$. This ordered calculation retains more cancellation than multiplying the separate two-leg coefficient polynomials.

At site $j$, set $a=\zeta u^j$ and denote (51) by

$$
F_{r,j}(\zeta)
=\frac{(\zeta;t)_r(u^j;t)_r}
{(t;t)_r(\zeta u^jt;t)_r}.
\tag{52}
$$

For $|t|=|u|=Q=e^{-2\tau}$, take the coefficient Wiener norm in $t,u$ and assign weight one to the auxiliary $\zeta$ powers in the unflipped expansion. Uniformly in $r\ge0$ and $j\ge1$,

$$
\boxed{\|F_{r,j}\|\le2\exp\left(\frac{\pi^2}{4\tau}\right).}
\tag{53}
$$

Indeed, the first numerator contributes at most
$2\prod_{d\ge1}(1+Q^d)$, the second at most
$\prod_{d\ge1}(1+Q^d)$, and each reciprocal denominator at most $\mathcal P(Q)$. Use
$\sum_{d\ge1}\log(1+e^{-2\tau d})\le\pi^2/(24\tau)$ and
$\log\mathcal P(Q)\le\pi^2/(12\tau)$. This is a complete local coefficient norm, with no growth in $r$.

The numerator coefficient of $\zeta^e$ in $(\zeta;t)_r$ carries $t^{e(e-1)/2}$. With $s$ as in (41), its outer-shell deficit is
$(K+1)e-(K+1-j)s+s(s+1)/2-e(e-1)/2$.
When $K\ge j$, subtracting $(j+1)e$ gives $-(e-s)(e-s-1)/2\le0$; when $K<j$, the bound is immediate with $s=0$. Thus the loss is at most $(j+1)r$ for (52). This local improvement is not yet an estimate for an arbitrary product after the full Gaussian contraction.

## Shell projection is not a site cutoff

Projecting rank poles at levels at most $K$ does not, by itself, eliminate multiplicity sites larger than $K$. Analytic factors from those sites still multiply the lower residues. This remains true for centered balanced cores.

For example, the exact $r=1$ family in (52) is

$$
F_{1,j}(\zeta)
=\frac{(1-\zeta)(1-u^j)}
{(1-t)(1-\zeta u^jt)}.
\tag{54}
$$

Take $K\ge2$ and $J>K$. The product $F_{1,1}F_{1,J}$ has a low pole at $\zeta=(tu)^{-1}$, while the second factor's own pole has level $J+1>K$. Nevertheless the low residue is multiplied by

$$
\boxed{
F_{1,J}((tu)^{-1})
=\frac{(1-(tu)^{-1})(1-u^J)}
{(1-t)(1-u^{J-1})},
}
\tag{55}
$$

which depends on the high site $J$. Both factors vanish at $\zeta=1$, so their bulk centering does not remove this analytic contribution. This example concerns the proposed projection principle; it does not assert that this product is an uncanceled coefficient of the full physical source.

Consequently a bounded-part Hall–Littlewood space, or its Whittaker length-dual space, cannot be substituted merely because the retained rank poles have bounded level. One first needs an exact conditional trace over the higher multiplicity sites, producing an analytic effective operator on the lower sites, together with a norm and valuation bound for that operator. The finite-alphabet boundary cocycle also retains this issue: for $\Theta(A)=L_\zeta A L_\zeta^{-1}A^{-1}$,
$\Theta(AB)=\Theta(A)A\Theta(B)A^{-1}$, so the single-letter boundary ratios do not multiply without conjugated factors. Equations (47), (51), and (53) provide exact ingredients for that conditional-transfer problem; they do not yet solve its multiple-pair form.

## Remaining norm step

At real $0<t,u<1$, the exact centered source and the rank projection form the positive transfer (19), and its contraction is (23)–(25). The formal identities (11), (12), and (27) continue to the coefficient algebra, but their probability interpretation does not continue to arbitrary physical phases of $t$ or $u$. At complex $t$, the bilinear Hall–Littlewood spectral weights in (17) need not be nonnegative, so the conditional-expectation proof cannot be used as a physical Wiener estimate.

The finite expansion (12) is compatible with the separate thermal Ward localization: it consists of the same normal-ordered current words, with all scalar contractions already combined into a centered polynomial. The exact Gaussian conjugation (47) supplies another way to retain the entire source before the boundary reduction. Equations (38)–(44) identify a sufficient Gaussian cancellation for a linear height deficit, and (51) realizes a related cancellation in an actual ordered local core. The remaining problem is the controlled multiple-pair conditional transfer, including the analytic higher-site contribution diagnosed by (55). No complex-phase norm for the complete physical jet or entropy improvement is established here.
