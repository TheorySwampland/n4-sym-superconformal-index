# Physical sparse light interface

Date: 2026-10-17. The physical conditional density of [squashed-global.md](squashed-global.md) satisfies its sufficient bound (23), assuming the compact theorem proved in [squashed-geronimus.md](squashed-geronimus.md). The mass-strip hypothesis follows exactly from the positive chiral fugacity decay rates. Heavy and vector insertions have the required linear one-body cost. The light contact and its affine trace factor cancel exactly when the natural modular light block is used.

This note records the physical interface and its parameter order. It does not independently reprove the finite-matrix theorem. All bounds below use the actual compact conditional cube and its inherited trace section.

## Fixed parameter domain and physical cell

Write
\[
s=\sqrt{\sigma\tau},\qquad b=\sqrt{\sigma/\tau},\qquad
\sigma=sb,\quad\tau=s/b,\qquad
s=i|s|e^{i\theta},\quad \zeta=e^{-i\theta},
\quad \frac i s=\frac{\zeta}{|s|}.
\tag{1}
\]
The angle belongs to a compact subset of \((0,\pi/2)\), and \(|s|\asymp\beta\). Fix a small radius \(r_b>0\) once, with \(e^{2r_b}\) quadratic irrational, inside the period neighborhood of the compact theorem. Use the full boundary
\[
|\log b|=r_b.
\]
The source-circle construction of [squashed-source.md, equations (31)–(39)](squashed-source.md) applies on this fixed boundary. Its radius does not decrease with \(D\) or \(\beta\).

For independent electric parameters write
\[
\Delta_i=\frac{1+\sigma+\tau}{3}+\lambda_i
=d_i+\beta e_i,\qquad
\sum_i\lambda_i=0,\quad
d_i=\frac13+\operatorname{Re}\lambda_i,\quad
\sum_i d_i=1.
\tag{2}
\]
The \(d_i\) are real and close to \(1/3\). The scaled variables \(s/\beta,e_i\) range over a fixed compact set, and
\[
\operatorname{Im}\sigma,\ \operatorname{Im}\tau,\
\operatorname{Im}\Delta_i\ge c\beta.
\tag{3}
\]
These conditions hold on the full fixed period disk after decreasing its fixed radius and the phase neighborhood. Independent radius tilts have imaginary \(\lambda_i=O(\beta)\). A fixed imaginary displacement of \(\Delta_i\) as \(\beta\to0\) is not part of this domain.

Fix the geometric ratios before decreasing \(D\). In a sparse cell there are \(h\ge1\) physical external coordinates, \(n=N-h\), and the conditional core mean is \(c\). Set
\[
d_e^{\rm ext}=t_e-c,\quad r_e=|d_e^{\rm ext}|,\quad
\varepsilon_e=\operatorname{sgn}(d_e^{\rm ext}),\quad
Q=\sum_e r_e^2,\quad U=\sum_e d_e^{\rm ext}.
\tag{4}
\]
The exact cover gives
\[
h\le\kappa N,\qquad
[-D/2,D/2]\subset J-c\subset[-2D,2D],\qquad
D/2\le r_e\le5/9.
\tag{5}
\]
With the full trace lift fixed, \(u_j=c+\xi_j\), \(\sum_j\xi_j=0\), and
\[
x_j=\frac{i\xi_j}{s},\qquad
\mathcal S=\frac i s(J-c)=\zeta[-R_-,R_+],
\qquad R_{\min}\asymp D/\beta.
\tag{6}
\]
No occupancy predicate restricts the interior of this cube section.

Choose \(\Gamma=C_*D\), with \(C_*\) fixed and sufficiently large. Freeze the flavor lists by
\[
\mathscr L=\{(e,i):|r_e-d_i|\le\Gamma\},\qquad
\mathscr H=\{(e,i):r_e-d_i>\Gamma\},
\qquad f=|\mathscr L|,\quad v=|\mathscr H|.
\tag{7}
\]
Thus \(f,v\le3h\). The list is independent of \(b\) when \(s,\lambda_i\) are held fixed on the period circle. A choice based on a varying real part of a bracket is unnecessary and would obscure this holomorphic family.

The physical bracket centers are within \(O(\beta)\) of \(d_i\). Consequently, for \(\beta\ll D\), every light wall entering the enlarged core is in \(\mathscr L\). Every unretained negative chiral argument has a fixed-sign bracket margin at least \(\Gamma-2D-O(\beta)\). The positive chiral arguments have margin at least \(1/9-O(D)-O(\beta)-O(\max_i|d_i-1/3|)\) from the upper integer wall. The core–core arguments have a fixed central margin.

