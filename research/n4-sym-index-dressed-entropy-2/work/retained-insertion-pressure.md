# Retained insertion pressure near a transverse contact

Date: 2026-10-28. Status: analytic contour transfer and an explicit physical obstruction at its critical clearance. The entry was reread in full. This batch used one route coordinator and did not reactivate its specialist children. No numerical search or independent review was performed.

## Result

The completed high-mode source can be absorbed into an upper estimate on an actual deformed gauge contour, even though its separate normalized adjoint insertions can grow there. Let \(M_N\asymp\log N\), bound every transverse fugacity modulus by \(T<1\), and let the pairwise logarithmic eigenvalue-radius diameter of the contour be \(a_N<\ell_T=-\log T\). The sufficient condition is

\[
M_N(\ell_T-a_N)\longrightarrow\infty.
\tag{1}
\]

Under (1), the full external-tail assembly costs \(\exp[o(N^2)]\) on that contour. Its original charge convolution does not have to be localized or replaced by the empty insertion. A bound on the absolute pullback of the signed head contour therefore transfers to the original full coefficient integral and its complete Gaussian norm. A bound on the signed head value alone does not give this implication.

The clearance condition is sharp for this uniform action estimate. At the actual physical phase in the surviving benchmark region

\[
x_*=-\frac{7+24i}{25},\qquad
u=v=-\frac i2,\qquad
p=\frac{4+3i}{10},\qquad q_N=e^{-\tau/N^2}p,
\tag{2}
\]

there is a family of distinct complex gauge eigenvalues with radius diameter

\[
a_N=\log2-\frac c{M_N},\qquad c>0,
\]

for which the **actual complex tail action**, not its absolute majorant, satisfies

\[
\boxed{
\frac{R_{N,M_N}}{N^2}\longrightarrow
\gamma_\mu(c):=
\frac12\int_1^\infty e^{-cs}|\widehat\mu(s)|^2\frac{ds}{s}>0.
}
\tag{3}
\]

Two resonant scalar-letter terms give this positive real limit; all other signed leading terms vanish by an elementary oscillatory-sum estimate. The family approaches transverse scalar contacts from inside the analytic source chamber and stays away from the original scalar poles during its local radial homotopy.

Equation (3) is not an index lower bound or a contributing-cycle theorem. It rules out claiming that the completed tail is uniformly subquadratic on contours whose transverse contact clearance is only \(c/M_N\). It identifies a concrete action term that a contour reaching that scale must retain.

## Complete head and tail

Set \(n=N^2\), \(x_N=e^{-\tau/n+i\theta_x}\), \(q=xuv/p\), and retain

\[
f_m=x_N^m+g_m,
\qquad
g_m=(1-x_N^m)
\frac{u^m+v^m-u^mv^m-p^m-q^m+p^mq^m}
{(1-p^m)(1-q^m)}.
\tag{4}
\]

For complex gauge eigenvalues \(z_1,\ldots,z_N\), define

\[
\chi_m(z)=\left(\sum_i z_i^m\right)
\left(\sum_j z_j^{-m}\right)-1,
\qquad
R_{N,M}(z)=\sum_{m\ge M}\frac{g_m}{m}\chi_m(z).
\tag{5}
\]

The scalar factor and regular modes below \(M\) comprise the head. The scalar factor is kept exactly, using its meromorphic product on any contour outside the convergence region of its logarithmic series. Only the regular tail in (5) is expanded below.

The normalized-insertion identity from [signed-remainder.md](signed-remainder.md) is pointwise

\[
e^{R_{N,M}}
=\sum_{\lambda:\min\lambda\ge M}
\frac{(n-1)^{\ell(\lambda)}g_\lambda}{z_\lambda}
A_{N,\lambda}(z),
\qquad
A_{N,\lambda}(z)=
\prod_m\left(\frac{\chi_m(z)}{n-1}\right)^{\nu_m}.
\tag{6}
\]

