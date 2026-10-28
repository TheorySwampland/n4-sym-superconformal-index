# Native conditional contact amplitude

Date: 2026-10-28. Twelfth analytic batch, baseline 0d46575. **A complete assigned quartet contact packet now has an explicit, nonzero signed conditional amplitude on a fixed macroscopic first-field interval. Its actual first-field annular integral also has an evaluated signed amplitude and exact negative quadratic rate.** Every higher Gaussian field, scalar mode, canonical coefficient, and original singlet factor is included. The full native conditional gauge amplitude is still the sum of this packet and an unestimated complementary current; no full annulus pressure is inferred.

The unit entry was reread in full, together with the eleventh continuation. The existing [quartet incidence](signed-joint-contact.md), equations (9)–(11), is used without modification. The new step is a positive-scalar canonical gap estimate for a small macroscopic complex source and its complete higher-field Gaussian integration. No gauge graph is used, no contact is omitted from the exact complement, and no numerical parameter scan is performed. These derivations await independent review.

## Exact conditional packet

Keep the original physical slice
\[
x=ir,\qquad r=e^{-\delta},\qquad
u=v=it,\quad p=te^{-i\pi/4},\quad q=rp,
\qquad t\in\{1/4,2/9\},
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad
g_m=(1-x^m)h_m,\qquad
G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{1}
\]
The original first Hubbard radius is \(s=|Z_1|\). After its angle is removed by the common unitary rotation and every higher Gaussian field is integrated, the original conditional current is
\[
\mathfrak I_N(s)
=(1-x)e^{-G}
\int_{U(N)}
\exp\left[
x|P_1|^2+\sqrt{g_1}s(P_1+P_{-1})
+\sum_{m\ge2}\frac{x^m+g_m}{m}|P_m|^2
\right]dU.
\tag{2}
\]
The original index is its integral against \(2s e^{-s^2}ds\). In particular, the radial precision has not been changed by a Gaussian tilt.

For this assigned perfect-matching packet, let \(N=4K\) and put
\[
X=x^4=r^4,\qquad
A_K=\frac{(2K)!(K!)^2}{(4K)!},
\qquad S_4(z)=1+z+z^2+z^3,
\]
\[
\widehat h_m=h_mS_4(x^{-m}),\qquad
\widehat g_m=g_mS_4(x^m)S_4(x^{-m})
=(1-X^m)\widehat h_m.
\tag{3}
\]
The first two maximal matching jumps of the cited incidence give the exact conditional contribution
\[
\begin{split}
\mathfrak Q_{4K}(s)
={}&A_K(-1)^K(1-x)e^{-G}x^{-6K^2}\\
&\times
\int_{U(K)}
\exp\left[
\sum_{m\ge1}\frac{X^m}{m}|P_m|^2
+u_sP_1+v_sP_{-1}
+\sum_{m\ge2}\frac{\widehat g_m}{m}|P_m|^2
\right]dU,
\end{split}
\tag{4}
\]
\[
u_s=\sqrt{g_1}sS_4(x),\qquad
v_s=\sqrt{g_1}sS_4(x^{-1}).
\tag{5}
\]
There is only the single original singlet factor \((1-x)e^{-G}\). No \(SU(K)\) subtraction is inserted. The matching normalization, interior center orientation, and every scalar contact used to obtain (4) are fixed by the cited exact current.

At this phase,
\[
(-1)^Kx^{-6K^2}=r^{-6K^2},
\qquad
\frac{u_sv_s}{1-X}=\widehat h_1s^2.
\tag{6}
\]
The first identity follows from \(K^2\equiv K\pmod2\); the second is exact telescoping. Define the nonzero prefactor
\[
\mathcal P_K=
A_K(1-x)e^{-G}
\frac{r^{-6K^2}}{(X;X)_\infty}
\prod_{m\ge2}(1-\widehat h_m)^{-1}.
\tag{7}
\]

There are fixed \(c,C>0\) such that, with the explicit choice
\[
a_0=2^{-20},\qquad
\delta=\delta_N=\frac1{\log(N+e)},
\tag{8}
\]
the complete signed conditional amplitude satisfies
\[
\boxed{
\mathfrak Q_{4K}(s)
=\mathcal P_K e^{\widehat h_1s^2}
\{1+O(e^{-cN\delta_N})\},
\qquad 0\le s\le a_0N.
}
\tag{9}
\]
The estimate is uniform on this whole interval and for both values of \(t\). All higher fields are unrestricted. In particular, the amplitude is eventually nonzero.

