# Complete two-scalar paired current and its coefficient bound

Date: 2026-10-27. Batch 59. The complete one-string current on the original two-scalar face admits an exact Macdonald contraction with every paired degree summed. A change to parameters \((q,q^2)\) makes the negative Cauchy vertex a polynomial of degree \(2n\). The remaining Pieri factors have a coefficient norm controlled by the number of rows, independently of partition size.

At the original radius \(R_N=e^{\kappa/N^2}\), this gives
\[
\sum_{k=0}^{K}\sum_m
\left|[x^mu^k]\mathscr P_n^{\mathrm{out}}[\mathcal V_{x^\ell}]\right|R_N^m
\le
\exp\!\left[
C_\kappa\{n\log(N+1)+\sqrt{n(K+1)}+1\}
+\frac{\kappa K}{N^2}
\right].
\tag{1}
\]
The actual composition prefactor preserves the subquadratic logarithmic rate: for \(n+\ell=N\) and \(K\le C_0N^2\), the complete contribution of \((\ell,1^n)\) has coefficient norm at most
\(\exp[O_{\kappa,C_0}(N^{3/2}+N\log N)]\). Both statements retain all scalar Laurent powers and all orders of the surviving physical source. They hold around the entire original scalar circle and require no divisibility condition on \(\ell\).

## Physical current

Use the original two-scalar face
\[
f=x+u-xu,\qquad
g=(1-x)u,\qquad
y=x^{-1},\qquad q=xu,\qquad u=yq.
\tag{2}
\]
Here \(q\) is an auxiliary nome that is exactly the monomial \(xu\), not an additional original fugacity. Let \(n\ge1\), \(N=n+\ell\), \(X=x^\ell\), and
\[
\begin{aligned}
\mathcal Z_n[F]
&=\mathcal L_{n,y}[\mathcal A_gF],
&\mathcal A_g&=\operatorname{PE}[g(P_1P_{-1}-1)],\\
\mathscr P_n^{\mathrm{out}}[F]
&=y^{E_n}\mathcal Z_n[F],
&E_n&=n(n-1)/2.
\end{aligned}
\tag{3}
\]
The scalar functional has \(\mathcal L_{n,y}[1]=1\). The SU subtraction remains in \(\mathcal A_g\).

The full scalar and regular pair from [batch 57](scalar-full-face-paired-current-57.md) is
\[
\begin{aligned}
\mathcal R_X(t)
&=X^{-1}
\frac{(1-t)(1-Xyt)(1-Xyqt)(1-q/t)}
{(1-Xt)(1-yt)(1-yqt)(1-q/(Xt))},\\
\mathcal V_X(W)
&=\operatorname{CT}_z\prod_{i=1}^n\mathcal R_X(z/w_i).
\end{aligned}
\tag{4}
\]
For \(|y|<1\), \(|q|<1\), \(|X|>1\), the actual center annulus gives the exact expansion
\[
\mathcal V_X(W)
=X^{-2n}\sum_{r\ge0}(y/X)^r
h_r^{X}(W)h_r^{X}(W^{-1}),
\qquad
h_r^{X}(W)=\mathsf h_r[(1-X)(1+q)W].
\tag{5}
\]
The result below sums all \(r\) in (5). It does not expand the current to finite order in \(X-1\).

## Swapped Macdonald basis

The effective letter of the source-completed core is
\[
b=y+yq-q
=\frac{q^2+y-q^2y-q}{1-q}.
\tag{6}
\]
Thus it is the deformed Schur letter with Macdonald parameter \(t=q^2\) and thermal variable \(y\). The equality holds for the complete integrand, so it also holds with the insertion (4).

