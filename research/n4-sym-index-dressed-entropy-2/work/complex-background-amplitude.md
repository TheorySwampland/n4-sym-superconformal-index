# Complete stable bath with a complex first background

Date: 2026-10-28. Thirteenth analytic batch. Status: a complete signed Gaussian amplitude with independent complex first-source slots is proved, including a quantitative complex neighborhood whose admissible imaginary cost is of order \(1/\Lambda\) for the circular bath used by the actual neutral-prefix reconstruction. The original higher modes, Gaussian end cycles, and finite-rank integration order are retained. The subsequent macroscopic charge or insertion extraction is a separate step. New derivations await independent review.

The unit entry and twelfth continuation were reread. This companion was developed in coordination with the actual neutral-band route. It extends the central-source and complete Gaussian construction of [mixed-strength-cycle.md](mixed-strength-cycle.md); it does not replace the actual neutral insertion by a different filter. The Markdown style skill is applied. No scan, independent review, report edit, or commit was performed.

## Exact model and parameter

Let \(\beta_m\), \(m\ge2\), range over a compact geometric source family with

\[
|\beta_m|\le C r^m,\quad r<1,\qquad
\operatorname{Re}\beta_m<1\quad(m\ge2).
\tag{1}
\]

Compactness and the geometric tail make the stable margin uniform after fixing this family. The condition \(\kappa(\beta_m)<1\) is not imposed. Define the entire finite-rank integral

\[
J_N(z_+,z_-;\beta)=
\int_{U(N)}
\exp\left[
N(z_+p_1+z_-p_{-1})
+\sum_{m\ge2}\frac{\beta_m}{m}p_mp_{-m}
\right]dU.
\tag{2}
\]

The two first-source slots are independent complex parameters. Write

\[
v=\frac{z_++\overline{z_-}}2,\qquad
w=\frac{z_+-\overline{z_-}}{2i}.
\tag{3}
\]

Thus \(z_+=v+iw\), \(z_-=\overline v+i\overline w\), and

\[
\operatorname{Re}(z_+z_-)=|v|^2-|w|^2.
\tag{4}
\]

Assume a fixed positive first-background margin

\[
2|v|\le1-\gamma,\qquad \gamma>0.
\tag{5}
\]

The theorem below evaluates (2) on a complete complex neighborhood of the real-source family \(w=0\):

\[
\boxed{
J_N(z_+,z_-;\beta)=
e^{N^2z_+z_-}\prod_{m\ge2}(1-\beta_m)^{-1}
\{1+O(e^{-cN})\}.
}
\tag{6}
\]

Uniformity and a sufficient explicit neighborhood are given below. In particular, the entire higher bath is integrated, rather than being replaced by a conditioned central field.

## Complete optimal Gaussian cycle

For every sufficiently large mode, leave the original standard Gaussian plane unrotated; its source already has \(|\beta_m|\le1/4\). In the finite head use

\[
\omega_m=\frac{\overline{2-\beta_m}}{|2-\beta_m|},
\qquad
\lambda_m=\sqrt{\frac{\omega_m\beta_m}{m}},
\tag{7}
\]

and put \(\omega_m=1\), \(\lambda_m=\sqrt{\beta_m/m}\) in the tail. Each head rotation has \(\operatorname{Re}\omega_m>0\), and its path from the original plane stays in the right half-plane. The exact Gaussian identity gives

\[
J_N=
\int T_N\left(
Nz_+,Nz_-;\
\lambda_mZ_m,\lambda_m\overline Z_m\ (m\ge2)
\right)
\prod_{m\ge2}\frac{\omega_m}{\pi}
e^{-\omega_m|Z_m|^2}d^2Z_m.
\tag{8}
\]

At fixed rank every connecting end cap vanishes: the Gaussian has a positive real quadratic coefficient and the Toeplitz source has only linear radial growth. The finite number of rotations is exact. The complete tail passes to the limit by geometric uniform integrability, before the rank limit. A zero \(\beta_m\) is a collapsing even plane, with no singular normalization or crossing current.

For the head define

\[
Q_m=
\operatorname{Re}\omega_m-m(\operatorname{Re}\lambda_m)^2
=\frac{|2-\beta_m|-|\beta_m|}{2}>0.
\tag{9}
\]

In the tail \(Q_m=1-\kappa(\beta_m)\ge3/4\). The completed central precision is

\[
A_m=\omega_m(1-\beta_m),\qquad
\operatorname{Re}A_m
=Q_m+m(\operatorname{Im}\lambda_m)^2\ge Q_m.
\tag{10}
\]

Only finitely many \(Q_m\) differ substantially from one. All Gaussian normalization products used below are therefore finite and uniform on a fixed compact source family.

