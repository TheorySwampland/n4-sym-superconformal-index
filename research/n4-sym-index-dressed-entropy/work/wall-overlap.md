# Physical mass near a compact wall

Date: 2026-10-17. The actual compact upper bound extends to the physical negative-real mass path whenever the displacement stays below any fixed fraction of the compact electric half-width. Translating the magnetic contour exposes an exact contact-plus-Gaussian factor. For a rank-\(m=N-h\) minor, its excess over the rank-one factor is exactly \(2\pi K(h-1)a^2/\sqrt3\). This has the same leading coefficient as the electric endpoint loss. Weighted common-mass transport preserves that factor with an exponentially small finite-\(\tau\) error.

This note concerns the actual compact single-wall core and the mass path below. It does not treat a physical displacement beyond the compact electric half-width, and it does not by itself identify an annular remainder between compact charts of different widths. The fixed-FI insertion estimates of [wall-affine.md](wall-affine.md) and the exact compact decomposition of [wall-boundary.md](wall-boundary.md) are the starting inputs.

## Physical parameter

Fix
\[
\theta=\frac\pi6,\qquad \sigma=e^{-i\theta},\qquad
n=N-1,\qquad K=N-\frac32.
\tag{1}
\]
Write the compact electric radius and real half-width as
\[
R>0,\qquad A=R\cos\theta=\frac{\sqrt3}2R,\qquad
B=R\sin\theta=\frac R2.
\tag{2}
\]
The physical common mass is
\[
\mu(a)=-a+i\left(\frac23+\frac a{\sqrt3}\right)
=\frac{2i}{3}-y_0,\qquad
y_0=a-\frac{ia}{\sqrt3}=\frac a{\cos\theta}\sigma,
\qquad a\ge0.
\tag{3}
\]
For any fixed \(0<\eta<1\), the intended range is
\[
0\le a\le(1-\eta)A.
\tag{4}
\]
In the original variables,
\[
\tau=b(-1/\sqrt3+i),\quad
R=\frac{\delta_{\rm cmp}}{|\tau|},\quad
A=\frac{3\delta_{\rm cmp}}{4b},\quad
a=\frac{3r}{4b},\quad
r=s-c.
\tag{5}
\]
Thus (4) means \(0\le r\le(1-\eta)\delta_{\rm cmp}\). It is a statement on a growing scaled mass range as \(b\downarrow0\), rather than continuation within a fixed mass compact.

## Electric rectangle and tail

The finite-frequency and large-frequency decomposition of wall-boundary.md uses \(x=\sigma t\) and \(L=\sigma^{-1}\ell\). The identity
\[
\Gamma_h(\sigma t+\mu(a))
=\Gamma_h\left(\frac{2i}{3}
+\sigma\left[t-\frac a{\cos\theta}\right]\right)
\tag{6}
\]
shows that the physical mass shifts the real \(t\)-coordinate only. The poles are
\[
t=\frac a{\cos\theta}
+\left(k+\frac23\right)\sin\theta
-i\left(k+\frac23\right)\cos\theta,\qquad k\ge0.
\tag{7}
\]
Every fixed horizontal strip
\(|\operatorname{Im}t|\le\eta_0<(2/3)\cos\theta\)
therefore has a pole gap independent of \(a\). The finite rectangle deformation remains valid throughout (4).

For \(z=X+iY\), the exact hyperbolic product and reflection formulas imply, when \(X\ne0\),
\[
\left|\log|\Gamma_h(z)|-\pi|X|(Y-1)\right|
\le
\left(|z-i|+\frac1{2\pi}\right)
\frac{e^{-2\pi|X|}}{1-e^{-2\pi|X|}}.
\tag{8}
\]
For \(X>0\), insert the convergent logarithm and dilogarithm series in [wall-duality.md, equations (4)–(6)](wall-duality.md); reflection gives \(X<0\). On the fixed translated strip in (6), the apparent problem at \(X=0\) lies in a fixed compact pole-free set. Consequently
\[
\log|\Gamma_h(\sigma(u+iv)+\mu(a))|
\le C_{\eta_0}(1+u^2+a^2),
\qquad |v|\le\eta_0.
\tag{9}
\]
The \(a^2\) term cannot be discarded: at \(u=v=0\),
\[
\log|\Gamma_h(\mu(a))|
=\frac{\pi a^2}{\sqrt3}-\frac{\pi a}{3}
+O((1+a)e^{-2\pi a}).
\tag{10}
\]
Since there are only \(3n\) light one-body gamma factors, their extra absolute cost is \(O(na^2)\), not \(O(n^2a^2)\).

