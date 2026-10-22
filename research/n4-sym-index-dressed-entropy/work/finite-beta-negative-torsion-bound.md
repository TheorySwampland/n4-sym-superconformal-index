# Exponential suppression of the two cap torsions

Date: 2026-10-22. At the actual regulator, both remaining torsion residues in the exact midpoint binary-period formula are exponentially smaller than its nonzero strip residue. In particular, their signed sum cannot cancel that residue. The proof uses a new exact affine form of the complete physical pair on the negative real multiplicative row and uniform bounds for all of its modes. It also provides a fixed complex tube for the off-grid stability calculation. The [exact signed cap-weight pairing](finite-beta-cap-torsion-weight-pair.md) gives a complementary theta identity for these same residues. The physical transported-core boundary term remains separate. The new deduction awaits independent review.

The residue and incidence convention is that of [the exact binary-grid period](finite-beta-binary-grid-period-reduction.md). The nonzero leading residue is evaluated in [the strip Bethe-residue calculation](finite-beta-binary-core-strip-bethe-residue.md). The modular derivation below uses the same polynomial and coalescing-period identity as [the affine pair form](finite-beta-affine-pair-normal-form.md), with different regular parameter branches.

## Parameter and cap-row identity

Keep

$$
\begin{gathered}
\beta=\frac{\pi}{\sqrt{15}},\quad
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\quad
L=2\pi i\tau,\quad p=e^L,\\
\delta_N=\frac{\beta}{N^2},\quad K=N-1,\quad
\rho=e^{L/K},\\
\Delta_1=\frac15+\frac{i\delta_N}{2\pi},\qquad
\Delta_2=\Delta_3=\frac3{10}
+\frac{i(\beta-\delta_N/2)}{2\pi}.
\end{gathered}
\tag{1}
$$

Thus \(\sum_I\Delta_I=1+2\tau\), and the complete pair is

$$
W_N(z)=
\frac{\prod_{I=1}^3\Gamma_e(e^{2\pi i\Delta_I}z;p,p)
\Gamma_e(e^{2\pi i\Delta_I}/z;p,p)}
{\Gamma_e(z;p,p)\Gamma_e(z^{-1};p,p)}.
\tag{2}
$$

On the row \(z=-p^x\), the chiral branches can be chosen as
\(\widehat\Delta_I=\Delta_I+1/2\), and the vector branch as
\(\Delta_{v}=1/2\). This gives the same multiplicative arguments in (2). Define

$$
\begin{gathered}
Q=e^{-2\pi i/\tau},\qquad \chi=e^{-\pi i/\tau},\qquad \chi^2=Q,\\
\alpha_I=e^{-2\pi i(\Delta_I+1/2)/\tau},\qquad
\eta_I=e^{-2\pi i(1/2-\Delta_I)/\tau}=Q/\alpha_I.
\end{gathered}
\tag{3}
$$

The exponentials fix all branches. The vector has the identical two dual parameters \(\chi,\chi\). Put

$$
\begin{aligned}
\widehat C_m&=
\frac{\sum_I\alpha_I^m-\sum_I\eta_I^m}{m(1-Q^m)},\\
\widehat V_m&=
\frac{\sum_I\alpha_I^m+\sum_I\eta_I^m-2\chi^m}{m(1-Q^m)}
+\frac{1}{2\pi i}\frac{\partial\widehat C_m}{\partial m},\\
\widehat h(w)&=\sum_{m\ge1}\widehat C_m(w^m-w^{-m}),\qquad
\widehat v(w)=\sum_{m\ge1}\widehat V_m(w^m+w^{-m}).
\end{aligned}
\tag{4}
$$

The derivative uses the exponentials in (3), not independently selected logarithms. Let

$$
\mathcal Q_\tau(X)=
\frac{X^3}{3\tau^2}
-\frac{(2\tau-1)X^2}{2\tau^2}
+\frac{(5\tau^2+1-6\tau)X}{6\tau^2}
-\frac{(2\tau-1)(\tau^2-2\tau)}{12\tau^2},
\tag{5}
$$
$$
\widehat c_N=
\exp\left[-2\pi i\left\{
\sum_I\mathcal Q_\tau(\Delta_I-1/2)
-\mathcal Q_\tau(-1/2)\right\}\right].
\tag{6}
$$

The exact affine form on a fixed neighborhood of the real \(x\)-axis is

$$
\boxed{
W_N(-p^x)=\widehat c_N
\exp[-2\pi ix^2+x\widehat h(e^{2\pi ix})
+\widehat v(e^{2\pi ix})].}
\tag{7}
$$

To derive (7), apply the coalescing modular gamma calculation to the three shifted chiral branches and subtract the regular vector branch \(1/2\). The latter has zero affine coefficient because its two dual parameters agree, and contributes exactly the subtraction \(2\chi^m\) in (4). The polynomial part has no linear term in \(x\). Its quadratic coefficient follows from

