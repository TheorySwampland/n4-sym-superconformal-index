# Canonical cycle comparison

Date: 2026-10-28. Status: two physical obstructions to proposed pointwise cycle bounds and an evaluated complete canonical half-variance bound at the antipodal scalar. The corresponding all-phase canonical comparison remains unresolved. Every new derivation awaits independent review.

The root guide, full unit entry, exact input, current report, and seventh-batch Gaussian and cycle notes were read. This exploration uses the Markdown style skill. No report edit, commit, deletion, numerical scan, or independent review was performed.

## Comparison target

Keep the original physical torus and full source

\[
x=e^{-\delta_N+i\theta},\qquad |u|=|v|=|p|=t\le\frac14,
\qquad q=xuv/p,
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad g_m=(1-x^m)h_m,
\qquad G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{1}
\]

The symmetric physical Gaussian field and exact single canonical coefficient are

\[
V_\xi(z)=\sum_{m\ge1}\sqrt{g_m/m}
\left(\xi_mz^m+\overline{\xi_m}z^{-m}\right),
\]
\[
F_N(x;\xi)=
\frac{[s^N]\det[I+sD_xT(e^{V_\xi})]}{a_N^0(x)},
\qquad
a_N^0(x)=\frac{x^{N(N-1)/2}}{(x;x)_N}.
\tag{2}
\]

Here the \(\xi_m\) are the original independent standard circular complex Gaussians. The full relation to the \(SU(N)\) index is

\[
D_N(x)I_N=e^{-G}\,\mathbb E F_N(x;\xi),
\qquad D_N(x)=\prod_{j=2}^N(1-x^j).
\tag{3}
\]

The coefficient in (2) is extracted before the Gaussian average. All the bounds and counterexamples below concern this coefficient on its original unitary contour. The balanced full field is not identified samplewise with the asymmetric field used in the central Gaussian evaluation. For the one-mode counterexamples below, however, the scalar integral is invariant under the global unitary phase and depends only on the product of the two linear coefficients. That product is \(g_1|\xi_1|^2\) in both realizations, so the fixed-field canonical counterexample is the same in either convention. The all-mode antipodal bound below is integrated in its stated balanced realization; it does not identify restricted Gaussian pieces across realizations.

The [complete phase cover](rational-jet-pressure.md) may use

\[
\delta_N=\frac1{\log(N+e)},\qquad
d\le\left\lceil\delta_N^{-1/3}\right\rceil,
\qquad x=\zeta_de^{-\delta_N+i\eta},
\quad |\eta|\le\frac{2\pi}{d\lceil\delta_N^{-1/3}\rceil}.
\tag{4}
\]

For the exact relative Hardy boundary, set

\[
a_{d,m}=h_m\left[1-\frac1dS_d(x^{-m})\right],
\qquad S_d(z)=\sum_{j=0}^{d-1}z^j.
\tag{5}
\]

There are three distinct prospective upper factors:

\[
|\mathcal C_d|
=\exp\sum_m\operatorname{Re}a_{d,m}|\xi_m|^2,
\qquad
\mathcal C_d^+
=\exp\sum_m[\operatorname{Re}a_{d,m}]_+|\xi_m|^2,
\]
\[
\mathcal M_d
=\exp\sum_m\kappa(a_{d,m})|\xi_m|^2,
\qquad
\kappa(z)=\frac{|z|+\operatorname{Re}z}{2}.
\tag{6}
\]

The source theorem controls the Gaussian average of each factor in (6), multiplied by \(e^{cNY_d}\), for every fixed \(c\), where \(Y_d\) is the complete original-circle orbital field majorant. In particular,

\[
\sup_{\rm physical\ phase}
\mathbb E[\mathcal M_de^{cNY_d}]
\le K_{t,c}\exp[K_{t,c}N^2\delta_N^{1/3}].
\tag{7}
\]

The supremum remains outside the expectation. Equation (7) is a complete source estimate. It is not yet a bound for (2).

The following proposed fieldwise comparison is false with either of the first two factors in (6):