On the electric tails \(x_\varepsilon=\varepsilon[A-i(B+t)]\), \(t\ge0\), equation (8) gives
\[
\begin{aligned}
\log|\Gamma_h(x_\varepsilon+\mu(a))|
={}&\pi(A-\varepsilon a)
\left(\frac a{\sqrt3}-\frac13-\varepsilon(B+t)\right)\\
&+O\left((1+R+a+t)e^{-2\pi(A-a)}\right).
\end{aligned}
\tag{11}
\]
Thus the right-tail pole gap is at least \(A-a\ge\eta A\). The Gaussian is exactly
\[
\log|e^{-\pi iKx_\varepsilon^2}|
=-\frac{2\pi K}{\sqrt3}A^2-2\pi KAt.
\tag{12}
\]
The gamma correction to its endpoint exponent is \(O(R^2+a^2+1)\) per external coordinate, and the correction to its tail slope is \(O(R)\). These losses do not carry a factor \(N\).

The finite-rectangle proof of [wall-boundary.md, equation (18)](wall-boundary.md) now has the additional prefactor \(e^{Cna^2}\). In particular its high-FI part is at most
\[
\exp\left[Cn^2+Cna^2-c_qn^2R+Cn^2\epsilon_{\rm eff}\right]
+\exp\left[Cn^2+Cna^2-c_\kappa n^2R^2
+Cn^2\epsilon_{\rm eff}\right].
\tag{13}
\]
It is negligible uniformly over (4) once \(R\) is large and
\[
N\ge C_{\eta,q}(1+R).
\tag{14}
\]
More precisely \(N\ge C(1+a^2/R)\) suffices for the first term. This is a sufficiently-large-rank statement at each fixed \(b\); no rank threshold independent of \(b\) is asserted.

The dense low-FI product terms have the analogous estimate
\[
\exp\left[Cn^2+Cna^2-cn r_{\rm out}R^2
+Cn^2\epsilon_{\rm eff}\right].
\tag{15}
\]
For \(r_{\rm out}\ge\kappa n\), the negative term absorbs the mass cost at a rank threshold independent of \(R\). The FI modulus remains one on every central electric segment and at every tail endpoint. Its tail slope is absorbed by taking \(|\ell|\le qNR\), with \(q\) sufficiently small.

## Translated magnetic contour

Consider a fixed-level minor with
\[
m=N-h,\qquad 1\le h\le\kappa N.
\]
Use the translated upward segment
\[
y=y_0+e^{i\theta}t,\qquad
\frac{-A-a}{\cos\theta}\le t\le
\frac{A-a}{\cos\theta},
\tag{16}
\]
and attach outward vertical tails at its endpoints
\[
y_\pm=\pm A+\frac{i(\pm A-2a)}{\sqrt3}.
\tag{17}
\]
The real parts of the entire contour lie in \([-A,A]\). The pole ladder is
\[
y=y_0+i(k+1/3),\qquad k\ge0.
\tag{18}
\]
On the central segment,
\[
i-\mu(a)-y=\frac i3-e^{i\theta}t,
\tag{19}
\]
so the pole geometry is identical to that at \(a=0\). The vertical tails remain horizontally separated from the ladder by \(A-a\) and \(A+a\), respectively. Varying \(a\) continuously while translating the central segment gives the physical continuation. The vertical endpoints can be clipped during this homotopy, with the Gaussian caps vanishing. This follows the poles instead of crossing and discarding them.

