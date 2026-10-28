# Source-aware fifth-root augmentation and dual pressure

Date: 2026-10-28. Eleventh analytic batch. Status: an exact source-aware row augmentation, an evaluated complete ordinary dual-index bound at the original maximizing fifth-root phase, and the resulting finite-wall pressure transfer with its infinite-product cost retained. The whole original fifth-root principal part remains unevaluated. New derivations await independent review.

The complete unit entry and [tenth continuation](../output/tenth-continuation.md) were reread. The old string identity is used only at `fa83ee2114784bf15feb4deebdc192b9a7d71d37`. No numerical scan, unchanged review, shared-report edit, or commit is part of this note.

The new evaluated pressure concerns the complete **ordinary dual** SU index at

\[
(x^{\rm d},u^{\rm d},v^{\rm d},p^{\rm d},q^{\rm d})
=(p,\zeta^3R,\zeta^3R,\zeta R,Rp),
\quad \zeta=e^{-2\pi i/5},\quad R=e^{-\delta},
\quad 0<|p|\le9/20.
\tag{1}
\]

For every fixed polynomial approach \(\delta_N\to0\), its added-one quadratic pressure is zero through all ranks. This includes \(\delta_N=\tau/N^2\), with fixed \(\tau>0\). The entire original width-minus-row difference is retained in the exact comparison.

At the finite normal scale, the dual prefactor has the nonzero rate

\[
\boxed{
N^{-2}\log|F_N^{\rm d}|
\longrightarrow-\frac{\pi^2}{150\tau},
\qquad \delta_N=\tau/N^2.
}
\tag{2}
\]

Thus the complete dual bound does not supply a zero-cost reference at fixed \(\tau\). For \(\tau_N\to\infty\), \(\tau_N\le cN\), the prefactor cost vanishes and the complete original index and its signed width-minus-row current have exactly the same added-one slice pressures. This includes the inward \(c/N\) normal scale. Neither radial statement controls the outward and complex parts of the principal-part contour.

## Exact source-aware row augmentation

Keep the original physical source and four independent variables,

\[
q=xuv/p,
\quad f_m=x^m+g_m,
\quad g_m=(1-x^m)h_m,
\quad h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{3}
\]

For residual string lengths \(B_a\) and balanced centers \(z_a\), the tenth-batch contact determinant is

\[
C_{ab}=\frac1{1-x^{(B_a+B_b)/2}z_a/z_b},\qquad
C^+_{ab}=\frac1{1-x^5x^{(B_a+B_b)/2}z_a/z_b}.
\]

Selecting rows \(S\) from \(C^+\) has the exact interpretation

\[
B_a'=B_a+5\mathbf1_{a\in S},\qquad
z_a'=x^{(5/2)\mathbf1_{a\in S}}z_a.
\tag{4}
\]

The resulting scalar Cauchy determinant is exactly \(C[S\leftarrow C^+]\). The selected center contours in (4) are kept at their actual shifted radii; this algebraic identity does not authorize moving them back to the unit circle.

A selected string gains precisely the five slots following its old upper endpoint. If \(P_{\pm m}\) are the old residual power sums, their increments are

\[
E_m(S)=\sum_{a\in S}z_a^m x^{(B_a+1)m/2}
\frac{1-x^{5m}}{1-x^m},
\]
\[
E_{-m}(S)=\sum_{a\in S}z_a^{-m}x^{-(B_a+1)m/2}
\frac{1-x^{-5m}}{1-x^{-m}}.
\tag{5}
\]

Therefore the exact source return is

\[
\boxed{
\Delta R_S
=\sum_{m\ge1}\frac{g_m}{m}
\bigl(E_mP_{-m}+E_{-m}P_m+E_mE_{-m}\bigr),
\qquad
e^{R_{\rm old}}=e^{R_{\rm aug}}e^{-\Delta R_S}.
}
\tag{6}
\]

Every derivative mode and all three independent transverse variables remain in (5)–(6). No auxiliary Gaussian approximation is used.

On the common complex normal domain \(|\log(x/\zeta)|\le c/N\), the complete source has

\[
\Delta R_S=(1-x^5)\mathcal B_S,
\qquad
\|\mathcal B_S\|_{\rm ann}
\le C_t|S|(N+|S|).
\tag{7}
\]

For nonresonant modes the increment in (5) is divisible by \(1-x^5\); for resonant modes this factor is supplied by \(g_m\). Geometric transverse decay sums the whole analytic annulus norm. The scalar normalization change from rank \(r\) to \(r+5|S|\) also has only \(O(N)\) logarithmic cost on this domain, and its fifth-root phase is one.