$$
\tau^2\left[
\sum_I\mathcal Q_\tau''(\Delta_I-1/2)
-\mathcal Q_\tau''(-1/2)\right]=2.
\tag{8}
$$

The constant polynomial part is (6). All parameters in (3) have modulus strictly below one, so the grouped modular series is normally convergent on a fixed smaller strip, uniformly for the actual sequence \(\delta_N\to0\). There is no sine factor in (7): the vector pair on this row has no zero.

The exact transport multiplier obtained from (7) is

$$
\boxed{R_N(-p^x)=e^{-4\pi ix}
e^{\widehat h(e^{2\pi ix})}.}
\tag{9}
$$

At \(\delta=0\), direct substitution into (6) gives

$$
\boxed{\log\widehat c_0
=-\frac{147}{16}\beta-\frac{259}{240}\pi i.}
\tag{10}
$$

Here the logarithm means the polynomial in (6). Its difference from the corresponding finite-\(N\) value is \(O(\delta_N)\). In contrast, the strip scalar \(c_N=e^{2S_{\delta_N}-i\pi/6}\) satisfies \(\log|c_0|=3\beta\). The scalar gap between the two regular rows is therefore \(195\beta/16\).

## Uniform complete-source bound

Let \(\epsilon=e^{-\pi\sqrt{15}/2}<0.003\). At the root,

$$
|Q|=\epsilon^5,\qquad
|\alpha_1|=\epsilon^{7/2},\quad
|\alpha_2|=|\alpha_3|=\epsilon^{9/2},\qquad
|\eta_1|=\epsilon^{3/2},\quad
|\eta_2|=|\eta_3|=\epsilon^{1/2}.
\tag{11}
$$

Thus, for all sufficiently large \(N\), uniformly at the actual regulator,

$$
|Q|<10^{-12},\quad |\chi|<10^{-6},\quad
|\alpha_I|<10^{-8},\quad
|\eta_1|<\frac1{8000},\quad
|\eta_2|,|\eta_3|<\frac1{20}.
\tag{12}
$$

The derivative in (4) can be bounded without differentiating an estimate. Its first-order coefficients obey

$$
\left|1-\frac{\Delta_I+1/2}{\tau}\right|<6,
\qquad
\left|1+\frac{1/2-\Delta_I}{\tau}\right|<2,
\qquad |\tau|^{-1}<7.
\tag{13}
$$

For example, the squares of the first two coefficient moduli at the root are \(197/8,17/8\) for \(I=1\), and \(243/8,3/8\) for \(I=2,3\). All inequalities are strict and persist along the regulator sequence.

For explicit elementary majorants write

$$
U=-3\log(1-10^{-8}),\qquad
V=-\log(1-1/8000)-2\log(1-1/20),\qquad
Z=-\log(1-10^{-6}),\qquad q_*=10^{-12}.
\tag{14}
$$

On the real \(x\)-axis, summing the geometric logarithmic series gives

$$
|\widehat h(e^{2\pi ix})|
\le\frac{2(U+V)}{1-q_*}<\frac14,
\tag{15}
$$
$$
\begin{aligned}
|\widehat v(e^{2\pi ix})|
&\le
\frac{2[6U+2V+2Z+(U+V)/(2\pi)]}{1-q_*}
+\frac{14q_*(U+V)}{(1-q_*)^2}\\
&<\frac34.
\end{aligned}
\tag{16}
$$

The displayed bounds include all source modes. The \(1/m^2\) term from the derivative was bounded by \(1/m\), and the derivative of the geometric denominator gives the last term in (16).

For \(|x|\le1\), equations (7), (9), (15), and (16) imply

$$
|W_N(-p^x)|\le |\widehat c_N|e,
\qquad
|1+R_N(-p^x)|\le1+e^{1/4}<e.
\tag{17}
$$

These are bounds on the actual binary factor, without replacing its signed sum by an estimate for \(2^K\) separate lift patterns.

## Both negative torsion residues

Keep the exact finite-grid notation

$$
\begin{aligned}
H_N(z)&=\prod_{j=0}^{K-1}
W_N(z\rho^{-j-1/2})[1+R_N(z\rho^{-j-1/2})],\\
T_{K,N}(z)&=\sum_{\ell=0}^{K-1}H_N(\rho^\ell z),\qquad
A_{K,N}(z)=\prod_{\ell=0}^{K-1}R_N(z\rho^{\ell+1/2}),\\
\mathfrak r_\zeta&=T_{K,N}(\zeta)/\dot A_{K,N}(\zeta),
\qquad \dot A=z\partial_zA.
\end{aligned}
\tag{18}
$$

At \(z=-1\), every pair in the \(\ell\)-th orbit term has argument \(-p^x\), where

$$
x=\frac{\ell-j-1/2}{K}\in[-1,1].
$$

At \(z=-\sqrt\rho\), the corresponding value is \(x=(\ell-j)/K\), in the same interval. Thus (17) gives