The elementary identities
\[
y_0e^{i\theta}=\frac{2a}{\sqrt3}\in\mathbb R,
\qquad Ly_0=\frac{2a\ell}{\sqrt3}\in\mathbb R
\tag{20}
\]
are the reason the leading mass cost can be retained exactly. On the central segment the \(y_0t\) Gaussian cross term and the FI translation term contribute only phases.

Let \(\mathcal P_{m,h}\) be the exact fixed-FI contact in [wall-minor.md, equation (5)](wall-minor.md). Relative to \(\mu(0)=2i/3\), its modulus changes by
\[
\log\left|
\frac{\mathcal P_{m,h}(L;\mu(a))}
{\mathcal P_{m,h}(L;\mu(0))}
\right|
=\pi(N-3h-3/2)a-\sqrt3\pi K a^2.
\tag{21}
\]
The term linear in \(L\) changes only by a phase. Translating the \(h\) magnetic variables contributes
\[
3\pi h a+\frac{2\pi K}{\sqrt3}h a^2
\tag{22}
\]
to the real scalar exponent. Thus their exact sum is
\[
\boxed{
S_h(a)=\pi K a+\frac{\pi K}{\sqrt3}(2h-3)a^2
=\Psi_N(a)+\frac{2\pi K}{\sqrt3}(h-1)a^2,
}
\tag{23}
\]
\[
\Psi_N(a)=\pi K\left(a-\frac{a^2}{\sqrt3}\right).
\tag{24}
\]
The notation \(\Psi_N\) distinguishes this explicit contour upper exponent from the optimized rank-one residue rate \(\Phi\) in wall-scalar.md. Equations (21)–(23) are exact algebraic identities; a symbolic expansion also verifies them.

After extracting \(e^{S_h(a)}\), the central absolute density is the same as at \(a=0\). The Vandermonde depends only on translated differences. With \(P=N-3\), its gamma-reduced one-body envelope is
\[
\exp\left[-\pi\sin(2\theta)P t^2
-\pi\sin(2\theta)\ell t+C|t|\right].
\tag{25}
\]
The contact retains \(e^{-\pi\sin(2\theta)\ell^2/4+C|\ell|}\). Completing this one-dimensional square and then taking \(h/N\) small leaves a fixed negative multiple of \(\ell^2\).

On a vertical tail, the mixed translation term is no longer a phase. It must be retained together with the Gaussian. The gamma-reduced tail coefficient is proportional to
\[
P(\pm A-a)+Ka=\pm PA+\frac32a.
\tag{26}
\]
Thus its outward slope still has size \(NA\), uniformly in (4), rather than size \(N(A-a)\). A small \(q\) absorbs the FI tail slope. Formula (26), the fixed mass gamma recurrence, and the endpoint value of (25) bound each vertical tail by the corresponding endpoint envelope times an integrable \(e^{-cNA s}\).

Consequently, for a bounded holomorphic magnetic test \(F\),
\[
\boxed{
|\mathcal P_{m,h}(L;\mu(a))\,\mathfrak M_{m,h}(L;\mu(a);F)|
\le
\frac{C^h e^{Ch^2}}{h!N^{h/2}}\,
e^{S_h(a)-c_\kappa\ell^2}\|F\|_\infty.
}
\tag{27}
\]
Here \(\mathfrak M_{m,h}\) denotes the magnetic integral with its \(1/h!\) normalization and with the integrand of wall-minor.md (2). For \(h=1\), the prefactor is \(CN^{-1/2}\), with no \(A\)-dependent exponential cost. The bound is uniform for \(A-a\ge1\), sufficiently small \(q\), and sufficiently large rank. A stronger sufficient margin,
\[
A-a-\frac{\cos\theta}{2(N-3)}qNR\ge1,
\tag{28}
\]
is useful when the square's center is required to remain inside the translated central segment. For each fixed \(\eta\), choose \(q\) small relative to \(\eta\) and then \(R\) large; (4) implies (28).

## Sparse leading comparison

