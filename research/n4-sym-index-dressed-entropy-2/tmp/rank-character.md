# Exact character rank filtration

Date: 2026-10-28. Status: analytic derivation, not independently reviewed. The original interior coefficient-window entropy proposition remains unresolved.

The ordinary Schur character expansion gives an exact positive rank projector at every complex fugacity, but its diagonal letter operator is signed after the physical substitution. An explicit coefficient of the original index decreases in absolute value when the gauge rank increases, for every rank. A second exact decrement persists at physical charges of order (N^2), on a zero-entropy boundary. These statements exclude unrestricted coefficientwise rank monotonicity; they do not exclude a weaker asymptotic inequality confined to an interior region.

## Physical convention

Use the variables of [the authoritative question](../input/81-n4-sym-index-dressed-entropy.md), written as ((x,u,v,p)), with (q=xuv/p). Let

\[
 f_m=f(x^m,u^m,v^m,p^m),\qquad
 S=\exp\left(-\sum_{m\ge1}\frac{f_m}{m}\right).
 \tag{1}
\]

Then the specified (SU(N)) index is (I_N=S Z_N), where

\[
 Z_N=\int_{U(N)}\exp\left(\sum_{m\ge1}
             \frac{f_m}{m}|\operatorname{Tr}U^m|^2\right)dU.
 \tag{2}
\]

This uses the (U(N)) integral only as a representation of the original adjoint (SU(N)) integral; the complete common singlet factor (S) is retained. Every identity below is first a formal identity in the positive physical grading (j=2(a+b+c)+3d).

## Ordinary Schur projector

For a partition \(\mu=(1^{m_1}2^{m_2}\cdots)\), write

\[
 z_\mu=\prod_{r\ge1}r^{m_r}m_r!,\qquad
 f_\mu=\prod_{r\ge1}f_r^{m_r}.
\]

Expansion of the exponential, the Frobenius character identity, and unitary Schur orthogonality give

\[
 \boxed{
 Z_N=\sum_\mu\frac{f_\mu}{z_\mu}
       \sum_{\substack{\lambda\vdash|\mu|\\\ell(\lambda)\le N}}
                         \chi^\lambda(\mu)^2.}
 \tag{3}
\]

For completeness, (p_\mu(U)=\sum_\lambda\chi^\lambda(\mu)s_\lambda(U)); Schur functions with more than (N) rows vanish, and the surviving characters are orthonormal for normalized Haar measure. This proves (3) directly.

Equip the symmetric-function ring with its ordinary Hall inner product. Let \(\Pi_N\) be the orthogonal projection onto the Schur functions of length at most (N), and let (T_f p_\mu=f_\mu p_\mu). Degree by degree,

\[
 Z_N=\operatorname{Tr}(\Pi_NT_f),\qquad
 0\le\Pi_N\le\Pi_{N+1}\le1.
 \tag{4}
\]

The Hilbert space and projection in (4) do not depend on any fugacity. In the normalized power-sum basis the exact occupation weights are

\[
 k_{N,\mu}=\frac1{z_\mu}
       \sum_{\substack{\lambda\vdash|\mu|\\\ell(\lambda)\le N}}
                         \chi^\lambda(\mu)^2,
 \qquad 0\le k_{N,\mu}\le k_{N+1,\mu}\le1.
 \tag{5}
\]

Column orthogonality of symmetric-group characters gives the last bound. In particular the exact physical rank increment is

\[
 \boxed{
 I_{N+1}-I_N
 =S\sum_\mu\frac{f_\mu}{z_\mu}
         \sum_{\substack{\lambda\vdash|\mu|\\\ell(\lambda)=N+1}}
                          \chi^\lambda(\mu)^2.}
 \tag{6}
\]

The summands in (6) are positive as polynomials in independent abstract variables (f_m). The physical (f_m), and the common factor (S), are signed series. Thus the operator order alone supplies no order on original signed coefficients or their absolute values.

The first possible rank change has symmetric-function degree (N+1). Since the physical single-letter series starts at (j=2), (6) proves exact stabilization through (j<2(N+1)). At (j\le C N^2), only degrees \(|\mu|\le C N^2/2\) are needed. The corresponding symmetric-function space has dimension

\[
 \sum_{D\le C N^2/2}p(D)=\exp[O_C(N)].
 \tag{7}
\]

Equation (7) keeps the exact signed problem in a subexponentially sized trace space. It does not control the matrix entries or the cancellation in its trace.

## An all-rank failure of absolute coefficient monotonicity

Take the coefficient face (v^0p^0). Since every negative power of (p) from (q=xuv/p) carries positive (v)-degree, this face is unambiguous and has the exact two-scalar letter

