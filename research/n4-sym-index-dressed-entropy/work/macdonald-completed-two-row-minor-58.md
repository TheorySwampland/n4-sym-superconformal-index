# Completed two-row minor with the full insertion

Date: 2026-10-27. Batch 58, from commit 4d1f018. The refined Hall–Littlewood Cauchy identity isolates the complete two-row input sector after an exact subtraction of the vacuum and row terms. A subset expansion then converts its apparent quadratic prefactor into interactions among at most four marked eigenvalues, multiplying an ordinary Cauchy complementary minor. Each term has exactly two \(y\)-denominator edges; all input sizes have already been summed.

The same calculation gives a normalized complementary-minor identity for every fixed input length \(r\), with at most \(2r\) marked letters. These are exact identities with an arbitrary finite insertion and therefore apply coefficientwise to the complete physical source. A bound for the remaining continued marked period is separate from the identity.

The [entry](../ENTRY.md) and current report were read, and the style-markdown skill is used. This continues the [completed row cofactor](macdonald-completed-row-cofactor-57.md). There is no numerical work, old rerun, independent review, report edit, or commit in this derivation.

## Refined coefficient and subtraction

Let
\[
\begin{aligned}
C_q(U)_{ij}&=(1-qU_i/U_j)^{-1},\\
W_{N,x}(U)&=
\frac{\prod_{i\ne j}(1-U_i/U_j)}
{\prod_{i,j}(1-xU_i/U_j)},\\
\mathcal H_{N,x}^{(1)}[G]
&=\frac1{N!}\operatorname{CT}_U W_{N,x}(U)G(U),\\
\mathcal L_{N,r}(U;y,\theta)
&=\sum_{\ell(\lambda)=r}
y^{|\lambda|}b_\lambda(\theta)
P_\lambda(U;\theta)P_\lambda(U^{-1};\theta).
\end{aligned}
\tag{1}
\]
In particular, \(\mathcal L_{N,0}=1\). Define
\[
\mathcal Q_{N,r}[F]
=\mathcal H_{N,x}^{(1)}[F\,\mathcal L_{N,r}].
\tag{2}
\]
The input partition is chosen before multiplication by \(F\).

