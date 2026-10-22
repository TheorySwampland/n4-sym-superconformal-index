# Macroscopic binary fields and the full conditional source

Date: 2026-10-22. A fixed smooth deformation of the folded core produces core Bethe logarithms of order \(K=N-1\). The exact binary lift sum consequently has a new quadratic-rank field term. Its real functional is

$$
\boxed{
\mathcal P[\phi]
=\operatorname{Re}\mathcal F[\phi]
+\frac12\int_0^1
|\operatorname{Re}\mathcal H_\phi(s)|\,ds,
\qquad
\mathcal H_\phi(s)
=\int_0^1h(\phi(s)-\phi(t))\,dt.
}
\tag{1}
$$

Here \(\mathcal F\) is the complete complex core functional, and \(h\) is the actual affine-periodic multiplier source. All source modes and the finite physical regulator are retained before taking the limit.

The functional gives an upper bound for the complete conditional one-outlier current, including its fusion and radial boundary contributions. It has a uniform upper excess \(O(\varepsilon^2)\) over \(3\beta/2\), where \(\varepsilon=e^{-\pi\sqrt{15}/2}\). A specific fixed cosine deformation has an actual one-variable Bethe residue whose quadratic modulus rate is strictly larger than \(3\beta/2\). This is a residue of the complete binary numerator, with its interface factors controlled; it is not obtained by replacing a signed product with an unsigned sum.

The same calculation retains an order-one phase gradient in the macroscopic deformation. It does not supply a lower bound for the complete conditional period or for the index after the core variables are integrated. These new deductions await independent review.

## Actual macroscopic core field

Use the physical kernel and regulator

$$
L=-\beta-\frac{\pi i}{5},\qquad p=e^L,\qquad
\beta=\frac{\pi}{\sqrt{15}},\qquad
\delta_N=\frac{\beta}{N^2},\qquad K=N-1.
\tag{2}
$$

Let \(\phi:[0,1]\to[0,1]\) be a fixed smooth increasing diffeomorphism, with \(\phi(0)=0,\phi(1)=1\). Put

$$
s_j=\frac{j+1/2}{K},\qquad
q_j=\phi(s_j),\qquad
d_j=q_j-s_j,\qquad
\bar d_K=\frac1K\sum_jd_j,\qquad w_j=p^{q_j}.
\tag{3}
$$

A fixed profile has minimum spacing \(c_\phi/K\). Its deformation does not shrink with rank.

Write the multiplier identity from the [complete affine pair form](finite-beta-affine-pair-normal-form.md) as

$$
R_{\delta_N}(p^x)
=-e^{2\pi ix}e^{h_N(x)},\qquad
h_N(x)=\sum_{n\ge1}C_{n,N}
(e^{2\pi inx}-e^{-2\pi inx}).
\tag{4}
$$

The chosen logarithm of the actual core Bethe factor is exactly

$$
\boxed{
a_j:=\log A_j^{\rm core}
=2\pi iK(d_j-\bar d_K)
+\sum_{\ell=0}^{K-1}h_N(q_j-q_\ell).
}
\tag{5}
$$

Indeed, the sign \((-1)^{K-1}\) in the product of (4) cancels the midpoint phase before the deformation is introduced. At the undeformed grid the \(h_N\) sum vanishes, so (5) fixes the logarithms continuously from \(a_j=0\). The self term is zero. Pairwise oddness and the centered first term give \(\sum_j a_j=0\) exactly.

Let \(d(s)=\phi(s)-s\), \(\bar d=\int_0^1d(s)\,ds\), and let \(h\) be the zero-regulator limit of (4). Midpoint quadrature gives, uniformly in \(j\),

$$
a_j=K\chi_\phi(s_j)+O_\phi(K^{-1}),
\qquad
\boxed{
\chi_\phi(s)=2\pi i[d(s)-\bar d]+\mathcal H_\phi(s).
}
\tag{6}
$$

The regulator changes \(h_N\) by \(O(\delta_N)\), so it contributes only \(O(K\delta_N)=O(K^{-1})\) to this field estimate. The imaginary affine term in (6) is essential; it is not a bounded periodic correction.

The mean field satisfies

