# Joint column fusion of the complete paired trace

The prescribed horizontal-first and vertical-first evaluations agree on the entire commutative shuffle algebra. Consequently both complete conic color traces may be compressed by the full column Hecke projectors at independent column bases, and only then specialized to the skew contents. This gives an exact joint scalar identity retaining the weighted transpose, the active cutoff factors, and one common bath cutoff.

The result concerns the complete scalar trace. It does not assert that the compressed matrix entries have regular limits, or bound the remaining propagation between columns. The derivation below awaits independent review.

## Equality of ordered evaluation

Work over $K=\mathbb C(h,u)$ with generic parameters and shuffle kernel
\[
\zeta(z)=\frac{(1-hz)(1-u^{-1}z)}
{(1-z)(1-hu^{-1}z)}.
\tag{1}
\]
Let $\mathcal A^\circ$ be the commutative shuffle algebra of [the conic cutoff pairing](ward-native-conic-cutoff-pairing.md). For $S=\lambda/\nu$, assign $\chi_{(i,j)}=h^{j-1}u^{1-i}$. Write $\operatorname{ev}^{\rm row}_S$ for the prescribed evaluation: impose horizontal $h$ strings at independent row bases, simplify the complete rational element, and then specialize the bases vertically. Define $\operatorname{ev}^{\rm col}_S$ by first imposing vertical $u^{-1}$ strings at independent column bases, then specializing their bases horizontally.

**Theorem.** For every $F\in\mathcal A^\circ_r$ and $|S|=r$,
\[
\boxed{\operatorname{ev}^{\rm row}_{\lambda/\nu}F
=\operatorname{ev}^{\rm col}_{\lambda/\nu}F.}
\tag{2}
\]
These are ordered whole-function evaluations. Equation (2) does not assert path independence for arbitrary ambient approaches to the content locus.

