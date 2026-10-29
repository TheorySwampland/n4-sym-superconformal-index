# Complete finite-wall comparison of the scalar residual

Date: 2026-10-28. Fourteenth analytic batch, starting at `937bbcf`. Status: an actual convergent all-field upper comparison for the complete signed residual, including the unstable physical phase region. The optimized comparison has exactly the old real-energy pressure loss at the scalar boundary. It gives no smaller original entropy ceiling and no evaluated signed rate. The new derivation awaits independent review.

The full [entry](../ENTRY.md) and [coordination](../tmp/fourteenth-coordination.md) were read. The Markdown style skill is applied. No numerical scan, independent review, source cutoff in the final current, report edit, commit, or delegation was performed.

## Result and complete current

Keep the entire physical source

\[
q=xuv/p,\qquad f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,
\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{1}
\]

The complete original carrier is the already established difference

\[
U_N=I_N-\frac{A}{D_N},\qquad
D_N=\prod_{j=2}^N(1-x^j),\qquad
A=e^{-\sum_m g_m/m}\prod_m(1-h_m)^{-1}.
\tag{2}
\]

The reference in (2) has zero original local and fixed-strength complete Gaussian pressure, by [maximizing-root-pressure.md](maximizing-root-pressure.md). Thus all those pressures of \(U_N\) and \(I_N\) agree. The finite-wall identity in [singlet-fermionic-residual.md](singlet-fermionic-residual.md) also identifies \(U_N\) with minus the complete crossing average. Neither inherited identity is rederived here.

The earlier complete-displacement estimate diverged in a Gaussian variable whenever the corresponding physical real energy was positive. The divergence can be removed without a field cutoff. A field-dependent **partial** displacement gives a convergent comparison at every finite rank and every strict physical tuple. Its exact one-mode Gaussian pressure, after an admissible phase rotation, is

\[
\boxed{
\mathcal R_m(\phi)
=\frac{\bigl[|g_m|+\operatorname{Re}(e^{i\phi}g_m)
-\cos\phi\,|1-x^m|^2\bigr]_+}
{2m\cos\phi},\qquad |\phi|<\frac\pi2.
}
\tag{3}
\]

The rotation can be optimized exactly:

\[
\boxed{
\inf_{|\phi|<\pi/2}\mathcal R_m(\phi)
=\frac{\bigl[\operatorname{Re}g_m-|1-x^m|^2/2\bigr]_+}{m}
=\frac{\bigl[\operatorname{Re}(f_m-1)
+(1-|x|^{2m})/2\bigr]_+}{m}.
}
\tag{4}
\]

Consequently the optimized comparison tends to
\([\operatorname{Re}(f_m-1)]_+/m\) on the scalar boundary. This is a precise limitation of the comparison class used here. The finite Gaussian integral is now controlled on the whole unstable region, but its optimized pressure has not acquired a signed cancellation beyond the existing real-energy estimate.

The final bound below concerns the entire current (2), not a selected scalar polynomial layer, a selected residue, or a selected Gaussian field range. Every physical mode and scalar degree is present. Its inability to improve the entropy ceiling is therefore a limitation of the estimate, not an omitted complementary current.

## Conditional trace input

Use the inherited fixed-rank conditional trace on
\(\mathscr H_N=\bigwedge^N\ell^2(\mathbb Z_{\ge0})\):

\[
T_N(x;a,b)
=\operatorname{Tr}_{\mathscr H_N}
\left[x^{\mathcal E_N}e^{B_N(b)}
e^{A_N((1-x^m)a_m)}\right],
\tag{5}
\]

where

\[
A_N(c)=d\Gamma_N\!\left(\sum_{m\ge1}\frac{c_m}{m}S^m\right),
\qquad B_N(b)=A_N(\overline b)^*,
\]
\[
\mathcal E_N=d\Gamma_N(D)-N(N-1)/2,\qquad
De_j=je_j.
\tag{6}
\]

The exact scalar trace norm is

