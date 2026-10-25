# Collective thermal inverse and its finite-window obstruction

Date: 2026-10-25. Batch 41, starting from baseline \(\texttt{05dc3aa}\). The thermal inverse in the actual marked-moment recursion has an exact nonperturbative resummation: on a complete raising block it depends only on the ratio of its endpoint thermal weights. It must remain a collective block factor. Replacing it by independent one-edge inverses changes the operator.

There is a sharp obstruction to estimating that block inverse separately. At the entropy nome scale, a nonzero matrix entry supported on homogeneous degrees \(O(N^2)\), with a growing number \(r_N\asymp N\) of marks, already has positive quadratic pressure in a source window of degree \(O(N^2)\). Its full source series also has a spurious pole strictly inside the unit disk. These losses cancel in the exact commutator trace. They are not lower bounds for a physical moment or for either original filtered current.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The input is the exact [actual marked-moment recursion](macdonald-marked-residue-recursion-40.md). All deductions below are algebraic or follow from an explicit Riemann sum; no numerical rank scan or independent review was performed.

## Endpoint resummation

Retain the finite Macdonald operators and notation from batch 40. A multiplicative spectral insertion gives the diagonal thermal weight

\[
\mathsf T_\phi P_\nu=w_\nu P_\nu,
\qquad
w_\nu=u^{|\nu|}R_\nu\Phi_\nu,
\qquad
\Phi_\nu=\prod_i\phi(p^{\nu_i}t^{N-i}).
\tag{1}
\]

Let \(\mathsf X\) be any complete raising block of degree \(r\ge1\). In particular, \(\mathsf X=\mathsf M^r\) is the actual repeated first-mode multiplication, with all paths having the same endpoint already summed. The batch-40 inverse is

\[
\mathsf B_{\phi,\mathsf X}
=\sum_{n\ge0}\operatorname{Ad}_{\mathsf T_\phi}^{\,n}(\mathsf X).
\]

Since \(|\kappa|-|\nu|=r\) on its support,

\[
\boxed{
(\mathsf B_{\phi,\mathsf X})_{\kappa\nu}
=
\frac{\mathsf X_{\kappa\nu}}
{1-u^rR_\kappa\Phi_\kappa/(R_\nu\Phi_\nu)}.
}
\tag{2}
\]

Equation (2) is first a formal source series and then a rational identity. It follows directly from
\((\operatorname{Ad}_{\mathsf T_\phi}^{\,n}\mathsf X)_{\kappa\nu}
=(w_\kappa/w_\nu)^n\mathsf X_{\kappa\nu}\).
In particular, the multiplier is the same for every raising path with these endpoints.

For one edge with lower content \(x\), its ratio is

\[
\frac{w_{\nu+e_i}}{w_\nu}
=u\,\frac{1-tx}{1-px}\frac{\phi(px)}{\phi(x)}.
\]

Products of these ratios telescope along a path to the endpoint ratio in (2). The inverse of that product is not the product of the inverses of the individual edge denominators. The common geometric-series index in batch 40 is therefore essential.

## Why the apparent pole cancels in the trace

For a degree-\(r\) lowering block \(\mathsf Y\), the exact identity is

\[
\operatorname{Tr}(\mathsf T_\phi\mathsf Y\mathsf X)
=\operatorname{Tr}\bigl(\mathsf T_\phi
[\mathsf Y,\mathsf B_{\phi,\mathsf X}]\bigr).
\tag{3}
\]

For every endpoint pair, the two terms on the right combine as

\[
\begin{aligned}
&w_\nu\mathsf Y_{\nu\kappa}
(\mathsf B_{\phi,\mathsf X})_{\kappa\nu}
-w_\kappa
(\mathsf B_{\phi,\mathsf X})_{\kappa\nu}
\mathsf Y_{\nu\kappa}\\
&\qquad=
\frac{w_\nu-w_\kappa}{1-w_\kappa/w_\nu}
\mathsf Y_{\nu\kappa}\mathsf X_{\kappa\nu}
=w_\nu\mathsf Y_{\nu\kappa}\mathsf X_{\kappa\nu}.
\end{aligned}
\tag{4}
\]

