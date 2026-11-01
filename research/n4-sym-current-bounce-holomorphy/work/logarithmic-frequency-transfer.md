# A logarithmic frequency window identifies strip coefficients

The Fourier-integrated formal current correction can be identified on the physical strip without a perturbative estimate at arbitrarily high frequency. One positive, contact-free Euclidean frequency window controls the high-frequency tail. A perturbative remainder bound up to a sufficiently large multiple of \(\log(1/h)\) then suffices at any fixed algebraic order in \(h\).

This is a sufficient transfer theorem. The actual SYM logarithmic-window estimate is not established here. The theorem narrows the needed input beyond the earlier statement that a uniform spectral remainder is required. It does not continue the exact function beyond its physical strip.

## Positive window and derivative observable

Set \(\beta=1\), \(h=\lambda^{-1/2}\), and write the positive commutator measure as

\[
d\mu_h(\nu)=\frac{\nu\rho_h(\nu)}\pi\,d\nu,
\qquad \nu>0.
\]

The argument also applies to positive measures with atoms. The twice-differentiated two-sided response has the representation

\[
D_h(z):=C_h''(z)
=-\int_{[0,\infty)}
\frac{\nu\cos(\nu z)}{2\sinh(\nu/2)}\,d\mu_h(\nu),
\qquad |\operatorname{Im}z|<\frac12.
\tag{1}
\]

The kernel has its continuous value one at \(\nu=0\). A time-independent Wightman term is annihilated by the derivative and need not be bounded. This use of the original response's derivative is justified in [nonstatic current projection](nonstatic-current-projection.md); on the prescribed star-shaped domain, extension of \(D_h\) is equivalent to extension of \(C_h\), with its integration constants retained.

Fix \(s>0\), independent of \(h\), and use the positive rational window from [the continuum sum rule](current-signed-moment.md):

\[
W_s(\nu)=\frac{36s^3}
{(\nu^2+s)(\nu^2+4s)(\nu^2+9s)},
\qquad
M_s(h)=\int W_s(\nu)\,d\mu_h(\nu).
\tag{2}
\]

It is exactly the contact-free combination

\[
M_s(h)=\frac{3s}{2}
\left[g_h(s)-\frac85g_h(4s)+\frac35g_h(9s)\right],
\tag{3}
\]

where \(g_h(Q^2)=G_{E,h}(Q,\mathbf0)\). If \(\sqrt{s}\) is a Matsubara frequency, all three values are ordinary Euclidean frequency data. The usual affine contact ambiguity cancels.

Assume only the polynomial bound

\[
M_s(h)\leq C h^{-M},\qquad M\geq0,
\tag{4}
\]

for sufficiently small positive \(h\). A finite strong-coupling limit of the three-frequency combination would give \(M=0\). Equation (4) is not inferred from the original question's existence assumption at each fixed coupling.

## Exponentially damped tail

Fix \(0\leq b<1/2\), put \(\delta=1/2-b>0\), and let \(r\geq0\) be an integer. For \(|\operatorname{Im}z|\leq b\), derivatives of the kernel in (1) obey, at \(\nu\geq1\),

\[
\left|\partial_z^r
\frac{\nu\cos(\nu z)}{2\sinh(\nu/2)}\right|
\leq c_b\nu^{r+1}e^{-\delta\nu}.
\]

Since \(W_s^{-1}\leq c_s\nu^6\) there, positivity gives

\[
\sup_{|\operatorname{Im}z|\leq b}
\left|\partial_z^r
\int_R^\infty
\frac{\nu\cos(\nu z)}{2\sinh(\nu/2)}d\mu_h\right|
\leq c_{s,b,r}M_s(h)
\sup_{\nu\geq R}\nu^{r+7}e^{-\delta\nu}.
\]

Thus, for \(R\geq\max(1,(r+7)/\delta)\),

\[
\boxed{
\|D_h^{(r),>R}\|_{|\operatorname{Im}z|\leq b}
\leq c_{s,b,r}h^{-M}R^{r+7}e^{-\delta R}.}
\tag{5}
\]

This controls the exact high-frequency measure, including any string-scale or nonperturbative modification, through the single positive number (2). No sign condition on its vacuum subtraction is used. The bound is uniform in \(\operatorname{Re}z\).

The same comparison on \([0,\infty)\) also bounds every derivative of \(D_h\) on a closed narrower strip by \(c_{s,b,r}h^{-M}\). Unlike the undifferentiated Wightman kernel, the kernel in (1) has no inverse-frequency infrared singularity. No separate conductivity or static-susceptibility estimate is needed for this step.

## Finite-order transfer theorem

Let \(0=\alpha_0<\alpha_1<\cdots<\alpha_J=p\) be finitely many real exponents. Let \(d\mu_j\) be fixed signed measures whose total variations have polynomial growth, and define

\[
D_j(z)=-\int
\frac{\nu\cos(\nu z)}{2\sinh(\nu/2)}d\mu_j(\nu).
\]

