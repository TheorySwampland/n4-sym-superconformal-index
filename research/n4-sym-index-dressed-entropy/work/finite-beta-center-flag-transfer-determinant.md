# Flag transfer determinant for the complete center

Date: 2026-10-22. The sum of the ordered leading principal minors of an arbitrary \(K\times K\) matrix has an exact transfer-determinant representation with one constant-term operation. A fixed companion matrix selects the ordered flag, and a diagonal conjugation removes every unwanted mixed minor. The constant term is exactly a \(K^3\)-point root-of-unity average. Applying this identity to the actual finite-strip window matrices gives an inverse-free expression for the complete real-center integral: two transfer determinants integrated over one cell, two endpoint corrections, and an explicitly bounded exponentially small tail. The deduction awaits independent review.

The transfer matrix is unitary in a positive metric of condition number \(K+1\). This is additional exact structure, but it does not establish a phase cone for the transfer determinant or its root-of-unity average. The complete signed lower bound remains open in this note.

## Finite strip and translated window

For \(K\geq2\), \(0\leq j,k<K\), and real \(\xi\), use

$$
M_K(\xi)_{jk}=\int_{-1}^{1}e^{i\pi Ku^2+2\pi i(j-k+\xi)u}\,du,
\qquad
E_K(\xi)=e^{i\pi\xi^2}\det M_K(\xi).
\tag{1}
$$

The complete pure-backbone center integral is

$$
\mathcal Z_K=e^{-i\pi/4}\int_{\mathbb R}E_K(\xi)\,d\xi.
\tag{2}
$$

For every integer \(q\), define the translated finite window

$$
A_K^{[q]}(\alpha)_{jk}
=\int_{q-1}^{q+1}e^{i\pi Ku^2+2\pi i(j-k+\alpha)u}\,du.
\tag{3}
$$

In particular, \(A^{[0]}=M_K(\alpha)\), while \(A^{[1]}\) is the matrix called \(A_K(\alpha)\) in the [integer window-minor identity](finite-beta-center-window-minor.md). Translating the integration variable by \(q\) gives

$$
A_K^{[q]}(\alpha)
=e^{i\pi Kq^2+2\pi i q\alpha}M_K(qK+\alpha),
\qquad
E_K(qK+\alpha)=e^{i\pi\alpha^2}\det A_K^{[q]}(\alpha).
\tag{4}
$$

Let \(B_{q,m}(\alpha)\), \(0\leq m\leq K\), have its first \(m\) rows from \(A^{[q+1]}\) and its remaining rows from \(A^{[q]}\). The exact intermediate-window identity is

$$
\boxed{
E_K(qK+m+\alpha)=e^{i\pi\alpha^2}\det B_{q,m}(\alpha).
}
\tag{5}
$$

To check its phase, put \(c_\alpha=(-1)^Ke^{2\pi i\alpha}\). Translation by one unit gives \(A^{[q+1]}_{jk}=c_\alpha A^{[q]}_{j+K,k}\), where the latter entry denotes the same moment with its row index extended. Cyclically relabeling the rows of \(A^{[q]}(\alpha+m)\) therefore gives

$$
\det A^{[q]}(\alpha+m)
=(-1)^{m(K-m)}c_\alpha^{-m}\det B_{q,m}(\alpha).
\tag{6}
$$

The product of this sign, \(c_\alpha^{-m}\), and \(e^{i\pi[(\alpha+m)^2-\alpha^2]}\) equals one. Equation (4), with \(\alpha+m\) in place of \(\alpha\), proves (5). This proof requires no window matrix to be invertible.

## Transfer matrix and ordered minor

Use zero-based indices and define

$$
(T_K)_{jk}=
\begin{cases}
-1,&0\leq j<K-1,\ k=j+1,\\
1,&j=K-1,\ 0\leq k<K,\\
0,&\text{otherwise}.
\end{cases}
\tag{7}
$$

For an arbitrary complex \(K\times K\) matrix \(H\), let

$$
F_H(s)=\sum_{m=0}^{K}s^m\det H[0{:}m,0{:}m],
\tag{8}
$$

where the empty minor equals one. Two diagonal charges first expose the selection mechanism:

$$
D(z,w)=\operatorname{diag}_{0\leq j<K}(z^jw^{j^2}).
\tag{9}
$$

Then

$$
\boxed{
F_H(s)=\operatorname{CT}_{z,w}
\det\!\left(sH+D(z,w)^{-1}T_KD(z,w)\right).
}
\tag{10}
$$

Here the constant term is taken in the finite Laurent polynomial obtained after forming the determinant. Thus there are no contour convergence issues in (10).

To prove the identity, expand the determinant into complementary minors of \(sH\) and \(D^{-1}T_KD\). A term using rows \(S\) and columns \(J\) of the latter matrix, with \(|S|=|J|=r\), carries the charges

