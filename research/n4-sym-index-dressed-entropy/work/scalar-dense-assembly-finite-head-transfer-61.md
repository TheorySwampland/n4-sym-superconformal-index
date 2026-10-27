# Finite-head transfer for the complete signed assembly

Date: 2026-10-27. Batch 61. The complete original four-source numerator, including every dense short-string composition, has an exact finite-fermion representation through transverse degree \(K\). Its scalar coefficient norm is bounded by the coefficient norm of one explicitly defined signed operator on the first \(K\) fermion levels, multiplied by
\[
R_N^{(N+2)K}(2K+1)^N
=\exp[O_{\kappa,C_0}(N\log(N+1))]
\qquad(K\le C_0N^2).
\tag{1}
\]
The scalar transfer is therefore subquadratic. The remaining estimate concerns the collective physical operator itself. No bound for that operator at growing \(K\) is claimed.

This representation is obtained on the original interior scalar domain and then continued as a polynomial at each transverse coefficient. It consequently includes the entire prescribed signed string sum, with its original normalization. It does not select a sparse subfamily or divide by a source-completed vacuum.

## Original numerator and fermion trace

Keep the physical relation and source
\[
\begin{gathered}
q=xuv/p,\qquad
h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)},\\
g=(1-x)h,\qquad f=x+g,\qquad
H(x^d u^b v^c p^e)=b+c+e .
\end{gathered}
\tag{2}
\]
Every monomial of \(h\) has strictly positive \(H\). Adams operations act on all original variables, including \(q=xuv/p\); write \(h_m=h(x^m,u^m,v^m,p^m)\).

The scalar-normalized SU numerator is
\[
\mathscr P_N
=\left[\prod_{j=2}^N(1-x^j)\right]\mathcal I_{SU(N)}
=(x;x)_N\operatorname{PE}[-g]\,\mathcal I_{U(N)}.
\tag{3}
\]
Indeed \(\mathcal I_{SU(N)}=\operatorname{PE}[-f]\mathcal I_{U(N)}\) and \(\operatorname{PE}[-x]=1-x\). Formula (3) fixes the SU subtraction without introducing a separate subtraction for any string.

Let \(\mathcal H=\ell^2(\mathbb Z_{\ge0})\), let \(S e_j=e_{j+1}\), and use the fermionic space \(\bigwedge^N\mathcal H\). Set
\[
\mathsf H=d\Gamma(\operatorname{diag}(0,1,2,\ldots)),\qquad
A_m=d\Gamma(S^m),\qquad
E_N=N(N-1)/2.
\tag{4}
\]
The scalar partition function is
\[
Z_N^{\mathrm F}(x)
=\operatorname{Tr}_{\wedge^N\mathcal H}x^{\mathsf H}
=\frac{x^{E_N}}{(x;x)_N},
\qquad |x|<1.
\tag{5}
\]
For an operator \(O\), write its normalized canonical trace as
\[
\langle O\rangle_{N,x}
=(x;x)_N x^{-E_N}
\operatorname{Tr}_{\wedge^N\mathcal H}(x^{\mathsf H}O).
\tag{6}
\]

For a finite multiindex \(\nu=(\nu_1,\nu_2,\ldots)\), define
\[
D(\nu)=\sum_{m\ge1}m\nu_m,\qquad
z_\nu=\prod_{m\ge1}m^{\nu_m}\nu_m!,\qquad
h_\nu=\prod_m h_m^{\nu_m},
\]
\[
B_\nu=\prod_m(A_m^*)^{\nu_m},\qquad
A_\nu=\prod_m A_m^{\nu_m}.
\tag{7}
\]
The \(A_m\) commute, as do their adjoints.

The scalar Cauchy determinant expands into Slater states with occupied levels \(0\le k_1<\cdots<k_N\), weighted by \(x^{\sum_i k_i}\). Multiplication of an alternant by \(p_m(W)\) raises one occupied level by \(m\), with the reordering sign prescribed by the exterior power. Its matrix is \(A_m\). Taking the torus inner product after all positive multiplications therefore gives the exact insertion trace \(B_\nu A_\nu\).

