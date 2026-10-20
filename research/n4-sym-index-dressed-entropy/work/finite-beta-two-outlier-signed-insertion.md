# The signed two-outlier insertion

Date: 2026-10-20. Releasing two outliers produces a cancellation absent from the one-outlier formula. The naive quadratic vector-zero saddle vanishes after the three elliptic lifts are summed. The exact lift sum raises the relative zero to order six, giving a nonzero \(K^{-4}\) insertion at the actual finite regulator.

Let \(K=N-2\) and use the same explicit triangular midpoint core as in [the complete one-outlier insertion](finite-beta-full-cap-resummation.md). For the full projected two-outlier fiber of the coupled physical top form,

$$
\boxed{
\mathfrak I_{2,N}
=-\frac{15L^2 w_{2,N}\kappa_N^4}{64\pi^5 K^4}
F_{K,N}(1)^2\,[1+O(K^{-1/2})].}
\tag{1}
$$

The constants \(w_{2,N}\) and \(\kappa_N\) are defined below and are nonzero for all sufficiently large \(N\). The accompanying [physical two-outlier contact estimate](finite-beta-two-outlier-contact-gap.md) controls the complete complement of the saddle region, including all scalar captures, changed core interactions, and the full coupled Jacobian. No globally naive product cap contour is assumed admissible.

This remains a conditional insertion at the specified core. It also yields a physical subcurrent with both outlier angles unrestricted and the remaining core angles in a polynomially small box. It does not control cancellation after all core angles are released.

## Full source and projected fiber

Use

$$
\beta=\frac\pi{\sqrt{15}},\qquad \gamma=\frac\pi5,\qquad
L=-\beta-i\gamma,\qquad p=e^L,\qquad
\delta_N=\frac\beta{N^2},
$$
$$
t=e^{-\delta_N+2i\gamma},\qquad
v=p e^{4i\gamma+\delta_N/2},\qquad tv^2=p^2,
\tag{2}
$$

with the complete pair factor

$$
W_N(x)=\frac{\Gamma_e(tx;p,p)\Gamma_e(t/x;p,p)
\Gamma_e(vx;p,p)^2\Gamma_e(v/x;p,p)^2}
{\Gamma_e(x;p,p)\Gamma_e(1/x;p,p)}.
\tag{3}
$$

The core is

$$
s_j=\frac{j+1/2}{K},\qquad
\epsilon_j=\left\lfloor\frac{(j+1)^2}{2K}\right\rfloor-
\left\lfloor\frac{j^2}{2K}\right\rfloor,\qquad
r_j=s_j-\epsilon_j,\qquad w_j=p^{r_j},
\tag{4}
$$

and

$$
F(z)=\prod_{j=0}^{K-1}W_N(z/w_j),\qquad F_*=F(1),\qquad
\mathcal W_K(\mathbf w)=\prod_{j<\ell}W_N(w_j/w_\ell).
\tag{5}
$$

Let \(z_i(\theta_1,\theta_2,\boldsymbol\theta)\) be the established shortest-path representative with \(C_N=C_0N^4\), and let \(\mathscr J_{ij}=\partial_{\theta_j}\log z_i\). Freeze the core angle parameters at \(-\gamma r_j\), put \(T_J=-L/\gamma\), and define

$$
\mathfrak I_{2,N}=
\int_{\mathbb T^2}
\frac{\mathcal W_N(\mathbf z)}{\mathcal W_K(\mathbf w)}
\frac{\det\mathscr J}{T_J^K}
\frac{d\theta_1\,d\theta_2}{(2\pi i)^2}.
\tag{6}
$$

The determinant uses the same coordinate ordering as the gauge top form. Thus (6) is its actual projected coefficient. A contact can move a core coordinate as well as an outlier; replacing (6) globally by \(F(z_1)F(z_2)W_N(z_1/z_2)\,d\log z_1\,d\log z_2\) would omit that motion and its Jacobian.

## Physical localization

