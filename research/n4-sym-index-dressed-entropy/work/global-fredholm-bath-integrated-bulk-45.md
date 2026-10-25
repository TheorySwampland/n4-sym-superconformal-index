# Bath-integrated rank-\(N\) bulk and its wall defect

Date: 2026-10-25. Batch 45, baseline fd973bf. The exploration entry was reread in full. This note integrates the complete self interaction in an extended periodic-Schur kernel and obtains an exact rank-\(N\) expression. Its complete signed pairing has a two-species Gaussian Schur complement. The actual kernel differs by an explicit wall term, which is retained throughout. An exact first-surplus calculation shows that the wall term need not cancel after the full signed pairing.

No estimate for the omitted wall amplitude or new complete physical-sector interval is claimed. The rank-\(N\) bulk also has a Schur-complement singularity inside the physical Taylor disk, so its pointwise estimate cannot be used as a bound on the full \(24N^2\) Taylor jet.

## Exact extension and defect

Write \(X_k=p_k(X)\), \(Y_k=p_k(Y)\), \(d=mN\), and

$$
\begin{aligned}
\delta_k(x)&=(1-p^k)
\left[\frac{1-x^{3k}/p^k}{(1-x^k)^3}-1\right],\\
a_k(x)&=p^k-\delta_k(x),\qquad
g_k(x)=1-a_k(x),\qquad
f_k(x)=-\frac{a_k(x)}{g_k(x)}.
\end{aligned}
\tag{1}
$$

Thus

$$
g_k(x)=
\frac{(1-p^k)(1-x^{3k}/p^k)}{(1-x^k)^3}.
\tag{2}
$$

The complete pure-reference kernel, after ordinary involution in both alphabets, is the [periodic-Schur sum from batch 43](global-fredholm-charged-periodic-schur-43.md):

$$
\mathcal C^{\,0}_{m,N}(X,Y)
=
\sum_{\substack{\nu,\mu\\\nu_1\le m}}
p^{|\mu|}
s_{(m^N,\nu)/\mu}(X)s_{\nu/\mu}(Y).
\tag{3}
$$

All skew functions vanish unless the lower shape is contained in the upper one. Extend the first upper index by the usual Schur straightening rule and define

$$
\widehat{\mathcal C}^{\,0}_{m,N}
=
\sum_{\nu,\mu}
p^{|\mu|}
s_{(m^N,\nu)/\mu}(X)s_{\nu/\mu}(Y),
\qquad
\mathcal R^{\,0}_{m,N}
=\widehat{\mathcal C}^{\,0}_{m,N}
-\mathcal C^{\,0}_{m,N}.
\tag{4}
$$

The last sum is exactly the escaped contribution \(\nu_1>m\), with its straightening signs. It is not set to zero.

Let

$$
\mathsf H_\delta
=\exp\left[
-\sum_{k\ge1}k\delta_k(x)
\partial_{X_k}\partial_{Y_k}
\right].
\tag{5}
$$

The full actual self weight is
\(F_x(U)=\exp[\sum_k a_k(x)|\operatorname{Tr}U^k|^2/k]\).
The heat identity from batch 42, which commutes with ordinary involution in both alphabets, gives

$$
\boxed{
\mathcal C_{m,N}(F_x)
=\widehat{\mathcal C}_{m,N}(x)-\mathcal R_{m,N}(x),
\quad
\widehat{\mathcal C}=\mathsf H_\delta\widehat{\mathcal C}^{\,0},
\quad
\mathcal R=\mathsf H_\delta\mathcal R^{\,0}.
}
\tag{6}
$$

This is an exact identity of physical Taylor series. Since \(\delta_k(x)=O(x^k)\), every fixed physical degree and external bidegree involves only finitely many differentiations. The periodic sums converge coefficientwise for \(|p|<1\); their skew degrees are fixed, while the thermal weights decay geometrically in \(|\mu|\).

## Rank-\(N\) pure extension

Let

$$
T_p(Z)=
\prod_{\substack{1\le i,j\le N\\i\ne j}}
\prod_{\ell\ge1}(1-p^\ell z_i/z_j),
\qquad
\phi_\infty(p)=(p;p)_\infty.
\tag{7}
$$

The unrestricted trace has the exact expression

