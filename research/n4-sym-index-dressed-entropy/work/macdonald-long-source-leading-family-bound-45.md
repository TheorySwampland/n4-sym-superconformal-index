# Finite-window bound for a growing long-cycle subtraction candidate

Date: 2026-10-25. Batch 45, starting from \(\texttt{fd973bf}\). An explicit family built from the continued long-cycle blocks at depth \(a=1\) has finite-window coefficient norm \(e^{O(N\log N)}\), including every normal coefficient required by the scalar residue and the complete special-unitary quotient. There are linearly many cycles in this family. The original central or diffuse filter is retained at its full quadratic degree.

The norm estimate is proved for the displayed explicit expressions. Their identification with the leading residues of the complete physical current is established for \(j=1\) by batch 44 and remains conditional for \(j>1\): shared-vertex unions in the merging mixed contact have not been completed. Thus this is an assembled-block norm theorem, not yet a growing-family reduction of the actual current. It also does not evaluate the lower normal coefficients of the spectator current.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The [long-cycle block formula and its contact limitation](macdonald-long-source-rank-reduction-45.md) supply the explicit expression. The literal-filter Parseval mechanism is from [batch 44](macdonald-first-projected-source-bound-44.md), and the [stratified source presentation](macdonald-polar-quotient-source-basis-45.md) is a separate theorem about the actual polar functional. All estimates below are analytic; no numerical computation is used.

## Continued long-cycle block

Let \(N\ge6\) be even, \(m=N/2\), and

\[
u=p^2,\qquad t=-p^{-1}s,\qquad h=1-s^2,
\qquad q=-sz.
\tag{1}
\]

Put

\[
J_*=\left\lfloor\frac{N-1}{4}\right\rfloor,
\qquad
\ell_j=N-2j,\qquad 1\le j\le J_*.
\tag{2}
\]

Thus \(\ell_j>N/2\). Its physical source divisor is

\[
S_j=1-qt^{\ell_j}
=1+zp^{-\ell_j}s^{\ell_j+1}.
\tag{3}
\]

For a symmetric finite Laurent insertion \(F_N\), specializing the continued pure-cycle component gives the explicit block expression

\[
\widetilde R_{N,\ell_j}[F_N]
=
p^{N^2-(2j)^2}
s^{-(\ell_j+1)(N+2j)}
\mathcal I_{2j}^U[\mathcal B_{\ell_j,t}F_N]
\bigl(t,p^2,z_{\ell_j}(h,p);p\bigr),
\tag{4}
\]

where
\[
z_\ell=-p^\ell s^{-(\ell+1)},\qquad
\mathcal B_{\ell,t}F_N(Y)
=\operatorname{CT}_xF_N(x,xt,\ldots,xt^{\ell-1},Y).
\]

The remaining \(2j\)-variable current in (4) is the full physical spectator current. The companion note proves the generic telescope and the two-zero cancellation for an isolated merging mixed cycle. When that cycle leaves additional spectators, shared-vertex unions of such cycles remain unaccounted for. Equality of (4) with the complete specialized rank-\(N\) residue therefore remains open for \(j>1\).

For \(F_N=f_N(X_1)\), its leading normal coefficient is

\[
\boxed{
[h^{-j}]
\widetilde R_{N,\ell_j}[f_N(X_1)]
=
A_{N,j}(p)
:=\frac{p^{N^2}}{2^j j!}\,
f_N\bigl(Y_{\ell_j}(p)\bigr),
}
\tag{5}
\]

and its pole order is at most \(j\). Here

\[
Y_\ell(p)
=
\left(\sum_{r=0}^{\ell-1}(-p^{-1})^r\right)
\left(\sum_{r=0}^{\ell-1}(-p)^r\right).
\tag{6}
\]

The rank-\(2j\) highest current pairs all its spectator eigenvalues, so their first power sums vanish. This gives (5) at the full prescribed filter degree.

