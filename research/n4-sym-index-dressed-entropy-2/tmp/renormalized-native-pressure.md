# Renormalized canonical contact and its variation

Date: 2026-10-28. Fourteenth analytic batch, starting at 937bbcf. Status: an exact scalar-first canonical contact interface, and two integrated obstructions to an absolute estimate of the assigned renormalized current. The complete Gaussian-averaged, scalar-matched contact density has positive quadratic growth in its contact order even with both Cauchy factors retained. Its full \(L^1\) contact sum diverges. The original diffuse gauge-variation barrier also survives the same subtraction. **No improved signed rate for \(U_N\) is established.** The contact-order limit below is not the physical rank limit. New derivations await independent review.

The complete [entry](../ENTRY.md) and [fourteenth coordination](fourteenth-coordination.md) were reread. The [preceding maximizing-root theorem](../work/maximizing-root-pressure.md), including \(U_N\), its zero-pressure reference, and its full normal-contour transfer, is an input. The [signed-boundary companion](renormalized-signed-pressure.md) supplies the new uniform regular Gaussian precision and its first covariance certificate; those certificates are not rerun here. The complete diffuse barrier is imported from [finite-density-anchor.md](../work/finite-density-anchor.md) at its recorded status. No child was delegated, old-unit source read, old record edited, numerical scan performed, shared report modified, or commit made. The Markdown style skill is applied.

