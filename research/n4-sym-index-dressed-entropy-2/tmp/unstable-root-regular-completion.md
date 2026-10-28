# Native inverse kernel for the complete fifth-root current

Date: 2026-10-28. Twelfth analytic batch. Status: an exact source-aware canonical kernel map for the **whole** exterior continuation and its complete fifth-root regular factor. No quantitative unstable pressure or nonzero unstable amplitude has been established. The new derivation awaits independent review.

The unit entry and [eleventh continuation](../output/eleventh-continuation.md) were reread in full. The global scalar-string formula is used only at old-unit commit `fa83ee2114784bf15feb4deebdc192b9a7d71d37`. No numerical scan, auxiliary marker obstruction, shared-report edit, or commit is part of this note.

The completed exterior string current has an exact inverse-kernel representation. For a full one-body multiplier \(w\), let \(A=M_wD_x\) on Laurent modes, \(D_xz^k=x^kz^k\), and split at the Hardy boundary. Canonically through degree \(N\), its Schur complement is

\[
\boxed{
S_N(s)
=I_-+sA_{--}
-s^2\sum_{j=0}^{N-2}(-s)^j
A_{-+}A_{++}^{\,j}A_{+-}.
}
\tag{1}
\]

Then the complete continued rank-\(N\) Cauchy integral is

\[
\boxed{J_N^{\rm ac}(x;w)=[s^N]\det_{H_-}S_N(s)^{-1}.}
\tag{2}
\]

Every scalar string and every source-induced crossing of the Fourier boundary is present in (1)–(2). In particular, the right side is not the reflected singleton integral. The exterior positive block \(A_{++}\) is generally unbounded on ordinary Hardy space; (1) is a finite canonical polynomial of completed crossing words, not a bounded-resolvent assertion.

After Fourier reflection and one bounded source-aware similarity, (1) becomes a contracting native kernel at scalar parameter \(x^{-1}\), with an explicit dressed boundary return. The physical source is kept in that return. This gives a concrete map to a native-field problem, but does not identify it with the ordinary dual index or with a return-free native trace.

## Source-analytic Gaussian realization

Keep all four original variables and the complete source

\[
q=xuv/p,
\quad f_m=x^m+g_m,
\quad g_m=(1-x^m)h_m,
\quad h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\quad G=\sum_{m\ge1}g_m/m.
\tag{3}
\]

Near the fifth root and at the strict benchmark transverse radius, choose a fixed geometric sequence \(\rho_m=2^{-m}\). Shrinking the fixed normal-domain constant if necessary gives a common geometric envelope \(|g_m|\le C2^{-m}\). Let \(\xi_m\) be independent standard circular Gaussians and define

\[
\boxed{
w_\xi(z;x)=\exp\left[
\sum_{m\ge1}\left(
\frac{g_m(x)}{\sqrt{m\rho_m}}\xi_mz^m
+\sqrt{\frac{\rho_m}{m}}\,\overline\xi_mz^{-m}
\right)\right].
}
\tag{4}
\]

This field is holomorphic in the physical fugacities, including through zeros of \(g_m\). It does not require choosing a square root of a vanishing source coefficient around the scalar normal contour. Its two Gaussian coefficients have product \(g_m/m\). Hence, for every finite configuration of possibly complex string members,

\[
\mathbb E_\xi\prod_iw_\xi(z_i;x)
=\exp\left[\sum_{m\ge1}\frac{g_m}{m}
p_m(z)p_{-m}(z)\right].
\tag{5}
\]

The sum in (4) converges almost surely in a fixed weighted Wiener annulus. Its norm is bounded by a weighted sum \(W_\sigma\) of Gaussian radii with geometrically decaying coefficients, and
\(\mathbb Ee^{aW_\sigma}<\infty\) for every fixed \(a\). Thus finite-mode approximation, the finite-rank gauge or string integrals, and the final Gaussian integration are justified by a common integrable bound at each fixed rank.

