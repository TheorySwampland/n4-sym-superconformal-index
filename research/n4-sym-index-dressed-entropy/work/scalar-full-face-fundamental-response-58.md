# Complete-source fundamental response of an extensive core

Date: 2026-10-27. Batch 58. The first nonconstant paired degree of the complete scalar and regular string insertion has a uniform signed estimate for a growing singleton core. Its full two-scalar source response reduces to the rank modulo five with error \(O(n/N^2)\), and stays bounded. The proof contracts the complete source through the finite-rank Macdonald norm before taking absolute values.

The same formula gives a bound \(\exp[O(n+\sqrt{n(K+1)})]\) for the original transverse coefficient prefix through degree \(K\), after the complete core contraction. For \(n\le N\) and \(K=O(N^2)\), this cost is subquadratic in its logarithm. Finally, for an extensive core with rank congruent to two modulo five, this response is nonzero at both nearby exact vacuum zeros. That is an obstruction for the actual response channel; cancellation with higher paired degrees in the complete insertion remains possible.

## Physical normalization

Keep the original two-scalar face and regulator from [batch 57](scalar-full-face-paired-current-57.md):
\[
x=\zeta e^{\delta_N},\qquad
y=x^{-1},\qquad
\zeta=e^{2\pi i/5},\qquad
\omega=\zeta^{-1},\qquad
\delta_N=\kappa/N^2,\qquad
q=xu,\qquad u=yq.
\tag{1}
\]
In this note \(q\) is the auxiliary Macdonald parameter, not an original derivative fugacity. The physical letter is \(f=x+u-xu\), and the complete residual source is
\[
g=(1-x)u,\qquad
\mathcal A_g=\operatorname{PE}[g(P_1P_{-1}-1)],
\qquad P_j(W)=\sum_{i=1}^n w_i^j.
\]
Write
\[
\mathcal Z_n[F]=\mathcal L_{n,y}[\mathcal A_gF],
\qquad
\mathscr P_n^{\mathrm{out}}[F]=y^{E_n}\mathcal Z_n[F],
\qquad E_n=n(n-1)/2,
\tag{2}
\]
where \(\mathcal L_{n,y}\) is the normalized scalar torus functional. Its vacuum is one; the complete-source vacuum \(\mathcal Z_n[1]\) need not be one.

Define the fundamental response
\[
\mathcal M_n(y,q):=\mathcal Z_n[P_1P_{-1}].
\tag{3}
\]
Let \(n=N-\ell\), \(5\mid\ell\), and \(X=x^\ell=e^{\delta_N\ell}\). The complete paired expansion is
\[
\mathcal V_X
=X^{-2n}\sum_{r\ge0}(y/X)^r
\mathsf h_r[(1-X)(1+q)W]\,
\mathsf h_r[(1-X)(1+q)W^{-1}].
\tag{4}
\]
Thus its actual paired-degree-one contribution after the physical core contraction is
\[
\boxed{
\mathcal R_{n,\ell}^{(1)}
=y^{E_n}X^{-2n}\frac yX
(1-X)^2(1+q)^2\mathcal M_n(y,q).
}
\tag{5}
\]
Both the scalar and regular parts of the original string interaction enter (4)--(5). In particular, (3) retains every transverse order of the physical residual source.

## One-box contraction