$$
Q_1=\sum_{j\in J}j-\sum_{i\in S}i,
\qquad
Q_2=\sum_{j\in J}j^2-\sum_{i\in S}i^2.
\tag{11}
$$

If \(S\) excludes the last row and its \(T_K\)-minor is nonzero, every selected row \(i\) forces column \(i+1\). Hence \(Q_1=r\), which is nonzero unless \(S=J=\varnothing\).

If \(S\) includes the last row, every other selected row still forces column \(i+1\). The last row uses one additional column \(c\), and

$$
Q_1=r+c-K,
\qquad
Q_2=\sum_{i\in S\setminus\{K-1\}}(2i+1)+c^2-(K-1)^2.
\tag{12}
$$

The first charge vanishes only when \(c=K-r\). Among all choices of the other \(r-1\) rows, the sum in (12) is maximal uniquely for \(i=c,c+1,\ldots,K-2\), where it equals \((K-1)^2-c^2\). Thus both charges vanish precisely when

$$
S=J=\{K-r,\ldots,K-1\}.
\tag{13}
$$

The corresponding principal minor of \(T_K\) equals one: the forced cyclic permutation contributes \((-1)^{r-1}\), and the \(r-1\) superdiagonal entries contribute the same sign. Its complementary \(H\)-minor is the leading minor of size \(K-r\), and its complementary-minor sign is positive. This proves (10), including the empty and full minors.

## One circle and a finite phase average

The two charges can be encoded without aliasing in one integer exponent. Put

$$
n_j=K^2j+j^2,
\qquad
D_K(u)=\operatorname{diag}_{0\leq j<K}(u^{n_j}),
\qquad
T_K(u)=D_K(u)^{-1}T_KD_K(u).
\tag{14}
$$

For every nonzero \(T_K\)-minor, \(|Q_2|\leq(K-1)^2<K^2\). Consequently \(K^2Q_1+Q_2=0\) is equivalent to \(Q_1=Q_2=0\). Equation (10) becomes

$$
\boxed{
F_H(s)=\operatorname{CT}_{u}\det(sH+T_K(u)).
}
\tag{15}
$$

There is also a sharp enough uniform degree bound. Each selected superdiagonal edge contributes a positive increment \(n_{i+1}-n_i\); their total is at most \(n_{K-1}\). There is at most one last-row edge, whose increment lies between \(-n_{K-1}\) and zero. Thus every exponent in the determinant lies in

$$
[-n_{K-1},n_{K-1}],
\qquad
n_{K-1}=K^3-2K+1<K^3.
\tag{16}
$$

Let \(L=K^3\) and \(\zeta=e^{2\pi i/L}\). The root-of-unity filter is therefore exact:

$$
\boxed{
F_H(s)=\frac1{K^3}\sum_{\ell=0}^{K^3-1}
\det\!\left(sH+T_K(\zeta^\ell)\right).
}
\tag{17}
$$

This is a fixed \(K\times K\) transfer matrix with one finite phase average. It does not require an exponentially large grid of independent row phases. The phase average remains signed and complex.

## Positive metric of the transfer

Let \(\mathbf1\in\mathbb R^K\) have every entry equal to one. Direct multiplication gives

$$
G_K^{\rm tr}=I_K+\mathbf1\mathbf1^{\mathsf T},
\qquad
T_K^*G_K^{\rm tr}T_K=G_K^{\rm tr},
\qquad
\kappa(G_K^{\rm tr})=K+1.
\tag{18}
$$

For a geometric verification, take the basis \(f_j=e_j-e_K\), \(0\leq j<K\), in the zero-sum subspace of \(\mathbb C^{K+1}\). Its Gram matrix is \(G_K^{\rm tr}\). The negative cyclic permutation sending \(e_j\) to \(-e_{j-1}\), with indices modulo \(K+1\), has matrix \(T_K\) in this basis. Hence

$$
\det(\lambda I-T_K)
=\frac{\lambda^{K+1}-(-1)^{K+1}}{\lambda+1},
\qquad
\det T_K=1.
\tag{19}
$$

All eigenvalues lie on the unit circle. For \(|u|=1\), the conjugated matrix \(T_K(u)\) is unitary in the positive metric \(D_K(u)^*G_K^{\rm tr}D_K(u)\), with the same condition number. In particular, both \(\|T_K(u)\|_{\rm op}\) and \(\|T_K(u)^{-1}\|_{\rm op}\) are at most \(\sqrt{K+1}\).

These facts control the transfer factor itself. They do not imply positivity or accretivity of an arbitrary \(H\), including the actual matrix \(A^{[1]}(A^{[0]})^{-1}\).

## Inverse-free window sum

For arbitrary \(K\times K\) matrices \(P,Q\), define

$$
\mathfrak F_K(P,Q;s)
=\operatorname{CT}_u\det\!\left(sQ+T_K(u)P\right)
=\frac1{K^3}\sum_{\ell=0}^{K^3-1}
\det\!\left(sQ+T_K(\zeta^\ell)P\right).
\tag{20}
$$

