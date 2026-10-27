# Complete elliptic endpoint-cycle bound

Batch 62, starting from 8d73475. The endpoint part of the full chain determinant on the terminating slice \(u=p^2\) has an exact scalar cycle expansion whose finite normal and transverse \(z\) source jets cost \(\exp(O(N\log N))\), uniformly for a macroscopic chain population and macroscopic normal width. Its normalized connected cumulants satisfy the same bound. This is a quantitative signed determinant calculation; it does not estimate its entries independently. The slice restriction is stated explicitly here in batch 63; an independent \(u\) source is not part of this theorem.

The leading connected coefficient also has a closed all-rank formula. For the endpoint reference with scalar pair factor \(\tau^{-\beta k_i k_j}\),

\[
\boxed{
[h^{s-1}]\,C_B^{(\beta)}
=\frac{\prod_{i\in B}k_i}{2^{s-1}n}
\prod_{a=1}^{s-1}(\beta n-a),
\qquad n=\sum_{i\in B}k_i.
}
\tag{1}
\]

It is independent of the full transverse \(z\) source on \(u=p^2\). The complete forward-chain bath has \(\beta=3\) in this reference, together with additional colored dressing. The original current is separated exactly into the bounded reference and that full colored remainder below. No assertion that the remainder vanishes, or that its leading effect is determined by the two-chain case, is made.

The [entry](../ENTRY.md) was read in full. The style-markdown skill is used. The starting identity is the [finite-parameter chain determinant](macdonald-chain-determinant-transfer-60.md). The [complete connected-current recursion](macdonald-giant-chain-elliptic-recursion-61.md) remains available for the full colored remainder; it has no unresolved inner period. No numerical calculation, old rerun, or independent review was used.

## Endpoint current

Let \(B\) contain \(s\) original even chains of lengths \(k_i\), with total length \(n\). Put

\[
u=p^2,\qquad \tau=-e^\nu,\qquad q=-e^\nu z,\qquad h=1-e^{2\nu},
\qquad W_i=\tau^{k_i}X_i,\qquad Q=(q;q)_\infty.
\tag{2}
\]

The endpoint factor is

\[
E_{ij}
=\frac{\theta(X_i/X_j;q)\theta(W_i/W_j;q)}
{\theta(X_i/W_j;q)\theta(W_i/X_j;q)}.
\tag{3}
\]

For a fixed scalar \(\beta\), define the subset moments

\[
\begin{aligned}
M_B^{(\beta)}
&=\operatorname{CT}_{\Gamma_B^0}
\prod_{i<j\in B}\tau^{-\beta k_i k_j}E_{ij},\\
C_B^{(\beta)}
&=\sum_{\pi\in\Pi(B)}
(-1)^{|\pi|-1}(|\pi|-1)!
\prod_{A\in\pi}M_A^{(\beta)}.
\end{aligned}
\tag{4}
\]

The contour starts at the original defining root torus. For this endpoint reference, in the chamber

\[
|\tau|<1,\qquad |q|<|\tau|^{\max_i k_i},
\tag{5}
\]

its generic nearby radii can be deformed to equal unit radii without crossing an endpoint pole. This evaluates the same reference current. The full colored current is not subjected to this contour replacement.

The resulting identity is continued with the original endpoint prescription. All formulas below retain \(q=-e^\nu z\) during the normal expansion.

## Exact Fourier cycle sum

For a generic auxiliary parameter \(\lambda\), write

\[
\Phi_\lambda(v)
=\frac{\theta(\lambda v;q)}
{\theta(\lambda;q)\theta(v;q)},
\qquad
a_m(\lambda,q)=\frac{\lambda q^m}{1-\lambda q^m}.
\tag{6}
\]

In the annulus \(1<|v|<|q|^{-1}\), with \(|q|<|\lambda|<1\),

\[
\boxed{
\Phi_\lambda(v)=Q^{-2}
\sum_{m\in\mathbb Z}a_m(\lambda,q)v^m.
}
\tag{7}
\]

For completeness, \(\Phi_\lambda(qv)=\lambda^{-1}\Phi_\lambda(v)\), and its logarithmic residue at \(v=1\) is \(-Q^{-2}\). Applying the annular residue theorem to its \(m\)-th Laurent coefficient gives \(Q^{-2}(1-\lambda q^m)^{-1}\) in \(|q|<|v|<1\). Crossing \(v=1\) subtracts \(Q^{-2}\), giving (7). This also proves its normalization without an additional summation identity.

The Frobenius determinant from batch 60 gives

