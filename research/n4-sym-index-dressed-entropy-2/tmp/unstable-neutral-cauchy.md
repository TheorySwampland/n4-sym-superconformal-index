# Macroscopic Cauchy extraction with the complete higher bath

Date: 2026-10-28. Thirteenth analytic batch, baseline \(\texttt{5ef911a}\). Status: a complete macroscopic first-mode coefficient extraction is proved uniformly on the whole higher-neutral-marker circle needed to reconstruct the actual all-mode insertion. Every higher physical mode and every auxiliary field region is retained. This supplies a high-order extraction theorem, rather than differentiating a previous \(O(e^{-cN})\) error. The separate neutral-moment companion owns the final all-mode coefficient convolution and its actual band conclusion. New derivations await independent review.

The unit entry and twelfth continuation were read in full. The [strong filtered amplitude](../work/complex-gauge-neighborhood.md), [complete critical Toeplitz debit](../work/toeplitz-critical-debit.md), and newly completed [complex stable bath](../work/complex-background-amplitude.md) are used as inputs. Only the changed complex-center domain, joint field partition, and macroscopic Cauchy extraction are proved here. The Markdown style skill is used. No numerical scan, unchanged-proof review, report edit, or commit was performed.

## Exact coefficient family

Keep the original physical substitution \(q=xuv/p\), the entire letter \(f\), and the exact SU subtraction

\[
\Gamma(X)=\sum_{m\ge1}\frac{f_m(X)}m,\qquad
a_m=\Lambda\mathfrak q^m,\qquad
Q_N=\sum_{m\ge1}\frac{a_m}{m}|p_m|^2.
\tag{1}
\]

Write

\[
a=a_1,\qquad F=f_1-1,\qquad
D=1+a-f_1=a-F,\qquad
\lambda=\frac aD,
\]
\[
Q_{1,N}=a|p_1|^2,\qquad Q_{>,N}=Q_N-Q_{1,N}.
\tag{2}
\]

The useful family is the actual first-mode power with every higher neutral occupation still marked:

\[
\boxed{
P_{N,j}(\tau;X)=
\int_{SU(N)}e^{S_N(X,U)}
e^{-Q_N(U)}e^{\tau Q_{>,N}(U)}
\frac{Q_{1,N}(U)^j}{j!}\,dU.}
\tag{3}
\]

It is entire in \(\tau\) at each finite rank. The exact all-mode neutral coefficient is

\[
\boxed{
H_{N,k}(X)=
\sum_{j+\ell=k}[\tau^\ell]P_{N,j}(\tau;X).}
\tag{4}
\]

Thus (3) does not replace the all-mode degree by the first-mode degree. It is an exact generating interface for the complete remaining occupations.

Let the external variables range over a fixed compact strict physical family satisfying

\[
\operatorname{Re}f_1-1\ge e_0>0,\qquad
\operatorname{Re}f_m\le1-\eta_0\quad(m\ge2),
\qquad
|f_m|\le C_f r_f^m,
\tag{5}
\]

with \(r_f<\mathfrak q<1\). Choose \(F_0\ge1\) such that \(|F|\le F_0\) uniformly. Fix \(0<c<e_0/2\), and use the complete higher-marker circle

\[
\boxed{|\tau|=R_\tau=1-c/a.}
\tag{6}
\]

All these choices precede the rank limit. The fixed \(\Lambda\) is sufficiently large for the estimates below. In particular, \(R_\tau>0\) and

\[
\beta_m(\tau;X):=f_m(X)-a_m(1-\tau)
\]

satisfies

\[
\operatorname{Re}\beta_m
\le1-\eta_0-a_m(1-R_\tau)<1
\quad(m\ge2).
\tag{7}
\]

Define the complete prefactor

\[
\boxed{
G_\Lambda(\tau;X)=
\frac{e^{-\Gamma(X)}}D
\prod_{m\ge2}(1-\beta_m(\tau;X))^{-1}.}
\tag{8}
\]

Its product converges normally and is nonzero on the closed disk \(|\tau|\le R_\tau\).

## Macroscopic coefficient theorem

