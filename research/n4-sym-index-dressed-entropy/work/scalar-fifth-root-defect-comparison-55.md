# Fifth-root comparison for the physical paired defect

Date: 2026-10-27. Batch 55. The exact physical interaction of one scalar string with its singleton core has a useful bound at the fifth-root angle. For a string length divisible by five, its scalar cross factor is contractive on the midpoint center circle and its center projection is an explicit Hardy-space inner product. The regular physical source costs only \(\exp[O_\beta(m\ell/N^2)]\), where \(m=N-\ell\) is the core rank. Consequently the complete center-projected defect is uniformly \(1+o(1)\) for \(\ell=o(N)\), over every unitary core configuration. A sufficiently small fixed regulator constant also makes the defect uniformly invertible for all allowed string lengths. This is a restriction on the actual source-specific observable, rather than on arbitrary gauge marks.

The comparison is before the remaining complex core integration. An explicit conditioning factor describes the gap in passing it through that integration. The result does not establish original four-charge capture, does not provide positivity at the fifth-root angle, and does not cover several interacting long strings.

## Physical setup

Retain the original physical variables and charge relation
\[
q=xuv/p,
\qquad
g=(1-x)h,
\qquad
h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)}.
\tag{1}
\]
All Adams substitutions use (1). Assume a fixed strict transverse chamber in which
\[
\max\{|u|,|v|,|p|,|q|\}\le\rho<1.
\tag{2}
\]
The constants below are uniform on a smaller closed subchamber. In particular, coincident physical specializations such as \(u=v\) and \(p=q\) are allowed. The condition \(\rho R^N<1\) holds for all sufficiently large \(N\) at the regulator used below.

Set
\[
\zeta=e^{2\pi i/5},\qquad
x=\zeta R,\qquad R=e^{\kappa/N^2},\qquad
\ell\in5\mathbb N,\quad \ell<N,\qquad m=N-\ell,
\]
\[
X=x^\ell=R^\ell=e^\varepsilon>1,
\qquad \varepsilon=\frac{\kappa\ell}{N^2},
\qquad W=(w_1,\ldots,w_m)\in\mathbb T^m.
\tag{3}
\]
The exact partition identity from [the paired-core reduction](scalar-one-string-paired-core-54.md) is
\[
\mathscr J_{N;\ell,1^m}
=C_{N,\ell}\,\mathscr P_m^{\mathrm{out}}[\mathcal V_\ell],
\qquad
\mathcal V_\ell(W)
=\oint_{|z|=1}\prod_{i=1}^m\mathcal R_\ell(z/w_i)\frac{dz}{2\pi iz}.
\tag{4}
\]
Here \(\mathscr P_m^{\mathrm{out}}\) is the actual exterior scalar-normalized SU core, including its complete physical source and SU subtraction; \(C_{N,\ell}\) is the exact partition prefactor in that reduction. Neither is renormalized in this note.

The full pair is
\[
\begin{aligned}
\mathcal R_\ell(t)&=S_X(t)E_X(t),\\
S_X(t)&=X^{-1}
\frac{(1-t)(1-Xt/x)}{(1-Xt)(1-t/x)},\\
E_X(t)&=\frac{H(t)}{H(Xt)}\frac{H(x/(Xt))}{H(x/t)}
=\operatorname{PE}[(1-X)h\{t+(x/X)t^{-1}\}],
\end{aligned}
\tag{5}
\]
where
\[
H(t)=\operatorname{PE}[ht]
=\frac{(uvt;p,q)_\infty(pt;p,q)_\infty(qt;p,q)_\infty}
{(ut;p,q)_\infty(vt;p,q)_\infty(pqt;p,q)_\infty}.
\tag{6}
\]
Equivalently,
\[
\mathcal R_\ell(t)
=\frac{\Gamma(Xt)\Gamma(Xuvt)\Gamma(ut)\Gamma(vt)}
{\Gamma(t)\Gamma(uvt)\Gamma(Xut)\Gamma(Xvt)}.
\tag{7}
\]
The exact cancellation \(\mathcal R_\ell=1\) at \(X=1\) involves the full physical pair. Formula (5), rather than separate flavor residues, will control its regulated approach to that cancellation.

## Contractive midpoint circle

Move the center contour in (4) to
\[
|z|=r=\sqrt{R/X}=R^{(1-\ell)/2}.
\tag{8}
\]
The scalar inner pole has radius \(X^{-1}<r\), and the scalar outer pole has radius \(R>1\). The strict chamber makes \(H\) holomorphic and nonvanishing throughout the arguments swept out by this contour displacement. Thus no physical pole is crossed. All flavor poles, including coincident and descendant poles, retain their original winding status.

