# Coalescent flavor pole and projected source cancellation

Date: 2026-10-27. Batch 55. Near the fifth scalar root, a string whose length is divisible by five has a complete gamma defect of the form \(G(Xt)/G(t)\), with \(X=x^\ell\to1\). Its flavor poles meet zeros of the same multiplicity. Grouping each cluster before taking residues gives finite divided differences and confluent jets, including the physical \(u=v\) double pole and the \(p=q\) descendant multiplicities.

The complete descendant family also has a uniform resummation in the original physical source. After the center projection, this regular source has no first-order response: its change is exactly divisible by \((1-x^\ell)^2\). Combined with the scalar Hardy-space identity in [the fifth-root defect comparison](scalar-fifth-root-defect-comparison-55.md), it changes the scalar-only center integral by at most \(O_{\beta,\kappa}((n\log X)^2)\), uniformly over unitary singleton configurations. This is an actual restriction after the center projection. It does not give a small operator on the full four-charge coefficient norm or an unconditional comparison after a signed core integral.

## Exact root-near defect

Retain the source, original charge relation, and normalization of [the one-string core identity](scalar-one-string-paired-core-54.md):
\[
h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)},
\qquad q=xuv/p,
\qquad h_m=h(x^m,u^m,v^m,p^m).
\tag{1}
\]
Let
\[
\zeta=e^{2\pi i/5},\qquad
x=\zeta e^{\kappa/N^2},\qquad
5\mid\ell,\qquad
X=x^\ell=e^\epsilon,\qquad
\epsilon=\frac{\kappa\ell}{N^2},\qquad
n+\ell=N.
\tag{2}
\]
The exact identities below also allow a small complex \(\epsilon\). All source estimates use a fixed strict transverse chamber. They retain the regulator scale in (2).

With \(\Gamma(a)=\Gamma(a;p,q)\), define
\[
G(t)=\frac{\Gamma(t)\Gamma(uvt)}{\Gamma(ut)\Gamma(vt)}.
\]
The complete cross interaction between the string and one singleton is exactly
\[
\boxed{
\mathcal R_\ell(t)
=\frac{G(Xt)}{G(t)}.
}
\tag{3}
\]
Consequently \(\mathcal R_\ell\equiv1\) at \(X=1\) as a meromorphic identity. It is essential to take this ratio before separating its coalescent poles and zeros.

The physical fugacities may themselves vary along the prescribed path to the root. In (3) the same fugacities occur in numerator and denominator. Their parameter derivatives therefore cancel in the first variation at \(X=1\); the remaining derivative is \(t\partial_t\log G(t)\) at the limiting parameters.

## Complete local cluster

Suppose a cluster of poles of \(G\), counted with multiplicity, is \(\lambda_1,\ldots,\lambda_m\). On a neighborhood containing this cluster and its small scaled displacement, write
\[
G(t)=g(t)\prod_{a=1}^m(1-t/\lambda_a)^{-1},
\]
where \(g\) is holomorphic and nonvanishing. Then
\[
\mathcal R_\ell(t)
=\frac{g(Xt)}{g(t)}
\prod_{a=1}^m\frac{1-t/\lambda_a}{1-Xt/\lambda_a}.
\tag{4}
\]
The poles are at \(\alpha_a=\lambda_a/X\); the matching zeros remain at \(\lambda_a\). Let \(\psi\) be a holomorphic test on this neighborhood and set \(f_X(t)=g(Xt)\psi(t)/g(t)\). With
\[
Q(t)=\prod_{a=1}^m(t-\lambda_a),
\]
the sum of all residues in the cluster is
\[
\boxed{
\sum_a\operatorname*{Res}_{t=\alpha_a}
\left[\mathcal R_\ell(t)\psi(t)\frac{dt}{t}\right]
=X^{-m}
\left[\frac{Q(t)f_X(t)}t\right]_{\alpha_1,\ldots,\alpha_m}.
}
\tag{5}
\]
The bracket is the divided difference of order \(m-1\), with the usual derivative value at repeated nodes. For distinct nodes, (5) follows directly from the sum
\[
X^{-m}\sum_a
\frac{Q(\alpha_a)f_X(\alpha_a)}
{\alpha_a\prod_{b\ne a}(\alpha_a-\alpha_b)}.
\]
The divided-difference form extends through every collision. In particular, denominators involving the separation of flavor poles are absent from the grouped value.