The canonical thermal-fermion identity used below is consistent with the unshifted periodic-Schur formula of [Betea–Bouttier, equations (3.12), (3.15), and (4.5)](https://arxiv.org/html/1807.09022v2#S3). The direct derivation below keeps charge zero throughout. In particular, a shift-mixed determinantal process is not substituted for the canonical observable.

## Source and assigned current

Keep all original modes on the maximizing physical family:
\[
\zeta=e^{2\pi i/5},\qquad
\beta=\frac{\pi}{\sqrt{15}},\qquad
p=e^{-\beta-i\pi/5},\qquad u=v=\zeta^2p,
\]
\[
x=\zeta e^{-\delta},\qquad q=e^{-\delta}p=xuv/p,\qquad \delta>0,
\]
\[
f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,\qquad
1-h_m=\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{1}
\]
Write
\[
G=\sum_{m\ge1}\frac{g_m}{m},\qquad
D_N=\frac{(x;x)_N}{1-x},\qquad
B_h=\prod_{m\ge1}(1-h_m)^{-1},\qquad A=e^{-G}B_h.
\]
The assigned complete remainder is
\[
U_N=I_N-\frac{A}{D_N}.
\tag{2}
\]
Its definition is unchanged. Both Hardy crossings and the original special-unitary subtraction remain in the equivalent canonical native formula from the preceding batch.

For a complete linear field put
\[
Z_N(t^+,t^-;x)
=\int_{U(N)}
\exp\left[
\sum_{m\ge1}\frac{x^m}{m}p_mp_{-m}
+\sum_{m\ge1}(t_m^+p_m+t_m^-p_{-m})
\right]dU,
\]
\[
\mathcal H_N=(x;x)_N Z_N,\qquad
Q_x(t)=\sum_{m\ge1}\frac{m t_m^+t_m^-}{1-x^m}.
\tag{3}
\]
The original source is recovered with the same square root in the two slots,
\[
t_m^+=\sqrt{g_m/m}\,Z_m,\qquad
t_m^-=\sqrt{g_m/m}\,\overline Z_m.
\]
Thus \(Q_x=\sum_m h_m|Z_m|^2\).

The signed-boundary companion proves a fixed inward neighborhood on which
\[
\operatorname{Re}(1-h_m)\ge\frac15
\quad\text{for every }m,
\tag{4}
\]
with a complete geometric tail. The normalized all-mode complex Gaussian
\[
d\nu_h=\prod_{m\ge1}\frac{1-h_m}{\pi}
e^{-(1-h_m)|Z_m|^2}d^2Z_m
\]
has uniformly bounded total variation there. Its expectation is denoted by \(\mathbb E_h\). At every fixed canonical rank, the exact identity is
\[
D_NU_N
=A\,\mathbb E_h\{e^{-Q_x}\mathcal H_N-1\}.
\tag{5}
\]
The finite-section Gaussian identity and the complete linear-field majorant justify (5) before taking a rank limit. Equation (4) controls the integration weight. It does not bound the finite-rank expression inside (5).

## Canonical gap with no auxiliary charge averaging

Let \(\rho^\pm\) be the Schur specializations defined by
\(p_m(\rho^\pm)=m t_m^\pm\). Expanding the scalar Cauchy kernel and using Haar orthogonality gives directly
\[
Z_N
=\sum_{\lambda\subset\mu,\ \ell(\mu)\le N}
x^{|\lambda|}
s_{\mu/\lambda}(\rho^+)\,
s_{\mu/\lambda}(\rho^-).
\tag{6}
\]
At fixed fields this is absolutely convergent in the strict inward chamber. The unrestricted sum is evaluated by the oscillator trace:
\[
Z_\infty
=\frac{e^{Q_x}}{(x;x)_\infty}.
\tag{7}
\]
Transposing both partitions replaces \(t_m^\pm\) by
\((-1)^{m-1}t_m^\pm\), turns the restriction into \(\mu_1\le N\), and leaves \(Q_x\) unchanged. Define its normalized, possibly complex gap by
\[
\mathcal G_N(t;x)=Z_N/Z_\infty.
\]
The scalar gap is
\[
\mathcal G_N^0(x)
=\frac{(x;x)_\infty}{(x;x)_N}.
\]
Consequently
\[
\boxed{
e^{-Q_x}\mathcal H_N
=\frac{\mathcal G_N}{\mathcal G_N^0},
\qquad
U_N=\frac{A}{D_N}\,
\mathbb E_h\left\{\frac{\mathcal G_N}{\mathcal G_N^0}-1\right\}.
}
\tag{8}
\]
The canonical charge remains zero in (6)–(8). The inverse scalar gap in (8) retains its genuine Euler-product cost at the fixed normal scale; it is not declared subquadratic.

Here is a useful explicit form of each contact order of this canonical gap. Use
\[
\mathsf C(z,w)=\frac{\sqrt{w/z}}{1-w/z},
\qquad
\mathcal A_m=\sum_{i=1}^{\ell}(z_i^m-w_i^m),\qquad
\mathcal B_m=\sum_{i=1}^{\ell}(z_i^{-m}-w_i^{-m}).
\tag{9}
\]
The square roots use consistent local branches; their product is single-valued in the final squared determinant and monomial below. Choose circles with
\[
|w|<|z|<|x|^{-1}|w|.
\tag{10}
\]
Normal-ordered canonical fermion correlations have the exact form
\[
\boxed{
\mathcal C_{\ell,x}(\mathbf z,\mathbf w)
=\det[\mathsf C(z_i,w_j)]_{i,j=1}^{\ell}
\exp\left[
-\sum_{m\ge1}\frac{x^m}{m(1-x^m)}
\mathcal A_m\mathcal B_m
\right].
}
\tag{11}
\]
One way to derive (11) is to bosonize the normal-ordered product. Its vacuum expectation is the displayed Cauchy determinant. In each positive oscillator mode, the normalized thermal trace contributes its occupation \(x^m/(1-x^m)\) times the product of the two total vertex coefficients, namely \(-\mathcal A_m\mathcal B_m/m\). Charge zero gives no additional theta factor. Summing the geometric oscillator trace proves (11) on (10), then normal convergence restores every mode.

The source multiplier at this boundary is
\[
\mathcal F(z)
=\exp\left[
\sum_{m\ge1}\frac{t_m^+z^m-t_m^-z^{-m}}{1-x^m}
\right].
\tag{12}
\]
It multiplies (11) by \(\prod_i\mathcal F(z_i)/\mathcal F(w_i)\). After partition transposition the individual time coefficients acquire the signs stated above, but their Gaussian products and all formulas after Gaussian integration below are unchanged.

For the particle tail \(k=N+1/2,N+3/2,\ldots\), the exact level sum is
\[
\sum_{k\ge N+1/2}(w/z)^k=(w/z)^N\mathsf C(z,w).
\tag{13}
\]
The factorial correlation vanishes at repeated levels. Summing the tail levels and antisymmetrizing their \(w\)-slots therefore supplies a second Cauchy determinant and a factor \(1/\ell!\). Together with the inclusion-exclusion factor, the conditional order-\(\ell\) gap term has the normalized angular density
\[
\frac{(-1)^\ell}{(\ell!)^2}
\left(\prod_{i=1}^{\ell}(w_i/z_i)^N\right)
\det[\mathsf C(z_i,w_j)]^2
\exp\left[-\sum_{m\ge1}\frac{x^m}{m(1-x^m)}
\mathcal A_m\mathcal B_m\right]
\prod_i\frac{\mathcal F(z_i)}{\mathcal F(w_i)}.
\tag{14}
\]
All tail levels have been summed in (13). This is the canonical charge-zero formula, rather than a determinant obtained after charge mixing. Common \(z\)- and \(w\)-circles in (10) are valid after normal ordering the factorial correlation; slight distinct-radius deformations give the same integrated term.

For fixed fields, the gap expansion is justified by the absolutely convergent partition sum. Cauchy–Schwarz bounds the sum of absolute skew-Schur products by the two positive conjugate-specialization oscillator traces. The number of particles in the positive tail is at most a constant times \(\sqrt{|\mu|}\). Its factorial generating function is therefore bounded by \(C_\epsilon e^{\epsilon|\mu|}\). Choose a sufficiently small fixed \(\epsilon>0\); this factor is absorbed by replacing \(|x|\) with \(|x|e^\epsilon<1\) and making a small homogeneous enlargement of the two analytic field specializations. The same oscillator majorants stay finite. This argument is conditional on the fields. It does not justify exchanging the entire contact-order sum with the Gaussian average.

## The complete Gaussian-averaged contact density

For each fixed contact order \(\ell\), all Gaussian planes in (14) may be integrated. Define
\[
C_m(x)=\frac{h_m}{m(1-h_m)(1-x^m)}.
\]
The complete Wick identity is
\[
\mathbb E_h\prod_i\frac{\mathcal F(z_i)}{\mathcal F(w_i)}
=\exp\left[-\sum_{m\ge1}C_m\mathcal A_m\mathcal B_m\right].
\tag{15}
\]
The companion proves that this covariance series is uniformly normally convergent on a fixed ratio annulus near the maximizing root. In particular,
\[
C_{5k}(x)=\frac{p^{5k}}{5k(1-p^{5k})}
\tag{16}
\]
exactly on the whole maximizing radial family. The fifth-multiple response is retained, even though the corresponding \(h_{5k}\) tends to zero.

Combining (11) and (15) gives the exact elementary simplification
\[
\frac{x^m}{m(1-x^m)}+C_m
=\frac{f_m}{m(1-f_m)}=:\chi_m.
\tag{17}
\]
Thus, apart from the sign and factorial in (14), the fully averaged contact density is
\[
\boxed{
\mathcal W_{N,\ell}^{f}(\mathbf z,\mathbf w)
=\left(\prod_i(w_i/z_i)^N\right)
\det[\mathsf C(z_i,w_j)]^2
\exp\left[-\sum_{m\ge1}\chi_m\mathcal A_m\mathcal B_m\right].
}
\tag{18}
\]
Its scalar counterpart \(\mathcal W_{N,\ell}^{\rm sc}\) is obtained by replacing \(\chi_m\) with \(x^m/[m(1-x^m)]\). The actual scalar-matched fixed-order contact in (8) therefore has density
\[
\boxed{
\mathcal W_{N,\ell}^{\rm ren}
=\mathcal W_{N,\ell}^{f}
-\mathcal W_{N,\ell}^{\rm sc}.
}
\tag{19}
\]
Every physical mode and both Cauchy factors are present. Equations (18)–(19) do not interchange an infinite contact sum with a Gaussian average: they evaluate one fixed complete contact order at a time. This distinction matters below.

The direct full-Laurent conjugator of \(M_wD_x\) has an extra \(x^m\) in its negative slot. It is not (12). Replacing (12) by that conjugator would change (15), (17), and the actual canonical gap density.

## Positive integrated variation of the full contact

The companion supplies
\[
\operatorname{Re}C_1(\zeta)<-\frac7{10}.
\]
Since \(\operatorname{Re}(1/(1-\zeta))=1/2\), the exact identity
\[
\frac1{1-f_1}=\frac1{1-x}+C_1
\]
implies
\[
\boxed{
-\operatorname{Re}\frac1{1-f_1(\zeta)}>\frac15.
}
\tag{20}
\]
This is a sign of the complete contact precision after both free Cauchy factors have been accounted for.

Take the legal circles
\[
R=e^{\delta/4},\qquad S=e^{-\delta/4},\qquad
z_i=Re^{i\theta_i},\qquad w_i=Se^{i\phi_i},\qquad
r=S/R=e^{-\delta/2}.
\tag{21}
\]
Use independent angle densities
\[
\rho_+(\theta)=1+a\cos\theta,\qquad
\rho_-(\phi)=1-a\cos\phi,\qquad a=\frac12,
\tag{22}
\]
with respect to normalized circle measure. They are bounded above and away from zero. Their only nonzero nonconstant Fourier coefficients are
\(\mu_{+,1}=a/2\) and \(\mu_{-,1}=-a/2\).

The ordinary Cauchy product identity evaluates its product-measure logarithmic energy. One determinant in (18) has radial quadratic constant \(\frac12\ell^2\log r\). Its two within-list Vandermonde terms and its cross denominator give the quadratic angular expectation
\[
-\frac{a^2}{4}(1+r)\ell^2+O(\ell).
\]
The two determinants therefore contribute
\[
\left[\log r-\frac{a^2}{2}(1+r)\right]\ell^2+O(\ell).
\tag{23}
\]
The external monomial in (18) contributes \(N\ell\log r\), which is linear in the contact order at fixed \(N,\delta\).

For the full exponential in (18),
\[
\mathbb E(\mathcal A_1\mathcal B_1)
=\frac{a^2}{4}(2+r+r^{-1})\ell^2
+\left(2-\frac{a^2}{2}\right)\ell,
\]
\[
\mathbb E(\mathcal A_m\mathcal B_m)=2\ell
\quad(m\ge2).
\tag{24}
\]
In particular, the resonant finite-sample fluctuations are **not** discarded. Every higher mode contributes its exact diagonal term in (24), even though its off-diagonal trial moment vanishes.

Combining (23)–(24), the quadratic contact energy is
\[
\mathcal E(\delta)
=\log r-\frac{a^2}{2}(1+r)
-\frac{a^2}{4}(2+r+r^{-1})\operatorname{Re}\chi_1.
\tag{25}
\]
It is continuous at zero, and (20) gives
\[
\lim_{\delta\downarrow0}\mathcal E(\delta)
=-a^2\operatorname{Re}\frac1{1-f_1(\zeta)}
>\frac1{20}.
\]
Hence, on a fixed sufficiently small inward interval,
\[
\mathcal E(\delta)>\frac1{40}.
\tag{26}
\]

For clarity, the complete diagonal cost in (24) can be large. Equation (17) and normal convergence of \(\sum C_m\) give
\[
\sum_{m\ge1}\chi_m
=-\log(x;x)_\infty+\sum_{m\ge1}C_m.
\]
Using the already established fifth-root Euler asymptotic,
\[
2\operatorname{Re}\sum_{m\ge1}\chi_m
=\frac{\pi^2}{75\delta}
+O\bigl(\log(1/\delta)+1\bigr).
\tag{27}
\]
Thus the negative thermal diagonal contribution is of order \(\ell/\delta\). It is retained in the bound below. In particular, it cannot be treated as negligible for \(\ell\) proportional to the physical rank when \(\delta\) is proportional to \(N^{-2}\).

Let \(\mathcal T_{N,\ell}^{f}(\delta)\) be the angular \(L^1\) integral of (18), including \(1/(\ell!)^2\). Jensen's inequality with (22), the exact expectations above, and the \(O(\ell)\) entropy cost of the trial density give
\[
\boxed{
\log\mathcal T_{N,\ell}^{f}(\delta)
\ge
\frac{\ell^2}{40}
-\frac{\pi^2}{75\delta}\ell
-2\ell\log(\ell+1)
-O\!\left(
\ell\log(1/\delta)+N\delta\ell+\ell
\right).
}
\tag{28}
\]
The constants are uniform for sufficiently small positive \(\delta\). No finite-mode approximation was used in (24) or (27).

The same positive quadratic contact rate survives the actual subtraction (19). To see this without requiring a global upper bound on the scalar density, write
\[
\mathcal S_\ell
=-\operatorname{Re}\sum_m C_m\mathcal A_m\mathcal B_m.
\]
Under (22), its quadratic mean tends at \(\delta=0\) to
\(-a^2\operatorname{Re}C_1>7/40\). The complete covariance is a bounded smooth kernel, uniformly in the small inward regulator. Changing one angle changes \(\mathcal S_\ell\) by at most \(C\ell\). The bounded-difference estimate consequently gives
\[
\Pr\{\mathcal S_\ell<\ell^2/10\}\le e^{-c\ell}
\tag{29}
\]
for all sufficiently large \(\ell\) at each fixed sufficiently small \(\delta\). On the complementary event,
\[
|\mathcal W_{N,\ell}^{\rm ren}|
=|\mathcal W_{N,\ell}^{f}|
\left|1-e^{\sum_m C_m\mathcal A_m\mathcal B_m}\right|
\ge(1-e^{-\ell^2/10})|\mathcal W_{N,\ell}^{f}|.
\]
Conditioning Jensen's inequality on this event changes its quadratic limit by zero. Indeed the logarithm of a circular distance has finite second moment under (22), and the remaining complete kernels are bounded at fixed \(\delta\); Cauchy–Schwarz and (29) bound the conditioning error by \(O_{N,\delta}(\ell^2e^{-c\ell/2})\). This keeps the resonant terms of (27) as well.

If \(\mathcal T_{N,\ell}^{\rm ren}\) is the \(L^1\) integral of the actual density (19), including its factorial, the resulting precise order-of-limits statement is
\[
\boxed{
\liminf_{\ell\to\infty}
\frac1{\ell^2}\log\mathcal T_{N,\ell}^{\rm ren}(\delta)
\ge\mathcal E(\delta)>\frac1{40}
}
\tag{30}
\]
for every fixed original rank \(N\) and every sufficiently small fixed inward \(\delta>0\).

Thus the full sum of these contact \(L^1\) norms diverges after the complete Gaussian average, even after the scalar contact has been matched. The original conditional gap is still well defined. What fails is absolute summation of its Gaussian-averaged contour densities. Signed contour integration or complete contact summation must supply further cancellation before a usable estimate can result.

For any fixed \(\tau>0\), every \(\delta\in[\tau/N^2,2\tau/N^2]\) lies in the interval of (30) once \(N\) is sufficiently large. This does **not** turn (30) into a signed physical \(N^2\)-pressure lower bound. In (30), the contact order tends to infinity at fixed \(N,\delta\); the linear coefficient in (28) grows as \(1/\delta\). The thermal diagonal term, the signed contour integrals, and the sum of contact orders remain necessary in the physical rank limit.

## The renormalized gauge variation still exceeds the target

A separate exact observation applies directly to the original gauge cycle. Let
\[
\mathcal K_x(U)
=\exp\left[\sum_{m\ge1}\frac{x^m}{m}|p_m(U)|^2\right],
\qquad
R_N(U)=\sum_{m\ge1}\frac{g_m}{m}|p_m(U)|^2.
\]
The same assigned remainder has the full common-cycle integrand
\[
\boxed{
U_N=(1-x)e^{-G}\int_{U(N)}
\mathcal K_x(U)\{e^{R_N(U)}-B_h\}\,dU.
}
\tag{31}
\]
The normalized \(U(N)\) integral restores the original \(SU(N)\) value by common-phase invariance; the displayed prefactor includes its full subtraction.

On the fixed normal interval, the complete scalar comparison has only subquadratic gauge variation:
\[
|(1-x)e^{-G}B_h|
\int_{U(N)}|\mathcal K_x|\,dU
\le C_\tau\,(e^{-\delta};e^{-\delta})_N^{-1}
=e^{O_\tau(N\log N)}.
\tag{32}
\]
This uses only \(\operatorname{Re}x^m\le |x|^m\) and the exact positive scalar integral. It is uniform for \(\delta\in[\tau/N^2,2\tau/N^2]\).

The inherited diffuse theorem applies to the maximizing family by complex conjugation. On its actual rotation-invariant diffuse event \(\mathcal D_N\), the original complete integrand has variation lower rate
\[
E_2>P_0+\frac{209}{1000},
\qquad P_0=\frac{3\beta}{2}.
\tag{33}
\]
The reverse triangle inequality on \(\mathcal D_N\), together with (32), proves for the renormalized integrand in (31)
\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\int_{\mathcal D_N}
\left|(1-x)e^{-G}\mathcal K_x
(e^{R_N}-B_h)\right|dU
\ge E_2>P_0+\frac{209}{1000}.
}
\tag{34}
\]
The existing source estimates make this uniform on any fixed compact interval of the normal parameter. The old witness and certificate have not been recalculated.

Equation (34) shows that taking gauge moduli before the signed scalar-Cauchy integration cannot close the desired bound for \(U_N\). Equations (28)–(30) go further for the alternative scalar-first route: even after the entire relative Gaussian has been integrated, the full canonical contact density still requires substantial signed cancellation.

## Remaining signed estimate

The positive Gaussian precision is genuine. The resonant boundary covariance is also finite and fully evaluated. Neither fact removes the weighted contact growth, because the actual combined precision in (18) is controlled by \(1/(1-f_m)\), whose first real part is negative at the maximizing point.

The attempted absolute weighted-contact estimate therefore does not improve the inherited complete upper cap below \(7/4\), and it does not evaluate \(U_N\) at \(3\beta/2\) or any other signed rate. The needed estimate must retain the signed canonical contact integral and its entire contact-order completion. The native inverse-kernel identity, all physical modes, and the original coefficient carrier remain unchanged.