$$
\int_0^1\chi_\phi(s)\,ds=0,\qquad
\int_0^1\operatorname{Re}\mathcal H_\phi(s)\,ds=0.
\tag{7}
$$

The second identity follows from oddness under interchange of \(s,t\).

## Exact binary factor and its quadratic functional

Let

$$
\mathcal C(\mathbf q)=\prod_{j<\ell}W(w_j/w_\ell),\qquad
H_{\mathbf q}(z)=\prod_j
\left[W(z/w_j)+e^{-a_j}W(pz/w_j)\right].
\tag{8}
$$

Thus \(\mathcal C H_{\mathbf q}\) is the complete physical binary numerator. Choose

$$
\eta_j=\mathbf1_{\{\operatorname{Re}a_j<0\}},
\qquad
\mathcal C_\eta
=\mathcal C\,e^{-\sum_j\eta_j a_j}.
\tag{9}
$$

This is an actual core weight:

$$
\mathcal C_\eta
=\prod_{j<\ell}
W(p^{q_j-\eta_j-q_\ell+\eta_\ell}).
\tag{10}
$$

The equality uses the exact commuting period transports, not an approximation to the core interaction. The complete numerator has the exact factorization

$$
\boxed{
\mathcal C H_{\mathbf q}(z)
=\mathcal C_\eta
\prod_j\left[
e^{\eta_j a_j}W(z/w_j)
+e^{-(1-\eta_j)a_j}W(pz/w_j)
\right].
}
\tag{11}
$$

Both exponential coefficients inside every bracket have modulus at most one. The macrofield has been isolated in \(\mathcal C_\eta\) without dropping any binary lift or changing its phase.

Define its modulus

$$
\mathcal M(\mathbf q)
=|\mathcal C_\eta|
=|\mathcal C|
\exp\left[\sum_j(-\operatorname{Re}a_j)_+\right].
\tag{12}
$$

The [macroscopic Coulomb calculation](finite-beta-macrocore-coulomb-functional.md) proves
\(\log\mathcal C=K^2\mathcal F[\phi]+O_\phi(K\log K)\), with the full Gaussian, affine, and periodic source. Equation (6), the Lipschitz property of the positive part, and ordinary quadrature therefore give

$$
\boxed{
\log\mathcal M(\mathbf q)
=K^2\mathcal P[\phi]+O_\phi(K\log K),
}
\tag{13}
$$
$$
\mathcal P[\phi]
=\operatorname{Re}\mathcal F[\phi]
+\int_0^1(-\operatorname{Re}\chi_\phi(s))_+\,ds.
\tag{14}
$$

Equations (7) and (14) prove (1). The quantity in (13) is the weight of the specifically selected physical lift pattern. Equation (11), rather than its modulus alone, is still the conditional source.

Where \(\operatorname{Re}\chi_\phi\) changes sign, (11) has interface factors that must be retained in any lower bound. A general equality between the pressure of the signed conditional integral and (14) is not asserted.

## A uniform bound on the limiting functional

The core functional satisfies the global ordered-transport estimate

$$
\operatorname{Re}\mathcal F[\phi]
\le\frac{3\beta}{2}
+\int_0^1\operatorname{Re}h(s)[d(s)-\bar d]\,ds
-\frac{m_0}{2}\operatorname{Var}(d),
\qquad m_0=2\pi^2-3>0.
\tag{15}
$$

This is proved from the complete real pair curvature in the companion core note; uniform density is not assumed to be stationary.

Put

$$
G_h=\|\operatorname{Re}h\|_{L^2(0,1)},
\qquad
L_h=\|(\operatorname{Re}h)'\|_\infty.
\tag{16}
$$

The baseline integral \(\int_0^1h(s-t)\,dt\) is zero. Hence

$$
\begin{aligned}
\int_0^1|\operatorname{Re}\mathcal H_\phi(s)|\,ds
&\le L_h\int_0^1\!\int_0^1|d(s)-d(t)|\,ds\,dt\\
&\le L_h\sqrt{2\operatorname{Var}(d)}.
\end{aligned}
\tag{17}
$$

Combining (1), (15), and (17), and maximizing the resulting quadratic expression in \(\sqrt{\operatorname{Var}(d)}\), proves

