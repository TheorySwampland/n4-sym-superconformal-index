# Arbitrary hook positive cone

Date: 2026-10-25. Batch 38. Every hook endpoint has a positive three-generator cone at unrestricted arm and leg length. The construction uses a positive lattice-path polynomial and the elementary major-index distribution with a prescribed last letter. It also proves the remaining hook inequality in the batch-37 HHL reduction, with an explicit positive remainder. Thus every complete second-thermal hook kernel is coefficientwise nonnegative. General nonhook endpoints and the complete all-source second thermal coefficient remain open.

## Statement

For \(\lambda=(a,1^b)\), put

\[
\mathsf H_\lambda[X]=J_\lambda[X/(1-u);h,u],\qquad
\partial_{p_1}^{a+b-2}\mathsf H_\lambda
=A_\lambda s_2+B_\lambda s_{11}.
\tag{1}
\]

For every \(a\ge2,b\ge1\), there are explicit
\(C,R,S\in\mathbb Z_{\ge0}[h,u]\) such that

\[
\boxed{(A_\lambda,B_\lambda)=C(1,1)+R(1,h)+S(u,1).}
\tag{2}
\]

Consequently, for every hook of size at least two,

\[
\boxed{
\mathcal Q_\lambda
=\frac{(1+hu)(A_\lambda^2+B_\lambda^2)-2(h+u)A_\lambda B_\lambda}
{c_\lambda c'_\lambda/[(1-h)(1-u)]}
\in\mathbb Z_{\ge0}[[h,u]].
}
\tag{3}
\]

The complete denominator in (3) is retained. The argument below establishes (2) for both hook dimensions arbitrary; it does not extrapolate from the earlier one-leg, two-leg, or fixed-arm cases.

## Lattice-path polynomial

Set \([k]_v!=\prod_{j=1}^k(1+v+\cdots+v^{j-1})\), with \([0]_v!=1\). For \(r,s\ge0\), define

\[
\boxed{
F_{r,s}(h,u)
=\sum_{i=0}^r\sum_{j=0}^s
\binom{i+j}{i}\binom{r+s-i-j}{r-i}h^iu^j.
}
\tag{4}
\]

This is the sum over all lattice paths from \((0,0)\) to \((r,s)\), and all vertices \((i,j)\) on each path, of \(h^iu^j\). Equivalently, form a word with \(r\) letters \(R\), \(s\) letters \(U\), and one distinguished symbol. Its weight is \(h^iu^j\) when \(i\) letters \(R\) and \(j\) letters \(U\) occur before the distinguished symbol. This interpretation gives (4) directly.

The first-step decomposition is

\[
F_{r,s}
=\binom{r+s}{r}+hF_{r-1,s}+uF_{r,s-1},
\tag{5}
\]

where any \(F\) with a negative index is zero. For \(r,s\ge1\), applying (5) twice gives

\[
\begin{aligned}
F_{r,s}={}&(1+h)\binom{r+s-1}{s}
+(1+u)\binom{r+s-1}{s-1}\\
&+h^2F_{r-2,s}+2huF_{r-1,s-1}+u^2F_{r,s-2}.
\end{aligned}
\tag{6}
\]

Every polynomial in (4) has nonnegative integral coefficients.

## Explicit cone

Put

\[
r=a-1,\qquad s=b,\qquad M=[r]_h![s]_u!.
\]

The promised coefficients are

\[
\boxed{
\begin{aligned}
C&=MhuF_{r-1,s-1},\\
R&=M\binom{r+s-1}{s}
+\frac{Mh^2}{1+h}F_{r-2,s},\\
S&=M\binom{r+s-1}{s-1}
+\frac{Mu^2}{1+u}F_{r,s-2}.
\end{aligned}}
\tag{7}
\]

The second term in \(R\) is absent at \(r=1\); otherwise \([r]_h!\) contains \([2]_h=1+h\), and its quotient by that factor is a positive polynomial. The corresponding statement for \(S\) holds at \(s=1\) and for \([2]_u\). Thus (7) is manifestly in \(\mathbb Z_{\ge0}[h,u]\), including both one-dimensional boundaries of the mixed-hook family.

For example, the smallest mixed hook has \(r=s=1\), so \(C=hu\), \(R=S=1\). This example only illustrates the convention; the proof below covers all \(r,s\) without a finite coefficient check.

## Last-letter lemma

Let \(\boldsymbol m=(m_1,\ldots,m_k)\) be a finite word content of total length \(L\). For \(m_c>0\), let \(W(\boldsymbol m;c)\) be the set of its distinct words ending in the letter \(c\). With strict descents, define
\(\operatorname{maj}(w)=\sum_{i:w_i>w_{i+1}}i\). Then

\[
\boxed{
\sum_{w\in W(\boldsymbol m;c)}q^{\operatorname{maj}(w)}
=q^{T_c}\frac{[L-1]_q!}
{[m_c-1]_q!\prod_{i\ne c}[m_i]_q!},
\qquad T_c=\sum_{i>c}m_i.
}
\tag{8}
\]

Here repeated letters are indistinguishable. This refinement also follows from the content- and last-letter-preserving second fundamental transformation in [Foata, §4, equations (4.2)–(4.7)](https://irma.math.unistra.fr/~foata/paper/pub10.pdf). The following direct induction makes the exact convention independent of that reference.

Remove the last letter \(c\), and put \(\boldsymbol m'=\boldsymbol m-e_c\), of size \(L-1\). Appending \(c\) to a word ending in \(\ell\) multiplies its major weight by \(q^{L-1}\) if \(\ell>c\), and by one otherwise. Substitute the inductive formula for each possible \(\ell\). A common factor is

\[
\frac{[L-2]_q!}{\prod_i[m'_i]_q!}.
\]

The remaining sum is

\[
\sum_{\ell\le c}q^{\sum_{i>\ell}m'_i}[m'_\ell]_q
+q^{L-1}\sum_{\ell>c}q^{\sum_{i>\ell}m'_i}[m'_\ell]_q.
\]

The intervals in these finite geometric sums are consecutive. Their two sums are, respectively,
\(q^{T_c}[L-1-T_c]_q\) and \([T_c]_q\). Hence the displayed expression equals

\[
q^{T_c}[L-1-T_c]_q+q^{L-1}[T_c]_q
=q^{T_c}[L-1]_q,
\]

proving (8); the length-one case is immediate. The analogous inversion polynomial for all words of a given content is \([L]_q!/\prod_i[m_i]_q!\), by the same interval argument without the last-letter descent split.

For \(s+1\) distinct column letters with fixed last letter \(c\), let \(j\) be the number of other column letters below \(c\) in the alphabet order. Equation (8), followed by native grading reversal, gives

\[
u^{s(s+1)/2}
\sum_{w_{s+1}=c}u^{-\operatorname{maj}(w)}
=u^j[s]_u!.
\tag{9}
\]

This is the precise fixed-corner identity used next.

## Hook filling calculation

Use the French hook diagram: a bottom row of length \(r+1\), and a first column of length \(s+1\). Its shared bottom-left cell is the corner. The [HHL formula and degree-two coefficient interpretation](ward-native-hhl-vertical-pair-reduction-37.md) imply

\[
\begin{aligned}
A_\lambda&=\text{the native weight sum over fillings with two smallest labels equal},\\
A_\lambda+B_\lambda&=\text{the native weight sum over fillings with all labels distinct}.
\end{aligned}
\tag{10}
\]

There is no additional factorial in (10). For a hook, the HHL inversion statistic is exactly the ordinary inversion number of the bottom row: the upper rows have one cell, no adjacent-row attacking pair occurs, and every potential descent cell has arm zero. The HHL major index is exactly the ordinary major index of the first-column word read from top to bottom. Its maximum is \(s(s+1)/2\). Therefore the native weight is

\[
h^{\operatorname{inv}(\text{bottom row})}
u^{s(s+1)/2-\operatorname{maj}(\text{first column})}.
\tag{11}
\]

First take all labels distinct and fix the corner label \(c\). Let \(i\) of the other row labels and \(j\) of the other column labels be smaller than \(c\). The row-order sum is \(h^i[r]_h!\), because the corner is first in the row. Equation (9) makes the column-order sum \(u^j[s]_u!\). Assigning labels in increasing order to row, column, and corner is precisely the distinguished-symbol word in (4). Consequently

\[
\boxed{A_\lambda+B_\lambda=MF_{r,s}.}
\tag{12}
\]

For \(A_\lambda\), call the two equal smallest labels \(1\); all other labels are distinct and larger. Their positions fall into three disjoint classes: both in the row, both in the column, or one in each of the row and column away from the corner. The corner belongs to the first class or second class if it contains a \(1\).

**Both labels in the row.** If the corner is \(1\), all remaining row letters are distinct, and the fixed-last column sum has native shift zero. Choosing the \(s\) noncorner column labels gives
\(M\binom{r+s-1}{s}\). If the corner is larger, the row away from it contains two \(1\)'s. Its inversion polynomial is \([r]_h!/(1+h)\), and the corner contributes \(h^{2+i}\), where \(i\) other row labels are smaller. The distinct-column sum contributes \(u^j[s]_u!\). The remaining assignments are counted by \(F_{r-2,s}\). Thus the complete contribution of this class is exactly \(R\) in (7).

**Both labels in the column.** If the corner is \(1\), the upper column contains the other \(1\) and \(s-1\) larger distinct labels. Formula (8) has terminal exponent \(s-1\); after native reversal its column-order sum is \(u[s]_u!\). The contribution is
\(uM\binom{r+s-1}{s-1}\). If the corner is larger, the upper column has two \(1\)'s and \(s-2\) distinct larger labels. If \(j\) of these latter labels are below the corner label, (8) and reversal give

\[
u^{3+j}\frac{[s]_u!}{1+u}.
\tag{13}
\]

Indeed the terminal inversion shift is \(s-2-j\), and the degree of \([s]_q!/(1+q)\) is \(s(s-1)/2-1\). The row factor is \(h^i[r]_h!\), and the assignments are \(F_{r,s-2}\). This class therefore contributes exactly \(uS\).

**One label in each part, away from the corner.** The corner is larger. The row inversion factor is \(h^{1+i}[r]_h!\); the column factor from (8) is \(u^{1+j}[s]_u!\). Assigning the other labels gives \(F_{r-1,s-1}\). This class contributes exactly \(C=MhuF_{r-1,s-1}\).

These classes exhaust the coefficient in (10), proving

\[
\boxed{A_\lambda=R+uS+C.}
\tag{14}
\]

Finally (6) and (7) give
\(MF_{r,s}=(1+h)R+(1+u)S+2C\). Subtract (14) from (12) to obtain \(B_\lambda=hR+S+C\). This proves the complete cone identity (2).

## HHL inequality consequence

In the notation of [the all-shape HHL reduction](ward-native-hhl-vertical-pair-reduction-37.md), the primitive \(R_\lambda\) for a hook consists exactly of the duplicated-label row class above. Hence \(R_\lambda=R\). Every vertical upper-cell arm is zero, so the canonical HHL cone retains this same row coefficient. Two cone decompositions with the same \(R\) must have the same \(C,S\): their differences satisfy \(\Delta C+u\Delta S=\Delta C+\Delta S=0\), and the polynomial ring has no zero divisor.

The previously open hook inequality therefore becomes the exact positive-remainder identity

\[
\boxed{
C_\lambda-\sum_c u[\ell(c)]_uT_{\lambda,c}
=hu[a-1]_h![b]_u!F_{a-2,b-1}(h,u)
\ge_{\rm coeff}0.
}
\tag{15}
\]

Thus all the common-pair weight consumed by vertical straightening is accounted for. The remainder is precisely the weight of the class with one smallest label in each noncorner part of the hook. This is a uniform identity in both hook dimensions, and directly resolves the hook target left in batch 37.

## Complete denominator and scope

For a mixed hook of size at least four, the [universal cone criterion](ward-native-universal-endpoint-cone-36.md) applies to (2). Equivalently one may use the complete hook product

\[
\begin{aligned}
\frac{c_\lambda c'_\lambda}{(1-h)(1-u)}
={}&(h;h)_{a-1}(u;u)_b
(1-h^{a-1}u^{b+1})(1-h^au^b)\\
&\times\prod_{i=1}^{a-2}(1-h^iu)
\prod_{j=1}^{b-1}(1-hu^j).
\end{aligned}
\tag{16}
\]

The five scalar terms in the cone norm cancel positively against actual factors of (16); every remaining reciprocal factor is geometric. The exceptional mixed hook \((2,1)\) has the established separate positive norm decomposition, while rows and columns have their established product formula. This proves (3) for every hook endpoint.

All bath weights and the finite-rank endpoint cutoff remain intact when these kernels are inserted in the exact endpoint sum. The theorem closes the unrestricted-hook bottleneck, including hooks with both dimensions beyond the earlier two-leg region. It does not establish the complete next source order: nonhook endpoints such as \((4,3)\), \((3,3,1)\), and their transposes remain outside the proved families. The general all-shape cone, the all-source second thermal coefficient, and the specified entropy proposition remain unresolved.

The proof consists of the finite-content induction (8), the exact HHL filling split, and the path recurrence (6). No interpolation, arm sampling, or additional coefficient scan is needed. The result is recorded as a new proof, subject to independent review.
