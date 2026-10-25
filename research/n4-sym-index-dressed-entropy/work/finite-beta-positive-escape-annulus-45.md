# Positive escape annulus and cross-resultant bound

Date: 2026-10-25. Batch 45, baseline `fd973bf`. Every existing positive-coefficient stationary cell on the real branch connected to escape has a quantitative separating annulus. The ratio of the largest minority-root modulus to the smallest majority-root modulus is at most
\begin{equation}
1-\frac{2}{nk+1+nk\delta},\qquad \lambda=1+\delta>1.
\tag{1}
\end{equation}
Its cross-resultant has modulus between $e^{-nk\delta/2}$ and one. These bounds follow from the exact sum of stationary forces and positive companion matrices; they do not require a small individual coefficient or a fixed color fraction.

At $\delta=t/(n+k)^2$ with bounded $t>0$, the annulus gap is at least of order $(nk)^{-1}$ and the cross-resultant is bounded below by $e^{-t/8}$. In an explicit common-scale gauge, the full Sylvester multiplication inverse has polynomial coefficient norm. The full cross-cluster Bloch harmonic expansion also has a uniform finite truncation with polynomially many modes. These conclusions remove quantitative separation and multiplication-inverse assumptions for an **existing** positive stationary branch. They do not prove continuation of that branch, invertibility of its stationary optical block, or a full-frequency zero gap.

The [entry](../ENTRY.md) was reread in full. The inputs are the [positive coefficient chart](finite-beta-escape-positive-coefficient-schur-44.md), [general escape branch](finite-beta-general-escape-bloch-normal-form-44.md), and [exact Fourier cross block](finite-beta-escape-fourier-cross-block-44.md). This is a new analytic derivation. No numerical calculation, earlier-certificate rerun, or independent review is used.

## Positive roots and separation

Let $1\le n\le k$, $l=n+k$, and consider a finite stationary solution
\begin{equation}
A(z)=z^n-\sum_{p=1}^{n}\alpha_pz^{n-p},\qquad
B(z)=z^k+\sum_{q=1}^{k-1}\beta_qz^{k-q}-1,
\qquad \alpha_p,\beta_q\ge0,\quad\alpha_n>0.
\tag{2}
\end{equation}
Write its roots as $a_1,\ldots,a_n$ and $b_1,\ldots,b_k$. The full stationary equation is
\begin{equation}
z(AB)''-(l-1-k\lambda)A'B-(l-1+n\lambda)AB'=0.
\tag{3}
\end{equation}
Equivalently, at each root $w_i$,
\begin{equation}
\sum_{j\ne i}\frac{w_i+w_j}{w_i-w_j}
=-\lambda h_i,\qquad
h_i=k\text{ on }A,\quad h_i=-n\text{ on }B.
\tag{4}
\end{equation}
The roots are assumed distinct, as on the regular escape branch under consideration.

There is exactly one positive root $a$ of $A$. Indeed,
$\sum_p\alpha_p x^{-p}$ decreases strictly from infinity to zero as $x$ increases from zero to infinity. At any complex root, the triangle inequality gives
\begin{equation}
1\le\sum_p\alpha_p|a_i|^{-p},
\qquad |a_i|\le a.
\tag{5}
\end{equation}
The positive root is simple because the derivative of that decreasing function is nonzero. Similarly, $B$ has exactly one positive root $b$, it is simple, and
\begin{equation}
1\le |b_j|^k+\sum_q\beta_q|b_j|^{k-q},
\qquad |b_j|\ge b.
\tag{6}
\end{equation}
Both bounds are attained at the positive roots. Notice also that $b\le1$.

On the small positive branch leaving $A=z^n$, $B=z^k-1$, one has $a<b$. This inequality persists on every connected portion of finite positive stationary solutions issuing from that branch. If its sign changed, continuity would give a common positive root $a=b=c$. Since both roots are simple, evaluating (3) there would give
\begin{equation}
2cA'(c)B'(c)=0,
\tag{7}
\end{equation}
which is impossible. Thus, throughout the stated branch,
\begin{equation}
r:=\frac ab<1,\qquad
\max_{i,j}|a_i/b_j|=r.
\tag{8}
\end{equation}
This is a continuation statement conditional on remaining in the positive finite chart. It does not exclude a separate loss of the stationary implicit inverse. The arguments below also apply directly to any positive stationary cell for which $a<b$ is known. In particular, the bounded chart in [the real existence theorem](finite-beta-positive-cell-degree-continuation-45.md) imposes this separation and supplies at least one such cell for every coprime pair and $0<\delta<1/k$.