For each fixed \(a\in[0,a_0]\), let \(g_1^{(0)}\) be the physical limit of \(g_1\) as \(r\uparrow1\). Since
\[
\frac{\widehat h_1}{\delta}\longrightarrow-2g_1^{(0)},
\tag{10}
\]
equation (9) also evaluates the smaller exponential scale:
\[
\boxed{
\lim_{\substack{N\to\infty\\4\mid N}}
\frac{\log|\mathfrak Q_N(aN)|}{N^2\delta_N}
=\frac38-2a^2\Re g_1^{(0)}.
}
\tag{11}
\]
Its quadratic rate is zero. This is a conditional contact amplitude, rather than the full native conditional amplitude (2).

## Positive-scalar canonical gap

The following lemma supplies the new canonical estimate. Let \(X=e^{-\varepsilon}\in(0,1)\), and write
\[
\mathcal F(z)
=\exp\left[\sum_{m\ge1}(A_mz^m-B_mz^{-m})\right],
\]
\[
L_\sigma=\sum_{m\ge1}e^{2\sigma m}(|A_m|+|B_m|).
\tag{12}
\]
Fix
\[
\sigma=\frac1{16},\qquad \eta=\frac{\sigma}{32}=\frac1{512}.
\tag{13}
\]
If \(L_\sigma\le\eta K\), \(\varepsilon\) is sufficiently small, and \(K\varepsilon\) is sufficiently large compared with \(\log(1/\varepsilon)\), then the exact periodic-Schur gap with outer wall \(K\) obeys
\[
\boxed{
\mathcal G_K
=[c^0]\Theta(c;X)\det(1-\mathsf K_{c,\mathcal F})_{L_K}
=1+O_\sigma\!\left(
\varepsilon^{-3/2}e^{-\varepsilon K/2}\right),
\qquad
L_K=\{K+1/2,K+3/2,\ldots\}.
}
\tag{14}
\]
The same bound is uniform on \(|c|=1\) before its final canonical extraction. The statement permits independent complex slots \(A_m,B_m\), so it does not presume a positive Schur measure.

Here is a direct proof that keeps the Hardy boundary. On the full half-integer lattice, let \(M_{\mathcal F}\) be Laurent multiplication by \(\mathcal F\), let \(D_Xe_j=X^je_j\), and write \(P_+\), \(P_-\) for the positive and negative half-lines. The exact kernel before restriction to \(L_K\) is
\[
M_{\mathcal F}
\frac1{1+c^{-1}D_X^{-1}}
M_{\mathcal F}^{-1}.
\tag{15}
\]
For each strict \(X<1\), its thermal occupation has the absolutely convergent expansion
\[
\begin{split}
\frac1{1+c^{-1}D_X^{-1}}
={}&P_-\\
&+\sum_{\ell\ge1}(-1)^{\ell-1}
\left(c^\ell D_X^\ell P_+
-c^{-\ell}D_X^{-\ell}P_-\right).
\end{split}
\tag{16}
\]
The two half-lines are kept separately. The multiplication norms and Fourier coefficients satisfy
\[
\|M_{\mathcal F}^{\pm1}\|\le e^{L_\sigma},
\qquad
|(\mathcal F^{\pm1})_j|
\le e^{L_\sigma}e^{-2\sigma|j|}.
\tag{17}
\]

