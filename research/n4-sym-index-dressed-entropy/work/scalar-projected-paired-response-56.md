# Scalar-projected physical response and paired source

Date: 2026-10-27. Batch 56. The normalized scalar kernel admits an exact finite-rank formula for every trace moment appearing in the physical quadratic response. On the actual regulated fifth-root ray, the complete geometrically weighted moment sum is \(O(n)\), uniformly for core rank \(n\le N\). The full physical response \(\sum_jx^jh_j^2P_jP_{-j}\), after this scalar projection, consequently has value \(O_\beta(n)\). Its weighted coefficient norm in the original four charges is at most \(e^{O_\beta(n)}\).

The actual pure-\(u\) paired-source family admits a stronger all-degree comparison after the same projection: its weighted change is \(O_{\beta,\kappa}((n+1)\epsilon^2)\), where \(\epsilon=\kappa\ell/N^2\). Its unweighted coefficient packet through \(u\)-charge \(O(N^2)\) costs only \(e^{O(N\log N)}\). These statements retain scalar coefficients and the original radial regulator.

The scalar projection is not the complete physical core. The last section gives an exact heat-operator identity that restores its entire residual source. The estimates above apply before that evolution; extending them through it remains necessary for the physical signed-core comparison.

## Scalar normalization

Let \(W=(w_1,\ldots,w_n)\), \(P_j(W)=\sum_iw_i^j\), and define
\[
\mathscr L_{n,y}[F]
=\frac{(y;y)_n}{(1-y)^n n!}
\oint_{\mathbb T^n}F(W)
\prod_{i\ne j}\frac{1-w_i/w_j}{1-yw_i/w_j}
\prod_i\frac{dw_i}{2\pi i w_i},
\qquad |y|<1.
\tag{1}
\]
Its vacuum value is one. All pairings used below are bilinear, with \(W^{-1}\) in the second polynomial; they are not Hermitian pairings at complex \(y\).

Retain
\[
\begin{gathered}
x=\zeta e^{\delta},\quad
y=x^{-1}=\omega e^{-\delta},\quad
\zeta=e^{2\pi i/5},\quad \omega=\zeta^{-1},\quad
\delta=\kappa/N^2,\\
h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)},\quad q=xuv/p,\quad
g_j=(1-x^j)h_j,
\end{gathered}
\tag{2}
\]
where \(h_j\) is the full Adams substitution of the physical letter. Recall the exterior scalar inversion from [batch 51](scalar-exterior-reciprocal-current-51.md), in the normalization specified by [the conditioning analysis](scalar-fifth-root-conditioning-obstruction-56.md):
\[
\mathscr P_n^{\mathrm{out}}[F]
=y^{E_n}\mathscr L_{n,y}[\mathcal A_gF],
\qquad
E_n=\frac{n(n-1)}2,
\qquad
\mathcal A_g=\exp\sum_{j\ge1}\frac{g_j}{j}(P_jP_{-j}-1).
\tag{3}
\]
Thus even the exterior pure-scalar vacuum is \(y^{E_n}\), not one. The common monomial is retained whenever (1) is converted to an exterior current.

## Finite-rank diagonalization

