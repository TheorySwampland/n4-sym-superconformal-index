# Complete assembly of several scalar strings

Date: 2026-10-27. Batch 60. The swapped Macdonald contraction from [batch 59](scalar-full-face-complete-paired-bound-59.md) extends to any number of actual strings without projecting their centers independently. The resulting formula retains the weighted determinant between string centers and the complete source between all string members. It gives a coefficient bound for each composition and for a growing signed family of compositions, with every paired degree and every order of the original surviving source summed.

On the original two-scalar face, let a partition of \(N\) have \(n\) singleton parts and \(m\) nontrivial parts. At \(R_N=e^{\kappa/N^2}\), the complete physical partition contribution obeys
\[
\boxed{
\|\mathscr J_{N;\boldsymbol\ell,1^n}\|_{R_N;\le K}
\le
\exp\!\left[C_\kappa\left\{
N(m+1)\log(N+K+2)
+\sqrt{N(m+1)(K+1)}+1\right\}
+\frac{\kappa K}{N^2}\right].
}
\tag{1}
\]
Here the norm retains every scalar Laurent power and original \(u\)-degree through \(K\). In particular, if \(K\le C_0N^2\) and \(m\le N/L_N\), where \(L_N/\log(N+1)\to\infty\), the entire signed sum over these partitions has norm \(e^{o(N^2)}\). This includes an extensive singleton core coupled to a growing number of nontrivial strings. No scalar localization conclusion is inferred from this all-scalar norm.

## Exact physical partition

