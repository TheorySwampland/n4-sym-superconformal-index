# Complete multirow pressure bound

Date: 2026-10-28. Status: evaluated complete-source row bound, awaiting independent review. The full signed pressure and the entropy proposition remain unresolved.

The actual-$p$ Macdonald trace can be summed over every symmetric degree while retaining an arbitrary prescribed set of row counts. At transverse radius $t=2/9$, the complete sector with at most $N/40$ rows has full four-phase upper pressure at most $1/400$. At $t=1/4$, the sector with at most $N/14$ rows has upper pressure at most $5/196$. These are below the corresponding rigorous gravitational allowances $191/62500$ and $27/1000$.

The bounds include every physical source mode and insertion order and the original SU normalization. They also prove zero pressure for every sublinear row cutoff. The complementary macroscopic-row trace is left explicit; no estimate for its full signed pressure is obtained.

## Exact source pairing

The [entry](../ENTRY.md) and [sixth continuation](../output/sixth-continuation.md) were read in full. Use the exact reference of [scalar-uniform-projection.md](scalar-uniform-projection.md):

\[
q=xuv/p,\qquad
A_m=\frac{1-x^m}{1-p^m},\qquad
H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m},
\qquad G=\sum_{m\ge1}\frac{A_mH_m}{m}.
\tag{1}
\]

For the Macdonald parameters $(p,x)$, define the two hook products

\[
c_\lambda=\prod_{s\in\lambda}(1-p^{a(s)}x^{l(s)+1}),
\qquad
c'_\lambda=\prod_{s\in\lambda}(1-p^{a(s)+1}x^{l(s)}),
\qquad b_\lambda=c_\lambda/c'_\lambda.
\tag{2}
\]

Here $a(s),l(s)$ are the arm and leg of the cell. Let $J_\lambda=c_\lambda P_\lambda$ and set

\[
F_\lambda(X;p,x)=J_\lambda[X/(1-x);p,x].
\tag{3}
\]

The ordinary Hall-dual polynomial is

