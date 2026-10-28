# Canonical extraction and Gaussian budget near the quarter root

Date: 2026-10-28. Seventh analytic batch. Status: exact canonical vacuum estimates, an evaluated growing-field central contribution, complete far-Gaussian control, and a uniform physical half-variance bound. The intermediate Gaussian contribution remains unevaluated, so no complete quarter-root pressure theorem is claimed.

The root guide, full unit entry, current report, [quarter-root-pressure.md](../work/quarter-root-pressure.md), [rational-phase-pressure.md](../work/rational-phase-pressure.md), and the prior [complex unit-root amplitude](small-source-complex-gww.md) were read. The complete scalar boundary-commutator identity from [constructive-scalar-pressure.md](../work/constructive-scalar-pressure.md) is used as an established input. No numerical exploration, report edit, commit, or independent review was performed.

## Physical parameter and exact coefficient

Write \(x=i e^{-z_N/N^2}\), where

\[
 z_N=\tau_N-i\sigma_N,\qquad
 1\le\tau_N\le C\sqrt N,\qquad
 |\sigma_N|\le A\tau_N.
 \tag{1}
\]

The scalar arc has width \(A\tau_N/N^2\); \(\tau_N=\sqrt N\) is one admissible choice. Retain \(|u|=|v|=|p|=t\le1/4\), every transverse phase, and \(q=xuv/p\). Set

\[
 h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},\qquad
 g_m=(1-x^m)h_m,\qquad G=\sum_m\frac{g_m}{m}.
 \tag{2}
\]

For the scalar Hardy operator \(L_xe_j=x^je_j\), define

\[
 V_x(s)=\det(I+sL_x)=(-s;x)_\infty,
 \qquad a_N^0=[s^N]V_x(s)
 =\frac{x^{N(N-1)/2}}{(x;x)_N}.
 \tag{3}
\]

The full physical source can be decoupled asymmetrically without dividing Gaussian fields by a resonant scalar gap. Let

\[
 a_m=\sqrt{mh_m}\,\xi_m,\qquad
 b_m=\sqrt{mh_m}\,\overline{\xi_m},
\]
\[
 A=\sum_m\frac{a_m}{m}S^m,\qquad
 A_x=\sum_m\frac{x^ma_m}{m}S^m,\qquad
 B=\sum_m\frac{b_m}{m}(S^*)^m.
 \tag{4}
\]

The \(\xi_m\) are independent standard circular complex Gaussians. Their physical linear field is

\[
 V_\xi(w)=\sum_m\left[
 (1-x^m)\frac{a_m}{m}w^m+
 \frac{b_m}{m}w^{-m}\right],
 \tag{5}
\]

whose Gaussian contraction is exactly \(\sum_m g_m|P_m|^2/m\). The complete finite-rank identity is

\[
 \Xi_\xi(s)=\det(I+sL_xe^Be^{A-A_x}),
 \qquad
 D_N(x)I_N=e^{-G}\,\mathbb E
 \frac{[s^N]\Xi_\xi(s)}{a_N^0},
 \quad D_N(x)=\prod_{j=2}^N(1-x^j).
 \tag{6}
\]

Coefficient extraction precedes any unbounded Gaussian average. Resonant modes \(m=4\ell\) remain in (4)–(6), with their exact factor
\(g_{4\ell}=(1-e^{-4\ell z_N/N^2})h_{4\ell}\). They are not put equal to zero.

## Canonical four-saddle circle

Restrict this section to \(N=4K\). Choose one fourth root \(s_N\) of

\[
 s_N^4=-\frac{4z_N}{N},\qquad r_s=|s_N|.
 \tag{7}
\]

Then \(r_s\asymp_{A,C}(\tau_N/N)^{1/4}\to0\). The four dominant scalar saddle directions are represented by \(s=s_Ne^{i\phi}\), with \(\phi\) close to multiples of \(\pi/2\).

Split the exact logarithm

\[
 \log V_x(s)=\sum_{m\ge1}\frac{(-1)^{m+1}s^m}{m(1-x^m)}
 \tag{8}
\]

into multiples of four and their complement. Uniformly on the circle (7),