This identity retains the complete SU subtraction. It does not give a signed estimate by selecting one partition. The entire right side is the source multiplier on the same physical fugacity contour.

## Collective contour estimate

Assume

\[
|u|,|v|,|p|,|q|\le T<1,
\qquad
\max_{i,j}\left|\log|z_i/z_j|\right|\le a<\ell_T.
\tag{7}
\]

Put \(D_T=6/(1-T)^2\), \(b=Te^a<1\). The exact estimates

\[
|g_m|\le2D_TT^m,
\qquad
|\chi_m(z)|\le ne^{am}+1
\]

imply

\[
\boxed{
\sum_{\lambda:\min\lambda\ge M}
\left|\frac{(n-1)^{\ell(\lambda)}g_\lambda}{z_\lambda}
A_{N,\lambda}(z)\right|
\le\exp\left\{
\frac{2D_T(n+1)b^M}{M(1-b)}\right\}.
}
\tag{8}
\]

The factorials in \(z_\lambda\) sum the left side to
\(\exp[\sum_{m\ge M}|g_m\chi_m|/m]\). This is why an estimate of a single insertion by \(e^{a|\lambda|}\), followed by an unconstrained count, is unnecessary. The same upper bound holds for any partial tail jet or any subset of the partition sum after termwise absolute values are taken.

Write \(\varepsilon_N=\ell_T-a_N>0\), \(y_N=M_N\varepsilon_N\). Since \(1-e^{-\varepsilon}\ge\varepsilon/(1+\varepsilon)\), the logarithm of (8), divided by \(n\), is at most

\[
2D_T(1+n^{-1})(1+\varepsilon_N)
\frac{e^{-y_N}}{y_N}.
\tag{9}
\]

This tends to zero under (1). For any fixed strict diameter \(a<\ell_T\), choosing \(M_N=(\log N)/\ell_T+O(1)\) gives the more familiar exponent

\[
O\left(N^{1+a/\ell_T}/\log N\right)=o(n).
\]

The criterion (1) also allows the contour diameter to approach the transverse pole distance. Its reserve must tend to infinity when measured in units of \(1/M_N\).

## Transfer to the original signed target

Suppose the original coefficient cycle is deformed by a legitimate homotopy to a contour \(\Gamma_{N,a}\), possibly depending on the extracted charge. Assume the homotopy avoids the scalar poles, remains inside a strict tube where the complete regular source is holomorphic, and its endpoint satisfies (7) uniformly on a target charge set. No extra regular-source pole is then introduced by restoring the tail.

Let \(\Omega_{N,M,a}^{\mathrm{head}}\) denote the entire pulled-back head Cauchy form, including the scalar product, Haar factor, SU factor, coefficient monomial, and actual Jacobian. Define the nonnegative bound

\[
H_N(a)=\int_{\Gamma_{N,a}}
|\Omega_{N,M_N,a}^{\mathrm{head}}|.
\]

The exact signed full coefficient equals the integral of
\(e^{R_{N,M_N}}\Omega_{N,M_N,a}^{\mathrm{head}}\). Thus (8) gives

\[
\boxed{|c_N(a)|\le e^{o(n)}H_N(a),}
\tag{10}
\]

uniformly whenever (1) and the contour assumptions hold uniformly. The factor \(e^{o(n)}\) is independent of every retained partition and every source displacement. The external source factors were evaluated before the original four-charge extraction; their \(O(n)\) possible charge shifts have not been discarded.

The same pointwise estimate yields

\[
\|c_N\|_{\kappa,\alpha}
\le e^{o(n)}\|H_N\|_{\kappa,\alpha},
\tag{11}
\]

whenever the uniform contour bound is available for the charges in the complete norm and the displayed right side is finite. Alternatively it applies on a fixed quadratic prefix, with the already established full Gaussian tail estimate used for its complement. This is a direct upper-bound transfer to the actual coefficient or localized-norm target.