Consider first \(h=\varepsilon\ell\le\sigma\). On the original unit circle,
\[
\left|\log\frac{\mathcal F(z)}{\mathcal F(X^\ell z)}\right|
\le h\sum_{m\ge1}m e^{\sigma m}(|A_m|+|B_m|)
\le\frac{hL_\sigma}{\sigma}
\le\frac{hK}{32}.
\tag{18}
\]
The exact conjugation is
\[
M_{\mathcal F}D_X^\ell M_{\mathcal F}^{-1}
=M_{\mathcal F(z)/\mathcal F(X^\ell z)}D_X^\ell.
\tag{19}
\]
Only its compressed matrix entries are used. Their intermediate-level sums converge absolutely for \(h\le\sigma\) by (17), so no bounded bilateral extension of \(D_X^\ell\) is assumed.
Its positive-wall restriction has trace norm at most
\[
\frac{e^{-31hK/32}}{1-e^{-h}}.
\tag{20}
\]
To recover the term with \(P_+\) in (16), subtract the negative-level contribution. Equation (17), applied to its rank-one expansion over \(j<0\), bounds that boundary term by
\[
C_\sigma e^{2L_\sigma-4\sigma K}
\sum_{j<0}e^{(4\sigma-h)j}
\le C_\sigma e^{-3\sigma K}.
\tag{21}
\]
Thus no replacement of the Hardy space by a bilateral transfer is made.

The \(P_-\) term in the first line of (16) obeys the same spatial bound. For every \(\ell\ge1\), the last term in (16) is bounded by
\[
C_\sigma e^{2L_\sigma-4\sigma K}e^{-\varepsilon\ell/2};
\tag{22}
\]
its complete sum costs only \(O_\sigma(\varepsilon^{-1})\).

For the remaining positive terms, \(\varepsilon\ell>\sigma\), split the intermediate level into \(0<j\le K/2\) and \(j>K/2\). The first range has two spatial tails in (17), while the second range has thermal damping. Their trace norms are at most
\[
C_\sigma e^{-(2\sigma-2\eta)K}e^{-\varepsilon\ell/2}
+C_\sigma e^{2\eta K-\varepsilon\ell K/2}.
\tag{23}
\]
Summing (20)–(23) and the initial negative projector gives
\[
\|\mathsf K_{c,\mathcal F}\|_1
\le C_\sigma\varepsilon^{-1}
\left(e^{-7\varepsilon K/8}+e^{-c_\sigma K}\right)
\le C_\sigma'\varepsilon^{-1}e^{-\varepsilon K/2}.
\tag{24}
\]
All level sums in this estimate are complete. In particular, the range \(\ell>\sigma/\varepsilon\) is not discarded.

Finally,
\[
|\det(1-\mathsf K)-1|
\le\|\mathsf K\|_1e^{\|\mathsf K\|_1},
\qquad
\sup_{|c|=1}|\Theta(c;X)|\le C\varepsilon^{-1/2},
\qquad [c^0]\Theta(c;X)=1.
\]
These facts prove (14), with the canonical coefficient still taken before any Gaussian integration.

## Complete higher-field integration

The complete fused-source estimates in [the incidence record](signed-joint-contact.md), equations (13)–(16), give, for \(\delta\le1/160\) at the exact root phase,
\[
|\widehat h_m|\le(2/3)^m,\qquad
|\widehat h_m|\le\frac15.
\tag{25}
\]
These are complete-mode bounds. The scalar sequence \(X^m\) stays in the positive scalar reference.

Introduce independent standard complex Gaussians only for the modes \(m\ge2\). In the periodic-Schur formula for the \(U(K)\) integral in (4), the specializations are
\[
a_1=u_s,\quad b_1=v_s,
\qquad
a_m=\sqrt{m\widehat g_m}\,Z_m,\quad
b_m=\sqrt{m\widehat g_m}\,\overline Z_m
\quad(m\ge2).
\tag{26}
\]
Its exact unrestricted normalization is
\[
\frac1{(X;X)_\infty}
\exp\left[
\widehat h_1s^2+\sum_{m\ge2}\widehat h_m|Z_m|^2
\right].
\tag{27}
\]
The kernel multiplier in (12) has
\[
A_m=\frac{(-1)^{m-1}a_m}{m(1-X^m)},
\qquad
B_m=\frac{(-1)^{m-1}b_m}{m(1-X^m)}.
\tag{28}
\]
Define the complete higher-field analytic norm
\[
T(Z)=
2\sum_{m\ge2}e^{2\sigma m}
\sqrt{\frac{|\widehat h_m|}{m(1-X^m)}}\,|Z_m|.
\tag{29}
\]
The deterministic first mode contributes at most
\[
e^{2\sigma}\frac{|u_s|+|v_s|}{1-X}
=e^{2\sigma}\frac{\sqrt{|g_1|}(1+r^{-3})}{|1-x|}\,s
\le8s
\tag{30}
\]
when \(\delta\le1/1000\), using the conservative physical bound \(|g_1|\le5\). Since \(N=4K\) and \(a_0=2^{-20}\), this is less than \(\eta K/2\) on (8). Therefore (14) applies whenever \(T(Z)\le\eta K/2\).