$$
|T_{K,N}(-1)|+|T_{K,N}(-\sqrt\rho)|
\le 2K(|\widehat c_N|e^2)^K.
\tag{19}
$$

There is no exponentially small denominator at either torsion. Indeed, multiply (9) over the same \(K\) shifts. In a local additive coordinate \(z=-p^x\), the resulting leading phase is \(e^{-4\pi iKx}\), while the midpoint Fourier average retains only the modes \(m=nK\). Equation (12) gives

$$
\left.\partial_x A_{K,N}(-p^x)\right|_{x=0,\,1/(2K)}
=-4\pi iK[1+O(20^{-K})].
\tag{20}
$$

To see the derivative error directly, the derivative of the averaged \(\widehat h\) is bounded by \(CK^2\sum_{n\ge1}n|\widehat C_{nK}|=O(K20^{-K})\). At the two displayed points the exact multiplier equals one. Since \(d\log z=L\,dx\), (20) yields \(|\dot A|\ge cK\) uniformly. Consequently

$$
|\mathfrak r_{-1}|+|\mathfrak r_{-\sqrt\rho}|
\le C(|\widehat c_N|e^2)^K.
\tag{21}
$$

The known strip residue is

$$
\mathfrak r_1=
\frac{4L}{\pi i}\mathcal A_N^K
\sqrt{\frac{2\pi}{-KD_N}}[1+O(K^{-1})],
\qquad
\mathcal A_N=c_Ne^{g_{0,N}+P_N(1/2)+i\pi/12}.
\tag{22}
$$

The strip bounds give \(|g_{0,N}|\le-\log(0.8)\) and \(|P_N\(1/2\)|<0.006\). Equations (10) and (22) therefore imply

$$
\log\frac{|\widehat c_N|e^2}{|\mathcal A_N|}
\le-\frac{195}{16}\beta+2-\log(0.8)+0.006+O(\delta_N)
<-7.6
\tag{23}
$$

for all sufficiently large \(N\). Combining (21)--(23) proves

$$
\boxed{
|\mathfrak r_{-1}|+|\mathfrak r_{-\sqrt\rho}|
\le C\sqrt K\,e^{-7.6K}|\mathfrak r_1|
\le C e^{-7K}|\mathfrak r_1|.}
\tag{24}
$$

In particular, the signed torsion bulk has the full leading coefficient

$$
\boxed{
-\mathfrak r_1-\mathfrak r_{-1}-\mathfrak r_{-\sqrt\rho}
=-\frac{4L}{\pi i}\mathcal A_N^K
\sqrt{\frac{2\pi}{-KD_N}}[1+O(K^{-1})].}
\tag{25}
$$

This conclusion uses the actual signed \(\mathfrak r_1\); an absolute estimate of its orbit sum is not substituted for its nonzero discrete saddle.

## A fixed tube for stability

The same estimates persist on a complex tube independent of \(K\). For example, take

$$
|\operatorname{Re}x|\le1.01,
\qquad |\operatorname{Im}x|\le10^{-3}.
\tag{26}
$$

In (14)--(16), replace every geometric base by that base times \(e^{2\pi/1000}\). The strict bounds \(|\widehat h|<1/4\), \(|\widehat v|<3/4\) still hold. The Gaussian in (7) has modulus at most \(e^{4\pi(1.01)/1000}\), so \(|W_N(-p^x)|\le|\widehat c_N|e^{1.1}\). Equation (9) gives \(|R_N(-p^x)|<e^{0.3}\), and hence \(|1+R_N(-p^x)|<e^{0.9}\). Therefore

$$
|W_N(-p^x)[1+R_N(-p^x)]|
\le|\widehat c_N|e^2
\tag{27}
$$

throughout (26). Each fixed analytic derivative is bounded on a smaller tube by Cauchy estimates. The regular factors \(W_N(-p^x)\) and \(R_N(-p^x)\) are nonzero there; the binary bracket is allowed to vanish.

For perturbed folded coordinates, the binary bracket becomes

$$
1+e^{-a_j}R_N(-p^x),\qquad
a_j=\log A_j^{\mathrm{core}}=O(K\eta_N).
\tag{28}
$$

If \(\eta_N=O(N^{-5})\), the same argument bounds its product with \(W_N\) by \(|\widehat c_N|e^{2.1}\) for large \(N\). This still leaves a fixed exponential gap larger than seven before harmless polynomial factors. Equations (26)--(28) provide the complete-source input for the separate continuation and residue-denominator control of the off-grid negative roots; they do not themselves replace that root-continuation argument.

## Scope of the signed conclusion

The exact naive period also contains \(-2\mathfrak r_s\). Equation (25) neither bounds nor discards that scalar term. In the physical contour, scalar fusion and contacted-core boundary terms must be combined with it using their exact orientations. In particular, a radial transport primitive can survive even when the explicit scalar residues cancel. Thus the completed torsion sum is now nonzero and controlled, while a physical full-angle lower bound still requires the remaining scalar and boundary combination.