\[
\|x^{\mathcal E_N}\|_1
=Z_N^{\rm sc}(|x|),\qquad
Z_N^{\rm sc}(r)=\prod_{j=1}^N(1-r^j)^{-1}.
\tag{7}
\]

For the standard physical Gaussian realization,
\(a_m=\sqrt{mh_m}Z_m\),
\(b_m=\sqrt{mh_m}\overline Z_m\),

\[
I_N=(1-x)e^{-\sum_mg_m/m}\,\mathbb E T_N.
\tag{8}
\]

The canonical rank has already been fixed in (5). No grand-rank extraction is interchanged with a Gaussian integral.

Two operator facts from the same finite-wall construction are used. For every creation current \(C_N=A_N(c)\),

\[
\|e^{C_N}e^{-C_N^*}\|
\le\exp\!\left(\frac12\sum_m\frac{|c_m|^2}{m}\right).
\tag{9}
\]

Also, on one-particle Hardy space, a coanalytic exponential followed by an analytic exponential is the Toeplitz operator with their product symbol. Its norm is bounded by the supremum modulus of that symbol. Taking its \(N\)-th exterior power gives the corresponding finite-particle norm bound. These facts retain the occupation wall.

## Arbitrary partial displacement

Write \(z_m=x^m\), and choose any creation coefficients \(c_m\). Conjugate (5) by the exponential whose creation coefficients are \(z_mc_m\). Thermal intertwining gives

\[
T_N
=\operatorname{Tr}\left[
x^{\mathcal E_N}e^{A_N(c)}e^{B_N(b)}
e^{A_N((1-z_m)a_m-z_mc_m)}\right].
\tag{10}
\]

Insert \(e^{-A_N(c)^*}e^{A_N(c)^*}\) between the first creation exponential and the lowering exponential. Apply (9) to the first pair, and the Toeplitz symbol bound to the remaining lowering-then-creation pair. This proves the all-field inequality

\[
\boxed{
|T_N|
\le Z_N^{\rm sc}(|x|)
\exp\left[
\frac12\sum_m\frac{|c_m|^2}{m}
+N\sum_m\frac{|(1-z_m)(d_m+c_m)|}{m}
\right],
\qquad
d_m=a_m+\frac{\overline b_m}{1-z_m}.
}
\tag{11}
\]

The second sum is obtained by the triangle inequality on the complete Toeplitz symbol. This is the step that removes correlations among its Fourier phases. No sign claim for the crossing operator is used.

For each fixed field, minimizing the right side of (11) over all complex \(c_m\) reduces to \(c_m=-t_md_m\), with \(0\le t_m\le1\). Indeed the quadratic cost is radial in \(c_m\), and at fixed modulus the distance \(|d_m+c_m|\) is least on the opposite ray. Overshooting \(-d_m\) increases both costs. Thus the partial displacement is the optimal one within (11), including arbitrary field-dependent creation coefficients.

## Rotated Gaussian and exact field-size optimization

Rotate finitely many Gaussian planes by \(\gamma_m=e^{i\phi_m}\), \(|\phi_m|<\pi/2\), and leave all other planes unchanged. On a rotated plane use

\[
a_m=s_m\sqrt{mh_m}\,\gamma_m^{1/2}Z_m,
\qquad
b_m=s_m^{-1}\sqrt{mh_m}\,\gamma_m^{1/2}\overline Z_m,
\]
\[
\frac{\gamma_m}{\pi}e^{-\gamma_m|Z_m|^2}\,d^2Z_m,
\qquad s_m^2=|1-z_m|^{-1}.
\tag{12}
\]

At every fixed rank and strict tuple, the conditional trace has an exponential linear-field bound. The Gaussian rotation is therefore legitimate whenever \(\operatorname{Re}\gamma_m>0\); its end caps vanish. Only the original conditional trace is rotated. The central exponential from the crossing identity is not separately transported through a possible divergent cycle.

Let

\[
\mu_m=\cos\phi_m>0,
\qquad
\mathcal B_m
=\frac{|g_m|+\operatorname{Re}(\gamma_mg_m)}{|1-z_m|^2},
\]
\[
\mathcal C_m
=|1-z_m|\sqrt{\frac{2\mathcal B_m}{m}}.
\tag{13}
\]