\[
 \boxed{
 \log V_x(s_Ne^{i\phi})
 =K e^{4i\phi}-\frac{z_N}{4}e^{8i\phi}
 +O_{A,C}\left(r_s+\frac{|z_N|}{N}
                       +\frac{|z_N|^2}{N}\right).}
 \tag{9}
\]

The first two displayed terms are the \(m=4\) and \(m=8\) terms. The resonant tail starting at \(m=12\) costs \(O(|z_N|^2/N)\). For nonresonant \(m\le N\), the scalar denominator stays uniformly away from zero, and their complete sum is \(O(r_s)\). For \(m>N\), the generic estimate
\(|1-x^m|^{-1}\le1+N^2/(m\tau_N)\) and the factor \(r_s^m\) make the entire remaining tail negligible. Thus (9) includes every scalar mode.

The second term cannot be discarded when \(\tau_N\) grows. For example it is of size \(\sqrt N\) at \(\tau_N=\sqrt N\). Its phase variation can nevertheless be absorbed in the first-term Gaussian decay: completing the square in the distance to \((\pi/2)\mathbb Z\) gives

\[
 \int_{-\pi}^{\pi}|V_x(s_Ne^{i\phi})|\,d\phi
 \le \frac{C_{A,C}}{\sqrt N}
 \exp\left(K-\frac{\operatorname{Re}z_N}{4}
       +C_{A,C}\frac{|z_N|^2}{N}
       +C_{A,C}r_s\right).
 \tag{10}
\]

Independently, group the exact product in (3) into four consecutive factors. For \(j\le N\), expand the resonant factor as
\(1-e^{-z_Nj/N^2}=(z_Nj/N^2)e^{-z_Nj/(2N^2)+O(|z_N|^2j^2/N^4)}\); the three nonresonant factors have the same real first derivative \(-j\operatorname{Re}z_N/(2N^2)\). Their root constants multiply to four. It follows that

\[
 \boxed{
 r_s^N|a_N^0|
 =\frac{K^K}{K!}
 \exp\left[-\frac{\operatorname{Re}z_N}{4}
   +O_{A,C}\left(\frac{|z_N|}{N}+\frac{|z_N|^2}{N}\right)\right].}
 \tag{11}
\]

The possible first-order imaginary contribution from the three nonresonant residues cancels between their equal-size residue classes; their offset mismatch is \(O(|z_N|/N)\). Equations (10)–(11) and Stirling's bound prove the actual normalized Cauchy estimate

\[
 \boxed{
 \frac{1}{2\pi r_s^N|a_N^0|}
 \int_{-\pi}^{\pi}|V_x(s_Ne^{i\phi})|\,d\phi
 \le C_{A,C},\qquad N\equiv0\pmod4.}
 \tag{12}
\]

Thus there is no exponential coefficient-extraction loss on this four-saddle circle. This statement does not assume that the physical source shares the scalar saddle or that a random determinant is positive.

## Large-fugacity extraction on the full scalar circle

There is a stronger vacuum estimate in the newly permitted slow-radius regime. It is uniform in the entire scalar angle, rather than only on a shrinking quarter-root arc. Write

\[
 x=e^{-\delta+i\vartheta},\qquad \delta>0,\quad
 -\pi\le\vartheta\le\pi,
 \qquad s=x^{-N+1/2}z,\quad |z|=1.
 \tag{12a}
\]

Choose the half-power consistently with the displayed logarithm. The half-step radius avoids every scalar vacuum zero \(s=-x^{-j}\). Factoring the first \(N\) factors of the scalar determinant and using Jacobi's product identity gives the exact equality

\[
 \boxed{
 \frac{V_x(s)}{s^Na_N^0}
 =\Theta(z;x)U_N(z;x),\qquad
 \Theta(z;x)=\sum_{c\in\mathbb Z}z^c x^{c^2/2},}
 \tag{12b}
\]
\[
 U_N(z;x)=
 \frac1{(x^{N+1};x)_\infty
 (-z^{-1}x^{N+1/2};x)_\infty}.
 \tag{12c}
\]

This is valid at every rank. Put

\[
 \varepsilon_N=
 \frac{2e^{-(N+1/2)\delta}}
 {(1-e^{-\delta})(1-e^{-(N+1/2)\delta})}.
\]