Equations (10)–(11) do not compare the full index with the signed **value** of the head integral. Cancellations inside that value can be much smaller than \(H_N(a)\). A signed lower bound, or an upper bound relying on such internal cancellation rather than on the absolute pullback of an actual contour, still needs separate control of the restored tail.

## Physical critical-clearance family

Now fix \(t=1/2\), \(\ell=\log2\), and the phase (2). Let

\[
\omega=\frac{-3+4i}{5},\qquad
x_*=\omega^2,\qquad
p=(-i\omega)t,
\qquad
x_N=r_Nx_*,\quad r_N=e^{-\tau/n}.
\tag{12}
\]

Then \(u=v=-it\), \(q_N=r_Np\), and the original balance relation holds exactly. At the boundary this is the [charge-residual witness](charge-residual-witness.md), whose first-mode Haar-shifted energy is \(32/9>3/2\). Its scalar phase is separated from both discarded real arcs, so it lies in the interior of the retained benchmark region.

Take any \(M_N\to\infty\) with \(M_N=o(n)\), in particular the established \(M_N\asymp\log N\), and set

\[
a_N=\ell-c/M_N,
\qquad c>0.
\tag{13}
\]

For all sufficiently large \(N\), \(a_N>0\). Let \(\mu\) be the uniform probability measure on \([-1/4,1/4]\). Choose distinct midpoint samples \(v_{j,+},v_{j,-}\) in this interval, separately for groups of sizes \(N_+=\lfloor N/2\rfloor\) and \(N_-=N-N_+\). Before one common determinant-normalizing rescaling, use

\[
z_{j,+}=i e^{a_N/2}e^{iv_{j,+}/M_N},
\qquad
z_{j,-}=e^{-a_N/2}e^{iv_{j,-}/M_N}.
\tag{14}
\]

A common complex rescaling makes \(\prod_jz_j=1\) and leaves every ratio, character in (5), and conclusion unchanged. The eigenvalues are distinct and their logarithmic radius diameter is exactly \(a_N\).

Every regular-source ratio stays strictly within its defining disk: the largest transverse product modulus is

\[
te^{a_N}=e^{-c/M_N}<1.
\tag{15}
\]

Along the radial homotopy from diameter zero to \(a_N\), the intergroup scalar product has limiting phase

\[
x_*i=\frac{24-7i}{25}\ne1.
\]

The reverse intergroup product and both intragroup scalar products are also uniformly separated in phase from one. Since the angular widths are \(O(M_N^{-1})\), the scalar poles are avoided for all sufficiently large ranks. This is a legal local homotopy of the displayed configurations. No assertion that this local family defines a contributing global gauge cycle is needed or made.

## Exact tail-action limit

Write \(M=M_N\), \(s=m/M\), and

\[
\phi_{N,\pm}(s)=\frac1{N_\pm}
\sum_j e^{isv_{j,\pm}},\qquad p_N=N_+/N.
\]

These functions converge uniformly on compact \(s\)-intervals to

\[
\widehat\mu(s)=\frac{\sin(s/4)}{s/4}.
\]

Their derivatives are bounded uniformly, because all samples lie in a fixed compact interval. The cross term of \(n^{-1}(\sum z_i^m)(\sum z_i^{-m})\) from the outer to the inner cluster is

\[
p_N(1-p_N)i^me^{a_Nm}
\phi_{N,+}(s)\overline{\phi_{N,-}(s)}.
\tag{16}
\]

The reverse cross term has \(e^{-a_Nm}\), and the two intragroup terms are bounded by one. Their contributions to \(R_{N,M}/n\) tend to zero, since \(|g_m|\le2D_tt^m\). The singlet subtraction in (5) also has a vanishing contribution.

The leading physical source in the surviving cross term is explicit. Set \(R_m=r_N^m\). Expanding only the two strict transverse denominators, with a uniform remainder, gives

\[
g_m\,i^me^{a_Nm}
=e^{-cs}(1-R_m\omega^{2m})
\bigl[2-(1+R_m)\omega^m\bigr]
+O(t^me^{-cs}).
\tag{17}
\]