## Exact mass-strip identity

For a flavor \(i\), define the real \(s\)-bracket center
\[
w_i=\operatorname{Re}\Delta_i
-\frac{\operatorname{Re}s}{\operatorname{Im}s}
 \operatorname{Im}\Delta_i.
\tag{8}
\]
Then \(w_i=d_i+O(\beta)\). The separate \(\sigma\)- and \(\tau\)-bracket centers obey the same estimate on the fixed period disk.

The potentially light core–external argument is
\[
z_{ie}(x)=\Delta_i-r_e-i\varepsilon_esx.
\]
Its hyperbolic argument is
\[
\frac{i z_{ie}(x)}s
=\mu_{ie}+\varepsilon_ex,\qquad
\mu_{ie}=m_i^0-\varepsilon_e\zeta a_{ie},
\quad
m_i^0=i\,\frac{\operatorname{Im}\Delta_i}{\operatorname{Im}s},
\quad
a_{ie}=\frac{d_e^{\rm ext}-\varepsilon_ew_i}{|s|}\in\mathbb R.
\tag{9}
\]
For \((e,i)\in\mathscr L\),
\[
|a_{ie}|\le C(1+\Gamma/\beta),\qquad |m_i^0|\le C.
\tag{10}
\]

Put \(\omega=i(b+b^{-1})/2\) and
\(\ell_\theta(y)=\operatorname{Im}(e^{i\theta}y)\).
The relevant normal components are exact:
\[
\ell_\theta(ib)=\frac{\operatorname{Im}\sigma}{|s|},
\quad
\ell_\theta(i/b)=\frac{\operatorname{Im}\tau}{|s|},
\quad
\ell_\theta(m_i^0)=\frac{\operatorname{Im}\Delta_i}{|s|},
\quad
2\ell_\theta(\omega)-\ell_\theta(m_i^0)
=\frac{\sum_{j\ne i}\operatorname{Im}\Delta_j}{|s|}.
\tag{11}
\]
Balance and (3) therefore give both strict mass-strip margins in Geronimus (3), uniformly in the external displacement and in all three independent chiral perturbations. No equality of the three imaginary chemical potentials is required. The same identities give a fixed-width physical contour tube free of hyperbolic poles and zeros.

## Exact modular split

Let \(Q_{\!N}\) denote Narukawa's polynomial in [squashed-core.md, equation (26)](squashed-core.md), where its subscript is not gauge rank. Set
\[
\mathscr C(z)=-\pi iQ_{\!N}(z-1;\tau,\sigma),\qquad
S=\sigma+\tau,\quad P=\sigma\tau=s^2,\quad
S_b=b^2+b^{-2}.
\tag{12}
\]
Its branch difference is the exact quadratic
\[
\begin{aligned}
\mathscr C(z+1)-\mathscr C(z)
&=-\frac{\pi i}{P}
 \left[\left(z-\frac S2\right)^2
       -\frac{\sigma^2+\tau^2}{12}\right],\\
j_i(r)
&:=\mathscr C(\Delta_i-r+1)-\mathscr C(\Delta_i-r)\\
&=-\frac{\pi i}{P}
 \left[\left(r+\frac S2-\Delta_i\right)^2
       -\frac{\sigma^2+\tau^2}{12}\right].
\end{aligned}
\tag{13}
\]

The heavy chiral remainder, in a strict branch \(0<[z]_\omega<1\), is
\[
E_{\rm heavy}(z)=\Gamma_{\rm e}(z;\sigma,\tau)e^{-\mathscr C(z)}.
\]
For a crossed negative argument use \(E_{\rm heavy}(z+1)\), since the elliptic gamma is periodic under \(z\mapsto z+1\).

