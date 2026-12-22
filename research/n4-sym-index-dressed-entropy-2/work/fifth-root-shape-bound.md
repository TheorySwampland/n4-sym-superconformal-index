# Complete shape suppression at the dressed benchmark

Date: 2026-10-28. Status: new analytic coefficient and localized-norm upper bound, awaiting independent review. The benchmark entropy remains unresolved.

The complete Hall–Littlewood trace of symmetric degree at most $73N^2/100$ contributes original coefficient upper rate strictly below $6.06$ at $\alpha_*=(5,3,3,0)$. Its full four-charge Gaussian norm has upper rate below $6.08$ for every fixed strength $\kappa\ge2$. Both numbers are strictly below the fixed gravitational value $\pi\sqrt{15}/2$.

This controls a fixed positive fraction of quadratic symmetric degree, including macroscopic partition length, with every physical source mode and the SU factor retained. It is not a small-degree or isolated-pole statement. The complementary complete shape sum is left explicit.

## Source and exact shape sum

The [unit entry](../ENTRY.md), [authoritative problem](../input/81-n4-sym-index-dressed-entropy.md), and [current report](../output/report.md) were read in full. The Markdown style skill is applied. The exact source and full trace conventions are those of [fifth-root-trace.md](fifth-root-trace.md):

\[
q=xuv/p,\qquad f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{1}
\]

The original SU index has the exact complete shape expansion

\[
I_N=\sum_{\ell(\lambda)\le N}\mathcal J_{N,\lambda},
\qquad
\mathcal J_{N,\lambda}
=\frac{1-x}{(x;x)_{N-\ell(\lambda)}}e^{-G}a_\lambda,
\tag{2}
\]

where $a_\lambda=[P_\lambda]\mathcal T_hP_\lambda$ and $\mathcal T_hp_m=h_mp_m$. All modes are present. At fixed original transverse grading $H=b+c+d$, only $|\lambda|\le H$ occurs, so (2) is coefficientwise finite.