## Explicit central Toeplitz estimate

Choose \(\sigma>0\) with \(re^{2\sigma}<1\). For a fixed \(0<s<\sigma\), put

\[
C_{\sigma,s}=
\left(\sum_{m\ge2}\frac{e^{-2(\sigma-s)m}}m\right)^{1/2},
\qquad
\mathcal A_\beta(Z)^2=
\sum_{m\ge2}e^{2\sigma m}|\beta_m||Z_m|^2.
\tag{11}
\]

Choose \(s\) small enough that

\[
(1-\gamma)\sinh s\le(1-\gamma/2)s.
\tag{12}
\]

A sufficient central radius and first-slot neighborhood are

\[
0<\rho\le\frac{\gamma s}{16C_{\sigma,s}},
\qquad
|w|\le\frac{\gamma s}{16\cosh s}.
\tag{13}
\]

On \(\mathcal A_\beta(Z)\le\rho N\), the exact Toeplitz normalization has

\[
T_N=
\exp\left[
N^2z_+z_-+\sum_{m\ge2}\omega_m\beta_m|Z_m|^2
\right]\{1+O(e^{-c_0N})\}.
\tag{14}
\]

Here is the explicit circle separation behind this central statement. For the normalized symbol's two Hankel factors, use the circles \(|\zeta|=e^s\) and \(e^{-s}\). The first-source contribution to either exponential modulus is at most

\[
N\{2|v|\sinh s+2|w|\cosh s\}.
\]

For the complete higher source, Cauchy–Schwarz gives

\[
\sum_{m\ge2}
\frac{|\lambda_mZ_m|}{N}e^{ms}
\le C_{\sigma,s}\frac{\mathcal A_\beta(Z)}N.
\]

Thus the modulus exponent on either circle is at most

\[
N\{(1-\gamma/2)s+2|w|\cosh s
+2C_{\sigma,s}\rho\}
\le N(1-\gamma/4)s.
\tag{15}
\]

Every Fourier tail index beginning at \(N\) then gains a fixed factor \(e^{-\gamma sN/4}\). The exact Hankel-tail determinant formula gives (14), including its trace-norm remainder. This proof retains every higher Fourier coefficient. In particular the central radius \(\rho\) can be fixed independently of the magnitude of \(\beta\); the corresponding field event in (11) adapts to that magnitude.

## Complete noncentral comparison

The full real-source Schur bound, on every Gaussian field configuration, is

\[
|T_N|\le
\exp\left[
N^2|v|^2+
\sum_{m\ge2}m(\operatorname{Re}\lambda_m)^2|Z_m|^2
\right].
\tag{16}
\]

The first mode and the higher bath have different Fourier degrees, so their quadratic Schur terms have no cross term. Combining (16) with the actual Gaussian in (8) leaves precisions \(Q_m\). Relative to the signed branch in (6), the **entire** first-background comparison cost is exactly \(N^2|w|^2\), by (4).

Define the spectral ratios

\[
L_m=\frac{e^{2\sigma m}|\beta_m|}{Q_m},\qquad
L_{\max}=\sup_{m\ge2}L_m<\infty,\qquad
L_\Sigma=\sum_{m\ge2}L_m<\infty.
\tag{17}
\]

If the source is identically zero, (6) follows directly from (14) with no Gaussian complement. Otherwise take

\[
\tau=\frac1{2L_{\max}},\qquad
d=\tau\rho^2=\frac{\rho^2}{2L_{\max}}.
\tag{18}
\]

For the normalized positive Gaussian of precision \(Q_m\),

\[
\mathbb E_Q e^{\tau\mathcal A_\beta^2}
=\prod_{m\ge2}(1-\tau L_m)^{-1}
\le e^{2\tau L_\Sigma}<\infty.
\tag{19}
\]

It follows that the complete actual noncentral integral satisfies the relative bound

\[
\boxed{
\left|\frac{J_N^{\,\mathcal A_\beta>\rho N}}
{e^{N^2z_+z_-}\prod_{m\ge2}(1-\beta_m)^{-1}}\right|
\le C_\beta
\exp[N^2\{|w|^2-d\}].
}
\tag{20}
\]

The constant contains the finite comparison of Gaussian normalizations and (19). It is uniform on a fixed compact parameter family. Every field outside the central ball is included in (20).

The completed central Gaussian has precision \(A_m\). Its total complex mass supplies exactly \(\prod_m(1-\beta_m)^{-1}\), and its absolute complement has the same type of Gaussian tail because \(\operatorname{Re}A_m\ge Q_m\). Integrating (14) on the entire central ball and then adding (20) proves (6), provided

\[
\boxed{|w|^2\le d/2}
\tag{21}
\]