\[
 f=x+u-xu.
 \tag{8}
\]

Set \(D_N(x)=\prod_{r=2}^N(1-x^r)\). The scalar Hall–Littlewood norm, or the length-one instance of the finite-rank scalar trace, gives

\[
 \boxed{[u v^0p^0]I_N
       =\frac{x-x^N}{D_N(x)}.}
 \tag{9}
\]

Here is a direct insertion proof using the scalar trace already established in [extensive-trace.md](../work/extensive-trace.md). The scalar reference integral is (1/(x;x)_N), and its first power-sum moment is

\[
 \int_{U(N)}e^{\sum_m x^m|\operatorname{Tr}U^m|^2/m}
             |\operatorname{Tr}U|^2dU
       =\frac{1-x^N}{(1-x)(x;x)_N}.
\]

The (u) insertion is ((1-x)(|\operatorname{Tr}U|^2-1)), and the scalar (SU) prefactor is (1-x). Multiplication gives (9).

Consequently

\[
 [u v^0p^0](I_{N+1}-I_N)
 =\frac{x^N(1-x+x^2-x^{N+1})}{D_{N+1}(x)},
\]
\[
 \boxed{c_{N+1}(N+1,1,0,0)-c_N(N+1,1,0,0)=-1
        \quad(N\ge2).}
 \tag{10}
\]

Both coefficients in (10) are nonnegative. More explicitly, if (p_{\ge2}(N)) counts partitions of (N) with all parts at least two, they are respectively (p_{\ge2}(N)-1) and (p_{\ge2}(N)). Thus

\[
 |c_{N+1}(N+1,1,0,0)|<|c_N(N+1,1,0,0)|
\]

for every (N\ge2). This is an exact original-coefficient obstruction to any unrestricted absolute-value rank inequality. The charge is only linear in rank, and these coefficients have zero quadratic entropy.

## A quadratic-charge signed decrement

There is also a closed rank recurrence on the original face (u=v=0), where

\[
 f=\frac{x-p}{1-p}.
\]

The type-(A) Macdonald constant-term identity gives

\[
 \boxed{I_N(x,0,0,p)
 =\prod_{r=2}^N\frac{(p x^{r-1};p)_\infty}{(x^r;p)_\infty}.}
 \tag{11}
\]

The background norm formula is [Macdonald, *Symmetric Functions and Hall Polynomials*, second edition, Chapter VI, §9, Example 1(d)](https://math.berkeley.edu/~corteel/MATH249/macdonald.pdf). At the zero partition its pairwise product telescopes to

\[
 \frac1{N!}\operatorname{CT}
 \prod_{i\ne j}\frac{(z_i/z_j;p)_\infty}
                        {(x z_i/z_j;p)_\infty}
 =\frac{(x;p)_\infty^{N-1}}{(p;p)_\infty^{N-1}}
       \prod_{r=2}^N\frac{(p x^{r-1};p)_\infty}{(x^r;p)_\infty}.
\]

The original Cartan factor is the inverse of the first ratio, proving (11) with its complete (SU(N)) normalization.

In particular,

\[
 \frac{I_{N+1}(x,0,0,p)}{I_N(x,0,0,p)}
 =\frac{(p x^N;p)_\infty}{(x^{N+1};p)_\infty}
 =1-\frac{p}{1-p}x^N+O(x^{N+1}).
\]

Since ([x^0]I_N=1), this yields the exact signed statement

\[
 \boxed{c_{N+1}(N,0,0,D)-c_N(N,0,0,D)=-1
         \quad(N\ge2,\ D\ge1).}
 \tag{12}
\]

Choosing (D=\lfloor\delta N^2\rfloor), with fixed \(\delta>0\), makes (12) an all-rank theorem at quadratic physical grading (j=3\delta N^2+O(N)). Its intensive charge approaches ((0,0,0,\delta)), on a zero-entropy boundary outside the conjectured interior. Its amplitude is one. Neither feature supports an entropy counterexample.

## Consequence

Character restriction supplies the exact filtration (6), with a fugacity-independent positive projector and all physical signs intact. It also exposes the logical limit of a partial-rank argument: monotonicity of that projector is compatible with a strictly negative original rank increment. Any argument that transfers a lower-rank black-hole coefficient to higher rank must prove a separate, local noncancellation estimate for the complete physical trace. An unrestricted coefficientwise transfer is false by (10), and even at quadratic physical grading signed rank increments need not be nonnegative by (12).

No numerical search, finite-rank sampling, or entropy claim was used in these derivations.