Use the original two-scalar face and the auxiliary monomial
\[
f=x+u-xu,\qquad g=(1-x)u,\qquad
y=x^{-1},\qquad a=xu.
\tag{2}
\]
The letter \(a\) is not an additional original fugacity. Let
\[
\ell_1,\ldots,\ell_m\ge2,\qquad
M=\sum_{b=1}^m\ell_b,\qquad n+M=N,
\qquad X_b=x^{\ell_b},\qquad E_j=j(j-1)/2.
\tag{3}
\]
Write \(d_j=\#\{b:\ell_b=j\}\). The actual multiplicity denominator for this partition is \(n!\prod_{j\ge2}d_j!\), and its sign is \((-1)^{M-m}\).

For string centers \(Z=(z_1,\ldots,z_m)\), define
\[
\begin{aligned}
P_{\mathrm s}^{+}&=\sum_{b=1}^m z_b S_{\ell_b}(x),&
P_{\mathrm s}^{-}&=\sum_{b=1}^m z_b^{-1}S_{\ell_b}(x^{-1}),\\
S_j(x)&=\sum_{i=0}^{j-1}x^i,&
K^{\mathrm s}_{bc}&=\frac1{1-X_bz_b/z_c},\\
\mathcal B_{\boldsymbol\ell}(Z)
&=\operatorname{PE}[u(1-x)P_{\mathrm s}^{+}P_{\mathrm s}^{-}].
\end{aligned}
\tag{4}
\]
The last factor includes every within-string and string–string interaction. It has no SU subtraction.

For \(n\ge1\), retain the complete physical singleton functional
\[
\mathcal Z_n[F]=\mathcal L_{n,y}[\mathcal A_gF],
\qquad
\mathcal A_g=\operatorname{PE}[g(P_1(W)P_{-1}(W)-1)],
\qquad
\mathscr P_n^{\mathrm{out}}[F]=y^{E_n}\mathcal Z_n[F].
\tag{5}
\]
The normalized scalar functional has \(\mathcal L_{n,y}[1]=1\). The SU subtraction occurs exactly once in (5).

The complete string–singleton pair is
\[
\mathcal R_X(t)=X^{-1}
\frac{(1-t)(1-Xyt)(1-Xyat)(1-a/t)}
{(1-Xt)(1-yt)(1-yat)(1-a/(Xt))}.
\tag{6}
\]
Its scalar factor and its source factor are both retained. Define the marked, already contracted core current
\[
\mathcal U_{n,\boldsymbol X}(Z)
=\mathcal Z_n\!\left[
\prod_{b=1}^m\prod_{i=1}^n
\mathcal R_{X_b}(z_b/w_i)\right].
\tag{7}
\]
The center variables are not projected in this definition.

The weighted Cauchy product formula in [the exact string identity](scalar-chain-continuation.md) gives
\[
\boxed{
\begin{aligned}
\mathscr J_{N;\boldsymbol\ell,1^n}
={}&\frac{(-1)^{M-m}}{\prod_{j\ge2}d_j!}
\frac{(x;x)_N}{(x;x)_n}
x^{-E_M}y^{E_n}\\
&\quad\times\operatorname{CT}_{Z}
\left[
\det K^{\mathrm s}\,
\mathcal B_{\boldsymbol\ell}(Z)\,
\mathcal U_{n,\boldsymbol X}(Z)
\right].
\end{aligned}
}
\tag{8}
\]
The factorial \(1/n!\) is already included in (5). To verify the scalar powers, split the physical scalar pairs into pairs within the singleton group, within the string group, and between the two groups. The identity \(E_N=E_n+E_M+nM\), together with the \(x^{-nM}\) in the product of the scalar parts of (6), gives exactly \(x^{-E_M}y^{E_n}\) in (8). For \(m=1\), (8) reduces to the actual one-string formula, including \(1/(1-X_1)\).

In particular, (8) is not a product of separately projected one-string currents. The determinant and \(\mathcal B_{\boldsymbol\ell}\) mix nonzero center marks supplied by (7).

## Joint Macdonald contraction

Use Macdonald parameters \((a,a^2)\). Write \(P_\lambda=P_\lambda(W;a,a^2)\), \(Q_\lambda=b_\lambda P_\lambda\), and
\[
\begin{aligned}
\Pi_a(A,B)&=\operatorname{PE}[(1+a)AB],\\
C_n(y,a)&=\frac{(y;y)_n(1-ya)}{1-a},\\
A_{n,\nu}(a)&=\prod_{i=1}^n
\left(1-a^{\nu_i+2(n-i)+1}\right).
\end{aligned}
\tag{9}
\]
Batch 59 proves the exact finite-rank identity
\[
(1-a)^n b_\nu\mathcal N_{\nu,n}=A_{n,\nu}(a),
\tag{10}
\]
where \(\mathcal N_{\nu,n}\) is the torus norm with the weight
\(\prod_{i\ne j}(1-w_i/w_j)(1-aw_i/w_j)\), including \(1/n!\).

Introduce the multivariable multiplication coefficient
\[
\begin{aligned}
\prod_{b=1}^m
\Pi_a\bigl(W,(1-X_b)z_b\bigr)P_\lambda(W)
&=\sum_{\nu\supseteq\lambda}
\mathcal C_{\nu\lambda}(Z;\boldsymbol X)P_\nu(W),\\
\mathcal C_{\nu\lambda}(Z;\boldsymbol X)
&=Q_{\nu/\lambda}\!\left[
\sum_{b=1}^m(1-X_b)z_b;a,a^2\right].
\end{aligned}
\tag{11}
\]
All partitions have length at most \(n\). The coefficient is homogeneous of total center degree \(d=|\nu|-|\lambda|\), but it retains the degree in each center separately.

On the actual exterior center annulus, the exact pair formula is
\[
\mathcal R_X(t)=X^{-2}
\operatorname{PE}\!\left[
(1-X)y(1+a)t+(1-X)X^{-1}(1+a)t^{-1}\right].
\tag{12}
\]
For unitary \(W\), this is the Laurent expansion between the poles of radii \(|X|^{-1}\) and \(|y|^{-1}\). The actual \(|z_b|=1\) is in that annulus because \(|X_b|>1\). Formula (12) remains valid for arbitrary scalar phase; it is not restricted to a fifth-root-compatible string length.

Expand the source Cauchy kernel, multiply all positive and negative center vertices, and apply (10). Homogeneity in (11) combines \(y^{|\lambda|}y^d\) into \(y^{|\nu|}\). This gives the exact joint formula
\[
\boxed{
\begin{aligned}
\mathcal U_{n,\boldsymbol X}(Z)
={}&C_n(y,a)\left(\prod_{b=1}^mX_b^{-2n}\right)
\sum_{\ell(\nu)\le n}y^{|\nu|}A_{n,\nu}(a)\\
&\quad\times\sum_{\lambda\subseteq\nu}
\frac{b_\lambda}{b_\nu}
\mathcal C_{\nu\lambda}(Z;\boldsymbol X)
\mathcal C_{\nu\lambda}
\bigl((z_b^{-1}/X_b)_{b=1}^m;\boldsymbol X\bigr).
\end{aligned}
}
\tag{13}
\]
There is a single unbounded partition index. The two center degree vectors can differ, and their difference is precisely the center mark that must be retained in (8). Equality of their total degrees follows from core orthogonality. No assumption that the paired degrees agree separately at each string is used.

## Complete marked coefficient bound

For \(0<r<1\), set
\[
G(r)=\prod_{j\ge1}\frac{1+r^j}{1-r^j}.
\tag{14}
\]
The row-based cell-product estimate from batch 59 states that a product of any subset of Macdonald cell factors, or their inverses, has \(a\)-coefficient norm at most \(G(r)^n\). Each horizontal or vertical Pieri coefficient therefore costs at most \(G(r)^{2n}\), independently of partition size.

For one center, the negative vertex is the exact polynomial
\[
\Pi_a(W,-Xz)=\prod_{i=1}^n(1-Xzw_i)(1-aXzw_i).
\tag{15}
\]
The minus sign in (15) is plethystic, so this is the inverse Cauchy vertex.
Consequently, for fixed adjacent partitions, the corresponding single-center coefficient \(c_{\beta\alpha}(X)\) has norm
\[
\|c_{\beta\alpha}(X)\|_{L,r}
\le4^n L^{2n}G(r)^{6n},\qquad L\ge1.
\tag{16}
\]
The finite count \(4^n\) comes from the two vertical strips in (15); the horizontal strip has arbitrary length. Thus (16) sums all paired degrees.

Expanding (11) through \(m\) centers introduces a chain of \(m-1\) intermediate partitions between \(\lambda\) and \(\nu\). Ignoring ordering and nesting only enlarges its count, giving
\[
\#\{\text{intermediate chains}\}
\le\prod_{i=1}^n(\nu_i+1)^{m-1}.
\tag{17}
\]
Use unit coefficient weight on every center variable, weight \(L_b\ge1\) on \(X_b\), weight \(t\in(0,1)\) on \(y\), and weight \(r\) on \(a\). Then
\[
\|\mathcal C_{\nu\lambda}\|
\le
4^{nm}G(r)^{6nm}
\left(\prod_bL_b^{2n}\right)
\prod_i(\nu_i+1)^{m-1}.
\tag{18}
\]
The same bound applies after \(z_b\mapsto z_b^{-1}/X_b\), because its added \(X_b\)-powers are nonpositive. In (13), the outside factor \(\prod_bX_b^{-2n}\) removes half the resulting positive \(L_b\)-cost.

The ratio \(b_\lambda/b_\nu\) costs \(G(r)^{2n}\), while \(C_n\) and \(A_{n,\nu}\) together cost at most \(2^nG(r)^2\). Summing over \(\lambda\subseteq\nu\) adds at most \(\prod_i(\nu_i+1)\). For \(m\ge1\),
\[
\begin{aligned}
\sum_{\ell(\nu)\le n}
t^{|\nu|}\prod_i(\nu_i+1)^{2m-1}
&\le
\left[\sum_{j\ge0}(j+1)^{2m-1}t^j\right]^n\\
&\le
\frac{\bigl((2m-1)!\bigr)^n}{(1-t)^{2mn}}.
\end{aligned}
\tag{19}
\]
The last inequality follows from
\((j+1)^p\le p!\binom{j+p}{p}\) for nonnegative integers \(p,j\).

Combining (13)–(19) gives the full marked current bound
\[
\boxed{
\|\mathcal U_{n,\boldsymbol X}\|_{t,\boldsymbol L,r}
\le
2^n16^{nm}
\left(\prod_bL_b^{2n}\right)
G(r)^{12nm+2n+2}
\frac{\bigl((2m-1)!\bigr)^n}{(1-t)^{2mn}}.
}
\tag{20}
\]
This proves absolute convergence of the complete contraction on the stated weighted domain, including its full center coefficient array. For \(m=1\), it is exactly the bound \(32^nL^{2n}G(r)^{14n+2}(1-t)^{-2n}\) from batch 59.

## Center interaction and physical weight

Set
\[
R=R_N=e^{\kappa/N^2},\qquad
t=R^{-1},\qquad L_b=R^{\ell_b},\qquad
|u|=r/R.
\tag{21}
\]
Identifying \(y=x^{-1}\), \(X_b=x^{\ell_b}\), and \(a=xu\) cannot increase an absolute coefficient sum. A prefix through original \(u\)-degree \(K\) costs at most \((R/r)^K\).

The exact endpoint telescoping from [batch 52](scalar-long-string-source-factor-52.md) gives
\[
(1-x)S_A(x)S_B(x^{-1})
=\sum_{j=1}^{\min(A,B)}(x^{\alpha_j}-x^{\beta_j}),
\qquad \alpha_j\le0,\qquad1\le\beta_j\le N.
\tag{22}
\]
Each ordered string pair therefore contributes precisely \(\min(A,B)\) bosonic denominator factors and the same number of numerator factors to (4). Define
\[
T_{\boldsymbol\ell}
=\sum_{b,c=1}^m\min(\ell_b,\ell_c)
\le mM.
\tag{23}
\]
At the weights (21), a denominator has norm at most \((1-r)^{-1}\), because \(|u|R^{\alpha_j}\le r\). A numerator has norm at most \(1+rR^{N-1}\le C_\kappa\). Hence the complete source, with all its center marks, obeys
\[
\|\mathcal B_{\boldsymbol\ell}\|
\le\left(\frac{C_\kappa}{1-r}\right)^{T_{\boldsymbol\ell}}.
\tag{24}
\]
No string–string source term has been dropped.

The actual exterior Laurent expansion of a weighted center entry has norm
\[
\left\|\frac1{1-x^{\ell_b}z_b/z_c}\right\|_R
=\frac1{R^{\ell_b}-1}
\le\frac{N^2}{\kappa\ell_b}.
\tag{25}
\]
Expanding the determinant only after the complete core contraction therefore gives
\[
\|\det K^{\mathrm s}\|_R
\le m!\prod_{b=1}^m\frac1{R^{\ell_b}-1}
\le m!(C_\kappa N^2)^m.
\tag{26}
\]
This costs \(O_\kappa(m\log(N+1))\) in the logarithm. It avoids estimating \(m(m-1)/2\) separate scalar pair quotients.

The scalar polynomial ratio in (8) costs at most \(C_\kappa^M\). The factors \(x^{-E_M}\) and \(y^{E_n}\) decrease the coefficient weight, the multiplicity denominator is at most one, and
\[
\prod_bL_b^{2n}=R^{2nM}\le e^{\kappa/2}.
\tag{27}
\]
Finally, center projection is contractive after the multiplication in (8), because all center marks have been retained in (20), (24), and (26).

## Prefix estimate and signed assembly

Put \(r=e^{-\eta}\), \(0<\eta\le1\). The elementary estimates
\[
\log G(e^{-\eta})\le\frac{\pi^2}{3\eta},
\qquad
\log(1-R_N^{-1})^{-1}\le2\log(N+1)+C_\kappa,
\qquad
\log(1-e^{-\eta})^{-1}\le\log(C/\eta)
\tag{28}
\]
combine with (20), (24), and (26) to yield the more detailed bound
\[
\begin{aligned}
\log\|\mathscr J_{N;\boldsymbol\ell,1^n}\|_{R_N;\le K}
\le C_\kappa\bigg[
&N+nm\log(N+m+1)+m\log(N+1)\\
&+\frac{n(m+1)+1}{\eta}
+T_{\boldsymbol\ell}\log(C/\eta)
\bigg]
+\eta K+\frac{\kappa K}{N^2}.
\end{aligned}
\tag{29}
\]
Choose
\[
\eta=\min\!\left\{1,
\sqrt{\frac{n(m+1)+1}{K+1}}\right\}.
\tag{30}
\]
Using \(T_{\boldsymbol\ell}\le mM\le mN\) proves (1). The deliberately simpler bound (1) is uniform in \(n,m\) and every string length; (29) is sharper when the singleton core is small.

When \(n=0\), use (8) directly with the rank-zero source
\[
\mathcal Z_0[1]=\operatorname{PE}[-g]=\frac{1-u}{1-a}.
\tag{31}
\]
Its norm is at most \(2/(1-r)\). Equations (24)–(26), including the exact sign and multiplicity, then prove (29) with \(n=0\) after enlarging its constant. Thus (1) covers partitions with no singleton core as well. For \(m=0\), the all-singleton vacuum is bounded by the \(m=0\) specialization of the source contraction (9)–(10), or directly by the vacuum estimate in batch 59; it satisfies (1).

For \(K\le C_0N^2\), (1) implies
\[
\log\|\mathscr J_{N;\boldsymbol\ell,1^n}\|_{R_N;\le K}
\le C_{\kappa,C_0}
\left[N(m+1)\log(N+1)+N^{3/2}\sqrt{m+1}+1\right].
\tag{32}
\]
Let \(\mathcal F_N\) be any family of partitions with at most \(m_N\) nontrivial parts, and keep their original signs, multiplicities, and source factors. There are at most \(2^{N-1}\) partitions of \(N\), since partitions form a subset of ordered compositions. Taking the triangle inequality only after the complete contraction and multiplying by this count gives
\[
\boxed{
\left\|\sum_{\lambda\in\mathcal F_N}\mathscr J_{N;\lambda}
\right\|_{R_N;\le C_0N^2}
\le
\exp\!\left[
C_{\kappa,C_0}
\{N(m_N+1)\log(N+1)+N^{3/2}\sqrt{m_N+1}+N\}
\right].
}
\tag{33}
\]
In particular, for \(m_N\le N/L_N\),
\[
\log\left\|\sum_{\lambda\in\mathcal F_N}\mathscr J_{N;\lambda}
\right\|_{R_N;\le C_0N^2}
\le C_{\kappa,C_0}
\left[
\frac{N^2\log(N+1)}{L_N}
+\frac{N^2}{\sqrt{L_N}}
+N\log(N+1)+N^{3/2}
\right].
\tag{34}
\]
Therefore \(L_N/\log(N+1)\to\infty\) gives a subquadratic logarithm. An explicit admissible family consists of singleton parts and nontrivial parts longer than \(L_N\); each such partition automatically has \(m\le N/L_N\). The bound is uniform around the entire original scalar circle, including the fifth-root regulator.

## Remaining scope

The assembly (8), the joint contraction (13), and the bound (33) are exact for the full two-scalar source and a growing family of actual compositions. They retain the Weyl normalization, SU subtraction, exterior scalar power, center determinant, every source interaction, and all scalar Laurent powers. They do not divide by a vacuum and remain valid at its zeros.

For \(m\) proportional to \(N\), (32) is not subquadratic. Thus the complete family of dense short-string partitions is still outside the estimate. Growing degree in the other original physical sources is also not covered by this two-scalar contraction. The complementary [full-source analysis](scalar-full-source-collective-closure-60.md) treats a different sparse sector and identifies the self-coupled kernel left by a collective mixed-source expansion. Neither coefficient norm is a proof of capture in a quadratic scalar window.
