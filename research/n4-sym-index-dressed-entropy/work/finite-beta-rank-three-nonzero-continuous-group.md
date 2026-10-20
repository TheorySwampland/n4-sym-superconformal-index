# A nonzero physical continuous Bethe group

Date: 2026-10-20. At the actual rank-three regulator \(\delta=\beta/9\), the complete proper continuous Bethe group has a nonzero signed contribution:

$$
\boxed{
\begin{aligned}
\mathcal I_3^{\mathrm{cont}}
={}&0.0077213863071594905370686042361188797262288311122\\
&+0.0006293282830070211518628281251667786637828385066\,i
+\epsilon,
\end{aligned}
\qquad
|\operatorname{Re}\epsilon|,\ |\operatorname{Im}\epsilon|<6\times10^{-50}.
}
\tag{1}
$$

The statement uses the [global physical Koszul trace identity](finite-beta-global-koszul-trace.md), together with the actual finite-target base resolution. Those deductions await independent review. The new contribution here is a certificate for isolation of every complementary torsion group and for the nonzero value (1), including all product, Fourier, quadrature, and arithmetic errors. It replaces the conditional numerical identification in [the preceding rank-three calculation](finite-beta-rank-three-continuous-trace.md).

The group in (1) is the proper group supported over the continuous branch, including its resolved base points. Its definition does not require replacing that group by a sum of ordinary inverse Jacobians, or assuming the smooth reduced-curve hypotheses of the separate period formula. This is a fixed-rank result. It does not show suppression or growth of continuous groups as rank increases.

## Physical parameter

Retain the complete equal-nome source:

$$
\beta=\frac{\pi}{\sqrt{15}},\quad
\delta=\frac{\beta}{9},\quad
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\quad
p=e^{2\pi i\tau},\quad
t=e^{-\delta+2\pi i/5},\quad
v=pe^{\delta/2+4\pi i/5}.
\tag{2}
$$

Then \(tv^2=p^2\). Write

$$
W(x)=
\frac{\Gamma(tx)\Gamma(t/x)\Gamma(vx)^2\Gamma(v/x)^2}
{\Gamma(x)\Gamma(1/x)},
\qquad
\mathcal R(x)=\frac{W(px)}{W(x)}.
\tag{3}
$$

Every gamma has nomes \(p,p\). Gamma shifts and theta quasiperiodicity give

$$
\mathcal R(x)
=-x\,\frac{\theta(tx)}{\theta(t/x)}
\left[\frac{\theta(vx)}{\theta(v/x)}\right]^2.
\tag{4}
$$

Thus the logarithmic derivative can be evaluated without differentiating numerical gamma values:

$$
D(x)=1+T(tx)+T(t/x)+2T(vx)+2T(v/x),
\qquad T(z)=z\partial_z\log\theta(z).
\tag{5}
$$

The exact abelian normalization is
\(\mathcal I_1=(p;p)_\infty^2\Gamma(t)\Gamma(v)^2\).

## Complete fiber support

On the elliptic quotient put \(q_1=Q,\ q_2=P-Q,\ q_3=-P\). The two Bethe equations are precisely equality of the three multiplier values:

$$
\mathcal R(q_1)=\mathcal R(q_2)=\mathcal R(q_3),
\qquad q_1+q_2+q_3=0.
\tag{6}
$$

The multiplier has degree three. Its fiber divisor has Abel sum zero. Three distinct points in (6) therefore form a complete ordered fiber, giving the continuous branch. If exactly two points coincide, the configuration is \((q,q,-2q)\). The third point in the divisor already containing \(q,-2q\) must be \(q\), by the Abel sum. This configuration is a ramified ordered fiber, so it is also on the closure of the continuous branch.

The remaining possibility is three equal points. It gives \(q\in E[3]\): eight nonzero torsion points and the identity. The eight nonzero points fall into four cyclic subgroups represented by

$$
x_\omega=e^{2\pi i\omega/3},\qquad
y_\omega=x_\omega^2,\qquad
\omega\in\{1,\tau,\tau+1,\tau+2\}.
\tag{7}
$$

