# A finite alphabet for the complete paired source

Date: 2026-10-23. Batch 36. On every admissible radial-pair configuration at the antipodal wall, the complete physical source is the dual Cauchy kernel of a positive finite alphabet containing exactly \(aN^2\) letters. The statement includes all cross-pair factors and arbitrary pair anchors. Every even pure-first-scalar resonant cycle admits a regrouping into admissible pairs, even when some of its original derivative colors exceed the two-cycle range.

The resulting source has Schur width at most \(aN^2\). After retaining the entire one-flavor factor, its coefficient of transverse degree \(D\) is a polynomial of flavor degree at most \(2D\), uses at most \(D\) alphabet letters, and introduces no new first-nome denominator. These are exact identities for the source restricted to the stated configurations. A representation of the **complete** highest functional by a current on those configurations is not established here; in particular the identities do not assign contour incidence or discard normal derivatives.

The [entry](../ENTRY.md) was reread in full. The physical source and exact operator trace are those in [the complete-source note](macdonald-complete-source-nilpotent-trace-35.md). The [source-radius obstruction](antipodal-source-radius-obstruction-35.md) and [mixed-source charge estimate](antipodal-mixed-source-charge-bound-35.md) remain unchanged. The calculations below are new algebraic deductions and have not undergone independent review.

## Physical source and sign convention

Fix \(a\ge1\), \(0<p<1\), even rank \(N=2m\), and

\[
t_0=-p^{-a},\qquad
q=\kappa uz,\qquad
\kappa=-p^{-a-1},\qquad
B=\frac{u+z-uz-q}{1-q}.
\tag{1}
\]

All expressions involving alphabets use Adams operations on every physical fugacity. Let \(\varepsilon\) denote the actual one-letter alphabet whose value is \(-1\), so

\[
p_n[\varepsilon]=(-1)^n,\qquad \varepsilon^2=1.
\]

Thus \(1+\varepsilon\) has two letters \(1,-1\); it is different from the zero virtual alphabet. A minus sign preceding an alphabet instead denotes virtual subtraction.

For a gauge alphabet \(Z\), write \(Z^*=\{Z_i^{-1}\}\) and

\[
\Omega[A]=\exp\left(\sum_{n\ge1}\frac{p_n[A]}n\right).
\]

The complete \(U(N)\) source relative to the physical Macdonald axis is exactly

\[
E_Z[B]=
\Omega\left[
\frac{1-\varepsilon p^{-a}}{1-p}\,ZZ^*B
\right].
\tag{2}
\]

The zero gauge weights are already included in \(ZZ^*\). No separate Cartan source is omitted.

## Cross-pair cancellation

Take any admissible paired gauge alphabet

\[
Z=\bigsqcup_{i=1}^{m}
\{y_i,\,-p^{j_i}y_i\},
\qquad -a\le j_i\le a.
\tag{3}
\]

The anchors \(y_i\) are arbitrary nonzero variables. For integers \(-a\le j,k\le a\), define

\[
[r]_p=1+p+\cdots+p^{r-1}\quad(r\ge1),
\qquad [0]_p=0,
\]

\[
\boxed{
C_{jk}
=[a-k]_p\left(p^{j-a}+\varepsilon p^{-a}\right)
+[a+k]_p\left(p^{-k-a}+\varepsilon p^{j-k-a}\right).
}
\tag{4}
\]

This is an ordinary finite alphabet with positive integral multiplicities. Some letters have negative numerical values because they contain \(\varepsilon\); positivity here refers only to their multiplicities. The number of letters, counting multiplicity, is

\[
2(a-k)+2(a+k)=4a.
\tag{5}
\]

The exact virtual-alphabet identity is

\[
\boxed{
-\frac{1-\varepsilon p^{-a}}{1-p}
(1+\varepsilon p^j)(1+\varepsilon p^{-k})
=C_{jk}.
}
\tag{6}
\]

To prove it, expand the numerator. Its ordinary and \(\varepsilon\)-parts after multiplication by the leading minus sign are

\[
\begin{aligned}
&p^{j-a}+p^{-k-a}-1-p^{j-k},\\
&\varepsilon\left(p^{-a}+p^{j-k-a}-p^j-p^{-k}\right).
\end{aligned}
\]

Their quotients by \(1-p\) are respectively

\[
\begin{aligned}
&p^{j-a}[a-k]_p+p^{-k-a}[a+k]_p,\\
&\varepsilon p^{-a}[a-k]_p
+\varepsilon p^{j-k-a}[a+k]_p.
\end{aligned}
\]