For \(r_{\rm out}=h-1\) exterior electric coordinates, equations (12) and (23) exhibit the exact leading combination
\[
\boxed{
\Psi_N(a)-\frac{2\pi K}{\sqrt3}
r_{\rm out}(A^2-a^2).
}
\tag{29}
\]
In particular, the available leading loss is proportional to \(A^2-a^2\), not \(A^2-Ca^2\) with an unspecified constant. Under (4),
\[
A^2-a^2\ge(2\eta-\eta^2)A^2.
\tag{30}
\]
The external gamma terms cost \(O(r_{\rm out}(A^2+a^2))\); the cofactor Schur terms cost \(O(N(r_{\rm out}+1)(1+A))\). These are lower order than the loss in (29), for fixed \(\eta\), sufficiently large \(R\), and sufficiently large \(N\).

The uniform transport argument below retains the factor \(e^{S_h(a)}\) under the full semilinear insertion. Equations (13), (15), and the exact product expansion of wall-boundary.md can then be assembled without asserting a relative approximation to an untruncated completed trace integral.

## External scalar

The rank-one leading factor in (24) is compatible with the physical external suppression. Let
\[
d=\frac13+r,\qquad a=\frac{3r}{4b},\qquad
C_b=\frac{3\sqrt3\pi}{8b^2}.
\]
The external Gaussian has real exponent \(-C_bnd^2\). The exact light scalar in [wall-scalar.md, equation (5)](wall-scalar.md) has real part
\[
-\pi n a+\sqrt3\pi n a^2,
\]
and the external hyperbolic vector scalar contributes \(3\pi nd/(2b)\). Direct substitution gives
\[
\boxed{
\begin{aligned}
&-C_bnd^2+\operatorname{Re}S_{\rm light}
+\Psi_N(a)+\frac{3\pi nd}{2b}\\
&\qquad=
-C_b\left[n\left(\frac19+\frac{2r}{3}\right)-\frac{r^2}{4}\right]
+\frac{3\pi}{2b}\left[n\left(\frac13+r\right)-\frac r4\right].
\end{aligned}
}
\tag{31}
\]
This identity retains every mass term in the proposed upper exponent. For \(0\le r\le\delta_{\rm cmp}\), its leading negative term is at least \(C_bn/9\), up to the displayed rank-independent correction. The positive finite-temperature term is \(O(N/b)\). The external vector polynomial also fits the analytic insertion class: on the whole strip its expansion parameter is at most
\[
\left|e^{-2\pi i d/\tau}\right|e^{2\pi A}
=\exp\left[-\frac{3\pi}{2b}(d-\delta_{\rm cmp})\right],
\]
which is exponentially small if the compact width is fixed sufficiently below \(1/3\).

The near and far charts still have different geometric domains. At one fixed compact width, the far chamber requires \(a>A\), whereas (4) stays below \(A\). An adaptive smaller far cutoff can move that threshold, but the annular remainder between the two compact regions must be estimated separately. Equation (31) alone does not provide that chain decomposition.

## Uniform weighted transport

Use the uncentered fixed-FI source and characteristic construction in [wall-affine.md, equations (41)–(47)](wall-affine.md). The mass neighborhood now consists of fixed-radius disks about the path (3), for \(0\le a\le(1-\eta)A\). The pole gaps of (16)–(19) allow that radius to be chosen independently of \(a,A,N\). The magnetic coordinate \(y\) remains on the fixed contour associated with the final physical mass; the common mass \(\mu_0\) moves by the small characteristic displacement.

Choose nested Laurent annuli whose logarithmic widths are \(O(1+A)\), and a virtual moment ball
\[
|p_k|\le ChD^{|k|},\qquad \log D=O(1+A).
\tag{32}
\]
The complete roots, the \(h\) magnetic letters, and the flavor letter \(a_\mu=e^{-2\pi\mu}\) fit in these annuli. Indeed \(|a_\mu|=e^{2\pi a}\le e^{2\pi(1-\eta)A}\), while the root equation
\(z^{N-3}(z-a_\mu)^3=(-1)^{N+1}e^{-\pi(L+3\mu)}\)
has logarithmic constant size \(O(NqR+a)\). The same circle comparison as in wall-affine.md therefore places its roots inside a fixed-factor enlargement of the required annulus. Low root moments retain the three-flavor formulas, and a further fixed multiplicative enlargement absorbs the \(N\) high-mode prefactor. No root-separation estimate is used.