Each group has two quotient labelings. Equation (4), its elliptic periodicity, and inversion verify the Bethe equations exactly at these configurations.

This classification also controls the unresolved bases. The divisor of the degree-three multiplier is

$$
(\mathcal R)=2[\alpha]+[-2\alpha]-2[-\alpha]-[2\alpha],
\qquad e^{2\pi i\alpha}=p/v.
\tag{8}
$$

If all finite resolved multiplier ratios approach one at a base, the three individual multiplier values must approach a common zero or pole. At a zero, their points can only be \(\alpha\) or \(-2\alpha\). Their sum is zero only for the three orderings of \((\alpha,\alpha,-2\alpha)\); the pole case gives the three inversions. The potentially additional sums would require \(3\alpha=0\) or \(6\alpha=0\). Here one may choose
\(\alpha=-2/5+i/(36\sqrt{15})\), whose imaginary coordinate relative to \(\tau\) is \(1/18\). Neither torsion condition is possible.

At each of those six bases, the [physical resolution chart](finite-beta-physical-base-resolution.md) has, up to relabeling and inversion,

$$
u=w^2q,\qquad
\widetilde A_1|_{w=0}=\frac cq,\qquad
\widetilde A_2|_{w=0}=1,\qquad c\ne0.
\tag{9}
$$

The finite target \((1,1)\) lies at \(q=c\), where the first equation has a nonzero derivative in \(q\). Its zero set is a single local smooth graph. The exact continuous branch lies on that graph and makes the second equation identically one, so the common zero ideal there is precisely its reduced principal ideal. Consequently those base points add no separate finite-target component. They remain in the proper continuous group.

Any point of a resolved finite target above an indeterminacy is a limit of ordinary graph points. Equation (6) and the preceding common-value alternatives therefore exhaust its image. The six local charts in (9) exclude additional exceptional components over that image. Thus, after removing the torsion points, all remaining support belongs to the proper continuous group. No simple-branching assumption is needed for this support argument.

## Certified separation

Let \(J_\omega\) be the two-coordinate logarithmic Bethe determinant at (7):

$$
J_\omega=
[D(x_\omega)+D(x_\omega/y_\omega)]
[D(y_\omega)+D(x_\omega/y_\omega)]
-D(x_\omega/y_\omega)^2.
\tag{10}
$$

The interval calculation gives the strict lower bounds

| \(\omega\) | Certified lower bound for \(|J_\omega|\) |
| --- | ---: |
| \(1\) | \(10.18\) |
| \(\tau\) | \(112.65\) |
| \(\tau+1\) | \(9.78\) |
| \(\tau+2\) | \(13.15\) |

All eight nonzero torsion points are therefore isolated simple zeros. In particular, none can lie on the continuous branch, because its Bethe differential has a nontrivial tangent kernel.

At the identity the logarithmic derivative obeys the certified bound

$$
|D(1)|>6.11.
\tag{11}
$$

The Jacobian there is \(D(1)\begin{pmatrix}2&-1\\-1&2\end{pmatrix}\), so the collision is also a simple isolated zero. Each vector pair factor vanishes to order two; the product of the three pairs vanishes to order six. Its isolated trace is consequently zero.

These results make the proper splitting disjoint at the actual parameter:

$$
\mathfrak T_3=
\mathfrak T_{\mathrm{cont}}
+\sum_{\text{eight torsion points}}\frac{\mathcal W}{J}
+0.
\tag{12}
$$

The global physical trace identity and the two labelings in each group give

$$
\boxed{
\mathcal I_3^{\mathrm{cont}}
=\frac{\mathcal I_1^2}{6}\mathfrak T_{\mathrm{cont}}
=\mathcal I_3-\sum_{\omega}\mathcal B_\omega,
\qquad
\mathcal B_\omega=
\frac{\mathcal I_1^2}{3}
\frac{W(x_\omega)W(y_\omega)W(x_\omega/y_\omega)}{J_\omega}.
}
\tag{13}
$$