$$
\begin{aligned}
\widehat{\mathcal C}^{\,0}_{m,N}(X,Y)
={}&
\phi_\infty(p)^{N-1}
\exp\sum_{k\ge1}\frac{X_kY_k}{k(1-p^k)}
\\
&\times
\int_{U(N)}\det(Z)^{-m}T_p(Z)
\exp\sum_{k\ge1}
\frac{X_kp_k(Z)-Y_kp_{-k}(Z)}
{k(1-p^k)}\,dZ.
\end{aligned}
\tag{8}
$$

Here the integration rank is \(N\), while \(m\) appears only in the determinant charge.

One direct derivation uses the Bernstein operator

$$
\mathsf B(z)=
\exp\sum_{k\ge1}\frac{p_k z^k}{k}
\exp\left[-\sum_{k\ge1}z^{-k}\partial_{p_k}\right].
\tag{9}
$$

The coefficient \([z_1^m\cdots z_N^m]\mathsf B(z_1)\cdots\mathsf B(z_N)\) sends \(s_\nu\) to \(s_{(m^N,\nu)}\), including the straightening sign. Thus (4) is the thermal Hall trace of the transposed Bernstein product against the two external vertex operators. Modewise normal ordering uses

$$
\operatorname{Tr}
\left(e^{A\mathfrak a^\dagger}p^{k\widehat n}
e^{B\mathfrak a}\right)
=
(1-p^k)^{-1}
\exp\left[\frac{AB}{1-p^k}\right].
\tag{10}
$$

The Bernstein products contribute the one-sided Vandermonde and
\(\exp[-\sum_k p^k p_k(Z)p_{-k}(Z)/(k(1-p^k))]\).
Symmetrizing the one-sided Vandermonde gives Haar measure on \(U(N)\). Separating the diagonal \(N\) terms leaves \(T_p\); the scalar thermal trace then supplies precisely \(\phi_\infty^{N-1}\). This gives (8), including its normalization.

At \(Y=0\), (8) reduces to the already established finite-\(N\) rectangle extraction
\(P_{(m^N)}(X;p,0)/\phi_m(p)\). At positive reverse degree, the unrestricted kernel generally differs from (3).

## Integration of the complete self bath

The elementary Gaussian identity

$$
e^{-\delta\partial_x\partial_y}
e^{cxy+Ax+By}
=
\frac1{1+c\delta}
\exp\left[
\frac{cxy+Ax+By-\delta AB}{1+c\delta}
\right]
\tag{11}
$$

holds as a formal series and wherever the corresponding analytic expressions converge. Applying it modewise to (8) gives

$$
\boxed{
\begin{aligned}
\widehat{\mathcal C}_{m,N}(X,Y;x)
={}&
\mathcal Z_\infty(a)
\exp\sum_{k\ge1}\frac{X_kY_k}{k g_k}
\\
&\times
\int_{U(N)}\det(Z)^{-m}
\exp\sum_{k\ge1}\frac1k
\left[
f_k|p_k(Z)|^2
+\frac{X_kp_k(Z)-Y_kp_{-k}(Z)}{g_k}
\right]\,dZ,
\end{aligned}
\quad
\mathcal Z_\infty(a)=\prod_{k\ge1}g_k^{-1}.
}
\tag{12}
$$

The product is initially taken in a neighborhood of \(x=0\). Equation (2) and geometric mode decay give its usual analytic continuation wherever its factors are nonzero.

For completeness, the self coefficient in the integrand follows from

$$
-\frac{p^k}{1-p^k}
+\frac{\delta_k}{(1-p^k)g_k}
=-\frac{a_k}{g_k}=f_k.
\tag{13}
$$

The scalar produced by (11) is
\(\prod_k(1-p^k)/g_k=\phi_\infty(p)\mathcal Z_\infty(a)\).
The diagonal part of \(T_p\) contributes \(\phi_\infty(p)^{-N}\), which cancels this factor and the prefactor in (8). No residual \(\phi_\infty\) normalization is omitted in (12).

The involution \(a\mapsto-a/(1-a)\) therefore appears after the bath is integrated. Equation (12) does not by itself establish a rank–charge duality for the actual sector: the defect in (6) remains.

## Complete signed pairing of the bulk

Use the complete forward and reverse source sequences

$$
\alpha_k=x^{-k}\delta_k,\qquad
\beta_k=x^k(\delta_k+\eta_k),\qquad
\eta_k=2-p^k-p^{-k},
\qquad
q_k=\alpha_k\beta_k=\delta_k(\delta_k+\eta_k).
\tag{14}
$$