Take the source norm with these explicit Fourier weights, finitely many Fourier derivatives, and a fixed complex mass enlargement. Uniformity of the divided difference does not require a constant of size \(e^{CA}\). For a positive monomial \(z^k\),
\[
\frac{z^k-z_c^k}{z-z_c}
=\sum_{j=0}^{k-1}z^{k-1-j}z_c^j,
\]
so multiplying by \(z-a_\mu\) is controlled by \(k\) times the same outer-radius weight. For negative monomials, the potentially large flavor factor occurs only through
\[
\frac{a_\mu}{z_c}=(1-3/N)^{-1};
\]
the remaining powers are controlled by the inner-radius weight. Consequently the coefficientwise divided-difference, contraction, and moment-velocity estimates have constants independent of \(a,A\). A fixed-radius mass disk enlarges the Fourier weights by a fixed factor to the power \(|k|\), already included in the nested annuli.

Let \(\epsilon\) be this weighted source norm before its explicit polynomial mass factors are absorbed. The same resolvent as in wall-affine.md gives
\[
|\mu_0-\mu(a)|\le C\frac{h\epsilon}{N},\qquad
|u|+\|d\|\le C\frac{h\epsilon}{N},\qquad
|G_s^L|\le Ch\epsilon\,[N+1+a+|\ell|].
\tag{33}
\]
The only additional displayed mass factor in the Ward scalar is
\((\mu-i)\mathcal E_m[dH]\). The exact pole cancellation in \(dH\) and the coefficient estimates just given bound it by \(C(1+a)h\epsilon\). The term involving the fixed FI variable is still \(C|\ell|h\epsilon\). Constant kernels are retained, as required by the untraced evolution.

There is also a uniform comparison of the initial magnetic density at \(\mu_0\) and the density at the final physical mass. The contact logarithmic derivative is
\(O(N(1+a)+|\ell|)\). On the contour (16)–(17), the gamma logarithmic derivative is bounded by \(C(1+|y-y_0|)\), since its argument differs from the fixed-mass expression (19) only by \(\mu_0-\mu(a)\). Thus the density ratio, including the common mass Jacobian, is bounded by
\[
\exp\left\{
C\frac{h\epsilon}{N}
\left[N(1+a)+|\ell|+h+\sum_\alpha|y_\alpha-y_0|\right]
\right\}.
\tag{34}
\]
The last term uses only a small fraction of the Gaussian and vertical-tail margins already retained in (27). It does not alter the leading scalar \(S_h(a)\).

Define \(\epsilon_{\rm eff}\) to include \((1+A)\epsilon\), the corresponding weighted periodic exponent norm, and the polynomial cutoff factors in the externalized test. Applying the characteristic formula and (27), then absorbing its linear \(|\ell|\) terms into the FI Gaussian, gives
\[
\boxed{
|\mathcal Z_{m,N}^L[e^{R_b}F]|
\le
\frac{C^h}{h!N^{h/2}}
e^{S_h(a)+Ch^2+CNh\epsilon_{\rm eff}}
e^{-c_\kappa\ell^2}\|F\|_{\rm ps}.
}
\tag{35}
\]
The central and tail estimates prove this for the actual pole-safe product completion. The electric Ward caps vanish by the same strict low-FI slope margin used in (11)–(12). The fixed-rank Taylor recursion and continuation in source strength therefore identify the characteristic formula with that electric integral; this step does not use continuation in the large physical parameter \(a\) as a substitute for a bound.