For one pole of multiplicity \(m\), put
\[
\alpha=\lambda/X,\qquad a=1-X^{-1},\qquad
\eta=1-\alpha/t.
\]
Its complete rational block is
\[
\left(\frac{1-t/\lambda}{1-Xt/\lambda}\right)^m
=\left(1-\frac a\eta\right)^m.
\tag{6}
\]
Therefore the exact cluster residue is the finite jet
\[
\boxed{
\sum_{j=1}^m\binom mj(-a)^j
[\eta^{j-1}]
\frac{f_X(\alpha/(1-\eta))}{1-\eta}.
}
\tag{7}
\]
The principal part of order \(j\) has an explicit factor \(a^j\). The leading residue is \(-ma f_X(\alpha)\); higher derivatives enter with higher powers of the displacement. On a fixed cluster boundary separated from all other divisors, Cauchy's formula bounds the grouped residue by \(C_m|\epsilon|\|\psi\|\), uniformly as the nodes within the cluster collide. This local statement does not assert a bound uniform in an unbounded descendant multiplicity.

Zeros of \(G\) have the opposite orientation. For a zero of order \(m\) at \(\lambda\), the singular block is
\[
\left(\frac{1-Xt/\lambda}{1-t/\lambda}\right)^m
=\left(1+\frac{X-1}{\eta}\right)^m,
\qquad \eta=1-\lambda/t.
\tag{8}
\]
Its residue jet has the same structure, with \((-a)^j\) replaced by \((X-1)^j\) and the pole at \(\lambda\). Equations (4)–(8) therefore account for both orientations of every divisor of the complete gamma quotient.

## Coincident physical flavor

