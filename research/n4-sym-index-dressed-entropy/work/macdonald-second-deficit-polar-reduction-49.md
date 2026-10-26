# Complete polar reduction at the second deficit

Date: 2026-10-27. Batch 49, starting from 2c8e695. At terminating depth one and every even rank, the complete coefficient two orders below the highest pole reduces to the rank-four finite part and the rank-two normal coefficients of orders zero and one. This identity retains the full physical source and holds separately for the physical unitary and special-unitary currents.

Only insertions \(f(X_N)\) with \(f(0)=0\) are required. This includes the original central filter and every positive first-mode mark at their complete prescribed degree. The newly differentiated paired-color dressing cancels from the final formula. No additional functional on a growing set of pair centers remains.

The [entry](../ENTRY.md) was reread in full and the style-markdown skill is used. Inputs are the complete continued [cycle split](macdonald-zero-depth-carrier-bound-46.md), the [sparse paired dressing identity](macdonald-paired-color-defect-47.md), and the actual [first-deficit reduction](macdonald-near-highest-signed-carrier-48.md). The coefficient corollary uses the companion [fixed-rank signed-window theorem](macdonald-fixed-rank-signed-window-bound-49.md). No numerical computation, old calculation, scan, or independent review is used.

## Actual current and core

Fix

\[
N=2m\ge6,\qquad t=-p^{-1}s,\qquad u=p^2,
\qquad h=1-s^2,\qquad q=-sz,\qquad 0<|p|<1.
\tag{1}
\]

For \(\star=U,SU\), use the full physical current and define

\[
\mathcal L^\star_{N,j}(f;p,z)
=[h^{-j}]\mathcal I_N^\star[f(X_N)],
\qquad X_N=p_1(Z)p_{-1}(Z),
\]

\[
J^\star_{r,b}(f;p,z)
=[h^b]\mathcal I_r^\star[f(X_r)].
\tag{2}
\]

All these coefficients mean continuation from the defining chamber. The complete source \(z\) is retained coefficientwise. Assume throughout that \(f\) is a finite polynomial and \(f(0)=0\).

The rank-two current is then holomorphic at \(h=0\). The rank-four current has pole order at most one, so \(J_{4,0}\) is its actual finite Laurent coefficient. In particular, it is not a separately prescribed compact-contour integral.

Set

\[
a_N=\frac{p^{N^2-16}}{2^{m-2}(m-2)!},\qquad
b_N=\frac{p^{N^2-4}}{2^{m-1}(m-1)!},\qquad
c_N=\frac{p^{N^2-4}}{2^m(m-3)!}.
\tag{3}
\]

The exact additional polar-order identity is

\[
\boxed{
\mathcal L^\star_{N,m-2}(f)
=a_NJ^\star_{4,0}(f)
-(m-2)b_NJ^\star_{2,1}(f)
+c_NJ^\star_{2,0}(f),
\qquad \star=U,SU.
}
\tag{4}
\]

The source, nome, insertion, and physical normalization on each core are the same as on the left. The powers \(p^{N^2-16}\) and \(p^{N^2-4}\) are kept as exact Laurent translations. Formula (4) is valid at arbitrary prescribed finite degree of \(f\).

## Completed regular cycle

Write the full unitary current in the face Cauchy representation

\[
\mathcal I_N^U[F]
=\frac{(-s)^{-\binom N2}}{N!}
\sum_{\sigma\in S_N}\operatorname{sgn}(\sigma)
\operatorname{CT}_{\rm phys}
\left[
F\,\mathcal W_N(h,p,z;Z)
\prod_i(1+sZ_i/Z_{\sigma(i)})^{-1}
\right].
\tag{5}
\]

Here \(\mathcal W_N\) contains the complete depth-one relative factor and the complete Schur relative source. At each fixed source degree its extra zero-source denominator edges have positive color.

For every even cycle \(C\) of length \(L\), use the exact operator split

\[
\mathcal P_C(s)
=\frac{\mathcal D_C}{1-s^L}+\mathcal H_C(s).
\tag{6}
\]

The operator \(\mathcal D_C\) evaluates the cycle on its alternating alphabet and takes the center constant term. The remainder is regular in that cycle parameter after continuation. Odd cycles are already regular.