## Simultaneous subtraction candidate

Define

\[
\boxed{
\mathcal Q_{N,j}^U(h,p,z)
=\frac{h^{-j}A_{N,j}(p)}
{1+zp^{-\ell_j}s^{\ell_j+1}},
\qquad
\mathcal Q_N^U=\sum_{j=1}^{J_*}\mathcal Q_{N,j}^U.
}
\tag{7}
\]

At a generic point of \(S_j=0\), the residue of (7) is exactly the top Laurent term \(h^{-j}A_{N,j}\) of the block expression (5). The other summands have no generic pole there. If the missing completed-contact identification holds, it would imply

\[
\boxed{
\operatorname{ord}_{h=0}^{\rm pole}
\left[
\left.S_j(\mathcal I_N^U-\mathcal Q_N^U)\right|_{S_j=0}
\right]\le j-1
\quad(1\le j\le J_*).
}
\tag{8}
\]

Equation (8) is conditional for \(j>1\), not an established reduction of the actual complete source residues. The estimates below concern the explicit expression (7) and do not use (8).

The candidate is canonical relative to the block expression: it takes its highest Laurent coefficient and retains the exact moving source divisor. Its induced lower normal coefficients are also kept. For example,

\[
[z^D]\mathcal Q_{N,j}^U
=
\frac{(-1)^D}{2^j j!}
h^{-j}p^{N^2-\ell_jD}
f_N(Y_{\ell_j})
(1-h)^{(\ell_j+1)D/2}.
\tag{9}
\]

Thus the normal coefficient at \(h^{-j+n}\), \(0\le n<j\), contains the exact binomial factor
\((-1)^n\binom{(\ell_j+1)D/2}{n}\). No moving-pole derivative has been dropped.

## Literal filter and Laurent bandwidth

Retain

\[
f_N(X)=B_N(1-X/N^2),
\]

where \(B_N\) is the original central binomial tail

\[
C_K(Q)=\sum_{r=0}^{J_N}\binom KrQ^r(1-Q)^{K-r}
\]

or its complement \(D_K=1-C_K\). Its degree \(K=O(N^2)\), threshold \(J_N\), and normalization are unchanged.

On \(|p|=1\),
\[
Y_\ell(p)=\left|\sum_{r=0}^{\ell-1}(-p)^r\right|^2
\in[0,\ell^2]\subset[0,N^2].
\]

Only this finite Laurent polynomial is evaluated on the unit circle; no boundary value of the physical index is assumed. Consequently
\[
|f_N(Y_\ell(p))|\le1.
\]

Its bandwidth is at most \(K(\ell-1)\). Parseval and Cauchy–Schwarz therefore give the uniform estimate

\[
\boxed{
\|f_N(Y_{\ell_j})\|_{\ell^1(\mathbb Z)}
\le\sqrt{2K(\ell_j-1)+1}
\le B_N^{\rm filt}:=\sqrt{2KN+1}.
}
\tag{10}
\]

Taking absolute values only after this estimate preserves the full filter cancellation. The same conclusion holds after multiplying the filter by \((Y_\ell/N^2)^r\), \(r=O(N^2)\), with \(K+r\) in place of \(K\).

## All required normal coefficients

Fix a source cutoff \(D_*=O(N^2)\), and choose

\[
r_N=\frac{c}{N^2},\qquad 0<c<\frac14,
\qquad
\Sigma_N=(1-r_N)^{-1/2}.
\tag{11}
\]

For a Taylor series in \(h\), let \(\|\cdot\|_{h:r_N}\) denote its absolute coefficient norm with weight \(r_N\). For every integer \(b\ge0\),

\[
\|s^{\pm b}\|_{h:r_N}\le\Sigma_N^b.
\tag{12}
\]

For a nonnegative normal series \(H\), retaining its powers below \(m\) costs at most
\[
\sum_{n=0}^{m-1}|[h^n]H|
\le r_N^{-(m-1)}\|H\|_{h:r_N}.
\tag{13}
\]

