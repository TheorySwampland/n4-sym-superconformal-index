# A nonzero complete-angle binary-core current

Date: 2026-10-22. A physical subcurrent with one unrestricted angle and all binary lifts of a folded midpoint core has a nonzero signed asymptotic. The statement includes integration over the full product of shrinking folded core boxes, the physical contact deformation, its scalar fusion terms, and both kinds of outer core faces. Its leading term comes from the surviving fusion face, whose coefficient is nonzero in all five integer classes. The strip Bethe residue is exponentially smaller.

The physical representative used here has contact steepness \(C_N=\exp[K\log^2(K+1)]\), where \(K=N-1\). This is an admissible member of the established coupled-cycle construction. The theorem does not assert the same asymptotic for the previously fixed choice \(C=C_0N^4\). Nor does a nonzero restricted-core subcurrent establish the pressure of the complete index: cancellation against the remaining core configurations is still uncontrolled. The deductions and their companion inputs await independent review.

## Physical subcurrent

Keep the actual balanced parameters

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac{\pi}{5},\qquad
L=-\beta-i\gamma,\qquad p=e^L,
$$
$$
K=N-1,\qquad
\delta_N=\frac{\beta}{N^2},\qquad
t=e^{-\delta_N+2i\gamma},\qquad
v=pe^{\delta_N/2+4i\gamma}.
\tag{1}
$$

The complete physical pair \(W_\delta\), its multiplier \(R_\delta\), and all fugacity and Weyl factors are retained. In particular, \(W_\delta(px)=R_\delta(x)W_\delta(x)\); no scalar-only replacement is made.

Let

$$
s_j=\frac{j+1/2}{K},\qquad
w_j^*=p^{s_j},\qquad
\xi_j^*=-\gamma s_j,\qquad 0\leq j<K.
\tag{2}
$$

Around every \(\xi_j^*\), take an increasing-angle interval \(I_j\) of length
\(\varepsilon_N=N^{-5}\), centered at \(\xi_j^*\). Put
\(\mathcal Q_N=\prod_j I_j\). For each folded core coordinate retain both strip lifts, at angles \(\xi_j\) and \(\xi_j+\gamma\), with their original orientations. These \(2^K\) boxes are disjoint for large \(N\).

The marked outlier runs through its complete physical angle. Use the original shortest-path contact representative with

$$
\boxed{C_N=\exp[K\log^2(K+1)].}
\tag{3}
$$

Denote the resulting subcurrent by \(\mathcal P_N^{\mathrm{bin,full}}\). The outlier's complete cap, every physically active contact, and any moved core coordinate belong to this subcurrent. It is not the naive product of the core boxes with an undeformed cap.

Write

$$
b=\frac{\beta}{\gamma},\qquad
\mu=\bigwedge_{j=0}^{K-1}\frac{(b+i)d\xi_j}{2\pi i},\qquad
\mathcal V_N=\int_{\mathcal Q_N}\mu
=\left(\frac{(b+i)\varepsilon_N}{2\pi i}\right)^K,
$$
$$
\mathcal W_K^*=\prod_{j<k}W_{\delta_N}(w_j^*/w_k^*).
\tag{4}
$$

Let \(\mathscr N_{N,\delta_N}\) be the unchanged common fugacity and Weyl normalization of the original physical form. The source decomposition below is multiplied by this factor at the end.

## Leading coefficient

Use the exact scalar residue \(\mathfrak r_s\) of [the signed scalar endpoint calculation](finite-beta-binary-scalar-residue-asymptotic.md), evaluated at (1). It includes the entire binary multiplier, the full scalar coefficient, and all gamma factors. Define

$$
M=\left\lfloor\frac{2K}{5}+\frac12-\frac{4K}{5(K+1)^2}\right\rfloor,
\qquad
s_K=\frac{M-1/2}{K}.
\tag{5}
$$

For \(r=K\bmod5\), put

$$
\xi_r=(1/2,\,9/10,\,3/10,\,7/10,\,1/10)_r,
\qquad s_K=\frac25-\frac{\xi_r}{K}.
\tag{6}
$$

The five constants needed below are fixed by the full zero-regulator source. Set

$$
\alpha=\frac{25-5i\sqrt{15}}{32},\qquad
\kappa_{\mathrm J}=1-\alpha=\frac{7+5i\sqrt{15}}{32},
\qquad
q_*=\frac1{R_0(t_0p^{2/5})},\qquad t_0=e^{2\pi i/5}.
\tag{7}
$$

For a real additive argument \(u\), write
\(R_{\mathrm s}(u)=R_0(p^u)\) and \(R_{\mathrm t}(u)=R_0(t_0p^u)\). The function

$$
f(u)=
\frac{W_0(t_0p^u)W_0(p^u)}
{1-e^{2\pi iu}}\,
\frac{1+R_{\mathrm t}(u)^{-1}}{R_{\mathrm s}(u)}
\tag{8}
$$