If \(P\) is invertible, right multiplication of the matrix in (15) by \(P\), with \(H=QP^{-1}\), proves that \(\mathfrak F_K(P,Q;s)\) is the sum of the determinants formed from the first \(m\) rows of \(Q\) and the remaining rows of \(P\), weighted by \(s^m\). Both sides are polynomials in the entries of \(P,Q\), so this identity holds for singular \(P\) as well. In particular, (5) gives

$$
\boxed{
\sum_{m=0}^{K}s^mE_K(qK+m+\alpha)
=e^{i\pi\alpha^2}
\mathfrak F_K\!\left(A_K^{[q]}(\alpha),A_K^{[q+1]}(\alpha);s\right).
}
\tag{21}
$$

The poorly conditioned or singular translated windows outside the base cell cause no algebraic obstruction. Formula (21) never evaluates their inverses. It retains the exact finite integration interval of every row and the entire center chirp.

## Complete center integral with an explicit remainder

Abbreviate

$$
\mathfrak F_{q,K}(\alpha)
=\mathfrak F_K\!\left(A_K^{[q]}(\alpha),A_K^{[q+1]}(\alpha);1\right),
\qquad q=0,1.
\tag{22}
$$

Adding (21) for \(q=0,1\) counts the cell centered at \(K\) twice. Removing that copy gives the sum over centers \(0,1,\ldots,2K\). Since \(M_K(-\xi)=M_K(\xi)^{\mathsf T}\), one has \(E_K(-\xi)=E_K(\xi)\). After integrating \(\alpha\) over \([-1/2,1/2]\), the negative-center sum equals the positive-center sum, with the center-zero cell removed once. Consequently

$$
\boxed{
\begin{aligned}
\mathcal Z_K
={}&e^{-i\pi/4}\int_{-1/2}^{1/2}e^{i\pi\alpha^2}
\Big[
2\mathfrak F_{0,K}(\alpha)+2\mathfrak F_{1,K}(\alpha)\\
&\hspace{42mm}
-2\det A_K^{[1]}(\alpha)-\det A_K^{[0]}(\alpha)
\Big]\,d\alpha
+\mathcal R_K.
\end{aligned}
}
\tag{23}
$$

The reflection argument is an identity after the \(\alpha\)-integration; no pointwise equality between the positive and negative cell sums at the same \(\alpha\) is asserted. The cells retained in (23) cover exactly \([-2K-1/2,2K+1/2]\), up to shared endpoints of measure zero. Therefore

$$
\mathcal R_K=e^{-i\pi/4}
\int_{|\xi|>2K+1/2}E_K(\xi)\,d\xi.
\tag{24}
$$

The [nonstationary-column bound](finite-beta-center-nonstationary-column-bound.md) supplies a completely explicit absolute estimate. Set

$$
\begin{aligned}
r_K&=\lfloor e^{-1/2}K\rfloor,
&\rho_K&=\frac{r_K-1}{K},\\
B_K^{\rm tail}
&=\frac{\sqrt{r_K\sum_{j=0}^{K-1}(K+j)^{-2}}}{\pi(1-\rho_K)},
&\mathcal G_K&=\prod_{j=0}^{K-1}(j!)^2.
\end{aligned}
\tag{25}
$$

Then, with the zeroth-power convention when \(r_K=1\),

$$
\boxed{
|\mathcal R_K|
\leq
2K\,2^{(K-r_K)/2}(B_K^{\rm tail})^{r_K}
\rho_K^{r_K(r_K-1)/2}
+\frac{2^{K+1}\mathcal G_K}{(2\pi)^K(K^2-1)}(K+1)^{1-K^2}
\leq\exp\!\left[-\frac{K^2}{4e}+O(K+\log K)\right].
}
\tag{26}
$$

The explicit bound uses the larger tail \(|\xi|\geq2K\), so it applies directly to (24). The asymptotic statement in (26) is an upper estimate on the displayed bound, not an assertion that the remainder has that magnitude.

## Scope of the reduction

Equation (23), together with the finite phase average (20) and the explicit remainder (26), includes every integer center cell that can affect the complete integral at a nonnegative quadratic exponential rate. It replaces a growing list of ordered window minors by two determinant families on a single real cell. Their matrices have the same size \(K\) as the original strip matrix, and their transfer factor has the exact positive metric (18).

The reduction alone supplies no lower bound on the signed phase average in (20), nor on the cell integral in (23). The transfer's positive metric does not pass automatically to a sum with the actual window matrix. A complete pure-backbone lower bound still needs a phase or cancellation estimate for this specific filtered determinant expression. A full physical-source conclusion would additionally need the source and boundary terms treated in their own exact representation.

As a finite algebra check, every nonzero transfer minor, every zero-charge selection, the degree bound, and the metric identity were verified exactly for \(2\leq K\leq6\). The argument above proves them for all \(K\geq2\); the finite check is not used as a proof.
