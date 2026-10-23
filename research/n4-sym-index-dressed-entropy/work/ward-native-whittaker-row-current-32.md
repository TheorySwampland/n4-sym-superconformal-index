# Whittaker row current and positive boundary sewing

Date: 2026-10-23. This note proves an all-order finite Whittaker row-current commutator, positive Hankel identities, and complete-bath trace inequalities for arbitrary positive row-current words. It also gives a positive one-row multiplicative thermal correction and an exact negative two-row correction. The latter prevents extending the one-row factorization by simply declaring all sewn correction matrices positive. The full generic normalized packet, including its complete second thermal coefficient at unrestricted rank, remains open.

## Row vertex and finite adjoint

Use the finite Whittaker basis \(P_\nu(Z;h,0)\), initially with \(\nu\) a partition of length at most \(N\). Write
\[
n_i=\nu_i-\nu_{i+1}\quad(i<N),\qquad n_N=\nu_N,
\qquad (h)_k=(h;h)_k.
\]
Let \(M\) multiply by \(p_1\), and let \(A=M^\dagger\) be its finite bilinear adjoint, with the convention of [the first thermal coefficient](ward-native-first-thermal-coefficient-31.md). Define
\[
C_k=M_{P_{(k)}(Z;h,0)},\qquad
G_k=\frac{C_k}{(h)_k},\qquad
G(z)=\sum_{k\geq0}G_kz^k
=M_{\prod_{i=1}^N(zz_i;h)_\infty^{-1}}.
\tag{1}
\]
Thus \(G_1=M/(1-h)\).