$$
\boxed{
\sup_\phi\mathcal P[\phi]
\le\frac{3\beta}{2}
+\frac{(G_h+L_h/\sqrt2)^2}{2m_0}.
}
\tag{18}
$$

The supremum here is over fixed smooth increasing endpoint-preserving profiles. The full-mode bound \(|C_n|\le2\varepsilon^n/n\) gives explicit constants

$$
G_h^2\le\frac{8\varepsilon^2}{1-\varepsilon^2},
\qquad
L_h\le\frac{8\pi\varepsilon}{1-\varepsilon}.
\tag{19}
$$

Thus the excess in (18) is \(O(\varepsilon^2)\). This is a bound for the actual binary source functional, including its macrofield. It is not a uniform finite-rank estimate over profiles whose derivatives or minimum spacing deteriorate with \(N\).

## The full conditional current retains the same quadratic factor

The factorization also controls the contacted and fused sources. Let \(j\) be a contacted core label, let \(S\) be its complement, and keep

$$
A_k^S=A_k^{\rm core}R(w_j/w_k).
\tag{20}
$$

For the exact two-coordinate source \(\Phi_j(z,z_o)\) of [contact completion](finite-beta-binary-core-contact-completion.md), put \(Y_k=R(z/w_k)R(z_o/w_k)\). Its full binary spectator sum is exactly

$$
\begin{aligned}
\Phi_j(z,z_o)
={}&\mathcal C_\eta\,e^{\eta_j a_j}W(z/z_o)\\
&\times\prod_{k\ne j}
\frac{W(z/w_k)W(z_o/w_k)}{W(w_j/w_k)}
\left[
e^{\eta_k a_k}
+e^{-(1-\eta_k)a_k}
\frac{Y_k}{R(w_j/w_k)}
\right].
\end{aligned}
\tag{21}
$$

Again every displayed exponential coefficient has modulus at most one. Replacing \(z_o\) by \(z/t\) and removing the selected pair factor gives the same identity for the complete scalar fusion source, with its exact coefficient \(r_{\delta_N}\). Thus the core macrofields do not generate a second uncontrolled quadratic exponential in a fusion or radial connector term.

There are only \(O(K)\) remaining insertion factors in (11) or (21). The folded core denominators in (21) have logarithmic norm \(O_\phi(K\log K)\), by the spacing \(c_\phi/K\). All remaining physical ratios range over fixed compact sets. Away from the one selected contact, their phase clearance from a divisor is at least \(c_\phi/K\), so the finite-order gamma and theta singularities cost at most \(\exp[O_\phi(K\log K)]\).

For the selected contact, use the actual physical contour, not separate naive-period and fusion terms. The [local-cycle clearance](finite-beta-contact-local-cycle.md) bounds its selected denominator below by a constant times \(\delta_N/C_N\); the stronger radial gap \(\delta_N/2\) holds only at the phase center. The selected pole has fixed order, so its loss is at most a fixed power of \(C_N/\delta_N\). The contour height is continuous and Lipschitz, and its almost-everywhere two-coordinate Jacobian is \(O(1+C_N)\), as in the [one-cap contact calculation](finite-beta-one-cap-contact-gap.md). A contact activation threshold creates no additional Dirac term in this direct physical pullback.

Choose the legal steepness

$$
C_N=\exp[K(\log K)^2]
\tag{22}
$$

for sufficiently large \(N\). Minimum core spacing ensures that at most one core-outlier edge is active at a given angle. The preceding bounds therefore give, for the complete one-outlier pushforward coefficient \(\mathfrak P_{N}(\mathbf q)\) with respect to the bare folded core measure,

$$
\boxed{
|\mathfrak P_{N}(\mathbf q)|
\le\mathcal M(\mathbf q)
\exp[O_\phi(K(\log K)^2)].
}
\tag{23}
$$

The common fugacity, Weyl, and fixed tangent normalizations have logarithm \(O(N\log N)\) and can be included without changing the rate. In particular,

$$
\boxed{
\limsup_{N\to\infty}
\frac1{K^2}\log|\mathfrak P_N(\mathbf q_\phi)|
\le\mathcal P[\phi].
}
\tag{24}
$$