Fix any

\[
0<w_-<w_+<1/4.
\tag{9}
\]

For all sufficiently large fixed \(\Lambda\), uniformly on the complete external family, the complete circle (6), and all integers \(j\) satisfying

\[
aw_-\le \frac j{N^2}\le aw_+,
\]

one has

\[
\boxed{
P_{N,j}(\tau;X)
=G_\Lambda(\tau;X)\lambda(X)^j
\{1+O(e^{-c_*N})\}.}
\tag{10}
\]

Every integer rank is included. The first-mode power in (3) is already integrated over the whole original gauge cycle, with the complete higher marked bath. No modulus is substituted for the signed amplitude in (10).

There is also a complete bound for all smaller or larger first degrees. If \(d_0>0\) is fixed and

\[
t(X)=1-\frac{\operatorname{Re}F(X)+d_0}{a}>0,
\tag{11}
\]

then, uniformly on (6),

\[
\boxed{|P_{N,j}(\tau;X)|\le C\,t(X)^{-j}
\quad(j\ge0,\ N\ge2).}
\tag{12}
\]

This includes \(j=0\) and requires no asymptotic formula there. The constant may depend on the fixed \(\Lambda\), but has no rank dependence.

## The complete conditional linear source

For a complex \(z\), define the normalized U integral

\[
\mathcal K_N(z;\tau,X)
=e^{-\Gamma}\int_{U(N)}
\exp\left[
-(a-f_1)|p_1|^2+Na z(p_1+p_{-1})
+\sum_{m\ge2}\frac{\beta_m}{m}|p_m|^2
\right]dU.
\tag{13}
\]

This is also the SU integral with the common rotation of the first linear slots averaged. The unaveraged SU linear-source integral is not identified with (13). All balanced coefficients extracted from (13) are exactly those of (3), because their gauge weights are invariant under common rotation.

Choose \(r_0<1/2\) and a fixed \(C_z<\infty\). The new domain needed here is

\[
|\operatorname{Re}z|\le r_0,\qquad
|\operatorname{Im}z|\le C_z/a.
\tag{14}
\]

For sufficiently large fixed \(\Lambda\), the complete conditional amplitude is

\[
\boxed{
\mathcal K_N(z;\tau,X)=
G_\Lambda(\tau;X)
\exp\left(\frac{N^2a^2z^2}{D}\right)
\{1+O(e^{-cN})\},}
\tag{15}
\]

uniformly on (14) and the entire higher-marker circle. The small complex normal thickness in (14) is sufficient for the Cauchy saddle below. It is not obtained by asserting a fixed complex neighborhood independent of the filter strength.

## Joint first-field and higher-bath completion

Put

\[
b=a-f_1,\qquad d=\frac{az}{D},\qquad
\gamma=\operatorname{Re}(1/b),\qquad h=\operatorname{Im}d.
\]

The physical first-source bound and (14) give, uniformly,

\[
|h|\le C_h/\Lambda,\qquad
\gamma\asymp\Lambda^{-1},\qquad
L_1=h^2(1+\gamma^{-1})\le C_L/\Lambda,
\qquad
u=h/\gamma=O(1).
\tag{16}
\]

The real first equilibrium density \(1+2\operatorname{Re}d\cos\theta\) has a fixed positive margin.

Use the exact negative-double-trace Fourier Gaussian for the first mode, and shift its two complexified coordinates by \(iNb\,d\). For each higher mode use the complete optimal Gaussian cycle of the complex-background theorem. In its notation, the higher Gaussian has positive comparison precision

\[
Q_m^{\rm G}=
\frac{|2-\beta_m|-|\beta_m|}{2}>0
\]

in the finite head, with the standard strictly positive tail precision. Let

\[
\mathcal A_\beta(Z)^2
=\sum_{m\ge2}e^{2\sigma m}|\beta_m||Z_m|^2.
\]

The circle geometry \(|\tau|\le R_\tau<1\) gives the quantitative input

\[
L_{\max}\le C_1(1+\Lambda),\qquad
L_\Sigma\le C_2(1+\Lambda)
\tag{17}
\]