Thus the signed difference being enclosed is an actual proper continuous-group contribution. The prior isolation condition is no longer left to floating-point evidence.

## Certified complete period

Define

$$
a_m=
\frac{t^m+2v^m-(p^2/t)^m-2(p^2/v)^m-2p^m+2p^{2m}}
{m(1-p^m)^2}.
\tag{14}
$$

On a unit-circle annulus,

$$
W(x)=(1-x)(1-x^{-1})
\exp\!\left[\sum_{m\ge1}a_m(x^m+x^{-m})\right]
=\sum_{n\in\mathbb Z}w_nx^n.
$$

The exact constant-term identity is

$$
\mathcal I_3=\frac{\mathcal I_1^2}{6}\sum_{n\in\mathbb Z}w_n^3.
\tag{15}
$$

The certificate evaluates the corresponding discrete convolution with \(K=4096\) samples, using 1800 logarithmic Fourier modes. Each sampled value includes its omitted logarithmic tail before exponentiation and Fourier transformation.

Here are explicit bounds for all omitted infinite sums. Put \(r=|p|\), and let

$$
(b_j,c_j)=
(|t|,1),(|v|,2),(|p^2/t|,1),(|p^2/v|,2),(r,2),(r^2,2).
$$

For \(M=1800\), whenever \(b_je^\sigma<1\), the logarithmic Fourier tail on \(|\log|x||\le\sigma\) is bounded by

$$
L_M(\sigma)=
\frac1{(1-r^{M+1})^2}
\sum_j\sum_{\epsilon=\pm1}
\frac{c_j(b_je^{\epsilon\sigma})^{M+1}}
{(M+1)(1-b_je^{\epsilon\sigma})}.
\tag{16}
$$

An upper bound for the complete pair on that annulus is

$$
M_\sigma=(1+e^\sigma)(1+e^{-\sigma})
\exp\!\left[
2\sum_{m=1}^{M}|a_m|\cosh(m\sigma)+L_M(\sigma)
\right].
\tag{17}
$$

Choose \(s=1/25\). Both \(s\) and \(2s\) lie inside the physical analyticity strip. The two-variable integrand \(W(x)W(y)W(x/y)\) is bounded by \(M_s^2M_{2s}\) on \(|\log|x||,|\log|y||\le s\). Cauchy's coefficient estimate bounds the entire two-dimensional trapezoidal alias error by

$$
\boxed{
E_K\le
\frac{|\mathcal I_1|^2}{6}M_s^2M_{2s}
\frac{4e^{-sK}}{(1-e^{-sK})^2}.
}
\tag{18}
$$

This includes all nonzero integer alias pairs, including pairs with one zero index. No sign or positivity assumption is made.

The calculation gives \(M_s<1.227\times10^6\), \(M_{2s}<4.728\times10^6\), \(L_M(0)<4.120\times10^{-73}\), and \(E_K<1.199\times10^{-50}\).

## Product and arithmetic enclosure

The gamma product used for every isolated source value is

$$
\log\Gamma(z)=
\sum_{k\ge0}(k+1)
\left[\log(1-p^{k+2}/z)-\log(1-p^kz)\right].
\tag{19}
$$

After \(n=180\) terms, let
\(U=\max(r^n|z|,r^{n+2}/|z|)<1\). Its omitted logarithm has modulus at most

$$
\frac{(|z|+r^2/|z|)\,r^n[(n+1)-nr]}
{(1-r)^2(1-U)}.
\tag{20}
$$

For the theta derivative in (5),

$$
T(z)=\sum_{k\ge0}
\left[-\frac{p^kz}{1-p^kz}
+\frac{p^{k+1}/z}{1-p^{k+1}/z}\right],
$$

the tail after \(n\) terms is bounded by

$$
\frac{r^n(|z|+r/|z|)}
{(1-r)\left[1-\max(r^n|z|,r^{n+1}/|z|)\right]}.
\tag{21}
$$