The horizontal-strip Pieri rule is the standard Whittaker specialization of Macdonald branching and Cauchy duality; see, for example, [Matveev--Petrov, *q-randomized RSK correspondences and random polymers*, Section 2](https://www.numdam.org/item/10.4171/aihpd/36.pdf). In the present finite normalization it has the following direct form. If \(\lambda/\nu\) is a horizontal strip of size \(k\), put \(d_i=\lambda_i-\nu_i\). Then
\[
(G_k)_{\lambda\nu}
=\frac1{(h)_{d_1}}
\prod_{i=1}^{N-1}{n_i\brack d_{i+1}}_h,
\tag{2}
\]
and it is zero otherwise. Here \(d_i\geq0\) and \(d_{i+1}\leq n_i\).

The finite Gram coefficient is
\(g_\nu=\prod_{i<N}(h)_{n_i}\). Multiplying (2) by \(g_\lambda/g_\nu\) gives the reverse entry
\[
\boxed{
(G_k^\dagger)_{\nu\lambda}
=\frac1{(h)_{d_N}}
\prod_{i=1}^{N-1}{\lambda_i-\lambda_{i+1}\brack d_i}_h.
}
\tag{3}
\]
Both (2) and (3) are coefficientwise nonnegative in \(h\), including the finite determinant boundary.

The same is true for the normalized row operator
\[
\widehat C_k=\frac{C_k}{(1-h)^k}
\tag{4}
\]
and its finite adjoint. Indeed, multiplying (2) by \((h)_k/(1-h)^k\) replaces its scalar factor by
\[
\frac{\prod_{j=d_1+1}^k[j]_h}{(1-h)^{d_1}},
\qquad [j]_h=1+\cdots+h^{j-1},
\]
and (3) has the same formula with \(d_N\) in place of \(d_1\).

## Laurent chamber and the Hankel identity

Extend the basis to all dominant integer signatures \(\nu_1\geq\cdots\geq\nu_N\), using determinant translation. The gaps \(n_i\), \(i<N\), stay nonnegative; the bottom coordinate may be negative. Formulas (2)--(3) remain valid and depend only on gaps and strip increments.

Let \(\mathsf P\) project onto the polynomial chamber \(\nu_N\geq0\), and put \(\mathsf Q=I-\mathsf P\). Write \(G_k^-\) for full Laurent multiplication by the inverse-variable row function. Then
\[
G_k^\dagger=\mathsf P G_k^-\mathsf P.
\]
Full Laurent multiplications commute, and every forward row multiplication preserves the polynomial chamber. Therefore
\[
\boxed{
[G_j^\dagger,G_k]
=\mathsf P G_k\mathsf Q G_j^-\mathsf P.
}
\tag{5}
\]
This is a partition-lattice Toeplitz--Hankel identity. Its entries are sums of positive Laurent Pieri products over signatures outside the chamber. For fixed \(j,k\), the sum is finite. Thus every matrix entry of (5) is a nonnegative power series in \(h\).

The same statement holds for \(\widehat C_j,\widehat C_k\), and more generally for arbitrary finite words or positive linear combinations of words in either set of row generators. For such multiplication operators \(F,G\),
\[
\boxed{
[G^\dagger,F]=\mathsf P F\mathsf Q G^-\mathsf P\geq_{\rm coeff}0.
}
\tag{6}
\]
Furthermore,
\[
\boxed{(1-h)[G^\dagger,F]\geq_{\rm coeff}0.}
\tag{7}
\]
To see the extra assertion, expand a matrix entry of the right side of (6) into Laurent Pieri paths. An inverse path ending outside the chamber must, at some canonical first step, lower the bottom coordinate by a positive integer \(d\). Formula (3) then supplies a factor \((h)_d^{-1}\), or a factor \((1-h)^{-d}\) in the normalization (4). Multiplying that path by \(1-h\) cancels one denominator factor and leaves a positive series. This argument applies path by path, without taking any signed norm.

## Exact mixed boundary current

For \(N\geq2\), retain
\[
B=[A,M]=(1-h^{\mathsf n_{N-1}+1})\Pi_0,
\quad \Pi_0=\mathbf1_{\mathsf n_N=0},
\quad R_+=(1-h^{\mathsf n_N+1})^{-1}.
\]
Then the complete row vertex obeys
\[
\boxed{[A,G(z)]=zR_+G(z)B.}
\tag{8}
\]
The diagonal \(R_+\) acts on the destination state.

For a proof, full Laurent multiplication by \(p_{-1}\) can leave the polynomial chamber only by removing the last row from a state with \(\nu_N=0\). The intermediate signature is \(\nu-e_N\). A returning horizontal strip has bottom increment \(d_N+1\), while the corresponding ordinary strip from \(\nu\) to \(\lambda\) has bottom increment \(d_N=\lambda_N\). The ratio of their final Gaussian binomials is
\[
\frac{{n_{N-1}+1\brack d_N+1}_h}
{{n_{N-1}\brack d_N}_h}
=\frac{1-h^{n_{N-1}+1}}{1-h^{d_N+1}},
\]
which is exactly (8).

The commutator itself, not only its quotient by \(1-h\), is coefficientwise positive. Explicitly, for \(\nu_N=0\), a returning strip \(\lambda/\nu\) of size \(k-1\) has
\[
([A,G_k])_{\lambda\nu}
=\frac1{(h)_{d_1}}
\left(\prod_{i=1}^{N-2}{n_i\brack d_{i+1}}_h\right)
{n_{N-1}+1\brack d_N+1}_h.
\tag{9}
\]
Its finite adjoint is also positive. Put \(n'_i=\lambda_i-\lambda_{i+1}\). Then
\[
\boxed{
([G_k^\dagger,M])_{\nu\lambda}
=\frac{[n_{N-1}+1]_h}
{\prod_{j=2}^{d_N+1}(1-h^j)}
\prod_{i=1}^{N-1}{n'_i\brack d_i}_h.
}
\tag{10}
\]
The empty product is one. Multiplication by \((h)_k/(1-h)^k\) preserves positivity in (9)--(10), so \([A,\widehat C_k]\) and \([\widehat C_k^\dagger,M]\) are positive as well. Leibniz expansion then proves
\[
[G^\dagger,M]\geq_{\rm coeff}0
\tag{11}
\]
for every positive row-current word \(G\).

As a check on normalization, multiplying the \(z^2\) coefficient of (8) by \((h)_2\) gives
\[
[A,C_2]=((1+h)M_{\rm nonlast}+M_{\rm last})B,
\]
exactly the previously derived degree-two identity.

## Complete thermal covariance

Keep the entire Whittaker bath
\[
T|\nu\rangle=\frac{t^{|\nu|}}{(h)_{\nu_N}}|\nu\rangle,
\qquad D|\nu\rangle=(h)_{\nu_N}^{-1}|\nu\rangle.
\tag{12}
\]
For a homogeneous positive row word \(F\) of degree \(K\), every nonzero entry has \(\lambda\supseteq\nu\), so \(\lambda_N\geq\nu_N\). Thus
\[
\boxed{TF=t^K(F+K_F)T,}
\qquad
(K_F)_{\lambda\nu}
=F_{\lambda\nu}
\left(\frac{(h)_{\nu_N}}{(h)_{\lambda_N}}-1\right).
\tag{13}
\]
Both \(K_F\) and \((1-h)K_FT\) have nonnegative coefficients. For the latter, its scalar bath difference is
\[
(1-h)\left((h)_{b+d}^{-1}-(h)_b^{-1}\right),\qquad b,d\geq0.
\]
If \(b\geq1\), cancel the first denominator factor. If \(b=0,d\geq1\), the expression equals
\[
h+\left(\prod_{j=2}^{d}(1-h^j)^{-1}-1\right),
\]
which is positive. It is zero when \(d=0\).

Combining (6)--(7), (13), and cyclic trace gives the exact positive identity
\[
\boxed{
\begin{aligned}
(1-t^K)(1-h)\operatorname{Tr}(TG^\dagger F)
={}&\operatorname{Tr}\!\left(T(1-h)[G^\dagger,F]\right)\\
&+t^K\operatorname{Tr}\!\left((1-h)K_FTG^\dagger\right)
\ \geq_{\rm coeff}\ 0,
\end{aligned}}
\tag{14}
\]
for positive row words \(F,G\) of the same degree \(K>0\). This is an all-rank, all-row-degree statement retaining every thermal state.

## Common first-mode source

A common first-mode factor improves the thermal difference from \(1-t^K\) to \(1-t\). Let
\[
\overline M=M/(1-h),\quad \overline A=A/(1-h),\quad
\overline B=B/(1-h),
\]
\[
\mathcal W_r[F,G]
=\operatorname{Tr}\!\left(TG^\dagger\overline A^r\overline M^rF\right),
\qquad r\geq1.
\]
Let \(M_{\rm last}\) be the bottom-row addition and put
\[
\overline M_{\rm last}=M_{\rm last}/(1-h),
\quad R_-=\frac{h^{\mathsf n_N+1}}{1-h^{\mathsf n_N+1}},
\quad \Theta=(1-h)R_-T.
\]
The diagonal \(\Theta\) is positive and is precisely the complete determinant-layer factor from the first-thermal proof. The exact identity is
\[
\boxed{
\begin{aligned}
(1-t)(1-h)\mathcal W_r[F,G]
={}&\sum_{j=0}^{r-1}
\operatorname{Tr}\!\left(TG^\dagger\overline A^{r-1-j}
\overline B\overline A^j\overline M^{r-1}F\right)\\
&+\operatorname{Tr}\!\left(T[G^\dagger,M]
\overline A^r\overline M^{r-1}F\right)\\
&+t\operatorname{Tr}\!\left(\overline M_{\rm last}\Theta
G^\dagger\overline A^r\overline M^{r-1}F\right).
\end{aligned}}
\tag{15}
\]
Every factor on the right is coefficientwise nonnegative, by (2)--(4), (10)--(11), and the original finite Whittaker gap formulas. To derive (15), commute a single rightmost \(M\) through \(G^\dagger A^r\), use \([A,M]=B\), and apply \(TM=t(M+M_{\rm last}R_-)T\). Divide the resulting identity by \((1-h)^{2r-1}\).

For example, take ordinary paired sources
\(p_1^r\prod_iP_{(k_i)}\) and \(p_1^r\prod_jP_{(\ell_j)}\), with both row-degree sums equal to \(K\). Choosing the normalized generators (4) shows that their complete Whittaker thermal functional divided by \((1-h)^{2(r+K)}\), and multiplied by \((1-t)(1-h)\), has nonnegative joint coefficients for every \(N\) and \(r\geq1\).

At rank one the row functions are monomials and the claims reduce directly to positive products of \((h)_k^{-1}\), \((1-h)^{-1}\), and \((th;h)_\infty^{-1}\). Alternatively the same projection argument uses \([A,M]=\Pi_0\).

All traces above are formal and locally finite. Fixing the thermal degree bounds the initial partition; each row word has fixed degree and finitely many legal paths. The power-series denominators then have ordinary nonnegative geometric degree.

## Positive one-row multiplicative correction

The row vertex also has an exact positive multiplicative covariance. With \(M_i\) denoting the individual row additions, horizontal-strip Pieri gives
\[
G(z)=e_h(zM_1)\cdots e_h(zM_N),
\qquad e_h(x)=\sum_{k\geq0}\frac{x^k}{(h)_k}.
\tag{16}
\]
The bottom-row factor acts first. Since \(D\) commutes with every \(M_i\) except \(M_N\),
\[
L(z):=G(z)^{-1}DG(z)D^{-1}
=e_h(zM_N)^{-1}D e_h(zM_N)D^{-1}.
\tag{17}
\]
At a state \((a,b)=(n_{N-1},n_N)\), its coefficient \(L_k\) moves
\((a,b)\mapsto(a-k,b+k)\) with weight
\[
\boxed{
{a\brack k}_h
\frac{h^{k(b+k)}}{(h^{b+1};h)_k},\qquad0\leq k\leq a.
}
\tag{18}
\]
It follows that
\[
\boxed{TG(z)=G(tz)L(tz)T,\qquad L_k\geq_{\rm coeff}0.}
\tag{19}
\]
This resums the one-row additive correction in (13) at all row degrees.

For a direct finite proof of (18), expand \(e_h^{-1}(x)=(x;h)_\infty\). After removing the common falling factor of \(M_N^k\), the required sum is
\[
(h)_b\sum_{j+\ell=k}
\frac{(-1)^jh^{j(j-1)/2}}{(h)_j(h)_\ell(h)_{b+\ell}}
=\frac{h^{k(b+k)}}{(h)_k(h^{b+1};h)_k}.
\tag{20}
\]
Set \(x=h^{b+1}\), multiply by \((h)_k(x;h)_k\), and expand the remaining finite Pochhammer product. The coefficient of \(x^\ell\) is
\[
{k\brack\ell}_h h^{\ell(k-1)}
\sum_{s=0}^{k-\ell}(-1)^s h^{s(s-1)/2}{k-\ell\brack s}_h
={k\brack\ell}_h h^{\ell(k-1)}(1;h)_{k-\ell}.
\]
Only \(\ell=k\) remains, giving \(x^kh^{k(k-1)}\), as required.

## Exact obstruction to positive multiplicative sewing

The positivity in (18) does not persist under unrestricted sewing of two spectral rows. Put
\[
W(z,w)=G(z)G(w),\qquad L_W=W^{-1}DWD^{-1},
\quad J=G_1,\quad L_1=DJD^{-1}-J.
\]
Then
\[
[zw]L_W=DJ^2D^{-1}-2JDJD^{-1}+J^2
=L_1^2+[L_1,J].
\tag{21}
\]
At \(N=2\), consider the entry from gap state \((2,0)\), partition \((2,0)\), to gap state \((0,2)\), partition \((2,2)\). The three terms in (21) are respectively
\[
\frac1{(1-h)^2},\qquad
-\frac{2(1+h)}{1-h},\qquad 1+h.
\]
Therefore
\[
\boxed{
([zw]L_W)_{(0,2),(2,0)}
=\frac{-h+h^2+h^3}{(1-h)^2},
\qquad [zwh](L_W)_{(0,2),(2,0)}=-1.
}
\tag{22}
\]
This is an exact coefficient, with no bath truncation or numerical approximation. It rules out coefficientwise positivity of every multirow multiplicative correction matrix. It does not contradict the additive covariance (13), the positive trace identities (14)--(15), or the generic packet conjecture.

The obstruction is uniform in the bottom state and rank. For every \(N\geq2\), \(a=n_{N-1}\geq2\), and \(b=n_N\geq0\), the entry involving two bottom-row additions is
\[
\boxed{
([zw]L_W)_{(a-2,b+2),(a,b)}
=\frac{[a]_h[a-1]_h\,h^{b+1}(-1+h+h^{b+2})}
{(1-h^{b+1})(1-h^{b+2})}.
}
\tag{23}
\]
All other gap coordinates remain fixed. Its leading coefficient, at \(h^{b+1}\), is \(-1\). Indeed \(J^2\) contributes \([a]_h[a-1]_h\); with \(x=h^{b+1}\) and \(y=h^{b+2}\), the three conjugation factors in (21) combine to
\[
\frac1{(1-x)(1-y)}-\frac2{1-x}+1
=\frac{-x+y+xy}{(1-x)(1-y)}.
\]

## Remaining generic coefficient

The complete second thermal coefficient of the native packet still has the signed combination
\[
\begin{aligned}
[q^2]\mathcal F_{N,r}
=\frac1{(1-h)^{2r}}\Bigg\{
(1-u^2)\left[
\frac{\mathcal V_{N,r}[C_2,C_2]}{(h)_2}
+\frac{\mathcal V_{N,r}[e_2,e_2]}{1-h}
\right]
-\frac{u(1-u)}{(1-h)^2}\mathcal V_{N,r}[M^2,M^2]
\Bigg\},
\end{aligned}
\]
with the complete Whittaker bath at thermal variable \(u\). The positive row-current trace identities do not alone dominate the final subtraction or combine it with the column term. Equation (22) shows why removing the inverse Cauchy vertex by a monomial-positive multirow conjugation is insufficient. At rank two, a separate [complete Hermite contraction](ward-native-rank-two-hermite-reduction-32.md) resolves this coefficient for every source order; its argument does not establish the unrestricted-rank statement.

No unclosed step is used in (2)--(23). Their scope is the finite Whittaker row algebra and its complete thermal trace. Positivity of the full generic three-variable packet, and the associated signed-index entropy estimate, remain unproved.