Expanding the complete physical source on the original interior contour yields
\[
\boxed{
\mathscr P_N
=\operatorname{PE}[-g]\sum_\nu
\frac{h_\nu}{z_\nu}
\left[\prod_m(1-x^m)^{\nu_m}\right]
\langle B_\nu A_\nu\rangle_{N,x}.
}
\tag{8}
\]
This is coefficientwise finite at each original transverse degree. No restriction on \(D(\nu)\) independent of \(N\) is used.

## Scalar cancellation before a norm

Define commuting derivations and the resulting operator
\[
\delta_m(B)=[B,A_m],\qquad
C_\nu=\left(\prod_m\delta_m^{\nu_m}\right)B_\nu.
\tag{9}
\]
The commutator is formed on the infinite unilateral shift. The relation
\(x^{\mathsf H}A_m=x^m A_m x^{\mathsf H}\), cyclicity of the trace, and commutativity of the positive currents give
\[
\boxed{
\left[\prod_m(1-x^m)^{\nu_m}\right]
\operatorname{Tr}(x^{\mathsf H}B_\nu A_\nu)
=\operatorname{Tr}(x^{\mathsf H}C_\nu).
}
\tag{10}
\]
At fixed \(N\), all currents in (10) are bounded, and \(x^{\mathsf H}\) is trace class for \(|x|<1\). Thus the cyclic operations are justified there. Their continuation below uses a finite polynomial identity.

The detailed support argument is given in the [companion trace note](scalar-full-source-finite-rank-trace-61.md). Its useful conclusion is that the diagonal of \(C_\nu\) depends only on the occupied levels below \(D(\nu)\). Here is the mechanism. Expand the derivations across the lowering factors. A lowering factor \(d\Gamma(S^{*r})\) hit by positive currents of total shift \(s\) becomes a one-body current whose input support lies below \(r\) and whose output support lies below \(s\). Both are at most \(D(\nu)\). Unhit factors only lower levels. A particle initially above this head cannot be lowered and then restored in a diagonal return, since every positive move ends inside the head. Removing those tail moves consequently preserves every diagonal entry.

For \(L\ge D(\nu)\), let \(C_\nu^{[L]}\) be the compression of the already formed \(C_\nu\) to the full fermionic space
\[
\mathcal F_L=\bigoplus_{\ell=0}^L\bigwedge^\ell\mathbb C^L,
\]
with vacuum in all levels \(j\ge L\). Then, for every finite occupied set \(T\),
\[
\boxed{
\langle T|C_\nu|T\rangle
=\langle T\cap\{0,\ldots,L-1\}|
C_\nu^{[L]}
|T\cap\{0,\ldots,L-1\}\rangle.
}
\tag{11}
\]
This assertion is about the diagonal needed by the canonical trace. It does not assert an operator identity on tail-changing matrix elements.

The order of operations matters. For example,
\[
[A_1^*,A_1]=d\Gamma(|e_0\rangle\langle e_0|).
\tag{12}
\]
Replacing \(S\) by a finite shift before taking this commutator would introduce the false upper-edge term \(-d\Gamma(|e_{L-1}\rangle\langle e_{L-1}|)\). Equations (9)–(11) form the infinite commutator first and compress afterward.

## Exact scalar polynomial for a finite head

Let \(O\) preserve particle number on \(\mathcal F_L\), and write \(o_S=\langle S|O|S\rangle\) for \(S\subset\{0,\ldots,L-1\}\). Embed it with the identity on the tail. The tail with \(N-\ell\) particles has partition function
\[
\frac{x^{L(N-\ell)+E_{N-\ell}}}{(x;x)_{N-\ell}},
\qquad \ell=|S|\le N.
\]
Consequently its normalized canonical trace is the finite polynomial
\[
\boxed{
\Phi_{N,L}(O;x)
=\sum_{\substack{S\subset\{0,\ldots,L-1\}\\|S|\le N}}
o_S\,x^{e_N(S)}
\prod_{j=N-|S|+1}^N(1-x^j),
}
\tag{13}
\]
where
\[
e_N(S)=\sum_{j\in S}j+L(N-|S|)+E_{N-|S|}-E_N.
\tag{14}
\]
Empty products have value one. This includes \(L=0\), for which \(\Phi_{N,0}(I;x)=1\).