Let \(\Gamma:p\to1\to p^{-1}\) be the strip and let \(D_\pm\) be two fixed sufficiently short cap endpoint arcs. Write \(\Lambda=\Gamma+D_-+D_+\). The two-outlier contact analysis proves:

* On \(\Lambda^2\), all directed height constraints hold already. This includes pairs near opposite endpoints: at the potentially selected scalar phase, the directed height difference is close to \(-2\beta\), so no correction is active. The physical form is the product form there.
* Every connected cheap-edge component contains at most the two outliers and one core vertex. Distinct core residues modulo \(\gamma\) are separated by \(\gamma/K\), whereas cheap edges require residue agreement within \(O(C_N^{-1})\). Long core cascades are impossible.
* An exact finite rational comparison of the resulting components gives a corrected potential loss at least three quarters of the sum of their original cap costs. This comparison retains the potential of each displaced core point.
* The full physical pair clearance is bounded below by a power of \(N^{-1}\), including near scalar poles. After the finitely many singular factors are separated, empirical-potential errors are \(O(\log N)\), and the changed Jacobian rows contribute only a polynomial in \(N\).

Consequently, for some fixed \(g>0\) and \(A<\infty\),

$$
\int_{\mathbb T^2\setminus\Lambda^2}
\left|
\frac{\mathcal W_N(\mathbf z)}{\mathcal W_K(\mathbf w)}
\frac{\det\mathscr J}{T_J^K}
\frac{d\theta_1\,d\theta_2}{(2\pi i)^2}
\right|
\le N^A e^{-gK}|F_*|^2.
\tag{7}
$$

Here \(\Lambda^2\) denotes the corresponding parameter region. Thus it remains to compute the signed product integral on \(\Lambda^2\). A globally naive two-cap product can meet mutual chiral poles; it is neither introduced nor needed in (7).

## Three local lifts

The exact one-outlier factorization and transport are

$$
\frac{F(p^u)}{F_*}
=\cos^2(\pi Ku)\,e^{\pi iKu^2+E_K(u)},\qquad
E_K(0)=0,
\tag{8}
$$

with uniformly bounded analytic derivatives on a fixed neighborhood of \([-1,1]\), and

$$
F(pz)=A_K(z)F(z),\qquad
A_K(p^u)=e^{2\pi iKu}[1+O(Ke^{-cK})].
\tag{9}
$$

The approximation and its fixed-order derivatives are uniform on smaller fixed complex neighborhoods. The actual pair transport is

$$
W_N(px)=R_N(x)W_N(x),\qquad
R_N(px)=R_N(x),\qquad
R_N(x^{-1})=R_N(x)^{-1},
\tag{10}
$$

where

$$
R_N(x)=-x\frac{\theta(tx;p)\theta(vx;p)^2}
{\theta(t/x;p)\theta(v/x;p)^2},\qquad R_N(1)=-1.
\tag{11}
$$

Expanding the cosine in (8) gives three Gaussian saddles at \(p^a\), \(a=-1,0,1\), with local weights

$$
w_{-1}=\frac14,\qquad w_0=\frac12,\qquad w_1=\frac14.
\tag{12}
$$

Each corner saddle includes its strip half and cap half. Their inherited contour orientations give the same full Gaussian orientation. The relation \(F(p^{\pm1})=F_*\) fixes the completed-square phase, as in the one-outlier calculation.

For precision, the logarithmic contour runs from \(1+d\lambda_0\) through \(1,-1\) to \(-1-d\lambda_0\), where \(d=7/20+i\sqrt{15}/4\). Each of the three quadratic phases decays at both ends. The pair kernel is holomorphic on a fixed neighborhood of the product of this short contour and itself; all its integer vector zeros are harmless. The local contours can therefore be deformed to common Gaussian paths without crossing a pole. Nonstationary pieces admit repeated integration by parts, and the cap cut endpoints are exponentially small. This gives the full stationary expansion, not just a leading estimate whose unspecified error could conceal the cancellation below.