## Exact positive harmonic budget

Define the power sums
\begin{equation}
u_m=\sum_{i=1}^{n}a_i^m,
\qquad v_m=\sum_{j=1}^{k}b_j^{-m},
\qquad m\ge1.
\tag{9}
\end{equation}
They are real and nonnegative. For the first sequence this follows from
\begin{equation}
-\log\left(1-\sum_{p=1}^{n}\alpha_p z^p\right)
=\sum_{m\ge1}\frac{u_m}{m}z^m.
\tag{10}
\end{equation}
For the second, the monic polynomial of the reciprocal majority roots is
\begin{equation}
\widetilde B(z)=-z^kB(z^{-1})
=z^k-\sum_{q=1}^{k-1}\beta_qz^q-1.
\tag{11}
\end{equation}
Its analogous logarithmic generating series has nonnegative coefficients.

Sum (4) over all minority roots. The internal terms cancel in pairs. By (8), the remaining geometric expansions converge absolutely and give
\begin{equation}
\sum_{i,j}\frac{a_i+b_j}{a_i-b_j}
=-nk-2\sum_{m\ge1}u_mv_m=-\lambda nk.
\tag{12}
\end{equation}
Consequently
\begin{equation}
\boxed{\qquad
\sum_{m\ge1}u_mv_m=\frac{nk\delta}{2}=:\varepsilon.
\qquad}
\tag{13}
\end{equation}
No modulus has been substituted into the root force. Positivity is a consequence of the coefficient chart, so (13) is also an exact positive budget for all cross-cluster harmonics.

Let $C_A$ and $C_{\widetilde B}$ be the ordinary nonnegative companion matrices of (2) and (11). Their constant coefficients are strictly negative, so each has a positive Perron eigenvalue equal to $a$ and $b^{-1}$ respectively. Put
\begin{equation}
M=C_A\otimes C_{\widetilde B},\qquad D=nk.
\tag{14}
\end{equation}
Then $M\ge0$, its spectrum consists of all $a_i/b_j$ with algebraic multiplicity, and
\begin{equation}
\rho(M)=r<1,\qquad
\operatorname{Tr}M^m=u_mv_m,\qquad
\operatorname{Tr}\bigl(M(I-M)^{-1}\bigr)=\varepsilon.
\tag{15}
\end{equation}
The tensor product can be reducible, and additional eigenvalues can have modulus $r$. Neither issue affects (15).

## Annulus estimate

For any complex number $z$ with $|z|<1$,
\begin{equation}
\Re\frac{z}{1-z}>-\frac12,
\tag{16}
\end{equation}
since $\Re(1+z)/(1-z)>0$. Isolate one Perron eigenvalue $r$ in the trace in (15) and apply (16) to the remaining $D-1$ eigenvalues. This yields
\begin{equation}
\varepsilon\ge\frac r{1-r}-\frac{D-1}{2},
\qquad
\frac1{1-r}\le\varepsilon+\frac{D+1}{2}.
\tag{17}
\end{equation}
Thus
\begin{equation}
\boxed{\qquad
1-r\ge h:=\frac2{D+1+D\delta}.
\qquad}
\tag{18}
\end{equation}
For $D=1$ the bound is exact: $r=\delta/(2+\delta)$. For larger $D$ it is a uniform, generally nonsharp estimate. It controls the ratio of actual root moduli; a bound only for the product of the minority roots would not imply (18).

## Cross-resultant

