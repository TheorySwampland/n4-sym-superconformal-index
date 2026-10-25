# Native correction of bounded-primitive interface forces

Date: 2026-10-25. A native continuum correction can be transferred to the actual particle Jacobian in the cumulative-force norm when the discrete forcing has size \(1/N\) in mass coordinates. The force may vary at the mesh scale. The proof uses the exact pair flux across a mass interval, so it does not require particlewise Hölder consistency or an analytic extension of the forcing.

Let \(\mathcal R_M\) be the [native mass inverse](finite-beta-native-contour-mass-inverse-41.md). For a compatible mass force \(F\in L^2(dt)\), define its bin-integral vector and the sampled correction by

\[
(A_NF)_i=\int_{B_i}F(t)dt,
\qquad
u_{N,i}=\frac1N(\mathcal R_MF)(t_i),
\qquad |B_i|=1/N.
\tag{1}
\]

Here \(t_i\) is a uniform reference mass label in \(B_i\); the underlying actual positions need only differ from their coarse quantiles by the established microscopic placement error. Subtract a common translation from \(u_N\) when exact trace zero is required. It has no effect on any assertion below.

For the complete actual Jacobian \(J_N\), with its original regulator and finite phase catalog,

\[
\boxed{
\|J_Nu_N-A_NF\|_{\mathcal P_N}
\le\varepsilon_{M,N}\|F\|_{L^2(dt)},
\qquad \varepsilon_{M,N}\longrightarrow0.
}
\tag{2}
\]

The estimate is uniform over \(F\), including rank-dependent forces. Moreover

\[
\boxed{
\|u_N\|_{\mathcal I_N}
\le\frac{C_M}{1+\log N}\|F\|_{L^2(dt)}.
}
\tag{3}
\]

The norms are the [cumulative-force and logarithmic-increment norms](finite-beta-discrete-primitive-newton-norm-41.md). Equations (2)–(3) supply an actual native correction for the low-amplitude leakage created when a primitive force is localized. They do not establish the microscopic inverse required for the other parametrix components. The new deductions await separate independent review.

## Actual geometric input

Fix the stage, a guarded cell path over the exact coarse contour, and one of its admissible joined arrays. Supported seam corrections are allowed when they retain the established guard and have vanishing physical amplitude. Write the actual placement, with its integer lift removed, as

\[
r_i+e_i=\Phi_M(t_i)+\xi_{N,i},
\qquad
\epsilon_N^{\rm pos}:=\max_i|\xi_{N,i}|\longrightarrow0.
\tag{4}
\]

A common centering cancels from every difference. A bounded shift of the mass labels by \(O_M(1/N)\) can be absorbed in (4), because \(\Phi_M\) is Lipschitz in mass coordinates. No native function is evaluated at an off-contour position in (1).

The physical pair guard gives, for circular index separation \(m=m_{ij}\),

\[
\operatorname{dist}(r_i-r_j,\mathbb Z)
\ge c_M\frac{m}{N\Lambda_{ij}},
\qquad
\Lambda_{ij}\le C_M\left[1+\log\frac Nm\right].
\tag{5}
\]

The same bound holds for coarse chords with mass separation \(s\), replacing \(m/N\) by \(s\). Apart from \(b_N=o(N)\) catalog or transition labels, the color word has the exact prescribed mean on every complete fixed-length cell. At a fixed stage, allowing all polylogarithmic joining windows among these exceptional labels is already sufficient. Cell coordinates may vary: only their color mean is used here.

The complete source converges normally on the protected tube as \(\delta_N=\beta/N^2\to0\). Write \(\omega_M(\delta_N)\to0\) for its derivative-kernel error there. Define

\[
\eta_N=N^{-1/2}+\epsilon_N^{\rm pos}
+\frac{b_N}{N}+\omega_M(\delta_N).
\tag{6}
\]

These are actual placement, color-count, and source errors. The argument never substitutes a changed regulator in \(J_N\).

## Exact cut flux