\[
\prod_{i<j\in B}E_{ij}
=F_\lambda(n)
\left(\prod_{i\in B}\theta(\tau^{-k_i};q)\right)
\det_{i,j\in B}\Phi_\lambda(X_i/W_j),
\quad
F_\lambda(n)=\frac{\theta(\lambda;q)}
{\theta(\lambda\tau^{-n};q)}.
\tag{8}
\]

Each matrix entry lies in the annulus of (7) on the unit torus in (5). In a directed permutation cycle \(C\), constant extraction forces one common Fourier integer around that cycle. Let \(\ell_C=|C|\), \(n_C=\sum_{i\in C}k_i\), and define

\[
T_{\ell,m}
=\sum_{r\in\mathbb Z}a_r(\lambda,q)^\ell\tau^{-mr},
\qquad
u_i=\frac{\theta(\tau^{-k_i};q)}{Q^2}.
\tag{9}
\]

Absolute convergence in the defining chamber justifies the finite determinant expansion and these extractions. The exact scalar result is

\[
\boxed{
M_B^{(0)}
=F_\lambda(n)
\left(\prod_{i\in B}u_i\right)
\sum_{\sigma\in S_B}\operatorname{sgn}(\sigma)
\prod_{C\in\operatorname{Cyc}(\sigma)}
T_{\ell_C,n_C}.
}
\tag{10}
\]

The auxiliary \(\lambda\)-dependence cancels in the complete expression. Formula (10) includes the full theta nome, not only its zero-source coefficient. For general \(\beta\), multiply by

\[
\tau^{-\beta H_B},\qquad
H_B=\sum_{i<j\in B}k_i k_j.
\tag{11}
\]

## One geometric pole per cycle

Separating positive and negative Fourier integers in (9) gives

\[
\begin{aligned}
T_{\ell,m}
={}&(-1)^\ell\frac{\tau^m}{1-\tau^m}
+\left(\frac{\lambda}{1-\lambda}\right)^\ell\\
&+(-1)^\ell\sum_{r\ge1}\sum_{d\ge1}
\binom{\ell+d-1}{d}\lambda^{-d}q^{rd}\tau^{mr}\\
&+\sum_{r\ge1}\sum_{d\ge0}
\binom{\ell+d-1}{d}\lambda^{\ell+d}
q^{r(\ell+d)}\tau^{-mr}.
\end{aligned}
\tag{12}
\]

Only the first term has a normal pole at \(\tau=-1\), since \(m\) is even. Every other term is normal-holomorphic at fixed retained source order. A cycle of length \(\ell\) is multiplied by \(\ell\) factors \(u_i=O(\nu)\); its vacuum part is consequently \(O(\nu^{\ell-1})\), and its other parts are \(O(\nu^\ell)\).

This is the essential cancellation before the norm: a cycle has one geometric pole, regardless of its length. The original product of endpoint denominators would not expose this fact.

The row factors have the exact normalization

\[
u_i=(1-e^{-k_i\nu})V_i,
\quad
V_i=
\prod_{a\ge1}
\frac{(1-q^ae^{-k_i\nu})(1-q^ae^{k_i\nu})}
{(1-q^a)^2},
\quad V_i|_{\nu=0}=1.
\tag{13}
\]

In particular, all \(Q^{2s}\) factors have canceled. The logarithm of \(V_i\) starts at positive normal order, in fact at order two. The spectral factor \(F_\lambda(n)\) also has wall value one.

## Uniform finite-jet estimate

For source cutoff \(D\), choose the auxiliary value

\[
\lambda=\exp\!\left(-\frac1{D+1}\right).
\tag{14}
\]

This is permitted by the exact \(\lambda\)-independence. It gives
\(\lambda^{-D}\le e\) and \(\lambda/(1-\lambda)\le D+1\). Establish the identity first at sufficiently small \(q\), then extract its physical source series.

In the two positive-source sums in (12), only \(rd\le D\) or \(r(\ell+d)\le D\) can contribute. Their binomial coefficient is at most a fixed power \((D+\ell+1)^\ell\), and the number of retained pairs is polynomial in \(D+1\). The factors \(q=-e^\nu z\) are retained: the normal slopes in a retained term are bounded by a polynomial in \(n+D+1\). Consequently the source-band norm of its \(j\)-th normal coefficient is bounded by

\[
\bigl(C(n+D+J+2)\bigr)^{C(\ell+j+1)}
\qquad (0\le j\le J).
\tag{15}
\]