The convergent trace logarithm and (13) imply
\begin{equation}
\Delta_{AB}:=\det(I-M)
=\prod_{i,j}(1-a_i/b_j)
=\exp\left(-\sum_{m\ge1}\frac{u_mv_m}{m}\right).
\tag{19}
\end{equation}
In particular $\Delta_{AB}$ is positive real, and
\begin{equation}
\boxed{\qquad
e^{-\varepsilon}\le\Delta_{AB}\le1.
\qquad}
\tag{20}
\end{equation}
Since $|\prod_jb_j|=1$, monicity gives
\begin{equation}
|\operatorname{Res}(A,B)|=\Delta_{AB}.
\tag{21}
\end{equation}
Thus the Sylvester multiplication map used in the coefficient Bloch formulation has a protected determinant on this branch. Equation (21) alone is not a bound on its condition number or on the stationary Jacobian.

If $\delta=t/l^2$ with $0<t\le T$ and $l=n+k$, then $D\le l^2/4$, so
\begin{equation}
\varepsilon\le\frac T8,
\qquad
1-r\ge\frac2{D+1+T/4},
\qquad
|\operatorname{Res}(A,B)|\ge e^{-T/8}.
\tag{22}
\end{equation}
The constants are uniform in the color fraction, including the ends of the catalog.

## Uniform multiplication inverse

The separating annulus also gives a polynomial bound for the whole Sylvester inverse in a useful common-scale gauge. Replace the coordinate by $z\mapsto bz$, make the minority polynomial monic, and retain the majority constant coefficient $-1$:
\begin{equation}
\widehat A(z)=b^{-n}A(bz)
=z^n-\sum_{p=1}^n\widehat\alpha_pz^{n-p},
\qquad
\widehat B(z)=B(bz)=-1+\sum_{j=1}^{k}d_jz^j.
\tag{22a}
\end{equation}
All displayed coefficients are nonnegative, and $\sum_jd_j=1$ because $B(b)=0$. The positive root of $\widehat A$ is $r$. Hence
\begin{equation}
\sum_p\widehat\alpha_p r^{-p}=1,
\qquad
\sum_p\widehat\alpha_p\le r\le1-h.
\tag{22b}
\end{equation}
In particular both polynomials have coefficient $\ell^1$ norm at most two.

Put $c=1-h/2$. On $|z|=c$, the triangle inequality gives
\begin{equation}
\begin{aligned}
|\widehat B(z)|&\ge1-\sum_jd_jc^j\ge1-c=\frac h2,\\
|\widehat A(z)|&\ge c^n\left[1-\sum_p\widehat\alpha_pc^{-p}\right]
\ge c^{n-1}(c-r)\ge\frac{h}{2e}.
\end{aligned}
\tag{22c}
\end{equation}
For the last step, (18) implies $c\ge n/(n+1)$, so $c^{n-1}\ge e^{-1}$. All minority roots lie strictly inside this circle and all majority roots lie outside it.

Let $f$ be any polynomial of degree below $l$. The unique decomposition
\begin{equation}
\widehat B u+\widehat A v=f,
\qquad \deg u<n,\quad\deg v<k,
\tag{22d}
\end{equation}
is the inverse of the complete Sylvester multiplication map. The first polynomial has the exact Cauchy formula
\begin{equation}
u(z)=\frac1{2\pi i}\oint_{|w|=c}
\frac{\widehat A(w)-\widehat A(z)}{w-z}
\frac{f(w)}{\widehat A(w)\widehat B(w)}\,dw.
\tag{22e}
\end{equation}
The difference quotient is a polynomial in $z$ of degree below $n$. At a root of $\widehat A$, Cauchy's formula gives $u=f/\widehat B$, so $f-\widehat B u$ is divisible by $\widehat A$. This proves (22d); equivalently the same argument applies with Hermite interpolation if minority roots coincide.

