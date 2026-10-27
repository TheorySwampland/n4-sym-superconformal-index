# Complete-source scalar-contact closure

Date: 2026-10-27. Batch 59, baseline \(d809b33\). The full exploration entry was reread. Every scalar contact residue of the complete one-string current closes on a smaller-rank full-source vacuum period. The cancellation takes place in every Adams mode before any source norm is taken. After extraction of any original transverse coefficient, the exact current is a finite sum of these contact poles plus a Laurent polynomial of explicitly bounded degree in the auxiliary string parameter.

On the original two-scalar face, all contact poles can then be summed and bounded together at the prescribed simultaneous fifth-root regulator. Their contribution differs from the full-source vacuum by \(O(\ell/N+N^{-1})\) for an extensive core and \(\ell=o(N)\). Its original coefficient norm through transverse degree \(O(N^2)\) has subquadratic logarithmic cost. This decomposition alone does not estimate the finite Laurent remainder. The [companion complete-pair theorem](scalar-full-face-complete-paired-bound-59.md) supplies that missing norm bound on the face by a different Macdonald contraction; the original four-source bound remains open.

## Complete source with a virtual string

Use the original independent fugacities \((x,u,v,p)\), impose \(q=xuv/p\), and retain
\[
f=x+g,\qquad g=(1-x)h,\qquad
h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)}.
\tag{1}
\]
The notation \(q\) in this section is the original dependent derivative fugacity. Adams operations act on every original fugacity. Set \(y=x^{-1}\), and let \(W=\{w_1,\ldots,w_n\}\), with \(P_j(W)=\sum_iw_i^j\).

For an independent auxiliary parameter \(X\), introduce the virtual string power sums
\[
S_{X,j}=\frac{1-X^j}{1-x^j},\qquad
S_{X,-j}=\frac{1-X^{-j}}{1-x^{-j}},
\qquad j\ge1.
\tag{2}
\]
At \(X=x^\ell\), these are the power sums of the actual string \(\{z,xz,\ldots,x^{\ell-1}z\}\), after the corresponding factor \(z^{\pm j}\) is restored. Define the complete virtual-string source by
\[
\mathcal F_X(z,W)
=\exp\left[
\sum_{j\ge1}\frac{g_j}{j}
\left\{(P_j+z^jS_{X,j})(P_{-j}+z^{-j}S_{X,-j})-1\right\}
\right].
\tag{3}
\]
This includes the original SU subtraction once. It has the exact factorization
\[
\mathcal F_X=\mathcal B_X\mathcal A_g(W)\mathcal E_X(z,W),
\qquad
\mathcal B_X
=\operatorname{PE}\left[
h\frac{(1-X)(1-X^{-1})}{1-y}\right],
\tag{4}
\]
where \(\mathcal A_g=\operatorname{PE}[g(P_1P_{-1}-1)]\) and \(\mathcal E_X\) is the full regular cross interaction. In particular,
\[
\log\mathcal F_X
=\sum_{j\ge1}\frac{h_j}{j}\left[
(1-x^j)(P_jP_{-j}-1)
+(1-X^j)z^jP_{-j}
-x^j(1-X^{-j})z^{-j}P_j
+\frac{(1-X^j)(1-X^{-j})}{1-y^j}
\right].
\tag{5}
\]

Give a distinguished center row scalar parameter \(X\), and the singleton rows parameter \(x\):
\[
K_{ij}(X)=\frac1{1-t_iv_i/v_j},
\qquad
v_0=z,\quad v_i=w_i,\qquad
t_0=X,\quad t_i=x\ (i\ge1).
\tag{6}
\]
In the exterior chamber \(|x|>1\), \(|X|>1\), define
\[
\mathcal C_n(X)
=\frac{(x;x)_n}{n!}
\operatorname{CT}_{z,W}\det K(X)\,\mathcal F_X(z,W).
\tag{7}
\]
The source may be read coefficientwise; each original transverse coefficient of (5) is a finite Laurent polynomial in the gauge variables and in \(X\), with meromorphic scalar coefficients. Thus (7) is unambiguous without an all-source convergence assertion outside the physical chamber.

