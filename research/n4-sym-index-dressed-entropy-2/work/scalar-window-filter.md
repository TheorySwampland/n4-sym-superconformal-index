# Complete scalar period and finite coefficient filter

Date: 2026-10-28. Ninth analytic batch. Status: an exact original-coefficient filter resolves cancellation among any complete finite packet of nondegenerate global saddles. The uniform finite-rank and quantile-box transfer is proved below, with a two-coefficient version for a conjugate pair. Independent exact identities give the scalar degree of the complete transverse coefficient and the full root product of the Poisson-modulated scalar source. A local saddle without the global hypotheses below is not covered.

The unit entry, current report, [complete transverse period](complete-transverse-period.md), and [scalar-response proposal](../tmp/scalar-response-proposal.md) were read. The Markdown style skill is used. The argument retains the entire physical source, the SU subtraction, every dominant saddle, and coefficients of the original four physical variables. No numerical search is used.

The companion [global scalar-period construction](scalar-global-period.md) now supplies the full global hypothesis for a positive Poisson-modulated density at each small-charge target. The resulting unconditional pre-gauge window theorem is assembled in [completed-scalar-period.md](completed-scalar-period.md). The general filter below keeps its hypotheses explicit for other applications.

## Original coefficient and strict chamber

Write \(n=N^2\), \(X=(x,u,v,p)\), and always impose \(q=xuv/p\) before differentiation or coefficient extraction. For a unitary gauge matrix, set

\[
\chi_m(U)=|\operatorname{Tr}U^m|^2-1,
\]
\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)\left[
1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}\right],
\]
\[
F_N(U;X)=
\exp\!\left[\sum_{m\ge1}\frac{f_m(X)}m\chi_m(U)\right],
\qquad
C_N(U;a)=[X^a]F_N(U;X).
\tag{1}
\]

The coefficients in (1) are taken before gauge integration. They are the actual physical four-charge coefficients of the original gauge integrand. In particular, a statement about their modulus after extraction is not a lower bound on the gauge-integrated index.

Fix a legal torus with positive radii \(R=(r_x,r_u,r_v,r_p)\) and \(r_q=r_xr_ur_v/r_p\), all strictly below one. A fixed complex neighborhood of its phase coordinates also has all five physical magnitudes below a constant less than one. The proposed choice \(r_x=e^{-1/(10M)}\), with \(M\) fixed before the rank limit, is of this type.

Let \(\rho\) be a smooth strictly positive circle density, with moments \(z_m\). On well-spaced quantile boxes \(\mathcal B_N\) of width \(N^{-5}\),

\[
\frac{\chi_m(U)}n\longrightarrow |z_m|^2
\tag{2}
\]

uniformly for each fixed \(m\). On the fixed strict complex neighborhood, the complete source therefore obeys

\[
\frac1n\log F_N(U;X)\longrightarrow
\mathcal S_\rho(X):=
\sum_{m\ge1}\frac{|z_m|^2}{m}f_m(X)
\tag{3}
\]

uniformly with every fixed number of derivatives, uniformly over \(U\in\mathcal B_N\). Indeed, derivatives of the physical modes have summable bounds of the form \(C_jm^jT^m\) on a slightly smaller strict neighborhood, while \(|\chi_m|/n\le1+n^{-1}\). Dominated convergence proves (3). This includes the scalar modes: the scalar radius is fixed below one. The exact finite-rank function in (1), including its minus one, is used throughout the proof.

## Exact coefficient filter

For any finite polynomial in inverse fugacities,

\[
L(X^{-1})=\sum_{\beta\in\mathcal E}\ell_\beta X^{-\beta},
\qquad \mathcal E\subset\mathbb Z_{\ge0}^4,
\]

one has the exact identity

\[
\boxed{
\sum_{\beta\in\mathcal E}\ell_\beta C_N(U;a+\beta)
=\frac1{(2\pi i)^4}
\int_{\mathcal T_R}X^{-a}F_N(U;X)L(X^{-1})
\frac{dx}{x}\frac{du}{u}\frac{dv}{v}\frac{dp}{p}.}
\tag{4}
\]

The right side is a complete four-fugacity period. Multiplying by this finite Laurent polynomial neither deletes a phase arc nor omits another saddle. The left side uses only original coefficients with bounded charge offsets.

For example, let \(x_j=r e^{i\phi}\omega^j\), \(0\le j<J\), where \(\omega=e^{2\pi i/J}\), and use only scalar offsets. The exact root filters are

