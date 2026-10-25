# Exact bridge from one marked current to two marks

Date: 2026-10-25. Batch 40, starting from baseline \(\texttt{60401a4}\). The actual \(X_1^2\) moment is not obtained by squaring the scalar first-marked weight \(W_N\), nor by iterating its forward one-box chain alone. Its exact kernel is
\[
\boxed{
V_N=\mathsf P W_N+W_N^2-\sum_iw_i^2,
\qquad
(\mathsf P f)(\nu)=\sum_iw_i(\nu)f(\nu+e_i).
}
\]
The additional term is the interference between the two orders of adding distinct boxes. It also equals the diagonal contribution of the off-diagonal part of the finite Macdonald operator \(\mathsf A_N\mathsf M\), where \(\mathsf M=p_1\) and \(\mathsf A_N\) is its finite-variable adjoint.

The missing term survives in a complete rank-two highest antipodal coefficient. Thus this is an obstruction to replacing the actual marked operator by either scalar shortcut, not merely a difference between individual Pieri terms. The unchanged polynomial filter has an exact representation inside the same normally ordered moment; no estimate of a separate filter multiplier is used.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the [complete one-box current](macdonald-first-marked-trace-38.md), [thermal Ward identity](macdonald-first-marked-ward-factorization-39.md), and [Macdonald insertion formula](slab.md#macdonald-insertion). The identities below are new deductions and await independent review.

## One-box weight and its forward chain

At generic Macdonald parameters \((p,t)\), set
\[
x_i=p^{\nu_i}t^{N-i},
\qquad
a(r)=\frac{(1-tr)(1-(p/t)r)}{(1-r)(1-pr)},
\]
\[
w_i(\nu)=\prod_{\ell\ne i}a(x_i/x_\ell),
\qquad
W_N(\nu)=\sum_iw_i(\nu).
\tag{1}
\]
Forbidden additions have zero weight. The exact finite-norm identity is
\[
w_i(\nu)
=c_i(\nu)^2\,
\frac{b_\nu}{b_{\nu+e_i}}\,
\frac{R_{N,\nu+e_i}}{R_{N,\nu}},
\qquad
p_1P_\nu=\sum_i c_i(\nu)P_{\nu+e_i}.
\tag{2}
\]
All squares are algebraic; no complex conjugation or positivity is implied.

The complete first insertion is
\[
\mathcal L_{N,(1)}
=H_N\sum_\nu u^{|\nu|}R_{N,\nu}W_N(\nu).
\tag{3}
\]
A natural forward-chain construction would use
\[
(\mathsf P W_N)(\nu)
=\sum_iw_i(\nu)W_N(\nu+e_i).
\tag{4}
\]
It sums the algebraic squares of individual two-step paths. It does not yet combine paths having the same final partition.

Define the actual two-box coefficient by
\[
p_1^2P_\nu=\sum_{|\kappa|-|\nu|=2}d_\nu^\kappa P_\kappa.
\]
Then the correct second-moment kernel is
\[
V_N(\nu)
=\sum_\kappa(d_\nu^\kappa)^2
\frac{b_\nu}{b_\kappa}
\frac{R_{N,\kappa}}{R_{N,\nu}},
\tag{5}
\]
and the complete gauge moment with \(X_1^2=p_1^2p_{-1}^2\) inserted is
\[
\boxed{
\mathcal L_{N,(1,1)}
=H_N\sum_\nu u^{|\nu|}R_{N,\nu}V_N(\nu).
}
\tag{6}
\]
Equations (3) and (6) are first identities in the original inside chamber and then meromorphic identities of the physically continued moments.

## The two-path identity

Fix \(i<j\), let
\[
r=\frac{x_i}{x_j},
\qquad
T_{ij}=\prod_{\ell\ne i,j}
a(x_i/x_\ell)a(x_j/x_\ell).
\tag{7}
\]
The elementary rational identity
\[
a\!\left(\frac1{pr}\right)=a(r),
\qquad
a(1/r)=a(r/p)
\tag{8}
\]
gives the squared weights of the two orders:
\[
\begin{aligned}
w_i(\nu)w_j(\nu+e_i)&=a(r)^2T_{ij},\\
w_j(\nu)w_i(\nu+e_j)&=a(r/p)^2T_{ij}.
\end{aligned}
\tag{9}
\]

The relative sign and the unsquared mixed product are fixed by the Pieri coefficients. Write
\[
A_{ij}=c_i(\nu)c_j(\nu+e_i),
\qquad
A_{ji}=c_j(\nu)c_i(\nu+e_j).
\]
Only the pair \(i,j\) changes when the order is exchanged. In the coefficient for adding to row \(j\), that pair contributes \(a(r/p)\) before row \(i\) is changed and \(a(r)\) afterward. The coefficient for adding to the upper row \(i\) is independent of the lower row \(j\). Hence
\[
\frac{A_{ij}}{A_{ji}}=\frac{a(r)}{a(r/p)}.
\tag{10}
\]
Combining (9)–(10) proves the rational identity
\[
A_{ij}A_{ji}
\frac{b_\nu}{b_{\nu+e_i+e_j}}
\frac{R_{N,\nu+e_i+e_j}}{R_{N,\nu}}
=a(r)a(r/p)T_{ij}
=w_i(\nu)w_j(\nu).
\tag{11}
\]
One may first work where every factor is nonzero. Meromorphic continuation gives (11) when a path becomes forbidden or a factor vanishes. In particular the mixed contribution is zero if only one ordering is allowed.

If both boxes are added to the same row, there is only one intermediate partition, so (4) already contains the full contribution. If the boxes are in distinct rows, the square of their **sum** contains the two path squares in (9) and twice the mixed term (11). Summing all possibilities gives
\[
\boxed{
V_N(\nu)
=(\mathsf P W_N)(\nu)
+2\sum_{i<j}w_i(\nu)w_j(\nu).
}
\tag{12}
\]
Equivalently,
\[
\boxed{
V_N
=\mathsf P W_N+W_N^2-\sum_iw_i^2.
}
\tag{13}
\]
This is exact at every rank. It contains neither an asymptotic approximation nor a wall specialization.

An alternative explicit expression for the distinct-row contribution is
\[
\bigl(a(r)+a(r/p)\bigr)^2T_{ij}.
\tag{14}
\]
Thus the exchange of the two paths is completed before the norm is taken. Replacing this expression by the sum of its two squares loses (11).

## Finite Macdonald operator

Let \(\mathcal H_N\) be the span of \(P_\nu\) with \(\ell(\nu)\le N\). The normalized finite-variable form is
\[
(P_\nu,P_\kappa)_N
=\delta_{\nu\kappa}\frac{R_{N,\nu}}{b_\nu}.
\tag{15}
\]
This form is nondegenerate at generic parameters. Let \(\mathsf R_N\) be diagonal with eigenvalues \(R_{N,\nu}\), let \(\mathsf M\) be multiplication by \(p_1\) in \(N\) variables, and let \(\mathsf A_N\) be its adjoint for (15). Relative to the stable Macdonald lowering operator,
\[
\boxed{
\mathsf A_N
=\mathsf R_N^{-1}
\left(\chi_1\frac{\partial}{\partial p_1}\right)
\mathsf R_N,
\qquad
\chi_1=\frac{1-p}{1-t}.
}
\tag{16}
\]
The lowering operator is restricted to the finite-row subspace; multiplication is the finite-variable multiplication. Formula (16) follows immediately by comparing the stable norm \(b_\nu^{-1}\) and the finite norm (15).

Let \(\Delta\) denote diagonal extraction in the Macdonald basis. Then
\[
W_N=\Delta(\mathsf A_N\mathsf M),
\qquad
V_N=\Delta(\mathsf A_N^2\mathsf M^2).
\tag{17}
\]
If \(\mathsf D_W\) denotes diagonal multiplication by \(W_N(\nu)\), then
\[
\mathsf P W_N=\Delta(\mathsf A_N\mathsf D_W\mathsf M).
\]
Consequently (12) has the exact operator meaning
\[
\boxed{
\Delta\!\left[
\mathsf A_N\operatorname{offdiag}(\mathsf A_N\mathsf M)\mathsf M
\right]
=2\sum_{i<j}w_iw_j.
}
\tag{18}
\]
The off-diagonal matrix elements of \(\mathsf A_N\mathsf M\) are therefore physically visible at the second mark. The scalar first-marked result cannot determine them by itself.

The general normal-order identity
\[
\mathsf A_N^2\mathsf M^2
=(\mathsf A_N\mathsf M)^2
+\mathsf A_N[\mathsf A_N,\mathsf M]\mathsf M
\tag{19}
\]
is compatible with (17)–(18). It identifies a legitimate commutator route to the next moment. Both its off-diagonal matrix contribution and its commutator contribution must remain until the complete diagonal trace is taken.

In this notation the actual thermal moment is
\[
\boxed{
\mathcal L_{N,(1,1)}
=H_N\operatorname{Tr}_{\mathcal H_N}
\left(u^{\mathsf L}\mathsf R_N\mathsf A_N^2\mathsf M^2\right),
}
\tag{20}
\]
where \(\mathsf L\) is homogeneous degree. This is the exact bridge to the normally ordered operator, not to a scalar Markov-chain approximation.

## Distinct-root current

Let
\[
F_\nu(z)=\frac{Q_\nu(tz)Q_\nu(pz/t)}
{zQ_\nu(z)Q_\nu(pz)},
\qquad
c(p,t)=\frac{t(p-1)}{(t-1)(p-t)}.
\]
At generic simple contents,
\[
w_i=c(p,t)\operatorname{Res}_{z=x_i}F_\nu(z)\,dz.
\]
The omitted term in (12) can therefore be retained as the exact two-current expression
\[
\boxed{
2\sum_{i<j}w_iw_j
=c(p,t)^2
\sum_{i\ne j}
\operatorname{Res}_{z=x_i}
\operatorname{Res}_{w=x_j}
F_\nu(z)F_\nu(w)\,dz\,dw.
}
\tag{21}
\]
The distinct-root restriction is part of (21). An unrestricted product of the two one-current contours would give \(W_N^2\) and would include the unwanted equal-root term \(\sum_iw_i^2\).

Identity (21), first proved for separated roots, determines its confluent meromorphic continuation. It retains the mixed derivatives generated at collisions. It does not justify taking separate absolute values of the residues or specializing a singular one-box basis before the complete sum.

## A complete low-degree obstruction

The [exact rational script](macdonald-second-marked-bridge-40.py) and [output](macdonald-second-marked-bridge-40.json) check two partitions at rank two. There is no rank scan.

At \(N=2\), \(p=1/2\), \(t=1/3\), the vacuum has
\[
W_2(\varnothing)=\frac45,
\qquad
V_2(\varnothing)=\frac{76}{55},
\qquad
W_2(\varnothing)^2=\frac{16}{25}.
\tag{22}
\]
Thus the diagonal-square shortcut fails already in the constant thermal coefficient.

For \(\nu=(1,0)\),
\[
w_1=\frac{51}{55},
\qquad
w_2=\frac45,
\qquad
V_2-\mathsf P W_2
=2w_1w_2=\frac{408}{275}\ne0.
\tag{23}
\]
This is the lowest thermal degree at which the two allowed orderings interfere. Multiplication by \(R_{2,(1)}=16/15\) shows that the coefficient of \(u\) in the complete thermal difference is \(H_2\,2176/1375\), so the difference does not disappear when the degree-one thermal sum is performed.

The same obstruction survives at the antipodal wall \(t_0=-2\), \(h=1-p^2t^2\):
\[
\begin{array}{c|c|c|c}
\nu&W_2&V_2&\mathsf P W_2\\ \hline
(0,0)&-1/4&1/8&1/8\\
(1,0)&-1/2&1/4&1/8 .
\end{array}
\tag{24}
\]
Here \(\lim_{h\to0}hH_2=1/9\), \(R_{2,(1)}=-3/2\), and \(\chi_1(t_0)=1/6\). Therefore the diagonal-square shortcut misses \(1/144\) in the complete highest vacuum moment, while the forward-chain shortcut misses
\[
\boxed{
[u]\lim_{h\to0}h
\left(
\mathcal L_{2,(1,1)}
-H_2\sum_\nu u^{|\nu|}R_{2,\nu}(\mathsf P W_2)(\nu)
\right)
=-\frac1{48}.
}
\tag{25}
\]
After the source normalization \(1/(2!\chi_1^2)\), the latter discrepancy is \(-3/8\). There is only one partition of thermal degree one, so (25) is a completed coefficient statement. No separate-polar-family subtraction enters it.

## Original filter inside the normal ordering

Let the prescribed polynomial filter be expanded exactly as
\[
F_N(X_1)
=\sum_{s=0}^{K_N}\beta_{N,s}\frac{X_1^s}{N^{2s}},
\qquad
X_1=p_1p_{-1}.
\tag{26}
\]
The degree, threshold, coefficients, and normalization are unchanged.

Let \(\mathsf F_N\) be compression of multiplication by \(F_N\) to \(\mathcal H_N\) using the finite form (15). Adjointness gives, for all polynomial \(f,g\),
\[
(f,\mathsf A_N^s\mathsf M^s g)_N
=(\mathsf M^s f,\mathsf M^s g)_N
=(f,X_1^s g)_N.
\]
Hence
\[
\boxed{
\mathsf F_N
=\sum_{s=0}^{K_N}
\frac{\beta_{N,s}}{N^{2s}}\mathsf A_N^s\mathsf M^s.
}
\tag{27}
\]
In general this is not the polynomial obtained by substituting \(\mathsf A_N\mathsf M\) for \(X_1\): the difference already appears in (19).

The complete filtered second moment is exactly
\[
\begin{aligned}
\mathcal L_{N,F,(1,1)}
&=H_N\operatorname{Tr}\left(
u^{\mathsf L}\mathsf R_N
\mathsf A_N^2\mathsf F_N\mathsf M^2
\right)\\
&=
H_N\sum_{s=0}^{K_N}\frac{\beta_{N,s}}{N^{2s}}
\operatorname{Tr}\left(
u^{\mathsf L}\mathsf R_N
\mathsf A_N^{s+2}\mathsf M^{s+2}
\right).
\end{aligned}
\tag{28}
\]
Thus the filter remains inside the full normally ordered matrix moment. Equation (28) is an exact identity, not a subquadratic norm estimate. It does not replace the filter by a harmless scalar or remove the need for the cancellations among its terms.

## Physical source and original group

The marked moment considered here is the coefficient of the square of an independent first-mode source:
\[
[a_1^2]\,
\exp\!\left(\frac{a_1X_1}{\chi_1}\right)
=\frac{X_1^2}{2!\chi_1^2}.
\tag{29}
\]
The physical coefficient of \(z^2\) also contains a mode-two insertion and the higher terms in the physical \(B_1\). Equations (12)–(29) identify an exact component required by that coefficient; they are not by themselves a full second-transverse formula.

For the original \(SU(N)\) theory, use \(X_1^{SU}=X_1-1\). On the face, with the complete physical abelian factor,
\[
\mathcal L^{SU}_{N,F,(1,1)}
=
\frac{
\mathcal L^U_{N,F,(1,1)}
-2\mathcal L^U_{N,F,(1)}
+\mathcal L^U_{N,F,\varnothing}
}{
I_1^U(t,u,0;p)
}.
\tag{30}
\]
The original filter is the same \(F_N\) in every numerator term. Equation (30) is first an identity in the defining chamber \(|t|,|u|,|z|,|p|,|tuz/p|<1\), or its positive physical grading, before scalar continuation. For the unrestricted source and lower normal coefficients, the complete \(h\)-dependent abelian factor must remain inside the coefficient extraction. No isolated exterior \(U(N)\) current is transferred to the original \(SU(N)\) chamber here.

The second-mark identity supplies the missing off-diagonal bridge. Bounding a macroscopic marked series still requires a completed operator or current estimate that preserves this term and its higher-order analogues.


The companion [actual marked-residue recursion](macdonald-marked-residue-recursion-40.md) now supplies the all-mark operator bridge, retaining the complete normal-ordered physical moments and original filters. Its finite marked-count reduction complements the spectral identities here; a uniform bound as the number of marks grows with rank remains unproved.