Applying (10)–(13) to (9), including the factor \(h^{m-j}\) after clearing the scalar pole, gives

\[
\begin{aligned}
&\sum_{n=0}^{m-1}\sum_{D=0}^{D_*}
\sum_{v\in\mathbb Z}
\left|[h^np^vz^D]\,
h^m\mathcal Q_N^U\right|\\
&\quad\le
(D_*+1)B_N^{\rm filt}
\Sigma_N^{(N+1)D_*}
\sum_{j=1}^{J_*}\frac{r_N^{1-j}}{2^j j!}\\
&\quad\le
(D_*+1)B_N^{\rm filt}
\Sigma_N^{(N+1)D_*}
r_N^{1-J_*}(e^{1/2}-1).
\end{aligned}
\tag{14}
\]

Since \(\log\Sigma_N=O(N^{-2})\), the moving-source factor in (14) is \(e^{O(N)}\). The normal extraction factor is \(e^{O(N\log N)}\). Hence

\[
\boxed{
\log\left(
1+
\sum_{n<m,\,D\le D_*}\sum_{v\in\mathbb Z}
\left|[h^np^vz^D]\,h^m\mathcal Q_N^U\right|
\right)
=O(N\log N).
}
\tag{15}
\]

This controls all required normal coefficients of a linearly growing family of explicit leading-block candidates.

## Full abelian normal dependence

The special-unitary subtraction is defined before projecting:

\[
\mathcal Q_N^{SU}
=\mathcal Q_N^U/\mathcal A(h,p,z),
\qquad
\mathcal A(h,p,z)=\mathcal I_1^U(-p^{-1}s,p^2,z;p).
\tag{16}
\]

For \(j>1\), positive normal powers of \(\mathcal A^{-1}\) enter the principal part and cannot be replaced by its wall value.

The exact terminating theta expression is

\[
\mathcal A
=\frac{(q;q)_\infty^2\theta(p;q)}
{\theta(-p^{-1}s;q)\theta(-s;q)},
\qquad q=-sz.
\tag{17}
\]

Separate its source-constant factor:

\[
\boxed{
\mathcal A^{-1}
=
\frac{(1+s)(1+p^{-1}s)}{1-p}\,
\mathcal V(h,p,z).
}
\tag{18}
\]

The product \(\mathcal V\) has, at each positive source degree \(d\), Laurent support in \([-d,d]\). More explicitly, for every \(b\ge1\), its four numerator letters are

\[
-p^{-1}s(-s)^b z^b,\quad
-s(-s)^b z^b,\quad
p(-s)^{b-1}z^b,\quad
(-s)^{b-1}z^b,
\]

and its four denominator letters are

\[
(-s)^b z^b,\quad(-s)^b z^b,\quad
p(-s)^b z^b,\quad p^{-1}(-s)^b z^b.
\tag{19}
\]

Each letter occurs as \(1-\text{letter}\), in the numerator or denominator respectively. Formula (19) follows by expanding (17); it retains the complete physical source and normal dependence.

Take the absolute Laurent norm in \(p\), the normal norm at \(r_N\), and source radius \(R=e^{-\tau}\). By (12), every degree-\(b\) letter has norm at most
\((\Sigma_N^2R)^b\). If \(\tau>2\log\Sigma_N\), then

\[
\boxed{
\log\|\mathcal V\|_{p:\ell^1,\,h:r_N,\,z:R}
\le
4\sum_{b\ge1}
\log\frac{1+(\Sigma_N^2R)^b}
{1-(\Sigma_N^2R)^b}
\le\frac{\pi^2}{\tau-2\log\Sigma_N}.
}
\tag{20}
\]

Choosing
\[
\tau=\frac{\pi}{\sqrt{D_*+1}}+4\log\Sigma_N
\]
and removing the source weights through \(D_*\) gives