\[
L_j(x^{-1})=\frac1J\sum_{h=0}^{J-1}(x_j/x)^h,
\qquad
\mathcal F_j=\frac1J\sum_{h=0}^{J-1}x_j^h
C_N(U;a+h e_x).
\tag{5}
\]

They satisfy \(L_j(x_s^{-1})=\delta_{js}\). Discrete Parseval gives the exact original-coefficient identity

\[
\boxed{
\sum_{j=0}^{J-1}|\mathcal F_j|^2
=\frac1J\sum_{h=0}^{J-1}r^{2h}
|C_N(U;a+h e_x)|^2.}
\tag{6}
\]

No asymptotic or source simplification is used in (4)–(6). For perturbed root positions, ordinary polynomial interpolation replaces the discrete Fourier matrix.

## Complete finite-packet hypothesis

Let \(a_N\in\mathbb Z^4\) satisfy \(a_N/n\to\alpha\), and use the limiting phase

\[
\Phi(\theta)=
\mathcal S_\rho(R e^{i\theta})
-\alpha\cdot\log R-i\alpha\cdot\theta.
\tag{7}
\]

Assume the following statements about the **entire** physical phase torus.

* There are finitely many distinct physical points \(X_s=R e^{i\theta_s}\), \(1\le s\le J\), which are all the global maximizers of \(\operatorname{Re}\Phi\), with common value \(h\).
* Every one satisfies the full complex charge equation \(\partial_\theta\Phi(\theta_s)=0\).
* The complex symmetric matrices \(H_s=-\partial_\theta^2\Phi(\theta_s)\) have positive definite real part on real tangent vectors.

Compactness and finiteness then give a strict real-action gap outside fixed disjoint saddle neighborhoods. These are global hypotheses; the prospective scalar-response repair alone did not establish them. The filter below applies once the complete maximum packet has been proved. It does not presume that the nearest scalar root is dominant.

Define the exact finite-rank phase by

\[
\Phi_N(\theta;U)=
\frac1n\log F_N(U;R e^{i\theta})
-\frac{a_N}{n}\cdot\log R
-i\frac{a_N}{n}\cdot\theta.
\tag{8}
\]

The convergence (3) and the holomorphic implicit-function theorem supply exact critical points

\[
\theta_{s,N}(U)=\theta_s+o(1),\qquad
\partial_\theta\Phi_N(\theta_{s,N};U)=0,
\tag{9}
\]

uniformly on the quantile boxes. Put

\[
X_{s,N}=R e^{i\theta_{s,N}},\qquad
H_{s,N}=-\partial_\theta^2\Phi_N(\theta_{s,N};U),
\]
\[
\mathcal A_{s,N}(U)=
\frac{e^{n\Phi_N(\theta_{s,N};U)}}
{(2\pi n)^2\sqrt{\det H_{s,N}}}.
\tag{10}
\]

The determinant uses the continuous Gaussian branch for matrices with positive definite real part. The amplitudes in (10) are nonzero, retain the entire finite-rank source, and satisfy

\[
\frac1n\log|\mathcal A_{s,N}|\longrightarrow h
\tag{11}
\]

uniformly. They may have different subexponential magnitudes and arbitrary relative phases.

## Uniform contour and signed assembly

The displaced critical points need not lie on one constant translate of the original torus. For a general finite packet, choose smooth periodic cutoffs with disjoint supports around the limiting real critical points, equal to one on smaller neighborhoods. A graph

\[
\theta\longmapsto\theta+i b_N(\theta)
\tag{12}
\]

can then be chosen with \(b_N=\operatorname{Im}\theta_{s,N}\) near each \(\operatorname{Re}\theta_{s,N}\), and \(\|b_N\|_{C^j}=o(1)\) for every fixed \(j\). The homotopy multiplying \(b_N\) by a number in \([0,1]\) remains in the fixed strict chamber. It crosses no original scalar pole or other physical pole. Its pulled-back Jacobian is \(\det(I+iDb_N)\); this equals one near each saddle and is uniformly bounded everywhere.

The real gap survives on this graph. In each constant-shift saddle neighborhood, analytic Taylor expansion gives the usual complex Gaussian integral. The cubic term integrates to zero; uniform higher derivative bounds give a relative \(O(n^{-1})\) local error. The entire complement is exponentially smaller. Consequently, for every fixed finite set of offsets,