Equation (6), including the exponential return, is the legitimate source-aware augmentation. The factor in (7) may have subquadratic pointwise size, but it remains inside the signed residual integral. It is not replaced by a relative error between signed traces. The exact heat operator and joint contact/source filtration in [root-normal-packet-process.md](root-normal-packet-process.md) retain it through every required normal order.

## The actual dual insertion

The established finite-rank Macdonald involution sends

\[
(x,u,v,p,q)\longmapsto
(p,xu/p,xv/p,x,q).
\tag{8}
\]

Put

\[
H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m},\qquad
J_m=(x/p)^mH_m.
\]

The original finite-rank trace becomes the width insertion

\[
T_N^{\rm width}
=\sum_{\mu_1\le N}
d_{x^{-N},\mu}(x,p)a_\mu(x,p;J),
\tag{9}
\]

whereas the ordinary dual index uses

\[
T_N^{\rm row}
=\sum_{\ell(\mu)\le N}
d_{p^N,\mu}(x,p)a_\mu(x,p;J).
\tag{10}
\]

The multiplier is

\[
d_{y,\mu}(a,b)=
\prod_{(i,j)\in\mu}
\frac{1-ya^{j-1}b^{1-i}}{1-ya^jb^{-i}}.
\]

Both traces in (9)–(10) retain their finite-rank completions. Their signed difference is denoted by
\(\mathcal W_N=T_N^{\rm width}-T_N^{\rm row}\). It includes both diagram tails, the accumulating endpoint, all corner contacts, and the determinant return from the finite section. It is not an unrestricted stable trace.

At the original fifth-root center

\[
x=\zeta R,\qquad u=v=\zeta^2p,\qquad q=Rp,
\tag{11}
\]

the ordinary dual variables are exactly (1). The original benchmark has \(|p|=e^{-\pi/\sqrt{15}}<9/20\), so it lies in the evaluated range below.

## A full-mode scalar comparison for the ordinary dual index

The following elementary inequality strengthens the earlier coarse dual estimate. Let \(0<r<1\), \(|a|=|b|=1\), and

\[
K_r(a,b)=\frac{(1-ra)(1-rb)}{1-rab}.
\]

Then

\[
\boxed{
\operatorname{Re}K_r(a,b)
\ge\frac{1-r}{4}\bigl(3+|K_r(a,b)|^2\bigr).
}
\tag{12}
\]

To check (12), write \(a=ze^{i\psi}\), \(b=ze^{-i\psi}\), \(C=\operatorname{Re}z\), and \(c=\cos\psi\). After clearing \(|1-rz^2|^2\), the required difference is concave in \(c\), so its minimum occurs at an endpoint. Put \(v=|C|\) at the minimizing endpoint. The remaining expression is a positive factor times

\[
r(1-r)\left[4\left(v-\frac{1+r}{2}\right)^2+1-r\right]\ge0.
\]

For \(|P|\le t\le9/20\), the factor
\(B_P=(1-P)/(1-rP)\) lies in the disk with center
\(c=(1-rt^2)/(1-r^2t^2)\) and radius \((1-r)a\), where \(a=t/(1-r^2t^2)\). The elementary uniform bounds are

\[
c=1-\frac{r(1-r)t^2}{1-r^2t^2}
\ge1-\frac{t^2}{4(1-t^2)}>\frac9{10},
\qquad a\le\frac{t}{1-t^2}<\frac35.
\]

With \(y=|K_r|\), equation (12) and completion of the square give

\[
\operatorname{Re}(B_PK_r)
\ge(1-r)\left[\frac{27}{40}+\frac9{40}y^2-
\frac35y\right]
\ge\frac{11}{40}(1-r)>\frac{1-r}{4}.
\tag{13}
\]

Now assume also \(|P|\le r^2\), and put \(f=1-B_PK_r\). For \(r\ge1/16\), (13) and

\[
\frac{1-r^{1/16}}{1-r}
\le\frac{\log16}{15}<\frac14
\]

give \(\operatorname{Re}f\le r^{1/16}\). For \(r\le1/16\), direct expansion of the numerator gives

\[
|f|\le
\frac{3r+2r^2+3r^3+2r^4}{(1-r)(1-r^3)}
<6r\le r^{1/16}.
\]

Thus

\[
\boxed{\operatorname{Re}f\le r^{1/16}.}
\tag{14}
\]

At (1), the complete dual mode is

\[
f_m^{\rm d}
=1-\frac{1-p^m}{1-R^mp^m}
\frac{(1-R^m\zeta^{3m})^2}{1-R^m\zeta^m}.
\tag{15}
\]