Direct expansion of \(d_m\) in (11) gives

\[
\frac{|d_m|^2}{2m}
=\mathcal B_m|Z_m|^2.
\tag{14}
\]

The covariance-preserving rescaling in (12) minimizes this quadratic coefficient; its phase is immaterial. In particular, \(\mathcal B_m\ge0\).

The optimal exponent furnished by (11) for \(|Z_m|=r\) is

\[
F_{N,m}(r)
=\min_{0\le t\le1}
\{t^2\mathcal B_mr^2+N(1-t)\mathcal C_mr\}.
\tag{15}
\]

For \(\mathcal B_m>0\), set
\(r_{0,m}=N\mathcal C_m/(2\mathcal B_m)\). Then

\[
\boxed{
F_{N,m}(r)=
\begin{cases}
\mathcal B_mr^2,&0\le r\le r_{0,m},\\[2mm]
N\mathcal C_mr-\dfrac{N^2\mathcal C_m^2}{4\mathcal B_m},
&r\ge r_{0,m}.
\end{cases}}
\tag{16}
\]

When \(\mathcal B_m=0\), set \(F_{N,m}=0\). In particular
\(F_{N,m}(r)\le N\mathcal C_mr\), so the complete radial Gaussian integral

\[
J_{N,m}=2\int_0^\infty
r\exp[-\mu_mr^2+F_{N,m}(r)]\,dr
\tag{17}
\]

is finite for every field parameter. The old full-displacement divergence is absent. The high-field part \(r\ge r_{0,m}\) remains in (17).

The resulting full-current inequality is

\[
\boxed{
|I_N(X)|
\le |(1-x)e^{-\sum_mg_m/m}|\,
Z_N^{\rm sc}(|x|)\prod_{m\ge1}J_{N,m}.
}
\tag{18}
\]

The infinite product and its uniformity on the scalar-boundary sequence are justified below. This is an inequality for the original signed integral after its complete field integration. It is not an asserted factorization of that signed integral.

## Exact pressure of the comparison

At a fixed strict tuple, put \(r=Nv\) in (17). The maximum of
\(-\mu_mv^2+N^{-2}F_{N,m}(Nv)\) is zero if
\(\mathcal B_m\le\mu_m\). If \(\mathcal B_m>\mu_m\), it lies in the second branch at
\(v=\mathcal C_m/(2\mu_m)\). Therefore

\[
\lim_{N\to\infty}\frac1{N^2}\log J_{N,m}
=\frac{\mathcal C_m^2}{4\mu_m}
\left[1-\frac{\mu_m}{\mathcal B_m}\right]_+,
\tag{19}
\]

with value zero when \(\mathcal B_m=0\). The elementary radial Laplace estimate includes a neighborhood of this maximizer for the lower bound; the piecewise quadratic expression supplies the upper bound. Substituting (13) proves (3).

To optimize the Gaussian phase, write \(g_m=a+ib\) and \(d=|1-z_m|^2\). Before its positive part, the numerator divided by \(\cos\phi\) in (3) is

\[
|g_m|\sqrt{1+v^2}+a-bv-d,
\qquad v=\tan\phi.
\tag{20}
\]

The infimum of the first and third terms is \(|a|\). This follows from the two-dimensional Cauchy inequality, with equality at the corresponding finite \(v\) when \(a\ne0\); the case \(a=0\) follows by a limit. Hence the infimum of (20) is
\(2[a]_+-d\). Taking the positive part proves (4).

Thus the calculation optimizes all covariance-preserving diagonal rescalings, all admissible fixed Gaussian phase rotations, and all field-dependent creation displacements **within the complete symbol bound (11)**. It does not optimize signed Toeplitz estimates, non-diagonal Gaussian cycles, or contour changes retaining the symbol's phase correlations.

## Uniform completion of every physical mode

Take the single original torus