\[
\boxed{
C_N(U;a_N+\beta)
=\sum_{s=1}^J
\mathcal A_{s,N}(U)X_{s,N}^{-\beta}
+\mathcal E_{N,\beta}(U),}
\tag{13}
\]
\[
\max_\beta|\mathcal E_{N,\beta}|
\le O(n^{-1})\sum_{s=1}^J|\mathcal A_{s,N}|
+O(e^{n(h-\delta)}),
\tag{14}
\]

with a fixed \(\delta>0\), uniformly on \(\mathcal B_N\). A smaller \(\delta\) absorbs the finite-rank perturbation. There is no need to solve a new saddle equation for each offset: \(X^{-\beta}\) is a fixed analytic prefactor in the exact coefficient integral.

This is a completed signed assembly, not an assertion that one local saddle lower-bounds a period. Every global saddle is present in (13), and the remaining torus is controlled by the global gap.

## Finite-packet window theorem

For distinct scalar coordinates \(x_s\), take scalar offsets \(h e_x\), \(0\le h<J\). The evaluation matrix

\[
V_{hs,N}=x_{s,N}^{-h}
\tag{15}
\]

converges uniformly to an invertible Vandermonde matrix. Its smallest singular value is bounded below by a fixed positive constant. Equations (13)–(14) therefore imply

\[
\boxed{
\sum_{h=0}^{J-1}|C_N(U;a_N+h e_x)|^2
\ge c\sum_{s=1}^J|\mathcal A_{s,N}(U)|^2}
\tag{16}
\]

for all sufficiently large \(N\), uniformly on the boxes. The constant can depend on the fixed packet, and hence on fixed \(M\), but not on rank. For an exact equally spaced scalar packet, (6) is the corresponding unitary root assembly.

If some scalar coordinates coincide, bounded offsets in the four original charges suffice. For each pair \(s\ne j\), choose a coordinate \(\nu(s,j)\) where \(X_s^{-1}\) and \(X_j^{-1}\) differ. The polynomials

\[
L_s(Y)=\prod_{j\ne s}
\frac{Y_{\nu(s,j)}-(X_j^{-1})_{\nu(s,j)}}
{(X_s^{-1})_{\nu(s,j)}-(X_j^{-1})_{\nu(s,j)}}
\tag{17}
\]

have degree at most \(J-1\) and satisfy \(L_s(X_j^{-1})=\delta_{sj}\). Thus the evaluation matrix on the finite set

\[
\mathcal E_J=\{\beta\in\mathbb Z_{\ge0}^4:|\beta|_1\le J-1\}
\]

has a bounded left inverse. The same argument proves

\[
\boxed{
\sum_{\beta\in\mathcal E_J}|C_N(U;a_N+\beta)|^2
\ge c\sum_s|\mathcal A_{s,N}(U)|^2.}
\tag{18}
\]

All finite-rank interpolation matrices remain uniformly separated because their limiting physical points are distinct. This proves that equal-rate saddle cancellation cannot persist throughout this fixed original coefficient window.

## Conjugate pair and one common shift

For unitary \(U\), every \(\chi_m(U)\) is real and the physical formal series has real coefficients. With real positive radii and integer charges,

\[
\Phi_N(-\overline\theta;U)=\overline{\Phi_N(\theta;U)}.
\tag{19}
\]

Suppose the complete limiting maximum packet consists of the two distinct conjugate points \(X_+\), \(X_-=\overline{X_+}\). Uniqueness in each implicit-function neighborhood yields

\[
\boxed{
\theta_{-,N}=-\overline{\theta_{+,N}},\qquad
\operatorname{Im}\theta_{-,N}
=\operatorname{Im}\theta_{+,N}.}
\tag{20}
\]

Therefore a single constant imaginary translation of the entire four-torus passes through both exact critical points. No patching is required for this case. The translated torus is legal for sufficiently large rank, and the complete complement retains its global gap.

The Gaussian branches also conjugate, so

\[
\mathcal A_{-,N}=\overline{\mathcal A_{+,N}},\qquad
X_{-,N}=\overline{X_{+,N}}.
\tag{21}
\]

If the scalar coordinate \(x_{+,N}=r_{+,N}e^{i\vartheta_N}\) has a nonreal limit, write \(\mathcal A_N=\mathcal A_{+,N}\). The two complete original coefficients are