The scalar weighted Cauchy product identity proved in [batch 58](scalar-root-paired-period-transfer-58.md) gives
\[
\boxed{
\mathcal C_n(X)
=\frac{X^n\mathcal B_X}{1-X}
\mathcal Z_n[\mathcal V_X],
\qquad
\mathcal Z_n[F]=\mathcal L_{n,y}[\mathcal A_gF],
\qquad
\mathscr P_n^{\rm out}[F]=y^{n(n-1)/2}\mathcal Z_n[F].
}
\tag{8}
\]
Here \(\mathcal V_X\) contains both the full scalar cross factor and \(\mathcal E_X\). No paired-degree expansion or truncation has been made. For residual rank zero use \(\mathcal Z_0[1]=\operatorname{PE}[-g]\), preserving the SU subtraction.

## Exact contact residue

Put
\[
Q_{n,k}(x)=\frac{(x;x)_n}{(x;x)_{n-k}},
\qquad 0\le k\le n.
\tag{9}
\]
For generic exterior \(x\), the contact values \(X=x^{-k}\) are distinct. The complete-source residue is
\[
\boxed{
\left.(1-Xx^k)\mathcal C_n(X)\right|_{X=x^{-k}}
=Q_{n,k}(x)\mathcal Z_{n-k}[1].
}
\tag{10}
\]
This is an identity coefficientwise in the original physical source. Its right side is a full-source vacuum period, with the same \(x,u,v,p,q\) as the left side.

To prove it, expand the weighted determinant into permutation cycles. Only the cycle containing the distinguished center depends on \(X\). If it contains \(k\) singleton labels, its contact condition is \(Xx^k=1\). The cycle residue places those singleton eigenvalues at
\[
\{x^{-k}z,x^{1-k}z,\ldots,x^{-1}z\}.
\tag{11}
\]
At this contact, their sum in every positive mode is
\[
z^j\sum_{r=1}^k x^{-rj}
=-z^j\frac{1-x^{-kj}}{1-x^j}
=-z^j S_{X,j}.
\tag{12}
\]
The negative-mode identity is identical with \(x\) inverted. Therefore the collided singleton string cancels the virtual string in both power sums in (3). The entire source becomes exactly the source of the remaining \(n-k\) singleton variables. This cancels all cross interactions and all within-string interactions; the SU subtraction remains.

There are \(n!/(n-k)!\) choices of the ordered singleton labels in the distinguished cycle. Its permutation sign and exterior geometric-index residue have product one in the convention \((1-Xx^k)^{-1}\), as can also be read from (14) below. The remaining permutation sum is the actual exterior scalar determinant of rank \(n-k\), with the just-reduced complete source. Its constant term is
\[
\frac{(n-k)!}{(x;x)_{n-k}}\mathcal Z_{n-k}[1].
\tag{13}
\]
The normalization in (7) now gives (10). For \(k=0\), the distinguished one-cycle has no singleton labels, \(X=1\), and the virtual string is zero; the same formula gives the residue \(\mathcal Z_n[1]\).

## Finite remainder in each original coefficient

For clarity, the cycle argument also determines the analytic remainder exactly. Consider the distinguished directed cycle \(0\to1\to\cdots\to k\to0\), with a balanced gauge monomial \(\prod_{i=0}^k v_i^{m_i}\). Put
\[
s_0=0,\qquad s_i=\sum_{j=1}^i m_j,\qquad
b=1-\min_{0\le i\le k}s_i\ge1,
\qquad T=Xx^k.
\]
Its exterior cycle integral, including its permutation sign, is
\[
x^{-\sum_{i=1}^k s_i}\frac{T^{1-b}}{1-T}
=x^{-\sum_{i=1}^k s_i}
\left[\frac1{1-T}+\sum_{j=1}^{b-1}T^{-j}\right].
\tag{14}
\]
Indeed, the exterior geometric indices are \(r_i=r_0+s_i\ge1\), so \(r_0\ge b\); summing their common shift gives the first expression. The second expression is a finite geometric identity. A nonbalanced cycle monomial integrates to zero.