The vacuum factor after multiplying by \(\nu\) has a removable singularity and coefficients bounded by \((Cn)^{j+1}\). The finite jets of (13) have a common polynomial majorant as well: expand its logarithm before exponentiating, and use \(am\le D\) for each retained positive-source term. Every nonconstant logarithmic term has positive normal order, so the total normal budget is shared.

The same argument applies to

\[
F_\lambda(n)
=\frac{1-\lambda}{1-\lambda e^{-n\nu}}
\prod_{a\ge1}
\frac{(1-\lambda q^a)(1-q^a/\lambda)}
{(1-\lambda e^{-n\nu}q^a)(1-e^{n\nu}q^a/\lambda)}.
\tag{16}
\]

Its zero-source derivatives cost powers of \(n/(1-\lambda)\), which are polynomial under (14). Its positive-source logarithmic terms have the same finite band and positive normal-order property. There is no extra Euler product with a source cost paid once per chain.

For each permutation in (10), choose the vacuum or holomorphic part of each cycle in (12). If \(v\) cycles use the vacuum part, the net explicit factor is \(\nu^{s-v}\), with \(v\le s\). All remaining normal jets share one budget \(J\). The products of the factors in (15), the row units, and the spectral unit therefore have a common polynomial majorant to the power \(O(s+J)\). The counts \(s!\) and \(2^s\) have the same allowed scale. Conversion from \(\nu\) to \(h\), and the scalar (11), add only polynomial-to-the-\(O(s+J)\) factors.

Thus, for every fixed \(\beta\),

\[
\boxed{
\sum_{j=0}^{J}\sum_{d=0}^{D}
\left|[h^jz^d]M_B^{(\beta)}\right|
\le
\bigl(C_\beta(n+D+J+2)\bigr)^{C_\beta(s+J)}.
}
\tag{17}
\]

This estimate also holds for products of disjoint subset moments with one total normal budget \(J\) and source budget \(D\). Use the same \(\lambda\) and the same polynomial base for all subsets; sum their chain counts and allocated normal orders before estimating. It is not necessary to assign a separate maximal jet budget to every subset.

Applying the signed partition formula (4) adds at most \(\exp(O(s\log(s+1)))\). The connected current has valuation \(h^{s-1}\): cycle blocks have order at least their size minus one, and every interaction needed to connect distinct cycle blocks supplies at least their additional graphic rank. The same valuation follows from the original graph-contact argument with only endpoint poles retained. Therefore

\[
\boxed{
\sum_{j=0}^{J}\sum_{d=0}^{D}
\left|[h^jz^d]\bigl(h^{1-s}C_B^{(\beta)}\bigr)\right|
\le
\bigl(C_\beta(n+D+J+s+2)\bigr)^{C_\beta(s+J)}.
}
\tag{18}
\]

For \(n\le N\), \(s\le N/2\), \(J\le AN\), and \(D\le AN^3\), (17)--(18) are \(\exp(O_A(N\log(N+2)))\). The component population and normal width may both be macroscopic.

## Leading connected coefficient

The leading connected endpoint coefficient can be read from the cycle expansion without setting the source to zero. For one cycle on all \(s\) labels, its vacuum term and the leading row factors give

\[
A_B^{\rm end}
=\frac{(-1)^{s-1}(s-1)!\prod_i k_i}
{2^{s-1}n}.
\tag{19}
\]

The holomorphic part of a cycle starts one normal order later. The row corrections are one-label factors and likewise do not alter the first connected coefficient.

The global spectral factor in (10) requires an additional check. Its logarithm has the form

\[
\log F_\lambda(n)=\sum_{j\ge1}\nu^j f_j(n;q_0,\lambda),
\qquad \deg_n f_j\le j,\qquad q_0=-z.
\tag{20}
\]

This follows by differentiating its logarithm in \(n\nu\), while retaining \(q=q_0e^\nu\). Expanding \(n^a=(\sum_i k_i)^a\) attaches a term of order \(j\) to at most \(a\le j\) labels. A term touching \(r\ge2\) distinct cycle blocks therefore costs at least \(r\) normal orders, whereas joining those blocks requires rank only \(r-1\). Any connected diagram joining several cycle blocks through (20) has at least one extra normal order. One-label terms also increase the order. Thus only the single vacuum cycle contributes at order \(s-1\), proving (19) for the complete source.

Now include (11). Its leading pair interaction is

\[
\tau^{-\beta k_i k_j}
=1+\frac{\beta}{2}k_i k_j h+O(h^2).
\tag{21}
\]

To join endpoint cycle blocks at the first possible connected order, these scalar interactions must form a tree on the blocks. If a partition has \(r\) blocks \(A\), the weighted tree sum is