This proves (6), including the endpoint colors \(j,k=\pm a\).

Define the complete alphabet

\[
\boxed{
C(Z)=\bigsqcup_{i,k=1}^{m}
\frac{y_i}{y_k}\,C_{j_i j_k}.
}
\tag{7}
\]

All ordered pairs are present, including \(i=k\). Equations (5)–(7) give

\[
|C(Z)|=4am^2=aN^2,\qquad
\frac{1-t_0}{1-p}ZZ^*=-C(Z).
\tag{8}
\]

The second identity is plethystic: its \(n\)-th Adams component is the corresponding identity with every fugacity raised to the \(n\)-th power. Consequently

\[
\boxed{E_Z[B]=\Omega[-C(Z)B].}
\tag{9}
\]

Thus the cross-pair terms telescope into finite alphabets just as the individual pair terms do. No anchor integral has been performed.

## Regrouping an even resonant cycle

Consider a pure-\(t\) resonant cycle of length \(2r\), with edge multipliers \(t_0p^{s_\ell}\), \(s_\ell\ge0\), and

\[
\sum_{\ell=1}^{2r}s_\ell=2ar.
\tag{10}
\]

Choose one vertex as anchor. Its successive vertices have the form
\((-1)^\ell p^{e_\ell}y\), where the integer increments satisfy

\[
e_{\ell+1}-e_\ell=s_\ell-a\ge-a,
\qquad e_{2r}=e_0.
\tag{11}
\]

Let \(x_1,\ldots,x_r\) be the exponents of the positive-sign vertices, and \(w_1,\ldots,w_r\) those of the negative-sign vertices. The alternating directed edges give two bijections. The first obeys \(w_i\ge x_i-a\); the second obeys \(x_{i+1}\ge w_i-a\), with cyclic indexing.

If two finite lists admit a bijection satisfying \(b_i\ge a_i-a\), their increasingly sorted lists satisfy the same inequality term by term. Indeed, a failure at the \(k\)-th order statistic would require more than \(k-1\) values of the second list to be below their permitted partners. Apply this fact to both alternating bijections. For the sorted lists,

\[
\boxed{
x_{(k)}-a\le w_{(k)}\le x_{(k)}+a,
\qquad 1\le k\le r.
}
\tag{12}
\]

Pair the vertices \(p^{x_{(k)}}y\) and \(-p^{w_{(k)}}y\). Their relative color
\(j_k=w_{(k)}-x_{(k)}\) belongs to \([-a,a]\), so they form an admissible alphabet (3). The argument permits repeated exponents.

Applying this construction to each cycle shows that any gauge alphabet exhausted by a disjoint union of even pure-\(t\) resonant cycles has the positive finite alphabet (7). This is a regrouping of the same gauge points. It does not replace the original graph, its incidence, or the continued cycle by an arbitrary perfect matching. In particular, the proof does not treat vertices attached as trees, shared vertices of intersecting cycles, or derivatives transverse to a supporting configuration.

## Schur support

For any ordinary finite alphabet \(C\) of cardinality \(M\), the dual Cauchy identity is