For \(\ell=|S|\), the minimum and maximum sums of occupied head levels imply
\[
(N-\ell)(L-\ell)\le e_N(S)\le N(L-\ell).
\tag{15}
\]
In particular, all exponents in (13) are nonnegative. The degree of each complete summand satisfies
\[
e_N(S)+\sum_{j=N-\ell+1}^Nj
\le NL-E_\ell\le NL.
\tag{16}
\]
Thus \(\Phi_{N,L}\) is polynomial throughout the scalar plane, including every scalar root. Equations (13)–(16) perform the scalar vacuum cancellation explicitly; they leave no normalization zero in a denominator.

For \(R\ge1\), use \(\|F\|_R=\sum_d|[x^d]F|R^d\), and take the operator norm on particle sectors \(\ell\le\min(N,L)\). Since \(|o_S|\le\|O\|_{\mathrm{op}}\), (13)–(16) give
\[
\boxed{
\begin{aligned}
\|\Phi_{N,L}(O;\cdot)\|_R
&\le R^{NL}
\left[\sum_{\ell=0}^{\min(N,L)}
2^\ell\binom L\ell\right]\|O\|_{\mathrm{op}}\\
&\le R^{NL}(2L+1)^N\|O\|_{\mathrm{op}}.
\end{aligned}
}
\tag{17}
\]
For the last inequality, bound \(\binom L\ell\le L^\ell\) and then compare the resulting sum with \((1+2L)^N\). The same estimate applies coefficientwise to a source-dependent operator after equal original monomials have been grouped.

## Complete physical operator

Let \([\cdot]_{\le K}\) mean truncation in the original grading \(H\). Define the finite signed operator
\[
\boxed{
\mathcal O_{h,K}(x,u,v,p)
=\left[
\operatorname{PE}[-(1-x)h]\,
\sum_{D(\nu)\le K}\frac{h_\nu}{z_\nu}C_\nu^{[K]}
\right]_{\le K}.
}
\tag{18}
\]
Every source order relevant through \(H=K\) occurs in (18). The signs of \(h\), its derivative descendants, the relation \(q=xuv/p\), and the SU factor are retained before taking any coefficient norm.

Combining (8), (10), (11), and (13) proves the central identity
\[
\boxed{
[\mathscr P_N]_{\le K}
=\Phi_{N,K}(\mathcal O_{h,K};x).
}
\tag{19}
\]
It first follows for \(|x|<1\). Its right side is a polynomial in \(x\) at each transverse coefficient, so it gives the exact continuation. In particular, by the [global scalar-string identity](scalar-chain-continuation.md),
\[
[\mathscr P_N]_{\le K}
=\left[\sum_{\lambda\vdash N}\mathscr J_{N;\lambda}\right]_{\le K}.
\tag{20}
\]
Thus (19) includes every dense short-string partition, its determinant, its continuation sign, its multiplicity, and its full source interactions. These are summed before the norm (17) is applied.

As a normalization example, \(C_{\nu_1=1}=d\Gamma(|e_0\rangle\langle e_0|)\), so its canonical polynomial is \(1-x^N\). The SU factor in (18) subtracts \(1-x\) at the first coefficient of a surviving source \(h=u\). The complete normalized coefficient is therefore \(x-x^N\), with the SU subtraction present exactly once.

