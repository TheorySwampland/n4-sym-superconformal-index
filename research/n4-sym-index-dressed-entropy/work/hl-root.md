# Hall–Littlewood trace at a scalar root

This note gives an exact factorization of the Hall–Littlewood trace at a scalar root, a rank interpolation for every Laurent order, and a stronger partition restriction on the fifth-root benchmark slice. The interpolation retains macroscopic residual rank when the Laurent depth is proportional to rank. None of these identities supplies the local four-charge coefficient lower bound.

The finite-rank input is [Huang, Section 2](https://arxiv.org/html/2610.18452v1#S2), in the notation of [hl-bound.md](hl-bound.md). The root factorization input is [Lascoux–Leclerc–Thibon, *Ribbon tableaux, Hall–Littlewood functions and unipotent varieties*, Theorem 3.1–3.2](https://www.mat.univie.ac.at/~slc/wpapers/s34marne.pdf). The trace factorization, rank difference divisibility, and benchmark jet restriction below are deductions from these inputs and the exact index. They await the research unit's usual subsequent review.

## Algebraic trace

Let

$$
f_m=t^m+(1-t^m)g_m,
\qquad
\mathcal T p_m=g_mp_m,
\qquad
\mathcal T P_\lambda=\sum_\mu T_{\mu\lambda}P_\mu,
\qquad a_\lambda=T_{\lambda\lambda}.
$$

Initially the $g_m$ are independent variables of weight $m$. Every statement is coefficientwise in their weighted degree, so each sum over partitions is finite at that degree. Define

$$
D_N(t)=(t;t)_N,
\qquad F_N(t,g)=D_N(t)Z_N[f].
$$

The finite-rank formula is

$$
F_N=\sum_\lambda a_\lambda(t,g)w_N(\ell(\lambda)),
\qquad
w_N(l)=\prod_{j=0}^{l-1}(1-t^{N-j}).
\tag{1}
$$

For $l>N$, the product includes $1-t^0$ and is zero. Thus (1) remains valid with this product for every partition, without a separate length cutoff.

The coefficients $a_\lambda$ are polynomials in $t$ over $\mathbb Q[g_1,g_2,\ldots]$. Indeed, the transition from the Hall–Littlewood $P$ basis to the monomial symmetric basis is unitriangular with polynomial entries. Its inverse in each finite degree block is polynomial as well. The matrix of $\mathcal T$ in the power-sum basis is diagonal and its change to the monomial basis has constant rational entries. Conjugating by the polynomial unitriangular transition proves the assertion. In particular, the individual $a_\lambda$ have no scalar-root poles.

## Root factorization of the diagonal

Fix a primitive $d$th root $\zeta$. Write the part multiplicities of $\lambda$ as

$$
m_j(\lambda)=d q_j+r_j,\qquad 0\le r_j<d.
$$

Let $\bar\lambda=(1^{r_1}2^{r_2}\cdots)$ and $\mu=(1^{q_1}2^{q_2}\cdots)$. This is a decomposition by part multiplicities; $\bar\lambda$ is not the usual rim-hook $d$-core. Put $B_d(\lambda)=\ell(\mu)=\sum_jq_j$, so

$$
\ell(\lambda)=\ell(\bar\lambda)+dB_d(\lambda),
\qquad
|\lambda|=|\bar\lambda|+d|\mu|.
$$

Use the modified functions

$$
Q'_\lambda(X;t)=b_\lambda(t)P_\lambda[X/(1-t);t],
\qquad
b_\lambda(t)=\prod_j(t;t)_{m_j(\lambda)}.
$$

Their Schur transition is unitriangular, so they form a basis after every specialization of $t$. The operator $\mathcal T$ commutes with the plethystic substitution $p_m\mapsto p_m/(1-t^m)$. Rescaling the basis vectors by $b_\lambda$ does not change a diagonal entry. Consequently its $Q'$ diagonal is also $a_\lambda$, first at generic $t$, then at $\zeta$ by polynomial continuation.

The cited root factorization reads

$$
Q'_\lambda(X;\zeta)
=Q'_{\bar\lambda}(X;\zeta)
\prod_{j\ge1}\left[(-1)^{(d-1)j}\psi_d h_j(X)\right]^{q_j},
\tag{2}
$$

where $\psi_dp_m=p_{dm}$. It implies the following exact diagonal factorization:

$$
\boxed{
 a_\lambda(\zeta,g)
 =a_{\bar\lambda}(\zeta,g)\prod_{j\ge1}g_{dj}^{q_j}.}
\tag{3}
$$

Moreover, $a_{\bar\lambda}(\zeta,g)$ depends only on the parameters $g_m$ with $d\nmid m$.

Here is the algebraic argument, including the potentially nontrivial diagonal issue. Let $\mathcal B=\mathbb Q(\zeta)[p_d,p_{2d},\ldots]$. Equation (2) and the basis property imply that the $Q'_{\bar\lambda}(\zeta)$, with multiplicities less than $d$, form a free $\mathcal B$-module basis of the full symmetric-function algebra. The operator $\mathcal T$ preserves $\mathcal B$. In the expansion of $\mathcal TQ'_{\bar\lambda}$ in this module basis, the coefficient of $Q'_{\bar\lambda}$ has degree zero in $\mathcal B$, by homogeneity, and equals $a_{\bar\lambda}$. Terms with another restricted label cannot contribute to the diagonal of $Q'_\lambda$ after multiplication by $\mathcal T(\psi_dh_\mu)$.

On the complete-function algebra,

$$
\mathcal T(\psi_dh_j)=g_{dj}\psi_dh_j
+\text{terms containing at least two complete-function generators}.
$$

This follows from $p_j=jh_j+$ a polynomial in $h_1,\ldots,h_{j-1}$. Thus the diagonal coefficient on $\psi_dh_\mu$ is $\prod_jg_{dj}^{q_j}$; any other term increases the number of complete-function factors. The signs in (2) cancel between the input and output vector. This proves (3). Finally, reducing modulo the ideal $(p_d,p_{2d},\ldots)$ leaves an operator depending only on the nondivisible-mode parameters. Its restricted diagonal is $a_{\bar\lambda}$, proving the last assertion.

For a formal length variable $u$, define

$$
A(u;t,g)=\sum_\lambda u^{\ell(\lambda)}a_\lambda(t,g),
\qquad
A_d^{\rm res}(u;g)=\sum_{\substack{\lambda\\m_j(\lambda)<d}}
 u^{\ell(\lambda)}a_\lambda(\zeta,g).
$$

Summing (3) gives

$$
\boxed{
A(u;\zeta,g)
=A_d^{\rm res}(u;g)
\prod_{j\ge1}(1-u^d g_{dj})^{-1}.}
\tag{4}
$$

The restricted factor contains arbitrary lengths; its residual rank is not bounded by $d$. This is a graded formal identity. It asserts no convergence at a numerical point with $|g_1|>1$.

At fixed weighted degree $D$, its restricted lengths satisfy a useful exact bound. If $L=(d-1)a+b$ with $0\le b<d-1$, the smallest size of a multiplicity-restricted partition of length $L$ is

$$
D_{\min,d}(L)=\frac{(d-1)a(a+1)}2+b(a+1).
\tag{5}
$$

Fill the smallest part sizes with multiplicity $d-1$ to attain this minimum. Thus $L\le\sqrt{2(d-1)D}+O_d(1)$. At $D=O(N^2)$, this still permits a macroscopic length $O(N)$.

## Every root jet from finite rank differences

Set $x=1-t^d$ near $\zeta$, use $t=\zeta(1-x)^{1/d}$, and write $N=dM+r$, $0\le r<d$. For $0\le l\le N$ the order of the scalar weight is

$$
\nu_N(l):=\operatorname{ord}_{x=0}w_N(l)
=M-\left\lfloor\frac{N-l}{d}\right\rfloor
=\left\lceil\frac{l-r}{d}\right\rceil.
\tag{6}
$$

The ceiling is nonnegative in this range. Therefore the coefficient of $x^j$ in $F_N$ receives contributions only from

$$
\ell(\lambda)\le r+dj.
\tag{7}
$$

A fixed Laurent depth sees only a bounded length; a depth proportional to $N$ retains macroscopic length. No estimate on $a_\lambda$ or cancellation among partitions is used here.

There is an exact rank interpolation for these jets. Let

$$
\Delta_d^kF_n
=\sum_{i=0}^k(-1)^{k-i}\binom ki F_{n+di}.
$$

Then, coefficientwise in the independent $g$ variables,

$$
\boxed{(1-t^d)^k\ \text{divides}\ \Delta_d^kF_n(t,g).}
\tag{8}
$$

To prove (8), at every fixed degree write each weight in (1) as a polynomial in $v=t^n$:

$$
w_n(l)=\prod_{j=0}^{l-1}(1-vt^{-j}).
$$

The rank shift $n\mapsto n+d$ sends $v^h$ to $t^{dh}v^h$. Its $k$th finite difference multiplies this monomial by $(t^{dh}-1)^k$, which is divisible by $(1-t^d)^k$. This proves divisibility in the Laurent polynomial ring in $t$; since the actual finite-rank coefficients are polynomials, the divisibility holds in the polynomial ring too.

Newton's finite difference identity consequently gives, for every $q\ge0$,

$$
\boxed{
F_{dM+r}(t,g)
\equiv\sum_{k=0}^{q}\binom Mk\Delta_d^kF_r(t,g)
\pmod{(1-t^d)^{q+1}}.}
\tag{9}
$$

As usual $\binom Mk=0$ for $k>M$. Each root jet of order $j$ is therefore a polynomial in $M$ of degree at most $j$, determined by ranks $r,r+d,\ldots,r+dj$. The same local identity remains true after any rank-independent analytic substitution $g=g(t)$, including the balanced physical fugacity path.

For $M\ge1$, choosing $q=M-1$ captures the entire polar principal part of $Z_N=F_N/D_N$. Equivalently, the following difference is holomorphic at every primitive $d$th root:

$$
\boxed{
Z_{dM+r}(t,g)
-\sum_{i=0}^{M-1}(-1)^{M-1-i}\binom Mi
\frac{Z_{di+r}(t,g)}{\prod_{j=di+r+1}^{dM+r}(1-t^j)}.}
\tag{10}
$$

Indeed its product with $D_N$ is exactly $\Delta_d^MF_r$, divisible by $x^M$, while $D_N/x^M$ is nonzero at $\zeta$. Formula (10) uses residual ranks up to $N-d$, so it contains the complete polar data with a macroscopic remaining rank. The coefficients are signed. It is an identity of principal parts, not a sum of independent positive sectors or a bound on the holomorphic remainder. The simple observation that a leading pole retains only rank $r$ is the $q=0$ case of (9).

## Stronger restriction on the fifth-root benchmark

Let

$$
\zeta=e^{-2\pi i/5},
\qquad z=w=\rho e^{-3\pi i/5},
\qquad p=\rho e^{\pi i/5},
\qquad q=(t/\zeta)p.
\tag{11}
$$

This preserves $pq=tzw$. The gravitational benchmark is $\rho=e^{-\pi/\sqrt{15}}$. It is useful first to keep $\rho$ formal. This slice identifies several transverse fugacities, so its coefficients are not the full four-independent-charge coefficients.

The residual parameters are

$$
g_m=1-\frac{(1-z^m)(1-w^m)}{(1-p^m)(1-q^m)}.
$$

For $m=5k$, put $b_k=p^{5k}=(-1)^k\rho^{5k}$. Since $z^{5k}=w^{5k}=p^{5k}$, there is an exact expression

$$
\boxed{
 g_{5k}(t)
 =\frac{b_k[1-(1-x)^k]}{1-b_k(1-x)^k},
\qquad x=1-t^5.}
\tag{12}
$$

In particular, all resonant parameters vanish at the root, and $g_{5k}/(1-t^{5k})=b_k/[1-b_k(1-x)^k]$ is analytic there. Formula (3) gives

$$
a_\lambda(\zeta,g(\zeta))=0
\quad\text{unless}\quad m_j(\lambda)<5\ \text{for every }j.
\tag{13}
$$

More strongly, the full germ obeys

$$
\boxed{\operatorname{ord}_{x=0}a_\lambda(t,g(t))\ge B_5(\lambda).}
\tag{14}
$$

For this, expand $P_\lambda=\sum_\sigma c_{\lambda\sigma}(t)p_\sigma$. Hall–Littlewood orthogonality, as an algebraic bilinear identity without complex conjugation, gives

$$
a_\lambda
=b_\lambda(t)\sum_\sigma z_\sigma c_{\lambda\sigma}(t)^2
\prod_{i=1}^{\ell(\sigma)}\frac{g_{\sigma_i}(t)}{1-t^{\sigma_i}}.
\tag{15}
$$

Every $c_{\lambda\sigma}$ is polynomial in $t$. The ratios in (15) are analytic at $\zeta$: for divisible modes this is (12), and for the other modes the denominator is nonzero. The factor $b_\lambda$ vanishes to order $\sum_j\lfloor m_j(\lambda)/5\rfloor=B_5(\lambda)$, proving (14). The proof applies more generally at a primitive $d$th root whenever $g_{dm}(t)=O(1-t^d)$ for every $m$.

Combining (6) and (14), the $j$th normalized root jet at $N=5M+r$ receives terms only from

$$
\boxed{
\ell(\lambda)+5B_5(\lambda)\le r+5j,
\quad\text{equivalently}\quad
\ell(\bar\lambda)+10B_5(\lambda)\le r+5j.}
\tag{16}
$$

Thus a group of five equal parts consumes two powers in this root expansion: one from the scalar weight and one from the diagonal trace. The restricted portion still has arbitrary size and can have length proportional to rank. At fixed radial degree $H$, it additionally obeys (5), because $g_m=O(\rho^m)$ forces $|\lambda|\le H$. For $d=5$, (5) reads $D_{\min,5}(4a+b)=2a(a+1)+b(a+1)$.

There is also an exact character formula for the first possibly nonzero coefficient in (14). If $B=B_d(\lambda)$ and all $g_{dm}/(1-t^{dm})$ have finite limits, then

$$
\lim_{t\to\zeta}\frac{a_\lambda(t,g(t))}{(1-t^d)^B}
=\left[\lim_{t\to\zeta}\frac{b_\lambda(t)}{(1-t^d)^B}\right]
\sum_\sigma z_\sigma c_{\lambda\sigma}(\zeta)^2
\prod_i\left[\lim_{t\to\zeta}\frac{g_{\sigma_i}(t)}{1-t^{\sigma_i}}\right].
\tag{17}
$$

The prefactor is explicit. Writing $m_j(\lambda)=dq_j+r_j$,

$$
\lim_{t\to\zeta}\frac{b_\lambda(t)}{(1-t^d)^B}
=\prod_{j\ge1}\left[d^{q_j}q_j!(\zeta;\zeta)_{r_j}\right].
\tag{18}
$$

Each complete block of nondivisible factors contributes $\prod_{s=1}^{d-1}(1-\zeta^s)=d$, while a divisible factor $(1-t^{da})/(1-t^d)$ tends to $a$. No assertion that (17) is nonzero is made; further cancellation can increase the order.

## Exact bridge to the polynomial rank expansion

Let $A_l(t,g)=\sum_{\ell(\lambda)=l}a_\lambda(t,g)$, with $A_0=1$, and recall the polynomial rank expansion of [scalar-cycle.md](scalar-cycle.md):

$$
\Xi(s,t)=\sum_{N\ge0}s^Nt^{\binom N2}Z_N[f],
\qquad
\Xi_0(s,t)=\prod_{j\ge0}(1+st^j),
\qquad
Q(s,t)=\frac{\Xi(s,t)}{\Xi_0(s,t)}
=\sum_{N\ge0}s^NQ_N(t,g).
$$

Summing the Hall–Littlewood rank formula before specializing the root gives the exact identity

$$
\boxed{
Q(s,t)=\sum_{l\ge0} A_l(t,g)
\frac{s^lt^{\binom l2}}{\prod_{j=0}^{l-1}(1+st^j)}.}
\tag{19}
$$

Indeed, writing $N=m+l$ in $Z_N=\sum_{l\le N}A_l/(t;t)_{N-l}$, the sum over $m$ is $s^lt^{\binom l2}\Xi_0(st^l,t)$. The quotient $\Xi_0(st^l,t)/\Xi_0(s,t)$ is the finite reciprocal product in (19). The derivation can be made with $|t|<1$ and then continued coefficientwise; equivalently, Euler's formal rank-series identity gives it over $\mathbb Q(t)$ directly. At a fixed $g$ weight, the right side of (19) is a finite sum of rational functions of $s$.

Define the Gaussian binomial as the polynomial

$$
{n\brack k}_t=\prod_{j=1}^{k}\frac{1-t^{n-k+j}}{1-t^j},
\qquad 0\le k\le n.
$$

The apparent quotients are evaluated by their polynomial continuation at a root. Expanding the reciprocal finite product in (19) yields, for $N\ge1$,

$$
\boxed{
Q_N=\sum_{l=1}^{N}(-1)^{N-l}t^{\binom l2}
{N-1\brack l-1}_t A_l.}
\tag{20}
$$

Its exact triangular inverse is

$$
\boxed{
A_N=\sum_{j=1}^{N}
t^{\binom j2-j(N-1)}{N-1\brack j-1}_t Q_j.}
\tag{21}
$$

For completeness, setting $B_l=t^{\binom l2}A_l$ reduces (20) to a Gaussian-binomial transform. Its inverse is $B_N=\sum_{j=1}^Nt^{\binom{N-j}{2}}{N-1\brack j-1}_tQ_j$. Substitution proves it using

$$
\sum_{k=0}^{n}(-1)^k t^{\binom{n-k}{2}}{n\brack k}_t
=\begin{cases}1,&n=0,\\0,&n>0,\end{cases}
$$

which is the finite $t$-binomial product containing the factor $1-t^0$. Dividing by $t^{\binom N2}$ gives (21).

These transforms have the same cumulative exponential scale at rank squared. If $|t|=1$, the nonnegative coefficients of the Gaussian binomial imply

$$
\left|{n\brack k}_t\right|\le\binom nk.
$$

Consequently, for the absolute value of numerical coefficients, or for any fixed finite transverse coefficient $\ell^1$ seminorm $\|\cdot\|$,

$$
\boxed{
2^{-N}\sum_{l=1}^{N}\|A_l\|
\le\sum_{r=1}^{N}\|Q_r\|
\le2^N\sum_{l=1}^{N}\|A_l\|.}
\tag{22}
$$

For example, the upper bound follows by summing (20) and using $\sum_{r=l}^{N}\binom{r-1}{l-1}=\binom Nl\le2^N$; (21) proves the reverse bound. The selected transverse coefficient set can depend on $N$, because the scalar factors in the transforms do not mix its labels. The same proof works for a coefficient norm that sums over all scalar powers as well: scalar monomial shifts preserve that global norm, and the Gaussian-binomial coefficient norm is $\binom nk$. It does not work for a fixed local scalar-charge window, since the powers of $t$ in the transforms shift that charge. After adding one inside logarithms, the difference of the two cumulative log norms in (22) is at most $N\log2$, hence vanishes after division by $N^2$. This equivalence concerns $A$ and $Q$; it does not transfer a rate to the original $Z_N$.

## Five-channel rank formula

At a primitive fifth root, put

$$
v(s)=\frac{s^5}{1+s^5},
\qquad
W_r(s)=\frac{s^r\zeta^{\binom r2}}{\prod_{j=0}^{r-1}(1+s\zeta^j)},
\qquad 0\le r<5.
$$

The denominator of a complete block of five factors is $1+s^5$, and $\zeta^{\binom{5q+r}{2}}=\zeta^{\binom r2}$. Therefore the length-$5q+r$ weight in (19) is exactly $W_r(s)v(s)^q$. Define the five restricted length series

$$
\mathcal A_r^{\rm res}(v;g)
=\sum_{q\ge0}v^q
\sum_{\substack{\ell(\lambda)=5q+r\\m_j(\lambda)<5\ \forall j}}
a_\lambda(\zeta,g).
$$

Using (3) to sum the repeated-five blocks gives the all-rank identity

$$
\boxed{
Q(s,\zeta,g)
=\left[\prod_{j\ge1}(1-v(s)g_{5j})^{-1}\right]
\sum_{r=0}^{4}W_r(s)\mathcal A_r^{\rm res}(v(s);g).}
\tag{23}
$$

This is an identity of formal $g$ series with rational $s$ coefficients. At any fixed $g$ weight, only finitely many terms contribute. It provides the Hall–Littlewood form of the resonant factor also found by the Gaussian–Fredholm calculation in [fermion-root.md](fermion-root.md). The five restricted series retain all ranks; their labels modulo five do not truncate the underlying symmetric-function spaces.

On the benchmark slice (11), every $g_{5j}(\zeta)$ vanishes, so the product in (23) is identically one. In particular, for a fixed radial coefficient $[\rho^H]$, let

$$
L_H=\max\{L:D_{\min,5}(L)\le H\},
\qquad R_H=\left\lceil\frac{L_H}{5}\right\rceil.
$$

Only restricted lengths $l\le L_H=\sqrt{8H}+O(1)$ contribute. Each corresponding denominator in (19) divides $(1+s^5)^{R_H}$, so

$$
\boxed{(1+s^5)^{R_H}[\rho^H]Q(s,\zeta,g(\rho))
\text{ is a polynomial in }s\text{ of degree at most }5R_H.}
\tag{24}
$$

For $H=0$ the statement is simply $Q=1$. For positive $H$ with a nonzero coefficient, (24) gives an exact finite recurrence along rank increments of five. After removing the alternating sign from $(1+s^5)^{-R_H}$, each fixed nonzero-rank residue sequence is polynomial in the block rank, with degree at most $R_H-1$. At $H=O(N^2)$ this recurrence order is $O(N)$, while its polynomial coefficients still involve the complex restricted traces. This is additional exact rank structure, not a bound on their exponential charge growth.


## Scope

The new exact information is the restricted trace factorization (3)–(4), the complete root-jet rank interpolation (8)–(10), the stronger multiplicity filtration (14)–(16) on the benchmark slice, and the exact bridge (19)–(23) to the polynomial rank expansion. In particular, the full polar principal part can be reconstructed using ranks up to $N-5$, the benchmark kills every divisible residual mode at the root, and cumulative length and polynomial-rank norms have identical $N^2$ exponential scale.

These identities leave the central estimate unresolved. The restricted diagonal in (3) is generally complex, and the benchmark has $|g_1|>1$, outside the positive trace contraction of [hl-bound.md](hl-bound.md). A root jet of fixed order cannot retain a macroscopic partition length. Allowing the depth to grow with $N$ restores that length, but requires estimates on growing derivatives and their signed sum. Formula (10) does not bound its holomorphic remainder in the scalar coefficient range $O(N^2)$, and (11) does not preserve the four separate charge labels. No local entropy bound or saddle contribution is inferred.