For \(|t|=r\), put \(s=r/R=(RX)^{-1/2}\). The elementary Möbius-ratio bounds are
\[
\frac{|1-t|}{|1-Xt|}\le\frac{1+r}{1+Xr},
\qquad
\frac{|1-Xt/x|}{|1-t/x|}\le\frac{1+Xs}{1+s}.
\tag{9}
\]
For the first ratio, its square decreases as \(\cos\arg t\) increases because \(Xr^2=R>1\). For the second, the same monotonicity follows from \(Xs^2=R^{-1}<1\). Both maxima therefore occur at angular cosine \(-1\); the two maxima need not occur at the same center angle for (9) to be valid.

Multiplying (9) gives
\[
\boxed{
|S_X(t)|
\le\frac1X
\left(\frac{\sqrt X+\sqrt R}{\sqrt{XR}+1}\right)^2
\le X^{-1}\le1.
}
\tag{10}
\]
The last inequality uses \((\sqrt X-1)(\sqrt R-1)\ge0\). This estimate holds at every center angle and for every unitary core variable. It uses \(X>0\), which is precisely where the multiple-of-five string length and fifth-root scalar angle enter.

For the full regular interaction, let
\[
E_{X,m}(z;W)=\prod_{i=1}^mE_X(z/w_i),
\qquad S_{X,m}(z;W)=\prod_{i=1}^mS_X(z/w_i).
\]
The Adams values satisfy \(|h_j|\le C_\rho\rho^j\). On (8), both endpoint radii in the exponent of \(E_X\) equal \(r\), so
\[
\begin{aligned}
|\log E_{X,m}|
&\le2m\sum_{j\ge1}\frac{|1-X^j|}{j}|h_j|r^j\\
&\le C_\rho m\varepsilon=:a.
\end{aligned}
\tag{11}
\]
The second bound follows from \(|1-e^{j\varepsilon}|\le j\varepsilon e^{j\varepsilon}\) and the fixed transverse margin. The same bound controls the analytic logarithm of the inverse. Equations (10)–(11) already prove
\[
\boxed{
\sup_{W\in\mathbb T^m}|\mathcal V_\ell(W)|
\le X^{-m}e^a
\le\exp[C_\rho\kappa m\ell/N^2]
\le e^{C_\rho\kappa}.
}
\tag{12}
\]
This bound is uniform for every \(\ell\in5\mathbb N\) with \(\ell<N\). It is a bound for the complete physical center observable, not just for its source letter.

## Uniform approach to the identity

There is also a uniform lower comparison in a growing string-length range. It is stronger than an absolute-value estimate of the individual pole tails. Put \(z=ry\), \(|y|=1\), and define the analytic disk functions
\[
A_\theta(y)
=\prod_{i=1}^m
\frac{y-\theta r w_i}{1-s\theta^{-1}w_i^{-1}y},
\qquad \theta\in\{1,\zeta\},
\qquad M=\frac{1+r}{1+s}.
\tag{H1}
\]
Their denominators have no zero in the closed disk. Each factor has boundary modulus at most \(M\), because \(r>s\), and
\[
A_\theta(0)=(-\theta r)^m\prod_iw_i,
\qquad
\|A_\theta-A_\theta(0)\|_{H^2}^2
\le M^{2m}-r^{2m}.
\tag{H2}
\]
On the unit circle, the scalar cross product factors exactly as
\[
S_{X,m}(ry;W)
=(xX)^{-m}A_\zeta(y)\overline{A_1(y)}.
\tag{H3}
\]
Writing \(\mathcal V_\ell^{\mathrm{sc}}=\operatorname{CT}_zS_{X,m}\), orthogonality of the constant and positive Taylor modes, followed by Cauchy–Schwarz on the two tails, gives the uniform disk constraint
\[
\boxed{
\left|\mathcal V_\ell^{\mathrm{sc}}-X^{-2m}\right|
\le Q-X^{-2m},
\qquad
Q=(RX)^{-m}M^{2m}\le X^{-m}.
}
\tag{H4}
\]
In particular, the center of this disk comes from the exact product of the two constant terms, including the phase \(\zeta^m\) canceled by \((xX)^{-m}\). No positivity of the complex core measure is used. For \(a_0=m\varepsilon\),
\[
|\mathcal V_\ell^{\mathrm{sc}}-1|
\le1+e^{-a_0}-2e^{-2a_0}
\le3a_0.
\tag{H5}
\]
The final inequality follows by integrating the derivative \(4e^{-2a_0}-e^{-a_0}\le3\). Together with the complete regular source bound (11), this proves
\[
\boxed{
\delta_N:=\sup_W|\mathcal V_\ell(W)-1|
\le3m\varepsilon+e^{C_\rho m\varepsilon}-1.
}
\tag{H6}
\]
Thus the defect and its inverse are uniformly \(1+o(1)\) whenever \(m\ell/N^2\to0\), in particular for every \(\ell=o(N)\). Moreover \(m\varepsilon\le\kappa/4\). Choosing a sufficiently small fixed \(\kappa>0\), depending only on the transverse chamber, makes the right side of (H6) smaller than \(1/2\) for every \(\ell\in5\mathbb N\), \(\ell<N\), and every sufficiently large \(N\). In that case \(\sup_W|\mathcal V_\ell^{-1}|\le2\), with a uniformly bounded principal logarithm. For an arbitrary fixed \(\kappa\), the unconditional upper estimate remains (12); no all-length inverse is inferred.