\[
\left(\frac{\beta}{2}\right)^{r-1}
n^{r-2}\prod_{A\in\pi}n_A.
\tag{22}
\]

For \(r=1\), the expression is interpreted as one. Formula (22) follows by the usual leaf or Prüfer-code proof: the edge weight between blocks is \(n_An_{A'}\), and summing all labeled trees gives \(n^{r-2}\prod_A n_A\).

Multiply (22) by the endpoint coefficients (19) for its blocks and sum partitions. The factors \(n_A\) cancel. Grouping permutations by their cycle partition gives

\[
\begin{aligned}
[h^{s-1}]C_B^{(\beta)}
&=\frac{\prod_i k_i}{2^{s-1}}
\sum_{\pi\in\Pi(B)}
(-1)^{s-|\pi|}\beta^{|\pi|-1}
n^{|\pi|-2}\prod_{A\in\pi}(|A|-1)!\\
&=\frac{\prod_i k_i}{2^{s-1}n}
\prod_{a=1}^{s-1}(\beta n-a).
\end{aligned}
\tag{23}
\]

The last identity is the falling-factorial generating polynomial for permutations by cycle count, proved by inserting the last label either as a new cycle or into an existing cycle. It is a polynomial identity in \(\beta\), including \(\beta=0\). Equation (23) proves (1).

This coefficient has at most \(\exp(O_\beta(n\log(n+2)))\) size for arbitrary block size and length profile. Its signs and source independence are consequences of the completed cycle and connected sums.

## Exact position inside the original current

Use the theta products from batch 60,

\[
Q_i(x)=\prod_{a=1}^{k_i}\theta\!\left(\frac{px}{\tau^aX_i};q\right),
\qquad
\mathcal C_{ij}
=\frac{Q_j(W_i)}{Q_j(X_i)}
\frac{Q_i(W_j)}{Q_i(X_j)}.
\tag{24}
\]

The complete normalized pair bath is exactly

\[
\widehat B_{ij}=\tau^{-3k_i k_j}E_{ij}\mathcal C_{ij}.
\tag{25}
\]

Hence the full scalar block moment has the finite defining-period identity

\[
\boxed{
\begin{aligned}
\operatorname{CT}_{\Gamma_B^0}\prod_{i<j}\widehat B_{ij}
={}&M_B^{(3)}+\mathcal R_B^{\rm col},\\
\mathcal R_B^{\rm col}
={}&\operatorname{CT}_{\Gamma_B^0}
\left[
\tau^{-3H_B}\prod_{i<j}E_{ij}
\left(\prod_{i<j}\mathcal C_{ij}-1\right)
\right].
\end{aligned}
}
\tag{26}
\]

Both terms begin on the original defining torus, and the complete identity is continued with its inherited prescription. The colored term includes all escaped-pole and boundary effects under continuation. Formula (26) does not remove colored contacts by setting their pointwise wall value to one.

Multiply (26) by the actual internal factors, original Ward scalar, incidence, and single complete \(SU\) inverse before coefficient extraction. The previously proved finite-jet bounds for those factors combine with (17) to bound the entire endpoint-reference contribution through the original cubic windows by

\[
\exp\!\left(O_A(N^{3/2}+N\log(N+2))\right),
\tag{27}
\]

at every original component population and every \(O(N)\) normal width in this chain family. The \(N^{3/2}\) term is the single \(SU\) source Euler cost. Endpoint reference moments and cumulants themselves have the smaller bound (17)--(18).

At the connected level, substitute \(M_A^{(3)}+\mathcal R_A^{\rm col}\) into the complete partition inversion (4). This gives the exact endpoint connected cumulant plus the sum of all terms with at least one colored remainder. Their full signed assembly is still required. The original rank, threshold, Ward history, and normal projection are unchanged.

The two-chain completed physical coefficient differs from the \(\beta=3\) endpoint value by its colored contact contribution. That fact alone does not justify replacing \(\beta=3\) by a different scalar in (23) for larger blocks. The companion [full colored leading-cumulant proof](macdonald-full-colored-leading-cumulant-62.md) supplies the actual continuation and endpoint-cluster argument establishing the \(\beta=1\) leading formula. The [full macroscopic even-chain bound](macdonald-full-even-chain-macroscopic-bound-62.md) controls every retained normal coefficient by keeping the rational endpoint determinant intact and applying exact affine-flow reciprocity to the positive-order colored remainder. Those are additional arguments for the original current; they are not consequences of an independent absolute bound on (26).