As in the first-deficit proof, this statement can be made with independent parameters for the even zero-color cycles. The directed-flow denominator has one resonant factor for each such cycle. Every simple cycle containing a positive-color edge is nonresonant at the wall. Its alternating residue is the exact \(\mathcal D_C\) evaluation, first in a convergent Fourier chamber and then by rational continuation. Removing those residues gives a jointly regular remainder before the cycle parameters are set equal to the physical \(s\). Thus (6) includes the connected colored contacts.

For a fixed rank \(n\), define the regular core operator \(\mathfrak C_n(h)\) by replacing every even cycle in its Cauchy permutation expansion by \(\mathcal H_C(h)\), while retaining every odd-cycle operator and the scalar \((-s)^{-\binom n2}/n!\). Applied to \(f(X_n)\mathcal W_n\), it is regular at the wall. This is an intermediate operator definition; the final identity (4) uses only the actual currents (2).

For \(n=2\), the singular pair evaluation of \(f(X_2)\mathcal W_2\) vanishes identically in \(h\), since it has \(X_2=0\). Therefore

\[
\mathfrak C_2(h)[f(X_2)\mathcal W_2]
=\mathcal I_2^U[f(X_2)].
\tag{7}
\]

## First normal jet after pair integration

Select \(a\) transpositions and put \(n=N-2a\). Their alternating alphabet has \(a\) independent pair centers. The exact wall restriction is

\[
\mathcal W_N(0;Y,-Y,W)
=p^{N^2-n^2}\mathcal W_n(0;W).
\tag{8}
\]

For the next normal coefficient, the center-integrated ratio has the sharper identity

\[
\boxed{
\operatorname{CT}_{Y,\rm phys}
\frac{\mathcal W_N(h;Y,-Y,W)}{\mathcal W_n(h;W)}
=p^{N^2-n^2}
\left(1+2a\,\Gamma(p,z)h+O(h^2)\right),
}
\tag{9}
\]

where

\[
\Gamma(p,z)
=\left.x\frac{\partial}{\partial x}
\log\vartheta(x;z^2)\right|_{x=p^{-2}}.
\tag{10}
\]

In particular, \(\Gamma(p,0)=(1-p^2)^{-1}\). The coefficient in (9) is scalar: it has no dependence on the remaining \(W\)-coordinates.

To prove (9), use the exact paired-color ratio

\[
\frac{\mathcal V_N|_{\rm paired}}{\mathcal V_n}
=p^{N^2-n^2}
\prod_{\alpha\in\mathcal A}
\frac{\vartheta(p^{-2}\alpha;vz^2)}
{\vartheta(vp^{-2}\alpha;vz^2)},
\qquad v=1-h.
\tag{11}
\]

Each factor is one at \(h=0\). Its first logarithmic coefficient is the function in (10), with \(p^{-2}\) replaced by \(p^{-2}\alpha\). The multiset \(\mathcal A\) contains \(1\) twice for each selected pair. Every other monomial is a nonconstant squared ratio involving a pair center. Its continued center constant term is zero at this first order: the original oriented geometric expansion has a single nonzero center charge in each monomial. This zero continues meromorphically. Only the \(2a\) internal loop factors survive.

The use of the original orientation is essential. Re-expanding a nonloop factor after inverting its denominator can add a spurious constant term. Formula (9) uses the continuation fixed by (5) and (11).

The Schur relative source supplies no first-order correction to this ratio. Its odd modes vanish on the pair letters exactly, while the coefficient of an even mode is proportional to

\[
\frac{z^r(1-s^r)^2}{r(1-s^rz^r)}
=O(h^2),\qquad r\ \text{even}.
\]

This proves (9), including the entire source dependence of its scalar loop \(\Gamma\).

## Exhaustion at the second deficit

In a term of the expansion (6), let \(a\) be the number of selected singular even cycles. If their total length is \(2a+2q\), the remaining regular core has rank

\[
n=N-2a-2q.
\tag{12}
\]

To contribute to \(h^{-(m-2)}\), one needs \(a\ge m-2\), and the required Taylor order is \(a-(m-2)\). If \(n=0\), every source letter is alternating-paired and the fixed insertion equals \(f(0)=0\) for all \(h\). Such terms vanish identically, including their normal derivatives.

The remaining possibilities are exactly:

| Selected singular cycle | Core rank | Required normal order |
| --- | ---: | ---: |
| \(m-2\) transpositions | \(4\) | \(0\) |
| \(m-1\) transpositions | \(2\) | \(1\) |
| One four-cycle and \(m-3\) transpositions | \(2\) | \(0\) |