The logarithmic product series proves \(|\log U_N|\le\varepsilon_N\) uniformly on \(|z|=1\), in every scalar phase. In particular \(U_N=1+o(1)\) if
\(e^{-N\delta}/\delta\to0\).

For \(\eta=\delta-i\vartheta\), complex Poisson summation gives

\[
 \Theta(e^{i\phi};x)=
 \sqrt{\frac{2\pi}{\eta}}
 \sum_{k\in\mathbb Z}
 \exp\left[-\frac{(\phi+2\pi k)^2}{2\eta}\right].
\]

Taking the modulus and integrating all Gaussian translates proves

\[
 \frac1{2\pi}\int_{-\pi}^{\pi}
 |\Theta(e^{i\phi};x)|\,d\phi
 \le\left(\frac{|\eta|}{\delta}\right)^{1/2}.
 \tag{12d}
\]

Consequently the exact canonical vacuum has the bound

\[
 \boxed{
 \frac1{2\pi |s|^N|a_N^0|}
 \int_{-\pi}^{\pi}|V_x(x^{-N+1/2}e^{i\phi})|\,d\phi
 \le e^{\varepsilon_N}
 \frac{(\delta^2+\vartheta^2)^{1/4}}{\delta^{1/2}}.}
 \tag{12e}
\]

For \(\delta_N=N^{-1/2}\), this is \(O(N^{1/4})\) uniformly over the full scalar circle. Its logarithmic cost is subquadratic and independent of the scalar-angle error from the quarter root. This is a new Cauchy-contour certificate; pressure equivalence with the older regulator is not required to use that contour in an upper coefficient estimate.

Near the quarter root one can improve the constant. Write \(x=i e^{-\eta}\), \(\eta=\delta-i\theta\). The clock weights \(e^{i\pi c^2/4}\) have period four and Fourier coefficients
\((e^{i\pi/4}/2,\,1/2,\,-e^{i\pi/4}/2,\,1/2)\).
Thus \(\Theta(z;x)\) is a sum of four ordinary complex heat kernels whose coefficient absolute values sum to two. Equation (12d) then gives \(2(|\eta|/\delta)^{1/2}\). On \(|\theta|\le A\delta\), the canonical cost in (12e) is at most \(2(1+A^2)^{1/4}+o(1)\).

The scalar vacuum estimate is complete. It does not control a nonnormal source resolvent at these large fugacities.

## Boundary field norm and central contribution

The exact thermal cancellation gives

\[
 \Xi_\xi(s)=\det(I+sL_xe^BC),
 \qquad C=e^{-B}e^{-A}e^Be^A,
 \qquad \det(I+sL_xe^B)=V_x(s).
 \tag{13}
\]

Put

\[
 H_m=\frac{6t^m}{(1-t^m)^2},\qquad
 Y=3\sum_{m\ge1}\sqrt{H_m}|\xi_m|.
 \tag{14}
\]

Uniformly over all physical phases, this controls the original field and the Hardy commutator:

\[
 \|V_\xi\|_\infty\le Y,\quad
 \|A\|+\|B\|\le Y,\quad
 \|[A,B]\|_1\le Y^2.
 \tag{15}
\]

For the last estimate use \(\|[S^m,(S^*)^n]\|_1\le\min(m,n)\le\sqrt{mn}\). The double Duhamel formula then gives

\[
 \|C-I\|_1\le Y^2e^{2Y}.
 \tag{16}
\]

If \(r_se^Y\le1/2\), the exact complementary factorization and (16) imply

\[
 \left|\frac{\Xi_\xi(s)}{V_x(s)}-1\right|
 \le\exp\left(2r_sY^2e^{3Y}\right)-1
 \quad(|s|=r_s).
 \tag{17}
\]

Define the growing central field region

\[
 \mathcal C_N=\{Y\le L_N\},\qquad
 L_N=\frac16\log(1/r_s).
 \tag{18}
\]

On this region the exponent in (17) is \(o(1)\), and the right side is at most \(4r_sY^2e^{3Y}\) for sufficiently large \(N\). There is a rank-independent Gaussian constant \(b>0\) such that \(\mathbb Ee^{bY^2}<\infty\), by the same weighted Cauchy–Schwarz argument as in the prior complex unit-root theorem. Thus \(\mathbb EY^2e^{3Y}<\infty\). Canonical extraction using (12) proves