The normalized signed higher-field measure is
\[
d\nu_{\widehat h}
=Z_{\ge2}^{-1}
e^{\sum_{m\ge2}\widehat h_m|Z_m|^2}d\gamma(Z),
\qquad
Z_{\ge2}=\prod_{m\ge2}(1-\widehat h_m)^{-1}.
\tag{31}
\]
Its total variation and both directions of its normalization are uniformly bounded by (25). The central part of its complete gap integral consequently differs from its central mass by \(O(e^{-cK\delta})\).

It remains necessary to integrate the entire complement. A positive scalar Schur comparison does this without moving the gauge contour. For arbitrary linear slots \(a_m,b_m\), let
\[
\alpha_m=\frac{a_m+\overline{b_m}}2.
\]
The positive scalar measure at \(X\) obeys
\[
\int_{U(K)}
e^{\sum_mX^m|P_m|^2/m}
\left|e^{\sum_m(a_mP_m+b_mP_{-m})/m}\right|dU
\le\frac1{(X;X)_\infty}
\exp\left[\sum_m\frac{|\alpha_m|^2}{m(1-X^m)}\right].
\tag{32}
\]
Indeed, after taking the modulus, the two slots are conjugate. Every term of the finite periodic skew-Schur sum is then nonnegative, so its outer-partition wall can be removed and the unrestricted Cauchy normalization gives (32). Every scalar mode is present. No sharper finite-rank scalar prefactor is required.

For the higher slots in (26), their quadratic comparison coefficients are
\[
\beta_m=\frac{\kappa(\widehat g_m)}{1-X^m}
=\kappa(\widehat h_m)\le|\widehat h_m|,
\qquad
\kappa(z)=\frac{|z|+\Re z}{2}.
\tag{33}
\]
The entire first-slot loss, after division by the modulus of (27), is exactly
\[
\frac{|\alpha_1|^2-\Re(u_sv_s)}{1-X}
=\frac{|u_s-\overline{v_s}|^2}{4(1-X)}
\le45\delta s^2.
\tag{34}
\]
The last inequality follows from
\[
|u_s|+|v_s|
\le3\sqrt5(1-X)s,
\qquad 1-X\le4\delta.
\]
Thus this loss is \(O(\delta a_0^2N^2)\), with its coefficient retained. It is not a fixed \(O(a_0^2N^2)\) replacement.

Here is an explicit complete Gaussian exponential moment for (29). Put \(w_m=(19/20)^m\). Cauchy–Schwarz, (25), \(e^{4\sigma}<9/7\), and
\[
\frac{\delta}{1-e^{-4m\delta}}
\le\delta+\frac1{4m}
\]
give
\[
\delta T(Z)^2\le9\sum_{m\ge2}w_m|Z_m|^2.
\tag{35}
\]
Indeed, the coefficient in this weighted Cauchy–Schwarz bound is at most
\[
4(\delta+1/4)\sum_{m\ge2}(120/133)^m<9
\qquad(\delta\le1/1000).
\]
Since \(\beta_m\le1/5\), the convergent Gaussian product proves
\[
\int
e^{\sum_{m\ge2}\beta_m|Z_m|^2}
e^{\delta T(Z)^2/36}\,d\gamma(Z)
\le
\prod_{m\ge2}(1-\beta_m-w_m/4)^{-1}
\le C.
\tag{36}
\]
The product is uniformly finite: every denominator is at least \(11/20\), and the sum of the subtracted coefficients converges uniformly.

Combining (32)–(36), the complete exterior contribution to the normalized signed gap is at most
\[
C\exp\left[
-\frac{\eta^2}{144}\delta K^2
+720a_0^2\delta K^2
\right]
\le C\exp\left[-\frac{\eta^2}{288}\delta K^2\right].
\tag{37}
\]
Here the unrestricted scalar prefactor in (32) cancels exactly against that in (27). The final inequality follows from the fixed choice (8). The omitted Gaussian mass in (31) has the same exterior bound, without the positive source term.