For $|w|=c\le1$, the coefficient norm in $z$ of the difference quotient is at most
$\sum_{j=1}^n j|[z^j]\widehat A|\le2n$. Equations (22c) and (22e) therefore give
\begin{equation}
\|u\|_1\le\frac{8en}{h^2}\|f\|_1.
\tag{22f}
\end{equation}
Monic division by $\widehat A=z^n(1-\sum_p\widehat\alpha_pz^{-p})$ is bounded on coefficient $\ell^1$ by
$(1-\sum_p\widehat\alpha_p)^{-1}\le h^{-1}$: expand its inverse in negative powers and retain the polynomial part. Thus
\begin{equation}
\|v\|_1\le\frac1h\left(1+\frac{16en}{h^2}\right)\|f\|_1,
\qquad
\boxed{\quad
\|\widehat K^{-1}\|_{1\to1}
\le\frac{(24e+1)n}{h^3}.
\quad}
\tag{22g}
\end{equation}
Here the domain norm is $\|u\|_1+\|v\|_1$, and $h\le1$ was used in the combined bound. No acoustic or optical column is deleted. At the scale (22), the upper bound is $O_T(n(nk+1)^3)$.

The gauge in (22a) is explicit. Equation (22g) controls the coefficient multiplication map in that gauge; it is not itself an estimate for the root-evaluation Vandermonde map, the stationary Jacobian, or the physical Bloch inverse. In particular it cannot replace a proof that the remaining coefficient pencil has no zero.

## Full harmonic truncation

Use common scaling to make $\min_j|b_j|=1$. Then $\max_i|a_i|=r$, and the exact cross-cluster expansion in [batch 44](finite-beta-escape-fourier-cross-block-44.md) applies. Retain all harmonics $1\le m<R$ and discard $m\ge R$, with $R\ge1$. The omitted off-diagonal block has Euclidean norm at most
\begin{equation}
2\sqrt{nk}\,r^R
\left[\frac{R+1}{1-r}+\frac r{(1-r)^2}\right],
\qquad 0\le\theta\le1.
\tag{23}
\end{equation}
The two diagonal corrections have the analogous bounds with $\sqrt{nk}$ replaced by $k$ and $n$. Combining the four blocks, using (18), and keeping a common harmless factor gives the following bound for the full normalized Bloch pencil error:
\begin{equation}
\boxed{\qquad
\|E_R(\theta)\|_2
\le4l\,e^{-hR}
\left[\frac{R+1}{h}+\frac1{h^2}\right],
\qquad0\le\theta\le1.
\qquad}
\tag{24}
\end{equation}
The internal cluster blocks and the asymmetric constant cross term are retained exactly. No acoustic direction is removed in (24).

For example, let $0<\xi\le1$ be a requested absolute matrix error, put
\begin{equation}
L=\log\frac{32l}{\xi h^2},\qquad
R=\left\lceil\frac{4L}{h}\right\rceil.
\tag{25}
\end{equation}
Here $L>1$, $h\le1$, and $hR\ge4L$. The bracket in (24) is at most $(4L+3)/h^2$. Therefore its right side is at most
\begin{equation}
\xi\,\frac{4L+3}{8}e^{-3L}<\xi.
\tag{26}
\end{equation}
At the scale in (22), this uses
\begin{equation}
R=O_T\!\left((nk+1)\log\frac{l(nk+1)}\xi\right)
\tag{27}
\end{equation}
harmonics. The polynomial bound is valid for every existing positive stationary cell in the chart; it does not rely on approximating that cell by ideal regular polygons.

## Remaining spectral question

The exact positive budget (13), determinant estimate (20), coefficient multiplication inverse (22g), and full-pencil truncation (24) provide uniform inputs for the growing-catalog problem. They do not bound the optical inverse: a matrix can have a protected cross-resultant and still have a small stationary or nonzero-frequency Bloch eigenvalue. Similarly, the positive companion matrix here is a tensor matrix of root ratios, not the positive feedback operator in the optical Schur complement; identifying or comparing those two operators requires an argument.

The companion real existence theorem supplies a positive cell at every required sufficiently large-stage real crossing. Identifying it with the selected branch, continuing that branch regularly along the actual complex coupling path, and proving full-frequency clearance remain open. The [signed multiplication theorem](finite-beta-positive-sylvester-matrix-45.md) additionally shows that the complete coefficient multiplication inverse preserves its positive cone; this is distinct from optical positivity. A successful use of (13) could control closed cross-feedback cycles before taking individual matrix norms. That possible implication is not assumed here.