\[
\boxed{
\sum_{d=0}^{D_*}
\|[z^d]\mathcal V\|_{p:\ell^1,\,h:r_N}
\le
\exp\!\left(
2\pi\sqrt{D_*+1}
+4D_*\log\Sigma_N
\right).
}
\tag{21}
\]

This is \(e^{O(N)}\) for a quadratic source window. The normal radius in (11) is used here only for an explicit abelian product and the explicit subtractions, not as an assumed bound on the unknown whole current.

## Special-unitary finite window

Fix \(|v|\le P_*=O(N^2)\). In the convolution of (7), (18), and (19), only the powers of \((1-p)^{-1}\) through

\[
M=P_*+N^2+KN+(N+1)D_*+2
\tag{22}
\]

can contribute. The filter bandwidth is at most \(KN\), the geometric source shift is at most \(ND_*\), and (19) adds at most \(D_*\) to the absolute Laurent degree. Normal differentiation changes none of these nome supports.

The exact truncated norm of the rational factor in (18) is at most
\((M+1)(1+\Sigma_N)^2\). Combining (14), (21), and (22), before normal projection, gives

\[
\boxed{
\begin{aligned}
&\sum_{\substack{n<m,\ |v|\le P_*\\0\le D\le D_*}}
\left|[h^np^vz^D]\,h^m\mathcal Q_N^{SU}\right|\\
&\ \le
(M+1)(1+\Sigma_N)^2
(D_*+1)B_N^{\rm filt}\,
r_N^{1-J_*}(e^{1/2}-1)\\
&\qquad\times
\Sigma_N^{(N+1)D_*}
\exp\!\left(
2\pi\sqrt{D_*+1}
+4D_*\log\Sigma_N
\right).
\end{aligned}
}
\tag{23}
\]

Since \(M=O(N^3)\),

\[
\boxed{
\log\left(
1+
\sum_{\substack{n<m,\ |v|\le P_*\\0\le D\le D_*}}
\left|[h^np^vz^D]\,h^m\mathcal Q_N^{SU}\right|
\right)=O(N\log N)=o(N^2).
}
\tag{24}
\]

The same conclusion holds after applying the physical scalar-residue extraction operator at charge \(k=O(N^2)\) to the candidate (7). Its additional normal factor \((1-h)^{-k/2-1}\) has norm \(e^{O(1)}\) on (11), while its monomial \(p^k\) only replaces \(P_*\) by \(P_*+|k|\) in (22). Both effects preserve (24); identifying the result with a specified part of the actual current remains conditional as above.

## Remaining lower normal current

The explicit family (7) controls every normal coefficient it induces at total subquadratic coefficient cost, for \(J_*=\Theta(N)\) long cycles. It is a proposed leading-residue subtraction beyond the proved \(j=1\) case. Its identification with the complete rank-\(N\) residue requires the shared-vertex mixed contacts left open in the companion note. No intermediate mixed source confluence is assumed to be absent.

Even after that identification, up to \(j-1\) lower normal coefficients would remain. Their block expression in (4) contains the complete rank-\(2j\) spectator current, including the normal dependence of its block average and its moving source specialization. The independent stratified polar theorem controls which compact pair restrictions determine the actual functionals, but does not yet bound their functional norms.

Independently, the [general binary-allocation theorem](macdonald-binary-cycle-normal-valuation-45.md) proves that every complete full-rank family \(1-p^Kqt^N=0\), \(0\le K\le N-2\), is normal-regular at even rank. Those \(N-1\) actual families can be removed from the full principal projection without a norm estimate. This includes every full-rank endpoint partner of the candidates above.

Intermediate partial-cycle partners can also contain same-divisor three-color contacts and branching unions. Completing those contacts and estimating the remaining lower-rank functional are open. Consequently (24) is a bound on the explicit growing-family candidate, not on the actual entire projected current or its source-holomorphic remainder. The independent-\(u\) coefficient problem also remains open.