Introduce

$$
\Delta_k=g_k^2-q_k,\qquad
\Theta(x)=\prod_{k\ge1}\Delta_k^{-1},
\qquad
b_k=1-\frac{g_k}{\Delta_k}
=-\frac{a_kg_k+q_k}{\Delta_k}.
\tag{15}
$$

Choose an auxiliary real \(\tau\) with
\(|x|/|p|<\tau<1\), and put

$$
c_{+,k}=\frac{\tau^k\alpha_k}{\Delta_k},
\qquad
c_{-,k}=\frac{\tau^{-k}\beta_k}{\Delta_k}.
\tag{16}
$$

If the modewise Gaussian pairing converges, for example when
\(|q_k/g_k^2|<1\) for every \(k\) with the geometric tail conditions above, the complete signed self-pairing of \(\widehat{\mathcal C}\) is

$$
\boxed{
\begin{aligned}
\widehat G_N^{(m)}(x)
={}&
p^{m^2}(x/\tau)^{mN}\Theta(x)
\int_{U(N)^2}\det(W/Z)^m
\\
&\quad\times
\exp\sum_{k\ge1}\frac1k
\left[
b_k\bigl(|p_k(Z)|^2+|p_k(W)|^2\bigr)
+c_{+,k}p_k(Z)p_{-k}(W)
+c_{-,k}p_{-k}(Z)p_k(W)
\right]\,dZ\,dW.
\end{aligned}
}
\tag{17}
$$

The source profiles in (16) are geometric at large \(k\). Omitting \(\tau\) from the torus formula would leave \(\alpha_k\to3\) and would not justify an absolutely convergent Fourier exponent on the torus.

To verify (17), for a single normalized mode pair the bilinear Hall pairing of two functions
\(e^{cxy+A_ix+B_iy}\), weighted by \(u\) in \(x\) and \(v\) in \(y\), is

$$
\frac1{1-uvc^2}
\exp\left[
\frac{uA_1A_2+vB_1B_2
+uvc(A_1B_1+A_2B_2)}
{1-uvc^2}
\right].
\tag{18}
$$

Substitute \(c=1/g_k\),
\(A_i=p_k(Z_i)/(\sqrt{k}g_k)\),
\(B_i=-p_{-k}(Z_i)/(\sqrt{k}g_k)\),
\(u=\tau^k\alpha_k\), and \(v=\tau^{-k}\beta_k\).
Invert the second unitary variable. The two scalar factors \(g_k^{-1}\) from (12) and the denominator in (18) combine to \(\Delta_k^{-1}\). The self coefficient becomes
\(-a_k/g_k-q_k/(g_k\Delta_k)=b_k\).
This proves (17). The degree difference of every kernel term is \(mN\), so the auxiliary scaling contributes exactly \((x/\tau)^{mN}\).

There is a genuine finite-rank amplitude estimate for this complete bulk. Let

$$
v_k^{\mathrm{dual}}
=\Re b_k+\frac12|c_{+,k}+\overline{c_{-,k}}|.
\tag{19}
$$

Taking the modulus only after the Gaussian pairing gives

$$
\boxed{
|\widehat G_N^{(m)}(x)|
\le
|p|^{m^2}(|x|/\tau)^{mN}
|\Theta(x)|\,Z_N(v^{\mathrm{dual}})^2.
}
\tag{20}
$$

In particular, if
\(L_{\mathrm{dual}}=\sum_k(v_k^{\mathrm{dual}})_+/k<\infty\), then

$$
|\widehat G_N^{(m)}(x)|
\le
|\Theta(x)|
\exp\left[
m^2\log|p|+mN\log(|x|/\tau)
+2L_{\mathrm{dual}}N^2
\right].
\tag{21}
$$

This amplitude cost is quadratic in the dual rank \(N\), independently of \(m\). It applies to the extended bulk in (6), not to the actual sector.

The actual signed sector satisfies the exact decomposition

$$
G_N^{(m)}
=p^{m^2}x^{mN}
\left[
\mathfrak B_{\alpha,\beta}(\widehat{\mathcal C},\widehat{\mathcal C})
-2\mathfrak B_{\alpha,\beta}(\widehat{\mathcal C},\mathcal R)
+\mathfrak B_{\alpha,\beta}(\mathcal R,\mathcal R)
\right],
\tag{22}
$$