\[
|F_N(x;\xi)|\le e^{o(N^2)}\mathcal B_d(x;\xi)e^{cNY_d(\xi)},
\qquad \mathcal B_d=|\mathcal C_d|\ \text{or}\ \mathcal C_d^+.
\tag{8}
\]

The loss in (8) is understood to be deterministic and uniform over the relevant physical phase and retained macroscopic field region. The half-variance alternative \(\mathcal B_d=\mathcal M_d\) is a genuinely different target.

## Negative quadratic obstruction

The [physical characteristic-function proof](canonical-cycle-physical.md) takes

\[
x=-r_N,\quad r_N=e^{-\delta_N},\qquad
u=v=-\frac29,\quad p=\frac29,\quad q=-\frac{2r_N}9.
\tag{9}
\]

Then \(h_1\to-4/7\), \(g_1\to-8/7\). At the actual field \(\xi_1=Nz\in\mathbb R\), \(\xi_m=0\) for \(m\ge2\), (2) is a characteristic function under the positive scalar probability measure

\[
d\mu_{N,-r}(U)
=(-r;-r)_N
\exp\left[\sum_{m\ge1}\frac{(-r)^m}{m}
|\operatorname{Tr}U^m|^2\right]dU.
\tag{10}
\]

The source has not been truncated; the displayed field is a point of its full Gaussian field space. A Poisson–Jensen inequality for bounded-support characteristic functions proves the existence of \(z_N\in[1,8]\) with

\[
\liminf_N\frac1{N^2}\log
\frac{|F_N(x;Nz_N,0,\ldots)|}
{|\mathcal C_2(x;Nz_N,0,\ldots)|e^{cNY_2}}
\ge
\frac{32}7-\frac{8\pi}7\sqrt{\frac87}
>\frac7{10}.
\tag{11}
\]

This holds for every fixed \(c\). These fields have \(W_0/N<6.05\), where \(W_0=\sum_m\sqrt{|h_m|/m}|\xi_m|\), and lie inside the retained macroscopic annulus. The failure is at quadratic rate, on an actual physical kernel, rather than on an unrelated matrix example.

Equation (11) identifies a false negative-decay requirement in \(|\mathcal C_2|\). It leaves the clipped and half-variance factors open by itself.

## Complex directional obstruction

The [canonical exterior proof](canonical-cycle-exterior.md) also disproves clipping. On the same legal negative scalar radius, take the physical Schur family

\[
u=p=t,\qquad
v=t\left[-r_Nt+i\sqrt{1-r_N^2t^2}\right],
\qquad q=-r_Nv.
\tag{12}
\]

Then

\[
h_1=iH_N,\qquad
H_N=\frac{(1+r_N)t}{\sqrt{1-r_N^2t^2}}>0.
\tag{13}
\]

With one actual field chosen so that

\[
V_\xi(z)=e^{i\pi/4}A(z+z^{-1}),
\tag{14}
\]

the normalized coefficient is the entire moment transform of \(2\operatorname{Re}\operatorname{Tr}U\) under (10), evaluated at \(e^{i\pi/4}A\). A half-plane Poisson argument, together with an original-contour positive lower bound, proves that some \(A_N=c_NN\), \(c_N\in[1,14]\), satisfies

\[
\frac1{N^2}\log|F_N(x;\xi_N)|
\ge0.3147868148\ldots-o(1).
\tag{15}
\]

At this field \(|\mathcal C_2|=\mathcal C_2^+=1\), while \(Y_2=O(\delta_NN)\). Also \(0.7N<W_0<10N\) for all sufficiently large \(N\). Hence (15) defeats both versions of (8) inside the exact retained field annulus.

The half-variance factor in (6) has a positive first coefficient here: \(\kappa(iH_N)=H_N/2\). Thus this counterexample requires a directional quadratic allowance and does not defeat that stronger factor.

The strict failures in (11) and (15) persist in open analytic-field neighborhoods at each rank, so a Gaussian almost-sure formulation with a deterministic loss cannot repair (8). No lower estimate of those neighborhoods' Gaussian probabilities at speed \(N^2\) is asserted. Consequently these pointwise obstructions do not imply an obstruction after the full Gaussian average.