The Hall–Littlewood norm and trace formula underlying (2) are the standard identities stated in [Huang, Section 2.2–2.3](https://arxiv.org/html/2610.18452v1#S2.SS2), already imported in the pinned [joint rank and insertion reduction](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/work/joint-rank-source-reduction.md). They are used with the recorded evidence status of those inputs.

For an integer $K\ge0$, define

\[
F_{N,K}=\sum_{\substack{\ell(\lambda)\le N\\|\lambda|\le K}}
\mathcal J_{N,\lambda},
\qquad R_{N,K}=I_N-F_{N,K}.
\tag{3}
\]

The degree $|\lambda|$ is an auxiliary symmetric-function degree. It is neither the number of source insertions nor one of the four original charges. Equation (3) keeps the entire physical source associated with each selected shape.

## Green-polynomial identity

Put $D=|\lambda|$ and

\[
b_\lambda(x)=\prod_{j\ge1}(x;x)_{m_j(\lambda)},
\qquad
Q'_\lambda=b_\lambda(x)P_\lambda\left[\frac{p_m}{1-x^m};x\right].
\]

Define the Green polynomials $X_\nu^\lambda(x)$ by

\[
Q'_\lambda
=\sum_{\nu\vdash D}X_\nu^\lambda(x)\frac{p_\nu}{z_\nu}
=\sum_{\mu\vdash D}K_{\mu\lambda}(x)s_\mu,
\qquad
X_\nu^\lambda(x)=\sum_\mu K_{\mu\lambda}(x)\chi^\mu(\nu).
\tag{4}
\]

Here $K_{\mu\lambda}$ is the Kostka–Foulkes polynomial. Its nonnegative integer coefficients are supplied by the Lascoux–Schützenberger charge formula, proved in [Nelsen–Ram, Theorem 4.12](https://arxiv.org/pdf/math/0401298#page=32). The Schur expansion in (4) also follows directly by taking the Hall dual of $s_\mu=\sum_\lambda K_{\mu\lambda}P_\lambda$.

The bilinear Hall–Littlewood norm gives

\[
\boxed{
a_\lambda
=\frac1{b_\lambda(x)}
\sum_{\nu\vdash D}
\frac{X_\nu^\lambda(x)^2}{z_\nu}\,g_\nu,
\qquad g_\nu=\prod_mg_m^{\nu_m}.}
\tag{5}
\]

For completeness, if $P_\lambda=\sum_\nu d_{\lambda\nu}p_\nu$, then

\[
X_\nu^\lambda
=\frac{b_\lambda z_\nu d_{\lambda\nu}}
{\prod_m(1-x^m)^{\nu_m}}.
\]

Substituting this into

\[
a_\lambda=b_\lambda
\sum_\nu z_\nu d_{\lambda\nu}^{\,2}
\prod_m\left(\frac{h_m}{1-x^m}\right)^{\nu_m}
\]

proves (5). The square is algebraic and has no complex conjugation. The identity has assembled the factors $1-x^m$ into the original regular source $g_m$ before an upper estimate is taken.

## Two character controls

For a scalar polynomial $A(x)$ write $\|A\|_1=\sum_r|[x^r]A|$. One useful pointwise control is

\[
\boxed{
\|X_\nu^\lambda\|_1\le M_\lambda,
\qquad M_\lambda=\frac{D!}{\prod_i\lambda_i!}.}
\tag{6}
\]

Indeed, $|\chi^\mu(\nu)|\le\dim\mu$ and positivity of $K$ imply

\[
\|X_\nu^\lambda\|_1
\le\sum_\mu K_{\mu\lambda}(1)\dim\mu=M_\lambda.
\]

The last equality is the dimension of the Young permutation module with Frobenius characteristic $h_\lambda$.

A stronger estimate after the complete cycle-type sum is

\[
\boxed{
\sum_{\nu\vdash D}\frac{\|X_\nu^\lambda(x)^2\|_1}{z_\nu}
\le L_\lambda T_\lambda,
\qquad
L_\lambda=n(\lambda)+1,
\quad T_\lambda=\sum_\mu K_{\mu\lambda}(1)^2,}
\tag{7}
\]

where $n(\lambda)=\sum_i(i-1)\lambda_i$. In particular $L_\lambda\le1+ND$ when $\ell(\lambda)\le N$.

To prove (7), write

\[
K_{\mu\lambda}(x)=\sum_{r=0}^{n(\lambda)}k_{\mu r}x^r,
\qquad
X_\nu^\lambda(x)=\sum_r A_r(\nu)x^r,
\qquad
A_r(\nu)=\sum_\mu k_{\mu r}\chi^\mu(\nu).
\]

By symmetric-group character orthogonality,

\[
\sum_{\nu\vdash D}\frac{|A_r(\nu)|^2}{z_\nu}
=\sum_\mu k_{\mu r}^2.
\]

Minkowski's inequality, followed by Cauchy–Schwarz over $r$, gives

\[
\begin{aligned}
\sum_\nu\frac{\|X_\nu^\lambda\|_1^2}{z_\nu}
&\le\left(\sum_r\sqrt{\sum_\mu k_{\mu r}^2}\right)^2\\
&\le L_\lambda\sum_{\mu,r}k_{\mu r}^2
\le L_\lambda\sum_\mu\left(\sum_rk_{\mu r}\right)^2.
\end{aligned}
\tag{8}
\]

The last step uses $k_{\mu r}\ge0$. Since $\|X^2\|_1\le\|X\|_1^2$, this proves (7). Character orthogonality is applied before the absolute upper bound on the complete cycle-type sum. Replacing every character separately by its dimension would lose this improvement.

The integer $T_\lambda$ is the number of double cosets of the Young subgroup $S_{\lambda_1}\times\cdots\times S_{\lambda_\ell}$ in $S_D$. A double coset is determined by the intersection cardinalities of its ordered blocks, hence by a nonnegative integer $\ell\times\ell$ matrix with row and column sums $\lambda$. Padding with zero rows and columns gives the elementary bound

\[
\boxed{
T_\lambda\le\binom{D+N^2-1}{N^2-1}.}
\tag{9}
\]

This bound allows arbitrary macroscopic partition length and arbitrary row multiplicities.

## Exact physical source norm

For a formal original-charge series $A$, use the weighted coefficient norm

\[
\|A\|_{\rho,t}
=\sum_{a,b,c,d}|[x^au^bv^cp^d]A|\,\rho^a t^{b+c+d},
\qquad0<\rho,t<1.
\tag{10}
\]

All factors in (5) are expanded in the original physical chamber. Their scalar exponents are nonnegative, and the transverse grading is positive. Thus the norm is submultiplicative on the series used here.

There is a useful cancellation in the original regular letter. Before expanding the scalar variable, write

\[
h=\frac{u+v-uv-q}{(1-p)(1-q)}-\frac p{1-p}.
\tag{11}
\]

The sectors with $b-c=1$ and $b-c=-1$ contribute total scalar coefficient norm $4t/(1-t)^2$ to $g=(1-x)h$. In the balanced sector $b=c=B\ge1$, the coefficient of $p^d$ in $h$ is

\[
\begin{cases}
-x^B,&d=-B,\\
-x^{B-1}-x^B,&d\ge-B+1.
\end{cases}
\]

After multiplication by $1-x$, its scalar coefficient norm is exactly two in both cases. These sectors contribute $2t/(1-t)^2$. Finally the $b=c=0$ sector contributes $2t/(1-t)$. Therefore the full scalar coefficient norm at radius one is exactly

\[
\boxed{
\mathcal G(t)=\|g\|_{1,t}
=\frac{8t-2t^2}{(1-t)^2}
=\sum_{j\ge1}(6j+2)t^j.}
\tag{12}
\]

In particular,

\[
\|g_m\|_{\rho,t}\le\mathcal G(t^m)\le\mathcal G(t)^m.
\tag{13}
\]

The second inequality follows coefficientwise: the diagonal choices in $\mathcal G(t)^m$ already dominate $\mathcal G(t^m)$ because the positive coefficients $6j+2$ are integers. This uses the assembled physical source; the larger six-term letter majorant would give a weaker constant.

Put

\[
C(t)=\sum_{m\ge1}\frac{\mathcal G(t^m)}m<\infty.
\]

Then $\|e^{-G}\|_{\rho,t}\le e^{C(t)}$. Also the denominator in a complete shape term contains exactly $N$ factors, counted with multiplicity:

\[
b_\lambda(x)(x;x)_{N-\ell(\lambda)}.
\]

Consequently

\[
\left\|\frac{1-x}{b_\lambda(x)(x;x)_{N-\ell(\lambda)}}\right\|_\rho
\le2(1-\rho)^{-N}.
\tag{14}
\]

Apparent scalar poles that cancel in (5) do not obstruct this upper bound: the rational expression and its expansion at zero equal the original complete shape term.

## Complete degree bound

Equations (5), (7), and (12)–(14) prove

\[
\boxed{
\|\mathcal J_{N,\lambda}\|_{\rho,t}
\le2(1-\rho)^{-N}e^{C(t)}
(1+ND)\binom{D+N^2-1}{N^2-1}\mathcal G(t)^D.}
\tag{15}
\]

Every original charge and every derivative mode remain in this norm. The SU singlet factor is the explicit $e^{C(t)}$ term; no separate U index is substituted.

Let $p(D)$ be the ordinary partition number. If $\mathcal G(t)\ge1$, summing the entire shape class (3) gives

\[
\boxed{
\|F_{N,K}\|_{\rho,t}
\le2(1-\rho)^{-N}e^{C(t)}(K+1)p(K)(1+NK)
\binom{K+N^2-1}{N^2-1}\mathcal G(t)^K.}
\tag{16}
\]

The same estimate holds for every subset of the displayed shapes. No cancellation between different selected shapes is required for this upper estimate.

It also survives arbitrary selections of complete resonant-source insertion orders. To see this, put a marker $w$ before $g_m$ precisely when $5\mid m$. In (5), the cycle-type monomial acquires the single factor $w^{\sum_{5\mid m}\nu_m}$, while the SU singlet retains its exponential series and factorials. The weighted coefficient norm summed over all marker orders is bounded by the same right side of (15). Projecting onto any set of marker orders can only decrease that majorant. In particular, the retained resonant jet from [fifth-root-operator.md](fifth-root-operator.md) satisfies (16) with the same constants. This is a coefficient projection after the complete physical mode has been assembled.

Set $n=N^2$, $K_N=\lfloor\sigma n\rfloor$, and $\rho_N=e^{-1/n}$, with $\sigma>0$ fixed. The scalar denominator, the partition number, and all polynomial factors in (16) have logarithm $O_\sigma(N\log(N+1))$. Stirling's estimate therefore gives

\[
\limsup_N\frac1n\log\|F_{N,K_N}\|_{\rho_N,t}
\le A_\sigma(t):=
\sigma\log\mathcal G(t)
+(1+\sigma)\log(1+\sigma)-\sigma\log\sigma.
\tag{17}
\]

This is a bound on the complete selected original coefficient array. It is stronger than a fixed-root value or a bounded normal jet.

## Original window and Gaussian norm

Let $f_{N,K}(a)$ be the original coefficients of $F_{N,K}$. Write $H(\alpha)=\alpha_2+\alpha_3+\alpha_4$ and $\beta=-\log t$. The weighted norm implies the pointwise bound

\[
|f_{N,K_N}(a)|
\le\exp\{[A_\sigma(t)+o(1)]n+a_1/n+\beta H(a)\}.
\tag{18}
\]

The polynomial number of points in an original four-charge window then gives

\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_N\frac1n
\log\left(1+\sum_{a\in W_{N,\epsilon}(\alpha)}|f_{N,K_N}(a)|\right)
\le\max\{0,E_{\sigma,t}(\alpha)\},
\quad E_{\sigma,t}(\alpha)=A_\sigma(t)+\beta H(\alpha).}
\tag{19}
\]