Use Macdonald polynomials \(P_\lambda(W;q,y)\), \(Q_\lambda=b_\lambda P_\lambda\), and set
\[
\begin{aligned}
F_n(y,q)&=\frac{(1-yq)(q^2;q)_\infty}{(qy^n;q)_\infty},\\
D_{n,\nu}(y,q)&=
\prod_{i=1}^n
\frac{(y^{n+1-i};q)_{\nu_i}}
{(qy^{n-i};q)_{\nu_i}}.
\end{aligned}
\tag{6}
\]
If \(\nu\) is obtained from \(\lambda\) by adding one box and has length at most \(n\), write
\[
P_1P_\lambda=\sum_{\nu:\,\nu/\lambda=\square}
c_{\nu\lambda}P_\nu,
\qquad
\widetilde c_{\nu\lambda}=\frac{b_\lambda}{b_\nu}c_{\nu\lambda}.
\tag{7}
\]
The complete source Cauchy expansion and finite-rank orthogonality give
\[
\boxed{
\mathcal M_n(y,q)=F_n(y,q)
\sum_{\ell(\lambda)\le n}q^{2|\lambda|}
\sum_{\substack{\nu/\lambda=\square\\\ell(\nu)\le n}}
D_{n,\nu}(y,q)c_{\nu\lambda}(y,q)
\widetilde c_{\nu\lambda}(y,q).
}
\tag{8}
\]
This is the fundamental case of the finite-rank line-insertion contraction in [Hatsuda, equations (53)--(59)](https://arxiv.org/html/2503.03952v1#S2.SS4), with \((t,U;q)=(y,q^2;q)\) and the exact SU prefactor in (6). No scalar-only expectation replaces \(\mathcal M_n\).

The needed coefficients admit a direct product proof. Suppose the added box is in row \(i\), column \(k=\lambda_i+1\), with \(\lambda_i=0\) for a new row. For \(j<i\), put \(a_j=\lambda_j-k\ge0\) and \(d_j=i-j\). Then
\[
c_{\nu\lambda}
=\prod_{j<i}
\frac{(1-q^{a_j}y^{d_j+1})(1-q^{a_j+1}y^{d_j-1})}
{(1-q^{a_j+1}y^{d_j})(1-q^{a_j}y^{d_j})}.
\tag{9}
\]
For each old cell \(j=1,\ldots,k-1\) in row \(i\), put
\[
a=k-1-j,\qquad
l_j=\#\{h>i:\lambda_h\ge j\}.
\]
The dual coefficient is
\[
\widetilde c_{\nu\lambda}
=\frac{1-q}{1-y}
\prod_{j=1}^{k-1}
\frac{(1-q^ay^{l_j+1})(1-q^{a+2}y^{l_j})}
{(1-q^{a+1}y^{l_j})(1-q^{a+1}y^{l_j+1})}.
\tag{10}
\]
These formulas follow by multiplying the changed column factors of \(b_\nu/b_\lambda\) in (9), and cancelling them against that ratio in (10). The new box contributes \((1-y)/(1-q)\) to \(b_\nu/b_\lambda\).

The apparent pure-\(y\) denominators in (9) cancel. If \(m\) of the rows immediately above the new box have length \(k\), their complete contribution is
\[
\prod_{d=1}^{m}
\frac{(1-y^{d+1})(1-qy^{d-1})}
{(1-qy^d)(1-y^d)}
=\frac{1-y^{m+1}}{1-y}\,
\frac{1-q}{1-qy^m}.
\tag{11}
\]
The first factor is the polynomial \([m+1]_y=1+y+\cdots+y^m\). All other denominator factors in (9)--(10) contain a positive power of \(q\).

## Uniform root reduction

Fix \(\rho<1\), assume \(|q|\le\rho\), and let
\[
y_N=\omega e^{-\kappa/N^2},\qquad
n=5M+s,\qquad 0\le s\le4,\qquad n\le N.
\tag{12}
\]
For \(\nu/\lambda=\square\), put \(L=\ell(\nu)\). Since \(y_N\) stays a fixed distance from one, (11) is uniformly bounded. For positive \(a_j\), each factor of (9) is bounded by a constant depending only on \(\rho\). In (10), the arm exponents \(a\) occur once each; the corresponding infinite product bound converges because \(|q|<1\). Hence
\[
|c_{\nu\lambda}(y_N,q)|\le C_\rho^L,
\qquad
|\widetilde c_{\nu\lambda}(y_N,q)|\le C_\rho.
\tag{13}
\]
These bounds are independent of the row lengths and do not lose inverse powers of \(\delta_N\).

Separating the first factor of every nonempty row in \(D_{n,\nu}\) gives
\[
|D_{n,\nu}(y_N,q)|
\le C_\rho^L(\delta_N n)^{m_s(L)},
\qquad
m_s(L)=
\begin{cases}
0,&L\le s,\\
\lceil(L-s)/5\rceil,&L>s.
\end{cases}
\tag{14}
\]
Indeed, the exponents \(n+1-i\) divisible by five occur exactly \(m_s(L)\) times. For those exponents, \(|1-y_N^{n+1-i}|\le\delta_Nn\); all remaining first factors are bounded by two. Every positive-\(q\) Pochhammer ratio contributes at most a constant per row.

For a fixed length \(h\),
\[
\sum_{\ell(\lambda)=h}|q|^{2|\lambda|}
\le\frac{\rho^{2h}}{(\rho^2;\rho^2)_h}
\le C_\rho\rho^{2h}.
\tag{15}
\]
The possible \(\lambda\) lengths for a given \(L\) are \(L-1,L\), and the number of additions is at most \(L+1\). Equations (13)--(15), grouped in blocks of five lengths, therefore bound the full \(L>s\) contribution to (8) by
\[
C_{\rho,\kappa}\delta_Nn.
\tag{16}
\]
For sufficiently large \(N\), this is a geometric length sum with ratio at most \(C_\rho\delta_Nn\). The finitely many remaining \(N\) can be included in the constant.

For \(L\le s\), all lengths are at most four. At \(y=\omega\), the factors in (6) satisfy
\[
D_{n,\nu}(\omega,q)=D_{s,\nu}(\omega,q),
\qquad F_n(\omega,q)=F_s(\omega,q).
\tag{17}
\]
The coefficients in (9)--(10) depend only on the partitions and \(y,q\), not on \(n\). Their first \(y\)-derivatives are bounded uniformly in row length when \(L\le4\): the positive arm powers of \(q\) form convergent sums, and the legs are bounded by four. The first derivatives of the factors in (6) cost at most \(C_\rho n\). After summing (15), the \(L\le s\) difference between (8) at \(y_N\) and at \(\omega\) is \(O_\rho(\delta_Nn)\).

Consequently,
\[
\boxed{
\mathcal M_n(y_N,q)
=\mathcal M_s(\omega,q)
+O_{\rho,\kappa}(n/N^2),
\qquad
|\mathcal M_n(y_N,q)|\le C_{\rho,\kappa}.
}
\tag{18}
\]
Here \(\mathcal M_0:=0\), as required by the insertion \(P_1P_{-1}\) on a rank-zero residual alphabet. The estimate is uniform on the closed \(q\)-disk \(|q|\le\rho\). It holds for an extensive core, including \(n=N-\ell\) with \(\ell=o(N)\).

Combining (5) and (18) yields the actual signed estimate
\[
|\mathcal R_{n,\ell}^{(1)}|
\le C_{\rho,\kappa}(X-1)^2
\le C_{\rho,\kappa}\frac{\ell^2}{N^4},
\qquad 5\mid\ell,\quad \ell\le N.
\tag{19}
\]
The factors \(y^{E_n}\), \(X^{-2n}\), and \(y/X\) in (5) have modulus at most one and have not been removed from the current.

## Original coefficient norm after contraction

There is also a coefficient estimate for (8), independent of the fixed analytic \(q\)-margin. For a formal series \(F(y,q)\), let
\[
\|F\|_{1,r}
=\sum_{a,k}|[y^aq^k]F|r^k,\qquad 0<r<1.
\tag{20}
\]
After combining a summand of (8), the factor \(1/(1-y)\) in (10) cancels against \(1-y^n\), the first numerator factor of \(D_{n,\nu}\). The quotient is \([n]_y\). The only other apparent pure-\(y\) denominator has already become \([m+1]_y\) in (11). Thus every \(q\)-coefficient is a polynomial in nonnegative powers of \(y\).

All remaining factors are \(1-q^ay^b\) or their inverses, with \(a\ge1\), \(b\ge0\). For each positive \(a\), the product in a fixed summand has at most \(C n\) copies of such factors: at most \(n\) come from (6), at most \(2n\) from (9), and a fixed number from (10). Set
\[
A(r)=\prod_{a\ge1}\frac{1+r^a}{1-r^a}.
\tag{21}
\]
The pure-\(y\) polynomial factors, the number of additions, and the thermal partition sum give, for example, the nonsharp bound
\[
\|\mathcal M_n\|_{1,r}
\le(n+1)^3\,2^{n+2}\,A(r)^{8n+12}.
\tag{22}
\]
This estimate is applied to the already contracted formula (8). It is not a norm of the unintegrated gauge measure.

For \(r=e^{-\eta}\),
\[
\log A(e^{-\eta})
\le2\sum_{k\ge1}\frac1{k(e^{\eta k}-1)}
\le\frac{\pi^2}{3\eta}.
\tag{23}
\]
Using \(r^{-K}\) for a coefficient prefix and optimizing \(\eta\) gives
\[
\boxed{
\sum_{k=0}^{K}
\|[q^k]\mathcal M_n(y,q)\|_{\ell^1(y)}
\le
\exp\!\left[C\left(n+\sqrt{n(K+1)}\right)\right].
}
\tag{24}
\]
The constant is absolute; increasing it covers \(K<n\).

To return to the original charges, substitute \(q=xu\) and \(y=x^{-1}\). A monomial \(y^aq^k\), with \(a\ge0\), becomes \(x^{k-a}u^k\). On the original scalar circle \(|x|=R=e^{\kappa/N^2}\), its scalar weight is at most \(R^k\). The exterior factor \(y^{E_n}\) only decreases this weight. Hence
\[
\sum_{k=0}^{K}\sum_b
|[x^bu^k]\{y^{E_n}\mathcal M_n(x^{-1},xu)\}|R^b
\le
R^K\exp\!\left[C\left(n+\sqrt{n(K+1)}\right)\right].
\tag{25}
\]
Multiplying by the remaining explicit factors in (5) preserves the same bound up to \(C_\kappa\). In particular, \((1-X)^2\) has scalar coefficient norm \((1+R^\ell)^2=O_\kappa(1)\), rather than the analytic smallness \((X-1)^2\). The factor \((1+q)^2\) shifts the transverse degree by at most two.

For \(n\le N\) and \(K\le C_0N^2\), the logarithm of this actual paired-degree-one coefficient norm is \(O_{\kappa,C_0}(N^{3/2})\). The estimate retains the original scalar Laurent powers and original surviving transverse charge. It does not constrain the scalar support to a quadratic window.

## Nonzero response at an extensive-core vacuum zero

The exact rank-two complete-source response is
\[
\mathcal M_2(y,q)
=\frac{(q-1)(y+1)\{(y-1)q^2+yq-1\}}
{(qy-1)(qy^2-1)}.
\tag{26}
\]
For example, integrate the full pair
\[
K(t)=\frac{(1-t)(1-qt)(t-1)(t-q)}
{(1-yt)(1-yqt)(t-y)(t-yq)}
\]
against \(P_1P_{-1}=2+t+t^{-1}\), with the exact prefactor \((1+y)(1-q)/(2(1-yq))\). The residues at \(t=0,y,yq\) give (26).

The residual vacuum zeros are the roots of
\[
Q_y(q)=(y^2+y-1)q^2+(y-1)q-1.
\tag{27}
\]
Writing \(B(y,q)\) for the numerator in (26), direct polynomial elimination gives
\[
\operatorname{Res}_q(Q_y,B)
=(y-1)^3(y+1)^2(y+3)(y^2+y+1).
\tag{28}
\]
This is nonzero at the primitive fifth root \(y=\omega\). The two roots \(q_j\) of \(Q_\omega\) are simple and satisfy \(|q_j|<0.9\), as proved in [the complete exterior-period calculation](scalar-full-face-exterior-period-57.md). Thus
\[
\mathcal M_2(\omega,q_j)\ne0,\qquad j=1,2.
\tag{29}
\]

Choose \(N\equiv2\pmod5\), \(5\mid\ell_N\), \(\ell_N=o(N)\), and \(n_N=N-\ell_N\). The string length may tend to infinity. The same complete exterior-period calculation gives actual simple zeros \(q_{n,N,j}\) of the extensive-core vacuum with
\[
\mathcal Z_n[1](y_N,q_{n,N,j})=0,
\qquad
q_{n,N,j}=q_j+O_{\rho,\kappa}(n/N^2).
\tag{30}
\]
Uniformity of (18), including its \(q\)-disk, now implies
\[
\mathcal M_n(y_N,q_{n,N,j})
=\mathcal M_2(\omega,q_j)+O_{\rho,\kappa}(n/N^2).
\tag{31}
\]
In particular, the complete source fundamental response is nonzero at both actual vacuum zeros for all sufficiently large \(N\).

Set \(u_{n,N,j}=y_Nq_{n,N,j}\) and \(X_N=e^{\kappa\ell_N/N^2}\). Since \(n/N\to1\) and \(\ell_N/N\to0\), the exact current (5) has the asymptotic
\[
\boxed{
\mathcal R_{n,\ell_N}^{(1)}(x_N,u_{n,N,j})
=y_N^{E_n}
\frac{\kappa^2\ell_N^2}{N^4}
\Gamma_j
\left[1+O_{\rho,\kappa}\!\left(\frac{\ell_N}{N}+\frac1N\right)\right],
\quad
\Gamma_j=\omega(1+q_j)^2\mathcal M_2(\omega,q_j)\ne0.
}
\tag{32}
\]
Here \(|y_N^{E_n}|\to e^{-\kappa/2}\); its phase remains explicit. The \(X_N^{-2n}\) factor contributes the displayed \(O(\ell_N/N)\) correction and is not discarded before estimating.

Equations (30)--(32) exclude a finite uniform bound of this response by the absolute complete-source vacuum, even for an extensive core and a string with \(\ell_N=o(N)\). They also show why division by the vacuum cannot define the full response operator uniformly on the face.

The complete current \(\mathscr P_n^{\mathrm{out}}[\mathcal V_X]\) sums every paired degree in (4). This note controls its \(r=1\) channel after the full source contraction. It does not assert that the higher channels cannot cancel (32), and it does not replace the nonuniform all-mode scalar response by a finite Taylor expansion. Uniform control of that full paired sum remains the separate step needed for the complete insertion.