extends as a holomorphic unit through \(u=0\) on the required interval. Its scalar pole, vector double zero, and displayed simple zero are combined before taking the continuation. Define the natural transport coefficient by

$$
\mathfrak h=
\int_{-3/5}^{2/5}\frac{f'(u)}{f(u)}\,du
+\int_0^1
\frac{R_{\mathrm s}'(u)}{R_{\mathrm s}(u)}
\frac{R_{\mathrm t}(u)}{1+R_{\mathrm t}(u)}\,du.
\tag{9}
$$

The second quotient extends through the scalar pole. Formula (9) fixes the phase directly; it does not replace either integral by a newly chosen principal logarithm.

For \(\xi>0\), set

$$
\boxed{
\mathcal C(\xi)=
1-\kappa_{\mathrm J}(1-q_*)
\sum_{\ell=0}^{\infty}q_*^\ell
e^{\alpha\mathfrak h(\xi+\ell)}
\frac{e^{2\pi i\alpha(\xi+\ell)}-1}
{2\pi i\alpha(\xi+\ell)},
\qquad
\mathcal C_r=\mathcal C(\xi_r).
}
\tag{10}
$$

The two geometric ratios obtained by splitting the numerator have modulus below \(0.46\). Thus (10) is absolutely convergent. The [five-class coefficient proof](finite-beta-activation-class-gap.md), with its [full-source interval certificate](finite-beta-activation-class-certificate.py), encloses the actual Fourier expressions, their analytic tails, and the tails of this series. It proves, in the order (6),

$$
|\mathcal C_r|>
(1.71,\,6.93,\,0.344,\,3.66,\,0.625)_r.
\qquad\text{In particular,}\qquad
\boxed{\min_r|\mathcal C_r|>0.3.}
\tag{11}
$$

The certificate also covers a fixed neighborhood of the limiting regulator and endpoint parameters. Its use here therefore applies to the actual sequence (1), not only to a formal value at \(\delta=0\).

## Complete-angle theorem

For every sufficiently large integer \(N\), the physical current defined above satisfies

$$
\boxed{
\begin{aligned}
\int_{\mathcal P_N^{\mathrm{bin,full}}}\Omega_N
={}&-\mathscr N_{N,\delta_N}\,
\mathcal W_K^*\,\mathcal V_N\,
\mathcal C_{K\bmod5}\,\mathfrak r_s\\
&\times\left[1+O\!\left(\frac{\log^2K}{K}\right)\right].
\end{aligned}
}
\tag{12}
$$

The scalar residue has the complete signed expansion

$$
\mathfrak r_s=
(-1)^{K-M}\frac{L}{2\pi K}\,
\frac{[e^{B_{\delta_N}}\mathcal E_{\delta_N}(s_K)]^K}
{1-R_{\delta_N}(tp^{s_K})^{-1}}
\,[1+O(K^{-1})],
\tag{13}
$$

where the nonzero \(\mathcal E_\delta\) and \(B_\delta\) are the explicit full-source integrals in equations (13) and (15) of the scalar endpoint note. Equations (11)–(13) retain both the complex phase and the leading coefficient in every integer class. In particular, (12) is nonzero for all sufficiently large \(N\).

The established midpoint-core normalization has
\(\log|\mathscr N_{N,\delta_N}\mathcal W_K^*|
=(3\beta/2)N^2+O(N\log N)\).
The box volume contributes \(O(N\log N)\), and (13) contributes only \(O(N)\). Consequently

$$
\boxed{
\lim_{N\to\infty}\frac1{N^2}
\log\left|
\int_{\mathcal P_N^{\mathrm{bin,full}}}\Omega_N
\right|
=\frac{3\beta}{2}.
}
\tag{14}
$$

## Exact physical identity

The proof starts with [physical scalar-source cancellation](finite-beta-physical-scalar-source-cancellation.md), which holds at every point of \(\mathcal Q_N\). With its full Bethe-residue sum \(\mathcal B(\mathbf q)\), old contact connector \(\mathfrak b\), and radial fusion connector \(\mathfrak e\), the unnormalized current is exactly

$$
\mathcal I_{\mathrm{phys}}
=-\int_{\mathcal Q_N}\mathcal W_K(\mathbf q)
\mathcal B(\mathbf q)\,\mu
+\int_{\partial\mathcal Q_N}(\mathfrak b-\mathfrak e).
\tag{15}
$$

This identity already includes the complete outlier period, all scalar and doubled-flavor bands, the exact hole factors, and the full physical Jacobian. The two scalar residues of the naive period have canceled against the right fusion and the radially transported left fusion. The new radial face \(\mathfrak e\) remains in (15); it is independent of \(C_N\).

At the midpoint grid,
\(\mathcal B=\mathfrak r_1+\mathfrak r_{-1}
+\mathfrak r_{-\sqrt\rho}\), with \(\rho=p^{1/K}\).
The [negative-torsion bound](finite-beta-negative-torsion-bound.md) gives

$$
|\mathfrak r_{-1}|+|\mathfrak r_{-\sqrt\rho}|
\leq C e^{-7K}|\mathfrak r_1|.
\tag{16}
$$

The scalar endpoint theorem proves a strict gap
\(\Delta_s>1/2\) between the scalar and strip bases. Hence the entire Bethe bulk is exponentially smaller than \(\mathfrak r_s\). This comparison is used only after retaining the physical fusion face.

## Fusion face and integration over the box

At the grid the coefficient of \(d\mathfrak e\), relative to
\(\mathcal W_K^*\mu\), is

$$
r_{\delta_N}\sum_{j=0}^{M-1}
\left[F_j(0)-\kappa_{\mathrm J}F_j(D_j)\right].
\tag{17}
$$

Here \(F_j\) is the complete fused source, \(F_j(0)=Q(t)T_j\), and \(D_j\) is its actual radial cap displacement. These definitions and their exact labeled transfer are in equations (32)–(37) of the source-cancellation note.

[The fusion boundary-layer theorem](finite-beta-binary-fusion-boundary-layer.md) evaluates (17). The whole cap-label action has a uniformly positive derivative exceeding \(1/3\) after the full Fourier and lift corrections are included. This supplies a global tail bound. In the remaining endpoint layer, the omitted core-grid zero must be kept exactly; its factor is

$$
\frac{1-e^{2\pi iKh}}{K(1-e^{2\pi ih})}.
\tag{18}
$$

At \(h=\alpha(\xi_r+\ell)/K+O(K^{-2})\), this yields the factor in (10). It is not replaced by a first Taylor term. Matching the endpoint layer to the global tail proves

$$
\frac{d\mathfrak e}{\mathcal W_K^*\mu}
=\mathcal C_{K\bmod5}\mathfrak r_s
\left[1+O\!\left(\frac{\log^2K}{K}\right)\right]
\quad\text{at the midpoint grid}.
\tag{19}
$$

The [off-grid period and box estimate](finite-beta-binary-offgrid-period.md) transfers this signed statement to the complete folded box. It uses the exact off-grid source, not a continued midpoint shift identity. In an endpoint window, the full top and cap terms have uniform logarithmic derivative bounds, and the geometric envelope has bounded ratio to the nonzero combined signed coefficient by (11). The first variation integrates to zero on the centered product box. For additive box radius \(\eta=O(N^{-5})\), the resulting relative error is

$$
O(K^4\eta^2\log^2K)=O(N^{-6}\log^2N).
\tag{20}
$$

For the remaining labels, the actual spectral clearance is at least \(c/K\). The whole-source logarithmic change is at most \(CK^3\eta=O(K^{-2})\), so the global cap tail persists uniformly throughout the boxes. The Bethe bulk has its own grouped off-grid stability estimate. Thus neither a large unsigned cap envelope nor an unproved interchange of the midpoint formula with core integration is used in (19)–(20).

## The old connector and the choice of representative

[The connector steepness theorem](finite-beta-binary-core-connector-steepness.md) proves, with the exact hole factors retained, that the old paired-face source norms divided by the actual core weight are at most \(\exp[O(K\log K)]\), uniformly for every \(C\geq C_0N^4\). The selected scalar pole is cleared before the norm is taken, and common dilation does not increase its order.

After the two faces of each core box are paired, their bound contains the complete box volume and \(C^{-1}(1+\log C)\). At (3), the old connector is therefore negligible relative to the scalar leading term, with relative bound

$$
\exp[-K\log^2(K+1)+O(K\log K)].
\tag{21}
$$

The coupled-cycle pole-avoidance argument requires a lower bound on \(C\) and remains valid for every larger finite value. Equation (3) consequently specifies an actual admissible physical representative. No factor involving its large Jacobian has been omitted: the exact current identity (15) and the paired-face estimate already include that Jacobian.

Combining (15)–(21), restoring the unchanged normalization, and using the uniform nonzero coefficient (11) proves (12). The independent fusion face \(\mathfrak e\) was evaluated rather than suppressed by the choice of steepness.

## Scope

The result frees the outlier's entire angle while summing every binary lift and integrating every folded core box. It supplies a signed nonzero physical current, including its contact correction, rather than an open cap segment or an auxiliary residue alone.

The other \(K\) folded core positions still lie in shrinking neighborhoods of the uniform grid. No estimate here compares their union with the complete core torus or excludes cancellation against its complement. The argument also uses the explicitly steeper representative (3); the available old-connector estimate does not establish (12) for \(C=C_0N^4\). These are the remaining limitations when relating this subcurrent to the full physical index.