where \(\mathfrak B_{\alpha,\beta}\) is the degree-matched bilinear Hall pairing used in the signed block contraction. Equations (20)–(21) control only the first term.

## A nonzero fully paired wall correction

At \(N=1\), the first escaped reverse block can be evaluated exactly. Write

$$
H_j(X)=h_j[X/(1-p)],\qquad g=1-p.
\tag{23}
$$

The pure bulk and actual reverse-degree-one kernels are

$$
\begin{aligned}
\widehat{\mathcal C}^{\,0}_{j=1}
&=\frac{p_1(X)H_m-H_{m+1}}{g}\,p_1(Y),\\
\mathcal C^{\,0}_{j=1}
&=\frac{p_1(X)H_m-(1-p^{m+1})H_{m+1}}{g}\,p_1(Y).
\end{aligned}
\tag{24}
$$

The second equality follows from the \(q\)-Whittaker Pieri rule
\(P_{(m)}P_{(1)}=P_{(m+1)}+(1-p^m)P_{(m,1)}\).
Therefore

$$
\mathcal R^{\,0}_{j=1}
=-\frac{p^{m+1}}gH_{m+1}p_1(Y),
\qquad
[x]\mathcal R_{j=0}(x)
=\frac{3p^{m+1}}gH_m.
\tag{25}
$$

The second formula includes the actual self heat, using
\(\delta_1(x)=3gx+O(x^2)\).

Define the complete phase-preserving coefficients

$$
B_j(p)=[z^j]
\exp\sum_{k\ge1}\frac{3z^k}{k(1-p^k)}.
\tag{26}
$$

The leading forward pairing is \(\Psi_{3(1-p^k)}\), while
\(\beta_1(x)=\eta_1x+O(x^2)\), with
\(\eta_1=-g^2/p\).
Using (24)–(25), including the quadratic \(\mathcal R\)-term, gives

$$
\boxed{
[x^{m+1}]
\left(\widehat G_1^{(m)}-G_1^{(m)}\right)
=
p^{m^2+m}
\left[
\frac{6B_m(p)}{1-p}
-(2-p^{m+1})B_{m+1}(p)
\right].
}
\tag{27}
$$

For example,
\(\langle H_m,\Psi_{3(1-p^k)}H_m\rangle=B_m\) and
\(\langle p_1H_m,\Psi_{3(1-p^k)}H_{m+1}\rangle=3B_m\);
these identities reduce the calculation to the two displayed terms.
At \(p=0\), the bracket in (27) has limit \(2m(m+2)\ne0\).
Thus this wall correction is not identically removed by the full physical heat and signed pairing. For \(m>1\), its first possible surplus is one, not \(m\). An escape-dependent physical onset \(m(N+k)\) cannot hold as a general formal identity.

The [escaped-block amplitude note](global-fredholm-escaped-block-amplitude-45.md) resums the corresponding first block for every escape count \(k\), with the full complex thermal parameter retained.

## Taylor-disk limitation

The denominator in (15) simplifies exactly to

$$
\Delta_k=
\frac{(1-p^k)^2}{p^k}
\left[
(1+p^k)\frac{1-x^{3k}/p^k}{(1-x^k)^3}-1
\right].
\tag{28}
$$

For \(k=1\), its zeros satisfy

$$
x^3+3px^2-3px-p^2=0.
\tag{29}
$$

The [companion Schur-complement analysis](global-fredholm-bulk-pole-45.md) isolates one simple zero of (29) in the disk of radius \(10^{-6}\) centered at \(-0.2474235+0.0573129i\), contained in \(|x|<0.254<2/7\). It also proves that the remaining scalar factors cannot cancel this zero, so \(\Theta\) has a simple pole there. The Gaussian Schur-complement coefficients are singular as well. A claim about a nonremovable singularity of the integrated bulk still requires a separate check.

Accordingly, a finite bound in (20) at the physical point or its neighborhood cannot be transferred to the entire \(24N^2\) Taylor jet by a surrounding circle without accounting for these singularities and the wall terms. The actual sector is analytic on its established larger disk. Any nonremovable bulk singularity must therefore cancel in the complete combination (22).

The new result is the exact phase-preserving rank-\(N\) bath contraction (12), its signed two-species contraction (17), and the explicit defect amplitude (27). Control of the complete escaped series remains the missing step toward a new middle-sector bound.