\[
 \boxed{
 \mathbb E\left[\mathbf1_{\mathcal C_N}
 \frac{[s^N]\Xi_\xi(s)}{a_N^0}\right]
 =1+O_{A,C,t}(r_s),
 \qquad N\equiv0\pmod4.}
 \tag{19}
\]

The discarded probability in replacing \(\mathbb P(\mathcal C_N)\) by one is \(O(e^{-bL_N^2})=o(r_s)\). This is a signed central Gaussian amplitude with a growing cutoff and no finite-mode truncation. Its full \(SU(N)\)-normalized contribution is \(e^{-G}[1+O(r_s)]\), agreeing with the exact rank-zero root convention in the limit.

It is still only one contribution to (6). The interval between the cutoff (18) and macroscopic field size is not controlled by (17).

## Complete far-Gaussian estimate

At every actual scalar radius \(|x|=r=e^{-\delta}\), the canonical Cauchy–Binet estimate gives

\[
 \left|\frac{[s^N]\Xi_\xi(s)}{a_N^0}\right|
 \le B_Ne^{NY},
 \qquad B_N=\frac{|(x;x)_N|}{(r;r)_N}.
 \tag{20}
\]

For the original or strengthened polynomial regulator, \(\log B_N=O(N\log N)=o(N^2)\). A bound useful in the alternative slow-radius regime is

\[
 \boxed{\log B_N\le\frac{1+\pi^2/6}{\delta}.}
 \tag{21}
\]

Indeed \(\sum_j\log(1+r^j)\le1/\delta\) bounds the numerator and the standard positive Euler-product bound \(\log(r;r)_\infty^{-1}\le\pi^2/(6\delta)\) bounds the inverse denominator. Hence \(\delta_N=N^{-1/2}\), for example, has \(\log B_N=O(\sqrt N)\). This observation improves the vacuum comparison cost but does not eliminate the factor \(e^{NY}\).

If \(M_b=\mathbb Ee^{bY^2}\), then for every \(R>N/(2b)\),

\[
 \mathbb E\left[\mathbf1_{Y>R}
 \left|\frac{[s^N]\Xi_\xi(s)}{a_N^0}\right|\right]
 \le B_NM_b e^{NR-bR^2}.
 \tag{22}
\]

In particular, with \(R=2N/b\), the normalized tail has upper quadratic rate at most \(-2/b\) whenever \(\log B_N=o(N^2)\). This is a complete tail estimate, not a bounded-source argument.

What remains is the actual signed average over

\[
 \boxed{\frac16\log(1/r_s)<Y<\frac{2N}{b}.}
 \tag{23}
\]

The elementary majorant (20) permits \(Y=\Theta(N)\) to have a positive quadratic rate. Therefore (19) and (22) do not imply a full nonzero amplitude or zero pressure. In the alternative regime \(N\delta_N\to\infty\), (21) is available but the same macroscopic source issue persists. A large-fugacity complementary determinant needs an additional signed or directional boundary estimate before its Gaussian average can be bounded.

For that alternative, there is an exact canonical interface compatible with (12b). Set

\[
 Q_{s,x,B}=(I+sL_xe^B)^{-1},\qquad
 \mathcal B_{s,\xi}=\det[I+Q_{s,x,B}(C^{-1}-I)].
 \tag{23a}
\]

The factorization
\((I+sL_xe^B)[I+Q_{s,x,B}(C^{-1}-I)]C=I+sL_xe^BC\)
implies

\[
 \Xi_\xi(s)=V_x(s)\det C\,\mathcal B_{s,\xi},
 \qquad
 \det C=\exp\left(\sum_mh_m|\xi_m|^2\right).
 \tag{23b}
\]

The one-copy bulk factor has a convergent complex Gaussian integral
\(Z_h=\prod_m(1-h_m)^{-1}\). Define its normalized complex tilt by
\(d\nu_h=Z_h^{-1}\det C\,d\mathbb P\).
The actual original-index identity is

\[
 \boxed{
 D_NI_N=e^{-G}Z_h
 \int\left[
 \oint_{|z|=1}\Theta(z;x)U_N(z;x)
 \mathcal B_{x^{-N+1/2}z,\xi}\frac{dz}{2\pi iz}
 \right]d\nu_h(\xi).}
 \tag{23c}
\]