Write \(P_\lambda(W)=P_\lambda(W;q,q^2)\), \(Q_\lambda=b_\lambda P_\lambda\), and
\[
\Delta_q(W)=\prod_{i\ne j}(1-w_i/w_j)(1-qw_i/w_j).
\]
The Macdonald Cauchy kernel becomes
\[
\Pi_q(A,B)
=\operatorname{PE}[(1+q)AB].
\tag{7}
\]
Keeping all diagonal and SU factors, the complete physical functional is
\[
\mathcal Z_n[F]
=C_n(y,q)(1-q)^n
\frac1{n!}\operatorname{CT}_W
\Delta_q(W)\Pi_q(W,yW^{-1})F(W),
\qquad
C_n(y,q)=\frac{(y;y)_n(1-yq)}{1-q}.
\tag{8}
\]
For example, the diagonal part of \(\Pi_q(W,yW^{-1})\) is
\(\{(1-y)(1-yq)\}^{-n}\), which recovers the exact normalization in (3).

Let \(\mathcal N_{\nu,n}\) denote the torus norm of \(P_\nu\) with weight \(\Delta_q\), including \(1/n!\). At this specialization the norm identity telescopes to
\[
\boxed{
(1-q)^n b_\nu\mathcal N_{\nu,n}
=A_{n,\nu}(q),
\qquad
A_{n,\nu}(q)=\prod_{i=1}^n
\left(1-q^{\nu_i+2(n-i)+1}\right).
}
\tag{9}
\]
Indeed, the usual row ratio is
\[
\frac{(q^{2(n+1-i)};q)_{\nu_i}}
{(q^{2(n-i)+1};q)_{\nu_i}}
=
\frac{1-q^{\nu_i+2(n-i)+1}}
{1-q^{2(n-i)+1}},
\]
and the vacuum norm cancels the product of the odd denominators. The Cauchy and finite-rank norm identities used here are [Hatsuda, equations (17)--(24)](https://arxiv.org/html/2503.03952v1#S2.SS2).

For fixed \(\lambda,\nu\), define
\[
\left(\sum_{r\ge0}h_r^X(W)z^r\right)P_\lambda(W)
=\sum_{\substack{\nu\supseteq\lambda\\\ell(\nu)\le n}}
z^{|\nu|-|\lambda|}c_{\nu\lambda}(X;q)P_\nu(W).
\tag{10}
\]
Equivalently,
\(c_{\nu\lambda}(X;q)=Q_{\nu/\lambda}[1-X;q,q^2]\).
Applying (7) to the source, multiplying the two factors in (5), and using (9), gives
\[
\boxed{
\begin{aligned}
\mathcal Z_n[\mathcal V_X]
={}&C_n(y,q)X^{-2n}
\sum_{\ell(\nu)\le n}y^{|\nu|}A_{n,\nu}(q)\\
&\quad\times
\sum_{\lambda\subseteq\nu}
X^{-(|\nu|-|\lambda|)}
\frac{b_\lambda}{b_\nu}\,
c_{\nu\lambda}(X;q)^2.
\end{aligned}
}
\tag{11}
\]
The square is algebraic. There is only one unbounded partition index in (11), and the inner sum is finite. The equality follows by reindexing
\(y^{|\lambda|}(y/X)^r=y^{|\nu|}X^{-r}\), with \(r=|\nu|-|\lambda|\).
Every intermediate partition has length at most \(n\). The convergence estimate below justifies the resummation on the actual exterior domain.

## Finite negative vertex

At \(t=q^2\), the generating series of the complete paired polynomial factors as
\[
\begin{aligned}
\sum_{r\ge0}h_r^X(W)z^r
&=\Pi_q(W,z)\Pi_q(W,-Xz)\\
&=
\left(\sum_{r\ge0}g_r(W;q,q^2)z^r\right)
\prod_{i=1}^n(1-Xzw_i)(1-qXzw_i).
\end{aligned}
\tag{12}
\]
The minus sign in the second alphabet is plethystic: it inverts the Cauchy kernel. Thus the second factor in (12) is a polynomial of degree \(2n\), exactly.

Let \(\varphi_{\mu/\lambda}\) be the horizontal-strip coefficient in
\(g_rP_\lambda\), and let \(\psi'_{\alpha/\mu}\) be the vertical-strip coefficient in \(e_aP_\mu\). Expanding the two polynomial factors in (12) gives the finite formula
\[
\boxed{
c_{\nu\lambda}(X;q)
=
\sum_{\substack{\mu/\lambda\ {\rm horizontal}\\
\alpha/\mu\ {\rm vertical}\\
\nu/\alpha\ {\rm vertical}}}
(-X)^{|\nu|-|\mu|}
q^{|\nu|-|\alpha|}
\varphi_{\mu/\lambda}\,
\psi'_{\alpha/\mu}\,
\psi'_{\nu/\alpha}.
}
\tag{13}
\]
All three strips may be empty. For fixed \(\nu\), the choices of \((\mu,\alpha)\) number at most \(4^n\): each row specifies whether a box was removed in either of the two vertical strips. The partition and horizontal-strip conditions only reduce this count. In every summand,
\[
0\le|\nu|-|\mu|\le2n.
\tag{14}
\]
These observations control every paired degree, including arbitrarily large horizontal strips.

## Uniform cell-product bound

For a cell \(s\) of a partition \(\lambda\), let \(a_\lambda(s)\) and \(l_\lambda(s)\) be its arm and leg lengths. At the swapped parameters,
\[
B_\lambda(s)
=\frac{1-q^{a_\lambda(s)+2l_\lambda(s)+2}}
{1-q^{a_\lambda(s)+2l_\lambda(s)+1}},
\qquad
b_\lambda=\prod_{s\in\lambda}B_\lambda(s).
\tag{15}
\]
Put \(H_\lambda(s)=a_\lambda(s)+2l_\lambda(s)+1\).
Along each row, \(H_\lambda(s)\) strictly decreases as the column increases. Therefore each positive exponent occurs at most \(n\) times in any subset of cells of a partition of length at most \(n\).

For \(0<r<1\), define
\[
\|F(q)\|_r=\sum_{k\ge0}|[q^k]F|r^k,
\qquad
G(r)=\prod_{j\ge1}\frac{1+r^j}{1-r^j}.
\tag{16}
\]
The row observation proves, for every subset \(S\subseteq\lambda\),
\[
\boxed{
\left\|\prod_{s\in S}B_\lambda(s)^{\pm1}\right\|_r
\le G(r)^n.
}
\tag{17}
\]
This bound is independent of \(|\lambda|\).

The standard cell formulas express each horizontal or vertical Pieri coefficient as a ratio of two such subset products. More explicitly, if \(C\) is the union of columns containing an added cell and \(R\) is the union of rows containing an added cell, then
\[
\varphi_{\mu/\lambda}
=\frac{b_\mu(C)}{b_\lambda(C)},
\qquad
\psi'_{\mu/\lambda}
=\frac{b_\mu(C\setminus R)}{b_\lambda(C\setminus R)},
\tag{18}
\]
with \(B_\lambda(s)=1\) for cells outside \(\lambda\). The horizontal formula and the cell normalization are [Macdonald, equations (5.9)--(5.12)](https://www.mat.univie.ac.at/~slc/opapers/s20macdonald.pdf); the vertical formula is its elementary Pieri counterpart, also used in [Hatsuda, equations (53)--(59)](https://arxiv.org/html/2503.03952v1#S2.SS4). Consequently
\[
\|\varphi_{\mu/\lambda}\|_r,\quad
\|\psi'_{\mu/\lambda}\|_r
\le G(r)^{2n},
\qquad
\|b_\lambda/b_\nu\|_r\le G(r)^{2n}.
\tag{19}
\]
All series here have nonnegative powers of the original monomial \(q=xu\).

For a polynomial in \(X\), use coefficient weight \(L\ge1\) in that variable. Equations (13)--(14) now give
\[
\boxed{
\|c_{\nu\lambda}(X;q)\|_{L,r}
\le4^n L^{2n}G(r)^{6n}.
}
\tag{20}
\]
There is no dependence on the horizontal-strip degree in this estimate.

## Complete contraction bound

For the series in (11), define
\[
\|F\|_{t,L,r}
=\sum_{a,b,k}|[y^aX^bq^k]F|\,t^aL^br^k,
\qquad 0<t<1,\quad L\ge1,\quad0<r<1.
\tag{21}
\]
Negative powers of \(X\) are retained. The relevant \(y\)-powers and \(q\)-powers are nonnegative.

The exponents \(\nu_i+2(n-i)+1\) in (9) are distinct positive integers. Hence
\[
\|A_{n,\nu}\|_r\le G(r),
\qquad
\|C_n\|_{t,r}\le2^nG(r).
\tag{22}
\]
Moreover,
\[
\#\{\lambda:\lambda\subseteq\nu\}
\le\prod_{i=1}^n(\nu_i+1),
\]
so dropping the ordering of the \(\nu_i\) gives
\[
\sum_{\ell(\nu)\le n}
t^{|\nu|}
\#\{\lambda:\lambda\subseteq\nu\}
\le
\prod_{i=1}^n\sum_{m\ge0}(m+1)t^m
=(1-t)^{-2n}.
\tag{23}
\]
Since \(L^{-(|\nu|-|\lambda|)}\le1\), combining (11), (19)--(23) proves the complete majorant
\[
\boxed{
\|\mathcal Z_n[\mathcal V_X]\|_{t,L,r}
\le
32^nL^{2n}G(r)^{14n+2}(1-t)^{-2n}.
}
\tag{24}
\]
The factor \(L^{2n}\) includes both finite negative vertices and the exact \(X^{-2n}\) prefactor. All paired degrees and source orders have been summed before the final bound. Absolute convergence of the right side also justifies the rearrangement in (11).

For a fixed strict source disk \(|q|\le\rho<1\), set
\[
t=R_N^{-1},\qquad
L=R_N^\ell,\qquad
R_N=e^{\kappa/N^2}.
\tag{25}
\]
Equation (24), with any fixed \(r\ge\rho\) below one, yields
\[
\left|\mathscr P_n^{\mathrm{out}}[\mathcal V_{x^\ell}]\right|
\le
\exp[\,C_{\rho,\kappa}n\log(N+1)+C_{\rho,\kappa}\,],
\qquad |x|=R_N,\quad n+\ell=N.
\tag{26}
\]
The factor \(y^{E_n}\) in the physical exterior current multiplies the majorant by \(t^{E_n}\le1\). This is an unnormalized signed-period bound, valid also near or at a vacuum zero.

## Original coefficient prefix

For the original variables, put
\[
\|F\|_{R;\le K}
=
\sum_{k=0}^K\sum_{m\in\mathbb Z}
|[x^mu^k]F|R^m.
\tag{27}
\]
The scalar coefficients are those of the exterior Laurent expansion. In (24), substitute exactly
\[
y=x^{-1},\qquad X=x^\ell,\qquad q=xu.
\]
With the scalar weight \(R\), the independent weights become
\(t=R^{-1}\), \(L=R^\ell\), and source radius \(|u|=r/R\). Identifying monomials under this substitution cannot increase their absolute coefficient sum. A prefix through original \(u\)-degree \(K\) therefore costs at most \((R/r)^K\).

For \(r=e^{-\eta}\),
\[
\log G(e^{-\eta})
\le2\sum_{j\ge1}\frac1{j(e^{\eta j}-1)}
\le\frac{\pi^2}{3\eta}.
\tag{28}
\]
Also,
\[
\log(1-R_N^{-1})^{-1}
\le2\log(N+1)+C_\kappa,
\qquad
2n\ell\log R_N\le\kappa/2.
\tag{29}
\]
Using (24), multiplying by \((R_N/r)^K\), and choosing
\(\eta=\min\{1,\sqrt{n/(K+1)}\}\), proves (1). In particular,
\[
\boxed{
\|\mathscr P_n^{\mathrm{out}}[\mathcal V_{x^\ell}]\|_{R_N;\le K}
\le
\exp[\,O_{\kappa,C_0}(N\log N+N^{3/2})\,],
\qquad K\le C_0N^2.
}
\tag{30}
\]
The proof uses the modulus of \(x\) only. It covers the prescribed fifth-root regulator and every other point on the same original scalar circle.

## Actual one-string composition

For \(2\le\ell<N\), the exact normalized composition contribution from [batch 54, equation (5)](scalar-one-string-paired-core-54.md) is
\[
\begin{aligned}
\mathscr J_{N;\ell,1^n}
&=C_{N,\ell}\,
\mathscr P_n^{\mathrm{out}}[\mathcal V_{x^\ell}],\\
C_{N,\ell}
&=(-1)^{\ell-1}
x^{-E_\ell}
\frac{(x;x)_N}{(x;x)_n}
\frac{\mathcal B_\ell}{1-x^\ell}.
\end{aligned}
\tag{31}
\]
The full within-string source on this face is
\[
\mathcal B_\ell
=\operatorname{PE}[u(1-x)S_\ell(x)S_\ell(x^{-1})]
=
\frac{\prod_{j=1}^{\ell}(1-u x^j)}
{\prod_{j=0}^{\ell-1}(1-u x^{-j})}.
\tag{32}
\]
It contains no second SU subtraction.

At \(|x|=R_N\) and source radius \(r/R_N\),
\[
\|\mathcal B_\ell\|
\le\left(\frac{C_\kappa}{1-r}\right)^\ell.
\tag{33}
\]
The scalar polynomial ratio in (31) costs at most \(C_\kappa^\ell\), and its exterior denominator has the exact norm
\[
\left\|\frac1{1-x^\ell}\right\|_{R_N}
=\frac1{R_N^\ell-1}
\le\frac{N^2}{\kappa\ell}.
\tag{34}
\]
The factor \(x^{-E_\ell}\) decreases the scalar weight. Thus multiplying (24) by the entire composition prefactor introduces at most
\[
C_\kappa^{\ell+1}N^2(1-r)^{-\ell}.
\]
Since \((1-r)^{-1}\le G(r)\), the same optimization with the total rank \(N\) gives
\[
\boxed{
\|\mathscr J_{N;\ell,1^n}\|_{R_N;\le K}
\le
\exp\!\left[
C_\kappa\{N\log(N+1)+\sqrt{N(K+1)}+1\}
+\frac{\kappa K}{N^2}
\right].
}
\tag{35}
\]
In particular, the logarithm is \(o(N^2)\) for \(K=O(N^2)\), uniformly in \(2\le\ell<N\). This includes extensive cores and strings with \(\ell=o(N)\), without requiring \(5\mid\ell\).

## Complete-string endpoint

For \(\ell=N\), the residual core has rank zero. Its physical source is
\(\mathcal Z_0[1]=(1-u)/(1-xu)\), rather than one. Combining it with the within-string source and scalar prefactor gives the exact endpoint
\[
\boxed{
\mathscr J_{N;N}
=(-1)^{N-1}x^{-E_N}(x;x)_{N-1}
\frac{\prod_{j=2}^{N}(1-u x^j)}
{\prod_{j=1}^{N-1}(1-u x^{-j})}.
}
\tag{36}
\]
The factor \(1-x^N\) cancels from the scalar prefactor, while the factors \(1-u\) and \(1-xu\) cancel between \(\mathcal B_N\) and \(\mathcal Z_0[1]\).

At the same original weights, (36) gives
\[
\|\mathscr J_{N;N}\|_{R_N;\le K}
\le
C_\kappa^N(1-r)^{-(N-1)}(R_N/r)^K.
\tag{37}
\]
This satisfies the bound (35), and in particular the same subquadratic rate for \(K=O(N^2)\). Therefore the complete one-string family is covered for every \(2\le\ell\le N\). The case \(\ell=1\) is the all-singleton partition with a different multiplicity; its vacuum is treated separately by (8)--(9), without introducing a distinguished singleton.

## Scope

Equations (24), (30), and (35) control the complete physical two-scalar source and every paired degree. They retain the exact exterior factor, the center prefactor, the SU normalization, and the actual one-string composition prefactor. The earlier finite-degree response obstruction therefore does not prevent an absolute coefficient bound after the complete paired contraction.

The estimates concern the original two-scalar face and the stated one-string composition. They do not provide a relative comparison to its vacuum, a bound for the complete signed sum over all compositions, or a quadratic scalar-support theorem. Extension to a growing degree in the other original physical sources is an additional step; no alternate charge variable is used here.