## Auxiliary absolute estimate

The following weaker estimate records the absolute pole-tail cost, which may be useful for perturbations that do not admit the Hardy factorization. Direct subtraction in (5) gives
\[
S_X(t)-1
=\frac{(X-1)\{-1+(X+1)t-Xt^2/x\}}
{X(1-Xt)(1-t/x)}.
\tag{13}
\]
The two denominator singular directions have angular separation \(2\pi/5\). On (8), at least one denominator is bounded below by a fixed positive constant. The other has radial separation comparable to \(\varepsilon\), because
\[
Xr=e^{\kappa(\ell+1)/(2N^2)},
\qquad r/R=e^{-\kappa(\ell+1)/(2N^2)},
\qquad \ell\ge5.
\]
Using the elementary angular integral bound
\[
\int_0^{2\pi}\frac{d\theta}{|1-be^{i\theta}|}
\le C\log\frac{e}{|1-b|}
\quad\text{for }b\text{ in a fixed neighborhood of }1,
\]
equation (13) yields
\[
\int_0^{2\pi}|S_X(re^{i\theta})-1|\frac{d\theta}{2\pi}
\le C\varepsilon\log\frac e\varepsilon.
\tag{14}
\]
Because every scalar factor is contractive, the product telescoping identity has no amplification factor:
\[
|S_{X,m}-1|\le\sum_{i=1}^m|S_X(z/w_i)-1|.
\]
Angular translation preserves (14), even when core variables coincide. Hence
\[
\|S_{X,m}-1\|_{L^1(|z|=r)}
\le b:=Cm\varepsilon\log\frac e\varepsilon.
\tag{15}
\]
Combining this with \(|E_{X,m}-1|\le e^a-1\) and \(|S_{X,m}|\le1\) proves
\[
\boxed{
\sup_{W\in\mathbb T^m}|\mathcal V_\ell(W)-1|
\le b+e^a-1.
}
\tag{16}
\]
The stronger estimate (H6) implies, throughout the larger range \(\ell=o(N)\),
\[
\mathcal V_\ell(W)=1+o(1),
\qquad
\mathcal V_\ell(W)^{-1}=1+o(1)
\tag{17}
\]
uniformly on the whole unitary core torus. Equation (16) remains a valid auxiliary absolute-value estimate, but its logarithm is unnecessary for this identity comparison.

There is also a direct contour explanation on a restricted core. If all \(w_i\) lie in a fixed arc \(A\) disjoint from \(\zeta A\), a fixed star-shaped center contour may bulge outside \(A\) and inside \(\zeta A\). It is homologous to the original center circle and stays a fixed distance from the two scalar pole clusters and the flavor divisors. On this contour, the analytic logarithm of each full pair is \(O_\rho(\varepsilon)\), since it vanishes at \(X=1\). Therefore \(|\mathcal V_\ell-1|\le C_A(e^{C_A m\varepsilon}-1)\). The Hardy-space estimate (H6) establishes the same growing range without this angular restriction.

## First physical-source correction