For a light argument there is instead the exact local identity
\[
\Gamma_{\rm e}(z;\sigma,\tau)
=e^{\mathscr C(z)}
 \Psi_b(iz/s)\,E_{\rm light}(z),\qquad
\Psi_b(y)=e^{\pi iS_b/24}
 e^{\pi i(y-\omega)^2/2}\Gamma_h(y;ib,i/b).
\tag{14}
\]
There is no additional scalar or polynomial in (14). To specify its normalization directly, put
\[
H_\alpha=e^{-2\pi i/\alpha},\quad
T_\alpha(z)=e^{-2\pi iz/\alpha},\quad
A_\tau=e^{2\pi ib^2},\quad A_\sigma=e^{2\pi i/b^2}.
\]
Subtracting the zero-\(H\) hyperbolic product from the exact modular series gives
\[
\log E_{\rm light}(z)
=\sum_{\alpha=\sigma,\tau}\sum_{m\ge1}
\frac{H_\alpha^m
 [T_\alpha(z)^{-m}-A_\alpha^mT_\alpha(z)^m]}
 {m(1-A_\alpha^m)(1-H_\alpha^m)}.
\tag{15}
\]
This initially converges for nonreal period ratio in the common annulus and then defines the same local quotient by analytic continuation. For a heavy argument the corresponding logarithmic summand is
\[
\frac{(H_\alpha/T_\alpha(z))^m
      -A_\alpha^mT_\alpha(z)^m}
 {m(1-A_\alpha^m)(1-H_\alpha^m)}.
\tag{16}
\]
Equations (15)–(16) follow from the exact modular identity used in squashed-core.md, not from an asymptotic replacement of the elliptic gamma.

The exact paired vector identity is
\[
\begin{aligned}
\frac1{\Gamma_{\rm e}(u)\Gamma_{\rm e}(-u)}
={}&
\exp\left[-\pi iu^2(\sigma^{-1}+\tau^{-1})
-\frac{\pi i}{6}
(\sigma+\tau+\sigma^{-1}+\tau^{-1})\right]\\
&\times4\sinh(\pi b y)\sinh(\pi y/b)\,E_{\rm vec}(y),
\qquad y=iu/s,\\
E_{\rm vec}(y)
={}&\prod_{\alpha=\sigma,\tau}\prod_{\ell\ge1}
(1-H_\alpha^\ell e^{2\pi c_\alpha y})
(1-H_\alpha^\ell e^{-2\pi c_\alpha y}),\\
&c_\tau=b,\qquad c_\sigma=b^{-1}.
\end{aligned}
\tag{17}
\]
The polynomial in the first line belongs to the Cardy polynomial. It is not charged again to the analytic numerator.

Combining the six central chiral polynomials with this vector polynomial gives, exactly,
\[
K_{\rm pair}\,e^{\pi i u^2/P},\qquad
K_{\rm pair}
=\exp\left[-\frac{2\pi i\Delta_1\Delta_2\Delta_3}{P}
+\frac{\pi i}{6}(S_b+3)\right].
\tag{18}
\]
For example, the cubic terms cancel in the even chiral pairs, and balance makes their total quadratic coefficient
\(\pi i(S+1)/P\); (17) subtracts \(\pi iS/P\).
The constant in (18) follows by the same polynomial expansion.

## Heavy and vector numerator

Let \(\mathcal B\) be the fixed enlarged saddle box in the compact theorem, and include a fixed complex neighborhood of it. Also include the actual segment \(\mathcal S\) and its fixed-width endpoint rectangles.

On \(\mathcal S\), a physical difference has imaginary part zero before the fixed contour shift; on \(\mathcal B\) its imaginary part is \(O(\beta)\). The same holds for the shifted rectangles. Thus the bracket of any chiral argument differs from its leading real bracket by \(O(\beta)\), uniformly on the fixed period disk. Conditions (7) give heavy margins at least \(c\Gamma\) after taking \(C_*\) large and \(\beta\) small.

On the fixed period circle, the divisor estimate in squashed-source.md gives
\[
\frac1{|1-A_\alpha^m|},\quad
\frac{|A_\alpha^m|}{|1-A_\alpha^m|}
\le C m^k
\tag{19}
\]
for a fixed \(k\), after normalizing the amplifying numerator as there. In (16), the strict heavy margins give a factor \(e^{-c\Gamma m/\beta}\). In (15), the integer image is separated by a fixed margin, giving \(e^{-cm/\beta}\), because
\(|\operatorname{Re}z|\le\Gamma+2D+O(\beta)\) and
\(|\operatorname{Im}z|=O(\beta)\).