\[
Q'_\lambda
=Q_\lambda[X(1-p)/(1-x);p,x]
=\frac{1}{c'_\lambda}F_\lambda[(1-p)X;p,x].
\tag{4}
\]

Write $\langle\ ,\ \rangle_{\rm H}$ for the standard bilinear Hall pairing. The exact diagonal source coefficient satisfies

\[
a_\lambda=[P_\lambda]T_HP_\lambda
=\frac{1}{c_\lambda c'_\lambda}
\left\langle F_\lambda,T_VF_\lambda\right\rangle_{\rm H},
\]
\[
\boxed{\qquad
V_m=(1-p^m)(1-x^m)H_m.
\qquad}
\tag{5}
\]

Indeed the Hall duality in (4) first gives
$a_\lambda=b_\lambda^{-1}
\langle Q'_\lambda,T_{AH}Q'_\lambda\rangle_{\rm H}$.
Both occurrences of the plethystic factor $1-p$ then move to the power-sum diagonal source, yielding (5). This is an algebraic bilinear identity, without complex conjugation.

For a set $\Sigma_N$ of partitions of length at most $N$, its original-index contribution is

\[
I_{N,\Sigma}
=\frac{R_N(p,x)e^{-G}}{D_N(x)}
\sum_{\lambda\in\Sigma_N}d_{N,\lambda}(p,x)a_\lambda,
\tag{6}
\]

with the exact reference and SU factors from the linked note. The proof below establishes absolute convergence of the relevant sums after the full source pairing in (5).

## Scalar hook cancellation

Write $\ell=\ell(\lambda)$ and let $m_j$ be the multiplicities of its positive row lengths. In $d_{N,\lambda}/b_\lambda$, the factors with no positive power of $p$ combine exactly to

\[
\mathcal Q_{N,\lambda}(x)
=\frac{(x;x)_N}
{(x;x)_{N-\ell}\prod_{j\ge1}(x;x)_{m_j}}.
\tag{7}
\]

This is a $q$-multinomial polynomial with nonnegative coefficients. Thus, for $|x|\le1$,

\[
|\mathcal Q_{N,\lambda}(x)|
\le \mathcal Q_{N,\lambda}(1)
=\frac{N!}{(N-\ell)!\prod_jm_j!}
\le N!.
\tag{8}
\]

To check (7), the zero-$p$ numerator factors of $d_{N,\lambda}$ occur in its first column and give $\prod_{i=1}^{\ell}(1-x^{N-i+1})$. The zero-$p$ factors of $c_\lambda$ occur at the end of each row; a group of $m_j$ equal rows gives exactly $(x;x)_{m_j}$. No root denominator is estimated before this cancellation.

Put

\[
L_t=(t;t)_\infty,\qquad
U_t=(-t;t)_\infty,\qquad
M_t=U_t/L_t,\qquad
\mathfrak A_t=M_t^2L_t^{-2}.
\tag{9}
\]

All remaining factors in $d_{N,\lambda}/b_\lambda$ have positive powers of $p$. Organizing their column powers and hook arms separately in each row gives, for $|p|\le t<1$,

\[
\left|\frac{d_{N,\lambda}}{b_\lambda}\right|
\le M_t^{2\ell}|\mathcal Q_{N,\lambda}(x)|,
\qquad
|c'_\lambda|^{-1}\le L_t^{-\ell}.
\]

Consequently

\[
\boxed{
\left|\frac{d_{N,\lambda}}{c_\lambda c'_\lambda}\right|
\le \mathfrak A_t^N N!,
\qquad \ell(\lambda)\le N.}
\tag{10}
\]

The bound is uniform in the unbounded degree $|\lambda|$ and in every scalar phase. Its logarithm is $O_t(N\log(N+1))$.

## Positive Schur comparison after source assembly

The coefficients of $F_\lambda(X;p,x)$ in the Schur basis are the original Kostka–Macdonald polynomials. They are nonnegative polynomials in $p,x$, by [Haiman's Macdonald positivity theorem](https://arxiv.org/abs/math/0010246). The relation with the modified convention is
$F_\lambda(X;p,x)=x^{n(\lambda)}
\widetilde H_\lambda(X;p,x^{-1})$; the known $x$-degree bound $n(\lambda)$ makes the reversal polynomial. Thus, if

\[
F_\lambda(X;p,x)=\sum_\mu k_{\mu\lambda}(p,x)s_\mu(X),
\]

then

\[
|k_{\mu\lambda}(p,x)|\le k_{\mu\lambda}(t,1)
\quad\text{when }|p|\le t,\ |x|\le1.
\tag{11}
\]

The specialization $P_\lambda(p,1)=m_\lambda$ is [Macdonald's equation (3.13)](https://www.mat.univie.ac.at/~slc/opapers/s20macdonald.pdf#page=21). Taking its standard Hall dual in (4) gives

\[
\boxed{
F_\lambda(X;t,1)
=\left[\prod_{i=1}^{\ell}(t;t)_{\lambda_i}\right]
h_\lambda[X/(1-t)].}
\tag{12}
\]

The scalar prefactor in brackets is positive and at most one.

The complete physical virtual alphabet in (5) is

\[
V=(1-p)(1-x)\frac{u+v-uv-q}{1-q}.
\tag{13}
\]

Expand only this exact rational alphabet into positive and negative letters, $V=\mathcal A-\mathcal B$. At the original torus

\[
|x|=r\le1,\qquad |u|=|v|=|p|=t,\qquad |q|=rt\le t,
\tag{14}
\]

the absolute letters in each of $\mathcal A,\mathcal B$ are bounded by the same positive alphabet $\mathcal S_t$, with power sums

\[
p_m[\mathcal S_t]
=\frac{3t^m+4t^{2m}+t^{3m}}{1-t^m}.
\tag{15}
\]

For example, the positive numerator letters are
$u,v,p uv,pq,xuv,xq,pxu,pxv$; their radius sum is bounded by
$3t+4t^2+t^3$. The negative numerator letters have the same radius count. The denominator supplies every $q$-descendant, so no mode or derivative order has been dropped.

Let $\omega$ act by $p_m\mapsto(-1)^{m-1}p_m$, and set
$\mathcal B_t=\mathcal S_t+\omega\mathcal S_t$.
The skew Schur formula for a difference of alphabets proves

\[
|s_\kappa[V]|
\le s_\kappa[\mathcal S_t+\omega\mathcal S_t]
=s_\kappa[\mathcal B_t]\ge0.
\tag{16}
\]

This remains valid for the countable alphabets by absolute convergence at strict $t$.

For the ordinary Hall pairing,

\[
\langle s_\mu,T_Vs_\nu\rangle_{\rm H}
=\sum_\kappa g_{\mu\nu\kappa}s_\kappa[V],
\tag{17}
\]

where $g_{\mu\nu\kappa}$ are nonnegative symmetric-group Kronecker coefficients. Equations (11), (16), and (17) therefore give a bound on the already assembled bilinear source:

\[
\begin{aligned}
\left|\langle F_\lambda,T_VF_\lambda\rangle_{\rm H}\right|
&\le
\langle F_\lambda(t,1),T_{\mathcal B_t}F_\lambda(t,1)\rangle_{\rm H}\\
&\le
\left\langle h_\lambda,
T_{\mathcal B_t/(1-t)^2}h_\lambda\right\rangle_{\rm H}.
\end{aligned}
\tag{18}
\]

This is an upper comparison for the exact signed shape contribution. It asserts neither positivity of the original index nor a common positive metric for the original Macdonald operators.

## Row kernel and complete degree sum

Define the positive-coefficient generating function

\[
\mathcal F_t(z)
=\exp\left[
2\sum_{\substack{m\ge1\\m\ {\rm odd}}}
\frac{z^m(3t^m+4t^{2m}+t^{3m})}
{m(1-t^m)^3}\right].
\tag{19}
\]

It is analytic for $|z|<1/t$. Positivity follows also from its product form: each equal boson/fermion pair contributes $(1+az)/(1-az)$, and the two extra alphabets $1/(1-t)$ retain positive letter weights.

The complete-symmetric Cauchy identity evaluates the last pairing in (18):

\[
\left\langle h_\lambda,
T_{\mathcal B_t/(1-t)^2}h_\lambda\right\rangle_{\rm H}
=[z^\lambda w^\lambda]\prod_{i,j=1}^{\ell}
\mathcal F_t(z_iw_j).
\tag{20}
\]

Set

\[
C_t=\log\mathcal F_t(1).
\]

The full degree sum can be performed directly. Fix $L$ and pad every partition of length at most $L$ with zeros to an $L$-tuple. Its coefficient in (20) is unchanged when the product is enlarged to $L$ variables on each side: extracting zero powers in the extra variables selects the constant term one in their factors. The padded partitions index distinct diagonal monomials. They form a subset of all monomials of the positive-coefficient series. Therefore

\[
\boxed{
\sum_{\ell(\lambda)\le L}
\left|\langle F_\lambda,T_VF_\lambda\rangle_{\rm H}\right|
\le
\left.\prod_{i,j=1}^L\mathcal F_t(z_iw_j)
\right|_{z_i=w_i=1}
=e^{C_tL^2}.}
\tag{21}
\]

The sum includes all symmetric degrees. Its finiteness follows from $t<1$, which puts the point $z_i=w_j=1$ strictly inside the domain of the source kernel. It does not require every individual physical activity to have modulus below one.

For $0\le L\le N$, let $\Sigma_N$ be any set of partitions with $\ell(\lambda)\le L$. Equations (5), (10), and (21) prove

\[
\boxed{
\sum_{\lambda\in\Sigma_N}
|d_{N,\lambda}a_\lambda|
\le
\mathfrak A_t^N N!\exp\{C_tL^2\}.}
\tag{22}
\]

Every degree and source order has been summed. In particular, taking $L=N$ proves absolute convergence of the full physical finite-rank Macdonald shape series, locally uniformly on compact subsets of the strict physical chamber with the radii in (14). Its equality with the completed trace follows first near zero transverse grading, where the original marked integral supplies the formal identity, and then by analytic continuation under (22).

The singlet bound needed here holds for every fixed $t<1$, including $t=1/4$, without a subunit first-activity assumption. Directly from (1),

\[
|H_m|\le\frac{(3+t)t^m}{1-t},\qquad
|A_m|\le\frac2{1-t},
\qquad
|G|\le
\frac{2(3+t)}{(1-t)^2}\bigl[-\log(1-t)\bigr].
\]

This is finite and independent of rank and phase. Now take $r_N=e^{-\tau/N^2}$, with fixed $\tau>0$. Combining this bound with the reference product bound $|R_N|\le M_t$ and the scalar denominator estimate gives uniformly subquadratic logarithmic cost for all factors $R_Ne^{-G}/D_N$ in (6). Therefore

\[
\boxed{
\limsup_N\frac1{N^2}
\log\left(1+\sup_{\mathbb T^4}|I_{N,\Sigma}|\right)
\le C_t\limsup_N\frac{L_N^2}{N^2}.}
\tag{23}
\]

This gives zero pressure for every $L_N=o(N)$ and an explicit quadratic cost for macroscopic row fractions. It is valid for every selected subfamily, including selected degree ranges and repeated-row multiplicities.

## Evaluated macroscopic row fraction

At $t=2/9$, the $m=1$ term in $C_t$ is $1276/343$. For $m\ge3$, put $s=t^m<1/90$ and use

\[
\frac{3+4s+s^2}{(1-s)^3}<\frac{16}{5}.
\]

The full odd tail is bounded by the larger geometric tail

\[
2\sum_{\substack{m\ge3\\m\ {\rm odd}}}
\frac{3t^m+4t^{2m}+t^{3m}}{m(1-t^m)^3}
\le\frac{32}{15}\frac{(2/9)^3}{1-2/9}
=\frac{256}{8505}.
\]

Hence

\[
C_{2/9}
<\frac{1276}{343}+\frac{256}{8505}<4.
\tag{24}
\]

Taking $L_N=\lfloor N/40\rfloor$ in (23) proves

\[
\boxed{
\mathcal P^+_{\ell\le N/40}(2/9)\le\frac1{400}
<\frac{191}{62500}.}
\tag{25}
\]

At $t=1/4$, the first term is $130/27$. For $m\ge3$, $s\le1/64$ gives
$(3+4s+s^2)/(1-s)^3<13/4$.
Thus

\[
C_{1/4}
<\frac{130}{27}
+\frac{13}{6}\frac{(1/4)^3}{1-1/4}
=\frac{4199}{864}
<5.
\tag{26}
\]

Taking $L_N=\lfloor N/14\rfloor$ gives

\[
\boxed{
\mathcal P^+_{\ell\le N/14}(1/4)\le\frac5{196}
<\frac{27}{1000}.}
\tag{27}
\]

These are fixed rational estimates of the complete source kernel. No finite-rank sampling or numerical optimization is used.

## Original coefficient and Gaussian transfer

Let $f_{N,L}(a)$ be the original four-charge coefficients of (6), with all shapes of length at most $L_N$ retained. For $\beta=-\log t$ and $h(\alpha)=\alpha_2+\alpha_3+\alpha_4$, the physical Cauchy weight gives

\[
s_+^{\,\le L}(\alpha)
\le\max\{0,\beta h(\alpha)+C_t\limsup(L_N/N)^2\}.
\tag{28}
\]

For the entire four-charge localized norm, completing the square gives

\[
\limsup_N\frac1{N^2}\log\|f_{N,L}\|_{\kappa,\alpha}
\le\beta h(\alpha)+C_t\limsup(L_N/N)^2
+\frac{3\beta^2}{4\kappa}.
\tag{29}
\]

The Gaussian sum is over the full charge lattice; no charge tail has been omitted.

The [gravitational allowance theorem](scalar-pressure-tolerance.md) supplies the following fixed interior targets:

| Radius | Target $\alpha$ | Lower bound on $\widehat s_{\rm dress}(\alpha)-\beta h(\alpha)$ |
| --- | --- | --- |
| $2/9$ | $(1,1035/21296,1035/21296,0)$ | $191/62500$ |
| $1/4$ | $(1,544/3375,544/3375,0)$ | $27/1000$ |

Thus (25) and (27) give strict original coefficient-sector gaps. Both remain strict in (29) for every $\kappa\ge4096$.

For $t=2/9$, use $\log(9/2)<8/5$:

\[
\frac{191}{62500}-\frac1{400}
-\frac{3\log^2(9/2)}{4\kappa}
>\frac{349}{4000000}>0,
\qquad \kappa\ge4096.
\tag{30}
\]

For $t=1/4$, use $\log4<7/5$ and
$147/409600<18/49000$:

\[
\frac{27}{1000}-\frac5{196}
-\frac{3\log^2 4}{4\kappa}
>\frac{11}{9800}>0,
\qquad \kappa\ge4096.
\tag{31}
\]

Consequently the proposed entropy equality at either target is equivalent to the same equality for the exact complementary coefficient array $c_N-f_{N,L}$. The usual added-one triangle argument preserves both the lower and upper local rates above the displayed discarded cap.

The estimate is pointwise on the full torus and bounds the absolute sum over the selected shapes. It can therefore also control the selected row sector on any restricted phase region. At $2/9$, one may first delete the previously controlled full-index tube $|\arg u+\arg v|\le1/50$, then delete rows $\ell\le N/40$ on its phase complement. The joint discarded pressure is at most $1/400$, and the retained object is the complete row range $\ell>N/40$ on that transverse complement. This intersection does not rely on restricting a global coefficient bound after extraction.

## Remaining trace

The new estimate evaluates a complete family with macroscopic row count and no degree cutoff. It also supplies absolute convergence of the actual physical finite-rank shape expansion. It is an upper estimate after the exact source pairing, not a replacement of the physical index by an unsigned observable.

For the full row range $L=N$, (23) gives the valid but much larger cap $C_t$; it does not meet either gravitational allowance. The remaining rows above $N/40$ or $N/14$ still require a stronger signed assembly estimate or an actual signed obstruction. No uniform small-pressure theorem, dressed coefficient lower bound, or counterexample to the universal entropy equality is claimed.