For sufficiently small \(\delta\), \(|p|\le R^2\). Apply (14) with \(r=R^m\), \(P=p^m\), and \(a=b=\zeta^{3m}\). This proves the all-mode bound

\[
\boxed{\operatorname{Re}f_m^{\rm d}\le e^{-m\delta/16}
\qquad(m\ge1).}
\tag{16}
\]

The complete singlet sum is also controlled at this fixed root pattern:

\[
\sum_{m\ge1}\frac{|f_m^{\rm d}|}{m}
=O_t(1+\log(1/\delta)).
\tag{17}
\]

Indeed, for \(5\nmid m\), the denominator \(1-R^m\zeta^m\) stays uniformly separated from zero, and the full rational numerator gives \(|f_m^{\rm d}|\le C_t(R^m+t^m)\). For \(5\mid m\), the approaching factor cancels exactly and

\[
f_m^{\rm d}
=\frac{p^m+R^m-2p^mR^m}{1-p^mR^m},
\]

with the same bound. This cancellation is why (17) improves the earlier \(O(\delta^{-1})\) allowance. It is specific to the stated root phases; it is not claimed for arbitrary independent transverse phases.

Apply (16) before the complete original Haar integral, retaining the singlet factor separately. Exact scalar integration gives

\[
\boxed{
|I_N^{\rm d}|
\le
\exp\{C_t(1+\log(1/\delta))\}
\prod_{j=1}^N(1-e^{-j\delta/16})^{-1}.
}
\tag{18}
\]

For \(\delta_N\ge N^{-A}\), fixed \(A\), this has logarithm \(O_{t,A}(N\log N)\). Consequently

\[
\boxed{
\frac1{N^2}\log(1+|I_N^{\rm d}|)\longrightarrow0
}
\tag{19}
\]

through all integer ranks, uniformly in \(\arg p\), for every such polynomial radial approach. Every physical mode and the full SU subtraction are included. Equation (19) is an evaluated complete-index bound for the ordinary dual observable; it makes no nonvanishing claim.

## Exact prefactor and its surviving infinite product

The finite-rank prefactors in the exact dual identity are

\[
F_N^{\rm o}=\frac{R_N(p,x)e^{-G_H}}{D_N(x)},
\qquad
F_N^{\rm d}=\frac{R_N(x,p)e^{-G_J^{\rm d}}}{D_N(p)},
\]
\[
R_N(a,b)=\frac{(ab;a)_\infty}{(ab^N;a)_\infty}.
\]

Retaining the complete source while combining these factors yields the simpler exact formulas

\[
\boxed{
F_N^{\rm o}
=e^{-\sum_m f_m^{\rm o}/m}
\frac{(p;p)_\infty}
{(px^N;p)_\infty(x;x)_N},
}
\tag{20}
\]
\[
\boxed{
F_N^{\rm d}
=e^{-\sum_m f_m^{\rm d}/m}
\frac{(x;x)_\infty}
{(xp^N;x)_\infty(p;p)_N}.
}
\tag{21}
\]

For example, in the dual expression the reference mode is
\(b_m^{\rm d}=(p^m-x^m)/(1-x^m)\), and
\(G_J^{\rm d}=\sum_m(f_m^{\rm d}-b_m^{\rm d})/m\). Combining it with \(\log R_N(x,p)\) cancels the finite scalar terms but leaves exactly the infinite product in (21). It cannot be replaced by a finite product.

At \(x=\zeta e^{-\delta}\),

\[
\log|(x;x)_\infty|
=-\frac{\pi^2}{150\delta}+O(\log(1/\delta)).
\tag{22}
\]

This follows directly from its logarithmic series. The terms \(m=5k\) give

\[
-\sum_{k\ge1}\frac1{5k(e^{5k\delta}-1)}
=-\frac1{25\delta}\sum_{k\ge1}\frac1{k^2}
+O(\log(1/\delta)),
\]

and the nonresonant terms have only logarithmic size. Furthermore,

\[
\left|\log(xp^N;x)_\infty\right|
\le C_t\frac{t^N}{\delta}
\tag{23}
\]

on every polynomial approach. The \((p;p)_N\) factor is bounded above and away from zero. Equations (17), (21)–(23) prove (2), uniformly in all rank classes and \(\arg p\).

The original factor has two-sided logarithmic cost

\[
|\log|F_N^{\rm o}||=O_{t,A}(N\log N)
\tag{24}
\]