Consequently, uniformly on all the stated domains,
\[
|\log E_{\rm heavy}|\le\epsilon_{\beta,D},\quad
|\log E_{\rm light}|\le C\beta^{-P_0}e^{-c_0/\beta},
\qquad
\epsilon_{\beta,D}\le C\beta^{-P_0}e^{-cD/\beta}.
\tag{20}
\]
The constants are independent of \(D\downarrow0\), with \(C_*\) and all other geometric ratios fixed. These bounds are needed separately on the circle. The grouped exact quotients extend holomorphically through the disk: heavy divisors cannot enter their strict branch, and every local light elliptic divisor is exactly the hyperbolic divisor in (14). Integer-translated divisors remain outside the light window. Maximum modulus may therefore also be applied to each grouped residual, without estimating its separate ladders in the interior.

For the vector residual, \(r_e\le5/9\) leaves a fixed margin in the product (17), so its logarithm is \(O(e^{-c/\beta})\) per core–external pair.

Keep the original physical cross vector as the one-body multiplier
\[
V_{\rm phys}(x)
=\prod_{e=1}^h
4\sinh\bigl(\pi b(x-\Xi_e)\bigr)
 \sinh\bigl(\pi b^{-1}(x-\Xi_e)\bigr),
\qquad \Xi_e=\frac{i d_e^{\rm ext}}s.
\tag{21}
\]
It is entire, including its zeros. On the actual compact domain
\(|x|\le CD/\beta\), while \(|\Xi_e|\le C/\beta\); on the saddle box \(|x|\le C_{\mathcal B}\). The elementary bound on \(\sinh\) therefore gives
\[
|V_{\rm phys}(x)|\le e^{Ch/\beta}.
\]
No vector scalar or monomial is extracted from this product.

Multiply (21) by every core–external remainder from (15)–(17), including both chiral orientations and all independent flavors. Explicitly,
\[
V(x)=V_{\rm phys}(x)
\prod_{\rm heavy}E_{\rm heavy}(\widetilde z_{ie}^{\pm}(x))
\prod_{\rm light}E_{\rm light}(z_{ie}(x))
\prod_eE_{\rm vec}(x-\Xi_e),
\]
where the heavy product includes every unretained positive or negative argument, and \(\widetilde z=z+1\) precisely for the crossed negative labels in \(\mathscr H\). It is holomorphic on the same enlarged box and rectangles and satisfies
\[
\boxed{\qquad
|V(x)|\le e^{B_V},\qquad
B_V\le Ch/\beta+Ch\epsilon_{\beta,D}.
\qquad}
\tag{22}
\]
This is exactly the additional analytic numerator hypothesis of squashed-geronimus.md. It uses a bound on the compact contour and fixed box, and does not require an annular factorization of a light hyperbolic gamma.

The remaining core–core modular source is \(\mathcal R_n\) of squashed-source.md, with independent-flavor coefficients. Choose its field width \(\mathfrak h\) so that
\[
\mathfrak h-C R_{\max}\gg1,\qquad
\mathfrak h<c\Gamma/\beta.
\tag{23}
\]
First choose the fixed ratio \(C_*\) large enough for these inequalities, then take \(D\) small and \(\beta\ll D\). The fixed Gaussian/FI width reserves are absorbed as \(\beta\to0\). The core–core source actually has a fixed \(O(1)\) physical bracket margin, so this width is smaller than its available margin. Its weighted HS coefficient norm is exponentially small, uniformly on the fixed period circle.

The Cartan remainder is also exact. Since a pair sum is
\(\sum_{\alpha,m}a_{\alpha,m}(P_{\alpha,m}^{(n)}-n)\),
while the original Cartan remainder is
\((N-1)\sum_{\alpha,m}a_{\alpha,m}\), splitting off
\(\mathcal R_n=\sum a_{\alpha,m}(P_{\alpha,m}^{(n)}-1)\)
leaves the external scalar
\[
E_{\rm diag}=\exp\left[h\sum_{\alpha,m}a_{\alpha,m}\right],
\qquad |\log|E_{\rm diag}||\le Ch\epsilon_{\beta,D}.
\tag{24}
\]
All source diagonal constants are thereby retained.

## Scalar and affine trace

The full baseline Gaussian identity on the mean-centered trace section is
\[
\sum_{a<b}(u_a-u_b)^2
=N\sum_{j=1}^n\xi_j^2+NQ-U^2.
\]
Here the sum on the left includes the external–external baselines. Applying precisely the heavy branch changes in \(\mathscr H\) gives
\[
\boxed{
M=N-v,\qquad
E_{\rm mix}
=\frac{\pi i}{P}(NQ-U^2)
+n\sum_{(e,i)\in\mathscr H}j_i(r_e).
}
\tag{25}
\]
The remaining Gaussian is \(e^{-\pi iM\sum_jx_j^2}\).
All heavy linear terms vanish because \(\sum_j\xi_j=0\).