Thus every pole in (2) is removable in this paired expression, with no positivity assumption. Equation (4) includes the full path amplitude \(\mathsf X_{\kappa\nu}\); it neither drops the cross paths nor replaces the complete moment by a scalar forward chain.

The Cartan-residue expansion of batch 40 redistributes this cancellation among residue branches. Summing those branches after an absolute-value bound would generally lose it. Formula (4) explains why a norm of \(\mathsf B\) alone is a stronger requirement than the physical trace needs.

## A nonzero matrix entry in the relevant degree range

Fix \(a\ge1\), \(\beta>0\), \(b>0\), and let \(N\) run through odd integers. Set

\[
p_N=e^{-\beta/N},
\qquad
t_N=-p_N^{-a},
\qquad
d_N=a(N-1)+\lceil bN\rceil.
\tag{5}
\]

Use the rectangular starting partition

\[
\nu^{(N)}=(d_N^N),
\qquad
\kappa^{(N)}=(d_N+r_N,d_N,\ldots,d_N).
\tag{6}
\]

Both have degree \(O(N^2)\) whenever \(r_N=O(N^2)\). Every path from \(\nu^{(N)}\) to \(\kappa^{(N)}\) raises only the top row. Its one-box Pieri coefficient is one, so

\[
(\mathsf M^{r_N})_{\kappa^{(N)},\nu^{(N)}}=1.
\tag{7}
\]

Odd rank makes the top-row wall content positive:

\[
x_N=p_N^{d_N}t_N^{N-1}
=p_N^{\lceil bN\rceil}\longrightarrow x=e^{-\beta b}\in(0,1).
\]

The endpoint norm ratio is the finite positive product

\[
\boxed{
Q_N:=
\frac{R_{\kappa^{(N)}}}{R_{\nu^{(N)}}}
=
\frac{(-p_N^{-a}x_N;p_N)_{r_N}}
{(p_Nx_N;p_N)_{r_N}}
=\prod_{k=0}^{r_N-1}
\frac{1+p_N^{k-a}x_N}{1-p_N^{k+1}x_N}>1.
}
\tag{8}
\]

The ratio in (8) is obtained before specialization by canceling the common finite products. It remains regular at the wall even if either individual finite norm has a zero or pole there. Consequently the corresponding meromorphically continued entry of the collective inverse is exactly

\[
\boxed{
B_N(u)=\frac1{1-u^{r_N}Q_N}.
}
\tag{9}
\]

No limiting Macdonald eigenbasis norm is assumed in (9); it is one explicitly nonzero rational matrix entry of the generic operator.

## Growing linear mark count

Take \(r_N=\lfloor\gamma N\rfloor\), with \(\gamma>0\). The logarithm in (8) is a Riemann sum, uniformly away from its denominator zero because \(x<1\):

\[
\frac1N\log Q_N\longrightarrow
C_{\beta,b,\gamma}
:=
\int_0^\gamma
\log\frac{1+e^{-\beta(b+y)}}{1-e^{-\beta(b+y)}}\,dy
>0.
\tag{10}
\]

The order-one shift \(a\) has no effect on this limit. Thus the positive pole of (9) satisfies

\[
\boxed{
u_{*,N}=Q_N^{-1/r_N}
\longrightarrow
\exp\!\left(-\frac{C_{\beta,b,\gamma}}{\gamma}\right)<1.
}
\tag{11}
\]

For large rank it lies strictly inside the source radius
\(U_N=p_N^{a+1}\), which approaches one. Hence the complete inverse cannot be bounded as a holomorphic operator on that disk, even after restricting its input and output to quadratic homogeneous degree.

The obstruction survives the actual finite source window. For \(\ell>0\), truncate the geometric series at \(M_N=\lfloor\ell N^2\rfloor\):