on the same polynomial approaches: its strict-nome products are uniformly nonzero, the original full singlet sum is bounded near \(\zeta\ne1\), and \((x;x)_N\) has only \(N\) factors. Thus, at fixed \(\tau\),

\[
\frac1{N^2}\log|F_N^{\rm o}/F_N^{\rm d}|
\longrightarrow A_\tau:=\frac{\pi^2}{150\tau}.
\tag{25}
\]

No quadratic prefactor is suppressed in this comparison.

## Complete wall-pressure transfer

The exact finite-rank identity is

\[
\boxed{
I_N^{\rm o}
=\frac{F_N^{\rm o}}{F_N^{\rm d}}I_N^{\rm d}
+F_N^{\rm o}\mathcal W_N.
}
\tag{26}
\]

At fixed \(\tau>0\), let \(p_\pm^{\rm o}\) and \(p_\pm^{\mathcal W}\) be the rank liminf and limsup of the respective added-one slice logarithms, divided by \(N^2\), at \(\delta_N=\tau/N^2\). The two triangle inequalities, (19), and the two-sided original prefactor bound prove

\[
\boxed{
\max\{A_\tau,p_\pm^{\rm o}\}
=\max\{A_\tau,p_\pm^{\mathcal W}\}.
}
\tag{27}
\]

This is a clipped identity; the dual upper bound alone does not remove \(A_\tau\). The benchmark canonical value \(P_*=3\pi/(2\sqrt{15})\) lies above \(A_\tau\) for every \(\tau\ge1\), so a slice-pressure test at that value is preserved. This is not an equivalence with the original four-charge coefficient statement.

If instead \(\delta_N=\tau_N/N^2\), with \(\tau_N\to\infty\) and \(\tau_N\le cN\), then the reference term in (26) has zero quadratic upper pressure. Consequently

\[
\boxed{
\frac1{N^2}\log(1+|I_N^{\rm o}|)
-\frac1{N^2}\log(1+|\mathcal W_N|)
\longrightarrow0.
}
\tag{28}
\]

This controls the **complete** width-minus-row current, including every finite-wall and return contribution. It removes no auxiliary band or diagram fraction. Its signed value remains unknown. In particular, (28) applies on the inward radial part of the useful \(c/N\) normal scale, but not automatically on its full complex contour.

## Why the Baxter shift is not the source return in (6)

The dual Baxter step shifts an output variable by the dual angular nome \(p^{\rm d}=x\). Its complete reduced source-transfer ratio has logarithm

\[
\log\mathcal R_J^{\rm d}(s)
=-\sum_{m\ge1}\frac{(1-p^m)J_m}{m}s^m.
\tag{29}
\]

At the root limit of (11), every resonant mode satisfies \(J_{5k}=1\). Multiplying five exact dual steps therefore gives

\[
\boxed{
\prod_{j=0}^4\mathcal R_J^{\rm d}(\zeta^j s)
=\exp\left[-\sum_{k\ge1}\frac{1-p^{5k}}k s^{5k}\right]
=\frac{1-s^5}{1-p^5s^5}.
}
\tag{30}
\]

The identity first holds for \(|s|<1\) and then by meromorphic continuation. It includes all modes. The result is nonconstant, whereas the regular augmentation return in (6) equals one at \(x=\zeta\). Thus a five-step Baxter transfer cannot simply replace the actual source-aware row augmentation. Its coarse source factor, finite width restriction, and compression return must also be retained. A product of shifted reduced kernels is not already the completed operator composition.

Equation (4) also changes the canonical number of slots, whereas the finite-rank Baxter difference equation acts on one fixed section. An identification requires a source-aware induction or return map, not only matching the scalar Cauchy denominators. No such pressure-controlled map is established here.

## Boundary of the result

The complete ordinary dual index is now controlled on polynomial inward approaches to the excluded original fifth-root center. The exact infinite prefactor determines the correct finite-normal allowance, and the complete wall difference carries the original slice pressure when that allowance vanishes. These statements retain the full physical source, SU factor, and all ranks.

They do not evaluate the signed wall current or the source-aware mixed-row current. Nor can (18) be continued around the full normal contour without additional control: the dual angular nome becomes \(x\), so the separate dual reference contains infinitely many angular products; the original scalar clearing does not supply a common holomorphic disk for that reference. The combined original current is the meromorphic object used by the principal-part contour.

The entire fifth-root principal part, its polynomial completion, and the other scalar roots remain unresolved at the benchmark. The conditional packet error is not used as an entropy error, the exponential return in (6) is not pulled through a signed residual integral, and no new original-index density theorem or counterexample is claimed.