The physical light insertion is already
\[
W(x)=\prod_{(e,i)\in\mathscr L}
\Psi_b(\mu_{ie}+\varepsilon_ex).
\]
Thus the actual core is in the convention of Geronimus (27), with \(M=N-v\), \(n=N-h\), and either sign of \(M-n=h-v\).

For clarity, the exact conversion to a bare gamma convention on a general affine section \(\sum_jx_j=T\) is
\[
\begin{aligned}
J_{n,M}^{T}\!\left[\prod_{j,e}\Psi_b(\mu_e+\varepsilon_ex_j)\right]
={}&
\mathcal L_n\,e^{\pi i S_\varepsilon T}
J_{n,M-f/2}^{T}\!\left[\prod_{j,e}\Gamma_b(\mu_e+\varepsilon_ex_j)\right],\\
\mathcal L_n
={}&\prod_e
\left[e^{\pi iS_b/24}
e^{\pi i(\mu_e-\omega)^2/2}\right]^n,\qquad
S_\varepsilon=\sum_e\varepsilon_e(\mu_e-\omega).
\end{aligned}
\tag{26}
\]
Converting the gamma core back to \(\Psi_b\) supplies exactly
\(\mathcal L_n^{-1}e^{-\pi iS_\varepsilon T}\).
Both factors cancel, including for nonzero physical \(T\).
No BCC dual contact, meson factor, or second light scalar enters this direct compact construction.

One can also retain an arbitrary real coordinate origin before imposing the trace. If \(\sum_j\xi_j=-isT\), the exact scalar replacing (25) is
\[
\frac{\pi i}{P}\bigl[NQ-(U-isT)^2\bigr]
+n\sum_{\mathscr H}j_i(r_e)
+\frac{2\pi T}{s}
 \sum_{\mathscr H}\varepsilon_e
 \left(r_e+\frac S2-\Delta_i\right).
\tag{27}
\]
This identity fixes every affine term. The actual mean-conditioned cover uses \(T=0\), giving (25); it introduces no further center integral. Fourier projection within the compact theorem retains the original physical line and both endpoint curtains.

Since \(\Delta_i=d_i+O(\beta)\) and \(S=O(\beta)\), (13) gives
\[
E_{\rm mix}
=\frac{\pi i}{P}
 \left[NQ-U^2-n\sum_{\mathscr H}(r_e-d_i)^2\right]
+O(Nh/\beta).
\tag{28}
\]
For \(\beta\ll\Gamma\), \(\mathscr H\) is a subset of the pairs with \(r_e>d_i\). Squashed-global (13)–(14) therefore imply, for fixed small \(\kappa\),
\[
\boxed{\qquad
\operatorname{Re}E_{\rm mix}
\le-c\,NQ/\beta^2+CNh/\beta.
\qquad}
\tag{29}
\]
The constants are uniform on the fixed period circle and as \(D\) decreases. Keeping fewer crossed quadratic corrections can only improve the real leading action. The omitted light transition is estimated by its own flavor-counted compact bound.

## External pair and measure