The proof uses the evaluation representation and the symmetric-function isomorphism in [Garbali–Gunna, Section 3.3, Lemma 3.11, and Corollary 3.12](https://arxiv.org/pdf/2312.06138v2). Retain the hook products $c_\lambda,c'_\lambda,b_\lambda=c_\lambda/c'_\lambda$ from the paired conic note, and put
\[
g_\lambda=\frac{c_\lambda h^{-n(\lambda')}}{(1-u)^{|\lambda|}},
\qquad \kappa=\frac{1-h}{1-u}\in K.
\tag{3}
\]
Here $\kappa$ is an ordinary scalar; $\kappa^r$ is not a plethystic power. For the paper's isomorphism $\iota:\mathcal A^\circ\to\Lambda_K$,
\[
\rho(F)_{\lambda\nu}
=\frac{g_\nu}{g_\lambda}[P_\lambda]\bigl(\iota(F)P_\nu\bigr)
=d_{\lambda/\nu}\operatorname{ev}^{\rm row}_{\lambda/\nu}F.
\tag{4}
\]

Exchange the two shuffle parameters $h,u^{-1}$. In ordinary Macdonald notation this is
\[
(h,u)\longmapsto(u^{-1},h^{-1}),
\qquad(\lambda,\nu)\longmapsto(\lambda',\nu').
\tag{5}
\]
The kernel (1) is unchanged. The corner formula for $d_{\lambda/\nu}$ is also unchanged: its scalar factor is symmetric in $h,u^{-1}$, and transposition preserves all corner contents. Hence
\[
d^\tau_{\lambda'/\nu'}=d_{\lambda/\nu}.
\tag{6}
\]
The representation at (5), relabeled by transposed partitions, is the column-first evaluation representation.

Throughout this comparison $F$ is the **same rational function over $K$**, with its coefficients held fixed. One does not apply the field automorphism (5) to those coefficients.

Let
\[
\omega_{h,u}(p_m)=(-1)^{m-1}\frac{1-h^m}{1-u^m}p_m.
\]
For homogeneous $F$ of degree $r$, the two symmetric-function isomorphisms obey
\[
\boxed{\iota^\tau(F)=\kappa^{-r}\omega_{h,u}\iota(F).}
\tag{7}
\]
It suffices to check the generators $E_k(h)$. Originally $\iota(E_k(h))=e_k$. At the exchanged assignment the same element is $E_k(t_\tau^{-1})$, so the paper's formula gives
\[
\begin{aligned}
\iota^\tau(E_k(h))
&=\left(\frac{1-u^{-1}}{1-h^{-1}}\right)^k
Q_{(k)}(\,\cdot\,;u^{-1},h^{-1})\\
&=\kappa^{-k}Q_{(k)}(\,\cdot\,;u,h)
=\kappa^{-k}\omega_{h,u}e_k.
\end{aligned}
\]
The middle equality uses simultaneous parameter inversion in degree $k$. Generation by the $E_k(h)$ proves (7), with coefficients fixed.

Direct manipulation of the hook products gives
\[
g^\tau_{\lambda'}=\frac{g_\lambda}{b_\lambda\kappa^{|\lambda|}}.
\tag{8}
\]
Ordinary Macdonald duality and simultaneous inversion give
\[
[P_{\lambda'}(\,\cdot\,;u^{-1},h^{-1})]
\bigl((\omega_{h,u}f)P_{\nu'}(\,\cdot\,;u^{-1},h^{-1})\bigr)
=\frac{b_\nu}{b_\lambda}[P_\lambda](fP_\nu).
\tag{9}
\]
Substitute (7)–(9) into (4) at the exchanged assignment. The factors $\kappa^r$ and $b_\lambda/b_\nu$ from the ratio of (8) cancel their reciprocals from (7) and (9). Thus
\[
\rho^\tau(F)_{\lambda'\nu'}=\rho(F)_{\lambda\nu}.
\tag{10}
\]
Equations (6) and (10) prove (2), including all overlapping content poles.

## Generic column compression

In each nonempty active column $j$, let $I_j$ be its consecutive row interval and $k_j=|I_j|$. Introduce independent bases $z_j$ and set
\[
x_{(i,j)}=z_j u^{1-i},\qquad i\in I_j.
\tag{11}
\]
Order the variables bottom-first inside each column. Adjacent input ratios are $u$; the final content specialization is $z_j=h^{j-1}$.

For any finite bosonic/fermionic color space, let $W_r(x;y)$ be the complete vacuum partial matrix element, and set $y=hx$. The color Hecke generators $T_i=\check R_i(0)$ obey
\[
(T_i-1)(T_i+u)=0,\qquad
\check R_i(u)=\frac{T_i+u}{1+u}.
\tag{12}
\]
These identities include equal bosonic and equal fermionic colors. At independent generic column bases, the input exchange relation
\[
W_r(x;y)=W_r(s_ix;y)\check R_i(x_{i+1}/x_i)
\tag{13}
\]
is regular for adjacent slots within a column. Its cross denominators are $1-u x_a/(h x_b)$. Within a column they are $1-h^{-1}u^m$, nonzero over $K$; independent column bases avoid the other denominators. Permuting input variables preserves this generic avoidance.

Equations (12)–(13) imply $W_r\check R_i(u)=W_r$ and $W_rT_i=W_r$. The full trivial idempotent on a length-$k$ column is
\[
e_k^+=\frac{1}{[k]_u!}\sum_{\sigma\in\mathfrak S_k}
u^{k(k-1)/2-\ell(\sigma)}T_\sigma,
\qquad
[k]_u!=\sum_{\sigma\in\mathfrak S_k}u^{\ell(\sigma)}.
\tag{14}
\]
For the product on disjoint columns,
\[
P_S^+=\prod_j e_{k_j}^+,\qquad
\boxed{W_r=W_rP_S^+.}
\tag{15}
\]
The color activity matrix $\mathcal D=D_{\rm color}^{\otimes r}$ commutes with these idempotents because the Hecke generators preserve color multiplicities. Consequently
\[
\boxed{
\operatorname{Tr}(\mathcal D W_r)
=\operatorname{Tr}(\mathcal D P_S^+W_rP_S^+).
}
\tag{16}
\]
This is a rational identity at independent column bases. It uses no output reciprocal-pole projector. It holds for the full color occupation trace, without extending a rank-one distinct-color formula to other occupations.

## Complete scalar specialization

The left side of (16) is the conic shuffle element $T_r(A)\in\mathcal A^\circ_r$. Applying (2) gives
\[
\boxed{
\operatorname{ev}^{\rm row}_S T_r(A)
=\operatorname{ev}^{\rm col}_S
\operatorname{Tr}(\mathcal D_A P_{S,A}^+
W_{r,A}(x;hx)P_{S,A}^+).
}
\tag{17}
\]
The complete rational scalar on the right is simplified before specializing the column bases. This proves neither entrywise regularity nor a norm estimate for the compressed matrix.

The active cutoff factor is
\[
F_{N,S}(x)=\prod_{a=1}^r\frac{1-u^Nx_a}{1-hu^{N-1}x_a}.
\tag{18}
\]
At a content its denominator is $1-h^ju^{N-i}$, a nonzero rational function for generic $h,u$. Thus it multiplies the equal evaluations in (17). No assertion that $F_{N,S}T_r(A)$ belongs to $\mathcal A^\circ$ is needed.

## Joint two-board identity

For finite color realizations of $A,B$, use the same column bases and put
\[
\begin{aligned}
\mathcal W_{A,B}&=W_{r,A}(x;hx)\otimes W_{r,B}(x;hx),\\
\mathcal P_{S;A,B}&=P_{S,A}^+\otimes P_{S,B}^+,\\
\mathcal D_{A,B}&=\mathcal D_A\otimes\mathcal D_B.
\end{aligned}
\]
The product of the two scalar traces is their tensor-product trace. Applying (17) to both factors yields
\[
\begin{aligned}
&F_{N,S}(\chi)\,
\operatorname{ev}^{\rm row}_S T_r(A)\,
\operatorname{ev}^{\rm row}_S T_r(B)\\
&\quad=\operatorname{ev}^{\rm col}_S
\operatorname{Tr}\left(
\mathcal D_{A,B}\mathcal P_{S;A,B}
[F_{N,S}(x)\mathcal W_{A,B}]
\mathcal P_{S;A,B}\right).
\end{aligned}
\tag{19}
\]
Virtual and completed source alphabets follow degreewise from finite color realizations.

Retain from [the complete paired conic formula](ward-native-conic-cutoff-pairing.md)
\[
\gamma=\frac{u-h}{(1-h)(1-u)},\qquad
\mathsf W_\lambda=c_\lambda c'_\lambda h^{-2n(\lambda')},
\]
the evaluation factor $d_{\lambda/\nu}$, and the bath cutoff $R_{N,\nu}$. The actual complete paired source is therefore
\[
\boxed{
\begin{aligned}
\mathcal T_N(A,B)
={}&\sum_{\nu\subseteq\lambda}
q^{|\nu|}R_{N,\nu}\,
\gamma^{2r}\frac{\mathsf W_\lambda}{\mathsf W_\nu}
d_{\lambda/\nu}^{\,2}\\
&\quad\times
\operatorname{ev}^{\rm col}_{\lambda/\nu}
\operatorname{Tr}\left(
\mathcal D_{A,B}\mathcal P_{\lambda/\nu;A,B}
[F_{N,\lambda/\nu}(x)\mathcal W_{A,B}]
\mathcal P_{\lambda/\nu;A,B}\right),
\qquad r=|\lambda|-|\nu|.
\end{aligned}
}
\tag{20}
\]
The ratio $\mathsf W_\lambda/\mathsf W_\nu$ is exactly the weighted-transpose metric; it has not been replaced by a color-space inner product. The bath factor $q^{|\nu|}R_{N,\nu}$ occurs once. The gauge cutoff $N$ and lattice size $r$ remain distinct.

The full mixed baseline matrix is recovered by
\[
\sum_{\alpha,\beta}\mathcal B_{N;\alpha\beta}s_\alpha[X]s_\beta[Y]
=H_N(h,u)\,
\mathcal T_N\left(\frac{1-h}{1-u}X,\frac{1-h}{1-u}Y\right),
\tag{21}
\]
where the source fractions in (21) are plethystic. Thus (20) retains every mixed source coefficient.

## Quantitative scope

The new result is the all-$\mathcal A^\circ$ equality (2) and its joint compressed-trace consequence (20). They justify completed column projector insertion inside the prescribed row-first paired scalar, including its cutoff and common bath.

The projector estimates in [the color-fusion note](ward-native-colour-fusion.md) and scalar cutoff estimate in [the paired conic note](ward-native-conic-cutoff-pairing.md) remain available in their stated norms and sectors. A combined bound still requires control of the complete propagation between columns after the joint scalar specialization. No such propagation bound, entrywise fused-operator regularity, or pressure estimate is proved here.