together with (5) and (13). Its full relative error can be stated as
\(O(C_\beta e^{-c_0N})+O(C_\beta e^{-dN^2/2})\).
For every fixed admissible source family this is \(O(e^{-cN})\) through all integer ranks. This is a completed signed amplitude, not a formal central-saddle evaluation.

## The actual circular bath has loss of order \(1/\Lambda\)

For the neutral-prefix reconstruction, the higher source is

\[
\beta_m(\zeta)=f_m-a_m(1-\zeta),\qquad
a_m=\Lambda\mathfrak q^m,\qquad m\ge2,
\]
\[
|\zeta|=R_\zeta=1-c/a_1,\qquad
0<c<e_0/2,\qquad a_1=\Lambda\mathfrak q.
\tag{22}
\]

Keep a fixed compact physical phase family satisfying

\[
\operatorname{Re}f_1-1\ge e_0>0,\qquad
\operatorname{Re}f_m\le1-\eta_0\quad(m\ge2),
\qquad |f_m|\le C_fr_f^m.
\tag{23}
\]

All constants and \(\mathfrak q\), with \(r_f<\mathfrak q<1\), are fixed before \(\Lambda\) is made sufficiently large. Write \(\zeta=R_\zeta e^{i\theta}\) and \(d_m=1-\operatorname{Re}\beta_m\). Then

\[
d_m\ge\eta_0+a_m(1-R_\zeta\cos\theta)>0.
\tag{24}
\]

For an optimal head mode, rationalizing (9) gives

\[
\frac{|\beta_m|}{Q_m}
=\frac{|\beta_m|(|2-\beta_m|+|\beta_m|)}{2d_m}
\le\frac{|\beta_m|+|\beta_m|^2}{d_m}.
\tag{25}
\]

The circular geometry, rather than the rough bound \(|\beta_m|=O(\Lambda\mathfrak q^m)\) alone, controls the right side. Put \(h=1-\zeta\). Since \(R_\zeta\le1\),

\[
|h|^2=1+R_\zeta^2-2R_\zeta\cos\theta
\le2(1-R_\zeta\cos\theta)=2\operatorname{Re}h.
\tag{26}
\]

Consequently

\[
\frac{|\beta_m|}{d_m}
\le\frac{|f_m|}{\eta_0}+\frac{2a_m}{\eta_0},
\]
\[
\frac{|\beta_m|^2}{d_m}
\le\frac{2|f_m|^2}{\eta_0}
+\frac{2a_m^2|h|^2}{d_m}
\le\frac{2|f_m|^2}{\eta_0}+4a_m.
\tag{27}
\]

Choose \(\sigma>0\) with \(e^{2\sigma}\mathfrak q<1\). Equations (25)–(27), and the simpler \(Q_m\ge3/4\) estimate in any unrotated geometric tail, give constants independent of \(\Lambda\) and \(\theta\) such that

\[
\boxed{
L_{\max}\le C_1(1+\Lambda),\qquad
L_\Sigma\le C_2(1+\Lambda).
}
\tag{28}
\]

The first-source margin (5) and \(\rho\) in (13) remain fixed. Therefore the admissible complete Gaussian loss can be chosen as

\[
\boxed{d_\Lambda=\frac{\rho^2}{2C_1(1+\Lambda)}.}
\tag{29}
\]

In particular, if the reconstruction's independent first-source slots satisfy a uniform \(|w|^2\le C_3/\Lambda^2\), then (21) holds for every sufficiently large fixed \(\Lambda\). Condition (13) also holds eventually. The full amplitude (6) is then uniform on the **entire** circle (22), including its first-source complex normal neighborhood. It is not restricted to \(\zeta=R_\zeta\) or to a small arc.

The normalizing constants may depend on the fixed chosen \(\Lambda\); this causes no rank-rate loss because \(\Lambda\) is fixed before \(N\to\infty\). The proof does not exchange those limits. The quantitative loss (29) is the point needed to compare a normal cost of order \(\Lambda^{-2}\) with a complete bath tail of order \(\Lambda^{-1}\).

## Interface and scope

The original physical singlet factor can be restored exactly after (6). The theorem estimates the complete higher bath with its actual complex normal source, so no original radial mask or contact subset is transported onto a new contour.

As in the existing auxiliary construction, applying this U integral to the original SU model uses its original common-rotation average. No unaveraged conditional SU source is identified with (2).

For a macroscopic first-source moment or a neutral-prefix resummation, the exact Cauchy extraction still has to use the proved normal neighborhood, retain its outer and return pieces, and compare the relative error at the required scale. Equation (6) alone is not permission to differentiate a relative error through an arbitrary order growing like \(N^2\). The separate prefix route owns that extraction and the exact identification with its original finite band.