\[
|x|=r_N=e^{-\delta_N},\qquad
\delta_N=1/\log(N+e),\qquad
|u|=|v|=|p|=t\le1/4,\qquad q=xuv/p.
\tag{21}
\]

All phases are unrestricted. The inherited complete source envelope gives
\(|h_m|\le8t^m\). From (13), uniformly in the Gaussian rotation,

\[
\mathcal B_m
\le\frac{2|h_m|}{|1-x^m|}
\le16t^m\left(1+\frac1{m\delta_N}\right),
\qquad
\sum_m\mathcal B_m=O_t(\delta_N^{-1}),
\]
\[
\mathcal C_m^2\le\frac{4|g_m|}{m}
\le\frac{64t^m}{m}.
\tag{22}
\]

Only finitely many modes are rotated, with a fixed lower bound
\(\mu_m\ge\eta>0\). For every unrotated mode with
\(\mathcal B_m\le1/2\), (15) gives

\[
J_{N,m}\le(1-\mathcal B_m)^{-1}
\le e^{2\mathcal B_m}.
\tag{23}
\]

There are only \(O_t(\delta_N^{-1})=O_t(\log N)\) remaining unrotated modes. Integrating the two branches of (16), and completing the square in the second, bounds each by its exponential rate times

\[
\frac1{\mu_m}
+\frac{\sqrt\pi N\mathcal C_m}{\mu_m^{3/2}}
+\frac{N^2\mathcal C_m^2}{\mu_m^2}
\tag{24}
\]

when \(\mathcal B_m>\mu_m/2\). The finitely many rotated low-budget modes contribute only fixed factors. Equations (22)–(24) show that the complete product in (18) has prefactor
\(\exp[O_{t,K,\eta}((\log N)^2)]\), where \(K\) is the fixed number of rotated modes. This is subquadratic uniformly over every physical phase. The scalar trace and SU factor in (18) also have subquadratic logarithms on (21).

Finite source truncations prove the operator calculation first. At each fixed rank, the original linear-field bound and the geometric source envelope give an integrable dominating function. Removing that truncation recovers every mode in (18). The estimate just given controls the resulting infinite product uniformly in rank. No discarded mode has been assigned zero pressure without this completion.

For a uniform phase optimization, constrain \(\cos\phi\ge\eta\) in the first \(K\) modes. The optimized modal rate differs from (4) by at most
\(\eta|g_m|/(2m)\). If the unconstrained optimizing phase has smaller cosine, choose the endpoint with the same sign of \(\sin\phi\); the inequality
\(|\operatorname{Im}g_m|\ge\sqrt{1-\eta^2}|g_m|\)
gives this bound directly from (20). Leave all modes above \(K\) unrotated; their total rate is at most
\(\sum_{m>K}|g_m|/m=O_t(t^K)\).

Take the all-integer-rank limit first, then \(\eta\downarrow0\) and \(K\to\infty\). If
\(\mathbb T_t^\partial\) denotes the balanced scalar-boundary torus with
\(|x|=1\) and all four transverse moduli equal to \(t\), define

\[
\mathfrak E_t
=\sup_{X\in\mathbb T_t^\partial}
\sum_{m\ge1}\frac{[\operatorname{Re}(f_m(X)-1)]_+}{m}.
\tag{25}
\]

The uniform conclusion is the complete carrier bound

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log\left(1+\sup_{X\text{ on }(21)}|U_N(X)|\right)
\le\mathfrak E_t.
}
\tag{26}
\]

To pass from \(I_N\) to \(U_N\), the entire reference \(A/D_N\) has subquadratic modulus on (21). No separate rotation of its central Gaussian representation is required. Uniform boundary convergence of the positive energy sum follows from the geometric envelope in (22) and the same scalar smoothing estimate used in [singlet-degree-continuation.md](singlet-degree-continuation.md).

## Original coefficient and scalar packet

Let \(u_N(a)\) be the original four-charge coefficient array of \(U_N\), and set \(\beta=-\log t\). The complete Cauchy estimate (26), followed by the original four-dimensional square completion, gives