At a saddle pair \((a,b)\), write \(z_1=p^{a+u}\), \(z_2=p^{b+v}\). After (9) cancels the corresponding fast harmonics, the slow one-body amplitudes are the same \(e^{E_K(u)+E_K(v)}\), up to exponentially small errors. The pair factor is exactly

$$
W_N(p^{a-b+u-v})
=R_N(p^{u-v})^{a-b}W_N(p^{u-v}).
\tag{13}
$$

## Exact cancellation and effective relative zero

Set

$$
M(R)=\sum_{a=-1}^1w_aR^a
=\frac12+\frac14(R+R^{-1})
=\frac{(1+R)^2}{4R}.
\tag{14}
$$

Since \(M(R^{-1})=M(R)\), summing all nine saddle-pair amplitudes produces the exact local effective kernel

$$
\boxed{
\widehat W_N(u-v)
=W_N(p^{u-v})\,
\frac{[1+R_N(p^{u-v})]^4}{16R_N(p^{u-v})^2}.}
\tag{15}
$$

This identity retains the full pair interaction. At zero separation, its two lift sums both vanish because \(R_N(1)=-1\). In particular, the coefficient one would obtain by retaining only the ordinary quadratic vector zero cancels:

$$
\sum_{a,b}w_aw_b(-1)^{a-b}
=\left(\frac12-\frac14-\frac14\right)^2=0.
\tag{16}
$$

Define the actual finite-regulator constants

$$
w_{2,N}=\lim_{u\to0}\frac{W_N(p^u)}{u^2},\qquad
\kappa_N=\left.\frac{d}{du}\log R_N(p^u)\right|_{u=0}.
\tag{17}
$$

The logarithm is any local branch; its derivative is unambiguous. Then

$$
\widehat W_N(x)=\frac{w_{2,N}\kappa_N^4}{16}x^6+O(x^7),
\tag{18}
$$

uniformly for small \(x\). In fact the effective kernel is even, but the displayed remainder already suffices. The original vector zero has order two, and the two lift sums add four further powers. In particular, both its quadratic and quartic Taylor coefficients vanish exactly. The candidate \(K^{-2}\) contribution from the Gaussian second moment and the candidate \(K^{-3}\) contribution from the Gaussian fourth moment are therefore both zero. Multiplication by the smooth one-body amplitude cannot restore either degree, because the effective pair kernel already starts at degree six.

Both constants are finite and nonzero for large \(N\). The vector identity gives the explicit formula

$$
w_{2,N}
=-L^2(p;p)_\infty^4\,
\Gamma_e(t;p,p)^2\Gamma_e(v;p,p)^4\ne0.
\tag{19}
$$

Nonvanishing of \(\kappa_N\) at the present physical parameters is certified below.

## Gaussian coefficient

Using (15), the complete local saddle sum is, to any required asymptotic order,

$$
\left(-\frac L{2\pi i}\right)^2 F_*^2
\int_{\mathbb R^2}
 e^{\pi iK(u^2+v^2)+E_K(u)+E_K(v)}
\widehat W_N(u-v)\,du\,dv,
\tag{20}
$$

where the Gaussian integrals are understood by the above local contour deformation. The common minus signs come from the two inherited decreasing logarithmic orientations.

The required moment is

$$
\int_{\mathbb R^2}(u-v)^6e^{\pi iK(u^2+v^2)}\,du\,dv
=\frac{15}{\pi^3K^4}.
\tag{21}
$$

For example, rotate both variables by \(e^{i\pi/4}\) and scale by \(K^{-1/2}\). The contour measures and sixth power have product phase one. The remaining real Gaussian difference has variance \(1/\pi\) and sixth moment \(15/\pi^3\).

Since \(E_K(0)=0\), its bounded analytic derivatives change the leading term only by relative \(O(K^{-1/2})\). Combining (18)--(21) gives