The whole scalar charge cost $a_1/n$ has only bounded logarithmic size in these windows and disappears after division by $n$.

For the full four-charge localized norm

\[
\|f\|_{N,\kappa,\alpha}^2
=\sum_{a\in\mathbb Z^4}|f(a)|^2
e^{-2\kappa|a-n\alpha|_2^2/n},
\]

complete the square in (18), with $\lambda_N=(1/n,\beta,\beta,\beta)$. Enlarging the sum to the full lattice gives a Gaussian sum of polynomial size, and hence

\[
\boxed{
\limsup_N\frac1n\log\|f_{N,K_N}\|_{N,\kappa,\alpha}
\le E_{\sigma,t}(\alpha)+\frac{3\beta^2}{4\kappa}.}
\tag{20}
\]

Thus the complete charge tail is controlled. The estimate is uniform for $\alpha$ in a fixed compact set and $\kappa\ge\kappa_0>0$.

## Explicit benchmark separation

Choose

\[
\sigma=\frac{73}{100},\qquad t=\frac45,
\qquad \mathcal G(t)=128.
\]

At $\alpha_*=(5,3,3,0)$, the upper rate in (19) is

\[
\boxed{
E_*=6\log\frac54+
\frac{73}{100}\log128+
\frac{173}{100}\log\frac{173}{100}
-\frac{73}{100}\log\frac{73}{100}
<6.06<\frac{\pi\sqrt{15}}2.}
\tag{21}
\]