\[
\boxed{
\limsup_N\frac1{N^2}\log\bigl(1+\|u_N\|_{\kappa,\alpha}\bigr)
\le V_{t,\kappa}(\alpha):=
\max\left\{0,\mathfrak E_t
+\beta(\alpha_2+\alpha_3+\alpha_4)
+\frac{3\beta^2}{4\kappa}\right\}.
}
\tag{27}
\]

Every original charge tail is included. The maximum with zero is required by the added-one convention when the center lies outside the supported region, including possible centers with \(\alpha_2+\alpha_3+\alpha_4<0\). The vanishing scalar Cauchy slope in (21) has been retained before the rank limit. The zero-pressure reference in (2) transfers the same bound to the complete original array.

For the scalar-pole packet, the inherited outer support statement is valid already after the complete transverse extraction: if
\(H=B+C+D<N^2\), then

\[
[u^Bv^Cp^D]S_N^{\rm sc}(x)
=[u^Bv^Cp^D]I_N(x)
\tag{28}
\]

as the entire scalar function on its annulus. In particular, all scalar coefficients of the sharp finite convolution in [scalar-pole-completion.md](scalar-pole-completion.md) are present in (27)–(28). The repeated poles, derivative background, scalar SU factor, and gauge correlations have not been replaced by a highest polynomial layer. Equation (28) permits a complete scalar contour change after transverse extraction; it does not permit a transverse phase mask.

The assigned outside-band scalar-packet array needs the separate global coefficient identity from [scalar-pole-asymptotic.md](scalar-pole-asymptotic.md). On that note's single fixed torus, write

\[
c_N=s_N^{\rm inside}+s_N^{\rm outside}+o_N,
\qquad
s_N^{\rm outside}
=u_N+b_N-s_N^{\rm inside}-o_N,
\tag{29}
\]

where \(b_N\) is the coefficient array of \(A/D_N\). The inside-band array and the complete outer array \(o_N\) have their previously established bounds; \(b_N\) has zero pressure. If their upper Gaussian pressure bounds at the specified target are \(B_{\rm inside}\) and \(B_{\rm outer}\), respectively, the norm triangle inequality therefore gives

\[
\boxed{
\limsup_N\frac1{N^2}\log
\bigl(1+\|s_N^{\rm outside}\|_{\kappa,\alpha}\bigr)
\le\max\{V_{t,\kappa}(\alpha),
B_{\rm inside},B_{\rm outer}\}.
}
\tag{30}
\]

The same coefficient identity gives the corresponding local-window bound. This is the route from the complete original estimate to the assigned outside-packet coefficient array. Equation (26) does not directly bound the pointwise scalar packet on that transverse-masked outside band: the complete outer current is not known to be small there pointwise. The scalar-only identity (28) does not remove this distinction.

## What remains unresolved

The bound (26) controls \(U_N\) on the whole physical torus. The assigned outside scalar-packet coefficient bound follows only through (29)–(30) and the already controlled inside/outer arrays. The optimized rate remains exactly the real-energy ceiling already available by the original gauge-modulus argument. Bounding \(\mathfrak E_t\) by the existing complete modal envelope in [singlet-degree-continuation.md](singlet-degree-continuation.md) reproduces its inherited upper ceiling below \(81/100\) at \(\alpha_\star\); this comparison does not lower it. The separate [two-radius theorem](strong-phase-pressure.md) now improves the complete original Gaussian ceiling to below \(733/1000\), and [the parent](scalar-complement-pressure.md) transfers that one improvement to the assigned outside packet through (29).

The new result is that partial displacement supplies a finite, uniform, all-field estimate on the unstable region where full displacement failed, together with the exact optimization showing the loss that survives. It does not evaluate the signed scalar convolution or the signed crossing average. To improve the actual pressure, the remaining Toeplitz symbol or wall correlation must be used before the triangle/norm step in (11). The complete scalar residual remains unresolved; no new original equality region, benchmark lower rate, entropy counterexample, or claimed complete signed cancellation follows.