from the complete complex-background theorem. Consequently, for any fixed \(\delta>0\), the full higher-field region \(\mathcal A_\beta>\delta N\) has comparison-Gaussian mass at most

\[
C_\Lambda
\exp\left[-\frac{\delta^2N^2}{4C_1\Lambda}\right]
\tag{18}
\]

for \(\Lambda\ge1\). Every higher Gaussian plane is included.

The exact normalized integrand, after the real Toeplitz Schur comparison but before completing the first real square, has the first-field factor

\[
\exp\left[
N^2h^2+2Nh\operatorname{Re}\xi-\gamma|\xi|^2
\right].
\tag{19}
\]

This expression is essential. Replacing it everywhere by its completed-square cost \(e^{N^2L_1}\) would lose the estimate in the region with small first field and a large higher bath.

Choose a fixed central higher radius \(\delta>0\) compatible with the explicit inner and outer Toeplitz circles in the complex-background theorem. Then choose a fixed first radius \(\delta_0>0\), sufficiently small for those same circles and also satisfying

\[
2C_h\delta_0
<\frac{\delta^2}{16C_1}.
\tag{20}
\]

The bounded mixed field space is partitioned as follows.

* If \(|\xi|\le\delta_0N\) and \(\mathcal A_\beta\le\delta N\), the exact Hankel-tail Toeplitz formula gives the full Gaussian normalization with relative \(O(e^{-c_0N})\) error. The first real density margin and the complete higher analytic norm control both circles.
* If \(|\xi|<\delta_0N\) but \(\mathcal A_\beta>\delta N\), retain (19). Its positive cost is at most
  \[
  N^2\left(C_h^2/\Lambda^2+2C_h\delta_0/\Lambda\right).
  \]
  By (18)–(20), the entire higher-field complement is exponentially small at speed \(N^2/\Lambda\).
* On a bounded region with \(|\xi|\ge\delta_0N\), the first imaginary Fourier coefficient of the Toeplitz source is \(h+\xi/N\), whose modulus is at least \(\delta_0/2\) for sufficiently large fixed \(\Lambda\). Higher modes cannot cancel its flat Fourier \(L^2\) norm. The complete critical Toeplitz debit therefore supplies a fixed loss \(d_*>0\), including real potentials with gapped or infeasible formal equilibrium density. The normalized higher fields lie in one compact analytic family. This loss absorbs the global first square cost \(C_L/\Lambda\).

For completeness, the whole joint exterior is also controlled. The first comparison Gaussian has mean \(Nu\) and variance \(O(\Lambda)\); the higher comparison norm satisfies (17). Therefore

\[
\mathbb E\exp\left[
\frac{c}{\Lambda}
\left(|\xi-Nu|^2+\mathcal A_\beta^2\right)\right]
\le C_\Lambda.
\tag{21}
\]

Choose a fixed large outer radius \(R\), after (16) and (17), so its Gaussian loss exceeds \(C_L/\Lambda\). The entire region
\(|\xi|+\mathcal A_\beta>RN\) is then exponentially small. The remaining bounded first-field annulus is exactly the third region above; no high-field end cap remains.

All choices have a consistent order: fix the physical family and analytic strip, choose \(\delta\), choose \(\delta_0\) using (20), choose the joint outer radius, and then make the fixed \(\Lambda\) sufficiently large for the signed annulus loss and the small normal costs. The first-annulus Toeplitz potential family is compact independently of increasing \(\Lambda\): its normalized Fourier fields are bounded by the chosen outer radius, and its first phase force is bounded below by \(\delta_0/2\).

The complete central complex Gaussian has first precision \(1+1/b\) and higher precisions \(\omega_m(1-\beta_m)\). Its total mass is the factor \(D^{-1}\prod_{m\ge2}(1-\beta_m)^{-1}\) in (8). Its own central complement is bounded by the same Gaussian tail estimates. Adding all four regions proves (15).

The first Fourier shift is an entire Gaussian translation. The higher rotations and collapsing zero-coefficient planes are completed by the complex-background theorem. All infinite-mode passages occur at fixed rank before the rank limit. Thus (15) retains every original physical mode and Gaussian region, and moves no original scalar contour.