Let \(\beta=(b_1,b_2,b_3)\) be an allowed original transverse charge and let \(K=b_1+b_2+b_3\). This is the positive transverse cost used in [the scalar-degree analysis](scalar-degree.md), after imposing \(q=xuv/p\). Each mode-\(j\) residual letter has cost at least \(j\). Equation (5) therefore shows that its coefficient \(\mathcal F_{X,\beta}\) has

* Laurent degree between \(-K\) and \(K\) in \(X\);
* total positive gauge charge at most \(K\), and hence gauge \(\ell^1\) charge at most \(2K\).

In a contributing balanced distinguished cycle, \(b-1\le K\). Before partial-fraction subtraction, (14) thus has numerator powers of \(X\) between \(-2K\) and \(K\). Other cycles have no \(X\) dependence. Subtracting the residues (10) proves the exact finite decomposition
\[
\boxed{
\mathcal C_{n,\beta}(X)
=\sum_{k=0}^n
\frac{Q_{n,k}(x)\mathcal Z_{n-k,\beta}[1]}{1-Xx^k}
+\mathcal H_{n,\beta}(X),
\qquad
\mathcal H_{n,\beta}(X)
=\sum_{j=-2K}^{K-1}H_{n,\beta,j}(x)X^j.
}
\tag{15}
\]
The remainder is empty when \(K=0\). The coefficients \(H_{n,\beta,j}\) are meromorphic scalar functions fixed by (7) and (14); they are not arbitrary marks. They retain the full signed physical coefficient. An apparent pole at zero is represented by the negative Laurent powers already displayed. There is no other nonzero auxiliary pole at fixed \(\beta\).

Consequently, any original transverse window is represented exactly by finitely many contact terms and finitely many auxiliary Laurent powers. There is no cutoff in a thermal partition size or in the paired degree. Substitution \(X=x^\ell\) is made only after these identities, so all scalar shifts \(x^{j\ell}\) remain in the original scalar charge.

## Summed contact contribution on the two-scalar face

Restrict now to the original face \(v=p=q=0\), so \(h=u\). Set \(a=xu\), an auxiliary nome used only in this section. Write
\[
x_N=\zeta e^\delta,\quad y_N=\omega e^{-\delta},\quad
\delta=\kappa/N^2,\quad
\zeta=e^{2\pi i/5},\quad \omega=\zeta^{-1},\quad
n+\ell=N,\quad 5\mid\ell,\quad X_N=e^{\delta\ell}.
\tag{16}
\]
The full-source vacuum \(\mathcal Z_m(y_N,a)\), including \(m=0\), is uniformly bounded on every strict face disk \(|u|\le r<1\) by [the complete exterior-period theorem](scalar-full-face-exterior-period-57.md).

Define the summed contact contribution to the normalized inserted core by
\[
\mathcal P_n(X)
=X^{-n}\mathcal B_X^{-1}(1-X)
\sum_{k=0}^n
\frac{Q_{n,k}(x)\mathcal Z_{n-k}[1]}{1-Xx^k}.
\tag{17}
\]
The distinction from the complete current is exact:
\[
\mathcal Z_n[\mathcal V_X]-\mathcal P_n(X)
=X^{-n}\mathcal B_X^{-1}(1-X)\mathcal H_n(X),
\tag{18}
\]
where \(\mathcal H_n\) is understood coefficientwise through (15), or on a common analytic source domain.

The same block-of-five estimate as for the scalar sum in [batch 58](scalar-root-paired-period-transfer-58.md), now using the bounded full-source vacuum factors, gives
\[
\mathcal P_n(X_N)
=X_N^{-n}\mathcal B_{X_N}^{-1}
\{\mathcal Z_n[1]+O_{r,\kappa}(N^{-1})\}.
\tag{19}
\]
Explicitly, if \(A_n(k)=\lfloor n/5\rfloor-\lfloor(n-k)/5\rfloor\), then
\[
|Q_{n,k}(x_N)|\le C_\kappa^k(\delta n)^{A_n(k)}.
\tag{20}
\]
For \(5\nmid k\), \(|(1-X_N)/(1-X_Nx_N^k)|\le C_\kappa\delta\ell\). For \(k=5j>0\), that ratio is at most \(\ell/(\ell+k)\le1\), and \(A_n(k)=j\). Summing the blocks gives \(O(\delta n+\delta\ell)=O(N^{-1})\). The \(k=0\) term is exactly the displayed vacuum.