This exhausts the complete permutation expansion. No separate assumption that a colored contact is isolated is made.

For \(a\) selected transpositions, the cycle count and Cauchy scalar give

\[
\frac{h^{-a}}{2^aa!}\,
s^{-\left(\binom N2-\binom n2\right)}
\mathfrak C_n(h)
\left[
f(X_n)\mathcal W_n(h)
\operatorname{CT}_{Y,\rm phys}
\frac{\mathcal W_N(h;Y,-Y,W)}{\mathcal W_n(h;W)}
\right].
\tag{13}
\]

The signs cancel because \(N-n=2a\). For the rank-two row of the table, the first normal coefficient of the scalar power of \(s\) is

\[
d_N=\frac{\binom N2-1}{2}
=\frac{N^2-N-2}{4}.
\tag{14}
\]

For the third row, a four-cycle has a combinatorial factor \(1/4\), sign opposite to the two-letter core after the full Cauchy prefactor, and

\[
\frac{h}{1-s^4}=\frac1{2-h}\longrightarrow\frac12.
\]

Its complete contribution is therefore \(-c_NJ^U_{2,0}\). Combining all three rows yields

\[
\begin{aligned}
\mathcal L^U_{N,m-2}(f)
={}&a_N\mathfrak C_4(0)[f\mathcal W_4]\\
&+b_N\left[
J^U_{2,1}
+\left(d_N+2(m-1)\Gamma\right)J^U_{2,0}
\right]
-c_NJ^U_{2,0}.
\end{aligned}
\tag{15}
\]

The one-four-cycle term may have repeated pair centers, but only its wall value is needed. Equation (8) still holds at those repeated centers.

## Elimination of the regular rank-four core

Apply the same exact expansion to the actual rank-four current. Since \(f(0)=0\), its only singular selected-cycle term has one transposition and a rank-two core. Equations (9) and (13), now with \(N=4,n=2,a=1\), give

\[
\boxed{
J^U_{4,0}
=\mathfrak C_4(0)[f\mathcal W_4]
+\frac{p^{12}}2
\left[
J^U_{2,1}
+\left(\frac52+2\Gamma\right)J^U_{2,0}
\right].
}
\tag{16}
\]

Substitute (16) in (15). The two elementary identities

\[
a_N\frac{p^{12}}2=(m-1)b_N,
\qquad
d_N-\frac52(m-1)=(m-1)(m-2)
\]

show that every \(\Gamma\)-term cancels. Also

\[
c_N=\frac{(m-1)(m-2)}2\,b_N.
\]

The result is precisely (4) for \(U(N)\). This cancellation removes the differentiated pair-center dressing from the actual additional polar coefficient.

## Full special-unitary normalization

Let the complete abelian current be

\[
\mathcal A(h,p,z)=A_0(p,z)+hA_1(p,z)+O(h^2),
\qquad
\mathcal I_r^U=\mathcal A\,\mathcal I_r^{SU}.
\tag{17}
\]

The same \(\mathcal A\) applies at every rank and retains the full source. The fixed insertion \(f(0)=0\) makes the highest coefficient vanish. The first-deficit identity gives

\[
\mathcal L^{SU}_{N,m-1}=b_NJ^{SU}_{2,0},
\qquad
J^{SU}_{4,-1}=\frac{p^{12}}2J^{SU}_{2,0}.
\tag{18}
\]

Consequently,

\[
\begin{aligned}
J^U_{2,0}&=A_0J^{SU}_{2,0},\\
J^U_{2,1}&=A_0J^{SU}_{2,1}+A_1J^{SU}_{2,0},\\
J^U_{4,0}&=A_0J^{SU}_{4,0}
+A_1\frac{p^{12}}2J^{SU}_{2,0},\\
\mathcal L^U_{N,m-2}
&=A_0\mathcal L^{SU}_{N,m-2}
+A_1b_NJ^{SU}_{2,0}.
\end{aligned}
\tag{19}
\]

Inserting (19) into the proved unitary formula, the \(A_1\)-coefficient on its right is

\[
a_N\frac{p^{12}}2-(m-2)b_N=b_N,
\]

which cancels the \(A_1\)-term on the left. Division by the normal-holomorphic unit \(A_0\), interpreted coefficientwise over the nome field, proves (4) for \(SU(N)\).