Here \(u^m=(-i)^mt^m\), \(p^m=(-i)^m\omega^mt^m\), and \(q^m=R_mp^m\) were imposed before expanding. Since \(|1-R_m|\le\tau m/n\), replacing \(R_m\) by one in the sum of (17) divided by \(m\) costs \(O(M/n)=o(1)\). The remainder in (17) costs \(O(t^M/M)=o(1)\). Thus the complete cross contribution equals, up to \(o(1)\),

\[
2p_N(1-p_N)
\sum_{m\ge M}
\frac{e^{-cm/M}}m
\phi_{N,+}(m/M)\overline{\phi_{N,-}(m/M)}
\bigl[1-\omega^m-\omega^{2m}+\omega^{3m}\bigr].
\tag{18}
\]

All three nonconstant oscillatory terms vanish. For \(j=1,2,3\), \(\omega^j\ne1\), so the partial sums of \(\omega^{jm}\) are bounded. The function

\[
F_N(s)=e^{-cs}
\phi_{N,+}(s)\overline{\phi_{N,-}(s)}/s,
\qquad s\ge1,
\]

has uniformly bounded total variation and an integrable derivative. Summation by parts therefore bounds each oscillatory sum in (18) by \(O(1/M)\). The nonoscillatory term is a dominated Riemann sum, and \(2p_N(1-p_N)\to1/2\). This proves (3) through all integer ranks.

The limit is strictly positive. On \(1\le s\le2\), \(|\widehat\mu(s)|\ge1/2\), and therefore

\[
\gamma_\mu(c)\ge\frac{e^{-2c}\log2}{8}>0.
\tag{19}
\]

In particular the entire exact tail multiplier satisfies

\[
\lim_{N\to\infty}\frac1n\log|e^{R_{N,M_N}}|
=\gamma_\mu(c)>0.
\tag{20}
\]

This is stronger than a lower bound on an absolute partition sum: the full complex source tail itself has the displayed positive real action.

## Consequence for a retained jet on a deformed contour

The retained-tail theorem proves an exponentially small signed error on the original unitary contour. It does not assert pointwise smallness of that error on every deformed contour. The family (14) gives a precise distinction.

At these configurations \(R_{N,M_N}=\gamma_\mu(c)n+o(n)\). For any fixed \(b>0\), a jet through \(K_N=\lceil bn/\log N\rceil\) satisfies

\[
\limsup_N\frac1n\log\left(
1+\left|\sum_{k=0}^{K_N}\frac{R_{N,M_N}^k}{k!}\right|\right)=0.
\tag{21}
\]

Indeed \(|R_{N,M_N}|=O(n)\), and the upper logarithmic cost is at most
\(O(K_N\log(n/K_N)+K_N+\log(K_N+1))=o(n)\). The added one supplies the matching nonnegative lower bound in (21). By contrast the full multiplier has the positive rate (20). Thus the retained jet and the full source cannot be interchanged pointwise at this critical transverse contact scale. The exact equality of their signed contour-integral errors under a legal global homotopy can still involve cancellation elsewhere on that contour.

## Continuation target

For an actual gauge contour whose width obeys (1), the external-tail assembly adds no leading upper pressure. Such a contour estimate may concentrate on the low regular head, with the full scalar interaction, original charge monomial, and Jacobian kept in its absolute pullback. This is the usable transfer to the contact/action route.

If the contour instead approaches a transverse scalar contact at distance \(O(1/\log N)\), the tail can carry the explicit positive quadratic action (3) even at a physical phase in the surviving benchmark region. A sharper method must retain that contact action or exploit a cancellation or compensating Haar estimate particular to the complete contour. The present example gives no total period lower bound, no comparison with the gravitational entropy, and no obstruction to every possible deformed contour.

The high-first-mode signed head and its completed original coefficient or Gaussian norm remain unevaluated outside the settled phase cover. The new result specifies where its high-mode tail can be absorbed and where the actual physical action prevents the same uniform transfer.