The decimal bound is a rational certificate, not a sampled entropy estimate. For any positive rational $r$, put $z=(r-1)/(r+1)$ and

\[
L_M(r)=2\sum_{j=0}^{M-1}\frac{z^{2j+1}}{2j+1},
\qquad
|\log r-L_M(r)|
\le\frac{2|z|^{2M+1}}{(2M+1)(1-z^2)}.
\tag{22}
\]

Apply (22) with $M=32$ to $r=5/4,2,173/100,73/100$ in (21); all $|z|\le1/3$. Direct rational arithmetic gives the strict upper bound $303/50$. The same enclosure gives $\log(5/4)<2232/10000$. The elementary bounds $\pi>157/50$ and $\sqrt{15}>38729/10000$ give

\[
\frac{\pi\sqrt{15}}2>
\frac{6080453}{10^6}>6.08.
\tag{23}
\]

For $\kappa\ge2$,

\[
\frac{3\log^2(5/4)}{4\kappa}
\le\frac{3\log^2(5/4)}8
<\frac{187}{10000}=0.0187.
\]

Equations (20)–(23) therefore place the complete selected Gaussian norm below $6.0787<6.08$, still strictly below gravity. All inequalities hold through every sufficiently large integer rank; no congruence class of $N$ is selected.

For comparison, the simpler cutoff $\sigma=2/3$ has the larger gap

\[
E_{2/3,4/5}(\alpha_*)
=6\log\frac54+\frac23\log128+
\frac53\log\frac53-\frac23\log\frac23
=5.695234\ldots.
\]

The general formula (19) allows either cutoff without another source estimate.

## Exact complement and fifth-root meaning

With $K_N=\lfloor73N^2/100\rfloor$, the remaining exact trace is

\[
\boxed{
R_{N,K_N}
=\sum_{\substack{\ell(\lambda)\le N\\|\lambda|>73N^2/100}}
\frac{1-x}{(x;x)_{N-\ell(\lambda)}}e^{-G}a_\lambda.}
\tag{24}
\]

Let $s_\pm^{\rm rem}(\alpha_*)$ be the two original local rates for its coefficient array. The same triangle argument used in [real-phase-exclusion.md](real-phase-exclusion.md) gives

\[
\max\{E_*,s_\pm(\alpha_*)\}
=\max\{E_*,s_\pm^{\rm rem}(\alpha_*)\}.
\tag{25}
\]

Since $E_*<\pi\sqrt{15}/2$, the required benchmark equality holds for the original index if and only if it holds for the complete remainder (24). No original lower bound is assumed in this equivalence.

The removed class includes shapes whose length and total size are both macroscopic. For example, rectangles with approximately $N/3$ rows and $2N$ columns have $|\lambda|\sim2N^2/3$ and are included. Their fifth-root quantity $\ell+5v_5(\lambda)$ is approximately $2N/3$, so the mixed root filtration does not exclude their polar contributions at the center. The present bound controls their complete source contribution in the original coefficient array, together with every other shape in the selected degree class.

No separate bound on a principal part is inferred from a small full shape coefficient. The proof keeps each shape's regular scalar part and all scalar poles assembled. It also works on the whole scalar phase circle, so it can be combined directly with the fifth-root resonant-source jet without replacing the remaining trace by an isolated cycle.

The universal entropy proposition and the remaining benchmark rate are not decided. This note supplies a new quantitative macroscopic shape exclusion; the complementary trace in (24) still has macroscopic length, symmetric degree, and source insertion count. No finite-rank experiment or numerical optimization was used. The rational logarithm enclosure was checked with exact fraction arithmetic through `uv run python`.