\[
C_N(U;a_N)=2\operatorname{Re}\mathcal A_N
+O(n^{-1})|\mathcal A_N|,
\]
\[
C_N(U;a_N+e_x)=
2\operatorname{Re}(\mathcal A_N/x_{+,N})
+O(n^{-1})|\mathcal A_N|.
\tag{22}
\]

The exponentially small complement is absorbed in these errors using (11). For every complex number \(A\),

\[
(2\operatorname{Re}A)^2+
\bigl(2\operatorname{Re}(Ae^{-i\vartheta})\bigr)^2
\ge4(1-|\cos\vartheta|)|A|^2.
\]

Hence

\[
\boxed{
|C_N(U;a_N)|^2+r_{+,N}^{\,2}
|C_N(U;a_N+e_x)|^2
\ge
\{4(1-|\cos\vartheta_N|)+o(1)\}|\mathcal A_N|^2.}
\tag{23}
\]

The limiting constant is strictly positive. A cosine zero can cancel one coefficient; it cannot cancel both neighbors. If another physical coordinate separates the pair instead, the same proof uses its charge offset.

## Quantile box and original charge window

Let

\[
\mathcal H(\rho)=\sum_{m\ge1}\frac{|z_m|^2}{m}<\infty.
\tag{24}
\]

The usual logarithmic-energy estimate on well-spaced quantile boxes gives

\[
\log\mu_{\rm Haar}(\mathcal B_N)
=-n\mathcal H(\rho)+o(n).
\tag{25}
\]

The Vandermonde diagonal error, Weyl factor, and box volume each cost at most \(O(N\log N)\). The common circle in the \(U(N)\) lift integrates to one for the ratio-invariant observable, so (25) has the same rate for the physical SU integral.

Combining (11), (18), and (25) proves the complete pre-gauge window bound

\[
\boxed{
\liminf_{N\to\infty}\frac1n
\log\int_{SU(N)}dU\,
\left(\sum_{\beta\in\mathcal E_J}
|C_N(U;a_N+\beta)|^2\right)^{1/2}
\ge h-\mathcal H(\rho).}
\tag{26}
\]

For the nonreal conjugate pair, \(\mathcal E_J\) can be replaced by \(\{0,e_x\}\). The harmless scalar weights in (23) are uniformly bounded above and below.

Take \(a_N\) to be a bounded integer rounding of \(n\alpha\). Every offset used above is fixed in rank. Thus, for every \(\epsilon>0\), all these original coefficients eventually belong to the window \(|a/n-\alpha|_2<\epsilon\). Their fixed-strength four-charge Gaussian weights also tend to one. There is no shift of the target intensive density and no substitution of a concave envelope.

The rate on the right is exactly the full saddle action including Haar:

\[
h-\mathcal H(\rho)=
\operatorname{Re}\sum_{m\ge1}
\frac{|z_m|^2}{m}\{f_m(X_s)-1\}
-\alpha\cdot\log R.
\tag{27}
\]

A proved value of (27) above gravity therefore obstructs taking gauge modulus after all four fugacity coefficients have been completed. It still does not lower-bound the original gauge-integrated coefficients: signed cancellation between gauge configurations remains available.

## Exact transverse polynomial degree

An independent identity gives a finite scalar polynomial before any asymptotic. For \(L\ge0\), define

\[
P_{N,L}(U;x)=
[u^Lv^Lp^0]
\exp\!\left[\sum_{m\ge1}\frac{g_m(X)}m\chi_m(U)\right].
\tag{28}
\]

Then

\[
\boxed{P_{N,L}(U;x)\text{ is a polynomial in }x,
\qquad\deg_xP_{N,L}\le3L.}
\tag{29}
\]

To prove this with the full source, expand

\[
h_m=1-(1-u^m)(1-v^m)
\sum_{i,j\ge0}p^{mi}q^{mj}.
\]

Every surviving monomial has \(a,b\in\{0,1\}\), \(i,j\ge0\), and \(a+b+i+j\ge1\). After multiplying by \(1-x^m\) and substituting \(q=xuv/p\), its charges are

\[
(d_x,d_u,d_v,d_p)
=m(j+\varepsilon,a+j,b+j,i-j),
\qquad \varepsilon\in\{0,1\}.
\tag{30}
\]

They obey

\[
2d_x\le3(d_u+d_v)+2d_p,
\tag{31}
\]

because \(\varepsilon\le\tfrac32(a+b)+i+j\). This inequality is preserved by products. At total charge \((d_u,d_v,d_p)=(L,L,0)\), it gives (29).