The contour integral in brackets is performed before the Gaussian expectation. Its absolute integral against \(|\nu_h|\) is finite because, after multiplying by \(|\det C|\), it is the already integrable canonical coefficient in (20). No pointwise Gaussian integrability of \(\mathcal B_{s,\xi}\), nor interchange of the two integrations, is asserted. Equation (12e) supplies the full-angle canonical vacuum cost for an estimate that proves the required remaining source bound.

If the bracketed complementary correction could be proved to converge to one under this tilted measure, the large-wall amplitude would retain the stable factor \(e^{-G}Z_h\). That is different from the dilute four-clock central limit \(e^{-G}\) in (19). Neither replacement of the complementary correction has been justified for the complete Gaussian average here.

## Uniform physical half-variance budget

There is a stronger all-phase source inequality than \(\operatorname{Re}h_m<1\). Put

\[
 K_m=1-h_m,\qquad
 \kappa_m=\frac{|h_m|+\operatorname{Re}h_m}{2}
          =(\operatorname{Re}\sqrt{h_m})^2.
 \tag{24}
\]

For \(s=t^m\le1/4\), the elementary argument bound for \(1-w\) gives

\[
 \left(\frac{1-s}{1+s}\right)^2\le|K_m|
 \le\left(\frac{1+s}{1-s}\right)^2,
 \qquad |\arg K_m|\le4\arcsin s.
 \tag{25}
\]

The parameter domains in (25) increase with \(s\). At \(s=1/4\), write \(K=Re^{i\phi}\); then \(9/25\le R\le25/9\), \(\cos\phi\ge17/32\). For fixed \(R\), \(\kappa\) increases as \(\cos\phi\) decreases. For fixed \(\cos\phi\), it is convex in \(R\). Hence its maximum is at one of the two radial endpoints, and

\[
 \boxed{
 \kappa_m\le\max\left\{
 \frac{8\sqrt{7471}+647}{1600},
 \frac{8\sqrt{7471}-137}{576}\right\}
 <\frac{31}{32}.}
 \tag{26}
\]

This bound is uniform in every scalar and transverse phase, including the inward physical regulator. Also \(\kappa_m\le|h_m|\le H_m\). For \(m\ge2\),

\[
 H_m\le\frac{512}{75}4^{-m},\qquad
 \sup_{m\ge2}H_m\le\frac{32}{75},\qquad
 \sum_{m\ge2}H_m\le\frac{128}{225}.
\]

Consequently the complete Gaussian half-variance factor has the explicit uniform bound

\[
 \boxed{
 \mathbb E\exp\left(\sum_{m\ge1}\kappa_m|\xi_m|^2\right)
 =\prod_{m\ge1}(1-\kappa_m)^{-1}
 \le32e^{128/129}.}
 \tag{27}
\]

This is a genuine integrability budget for a prospective directional canonical estimate. It is not such an estimate: the boundary majorant (17) uses \(Y^2e^{3Y}\), rather than the quadratic form in (27).

The fourth power of a clock determinant must not be substituted for its canonical bulk factor. At the confining physical Schur point \(x=i\), \(u=v=p=2/9\), \(q=2i/9\), one has

\[
 h_1=\frac{22-14i}{85},\qquad4\operatorname{Re}h_1=\frac{88}{85}>1.
 \tag{28}
\]

Thus an absolute Gaussian average of a factor \(e^{4h_1|\xi_1|^2}\) already diverges there. The one-copy stable factor \(e^{\sum h_m|\xi_m|^2}\) is integrable by (27). Any four-cycle determinant identity must retain canonical extraction and its boundary normalization before making this comparison.

## Remaining input

The canonical four-saddle extraction (12) removes a possible vacuum loss. The exact central amplitude (19), full far tail (22), and half-variance budget (27) specify the remaining estimate: control the intermediate source region (23) by a canonical boundary bound whose Gaussian quadratic cost fits the actual source budget, or keep its signed cancellations through an integrated representation.

Neither a fieldwise trace-class correction nor an exact fourth-power determinant supplies that bound by itself. The current result therefore does not evaluate the full regulated quarter-root arc, at \(t=2/9\) or at \(t=1/4\), and does not establish a scalar-pressure counterexample.