This direct-current estimate includes the effects represented by the radial fusion boundary term \(E\) in the transported formulation. It does not set \(E\) to zero. It also avoids any arithmetic assumption that the sampled \(q_j\) stay a prescribed distance from an activation threshold. Those artificial separations are unnecessary for the original physical contour and its \(\delta_N/C_N\) bound.

## An explicit fixed cosine profile

Let \(a\) be a fixed real number with \(0<|a|<a_0<1\), and take

$$
\rho_a(x)=1-a\cos(2\pi x),\qquad
F_a(x)=x-\frac{a}{2\pi}\sin(2\pi x),\qquad
\phi_a=F_a^{-1}.
\tag{25}
$$

The map \(F_a\) is the increasing cumulative distribution. Its inverse has the symmetry
\(\phi_a(1-s)=1-\phi_a(s)\). The exact full core action is

$$
\mathcal F[\rho_a]
=S_0-\frac{i(1-C_1)}{2\pi}a
+\left[\frac{V_1-1}{4}-\frac{iC_1}{8\pi}\right]a^2.
\tag{26}
$$

This expression follows from the complete functional: all higher Fourier moments of this density vanish. It is not a truncation of the physical pair kernel.

For this profile, \(\bar d=0\),
\(d(s)=a\sin(2\pi\phi_a(s))/(2\pi)\), and

$$
\mathcal H_{\phi_a}(s)
=-iaC_1\sin(2\pi\phi_a(s)).
$$

Therefore the actual macroscopic core field is

$$
\boxed{
\chi_a(x)=ia(1-C_1)\sin(2\pi x),
\qquad
\operatorname{Re}\chi_a(x)
=a\,\operatorname{Im}C_1\sin(2\pi x).
}
\tag{27}
$$

The coefficient has \(\operatorname{Im}C_1<0\). Thus for \(a>0\) the selected lift is the first half of the density interval; for \(a<0\) it is the second half. Since

$$
\int_0^{1/2}\rho_a(x)\sin(2\pi x)\,dx=\frac1\pi,
$$

the complex action of the selected actual core lift is

$$
\boxed{
\mathcal F_{\rm bin}(a)
=\mathcal F[\rho_a]
-\frac{i(1-C_1)}{\pi}|a|.
}
\tag{28}
$$

Its real part is precisely (1). The absolute value records the change of the selected lift pattern; the complex phase in (28) has not been removed.

## An actual residue with that rate

The selected-weight rate in (28) can be realized by a residue of the complete binary numerator. At the finite sampled cosine profile, the core points satisfy
\(q_{K-1-j}=1-q_j\). Hence the outlier multiplier

$$
A_{\mathbf q}(z)=\prod_jR(z/w_j)
$$

obeys \(A_{\mathbf q}(1)=1\) exactly. Paired factors cancel by inversion; if \(K\) is odd, the unpaired factor is \(R(p^{-1/2})=1\).

The logarithmic derivative at that root is

$$
\left.\partial_u A_{\mathbf q}(p^u)\right|_{u=0}
=2\pi iK(1-aC_{1,N})+O_a(K^{-1}),
\tag{29}
$$

by midpoint sampling of the complete multiplier derivative. Thus the root remains simple. Define the actual conditional Bethe residue

$$
\mathfrak R_{N,a}
=\operatorname*{Res}_{z=1}
\frac{\mathcal C H_{\mathbf q}(z)}{A_{\mathbf q}(z)-1}
\frac{dz}{z}.
\tag{30}
$$

It remains to show that the binary interface factors do not hide a quadratic loss. Factoring the selected term in (11), at \(z=1\), gives

$$
\mathcal C H_{\mathbf q}(1)
=\mathcal C_\eta
\prod_j W(p^{-q_j+\eta_j})\,Z_{N,a},
$$
$$
Z_{N,a}=\prod_j(1+U_j),\qquad
U_j=e^{-(1-2\eta_j)a_j}
R(p^{-q_j})^{1-2\eta_j}.
\tag{31}
$$

The exact core logarithms have the cosine-field expansion