Thus the identical core formula does not come from replacing the full abelian current by its wall value. Its required first normal coefficient has been retained and canceled explicitly.

## Fixed-core coefficient interface

Formula (4) reduces the additional layer to fixed ranks \(4\) and \(2\), at fixed normal orders \(0\) and \(1\). The rank-four finite part requires at most two normal Taylor coefficients after clearing its general rank-four pole; the rank-two first Taylor coefficient requires at most two after clearing its general rank-two pole.

For the surviving four-letter alphabet, the actual Chebyshev carrier is

\[
\Phi_k^{(4)}(X)=T_k(X/8-1).
\tag{20}
\]

It is bounded by one on \(0\le X\le16\), including both the rank-four compact alphabet and its rank-two subalphabet. After common rotation is removed, its Fourier coefficient norm is at most \((2k+1)^{3/2}\) at rank four, and at most \((2k+1)^{1/2}\) at rank two. Its coordinate bandwidth is at most \(k\).

For an insertion vanishing at zero, use the exact carrier difference

\[
f_k^{(4)}(X)=\Phi_k^{(4)}(X)-(-1)^k.
\tag{21}
\]

The original central filter and every positive normalized first-mode mark have an exact expansion in these differences. If their total degree is \(d=K+r\), the coefficient sum is bounded by

\[
\sqrt{2d+1}\,\lambda^r A,
\qquad \lambda=\frac{16}{N^2},
\tag{22}
\]

with the literal central or diffuse factor \(A\) from the compact source presentation. No filter degree or original rank normalization is changed.

The complete physical source at either fixed rank has finite gauge and nome bandwidth \(O(D)\) through source degree \(D\). A fixed number of normal derivatives adds polynomial factors in \(D\). The companion [fixed-rank signed-window theorem](macdonald-fixed-rank-signed-window-bound-49.md) supplies the actual completed-flow estimate

\[
\bigl\|[h^b]\mathcal I_r^\star[F]\bigr\|_{P,D}
\le C_{r,b}(1+P+D+K)^{C_{r,b}}
e^{C_r\sqrt{D+1}}\,
\sup_{\lvert Z_i\rvert=1}|F(Z)|,
\tag{23}
\]

for fixed \(r,b\), with a polynomial Fourier support factor absorbed into the constant exponent. Here \(K\) bounds the finite gauge bandwidth and

\[
\|H\|_{P,D}
=\sum_{d=0}^{D}\sum_{|\nu|\le P}
|[p^\nu z^d]H|
\]

is taken after the prescribed continuation. The theorem is used only at \((r,b)=(4,0),(2,1),(2,0)\). It does not estimate a growing graph or promote a quotient factorization to a measure.

For (21), the compact supremum in both ranks is at most two. A Laurent translation by either physical monomial in (3) sends the target window into a core window of radius at most \(P+N^2+16\). The numerical coefficients in (4) have at most polynomial growth in \(N\). Equations (4) and (23) therefore prove that fixed constants \(C,c\), independent of \(N,P,D,k\), satisfy

\[
\boxed{
\bigl\|\mathcal L^\star_{N,m-2}(f_k^{(4)})\bigr\|_{P,D}
\le C(1+P+D+k+N^2)^c
e^{C\sqrt{D+1}},
\qquad \star=U,SU.
}
\tag{24}
\]

In particular this is \(e^{O(N)}\) for quadratic source, nome, and carrier windows. The physical nome translations have been included before the window norm is taken.

Multiplying (24) at \(k=d\) by the exact coefficient sum (22) gives the corresponding bound for the complete original central filter or positive marked insertion. Its degree and original normalization \(N^2\) remain unchanged. Including the established scalar-residue weights at charge \(O(N^2)\) adds only \(e^{O(N\log N)}\), so this additional completed layer has no quadratic coefficient cost.

## Scope

Equation (4) completes one additional actual polar order at depth one, with the full source, all connected colored contacts, and both physical normalizations. It applies to every original central filter and every positive first-mode mark because these vanish at \(X=0\).

Together with the fixed-rank signed-window theorem, (24) bounds this additional actual layer at subquadratic coefficient cost. The unmarked diffuse scalar baseline is not included. A deficit growing with \(N\), lower layers with a macroscopic residual alphabet, and independent parameters away from the terminating slice remain open. No full-current coefficient bound or entropy conclusion is asserted.