## Exact Cauchy variable and saddle

The U rotation invariance in (13) implies that the entire first-source integral with independent slots \(w_+,w_-\) depends only on their product \(t=w_+w_-\). Denote that entire function by \(\mathcal J_N(t;\tau,X)\). Expanding its two linear slots gives the exact identity

\[
\boxed{
P_{N,j}(\tau;X)
=\frac{a^j j!}{N^{2j}}
[t^j]\mathcal J_N(t;\tau,X).}
\tag{22}
\]

The conditional theorem applies with \(z=\sqrt t/a\) and gives, on the needed saddle neighborhood,

\[
\mathcal J_N(t;\tau,X)
=G_\Lambda(\tau;X)e^{N^2t/D}
\{1+O(e^{-cN})\}.
\tag{23}
\]

For \(\kappa=j/N^2\), take the exact Cauchy circle

\[
|t|=\kappa|D|,\qquad
\theta_*=\arg D,\qquad
t_*=\kappa D.
\tag{24}
\]

Because \(\kappa/a\in[w_-,w_+]\), the center modulus on this circle obeys
\[
|\sqrt t/a|^2=(\kappa/a)(|D|/a)<r_0^2<1/4
\]
after choosing \(r_0^2>w_+\) and making \(\Lambda\) sufficiently large.

Set

\[
\Delta=\frac{16F_0}{a}.
\tag{25}
\]

For \(a\ge64F_0\), \(\Delta\le1/4\) and
\[
|\theta_*|\le2F_0/a\le\Delta/8.
\]
On the central arc \(|\arg t-\theta_*|\le\Delta\),
\[
|\operatorname{Im}(\sqrt t/a)|
\le9r_0F_0/a.
\]
Thus (14) applies with the fixed constant \(C_z=10r_0F_0\).

On this arc, the Gaussian Cauchy exponent is

\[
\frac{N^2t}{D}-ij\arg t
=j e^{i\phi}-ij\phi-ij\theta_*,
\qquad \phi=\arg t-\theta_*.
\tag{26}
\]

Its unique contributing saddle has \(\phi=0\), with width \(j^{-1/2}\). The relative error in (23) can be integrated directly on this arc: its absolute Gaussian integral and the nonzero saddle amplitude both have size comparable to \(e^j/\sqrt j\), after including the common Cauchy factor. This gives a relative \(O(e^{-cN})\) error without differentiating the error in (23).

## Entire outer Cauchy arc

The rest of the Cauchy circle is controlled directly on the original unitary cycle. Let

\[
A=\operatorname{Re}D=a+1-\operatorname{Re}f_1>0,
\qquad h_t=\operatorname{Re}\sqrt t.
\]

On the original unitary cycle, the real first linear source is \(2Nh_t\operatorname{Re}p_1\). Put \(b_m^+=(\operatorname{Re}\beta_m)_+\) for \(m\ge2\), and let \(\mu_N\) be the unnormalized positive gauge measure with weight
\(\exp[\sum_{m\ge2}b_m^+|p_m|^2/m]\).
The exact Schur bound, followed by the positive higher Gaussian integrals, gives
\[
\int e^{2N\operatorname{Re}(v p_1)}d\mu_N
\le C_\Lambda e^{N^2|v|^2}
\quad(v\in\mathbb C).
\]
There is no first/higher Fourier cross term, and
\(C_\Lambda=\prod_{m\ge2}(1-b_m^+)^{-1}\) is finite uniformly on the circle.

Cover the disk \(s=p_1/N\), \(|s|\le1\), by \(O(N^6)\) cells of diameter \(N^{-3}\). On a cell centered at \(s_0\), exponential Chebyshev with \(v=\overline{s_0}\) gives
\[
\mu_N(\text{cell})\le
C_\Lambda e^{-N^2|s_0|^2+O(N^{-1})}.
\]
Multiplying by the first quadratic and linear weights and maximizing
\(-A|s_0|^2+2h_t\operatorname{Re}s_0\) gives the finite-rank bound