\[
\Omega[-CB]
=\sum_{\lambda}
(-1)^{|\lambda|}s_\lambda[C]s_{\lambda'}[B].
\tag{13}
\]

Since \(s_\lambda[C]=0\) when \(\ell(\lambda)>M\), the partitions indexing the Schur functions in \(B\) have width at most \(M\). Equations (8)–(9) therefore imply

\[
\boxed{\text{Schur width in }B\le aN^2}
\tag{14}
\]

on every configuration (3). There is no bound on Schur height. In particular a one-letter source gives

\[
Q_C(u):=\Omega[-Cu]
=\prod_{x\in C}(1-ux),
\qquad \deg_u Q_C=M.
\tag{15}
\]

The finite width concerns the source before any completion of the gauge current. It cannot be transferred to the complete highest trace merely from the known one-flavor partition band.

## Exact transverse polynomial

For the complete physical alphabet in (1), define

\[
\Phi(x)=
\frac{(ux;q)_\infty(zx;q)_\infty}
{(uzx;q)_\infty(qx;q)_\infty}.
\tag{16}
\]

Equation (9) becomes the exact finite product

\[
E_Z[B]=\prod_{x\in C(Z)}\Phi(x).
\tag{17}
\]

Retain the entire one-flavor factor (15), rather than estimating its individual letters separately. Since
\((ux;q)_\infty=(1-ux)(uxq;q)_\infty\), equation (17) gives

\[
\boxed{
E_Z[B]=Q_C(u)\,G_C(u,z;\kappa),
}
\tag{18}
\]

\[
G_C=
\prod_{x\in C}
\frac{(zx;\kappa uz)_\infty
(\kappa u^2zx;\kappa uz)_\infty}
{(uzx;\kappa uz)_\infty
(\kappa uzx;\kappa uz)_\infty}.
\tag{19}
\]

Every factor of \(G_C-1\) has positive \(z\)-degree. Therefore

\[
G_C=\sum_{D\ge0}z^DP_D(C;u,\kappa),
\qquad P_0=1,
\tag{20}
\]

where \(P_D\) is a symmetric polynomial with integer coefficients in the individual letters of \(C\). More precisely,

\[
\boxed{
\deg_uP_D\le2D,\qquad
\deg_\kappa P_D\le D,\qquad
\deg_C P_D\le D.
}
\tag{21}
\]

Here \(\deg_C\) means total degree when the letters of \(C\) are treated as independent variables.

For a direct proof, the four factor types in (19), at product level \(r\ge0\), have nonconstant monomials

\[
\begin{array}{c|c|c|c}
\text{type}&\text{monomial}&\deg_z&(\deg_u,\deg_\kappa,\deg_C)\\ \hline
1&x\kappa^ru^rz^{r+1}&r+1&(r,r,1)\\
2&x\kappa^{r+1}u^{r+2}z^{r+1}&r+1&(r+2,r+1,1)\\
3&x\kappa^ru^{r+1}z^{r+1}&r+1&(r+1,r,1)\\
4&x\kappa^{r+1}u^{r+1}z^{r+1}&r+1&(r+1,r+1,1).
\end{array}
\tag{22}
\]

The first two occur in numerators and the last two in geometric denominators. At total \(z\)-degree \(D\), only \(r<D\) can contribute; every denominator is used to finite geometric order. Summing the displayed degrees proves (21).

In particular

\[
\deg_u[z^D]E_Z[B]\le aN^2+2D.
\tag{23}
\]

After substituting (4), (7), and \(\kappa=-p^{-a-1}\), every \(P_D\) is a finite Laurent polynomial in \(p\) and the anchors. There is no new first-nome denominator at fixed \(D\). The polynomial may contain negative nome powers, and these must be retained when imposing a bounded charge window.

## Conditional use for a completed current

Equations (9), (14), and (18)–(23) hold pointwise on the paired locus. They therefore pass through any legitimately defined linear current on that locus which acts on values of the insertion and permits coefficient extraction. The current may be signed and may include anchor integration. No positivity is required for these algebraic identities.

For example, if the actual highest physical functional had such a representation \(\mathscr L_N\), then its complete source coefficient would be

\[
[z^D]\mathcal T_N^U
=\mathscr L_N\!\left[
Q_{C(Z)}(u)\,P_D(C(Z);u,\kappa)
\right].
\tag{24}
\]

Equation (24) would preserve the exact one-flavor factor and add a polynomial using at most \(D\) alphabet letters. It is the precise form in which the source could enter an estimate on the completed current. A small value or a coefficient bound for \(\mathscr L_N[Q_C]\) alone does not bound its value with \(P_D\) inserted.

The missing support statement has an established algebraic analogue. Kasatani's [Definition 6.1 and Proposition 6.3](https://arxiv.org/pdf/math/0501272#page=19) construct ideals defined by disjoint wheel vanishing conditions and show their invariance under the double affine Hecke algebra. At \(k=1,r=2a+1\), the symmetric wheel set is the locus of admissible pairs used here. This identifies a relevant ideal, but does not identify it with the radical of the physical highest constant-term pairing.

Let \(I_{\mathrm{pair}}\) denote the invariant Laurent-polynomial ideal vanishing on all configurations (3). To justify a representation depending only on values there, a sufficient algebraic step would be

\[
\operatorname{Top}_N^U[F]=0
\qquad\text{for every }F\in I_{\mathrm{pair}}.
\tag{25}
\]

Neither the finite-degree norm spectrum nor the wheel-ideal stability theorem establishes (25). Support on the paired set only in the sense of a distribution can still leave normal derivatives, which need not obey (14) or (24). The polynomial shift annihilator from [the cleared-shift note](macdonald-cleared-shift-annihilator-35.md) supplies a different, weaker ideal condition and cannot be substituted for (25).

Thus the new result is an exact cross-pair alphabet, an admissible regrouping of every cycle-covered configuration, and a finite-degree source formula. An unconditional complete-aggregate Schur-width or entropy bound still requires the missing current or pairing statement.