For an operator series, define
\[
\|\mathcal O\|^{\mathrm{op}}_{R;\le K}
=\sum_{\substack{d,\beta\\0\le H(\beta)\le K}}
R^d\left\|[x^d u^{\beta_1}v^{\beta_2}p^{\beta_3}]
\mathcal O\right\|_{\mathrm{op}}.
\tag{21}
\]
The coefficients are grouped in the original variables before this norm. The transfer theorem is
\[
\boxed{
\|[\mathscr P_N]_{\le K}\|_R
\le R^{NK}(2K+1)^N
\|\mathcal O_{h,K}\|^{\mathrm{op}}_{R;\le K}.
}
\tag{22}
\]
The notation on the left includes the coefficient sum over all original transverse monomials through \(K\), as on the right.

An \(h\)-monomial of transverse degree \(j\) has intrinsic scalar degree at most \(j\). The SU factor has intrinsic scalar degree at most twice its transverse degree. Hence every scalar power in (18) is nonnegative and at most \(2K\), yielding
\[
\boxed{
\|[\mathscr P_N]_{\le K}\|_{R_N}
\le
R_N^{(N+2)K}(2K+1)^N
\|\mathcal O_{h,K}\|^{\mathrm{op}}_{1;\le K}.
}
\tag{23}
\]
For \(R_N=e^{\kappa/N^2}\) and \(K\le C_0N^2\), the first two factors give exactly the subquadratic transfer cost (1). Formula (23) retains every scalar coefficient. It is uniform in scalar phase and therefore includes the original fifth-root regulator.

## A nontrivial signed operator remains

The real-\(y\) Wick domination in the companion note concerns a normalized thermal average. It does not give a coefficientwise bound of one for the finite-head operator. A concrete example already occurs at \(D=5\).

Take \(\nu_1=5\), all other \(\nu_m=0\), and the occupied head set \(S_0=\{0,2,3,4\}\). Write \(A=A_1\). The binomial commutator formula gives
\[
\langle S_0|C_\nu|S_0\rangle
=\sum_{j=0}^5(-1)^j\binom5j
\langle S_0|A^j(A^*)^5A^{5-j}|S_0\rangle.
\tag{24}
\]
The six unsigned matrix elements are
\[
\begin{array}{c|rrrrrr}
j&0&1&2&3&4&5\\ \hline
\langle S_0|A^j(A^*)^5A^{5-j}|S_0\rangle
&694&339&104&19&0&0 .
\end{array}
\tag{25}
\]
They can be obtained by successive adjacent occupation hops: an upward hop replaces an occupied \(r\) by an unoccupied \(r+1\); a downward hop reverses this, with \(r-1\ge0\). Each allowed adjacent hop has coefficient one. There is no artificial upper boundary. The [bounded exact calculation](scalar-finite-head-commutator-61.py) records this recurrence.

Thus
\[
\boxed{
\langle S_0|C_\nu/5!|S_0\rangle
=\frac{694-1695+1040-190}{120}
=-\frac{151}{120}.
}
\tag{26}
\]
The operator norm is at least \(151/120>1\). This is a finite algebraic obstruction to transferring the real-\(y\) coefficient bound directly to individual operator coefficients. It is not an asymptotic lower bound or an entropy counterexample.

## Remaining estimate

Equation (23) isolates a concrete dense-assembly problem:
\[
\boxed{\qquad
\|\mathcal O_{h,K}\|^{\mathrm{op}}_{1;\le K},
\qquad K=O(N^2),
\quad\text{on particle sectors at most }N.
\qquad}
\tag{27}
\]
The operator must be formed with the complete original signed source before taking its coefficient norm. Bounding individual lowerers, separate commutators, or separate source descendants can destroy the cancellations now concentrated in (18).

No estimate with the required quadratic rate for (27) has been established. The real-positive scalar theorem does not settle its complex scalar coefficient norm, and (26) excludes one simple extension of that theorem. Conversely, the scalar transfer and the continuation of the entire composition sum are exact and do not need an additional spectral-vacuum estimate.

The resulting polynomial may still have degree \(O(NK)\), which is cubic when \(K=O(N^2)\). Equation (23) therefore supplies no quadratic scalar-support or scalar-capture theorem. It removes the scalar transfer cost from the remaining full-source signed estimate while preserving that separate localization question.