The virtual within-string factor is explicit on this face:
\[
\mathcal B_X
=\frac{(uX;y)_\infty(u/X;y)_\infty}{(u;y)_\infty^2},
\qquad
\mathcal B_{x^\ell}
=\frac{\prod_{j=1}^{\ell}(1-u x^j)}
{\prod_{j=0}^{\ell-1}(1-u x^{-j})}.
\tag{21}
\]
For \(\epsilon=\delta\ell\), its original logarithmic series satisfies
\[
|\log\mathcal B_{X_N}|
\le C_{r,\kappa}\epsilon^2/\delta
=C_{r,\kappa}\ell^2/N^2.
\tag{22}
\]
To see this, bound \(|(1-X_N^j)(1-X_N^{-j})|\le j^2\epsilon^2e^{j\epsilon}\). For \(5\nmid j\), \(|1-y_N^j|\) has a uniform lower bound. For \(5\mid j\), use \((1-e^{-j\delta})^{-1}\le1+(j\delta)^{-1}\). The remaining geometric source sums converge on a slightly larger strict disk. Equation (21) also fixes the branch of the logarithm by its value one at \(u=0\).

For \(\ell=o(N)\), equations (19)--(22) imply the absolute comparison
\[
\boxed{
\mathcal P_n(X_N)
=\mathcal Z_n[1]+O_{r,\kappa}(\ell/N+N^{-1}).
}
\tag{23}
\]
This holds even at zeros of the full-source vacuum; no division by that vacuum is taken. It controls the completed contact sum, not the remainder (18).

## Original coefficient norm of the contact sum

The same contact sum has a bound after recovering the original scalar and transverse coefficients. For \(|x|=R=e^{\kappa/N^2}\), let
\[
\|F\|_{R,\le K}
=\sum_{j=0}^K\sum_{b\in\mathbb Z}
|[x^bu^j]F|R^b.
\tag{24}
\]
Scalar contact denominators are expanded on this actual exterior circle. This norm includes all scalar Laurent powers, and therefore also bounds any scalar subwindow.

The full-source vacuum has a useful contracted majorant. In its Macdonald expression from batch 57, write
\[
G(r)=\prod_{j\ge1}\frac{1+r^j}{1-r^j},\qquad 0<r<1.
\tag{25}
\]
After extracting the first factor \(1-y^{m-i+1}\) from each occupied row, every remaining row Pochhammer ratio has coefficient norm at most \(G(r)\). The first factors cost at most \(2^m\). The prefactor costs at most \(2G(r)\), and the complete thermal partition sum at most another \(G(r)\). All \(y\) powers in this expression are nonnegative. Thus, for the coefficient norm in \((y,a)\),
\[
\sum_{b,j}|[y^ba^j]\mathcal Z_m(y,a)|r^j
\le 2^{m+1}G(r)^{m+2},
\qquad
\log G(e^{-\eta})\le\frac{\pi^2}{3\eta}.
\tag{26}
\]
The rank-zero convention satisfies the same bound. This is a norm of the fully contracted physical vacuum, not of its gauge measure.

Substitution \(a=xu\), \(y=x^{-1}\) gives scalar weight at most \(R^j\) for a monomial of source degree \(j\), because its \(y\) exponent is nonnegative. Also
\[
\|Q_{n,k}\|_R\le(1+R^n)^k\le e^{C_\kappa N},
\qquad
\left\|\frac{1-x^\ell}{1-x^{\ell+k}}\right\|_R
\le\frac{1+R^\ell}{R^{\ell+k}-1}
\le C_\kappa N^2
\quad(k\ge1).
\tag{27}
\]
For \(k=0\), cancel the ratio first; its norm is one. The factor \(X_N^{-n}=x^{-n\ell}\), and the additional exterior monomial \(y^{E_n}\), both decrease the scalar weight.