For a sparse exterior term, transport the stable Schur insertions and the determinant power exactly as in wall-affine.md (57)–(59). Their annular coefficient cost is \(e^{CNh(1+A)}\), with no quadratic \(NA^2\) loss. The external linear coordinates occur only in a periodic test with an additional slope \(Ch\epsilon_{\rm eff}\sum t_e\), absorbed by the electric tail damping. Combining (11)–(12), (29), and (35) yields
\[
\boxed{
\begin{aligned}
|\mathcal E_{r_{\rm out}}^{\rm low}|
\le \exp\bigg[
&\Psi_N(a)-\frac{2\pi K}{\sqrt3}r_{\rm out}(A^2-a^2)\\
&+C_\eta N(r_{\rm out}+1)(1+A)
+C_\eta r_{\rm out}(1+A^2+a^2)\\
&+C_\eta N(r_{\rm out}+1)\epsilon_{\rm eff}
\bigg],
\end{aligned}
}
\tag{36}
\]
for \(1\le r_{\rm out}\le\kappa n\), after the vertical tails and finite FI window are integrated with their exact Weyl normalizations. Polynomial measure factors are included in the linear-cutoff loss. The explicit quadratic coefficient in the first line is unchanged.

## Actual compact upper bound

Fix \(0<\eta<1\). Choose the compact original width sufficiently small to leave the enlarged electric and magnetic Fourier margins, then choose \(q>0\) sufficiently small relative to \(\eta\), a sufficiently small fixed stopping fraction \(\kappa\), and a sufficiently large \(R_0(\eta)\). For
\[
R\ge R_0(\eta),\qquad
0\le a\le(1-\eta)A,\qquad
N\ge C_{\eta,q}(1+R),
\]
and sufficiently small \(\epsilon_{\rm eff}\), the actual compact trace core satisfies
\[
\boxed{
|\mathcal J_R(a)|
\le C_\eta
\exp\left[\Psi_N(a)+C_\eta N\epsilon_{\rm eff}\right].
}
\tag{37}
\]
Here \(\mathcal J_R(a)\) has the same \(1/n!\) and induced trace-measure normalization as wall-boundary.md (6), with the exact semilinear and periodic modular insertion retained. It may also include the external hyperbolic vector polynomial described after (31). No assertion that \(\mathcal J_R(a)\) is nonzero is needed.

To prove (37), split the actual FI representation as in wall-boundary.md. Equations (13)–(14) make the high-FI term negligible even after division by \(e^{\Psi_N(a)}\), since \(|\Psi_N(a)|\le CN(1+a^2)\). On the low-FI window, use the exact product inclusion-exclusion. Equation (15) controls all terms with at least \(\kappa n\) exterior coordinates. For the remaining nonzero terms, (30) and (36) give, after increasing \(R_0(\eta)\) and the rank threshold,
\[
\sum_{1\le r_{\rm out}<\kappa n}
|\mathcal E_{r_{\rm out}}^{\rm low}|
\le
C_\eta e^{\Psi_N(a)-c_\eta NR^2}.
\tag{38}
\]
The \(O(r_{\rm out}A^2)\) gamma correction is absorbed by sufficiently large \(N\), and the \(O(N(r_{\rm out}+1)A)\) Schur cost by sufficiently large \(R\). The \(r_{\rm out}=0\) specialization of (35), integrated against its FI Gaussian, has \(h=1\) and \(S_1=\Psi_N\). Its \(N^{-1/2}\) normalization cancels the induced factor \(\sqrt n\). This is the main term in (37).

For the physical Fourier coefficients, the norm just used obeys
\[
\epsilon_{\rm eff}
\le C\beta^{-C_0}e^{-c_{\delta_{\rm cmp},\eta}/\beta},
\tag{39}
\]
after choosing \(\delta_{\rm cmp}\) sufficiently small. The growing mass and all annular weights cost \(e^{C\delta_{\rm cmp}|k|/\beta}\) in mode \(k\); the transformed elliptic products have a strictly larger Fourier decay rate. Explicit polynomial factors in \(a,A,\beta^{-1}\) are included in \(\epsilon_{\rm eff}\).

Combining (37) with the exact scalar identity (31) gives a negative action of order \(N/\beta^2\) for this actual compact physical wall contribution, uniformly over (4), for every sufficiently small fixed \(\beta\) and all sufficiently large \(N\). The original measure conversion and outlier label sum add only the known polynomial factors from wall-scalar.md (11).

The proved extension reaches every fixed fraction below the cutoff. It does not reach or cross \(a=A\): there the right electric pole gap closes in this product completion and the leading sparse loss in (29) vanishes. Gluing to a far chart with another cutoff still requires the separate annular decomposition already identified above.