\[
|\mathcal J_N(t;\tau,X)|
\le C_\Lambda N^6
\exp\left(\frac{N^2h_t^2}{A}+O(1)\right)
\tag{27}
\]

on the whole circle. The fixed-\(\Lambda\) variation within a cell is bounded, and the original SU factor is included in the constant. Every gauge configuration and every higher mode is present. This argument does not infer a damped Gaussian density from a moment-generating-function bound.

If \(|\phi|\ge\Delta\), elementary trigonometry gives

\[
\frac{h_t^2}{A}
=\kappa\,\frac{|D|}{A}
\cos^2\left(\frac{\phi+\theta_*}{2}\right)
\le\kappa\left(1-\frac{\Delta^2}{20}\right).
\tag{28}
\]

For example, use \(|D|/A=\sec\theta_*\le1+\theta_*^2\), \(|\theta_*|\le\Delta/8\), and
\(\sin^2((\Delta-|\theta_*|)/2)\ge(\Delta-|\theta_*|)^2/10\).
The resulting deficit is greater than \(\Delta^2/20\).

Thus the entire outer arc is smaller than the Gaussian Cauchy saddle by

\[
O\left(N^6\sqrt j\,
e^{-N^2\kappa\Delta^2/20}\right).
\tag{29}
\]

The Gaussian model's own omitted arc has the same type of bound. Its full-circle coefficient is exactly
\[
[t^j]\left(G_\Lambda e^{N^2t/D}\right)
=G_\Lambda\frac{N^{2j}}{j!D^j}.
\]
Combining this identity with (22), the central estimate, and (29) proves (10). Since \(\Lambda\) is fixed, \(\kappa\Delta^2>0\) uniformly on the stated macroscopic interval, and the \(e^{-cN}\) relative error dominates the smaller quadratic tail.

This completes both the local saddle and its entire Cauchy complement. No finite-rank Gaussian-product pole was treated as an actual singularity of the neutral marker.

## Complete small-degree bound

For the remaining degrees, use the exact positive comparison obtained after taking the absolute value of the original gauge integrand. On \(|\tau|=R_\tau\), the higher coefficients satisfy \(\operatorname{Re}\beta_m<1-\eta_0\). With the first marker \(t(X)\) from (11), its first quadratic coefficient is

\[
\operatorname{Re}f_1-a+at=1-d_0<1.
\]

Replace any negative coefficient by zero and apply the complete finite-rank Schur double-trace bound. The geometric tail makes its product finite and uniform. Consequently

\[
\sum_{j\ge0}t(X)^j|P_{N,j}(\tau;X)|\le C_\Lambda,
\tag{30}
\]

where the left side is bounded by the positive gauge comparison term by term. Equation (12) follows. This bound, unlike the macroscopic asymptotic, is valid through degree zero and includes the entire remaining first-degree range.

## Exact all-mode interface and remaining extraction

The two estimates needed for the complete all-mode convolution are now available on the same actual circle:

\[
P_{N,j}(\tau)
=G_\Lambda(\tau)\lambda^j\{1+O(e^{-cN})\}
\quad(j/N^2\text{ in the stated macroscopic range}),
\]
\[
|P_{N,j}(\tau)|\le C_\Lambda t^{-j}
\quad(j\ge0).
\tag{31}
\]

Both estimates retain every higher neutral occupation through the entire generating parameter \(\tau\). The uniform circle lies outside the evaluation point \(1/\lambda\) for sufficiently large \(\Lambda\), since \(\operatorname{Re}F\ge e_0\) and \(0<c<e_0/2\).

The separate unstable-neutral moment route uses the exact convolution (4), not an identification of the first-mode degree with total degree. It must control the small-\(j\) convolution part by (12), sum the large-\(j\) part using (10), and retain the complete marker-circle remainder. Those operations are not replaced here by a formal Gaussian-pole residue.

The direct result of this record is the complete macroscopic Cauchy theorem (10) with its full stable bath and the uniform bound (12). These supply the finite-rank input required for an actual all-mode neutral-prefix amplitude. The original four-charge unstable-phase integral remains a further signed operation.