Let
\[
F_{\rm pair}(t)
=\frac{\prod_{i=1}^3
 \Gamma_{\rm e}(\Delta_i+t)\Gamma_{\rm e}(\Delta_i-t)}
 {\Gamma_{\rm e}(t)\Gamma_{\rm e}(-t)}.
\]
Replace each external baseline already included in (25) by its exact value:
\[
R_{\rm ext}
=\prod_{e<e'}
\frac{F_{\rm pair}(t_e-t_{e'})}
 {K_{\rm pair}e^{\pi i(t_e-t_{e'})^2/P}}.
\tag{30}
\]
The denominator is a nonzero exponential; no hyperbolic vector is divided out.

Uniformly for real pair differences,
\[
|R_{\rm ext}|\le e^{Ch^2/\beta^2}.
\tag{31}
\]
Indeed (3) puts the chiral arguments in the absolutely convergent elliptic logarithm annulus. Its denominator obeys
\(|1-p^m||1-q^m|\ge c\min(\beta m,1)^2\), so each chiral logarithmic modulus is bounded above by \(C/\beta^2\). The paired inverse vector is a product of two theta functions and has upper logarithmic bound \(C/\beta\), including its zeros at coincidence. Finally the baseline denominator in (30) has logarithmic modulus \(O(\beta^{-2})\). This proves (31) with no separation hypothesis on external pairs.

Let \(J_{\rm core}\) denote the actual compact trace integral with Gaussian level \(M\), the original core vector, \(W\), \(V\), and \(e^{\mathcal R_n}\), including its \(1/n!\). The induced trace coarea identity, the scale conversion, and the unordered label sum give the exact normalized density, up to the fixed orientation phase,
\[
\rho_h
=\frac{(i/s)^h}{h!}\sqrt{\frac Nn}\,
e^{E_{\rm mix}}R_{\rm ext}E_{\rm diag}
\frac{J_{\rm core}}{Z_{SU,N,b}^{\infty}}.
\tag{32}
\]
Any external-only occupancy indicator has modulus at most one. Equation (32) is relative to the common full-rank Cardy scalar \(e^{(N^2-1)\mathcal F}\), where
\(\mathcal F=-\pi i\Delta_1\Delta_2\Delta_3/P\).
It is the same normalization as squashed-global (23).

The pure reference change is explicit:
\[
\sqrt{\frac Nn}\,
\frac{Z_{SU,M,b}^{\infty}}{Z_{SU,N,b}^{\infty}}
=
\sqrt{\frac Mn}\,
\exp\left[-\frac{\pi i}{12}(M^2-N^2)(S_b+3)\right].
\tag{33}
\]
Its logarithmic modulus is \(O(Nh)\), uniformly for \(v\le3h\) and \(h\le\kappa N\). There is no unaccounted exponential Weyl normalization.

## Conditional bound

Choose \(\kappa\) small enough that \(n\asymp M\), \(n\le2M\), and \(f\le\kappa_{\rm G}M\), where \(\kappa_{\rm G}\) is the fixed compact-theorem threshold. Apply Geronimus (27), with the extra numerator (22). Equations (10), (22), and \(q=|M-n|\le2h\) give
\[
\log\left|
\frac{J_{\rm core}}{Z_{SU,M,b}^{\infty}}
\right|
\le
C\frac{Nf\Gamma^2}{\beta^2}
+C\frac{Nh}{\beta}
+CNh\epsilon_{\beta,D}.
\tag{34}
\]
Here \(Nf\) and the fixed source constant are absorbed into \(Nh/\beta\). The Gaussian source term \(f^2\epsilon\) is absorbed into \(Nh\epsilon_{\beta,D}\), since \(f\le3h\le3\kappa N\). The pure determinant deficit term is \(O(Nh)\), also included. The light coefficient is proportional to \(f\), not to \(|M-n|\).

Combining (24), (29), and (31)–(34) yields the actual conditional density bound
\[
\boxed{
\log|\rho_h|-\log\frac{(C/\beta)^h}{h!}
\le
-c\frac{NQ}{\beta^2}
+A\frac{Nf\Gamma^2}{\beta^2}
+B\frac{h^2}{\beta^2}
+C\frac{Nh}{\beta}
+C'Nh\epsilon_{\beta,D}.
}
\tag{35}
\]
This is squashed-global (23). Every constant in (35) is fixed before \(D\) is decreased, once the geometric ratios and the fixed period circle are chosen.

The proof first gives (35) on the source circle. At fixed external real coordinates and fixed physical cube, divide the original exact conditional integral by the nonzero Cardy scalar. It is holomorphic in \(\log b\) on the entire disk: (3) keeps the original chiral poles off the physical contour, and the vector contributes zeros rather than poles. The flavor lists (7), the domain in physical coordinates, and the trace branch are fixed. Maximum modulus transfers the same bound to the disk, including equal and commensurate periods. This use of holomorphy is on the complete grouped physical density.

The choice order is: fixed period circle and geometric ratios, including \(C_*\); then \(D\) small; then fixed \(\kappa\ll D^2\) satisfying the compact flavor threshold; then sufficiently small fixed \(\beta\) satisfying the macroscopic and width requirements; then large \(N\). Independent nearby real electric phases move the light bands but preserve their flavor count and the lower distance \(r_e\ge1/4\) for every light-bearing external particle. Thus the absorption and exact summation in squashed-global (24)–(25) apply.

The substantive imported input is the direct compact finite-matrix theorem in squashed-geronimus.md, including its arbitrary-field estimate and high-FI curtains. The physical decomposition, mass margin, one-body numerator bound, scalar bookkeeping, external-pair estimate, and normalization required to apply that theorem have been supplied here. No claim of independent review of that theorem is made.