Let \(K_{N,ij}=F_{\delta_N}'(r_i-r_j)\) be the full physical pair derivative. It is symmetric in \(i,j\), and

\[
(J_Nv)_i=\frac1N\sum_{j\ne i}K_{N,ij}(v_i-v_j).
\tag{7}
\]

For a circular mass interval \(I\) consisting of complete bins, pair symmetry cancels every interior pair exactly:

\[
\boxed{
\sum_{i\in I}\left[J_N\left(\frac1NS_Nv\right)\right]_i
=\frac1{N^2}\sum_{i\in I,j\notin I}
K_{N,ij}\bigl(v(t_i)-v(t_j)\bigr).
}
\tag{8}
\]

Here \(S_Nv=(v(t_i))_i\). The right side is a cut flux. It includes optical, seam, remainder, and source terms before any averaging.

The coarse averaged kernel is

\[
K_M(t,s)=\sum_{e,h}p_e(t)p_h(s)
F_0'\bigl(\Phi_M(t)-e-\Phi_M(s)+h\bigr),
\tag{9}
\]

with the actual stage probabilities and complete limiting source. It is symmetric as well. For \(v\in H^1(dt)\), set

\[
\mathcal B_Iv
=\int_I\int_{I^c}K_M(t,s)\bigl(v(t)-v(s)\bigr)dsdt.
\tag{10}
\]

This integral is absolutely convergent. Indeed, the mass Sobolev bound gives
\(|v(t)-v(s)|\le\|v'\|_2\sqrt{\operatorname{dist}(t,s)}\), while the kernel is at most the inverse-square distance multiplied by a logarithm squared. Across a cut, the measure of pairs at distance \(h\) is at most \(2h\,dh\).

If \(v=\mathcal R_MF\), then

\[
\boxed{\mathcal B_Iv=\int_I F(t)dt.}
\tag{11}
\]

To obtain (11), first use a smooth interval cutoff in the symmetric weak form. All interactions away from the two cut points pass to the characteristic function directly. The preceding integrable cut estimate controls the remaining neighborhoods. The left side therefore becomes (10), and the right side tends to the displayed mass integral. Thus no pointwise value of \(F\) is needed.

## Uniform control of all short scales

For a circular interval and a fixed separation \(m\), at most \(2m\) pairs cross its two boundaries. By (5), the singular part of \(N^{-2}K_{N,ij}\) is bounded by
\(C_M[1+\log(N/m)]^2/m^2\). Hence the part of (8) with \(m\le\delta N\) obeys

\[
\begin{aligned}
|\mathcal B_{N,I}^{\rm near}v|
&\le\frac{C_M\|v\|_{H^1}}{\sqrt N}
\sum_{1\le m\le\delta N}
\frac{[1+\log(N/m)]^2}{\sqrt m}\\
&\le C_M\|v\|_{H^1}
\sqrt\delta[1+\log(1/\delta)]^2.
\end{aligned}
\tag{12}
\]

The sum is bounded by the corresponding integrable decreasing function. The regular source and nonnearest analytic images have a smaller short-pair bound. The continuum cut flux has the identical estimate by integrating
\(h^{-1/2}[1+\log(1/h)]^2\).

In dyadic form, the contribution at scale \(h\asymp2^{-n}\) is at most

\[
C_M\|v\|_{H^1}\,2^{-n/2}(1+n)^2.
\tag{13}
\]

This sequence is summable. Thus the argument controls every seam scale down to the first actual row without inserting a logarithm-squared weight on an isolated force value. In particular, a color spike does not invalidate (12).

## Far comparison and a quantitative modulus

Remove pairs within mass distance \(\delta\) by a smooth cutoff, and make it one beyond \(2\delta\). On the retained set, (5) bounds the physical chord away from every cotangent pole by \(c_M\delta/[1+\log(1/\delta)]\). The complete kernel and its first position derivative are then bounded. Its mass-coordinate cutoff derivative is bounded as well, since \(\Phi_M\) is Lipschitz.

Compare the far part of (8) with (10) bin by bin. Replacing positions by (4) costs \(C_{M,\delta}\epsilon_N^{\rm pos}\|v\|_{H^1}\). Replacing sampled \(v\) by its bin values costs \(C_{M,\delta}N^{-1/2}\|v\|_{H^1}\). Average each complete color cell before estimating its error: its constant part has exactly the mean in (9), while the remaining variation on a fixed-length cell is \(O_M(N^{-1/2})\|v\|_{H^1}\). Only a bounded number of cells meet the interval boundaries; the exceptional catalog labels cost \(C_{M,\delta}b_N/N\). The source comparison contributes its normal-convergence modulus.

All these bounds are uniform in the position and length of the circular interval. Consequently

\[
|\mathcal B_{N,I}^{\rm far}v-\mathcal B_I^{\rm far}v|
\le C_{M,\delta}\eta_N\|v\|_{H^1}.
\tag{14}
\]

A conservative explicit bound is
\(C_{M,\delta}\le C_M\delta^{-4}[1+\log(1/\delta)]^4\). It follows directly from the reciprocal-square kernel, its first derivative, and the cutoff derivative; the full smooth source has a fixed-stage bounded contribution. The position replacement requires \(\epsilon_N^{\rm pos}\ll\delta/[1+\log(1/\delta)]\), which holds for the choice below at all sufficiently large ranks.

Combining (12) and (14) gives

\[
\boxed{
\sup_I|\mathcal B_{N,I}v-\mathcal B_Iv|
\le C_M\left[
\sqrt\delta[1+\log(1/\delta)]^2
+\delta^{-4}[1+\log(1/\delta)]^4\eta_N
\right]\|v\|_{H^1}.
}
\tag{15}
\]

For example, taking \(\delta=\eta_N^{1/5}\) gives the nonoptimized modulus

\[
\sup_I|\mathcal B_{N,I}v-\mathcal B_Iv|
\le C_M\eta_N^{1/10}
[1+\log(1/\eta_N)]^4\|v\|_{H^1}.
\tag{16}
\]

The native estimate \(\|\mathcal R_MF\|_{H^1(dt)}\le C_M\|F\|_2\), (8), and (11) now prove (2). The subtraction has zero total sum because both the discrete Jacobian and the compatible bin-integral force have zero sum.

## Size of the native correction

For \(m=m_{ij}\), the same native Sobolev estimate gives

\[
|u_{N,i}-u_{N,j}|
\le\frac{C_M}{N}\|F\|_2\sqrt{m/N}.
\tag{17}
\]

Therefore

\[
\frac{N\Lambda_{ij}^2|u_{N,i}-u_{N,j}|}{\log(2+m)}
\le C_M\|F\|_2
\frac{[1+\log(N/m)]^2\sqrt{m/N}}{\log(2+m)}.
\tag{18}
\]

For \(m\ge\sqrt N\), the denominator is at least a fixed multiple of \(1+\log N\), while the numerator as a function of \(m/N\) is bounded. For smaller \(m\), the ratio is at most \(C_M(1+\log N)^2N^{-1/4}\). This is also \(O_M((1+\log N)^{-1})\). Equation (3) follows. This estimate includes pairs across a seam or at different seams because the actual weight in (5) only decreases for the latter.

## Localization leakage

Let \(g=DR\) be a primitive force, with \(D\) the backward particle difference and \(\|R\|_\infty\) bounded. For a fixed smooth mass cutoff \(\chi\),

\[
\chi_i(DR)_i
=D(\chi R)_i-(\chi_i-\chi_{i-1})R_{i-1}.
\tag{19}
\]

The second term need not be a smooth force: \(R\) can oscillate arbitrarily. Nevertheless it is a bin-integral force. Set the step function

\[
F_N(t)=-N(\chi_i-\chi_{i-1})R_{i-1}
\quad(t\in B_i).
\tag{20}
\]

Then \(\|F_N\|_2\le C_\chi\|R\|_\infty\), and its bin integral is exactly the leakage term in (19). Once the localization leakages are assembled with zero total mean, equations (2)–(3) apply uniformly to their sum. A partition of unity has this compatibility automatically when its leakage terms are collected before correction.

Thus a primitive parametrix may correct its low-amplitude localization error by a native continuum solve, with an actual cumulative remainder tending to zero and a logarithmic-increment displacement tending to zero. One must still prove and assemble the varying-cell microscopic inverse. The separate [frequency-split note](finite-beta-acoustic-sampling-frequency-split-42.md) shows why the much stronger all-frequency scalar Hölder sampling assertion would be false; (2) uses a different normalization and a different target norm.