There is also an exact radial-mask interface with the usual symmetric \(\sqrt{g_m/m}\) field. Write \(\xi_m=R_me^{i\phi_m}\). At fixed radii, angular integration keeps only equal powers of \(\xi_m\) and \(\overline\xi_m\), so every surviving contraction depends on the product of the two coefficients, namely \(g_m/m\). Consequently the signed angle-averaged integrals agree under every bounded radial mask \(\Psi(R_1,R_2,\ldots)\). The two one-body fields need not agree pointwise. A nonradial mask is not covered. Analytic continuation of a masked normal current additionally requires that the mask be independent of the fugacity being continued.

The original SU index is restored by the unchanged factor

\[
\boxed{
I_N^{\rm ac}
=(1-x)e^{-G}x^{-b_N}
\mathbb E_\xi\bigl([s^N]\det S_N(s;\xi,x)^{-1}\bigr),
\qquad b_N=N(N-1)/2.
}
\tag{6}
\]

The canonical coefficient is extracted before Gaussian averaging. Equation (6) is valid with every source mode, rather than only with a one-mode or finite-source approximation.

## Summing every scalar string before estimation

For a fixed field \(w\), set

\[
W_\ell(z)=\prod_{j=0}^{\ell-1}w(x^jz),\qquad
A^\ell=M_{W_\ell}D_x^\ell.
\tag{7}
\]

The exact global string formula says that its rank-\(N\) coefficient is the Fredholm coefficient of the kernel