\[
B_N^{[M_N]}(u)
=\sum_{0\le n\le M_N/r_N}Q_N^n u^{r_Nn}.
\tag{12}
\]

All coefficients are positive at (5), so its coefficient norm on radius \(U_N\) is exactly the displayed sum evaluated there. The largest term dominates up to a factor \(1+M_N/r_N=O(N)\). Since \(\log U_N=O(1/N)\), equations (10)–(12) give

\[
\boxed{
\lim_{N\to\infty}
\frac1{N^2}
\log\|B_N^{[M_N]}\|_{u,U_N}
=
\frac{\ell}{\gamma}C_{\beta,b,\gamma}>0.
}
\tag{13}
\]

Including the ordinary thermal factor \(u^{|\nu^{(N)}|}\) changes this logarithm by only \(O(N)\). The total source degree is still at most
\((a+b+\ell+o(1))N^2\). Thus (13) is not caused by an infinite-degree test vector or by leaving a bounded intensive-charge window.

Every coefficient norm that dominates evaluation of this matrix entry inherits the obstruction. Equation (13) does not assert that a separately normalized physical current entry has that size: the factors and the paired commutator in (4) have deliberately not been replaced by such a norm.

## Quadratic mark count does not remove the intermediate obstruction

For comparison, take \(r_N=\lfloor\kappa N^2\rfloor\), \(\kappa>0\). Then

\[
\frac1N\log Q_N\longrightarrow
C_{\beta,b,\infty}
=\int_0^\infty
\log\frac{1+e^{-\beta(b+y)}}{1-e^{-\beta(b+y)}}\,dy,
\tag{14}
\]

\[
0<C_{\beta,b,\infty}
\le\frac{\pi^2}{4\beta}.
\]

The upper bound follows by expanding the logarithm into its positive odd-power series and integrating; equality is approached as \(b\downarrow0\).
Now

\[
\log u_{*,N}
=-\frac{C_{\beta,b,\infty}}{\kappa N}+o(N^{-1}).
\tag{15}
\]

For \(\kappa<C_{\beta,b,\infty}/((a+1)\beta)\), this pole is again inside \(U_N\) for all sufficiently large rank. However, a source window \(M_N=O(N^2)\) retains only \(O(1)\) terms of this particular geometric series, so its truncated logarithmic cost is merely \(O(N)\).

This distinction matters. The quadratic mark count by itself does not force a large truncated inverse norm. The actual terminating recursion passes through the growing intermediate scale \(r_N\asymp N\), where (13) does force a positive quadratic loss if the inverse is bounded independently. A proof for \(O(N^2)\) marks cannot bypass those levels by assigning every inverse a subquadratic majorant.

## Consequence for the source estimate

The endpoint form (2) is a genuine resummation of all thermal translates of a complete raising block. It removes an artificial enumeration of separate path denominators and keeps the cross-path amplitude intact. Its poles also locate exactly where the two thermal orientations must remain paired.

The original filter remains the signed combination

\[
\mathcal L_{N,F,(1^r)}
=\sum_{s=0}^{K_N}
\frac{\beta_{N,s}}{N^{2s}}
\mathcal L_{N,(1^{r+s})}.
\tag{16}
\]

Neither (13) nor (15) is a lower bound for (16), and neither changes its threshold or coefficients. The completed contact residues and the original \(SU(N)\) abelian subtraction are still applied before a physical coefficient estimate is made.

The [Gaussian symbol theorem](macdonald-binomial-gaussian-symbol-41.md) supplies a complementary resummation of the unchanged filter, and the [damped coherent formulation](macdonald-damped-coherent-current-41.md) states a finite, fully continued sufficient norm. Its Haar benchmark shows that even that square-sum norm can discard useful cross-mark cancellation. Together these results isolate the remaining requirement: estimate the joint signed contraction, rather than the thermal inverse, the filter symbol, or the moment square sum separately. No uniform physical source bound or entropy conclusion is claimed here.