The center average of \(\log E_{X,m}\) is exactly zero. Consequently
\[
\left|\operatorname{CT}_z(E_{X,m}-1)\right|
\le e^a-1-a.
\tag{18}
\]
Write \(\mathcal V_\ell^{\mathrm{sc}}=\operatorname{CT}_zS_{X,m}\). Then
\[
\begin{aligned}
\mathcal V_\ell-\mathcal V_\ell^{\mathrm{sc}}
={}&\operatorname{CT}_z(E_{X,m}-1)\\
&+\operatorname{CT}_z[(S_{X,m}-1)(E_{X,m}-1)],
\end{aligned}
\]
so the stronger source-specific estimate is
\[
\boxed{
|\mathcal V_\ell-\mathcal V_\ell^{\mathrm{sc}}|
\le e^a-1-a+b(e^a-1)
\le C_{\rho,\kappa}(m\varepsilon)^2
\left(1+\log\frac e\varepsilon\right).
}
\tag{19}
\]
The first-order approach to the identity is therefore purely scalar. At fixed \(x,h\), the leading regular-source center current is explicitly
\[
\operatorname{CT}_zE_{e^\varepsilon,m}
=1+\varepsilon^2\sum_{j\ge1}x^j h_j^2
P_j(W)P_{-j}(W)+O(\varepsilon^3),
\tag{20}
\]
where \(P_j(W)=\sum_iw_i^j\). The series is absolutely convergent in the strict chamber. This gives an actual analytic double-trace insertion after center projection. [The grouped flavor analysis](scalar-coalescent-flavor-current-55.md) records the corresponding exact original-charge divisibility and the regularity of coincident flavor-residue layers. Neither (19) nor (20) requires splitting the physical equal-flavor or equal-nome specialization into distinct parameters.

The Hardy factorization removes the logarithm from the source correction as well:
\[
\boxed{
\sup_W|\mathcal V_\ell-\mathcal V_\ell^{\mathrm{sc}}|
\le C_{\rho,\kappa}(m\varepsilon)^2.
}
\tag{H7}
\]
Here is the mechanism, with the complete estimate recorded in [the grouped flavor analysis](scalar-coalescent-flavor-current-55.md). Normalize the disk functions by \(B_\theta=(RX)^{-m/2}A_\theta=c_\theta+b_\theta\), where \(b_\theta(0)=0\). Equations (H2)–(H4) give \(\|B_\theta\|_{H^2}\le1\), \(|c_\theta|=e^{-m\varepsilon}\), and \(\|b_\theta\|_{H^2}^2\le m\varepsilon\). On any fixed inner disk of radius \(\rho_0<1\),
\[
\log\frac{B_\theta(y)}{c_\theta}
=-\sum_{j\ge1}
\frac{r^{-j}-s^j}{j}\theta^{-j}P_{-j}(W)y^j,
\]
so \(\sup_{|y|\le\rho_0}|b_\theta(y)|\le C_{\rho_0,\kappa}m\varepsilon\). The corresponding Taylor coefficients are bounded by \(C m\varepsilon\rho_0^{-j}\).

Split the complete regular source into its positive and negative center vertices, \(E_{X,m}(ry;W)=U(y)V(y^{-1})\), with \(U(0)=V(0)=1\). Their Taylor coefficient norms on a fixed radius \(R_0>1\) obey \(\|U-1\|_{R_0}+\|V-1\|_{R_0}\le C_{\rho,\kappa}m\varepsilon\), by the strict transverse margin. Choose \(\rho_0R_0>1\). In a mixed term containing one of \(U-1,V-1\), the constant-times-tail part is \(O((m\varepsilon)^2)\) by these coefficient bounds. The tail-times-tail part is also quadratic, using the two \(H^2\) tail norms and the vertex supremum bound. The term containing both perturbed vertices is quadratic by their supremum bounds and \(\|B_\theta\|_{H^2}\le1\). This proves (H7) without estimating the absolute values of individual flavor residues.

Consequently one may sharpen (H6) to \(\delta_N\le3m\varepsilon+C_{\rho,\kappa}(m\varepsilon)^2\). The exponential version (H6) already suffices for the stated length range and inverse, while (H7) isolates the genuinely physical-source contribution from the scalar response.

## Bounded angular corridor

The exact contractivity (10) is specific to \(x^\ell>0\). A weaker estimate remains uniform throughout the actual shrinking corridor
\[
x=\zeta\exp[(\kappa+i\tau)/N^2],
\qquad |\tau|\le T,
\qquad \ell\in5\mathbb N.
\tag{21}
\]
Let \(D=x^\ell\), \(\Delta=|D|\), and use the same midpoint radius \(r=\sqrt{R/\Delta}\). The two denominator radial gaps in (5) are comparable to \(\kappa(\ell+1)/N^2\), while
\[
|D-1|\le C_{\kappa,T}\ell/N^2.
\]
The elementary inequalities
\[
|1-t|\le|1-Dt|+|D-1||t|,
\qquad
|1-Dt/x|\le|1-t/x|+|D-1||t/x|
\]
therefore bound each scalar pair by a constant \(C_{\kappa,T}\), independent of \(N,\ell,W\). The regular source still has logarithmic cost \(O_{\rho,\kappa,T}(m\ell/N^2)\). The center contour crosses no pole, and
\[
\boxed{
\sup_{|\tau|\le T}\sup_{W\in\mathbb T^m}|\mathcal V_\ell(W)|
\le\exp[O_{\rho,\kappa,T}(N)].
}
\tag{22}
\]
Thus this exact defect has no positive quadratic upper growth in the bounded \(N^{-2}\) angular corridor. Equation (22) is an upper bound only; it does not extend the inverse statement (17) throughout that corridor.