For a source weight \(r=e^{-\eta}\) with \(\eta\ge2\kappa\ell/N^2\), the physical finite product in (21) gives
\[
\|\mathcal B_{x^\ell}^{-1}\|_{R,r}
\le\left(\frac{1+r}{1-rR^\ell}\right)^\ell
\le(C/\eta)^\ell
\qquad(0<\eta\le1).
\tag{28}
\]
Combine (26)--(28), sum the \(n+1\) contact terms, and use \(r^{-K}\) to extract the source prefix. For \(K\le C_0N^2\), choosing \(\eta\) of order \(\min(1,\sqrt{N/(K+1)})\) is compatible with (28) for sufficiently large \(N\). It proves, for example,
\[
\boxed{
\|y^{E_n}\mathcal P_n(x^\ell)\|_{R,\le K}
\le
\exp\left[
C_{\kappa,C_0}\left\{
N+\sqrt{N(K+1)}+\ell\log(N+K+2)
\right\}\right].
}
\tag{29}
\]
At \(K=O(N^2)\) and \(\ell\le N\), the logarithm is \(O(N^{3/2}+N\log N)=o(N^2)\). Original scalar powers from \(X=x^\ell\), the exterior normalization, the contact denominators, and the within-string factor have all been retained. No scalar support cutoff has been inferred from the phase estimate (23).

## Remaining term

The general full-source identity (15) applies coefficientwise in all four original charges. Its norm estimate (29) uses the special complete two-scalar vacuum evaluation and is currently restricted to that face. The missing term is precisely
\[
y^{E_n}x^{-n\ell}\mathcal B_{x^\ell}^{-1}
(1-x^\ell)
\sum_{\beta}\sum_{j=-2K(\beta)}^{K(\beta)-1}
H_{n,\beta,j}(x)x^{j\ell}\,\mathbf u^\beta.
\tag{30}
\]
It is a finite auxiliary Laurent polynomial at every original coefficient, with coefficients fixed by the signed determinant and the physical source. Neither its degree bound nor the explicit factor \(1-x^\ell\) gives its required coefficient norm. The [companion complete-pair theorem](scalar-full-face-complete-paired-bound-59.md) now bounds the full face current by \(\exp[O(N^{3/2}+N\log N)]\) through quadratic transverse charge. Subtracting the contact part bounded in (29) therefore gives the same norm bound for (30) on that face. This does not promote the sharper phasewise contact estimate (23) to an approximation for the complete current. Extending the norm bound to the original four-charge family and to the complete signed composition sum remains necessary for capture.

There is a direct interface with the actual composition current, before any comparison with a core. The exact prefactor in [the one-string reduction](scalar-one-string-paired-core-54.md) and (8) give
\[
\boxed{
\mathscr J_{N;\ell,1^n}
=(-1)^{\ell-1}\frac{(x;x)_N}{(x;x)_n}
x^{-E_N}\mathcal C_n(x^\ell),
\qquad E_N=N(N-1)/2.
}
\tag{31}
\]
Here \(E_N=E_n+E_\ell+n\ell\); both \(\mathcal B_{x^\ell}\) and \(1-x^\ell\) cancel exactly. Its summed contact part is consequently
\[
\boxed{
\mathscr J^{\rm contact}_{N;\ell,1^n}
=(-1)^{\ell-1}x^{-E_N}
\sum_{k=0}^n
\frac{(x;x)_N}{(x;x)_{n-k}}
\frac{\mathcal Z_{n-k}[1]}{1-x^{\ell+k}}.
}
\tag{32}
\]
The remaining composition term is the prefactor in (31) times \(\mathcal H_n(x^\ell)\). Formula (32) is a finite rank sum with the original source, scalar charge, sign, and Weyl normalization. It applies coefficientwise to the full physical source. On the two-scalar face its coefficient norm has the same subquadratic logarithmic bound as (29), by (26)--(27); the within-string factor is absent. The companion theorem bounds the complete one-string composition and hence this remainder on the face as well. General compositions and the full four-source deformation are not settled by this interface.