The Pochhammer logarithm in \(\mathcal I_1\) has the analogous geometric tail. Every complex tail disk is enlarged to a rectangular Arb enclosure. All finite sums, logarithms, exponentials, derivatives in (5), determinants, FFT operations, and final subtractions use 256-bit ball arithmetic.

The [certificate script](finite_beta_rank_three_trace_certificate.py) executes its nondegeneracy and nonzero-enclosure assertions successfully. Its [complete output](finite_beta_rank_three_trace_certificate.json) records the bounds and resulting balls. In particular,

$$
\left|\mathcal I_3^{\mathrm{cont}}\right|>0.00774699.
\tag{22}
$$

This gives a nonzero continuous group with its actual complex phase. The established mechanism is a disjoint proper trace splitting together with a fully signed evaluation of the entire group; the internal period and first-normal-jet formula provides a separate route for resolving how that value is assembled.

## Simple branch certificate

The same certificate also removes the simple-branching assumption from the actual period calculation. Use the modular lattice with parameter \(\widehat\tau=-1/\tau\), and put \(A=\alpha/\tau\). Let

$$
X_A=\wp(A;\widehat\tau),\quad
Y_A^2=4X_A^3-g_2X_A-g_3,\quad
B=\frac{Y_A^2}{6X_A^2-g_2/2}-X_A.
\tag{23}
$$

If \(m=(6X_A^2-g_2/2)/Y_A\), the tangent line at \(A\) is \(L(X)=m(X+B)\), and the multiplier is
\(\mathcal R=(L-Y)/(L+Y)\). Changing the square-root choice for \(Y_A\) interchanges reciprocal multiplier values and does not affect the branch set.

Away from the elliptic two-torsion points, the critical equation factors into \(X-X_A\) and

$$
Q(X)=2X^2+c_1X+c_0,\qquad
c_1=6B+2X_A,\quad
c_0=g_2/2+6BX_A+2X_A^2.
\tag{24}
$$

This follows by differentiating \(Y/L\); its numerator is
\((6X^2-g_2/2)L-m(4X^3-g_2X-g_3)\).
The two points over \(X_A\) are the known double zero and double pole of \(\mathcal R\). The roots of \(Q\), with both signs of \(Y\), are its remaining four critical points.

Arb's elliptic invariant and \(\wp\) evaluations give the strict bounds

$$
|\operatorname{disc}Q|>0.00049957,\qquad
|Q(X_A)|>0.000062283,\qquad
|Y_A^2|>0.0000023335.
\tag{25}
$$

The two roots of \(Q\) have nonzero \(Y^2\), and their distances from \(X_A\) exceed \(0.00526\) and \(0.00591\). Thus all six critical points are distinct and simple. The four finite nonzero branch values are

$$
\begin{aligned}
\lambda_1&\simeq-0.00092299440271311054
-0.00165427274938669213i,\\
\lambda_2&\simeq-0.00048138984609365568
-0.00129972153405936379i,
\end{aligned}
\tag{26}
$$

and their reciprocals. Their pairwise separation exceeds \(0.00056632\); the certificate also encloses each away from zero and infinity. Riemann--Hurwitz gives total ramification six for a degree-three map from an elliptic curve, so this list is complete.

The compact ordered-fiber normalization is consequently smooth. At a distinct ordered fiber, the Bethe differential has rank one and a nonzero transverse coefficient. At a double fiber \(q_2=q_3=r,\ q_1=s\), the repeated root is simple ramification and \(s\) is a simple inverse point. In a suitable equation ordering, \(df_2=-d_1\,dQ\ne0\). On its smooth zero curve, \(q_1\) is the unique local inverse near \(s\) of the multiplier at \(q_2\); the Abel relation forces \(q_3\) to be the other inverse, so the other equation vanishes identically. The common ideal is therefore reduced and principal. The same argument applies to the other labelings. A triple branch is excluded by (25), and the six physical bases have the transverse chart (9).

Together with the disjoint torsion certificate, this verifies the actual reduced, isolated, rank-one component hypotheses used by the period and first-normal-jet formula. It does not require extrapolating those hypotheses to another rank or another parameter.