## Remaining core comparison

Let \(d\nu_m\) be the full complex measure defining \(\mathscr P_m^{\mathrm{out}}\), including its scalar determinant, normalization, source, and SU subtraction. Equation (H6) yields the exact consequence
\[
\left|\mathscr P_m^{\mathrm{out}}[\mathcal V_\ell]
-\mathscr P_m^{\mathrm{out}}[1]\right|
\le\delta_N\int_{\mathbb T^m}|d\nu_m|.
\tag{23}
\]
If \(\mathscr P_m^{\mathrm{out}}[1]\ne0\), the relative error is bounded by \(\delta_N\mathfrak C_m\), where
\[
\mathfrak C_m
=\frac{\int|d\nu_m|}{|\mathscr P_m^{\mathrm{out}}[1]|}.
\tag{24}
\]
Controlling (24), or exploiting cancellation between this particular defect and the core measure more directly, is the remaining source-specific projection problem. Uniform invertibility of the inserted function on the torus does not bound (24). The unrestricted marked-packet obstruction from earlier batches is not needed to formulate this narrower task.

For an extensive core, the explicit sufficient condition from (H6) is
\[
\mathfrak C_m\,\frac{\ell}{N}\longrightarrow0.
\tag{25}
\]
For example, bounded \(\mathfrak C_m\) allows the full growing range \(\ell=o(N)\). If \(\mathfrak C_m=O(N^\gamma)\), the sufficient range becomes \(\ell=o(N^{1-\gamma})\). Merely knowing \(\log\mathfrak C_m=o(N^2)\) does not imply (25), and by itself does not exclude cancellation of the perturbed core value.

A more specific quadratic target can be stated using exactly the same physical kernel. Put
\[
T_m=\int|d\nu_m|,\qquad d\mu_m=|d\nu_m|/T_m,
\qquad \sigma_m=d\nu_m/|d\nu_m|,
\qquad c_m=\mathbb E_{\mu_m}\mathcal V_\ell.
\]
Then \(|\sigma_m|=1\) almost everywhere, \(|\mathbb E_{\mu_m}\sigma_m|=\mathfrak C_m^{-1}\), and
\[
\frac{\mathscr P_m^{\mathrm{out}}[\mathcal V_\ell]}
{\mathscr P_m^{\mathrm{out}}[1]}
=c_m+
\frac{\mathbb E_{\mu_m}
[(\sigma_m-\mathbb E\sigma_m)(\mathcal V_\ell-c_m)]}
{\mathbb E_{\mu_m}\sigma_m}.
\tag{26}
\]
The resulting paired quadratic estimate is
\[
\left|
\frac{\mathscr P_m^{\mathrm{out}}[\mathcal V_\ell]}
{\mathscr P_m^{\mathrm{out}}[1]}-c_m
\right|
\le\sqrt{\mathfrak C_m^2-1}\,
\sqrt{\mathbb E_{\mu_m}|\mathcal V_\ell-c_m|^2}.
\tag{27}
\]
Here \(|c_m-1|\le\delta_N\), while the variance is the difference of the actual weighted paired observables \(\mathbb E|\mathcal V_\ell|^2\) and \(|\mathbb E\mathcal V_\ell|^2\). A variance much smaller than the uniform estimate, or a direct bound on the numerator in (26), could therefore bypass a crude total-variation estimate. These are concrete source-specific core quantities; no arbitrary marked insertion is introduced.

The exact fifth-root estimate also must not be promoted to a small operator in the original scalar coefficient norm. In that norm, the factor \(1-x^\ell\) has order-one size; its small value at the regulated fifth-root angle uses angular cancellation. Similarly, (22) concerns a shrinking scalar-angle corridor, not the entire four-phase torus. Passing to the original four-charge norm still requires an angular localization argument and the actual complex core comparison.

Finally, a second long string generally places orbit nodes in both \(A\) and \(\zeta A\), and its cross interaction is not the singleton observable controlled here. Neither the arc argument nor (23) supplies an iteration through arbitrary signed compositions. The immediate useful target is the conditioned one-string physical core at the fifth-root angle, with the explicit double-trace current (20) as its first regular-source correction.