There are only finitely many contributing terms: summing the weighted auxiliary grade \(m(a+b+i+j)\) over insertions gives exactly \(2L\), since the total positive and negative angular powers agree. Thus modes above \(2L\) and more than \(2L\) insertions cannot contribute. This is an exact coefficient-support statement, not an approximation of the physical source by finitely many modes.

Put

\[
E_N(U;x)=\exp\!\left[
\sum_{m\ge1}\frac{|\operatorname{Tr}U^m|^2}{m}x^m\right]
=\sum_{k\ge0}e_{N,k}(U)x^k.
\]

Every \(e_{N,k}\) is nonnegative. The scalar SU factor is exactly \((1-x)E_N\). Hence the complete original four-charge coefficient has the finite convolution

\[
\boxed{
\begin{aligned}
C_N(U;(K,L,L,0))
&=[x^K](1-x)E_N(U;x)P_{N,L}(U;x)\\
&=\sum_{j=0}^{3L+1}Q_{N,L,j}(U)e_{N,K-j}(U),
\qquad Q_{N,L}(x)=(1-x)P_{N,L}(x).
\end{aligned}}
\tag{32}
\]

Coefficients with negative scalar index are zero. At the two targets, \(3B<1\), so \(K/n\to1\) lies above the full regular-source scalar degree. The polynomial coefficients in (32) are signed; positivity of the scalar sequence alone does not prove a lower bound for this convolution.

## Exact Poisson root product

For the positive density in the scalar-response proposal, write \(a=\eta^2\), \(M\ge3\), and

\[
z_1=\sqrt w,\qquad
z_{kM}=\eta^k,\qquad
z_{kM\pm1}=\sqrt w\,\eta^k.
\tag{33}
\]

Let

\[
\zeta_j=a^{-1/M}e^{2\pi ij/M},\qquad
b_j=\frac{1+w(\zeta_j+\zeta_j^{-1})}{M},
\qquad0\le j<M.
\tag{34}
\]

Root orthogonality gives, for every \(m\ge1\),

\[
\sum_{j=0}^{M-1}b_j\zeta_j^{-m}=|z_m|^2.
\tag{35}
\]

The three residue classes in (35) reproduce the low mode and all the \(kM\) and \(kM\pm1\) modes. Therefore

\[
\boxed{
\exp\!\left[n\sum_{m\ge1}\frac{|z_m|^2}{m}x^m\right]
=\prod_{j=0}^{M-1}(1-x/\zeta_j)^{-nb_j}.}
\tag{36}
\]

Each logarithm is the branch vanishing at \(x=0\). This identity is exact for \(|x|<a^{-1/M}\). The generally complex exponents occur in conjugate pairs, and the product has the positive scalar Taylor coefficients implied by its left side. Differentiation gives the complete scalar response

\[
\sum_{m\ge1}|z_m|^2x^m
=wx+\{1+w(x+x^{-1})\}\frac{ax^M}{1-ax^M}.
\tag{37}
\]

The exact finite-rank scalar factor is

\[
\boxed{
E_N(U;x)=
\prod_{j=0}^{M-1}(1-x/\zeta_j)^{-nb_j}
\exp\!\left[
\sum_{m\ge1}\frac{
|\operatorname{Tr}U^m|^2-n|z_m|^2}{m}x^m
\right].}
\tag{38}
\]

The second factor is retained. On every fixed disk \(|x|\le r<1\), its logarithm divided by \(n\) and every fixed derivative tend uniformly to zero on the quantile boxes. This fact is sufficient for the complete global saddle transfer (3)–(14), once its global hypotheses hold. It does not justify dropping that factor in a signed coefficient calculation.

The roots \(\zeta_j\) in (34) lie outside the unit disk. They are roots of the limiting moment representation, not the original finite-rank scalar pole locations. Equation (38) consequently does not authorize moving the original scalar contour through its unit-circle poles or retaining only one of the roots in (36).

## Scope

The algebraic coefficient identities (4)–(6), (29), (32), and (36)–(38) are unconditional in their stated domains. The finite-window lower bound (26) requires the complete global saddle packet in (7), including full complex stationarity and a strict complementary gap. Once those facts are supplied, the original scalar period is completed and finite root or conjugate cancellation is resolved by bounded offsets, with the full physical source and finite-rank normalization retained.

Neither a local stationarity calculation nor the positive scalar kernel in (32) alone supplies the missing global hypothesis. No original singlet coefficient lower bound follows without the subsequent signed gauge integral.