## Evaluated antipodal comparison

The same exterior note proves an actual complete canonical inequality, with no field cutoff:

\[
\boxed{
|F_N(-r;\xi)|
\le(1+r)\exp\left[\sum_{m\ge1}\kappa(h_m)|\xi_m|^2\right].}
\tag{16}
\]

The reason is specific and useful. The scalar measure (10) is positive, so its linear field may be replaced by its real part. The resulting integrand is a coherent symmetric-function norm. The exact positive Hall–Littlewood rank operator satisfies \(0\le C_N(-r)\le(1+r)I\), and its infinite-rank coherent norm is precisely the exponential in (16).

The complete physical half-variance estimate gives

\[
\sup_m\kappa(h_m)<\frac{31}{32},\qquad
\mathbb E\exp\sum_m\kappa(h_m)|\xi_m|^2
\le32e^{128/129},
\tag{17}
\]

uniformly in every transverse phase when \(t\le1/4\). Hence (16) controls the full Gaussian average, including the macroscopic annulus and all tails, at the antipodal scalar. The \(SU(N)\) prefactors in (3) have subquadratic logarithm at (4), so the complete added-one pressure on that scalar slice is zero.

There is also a comparison with exactly the completed two-cycle source object in (7):

\[
\boxed{|F_N(-r;\xi)|\le(1+r)\mathcal M_2(-r;\xi)e^{NY_2}.}
\tag{17a}
\]

For (17a), retain the even resonant modes in the pointwise orbital-bulk bound and apply the positive coherent estimate only to the odd modes. Their boundary coefficient is \(b_{2,m}(-r)=(1+r^{-m})/2\ge1\), so its half-variance dominates \(\kappa(h_m)\). The even field norm is bounded by \(Y_2\). The exterior note gives the complete all-mode derivation. This closes the specified canonical-to-cycle comparison at the negative real two-cycle center, with the full Gaussian average and canonical extraction preserved.

The stronger [antipodal arc amplitude](quarter-root-signed-amplitude.md) is developed independently by the Riemann–Hilbert route. Its proof, rather than (16) alone, treats a nonzero angular neighborhood and identifies the stable amplitude. No higher-order root comparison follows from positivity at \(x=-r\).

## Remaining complex scalar estimate

The source theorem (7) supplies an adequate uniform Gaussian budget for \(\mathcal M_d\). An estimate for the original coefficient (2) with that budget, or a direct signed Gaussian-integrated replacement, remains unproved at a general complex scalar phase. The Hardy-cycle relative determinant is not the weighted canonical boundary determinant, and the actual obstructions above show that this distinction can matter at order \(N^2\).

One explicit stronger test was examined without obtaining the required uniform estimate. At \(x=ir\), set \(u=p=t\) and

\[
a(r)=\frac{t^2r^2+t\sqrt{1+r^2-t^2r^2}}{1-t^2r^2},
\qquad v=-\frac{a(r)}{1-(1+a(r))ir},\qquad q=xv.
\tag{18}
\]

Then \(|v|=t\), \(h_1=-a(r)<0\), and \(g_1=-a(r)(1-ir)\). Thus \(\kappa(h_1)=0\), although \(\operatorname{Re}\sqrt{g_1}>0\). Fixed-rank large-source Laplace asymptotics do exhibit growth of the canonical coefficient in this direction. Their remainder is not uniform when the field is of order \(N\), so they provide no counterexample in the retained annulus. Moreover, the completed inward-cycle allowance is \(\kappa(a_{4,1})\), generally \(O(\delta_N^2)\) here, rather than exactly \(\kappa(h_1)=0\). The nonuniform large-source calculation therefore does not disprove that enlarged comparison. This test remains exploratory; the earlier [large-field fermion note](large-field-fermion-bound.md) already explains why a fixed-rank failure alone is insufficient.

The evaluated antipodal result is evidence for using the full directional half-variance, while the two counterexamples exclude the weaker rooted factors as global fieldwise upper bounds. Neither result removes the remaining complex-scalar macroscopic field contribution. No all-phase confinement theorem, coefficient entropy counterexample, or new equality region is established by this note.