$$
\left(-\frac L{2\pi i}\right)^2
\frac{w_{2,N}\kappa_N^4}{16}
\frac{15}{\pi^3K^4}F_*^2
=-\frac{15L^2w_{2,N}\kappa_N^4}{64\pi^5K^4}F_*^2.
\tag{22}
$$

The arbitrary-order nonstationary remainder and (7) are smaller than this term. This proves (1).

## Certified nonvanishing

Write \(D(z)=z\partial_z\log\theta(z;p)\). Then

$$
\kappa_N=L[1+2D(t)+4D(v)].
\tag{23}
$$

At zero regulator, with \(\zeta=e^{2\pi i/5}\), theta quasiperiodicity gives

$$
\kappa_0=L[-3+2D(\zeta)+4D(\zeta^2)].
\tag{24}
$$

For \(|z|=1\), use the absolutely convergent series

$$
D(z)=-\frac z{1-z}
-\sum_{n=1}^\infty
\left[\frac{zp^n}{1-zp^n}-\frac{p^n/z}{1-p^n/z}\right].
\tag{25}
$$

Truncating each series after \(M\) terms produces the rigorous tail bound

$$
|\kappa_0-\kappa_0^{[M]}|
\le\frac{12|L|\,|p|^{M+1}}
{(1-|p|)(1-|p|^{M+1})}.
\tag{26}
$$

The reproducible interval calculation in [the coefficient script](finite_beta_two_outlier_coefficient.py), run with `uv run`, uses 160-bit Arb arithmetic and \(M=40\). It gives

$$
\kappa_0^{[40]}
=0.028648947599584\ldots
+6.282989367353776\ldots\,i,
\qquad \text{tail bound}<8.0\times10^{-14},
\tag{27}
$$

with rounding radii below \(10^{-43}\), and certifies \(\operatorname{Im}\kappa_0>6\). Analytic dependence on \(\delta_N\to0\) then proves \(\kappa_N\ne0\) for all sufficiently large \(N\). This is a fixed-parameter coefficient certificate, not a fit to finite-rank data.

## Core integration and limitation

To retain the cancellation with a simple uniform perturbation estimate, choose core-angle intervals of length \(\varepsilon_N=N^{-10}\) around (4), and leave both outlier angles unrestricted. The finite sine-product perturbation bound from the one-outlier note gives an absolute change \(O(K^2\varepsilon_N)|F_*|^2\) on the local product region. Relative to the now smaller \(K^{-4}|F_*|^2\) saddle, this is \(O(K^6\varepsilon_N)=o(1)\). The core pair factor changes relatively by \(1+O(N^3\varepsilon_N)\). The contact localization and its strict gap are stable under these much smaller angular perturbations.

Thus the resulting actual \(N\)-dimensional subcurrent \(\mathcal Q_N^{(2)}\) has signed integral

$$
\boxed{
\int_{\mathcal Q_N^{(2)}}\Omega_N
=\mathscr N_{N,\delta_N}\,\mathcal W_K(\mathbf w)F_*^2
\left(\frac{\varepsilon_NT_J}{2\pi i}\right)^K
\left[-\frac{15L^2w_{2,N}\kappa_N^4}{64\pi^5K^4}\right]
[1+O(K^{-1/2})].}
\tag{28}
$$

The established core and outlier normalizations imply

$$
\log|\mathcal W_K(\mathbf w)F_*^2|
=N^2\frac{3\beta}{2}+O(N\log N).
\tag{29}
$$

The remaining factors in (28) have only \(O(N\log N)\) logarithmic cost. Hence this unrestricted two-outlier subcurrent is nonzero for large \(N\) and has rate \(3\beta/2\), despite the exact cancellation of its naive leading saddle.

The passage from one to two outliers is therefore not a multiplication of independent insertion factors. The full pair kernel and elliptic lift sum change the polynomial power from the ordinary vector-zero prediction to \(K^{-4}\). Extending the result to a growing number of released coordinates requires new control of the larger contact components and of the remaining signed core integral; no such iteration is asserted here.