The central and exterior estimates therefore complete the entire higher-field integral:
\[
\int\mathcal G_K\,d\nu_{\widehat h}
=1+O(e^{-cK\delta}).
\tag{38}
\]
Substituting (27), (31), and the exact matching prefactor proves (9). No unrestricted averaged Fredholm series has been interchanged: the Fredholm determinant is bounded fieldwise, its canonical coefficient is retained, and the exterior is completed through the original fixed-rank gauge integral.
The argument may first be performed with finitely many higher fields. Equations (25), (32), and (36) dominate the complete-mode limit, so the final statement includes the entire physical source.

## Signed original radial annulus

Fix any constants
\[
0<a_-<a_+\le a_0.
\tag{39}
\]
For all sufficiently large ranks, this interval lies inside the actual remaining first-field annulus because \(\sqrt{\delta_N}<a_-\). The corresponding assigned original radial packet is exactly
\[
\mathfrak Q_{4K}^{[a_-,a_+]}
=\int_{a_-N}^{a_+N}2s e^{-s^2}\mathfrak Q_{4K}(s)\,ds.
\tag{40}
\]
All higher Gaussian fields remain unrestricted in this definition. Let
\[
\mathcal M_K=
\frac{\mathcal P_K}{1-\widehat h_1}
\left[
e^{-(1-\widehat h_1)a_-^2N^2}
-e^{-(1-\widehat h_1)a_+^2N^2}
\right].
\tag{41}
\]
The uniform relative conditional error in (9) integrates with the original precision. Since \(\widehat h_1\to0\), the upper endpoint in (41) is exponentially smaller than the lower one, and
\[
\boxed{
\mathfrak Q_{4K}^{[a_-,a_+]}
=\mathcal M_K\{1+O(e^{-cN\delta_N})\}.
}
\tag{42}
\]
For example, the absolute integrated error divided by the lower-endpoint modulus is bounded by a fixed multiple of
\[
e^{-cN\delta_N}
\frac{|1-\widehat h_1|}{\Re(1-\widehat h_1)}.
\]
Thus the signed annular packet is eventually nonzero and has the exact rate
\[
\boxed{
\lim_{\substack{N\to\infty\\4\mid N}}
\frac1{N^2}\log|\mathfrak Q_N^{[a_-,a_+]}|
=-a_-^2.
}
\tag{43}
\]
The statement includes the radial endpoint cancellation. It is stronger than a Gaussian-tail upper bound for this assigned contact packet.

To verify (11), note that \(S_4(x^{-1})/\delta\to-2(1-i)\), giving (10), while
\[
\log A_K=O(N),\qquad
-\log(X;X)_\infty=O(1/\delta),\qquad
\log|Z_{\ge2}|=O(1).
\]
These costs are negligible at speed \(N^2\delta_N\). The factor \(r^{-6K^2}\) contributes exactly \(3/8\) at that scale.

## Native limitation

The same exact two-stage contour incidence gives, before any first-field radial integration,
\[
\mathfrak I_{4K}(s)
=\mathfrak Q_{4K}(s)+\mathfrak R_{4K}(s).
\tag{44}
\]
The complementary current contains every other partial matching, contact, and deformed bulk. Equations (9) and (42) do not estimate it.

The positive-base proof does not establish the analogous macroscopic weak-source theorem for the unfused native scalar \(x=ir\). In that case the first thermal flow contains
\(\mathcal F(z)/\mathcal F(xz)\). Its nonresonant first-mode change is \(O(s)\), rather than \(O(\delta s)\), while its wall damping is only \(e^{-N\delta}\). The small-flow estimate (18) therefore fails for fixed \(s/N>0\). Retaining the scalar poles, Hardy boundary, and canonical coefficient is essential to this distinction.

The formal unfused Gaussian action \(\widehat{\mathfrak S}(s)=h_1s^2\) is consequently not promoted to a theorem. A fourth-mode stability gap of order \(\delta\) alone does not control its complex shifted exterior. The present result instead completes an actual contact packet with a specified incidence and normalization, a fixed macroscopic first-field interval, and all higher fields integrated. Its nonzero conditional and radial amplitudes are evaluated; the full signed native annulus and the original four-charge entropy remain unresolved.