The first flavor poles of \(G\) occur at \(\lambda_u=xu\) and \(\lambda_v=xv\). For a cluster containing these two poles, (5) has the particularly transparent form
\[
\boxed{
-a\{f_X(\lambda_u/X)+f_X(\lambda_v/X)\}
+a^2
\frac{\lambda_u f_X(\lambda_u/X)
-\lambda_v f_X(\lambda_v/X)}{\lambda_u-\lambda_v}.
}
\tag{9}
\]
The second term is a divided difference, not a singular inverse flavor gap. At \(u=v\), with \(\alpha=xu/X\), its exact limit is
\[
\boxed{
-2a f_X(\alpha)
+a^2\{f_X(\alpha)+\alpha f_X'(\alpha)\}.
}
\tag{10}
\]
Thus the first physical double pole has an \(O(\epsilon)\) grouped residue and an \(O(\epsilon^2)\) derivative term. Estimating its two separated simple residues before combining them would miss this cancellation.

At \(p=q\), the gamma zero at \(p^{k+2}\) has order \(k+1\): its product representation has one vanishing numerator factor for every pair of nonnegative indices with sum \(k\). With \(u=v\) and \(xu^2=p^2\), the corresponding flavor divisor of \(G\) is
\[
\lambda_k=xu\,p^k,
\qquad m_k=2(k+1),\qquad k\ge0.
\tag{11}
\]
At the physical limiting phases \(x=\zeta\), \(u=v=p\zeta^2\), one has \(\lambda_k=p^{k+1}\zeta^3\). The two numerator arguments of \(G\) at this point carry the nontrivial phases \(\zeta^3\) and \(\zeta^2\), so they do not cancel the displayed flavor multiplicity. Formula (7), with \(m=2(k+1)\), gives its complete confluent residue. If \(p\) and \(q\) are slightly separated, the same value is the confluent limit of the divided difference (5) for the \(2(k+1)\) nearby flavor poles.

These statements describe the coincident physical submanifold of the original four-charge family. They do not require setting \(p=q\) on an exterior continuation path that instead holds the independent transverse fugacities fixed. The general formula (5) retains that splitting automatically. Additional collisions caused by core eigenvalues are included by enlarging the cluster before taking its residue.

## Uniform resummation of the full source

Local residue jets are not an appropriate way to sum arbitrarily deep descendants. The complete regular interaction supplies that sum directly. Let
\[
H(t)=\operatorname{PE}[ht].
\]
For one ratio \(t\), its exact regular factor is
\[
\begin{aligned}
\mathcal E_X(t)
&=\frac{H(t)}{H(Xt)}\frac{H(x/(Xt))}{H(x/t)}\\
&=\operatorname{PE}\left[(1-X)h\left(t+\frac{x}{Xt}\right)\right].
\end{aligned}
\tag{12}
\]
This expression contains every flavor and derivative descendant, including the numerator factors of the physical source. Neither flavor coincidence nor period coincidence changes it.

For \(n\) singleton variables, write \(P_m=\sum_iw_i^m\). The full regular cross source and its logarithm are
\[
\begin{aligned}
\mathcal E_{X,n}(z,W)
&=\operatorname{PE}\left[(1-X)h
\left(zP_{-1}+\frac{x}{Xz}P_1\right)\right],\\
L_{X,n}
&=\sum_{m\ge1}\frac{(1-X^m)h_m}{m}
\left(z^mP_{-m}+(x/X)^m z^{-m}P_m\right).
\end{aligned}
\tag{13}
\]
At fixed scalar \(x\), use a weighted coefficient Wiener norm in the original transverse variables \(u,v,p\), after imposing \(q=xuv/p\), and in the gauge Laurent variables. Scalar powers have already been evaluated at this \(x\). A fixed strict transverse margin gives a geometric majorant for the Adams letters in this norm. On a fixed smaller gauge annulus,
\[
|1-X^m|\le m|\epsilon|e^{m|\epsilon|}
\]
therefore implies
\[
\boxed{
\|L_{X,n}\|\le C_\beta n|\epsilon|=:A,
\qquad
\|\mathcal E_{X,n}^{\pm1}\|\le e^A,
\qquad
\|\mathcal E_{X,n}-1\|\le e^A-1.
}
\tag{14}
\]
The constants are uniform at \(u=v\) and \(p=q\), as well as under their small splittings. The proof uses the entire convergent source before separating descendant residues. Thus (14) is the uniform all-descendant statement; it does not require summing the absolute values of the individual jets (7).

## Exact second-order center projection

Every term of \(L_{X,n}\) has nonzero center charge. Consequently
\[
\operatorname{CT}_zL_{X,n}=0.
\tag{15}
\]
Applying the center projection to the exponential series gives the stronger bound
\[
\boxed{
\left\|\operatorname{CT}_z\mathcal E_{X,n}-1\right\|
\le e^A-1-A.
}
\tag{16}
\]
This is \(O_\beta((n|\epsilon|)^2)\) when \(n|\epsilon|\) is bounded. It is a bound after the center projection, not just a pointwise estimate of the unprojected source.

There is also an exact statement before evaluating scalar powers. In the original four-charge Laurent-series ring completed by positive transverse degree, put \(D=1-x^\ell\). Every Adams factor \(1-x^{m\ell}\) is divisible by \(D\). Equations (13) and (15) therefore imply
\[
\boxed{
\mathcal E_{X,n}-1\in D\mathscr R,
\qquad
\operatorname{CT}_z(\mathcal E_{X,n}-1)\in D^2\mathscr R.
}
\tag{17}
\]
Indeed, write \(L_{X,n}=DB\). Then \(\operatorname{CT}_zB=0\), and every surviving term of \(\operatorname{CT}_z(e^{DB}-1)\) contains at least two factors of \(D\). This argument retains the actual signed source and every original charge.

The first quadratic response has a concise form. Regard \(X=e^\epsilon\) momentarily as the displacement parameter in (13), with the physical fugacities fixed, and then substitute \(X=x^\ell\). At \(\epsilon=0\),
\[
L_{X,n}
=-\epsilon K(z)+O(\epsilon^2),
\qquad
K(z)=\sum_{m\ge1}h_m
\left(z^mP_{-m}+x^m z^{-m}P_m\right).
\]
All coefficients in the logarithm still have zero center charge. Hence
\[
\boxed{
\operatorname{CT}_z\mathcal E_{X,n}
=1+\epsilon^2\mathcal Q_n(x;W)+O_\beta(n^3|\epsilon|^3e^{C_\beta n|\epsilon|}),
\qquad
\mathcal Q_n=\sum_{m\ge1}x^m h_m^2P_mP_{-m}.
}
\tag{18}
\]
The square is \(h_m^2\), not \(h_{2m}\). This follows because the constant term of \(K^2\) pairs the positive and negative terms of the same mode. Formula (18) identifies one explicit analytic double-trace observable as the first nonzero regular-source response. It is not a truncation of the physical letter to finitely many modes.

For an exact original-charge example, extraction from the full source gives
\[
\boxed{
[u^2v^0p^0]\operatorname{CT}_z\mathcal E_{X,n}
=x^{1-\ell}(1-x^\ell)^2P_1P_{-1}.
}
\tag{19}
\]
The second Adams mode at this charge has nonzero center charge and vanishes under the projection; the displayed term comes from the two opposite first modes.

## Contribution to the actual center integral

Separate the scalar rational factor from the full defect:
\[
S_X(t)=X^{-1}
\frac{(1-t)(1-Xt/x)}{(1-Xt)(1-t/x)},
\qquad
\mathcal S_{X,n}(z,W)=\prod_iS_X(z/w_i).
\tag{20}
\]
Then the actual center integral and its scalar-only version are
\[
\mathcal V_\ell=\operatorname{CT}_z(\mathcal S_{X,n}\mathcal E_{X,n}),
\qquad
\mathcal V_\ell^{\mathrm{sc}}=\operatorname{CT}_z\mathcal S_{X,n}.
\tag{21}
\]
At the exact fifth-root angle, [the scalar comparison](scalar-fifth-root-defect-comparison-55.md) supplies a homologous midpoint circle and the uniform estimate
\[
\|\mathcal S_{X,n}-1\|_{L^1}
\le Cn\epsilon\log(e/\epsilon).
\tag{22}
\]
Its scalar contour construction is not repeated here. The full regular source is analytic on the intervening fixed annular margin, so its constant-term identity (15) is valid on that circle.

Now use the exact decomposition
\[
\mathcal V_\ell-\mathcal V_\ell^{\mathrm{sc}}
=\operatorname{CT}_z(\mathcal E_{X,n}-1)
+\operatorname{CT}_z\bigl[(\mathcal S_{X,n}-1)(\mathcal E_{X,n}-1)\bigr].
\tag{23}
\]
Equations (14), (16), and (22) prove
\[
\begin{aligned}
|\mathcal V_\ell-\mathcal V_\ell^{\mathrm{sc}}|
\le{}&e^A-1-A
+Cn\epsilon\log(e/\epsilon)(e^A-1),\\
\boxed{
|\mathcal V_\ell-\mathcal V_\ell^{\mathrm{sc}}|
\le C_{\beta,\kappa}(n\epsilon)^2\log(e/\epsilon).
}
\end{aligned}
\tag{24}
\]
The second inequality uses \(n\epsilon=\kappa n\ell/N^2\le\kappa/4\). It is uniform over every unitary singleton configuration and over coincident physical flavor and period parameters in the strict transverse chamber. In particular, the first-order center response is purely scalar; the complete nonscalar source enters at second order.

The local residue formulas alone did not establish this projected restriction. It uses the complete-source resummation, its zero center-charge logarithm, and the scalar contour estimate. The exact divisibility and fixed-scalar bounds (16)–(18) also hold in a bounded \(N^{-2}\) angular corridor, with \(|\epsilon|\) in place of \(\epsilon\). Applying (24) there additionally requires the appropriate scalar contour norm; the exact-angle bound (22) is not presumed throughout that corridor.

## Removal of the logarithmic loss

The sharper scalar identity in [the fifth-root comparison](scalar-fifth-root-defect-comparison-55.md) removes the logarithm from (24). Put
\[
r=\sqrt{R/X},\qquad b=(RX)^{-1/2},
\qquad
B_\theta(y)=(RX)^{-n/2}
\prod_i\frac{y-\theta r w_i}{1-b\theta^{-1}w_i^{-1}y},
\quad \theta\in\{1,\zeta\}.
\]
These functions are analytic in the unit disk. The scalar identity and its norm bounds give
\[
\begin{gathered}
\mathcal S_{X,n}(ry,W)=\zeta^{-n}B_\zeta(y)\overline{B_1(y)},
\qquad |y|=1,\\
c_\theta:=B_\theta(0)=(-\theta)^nX^{-n}\prod_iw_i,
\qquad \|B_\theta\|_{H^2}\le1,\\
\|B_\theta-c_\theta\|_{H^2}^2
\le X^{-n}-X^{-2n}\le n\epsilon=:a_0.
\end{gathered}
\tag{25}
\]
The full regular source on this circle factors as \(\mathcal E_{X,n}(ry,W)=U(y)\overline{V(y)}\), using its positive and negative analytic vertices from (13). Both have constant term one. A fixed strict transverse margin permits a fixed radius \(R_0>1\) for which their weighted Taylor norms obey
\[
\|U-1\|_{R_0},\ \|V-1\|_{R_0}
\le C_{\beta,\kappa}a_0.
\tag{26}
\]
Here \(\|\sum f_ky^k\|_{R_0}=\sum|f_k|R_0^k\), and \(a_0\le\kappa/4\). Complex physical fugacity phases are allowed; \(V\) is formed by conjugating the coefficients of the negative vertex, not by assuming positivity of the source.

The low Taylor coefficients of the scalar tails are smaller than their total \(H^2\) norm. For any fixed \(\rho_0<1\),
\[
\frac{B_\theta(y)}{c_\theta}
=\exp\left[-\sum_{j\ge1}
\frac{r^{-j}-b^j}{j}\theta^{-j}P_{-j}y^j\right],
\qquad r^{-j}-b^j=b^j(X^j-1).
\]
Consequently, writing \(B_\theta=c_\theta+\sum_{k\ge1}b_{\theta,k}y^k\), one has
\[
|b_{\theta,k}|\le C_{\rho_0,\kappa}a_0\rho_0^{-k}.
\tag{27}
\]
Choose \(\rho_0R_0>1\). With the \(H^2\) inner product linear in its first slot, the exact center correction is
\[
\mathcal V_\ell-\mathcal V_\ell^{\mathrm{sc}}
=\zeta^{-n}
\left\{\langle B_\zeta U,B_1V\rangle
-\langle B_\zeta,B_1\rangle\right\}.
\tag{28}
\]
For example, put \(\mathfrak u=U-1\) and \(T_\theta=B_\theta-c_\theta\). The term \(\langle B_\zeta\mathfrak u,B_1\rangle\) equals \(c_\zeta\langle\mathfrak u,T_1\rangle+\langle T_\zeta\mathfrak u,T_1\rangle\). Equations (26)–(27) bound the first summand by \(Ca_0^2\); equation (25) and \(\|\mathfrak u\|_\infty\le Ca_0\) bound the second by \(Ca_0^2\). The other linear term has the same bound. The term containing both \(U-1\) and \(V-1\) is at most \(Ca_0^2\) by \(\|B_\theta\|_{H^2}\le1\). Thus
\[
\boxed{
|\mathcal V_\ell-\mathcal V_\ell^{\mathrm{sc}}|
\le C_{\beta,\kappa}(n\epsilon)^2,
\qquad |w_i|=1.
}
\tag{29}
\]
This exact-angle estimate is uniform in all core configurations, including coincident eigenvalues, and in the physical equal-flavor and equal-period specialization. It is stronger than (24). The fixed angular corridor requires its own scalar Hardy or contour control and is not included in (29).

## Paired norm and signed core

The logarithm-free estimate (29) gives the strongest uniform signed-core bound here. Let \(\mathscr P_n^{\mathrm{out}}\) be the exact physical core functional in batch 54, write its complex measure as \(d\mu_n\), and set \(\mathrm{TV}_n=\int|d\mu_n|\). Then
\[
\left|\mathscr P_n^{\mathrm{out}}[\mathcal V_\ell-\mathcal V_\ell^{\mathrm{sc}}]\right|
\le C_{\beta,\kappa}(n\epsilon)^2\mathrm{TV}_n.
\]
The following paired norm records more of the physical insertion than this uniform bound and may support a sharper estimate of the remaining conditioning.

The projected regular source has its own exact paired hierarchy. Set
\[
A_{\mathrm{reg}}=(1-X)h,\qquad s=x/X,
\qquad
F_r^\pm(W)=\mathsf h_r[A_{\mathrm{reg}}W^{\pm1}],
\]
where \(\sum_{r\ge0}\mathsf h_r[U]z^r=\operatorname{PE}[zU]\). Then
\[
T(W)-1:=\operatorname{CT}_z\mathcal E_{X,n}-1
=\sum_{r\ge1}s^rF_r^-(W)F_r^+(W).
\tag{30}
\]
For \(|s|=R/X<1\), define the two nonnegative vertex norms
\[
\mathcal L_\pm(W)^2
=\sum_{r\ge1}|s|^r|F_r^\pm(W)|^2
=\int_0^{2\pi}
\left|\operatorname{PE}[|s|^{1/2}e^{i\theta}A_{\mathrm{reg}}W^{\pm1}]-1\right|^2
\frac{d\theta}{2\pi}.
\tag{31}
\]
The equality is Parseval's identity on a circle strictly inside the analytic vertex domain. Cauchy–Schwarz in the paired degree gives
\[
|T(W)-1|\le\mathcal L_-(W)\mathcal L_+(W),
\qquad
\mathcal L_\pm(W)\le e^{C_\beta n\epsilon}-1.
\tag{32}
\]

The actual paired insertion satisfies
\[
\boxed{
\left|\mathscr P_n^{\mathrm{out}}[T-1]\right|
\le
\left(\int\mathcal L_-^2|d\mu_n|\right)^{1/2}
\left(\int\mathcal L_+^2|d\mu_n|\right)^{1/2}.
}
\tag{33}
\]
This bound retains the specific paired source observables rather than replacing them by an unrestricted family of marks. Combining it with (23) gives the full source correction after the core integral
\[
\begin{aligned}
\left|\mathscr P_n^{\mathrm{out}}[\mathcal V_\ell-\mathcal V_\ell^{\mathrm{sc}}]\right|
\le{}&
\|\mathcal L_-\|_{L^2(|\mu_n|)}
\|\mathcal L_+\|_{L^2(|\mu_n|)}\\
&+Cn\epsilon\log(e/\epsilon)(e^A-1)\,\mathrm{TV}_n\\
\le{}&C_{\beta,\kappa}(n\epsilon)^2\log(e/\epsilon)\,\mathrm{TV}_n.
\end{aligned}
\tag{34}
\]
The direct Hardy estimate (29) improves the last bound in (34) to \(C_{\beta,\kappa}(n\epsilon)^2\mathrm{TV}_n\). Multiplication by the exact partition factor \(C_{N,\ell}\) from batch 54 converts either estimate into the corresponding bound for the actual signed partition contribution.

The inequalities are unnormalized and remain valid if the core period vanishes. When \(\mathscr P_n^{\mathrm{out}}[1]\ne0\), a sufficient condition for this source correction to be negligible relative to that period is
\[
(n\epsilon)^2
\frac{\mathrm{TV}_n}{|\mathscr P_n^{\mathrm{out}}[1]|}\longrightarrow0.
\tag{35}
\]
An estimate of the two actual norms in (33) may improve this sufficient condition. Neither the vertex bounds nor root-near divisor cancellation controls the displayed conditioning ratio. Comparison of the scalar-only center with the unperturbed core is a separate, first-order requirement supplied by the scalar estimate.

## Original-charge scope

The divisibility in (17) is an exact four-charge statement. Smallness in (14) and (16), however, uses the value of \(1-x^\ell\) at a specified scalar phase. It does not survive an absolute norm on the scalar coefficient array. Already for \(n=1\), the scalar coefficient norm of the actual term (19), at radius \(R\), is
\[
R^{1-\ell}(1+R^\ell)^2\longrightarrow4
\quad\text{as}\quad \epsilon\to0,
\tag{36}
\]
while its value at \(x=\zeta R\), \(5\mid\ell\), is \(O(\epsilon^2)\). The cancellation is between distinct original scalar charges and has not been discarded or regraded.

Thus grouping the complete source gives a uniform near-identity multiplier at a fixed root-near scalar fugacity and a stronger quadratic restriction after the center projection. It gives a finite jet for each coalescent residue cluster and the explicit first double-trace response (18), but it does not collapse all descendant orders into a fixed finite packet on the original coefficient ring. No small operator on that full four-charge coefficient norm, and no unconditional norm comparison through the remaining signed physical core, is inferred. The strongest center restriction proved here is (29), with the remaining signed-core condition made explicit in (35).