They are holomorphic on \(S\). Fix a narrower strip as above. Choose

\[
R(h)=A\log(1/h),\qquad A\delta>M+p.
\tag{6}
\]

Suppose the finite-frequency approximation obeys, for some \(d\geq0\) and \(\eta>0\),

\[
\int_{[0,R(h)]}(1+\nu)^{-d}
\left|d\mu_h-\sum_{j=0}^Jh^{\alpha_j}d\mu_j\right|
\leq C_A h^{p+\eta}.
\tag{7}
\]

The threshold and constant may depend on \(A\), but not on \(h\). A uniform pointwise polynomial bound for the spectral-density remainder on this logarithmic interval implies (7), by choosing a sufficiently large weight exponent \(d\). The hypothesis permits signed formal coefficients; only the exact measure in (2) must be positive.

For every fixed derivative order \(r\), the kernel derivative times \((1+\nu)^d\) is bounded on \([0,\infty)\) in the narrower strip. Therefore (7) bounds the low-frequency error by \(O(h^{p+\eta})\). Equation (5) and (6) bound the exact tail by

\[
O\!\left(h^{A\delta-M}
[\log(1/h)]^{r+7}\right)=o(h^p).
\]

Polynomial growth of each coefficient measure gives the same exponentially damped tail estimate for its Fourier integral, with a coefficient-dependent polynomial in \(R\). Since \(A\delta>p\), all finitely many formal-coefficient tails are also \(o(h^p)\), after multiplication by their nonnegative powers of \(h\). Hence

\[
\boxed{
D_h=\sum_{j=0}^Jh^{\alpha_j}D_j+o(h^p)
}
\tag{8}
\]

uniformly on every closed narrower strip for which (6)–(7) hold, together with every fixed time derivative. To cover all compact subsets of \(S\), it is sufficient that the logarithmic-window hypothesis hold for every fixed \(A>0\).

The estimate does not require a perturbative expansion up to frequencies of order \(h^{-3/4}\), \(h^{-1/2}\), or any positive inverse power of \(h\). Their contributions to narrower strips are controlled by positivity and (4).

## Application to the computed correction

[The exact first-order current calculation](current-monodromy-variation.md) determines the formal spectral correction \(d\mu_1\) and its Fourier transform \(C_1\). The bulk parameter is

\[
\gamma=\frac{\zeta(3)}8h^3.
\]

Suppose the exact planar measure satisfies (4) and has the logarithmic-window approximation

\[
d\mu_h=d\mu_0+
\frac{\zeta(3)}8h^3d\mu_1+
\text{a remainder satisfying (7) with }p=3.
\tag{9}
\]

Then (8) proves

\[
C_h''=C_\infty''+\gamma C_1''+o(\gamma)
\quad\text{locally uniformly on }S.
\tag{10}
\]

Identifying the undifferentiated expansion additionally requires the corresponding two integration constants at one strip point. Those constants are irrelevant to the existence of holomorphic continuation; they cannot cancel a bounce singularity of the derivative. No frequency-dependent redefinition of the original observable has been made.

The computed formal coefficient satisfies

\[
\delta^7 C_1(z_b-i\delta)\longrightarrow
-\frac{975\sqrt3}{8\pi}.
\]

Equation (10), if its hypotheses were proved for SYM, would identify that formal coefficient in the exact strip expansion modulo an affine function. It still would not imply that the complete finite-coupling response is singular near \(z_b\). The [growth obstruction](polynomial-growth-obstruction.md) explains which additional off-strip coupling bound would be needed for such an argument.

## Remaining dynamical input

The ultraviolet part of the interchange problem is reduced to a fixed Euclidean three-frequency bound and a logarithmic-frequency perturbative estimate. The latter is parametrically below both the first string mass scale and the inner curvature-breakdown scale at strong coupling. That separation makes an effective-field-theory estimate plausible, but it is not its proof.

One must control the actual massive string fields, their couplings and thermal background, and any contribution not represented by a finite derivative action. Fixed-frequency perturbative coefficients alone do not give a uniform estimate on a growing logarithmic interval. A formal low-curvature series also does not prove the bound (4) for the exact Euclidean response.

The [Euclidean-data transfer theorem](euclidean-strip-transfer.md) addresses a complementary leading-limit question: convergence at all fixed Matsubara frequencies, with positivity and contact removal, can determine the leading derivative response on the strip. It must not be confused with the finite-order estimate (7). Pointwise asymptotic data at discrete frequencies do not by themselves supply that estimate or a Gevrey remainder theorem.

The subsequent [thermal contour theorem](vertical-frequency-transfer.md) gives an alternative sufficient hypothesis: a polynomially controlled response remainder on a logarithmic segment of one vertical complex-frequency line. Its exact contour formula avoids requiring total-variation control of the real spectral difference. Both formulations retain the fixed positive window for the rest of the spectrum or contour.