\[
\sum_{\ell=1}^N
\frac{(-1)^{\ell-1}s^\ell W_\ell(z)}
{1-x^\ell z/z'}.
\tag{8}
\]

On \(|x|>1\), expand the scalar Cauchy denominator in negative modes:

\[
\frac1{1-x^\ell z/z'}
=-\sum_{n\ge1}x^{-\ell n}z^{-n}(z')^n.
\]

Thus (8) is exactly

\[
K_N(s)=\sum_{\ell=1}^N(-s)^\ell A^\ell P_-.
\tag{9}
\]

Every coefficient of (9) is trace class on the common annulus. Its range need not lie in \(H_-\), but its domain projection does. The Fredholm reduction therefore gives

\[
\det(I+K_N(s))
=\det_{H_-}\left(
I_-+\sum_{\ell=1}^N(-s)^\ell P_-A^\ell P_-
\right).
\tag{10}
\]

No partition, root packet, contact family, or polynomial part has been selected or omitted in (8)–(10).

## Canonical Schur complement

In finite Fourier sections, ordinary block inversion gives

\[
P_-(I+sA)^{-1}P_-
=\left(
I_-+sA_{--}
-s^2A_{-+}(I_++sA_{++})^{-1}A_{+-}
\right)^{-1}.
\tag{11}
\]

Use (11) only modulo \(s^{N+1}\). Expanding the positive-block inverse through degree \(N-2\) gives exactly (1). The inverse on the right of (10) and the inverse Schur complement then agree through canonical degree \(N\), proving (2).

There is a controlled coefficientwise infinite-section limit. If \(w\) is analytic on an annulus of width \(\sigma\), its Fourier coefficients decay as \(e^{-\sigma|k|}\). A word

\[
A_{-+}A_{++}^{\,j}A_{+-}
\tag{12}
\]

crosses the boundary twice. The required Fourier increments anchor the excursion height; there is no freely translatable negative tail. If \((j+2)|\log|x||<c\sigma\), the factors from \(D_x\) use only a fixed fraction of this Fourier decay. The word in (12) is consequently trace class, and truncating only its positive Fourier levels converges in trace norm. One may retain the negative geometric background exactly throughout.

The word bound has the form

\[
\|A_{-+}A_{++}^{\,j}A_{+-}\|_1
\le C_\sigma^{j+2}
\exp\bigl((j+2)\|\log w\|_{\mathcal W_\sigma}\bigr).
\tag{13}
\]

At fixed canonical degree, products of such words contain only that total number of one-body multipliers. Thus the Gaussian bound is applied once to \(e^{CNW_\sigma}\); it is not applied independently at each normal derivative. The infinite-mode limit in (4) and the coefficientwise Fourier-section limit therefore retain the same full finite-rank Gaussian completion.

There is no claim that \((I+sA_{++})^{-1}\) is a bounded operator on ordinary Hardy space for exterior \(x\). The notation in (11) is implemented by the finite polynomial (1) and the limits just described. Nor is an untruncated Gaussian-averaged grand determinant claimed to converge.

## Correct native reflection and the entire return

Let \(J:\ell^2(\mathbb Z_{\ge0})\to H_-\) send \(e_n\) to \(z^{-n-1}\), put \(r=x^{-1}\), and set

\[
U=T(w(z^{-1})),\qquad D_re_n=r^ne_n.
\]

The exact reflected background is

\[
\boxed{J^{-1}A_{--}J=rUD_r.}
\tag{14}
\]

Indeed its \((a,b)\) entry is \(w_{b-a}x^{-b-1}\). Moving the damping to the other side requires moving the return as well. The Toeplitz operator \(U\) is boundedly invertible by the analytic Wiener–Hopf factorization of \(w\). Define

\[
\mathcal B_N(s)
=J^{-1}\sum_{j=0}^{N-2}(-s)^j
A_{-+}A_{++}^{\,j}A_{+-}J.
\]

The bounded similarity \(U^{-1}(J^{-1}S_NJ)U\) gives

\[
\boxed{
\widehat S_N(s)
=I+srD_rU-s^2U^{-1}\mathcal B_N(s)U,
\qquad
\det\widehat S_N=\det S_N.
}
\tag{15}
\]

This is a contracting native geometric kernel plus its **entire source-aware dressed return**. Bare cyclicity is not used to move the background while leaving the return fixed. The inverse \(U^{-1}\) is the inverse of the correctly ordered Toeplitz factorization; it is not replaced by an unjustified pointwise reciprocal symbol.

The formal native letter associated only with the reflected background is

\[
f_m^{\rm refl}=x^{-m}+g_m,
\qquad
\frac{g_m}{1-x^{-m}}=-x^mh_m.
\tag{16}
\]

This is generally not the original physical letter obtained by simply replacing the scalar fugacity by \(x^{-1}\): the original balanced angular fugacity \(q=xuv/p\) remains inside \(g_m\). Existing pressure estimates for a different physical native source cannot therefore be imported without checking this complete sequence and the return in (15).

For a source-free field, the return vanishes and

\[
\det S_N(s)^{-1}
=\prod_{n\ge1}(1+sx^{-n})^{-1}
\pmod{s^{N+1}}.
\tag{17}
\]

Its rank coefficient, together with the prefactor in (6), is exactly \(D_N(x)^{-1}\). This inverse determinant already completes the scalar strings. The reflected singleton instead has a fermionic determinant; it is not obtained by setting only the source return to zero in the full observable.

At canonical order two, the complete coefficient is

\[
\frac12\left((\operatorname{Tr}A_{--})^2+
\operatorname{Tr}A_{--}^2\right)
+\operatorname{Tr}(A_{-+}A_{+-}).
\tag{18}
\]

The last term is the actual boundary return. This identity fixes the inverse-determinant sign and includes the analytic contact contribution that is absent from the native background alone.

## Source-aware augmentation is inside the transfer

Appending five scalar slots uses the exact operator

\[
A^5=M_{W_5}D_x^5,
\qquad W_5(z)=\prod_{j=0}^{4}w(x^jz).
\tag{19}
\]

It is not the free operation \(D_x^5\). Under the common Gaussian measure, the old-string multipliers and the appended orbital multiplier in (19) remain correlated. Their Wick contractions reproduce exactly the source return \(\Delta R_S\) of [root-regular-augmentation-pressure.md](root-regular-augmentation-pressure.md), including the two mixed terms and the quadratic added-slot term.

The difference between compressing \(A^5\) and taking \(A_{--}^5\) is the sum of all boundary-crossing words of total degree five. Higher augmentations retain all corresponding longer crossings. Thus (15) incorporates the full heat source of the earlier \(\det(C-yC^+)\) formula and its residual integration in one canonical object. No conditional \(O(N^{-1/2})\) packet error is used to compare signed residual integrals.

This is a Hardy-boundary completion. It is not asserted to equal the different finite Macdonald-section return in the Baxter representation without an additional intertwining proof.

## The whole root-regular factor in native form

Put \(h=x^5-1\). The source-free connected pole follows directly from (17):

\[
\log\prod_{n\ge1}(1+sx^{-n})^{-1}
=\sum_{m\ge1}\frac{(-1)^ms^m}{m(x^m-1)}.
\]

Its complete fifth-root polar part is

\[
\frac{\operatorname{Li}_2(-s^5)}{5h}.
\tag{20}
\]

The established connected-pole theorem says that the full physical source changes only the root-regular factor. With the asymmetric realization (4), a resonant orbit can retain a purely negative Fourier field at the root; its constant term is still exactly one. Thus the source-independent connected pole is unchanged. Combining this with (6) and (15) gives the exact canonical identity

\[
\boxed{
\mathscr R_N^{\rm native}(s,h)
=
\exp\left[-\frac{\operatorname{Li}_2(-s^5)}{5h}\right]
\mathbb E_\xi\left[\det\widehat S_N(s;\xi,x)^{-1}\right]
\pmod{s^{N+1}}.
}
\tag{21}
\]

The Gaussian expectation in (21) means coefficientwise expectation through degree \(N\). It is not an analytic infinite grand-rank expectation. The coefficients of \(\mathscr R_N^{\rm native}\) are exactly the complete \(\lambda=1\) regular coefficients in [root-normal-resummation.md](../work/root-normal-resummation.md), with the same full source and every boundary return.

After canonical extraction and pole clearing, this identity continues to the common normal disk \(|h|\le c/N\). On the exterior part it is the literal trace-class kernel construction above. Elsewhere it denotes the meromorphic continuation of those completed canonical coefficients, not an unproved exterior operator inverse evaluated inside \(|x|<1\).

Consequently the entire selected-root principal part at quadratic scalar charge can be written as the single normal contour of (6), with (15) or equivalently (21) inserted. It retains every required normal coefficient. The scalar denominator, inverse monomial, and compact scalar filter have only \(e^{O(N)}\) cost on that contour, as established in the tenth batch. The other roots and polynomial contribution remain in the original coefficient formula.

The common analytic bounds give at present only

\[
\sup_{|h|\le c/N}
|[s^n]\mathscr R_N^{\rm native}(s,h)|
\le e^{C_tN^2+O_t(N\log N)},\qquad n\le N.
\tag{22}
\]

The quadratic constant comes from the complete macroscopic Gaussian field range. The canonical inverse and the dressed return do not remove it. In particular, trace-class convergence of (12) is not a signed pressure estimate for their Gaussian sum.

## Finite-normal prefactor and remaining pressure

This native reflection is distinct from the physical Baxter involution. The exact ordinary-dual prefactor from the eleventh batch remains

\[
F_N^{\rm d}
=e^{-\sum_m f_m^{\rm d}/m}
\frac{(x;x)_\infty}{(xp^N;x)_\infty(p;p)_N},
\]

and on the inward fifth-root sequence \(\delta=\tau/N^2\),

\[
\frac1{N^2}\log|F_N^{\rm d}|
\longrightarrow-\frac{\pi^2}{150\tau}.
\tag{23}
\]

Nothing in (15) or (21) cancels or removes that cost from a Baxter comparison. The earlier clipped wall-pressure identity is unchanged.

The new output is a complete canonical map of the unstable fifth-root regular factor to one native inverse kernel, with an analytic full-mode Gaussian source and every return/contact retained. It supplies an explicit common object on which a native-field estimate can act. It does not yet bound that object's signed macroscopic-field average at \(P_*=3\pi/(2\sqrt{15})\), nor prove its nonvanishing at the required rate.

Accordingly, the whole excluded fifth-root principal-part pressure, its interaction with the polynomial and other-root families, and the original benchmark coefficient-window rate remain unresolved. No new equality density or counterexample is claimed.