The refined identity of Betea, Wheeler, and Zinn-Justin, [*Refined Cauchy/Littlewood identities and six-vertex model partition functions: II*, Corollary 2, equation (51)](https://arxiv.org/pdf/1405.7035), reads
\[
\sum_{r=0}^N (u;\theta)_{N-r}\mathcal L_{N,r}
=
\frac{\prod_{i,j}(1-\theta yU_i/U_j)}
{y^{N(N-1)/2}\Delta(U)\Delta(U^{-1})}
\det[C_y-uC_{\theta y}].
\tag{3}
\]
Here \((u;\theta)_m=\prod_{j=0}^{m-1}(1-u\theta^j)\), so its first factor is \(1-u\).

Put
\[
A_N=\frac{N(N-1)}2,\qquad
T=C_{\theta y}^{-1}C_y.
\]
The Cauchy determinant gives the pointwise simplification
\[
\sum_{r=0}^N (u;\theta)_{N-r}\mathcal L_{N,r}
=\theta^{A_N}\det(T-uI).
\tag{4}
\]
This is a generic-parameter rational identity. Apparent singularities of this matrix presentation at \(y=0\) are removed by its complete signed expression.

Taking coefficient \(u^{N-r}\) yields
\[
\boxed{
\mathcal R_r:=
\theta^{rN-r(r+1)/2}e_r(T)
=\sum_{\ell=0}^r
\begin{bmatrix}N-\ell\\r-\ell\end{bmatrix}_{\theta}
\mathcal L_{N,\ell}.
}
\tag{5}
\]
The Gaussian binomial coefficients are polynomials. The inverse triangular relation is
\[
\mathcal L_{N,r}
=\sum_{k=0}^r
(-1)^{r-k}\theta^{(r-k)(r-k-1)/2}
\begin{bmatrix}N-k\\r-k\end{bmatrix}_{\theta}
\mathcal R_k.
\tag{6}
\]
The first two cases are
\[
\mathcal L_{N,1}
=\theta^{N-1}\operatorname{Tr}T-[N]_\theta,
\tag{7}
\]
and
\[
\boxed{
\mathcal L_{N,2}
=\theta^{2N-3}e_2(T)
-\theta^{N-1}[N-1]_\theta\operatorname{Tr}T
+\theta\begin{bmatrix}N\\2\end{bmatrix}_{\theta}.
}
\tag{8}
\]
Thus coefficient \(u^{N-2}\) does not equal the two-row sector by itself. Equation (8) performs both required subtractions.

Although (4) absorbs the quadratic prefactor into a determinant ratio, multiplying it by \(W_{N,x}\) does not automatically cancel that ratio at \(\theta=x^{-1}\). The marked reduction below is the additional step.

## Subset expansion and positive rank-\(r\) kernel

For \(I\subseteq[N]\) of size \(r\), define
\[
A_I(U;\theta)
=\prod_{\substack{i\in I\\k\notin I}}
\frac{U_i-\theta U_k}{U_i-U_k}.
\tag{9}
\]
Splitting the Hall–Littlewood symmetrization into the positive-part and zero-part permutation blocks gives, for \(\ell(\lambda)=r\),
\[
P_\lambda(U;\theta)
=\sum_{|I|=r}A_I(U;\theta)P_\lambda(U_I;\theta).
\tag{10}
\]
The zero-part symmetrizer cancels its normalization. Consequently,
\[
\mathcal L_{N,r}
=\sum_{\substack{|I|=r\\|J|=r}}
A_I(U;\theta)A_J(U^{-1};\theta)
\mathcal B_r(U_I,U_J;y,\theta),
\tag{11}
\]
where
\[
\mathcal B_r(a,b;y,\theta)
=\sum_{\ell(\lambda)=r}
y^{|\lambda|}b_\lambda(\theta)
P_\lambda(a;\theta)P_\lambda(b^{-1};\theta).
\]

There are two equivalent ways to apply (3) at rank \(r\). Directly, \(u=1\) kills every partition with a zero part and gives
\[
\mathcal B_r(a,b;y,\theta)
=
\frac{D_{\theta y}(a,b)}
{y^{r(r-1)/2}\Delta(a)\Delta(b^{-1})}
\det[C_y(a,b)-C_{\theta y}(a,b)],
\tag{12}
\]
where
\[
D_q(a,b)=\prod_{i,j=1}^r(1-qa_i/b_j).
\]
Alternatively, writing \(\lambda=\nu+(1^r)\) gives
\[
b_\lambda(\theta)
=b_\nu(\theta)(\theta;\theta)_{r-\ell(\nu)},
\qquad
P_\lambda(a)=\Bigl(\prod_i a_i\Bigr)P_\nu(a).
\]
The shifted \(\nu\)-sum therefore uses \(u=\theta\), together with the explicit factor \(y^r\prod_i a_i/b_i\). This shift is essential: \(u=\theta\) without that factor does not project onto positive length \(r\).

Both forms give the same expression because
\[
C_y(a_i,b_j)-C_{\theta y}(a_i,b_j)
=\frac{y(1-\theta)a_i/b_j}
{(1-ya_i/b_j)(1-\theta ya_i/b_j)}.
\]
Factoring its row, column, and scalar factors in (12), and expanding the determinant, yields
\[
\boxed{
\begin{aligned}
\mathcal B_r(a,b;y,\theta)
={}&
\frac{y^{r-r(r-1)/2}(1-\theta)^r
 \prod_i(a_i/b_i)}
{\Delta(a)\Delta(b^{-1})}
\,\mathcal Z_r(a,b;y,\theta),\\
\mathcal Z_r
={}&\sum_{\pi\in\mathfrak S_r}\operatorname{sgn}(\pi)
\frac{\displaystyle
 \prod_{i=1}^r\prod_{j\ne\pi(i)}
 (1-\theta ya_i/b_j)}
{\displaystyle\prod_{i=1}^r(1-ya_i/b_{\pi(i)})}.
\end{aligned}
}
\tag{13}
\]
All \(\theta y\) denominators have disappeared. There are exactly \(r\) \(y\)-denominator factors per permutation term, and \(r(r-1)\) finite numerator factors. For \(r\ge4\), the displayed negative prefactor power of \(y\) is cancelled by the complete alternating sum; it is not an additional input-size singularity.

## Cauchy complementary minor

For subsets \(I,J\) of size \(r\), let
\[
\begin{aligned}
D_q(I,J)&=\prod_{i\in I,j\in J}(1-qU_i/U_j),\\
V_x(I)&=\prod_{\substack{i,k\in I\\i\ne k}}(1-xU_i/U_k),\\
\mathcal M_{I,J}(C_x)
&=(-1)^{\sum_{i\in I}i+\sum_{j\in J}j}
\det C_x[I^c,J^c].
\end{aligned}
\tag{14}
\]
Subsets and minors use the original increasing index order. Put \(n=N-r\), \(a=U_I\), and \(b=U_J\).

At \(\theta=x^{-1}\), the exact cancellation is
\[
\boxed{
\begin{aligned}
W_{N,x}A_I(U;x^{-1})A_J(U^{-1};x^{-1})
={}&x^{-2rn-n(n-1)/2}
\left(\frac{\prod_j b_j}{\prod_i a_i}\right)^r
\Delta(a)\Delta(b^{-1})\\
&\times
\frac{D_x(I,J)}{D_x(I,I)D_x(J,J)}
\,\mathcal M_{I,J}(C_x).
\end{aligned}
}
\tag{15}
\]
Only marked-to-marked factors remain outside the complementary minor.

Here is the algebra behind (15). Reversing each cross ratio in (9) gives
\[
A_I(U;x^{-1})
=x^{-rn}\frac{D_x(I,I^c)}
{\prod_{i\in I,k\notin I}(1-U_i/U_k)}.
\]
The inverse-alphabet factor has the analogous cross block \(D_x(J^c,J)\). Splitting the two Vandermondes across \(I,I^c\) and \(J,J^c\) produces the complementary-minor sign and the monomial ratio in (15). The remaining denominator products simplify by
\[
\frac{D_x(I,I^c)D_x(J^c,J)D_x(I^c,J^c)}
{D_x([N],[N])}
=\frac{D_x(I,J)}{D_x(I,I)D_x(J,J)}.
\tag{16}
\]
Finally apply the Cauchy determinant formula to the \(n\times n\) complementary block. This proves (15) without estimating or dropping any quadratic factor.

Combining (11), (13), and (15), the Vandermondes of the marked alphabets cancel. Since
\[
D_x(I,I)=(1-x)^rV_x(I),
\]
the normalized general short-input identity, for \(1\le r\le N\), is
\[
\boxed{
\begin{aligned}
\mathcal Q_{N,r}[F](x,y;x^{-1})
={}&
\frac{(-1)^r
 x^{-A_N-rN+3r(r-1)/2}
 y^{r-r(r-1)/2}}
{N!(1-x)^r}
\operatorname{CT}_U F(U)\\
&\times\sum_{\substack{|I|=r\\|J|=r}}
\left(\frac{\prod_{j\in J}U_j}
{\prod_{i\in I}U_i}\right)^{r-1}
\mathcal M_{I,J}(C_x)
\frac{D_x(I,J)}{V_x(I)V_x(J)}
\mathcal Z_r(U_I,U_J;y,x^{-1}).
\end{aligned}
}
\tag{17}
\]
This is the complete length-\(r\) sector, not the sector of lengths at most \(r\). Equation (8) and the subset derivation isolate the same sector. At \(r=1\), (17) is exactly the cofactor identity proved in batch 57. At \(r=N\), the complementary determinant is the empty determinant, equal to one.

## Two-row formula

Take \(r=2\), with \(I=\{a_1,a_2\}\), \(J=\{b_1,b_2\}\) denoting the corresponding eigenvalue sets. Then
\[
\begin{aligned}
H_2(a,b;x,y)
={}&
\frac{(1-(y/x)a_1/b_2)(1-(y/x)a_2/b_1)}
{(1-ya_1/b_1)(1-ya_2/b_2)}\\
&-
\frac{(1-(y/x)a_1/b_1)(1-(y/x)a_2/b_2)}
{(1-ya_1/b_2)(1-ya_2/b_1)}.
\end{aligned}
\tag{18}
\]
The complete answer is
\[
\boxed{
\begin{aligned}
\mathcal Q_{N,2}[F](x,y;x^{-1})
={}&
\frac{x^{-A_N-2N+3}y}{N!(1-x)^2}
\operatorname{CT}_U F(U)\\
&\times
\sum_{\substack{|I|=2\\|J|=2}}
\frac{b_1b_2}{a_1a_2}
\mathcal M_{I,J}(C_x)
\frac{D_x(I,J)}{V_x(I)V_x(J)}
H_2(a,b;x,y).
\end{aligned}
}
\tag{19}
\]
No sum over partition size remains. The only \(y\)-denominators are the two displayed in each term of (18). The remaining marked interaction has at most four \(x\)-denominator factors.

A complementary-minor permutation maps rows \(I^c\) to columns \(J^c\). Its graph has ordinary cycles and open paths from \(J\setminus I\) to \(I\setminus J\); common marked vertices are absent from that minor. Adding a matching from \(I\) to \(J\), as in either term of (18), makes a full permutation with two colored edges. The other denominator edges are confined to the marked alphabet.

For clarity, the marked interaction simplifies according to the overlap.

* If \(I,J\) are disjoint, its only zero-color marked cycles are the two internal 2-cycles on \(I\) and \(J\).
* If \(I=\{a,c\}\), \(J=\{b,c\}\), then
  \[
  \frac{D_x(I,J)}{V_x(I)V_x(J)}
  =\frac{(1-x)(1-xa/b)}
  {(1-xc/a)(1-xb/c)}.
  \tag{20}
  \]
  The remaining marked edges form the path \(b\to c\to a\), parallel to the complementary minor's open path. They create no zero-color cycle.
* If \(I=J\), the interaction is
  \[
  \frac{D_x(I,I)}{V_x(I)^2}
  =\frac{(1-x)^2}{V_x(I)},
  \tag{21}
  \]
  leaving only one internal marked 2-cycle.

After separating the disjoint bulk cycles and compressing each of the at most two open paths to one edge, the core has at most four marked vertices and eight denominator edges: two compressed paths, two colored edges, and at most four internal marked edges. The overlap cancellations can reduce that count. The marked core is therefore bounded independently of input size and of \(N\). This reduction is stronger than retaining a raw product with \(N^2\) factors.

## Internal cancellation at the scalar wall

The two terms of (18) must remain together when a marked pair becomes antipodal. Let
\[
q=\frac{a_1a_2}{b_1b_2},\qquad
\Delta_a=a_1-a_2,\qquad
\Delta_{b^{-1}}=b_1^{-1}-b_2^{-1}.
\]
A direct factorization gives
\[
\boxed{
H_2
=\frac{(y/x)\Delta_a\Delta_{b^{-1}}}
{D_y(I,J)}
\left[
(x+1)\left(1+\frac{y^2}{x}q\right)
-y(a_1+a_2)(b_1^{-1}+b_2^{-1})
\right].
}
\tag{22}
\]
For example, multiply (18) by \(D_y(I,J)\), write
\[
s_{\rm d}=a_1/b_1+a_2/b_2,\qquad
s_{\rm o}=a_1/b_2+a_2/b_1,
\]
and use
\[
s_{\rm o}-s_{\rm d}
=-\Delta_a\Delta_{b^{-1}}.
\]
The resulting difference of two quadratics gives (22).

At \(x=-1\), the kernel vanishes whenever either marked pair is antipodal. A single marked 2-cycle therefore loses its leading wall pole after the signed internal kernel has been assembled. Two simultaneous marked-pair poles require more care: their common factor \(x+1\) is only first order in
\[
h=1-x^2,\qquad x=-\sqrt{1-h}.
\]
Thus the double-pair block loses at least one pole, but it need not lose both.

More explicitly, at \(a=(a,-a)\), \(b=(b,-b)\), and \(\rho=a/b\),
\[
H_2
=\frac{4(y/x)\rho(x+1)
 (1+(y^2/x)\rho^2)}
 {(1-y^2\rho^2)^2}.
\tag{23}
\]
After \(y=x/p\),
\[
\left.[h]H_2(a,-a;b,-b;x,x/p)\right.
=\frac{2p\rho}{p^2-\rho^2}.
\tag{24}
\]
This is generally nonzero. Estimating the two terms of (18) separately would lose the cancellation and create an artificial extra wall pole. Declaring both marked poles removable would also be incorrect.

## Full insertion and continuation

Equations (17) and (19) are first established in the common defining chamber and then continued as complete rational constant-term functionals. Physical substitution is
\[
x=-\sqrt{1-h},\qquad y=x/p,\qquad\theta=x^{-1}.
\tag{25}
\]
The marked periods after this substitution retain the inherited continuation. Re-expanding every \(y\)-denominator on an ordinary physical torus without its crossed contributions is not justified by the algebraic reduction.

The complete source is retained by taking
\[
\begin{aligned}
F(U)&=f(X_N(U))\mathcal S^G(U),\\
\mathcal S^G(U)
&=\exp\left(\sum_{n\ge1}\frac{\delta_n}{n}\chi_n^G(U)\right),\\
\delta_n
&=\frac{z^n(1-x^n)(1+p^n)(1-x^np^{-n})}{1-(xz)^n},\\
\chi_n^U&=p_n(U)p_{-n}(U),\qquad
\chi_n^{SU}=\chi_n^U-1.
\end{aligned}
\tag{26}
\]
Every \(z\)-coefficient is a finite Laurent insertion, so (17) holds coefficientwise at every original source degree. There is no enlargement of the source cutoff and no cutoff on input partition size.

The physical currents from length \(r\) are
\[
\begin{aligned}
\mathcal I_{N,r}^U[f]
&=(-p)^{N^2}
 \mathcal Q_{N,r}[f(X_N)\mathcal S^U](x,x/p;x^{-1}),\\
\mathcal I_{N,r}^{SU}[f]
&=(-p)^{N^2-1}\frac{(1+s)(p+s)}{p-1}
 \mathcal Q_{N,r}[f(X_N)\mathcal S^{SU}](x,x/p;x^{-1}),
\qquad s=\sqrt{1-h}.
\end{aligned}
\tag{27}
\]
The original filter, the full scalar source subtraction, the abelian inverse, and all subsequent scalar-residue weights remain present.

The result supplies an exact finite marked carrier for the complete two-row family and for general fixed input length. It does not replace the remaining inherited marked-period completion or its source norm by the absolute value of the displayed rational kernel.