$$
a_j=iKa(1-C_{1,N})\sin(2\pi q_j)
+O_a\!\left(K^{-1}|\sin(2\pi q_j)|\right).
\tag{32}
$$

For the strengthened remainder in (32), midpoint quadrature controls the function and its first derivative. The error is odd and periodic in the outlier variable, by the reflection symmetry of the sampled core. It vanishes at \(0,1/2,1\), so its derivative bound supplies the displayed sine factor.

Also,

$$
|\log|R(p^{-q})||
=|\operatorname{Re}h_N(q)|
\le C\varepsilon|\sin(2\pi q)|,
\tag{33}
$$

using \(|\sin(2\pi nq)|\le n|\sin(2\pi q)|\) and the full coefficient bound. Equations (32)–(33) imply, for all sufficiently large \(K\),

$$
|U_j|\le
\exp[-c_aK|\sin(2\pi q_j)|]
\tag{34}
$$

whenever \(q_j\ne1/2\), with \(c_a>0\) independent of rank. The grid is comparable to a uniform grid, so at most a fixed number of points occur at each scaled distance from the three interfaces \(0,1/2,1\). Their nonzero scaled distances are bounded below. Therefore the convergent products
\(\prod_{m\ge1}(1-e^{-c'_am})\) and
\(\prod_{m\ge1}(1+e^{-c'_am})\)
give constants \(0<c(a)<C(a)<\infty\) such that

$$
\boxed{c(a)\le|Z_{N,a}|\le C(a).}
\tag{35}
$$

If \(K\) is odd, the central factor is exactly \(2\), since its core Bethe factor and \(R(p^{-1/2})\) are both one. It creates no exception. The constants in (35) may depend strongly on the fixed nonzero \(a\); they do not grow with rank.

The other product in (31) contains only \(K\) pair factors, with endpoint vector distances of order \(K^{-1}\), and therefore has logarithm \(O_a(K\log K)\). Combining (28)–(35) proves the actual residue rate

$$
\boxed{
\lim_{N\to\infty}\frac1{K^2}\log|\mathfrak R_{N,a}|
=\operatorname{Re}\mathcal F_{\rm bin}(a).
}
\tag{36}
$$

All binary lifts occur in (31). No lower bound for an unsigned surrogate has been substituted for the product \(Z_{N,a}\).

For \(a>0\), put
\(B_{\mathbb R}=(\operatorname{Re}V_1-1)/4+
\operatorname{Im}C_1/(8\pi)\). Then

$$
\operatorname{Re}\mathcal F_{\rm bin}(a)
-\frac{3\beta}{2}
=-\frac{3\operatorname{Im}C_1}{2\pi}a+B_{\mathbb R}a^2.
\tag{37}
$$

The full-mode estimates give
\(|C_1+i\varepsilon|\le3\varepsilon^2\) and
\(-0.26\le B_{\mathbb R}\le-0.24\). Choosing the fixed amplitude \(a=\varepsilon/\pi\) therefore yields the explicit strict gain

$$
\boxed{
\operatorname{Re}\mathcal F_{\rm bin}(\varepsilon/\pi)
\ge\frac{3\beta}{2}+\frac{\varepsilon^2}{\pi^2}.
}
\tag{38}
$$

This gives a concrete macroscopic obstruction to treating the uniform folded core as a pointwise maximum of the complete binary source or of all its conditional Bethe residues.

## Remaining signed problem

The residue in (30) has its assigned place in the exact one-period primitive, but the completed physical conditional current also contains the other Bethe residues and the transported fusion boundary data. Equation (36) does not show that those terms cannot cancel it.

The phase issue is already visible on the explicit cosine family. For \(a>0\), the linear coefficient in (28) is \(-3i(1-C_1)/(2\pi)\). Its imaginary part is of order one, while the real driving term in (37) is of order \(\varepsilon\). Thus a larger pointwise modulus is not a stationary-phase argument for integration over a macroscopic density domain.

The rigorous results here are the actual macrofield and binary functional, the full conditional-current upper bound (24), the uniform functional bound (18), and the realized residue rate (36). A full-population signed estimate still has to control the macroscopic phase together with the complete period and its outer core boundary current.