For a partition \(\lambda\), write \(l=l(\lambda)\), \(b(\lambda)=\sum_i(i-1)\lambda_i\), and \(m_a=m_a(\lambda)\). Let \(\mathsf P_\lambda(W;y)\), \(\mathsf Q_\lambda(W;y)\) be the Hall–Littlewood bases. Their finite-variable orthogonality gives
\[
\mathscr L_{n,y}[\mathsf P_\lambda(W;y)\mathsf P_\mu(W^{-1};y)]
=\delta_{\lambda\mu}\,d_{n\lambda}(y),
\qquad
d_{n\lambda}(y)=
\frac{(y;y)_n}{(y;y)_{n-l}\prod_{a\ge1}(y;y)_{m_a}}.
\tag{4}
\]
Here \(l\le n\). The factor \(d_{n\lambda}\) is a Gaussian multinomial polynomial with nonnegative integer coefficients. In particular,
\[
d_{n\lambda}(1)=\frac{n!}{(n-l)!\prod_a m_a!}.
\tag{5}
\]
The finite torus normalization in (4) follows from the Hall–Littlewood norm \(1/v_\lambda\), including the zero-part multiplicity \(m_0=n-l\). See [Venkateswaran, Section 3](https://arxiv.org/abs/1011.4734). We use the Cauchy and principal-specialization formulas in [Rains–Warnaar, Section 2.5](https://arxiv.org/abs/1506.02755); the deductions below are obtained from those identities in the displayed normalization.

Set
\[
q_r(W;X)=\mathsf h_r[(1-X)W],
\qquad
\sum_{r\ge0}q_r(W;X)z^r
=\prod_i\frac{1-Xzw_i}{1-zw_i}.
\]
The Cauchy identity and principal specialization give
\[
q_r(W;X)
=\sum_{\lambda\vdash r}\mathsf P_\lambda(W;y)e_\lambda(X;y),
\qquad
e_\lambda(X;y)
=y^{b(\lambda)-\binom l2}\prod_{a=0}^{l-1}(y^a-X).
\tag{6}
\]
One way to obtain the specialization is first to set \(X=y^M\), evaluate \(\mathsf Q_\lambda(1,y,\ldots,y^{M-1};y)\), and then use polynomiality in \(X\). Consequently the exact paired moment is
\[
\boxed{
B_{n,r}(X;y):=
\mathscr L_{n,y}[q_r(W;X)q_r(W^{-1};X)]
=\sum_{\substack{\lambda\vdash r\\l(\lambda)\le n}}
d_{n\lambda}(y)e_\lambda(X;y)^2.
}
\tag{7}
\]
This is a finite formula for every degree, without a stable-rank approximation.

Since \(q_r(W;X)/(1-X)\to P_r(W)\) as \(X\to1\), define
\[
c_\lambda(y)
=(-1)^{l-1}y^{b(\lambda)-\binom l2}(y;y)_{l-1}.
\]
Equation (7) gives every required trace moment:
\[
\boxed{
M_{n,j}(y):=\mathscr L_{n,y}[P_jP_{-j}]
=\sum_{\substack{\lambda\vdash j\\l(\lambda)\le n}}
d_{n\lambda}(y)c_\lambda(y)^2.
}
\tag{8}
\]
For example, \(M_{n,1}=(1-y^n)/(1-y)\), but (8) includes arbitrarily growing modes and all contributing partitions.

## Original coefficient norm

Let \(\|\cdot\|_{\mathrm{coef}}\) be scalar coefficient \(\ell^1\) norm. The exponents \(b(\lambda)-\binom l2\) are nonnegative. Equations (5) and (8) therefore imply
\[
\|M_{n,j}\|_{\mathrm{coef}}
\le\sum_{l=1}^{\min(n,j)}
4^{l-1}\binom nl\binom{j-1}{l-1}.
\tag{9}
\]
Indeed, the sum of \(1/\prod_a m_a!\) over partitions of \(j\) with length \(l\) equals \(\binom{j-1}{l-1}/l!\), by counting ordered compositions. Summing (9), for \(0<z<1\), proves
\[
\boxed{
\sum_{j\ge1}z^j\|M_{n,j}\|_{\mathrm{coef}}
\le\frac14\left[
\left(\frac{1+3z}{1-z}\right)^n-1
\right].
}
\tag{10}
\]
The same bound holds for the weighted Laurent coefficient norm after substituting \(y=x^{-1}\) at \(|x|=R\ge1\), since every power of \(y\) then has weight at most one.

Consider the actual complete quadratic source insertion from [batch 55](scalar-coalescent-flavor-current-55.md):
\[
\mathcal Q_n(W)=\sum_{j\ge1}x^jh_j^2P_jP_{-j}.
\]
At fixed strict transverse coefficient radii, after imposing \(q=xuv/p\), the Adams-letter norm satisfies \(\|h_j\|\le C_\beta e^{-\eta j}\). All scalar powers are still included with their weight \(R=e^{\kappa/N^2}\). Equation (10) then gives
\[
\boxed{
\left\|\mathscr L_{n,x^{-1}}[\mathcal Q_n]\right\|_{\mathrm{original\ four\ charges}}
=\left\|\sum_{j\ge1}x^jh_j^2M_{n,j}(x^{-1})\right\|
\le e^{C_{\beta,\kappa}(n+1)}.
}
\tag{11}
\]
Equal original monomials are grouped before taking the norm. The triangle inequality used to prove (11) may overestimate that norm, but does not change the charge grading or replace \(h_j^2\) by a different letter. The factor \(y^{E_n}\) in (3) has norm at most one.

## The actual fifth-root regulator

At the regulated value (2), the moment bound is much smaller than the coefficient bound. For each fixed \(0<z<1\),
\[
\boxed{
\sum_{j\ge1}z^j|M_{n,j}(\omega e^{-\kappa/N^2})|
\le C_{\kappa,z}(n+1),
\qquad 1\le n\le N.
}
\tag{12}
\]
The distinction between the core rank \(n\) and the regulator rank \(N\) is essential in the proof.

For a term of (8), put
\[
A=\left\lfloor\frac n5\right\rfloor
-\left\lfloor\frac{n-l}5\right\rfloor,
\qquad
B=\sum_a\left\lfloor\frac{m_a}5\right\rfloor,
\qquad
C=\left\lfloor\frac{l-1}5\right\rfloor.
\tag{13}
\]
These count respectively the multiples of five in the numerator tail of \(d_{n\lambda}\), its multiplicity denominators, and \((y;y)_{l-1}\). Nonmultiples of five in these products have a uniform lower bound in modulus, since their indices are at most \(n\le N\) and \(\delta N\to0\). For multiples of five, \(|1-y^a|\asymp\delta a\). It follows that
\[
|d_{n\lambda}(y)c_\lambda(y)^2|
\le C_0^l\delta^{A-B+2C}n^{A+2C}.
\tag{14}
\]
The denominator estimate may discard its positive integer factorial factors; this only enlarges the bound.

Write \(l=5k+s\), \(0\le s\le4\). Then \(B\le k\), \(A\ge k\), and \(A-B+2C\ge0\). Only after retaining the scale \(\delta=\kappa/N^2\) in (14) do we use \(N\ge n\) to obtain
\[
|d_{n\lambda}c_\lambda^2|
\le C_\kappa^l n^{2B-A-2C}
\le
\begin{cases}
C_\kappa^l n^{2-k},&s=0,\ k\ge1,\\
C_\kappa^l n^{-k},&1\le s\le4.
\end{cases}
\tag{15}
\]
This is an upper bound, not a substitution of \(\kappa/n^2\) for the regulator. In the dominant length-five term with one multiplicity equal to five, \(A=B=1\) and \(C=0\): the numerator zero is \(O(n/N^2)\), the denominator zero is \(O(1/N^2)\), and their ratio is \(O(n)\).

The weighted number of partitions of fixed length is
\[
\sum_{\lambda:\,l(\lambda)=l}z^{|\lambda|}
=\frac{z^l}{(z;z)_l}
\le\frac{z^l}{(z;z)_\infty}.
\tag{16}
\]
Combining (15) and (16) gives a geometric series in \(C_\kappa^5z^5/n\) for large \(n\), dominated by the length-five \(O(n)\) term and the bounded lengths one through four. The finitely many smaller ranks are bounded using (10). This proves (12), uniformly in \(n\le N\).

The complete physical mode decay now gives
\[
\boxed{
\left|\mathscr L_{n,y}[\mathcal Q_n]\right|
\le C_{\beta,\kappa}(n+1)
\quad\text{at the actual regulator (2).}
}
\tag{17}
\]
No mode cutoff or replacement by the exact root was used.

For comparison, the polynomial identity (8) can be evaluated exactly at the root. Write \(n=5M+s\), \(0\le s<5\), with \(M_{0,j}=0\). Then
\[
\boxed{
M_{n,j}(\omega)
=M_{s,j}(\omega)+25M\,\mathbf1_{5\mid j}.
}
\tag{18}
\]
To see this, \(c_\lambda(\omega)=0\) for \(l\ge6\), while \(d_{n\lambda}\) is a polynomial. For \(l\le4\), only \(l\le s\) survives, with the rank-\(s\) value. At length five, the only surviving multiplicity pattern is \(\lambda=(a^5)\), for which \(d_{n\lambda}(\omega)=M\) and \(c_\lambda(\omega)^2=25\). This exact-root identity is a useful diagnostic; the uniform bound (17) uses the nonzero original regulator.

## Growing physical paired degree

Let \(5\mid\ell\), \(n+\ell=N\), \(X=x^\ell\), and \(\epsilon=\delta\ell\). The actual regular cross source of batch 55 is
\[
\mathcal E_{X,n}
=\operatorname{PE}\left[(1-X)h
\left(zP_{-1}+\frac{x}{Xz}P_1\right)\right].
\]
Its original-charge coefficient insertions on the pure-\(u\) face are exactly
\[
[u^{2r}v^0p^0]\operatorname{CT}_z\mathcal E_{X,n}
=(x/X)^r q_r(W;X)q_r(W^{-1};X).
\tag{19}
\]
Thus (7) projects an entire actual source family. This is a statement about the extracted insertions (19); the complete physical coefficient also contains the residual core source in (3).

For a fixed \(0<z<1\), the following bound retains all paired degrees:
\[
\boxed{
\sum_{r\ge1}z^r
\left|(x/X)^rB_{n,r}(X;y)\right|
\le C_{\kappa,z}(n+1)\epsilon^2
\quad\text{at (2), with }5\mid\ell.
}
\tag{20}
\]
Factor the first term of \(e_\lambda\) in (6) as \(1-X\). Among its remaining factors, every index divisible by five obeys
\[
|y^a-X|\le C_\kappa\delta(a+\ell)
\le C_\kappa\delta N,
\qquad 1\le a\le l-1\le n-1.
\]
The numerator tail in \(d_{n\lambda}\) still has zeros of size \(\delta n\), and its denominators have zeros of size \(\delta\). With the counts (13),
\[
|d_{n\lambda}e_\lambda(X;y)^2|
\le C_\kappa^l\epsilon^2
\delta^{A-B+2C}n^A N^{2C}
\le C_\kappa^l\epsilon^2
\begin{cases}
n(n/N^2)^{k-1},&l=5k,\ k\ge1,\\
(n/N^2)^k,&l=5k+s,\ 1\le s\le4.
\end{cases}
\tag{21}
\]
Equation (16) sums these bounds geometrically for large \(N\). Also \(|x/X|\le1\). This proves (20) and shows explicitly why the scale in this estimate remains \(N^{-2}\).

There is a separate bound in the original scalar coefficient norm. Let \(\|\cdot\|_R\) include every Laurent scalar power with weight \(R\), and set
\(C_{n,r}(x)=(x/X)^rB_{n,r}(X;x^{-1})\), with \(X=x^\ell\). From (5)–(7),
\[
\|C_{n,r}\|_R
\le e^{2\kappa}
\sum_{l=1}^{\min(n,r)}4^l\binom nl\binom{r-1}{l-1}.
\tag{22}
\]
Indeed \(\|e_\lambda^2\|_R\le4^le^{2\kappa}\), and the factor \((x/X)^r\) has weight at most one. Therefore
\[
\begin{aligned}
\sum_{r\ge1}z^r\|C_{n,r}\|_R
&\le e^{2\kappa}
\left[\left(\frac{1+3z}{1-z}\right)^n-1\right],\\
\sum_{r=1}^K\|C_{n,r}\|_R
&\le e^{2\kappa}
\sum_{l=1}^{\min(n,K)}4^l\binom nl\binom Kl
\le e^{2\kappa}(1+4K)^n.
\end{aligned}
\tag{23}
\]
For \(K\le C_0N^2\), the logarithm of the last bound is \(O_{\kappa,C_0}(N\log N)\). Thus the whole projected paired packet through a quadratic original \(u\)-charge has subquadratic coefficient cost. No scalar-support restriction is inferred: these are actual Laurent scalar coefficients of a projected source component.

## Exact restoration of the physical core

The residual core source cannot be removed from (3). It does, however, have an exact closed generating-function description. Introduce auxiliary linear fields and let
\[
\mathcal C_n(y;\mathbf t,\mathbf s)
=\mathscr L_{n,y}
\left[\exp\sum_{j\ge1}(t_jP_j+s_jP_{-j})\right].
\tag{24}
\]
The same diagonalization gives
\[
\mathcal C_n
=\sum_{l(\lambda)\le n}d_{n\lambda}(y)
\mathsf Q_\lambda[\mathcal T;y]\,
\mathsf Q_\lambda[\mathcal S;y],
\qquad
p_j(\mathcal T)=\frac{jt_j}{1-y^j},\quad
p_j(\mathcal S)=\frac{js_j}{1-y^j}.
\tag{25}
\]
These are auxiliary fields, not a redefinition of the physical charge variables. Define
\[
\mathcal H_g=\sum_{j\ge1}\frac{g_j}{j}
\partial_{t_j}\partial_{s_j},
\qquad
\mathcal D_Q=\sum_{j\ge1}x^jh_j^2
\partial_{t_j}\partial_{s_j}.
\]
The complete physical core and its quadratic insertion are exactly
\[
\boxed{
\begin{aligned}
\mathscr P_n^{\mathrm{out}}[1]
&=y^{E_n}e^{-\sum_jg_j/j}
\left[e^{\mathcal H_g}\mathcal C_n\right]_{\mathbf t=\mathbf s=0},\\
\mathscr P_n^{\mathrm{out}}[\mathcal Q_n]
&=y^{E_n}e^{-\sum_jg_j/j}
\left[\mathcal D_Qe^{\mathcal H_g}\mathcal C_n\right]_{\mathbf t=\mathbf s=0}.
\end{aligned}
}
\tag{26}
\]
The differential operators commute, and each derivative inserts the exact indicated trace pair. At every fixed original transverse degree only finitely many source modes and derivative orders contribute, so (26) is an identity in the same original four-charge completion. In the strict analytic chamber it also agrees with the compact gauge integral.

The complete regular paired insertion is obtained from the same evolved generating function, evaluated at
\[
t_j=\frac{(1-X^j)h_j}{j}z^j,
\qquad
s_j=\frac{(1-X^j)h_j}{j}(x/X)^jz^{-j},
\tag{27}
\]
and then projected to the center constant term, with the same monomial and SU scalar factors as in (26). This gives the physical core insertion of \(\operatorname{CT}_z\mathcal E_{X,n}\). The scalar product \(\mathcal S_{X,n}\) is not included in the fields (27); the full defect remains \(\mathcal V_\ell=\operatorname{CT}_z(\mathcal S_{X,n}\mathcal E_{X,n})\), as in batch 55. The quadratic response and the complete regular paired insertion therefore have the exact source-specific hierarchy displayed here. It is infinite in paired degree; no finite closure or uniform bound for its full heat evolution is established here.

Equivalently, define the independent double-trace source function
\[
\mathcal Z_n(\boldsymbol\xi)
=\mathscr L_{n,y}\left[
\exp\sum_{j\ge1}\frac{\xi_j}{j}(P_jP_{-j}-1)
\right].
\]
The exact projected physical response is
\[
\boxed{
\mathscr P_n^{\mathrm{out}}[\mathcal Q_n]
=y^{E_n}\left.
\sum_{j\ge1}x^jh_j^2(1+j\partial_{\xi_j})
\mathcal Z_n(\boldsymbol\xi)\right|_{\boldsymbol\xi=\boldsymbol g}.
}
\tag{28}
\]
The moments in (8) are the evaluation at \(\boldsymbol\xi=0\); the required physical evaluation in (28) is at \(\boldsymbol\xi=\boldsymbol g\).

The bounds (11), (17), (20), and (23) are proved after the normalized scalar kernel and before the evolution \(e^{\mathcal H_g}\). They cannot be promoted by an unconditional total-variation comparison. The [physical conditioning obstruction](scalar-fifth-root-conditioning-obstruction-56.md) gives exponential measure conditioning for an actual two-scalar source at this regulator; it does not identify the denominator of an isolated exterior singleton current. The concrete remaining task is to control the heat-evolved physical moments in (26), or the paired specialization (27), with their original signs and charges.
