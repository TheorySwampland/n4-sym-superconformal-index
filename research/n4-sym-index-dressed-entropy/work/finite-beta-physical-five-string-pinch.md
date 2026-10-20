# A physical paired pinch in a five-string fiber

Date: 2026-10-20. An actual two-eigenvalue physical core creates a simple primitive zero outside the inner \(R\)-circle and a double primitive zero inside it. The exact signed capture sum has a complex zero at separation \(\Theta(N^{-5/2})\). At a real separation \(\Theta(N^{-3})\), its normalized cloud fiber instead has magnitude \(\Theta(N)\) and phase tending to \(\pi\). Every physical higher mode and the original bounded complex first-mode field are retained.

This is a conditional fiber result on specified common center circles. The circle-crossing incidence is derived below. Incidence of this mixed residue stratum in the original gauge integral, and cancellation after the remaining core integration, are not established. The physical core pair itself has a double vector zero, so the polynomial fiber enhancement is not a new pressure contribution. These deductions await independent review.

## Physical parameter and fiber

Use the benchmark

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\delta=\frac{\beta}{N^2},\qquad
t=e^{2\pi i/5-\delta},\qquad
R=t^5=e^{-5\delta},\qquad
\varepsilon=1-R,
$$
$$
p=e^{-\beta-i\pi/5},\qquad
v=pe^{4\pi i/5+\delta/2},\qquad
h_n=1-\frac{(1-v^n)^2}{(1-p^n)^2},\qquad
g_n=(1-t^n)h_n.
\tag{1}
$$

Let \(m\) be the number of complete five-strings and \(K\) the number of core eigenvalues, with \(K+5m\le N\). In the asymptotic statements assume

$$
\mu_-N\le m\le\mu_+N,\qquad
0<\mu_-\le\mu_+<\frac15.
\tag{2}
$$

The conditional primitive, including every mode \(n\ge2\), is

$$
A_\delta(x)=\frac{1-x}{1-t^{-1}x}
\frac{H_\delta(x)}{H_\delta(t/x)},
$$
$$
H_\delta(x)=e^{-h_1x}
\prod_{k\ge0}
\left[
\frac{(1-p^{k+1}x)^2(1-v^2p^kx)}
{(1-vp^kx)^2(1-p^{k+2}x)}
\right]^{k+1}.
\tag{3}
$$

The product is the meromorphic continuation of \(\exp(\sum_{n\ge2}h_nx^n/n)\); no physical Fourier cutoff is used. Set

$$
A(u)=\prod_{j=1}^K A_\delta(u/z_j).
\tag{4}
$$

Write \(P_n(\mathbf u)=\sum_{i=1}^m u_i^n\), \(A_5(w)=(1-w^5)/(1-w)\), and

$$
\gamma_n=g_nA_5(t^n)A_5(t^{-n}).
$$

The retained cloud source is

$$
\mathcal Q_m(\mathbf u)=
\exp\left[
NcA_5(t)\{P_1+t^{-4}P_{-1}\}
+\sum_{n\ge2}\frac{\gamma_n}{n}P_nP_{-n}
\right],
\tag{5}
$$

where \(c\) belongs to a fixed compact subset of \(\mathbb C\). This contains the original field and all internal cloud regular terms, including diagonal terms. Core-cloud higher modes are already included in (4).

For a common positively oriented circle \(\Gamma\), define

$$
I_m^\Gamma(A;\mathcal Q_m)=
\frac{1}{m!(1-R)^m}
\oint_{\Gamma^m}
\prod_{i<j}S_R(u_i/u_j)
\prod_i\frac{A(u_i)}{A(Ru_i)}
\mathcal Q_m(\mathbf u)
\prod_i\frac{du_i}{2\pi i u_i},
$$
$$
S_R(x)=\frac{(1-x)(1-x^{-1})}
{(1-Rx)(1-R/x)}.
\tag{6}
$$

The full mixed fiber, excluding the core's own weight and source, is

$$
\mathcal F_{m,N}(\mathbf z)
=t^{-10m^2}R^{-mK}I_m^{\mathbb T}(A;\mathcal Q_m).
\tag{7}
$$

These normalizations are the exact five-string quotient and finite-difference identities of [the quotient note](finite-beta-five-string-quotient.md) and [the mixed-cloud note](finite-beta-mixed-five-string-cloud.md).

## Actual physical divisor pair

For a small complex \(d\) with positive real part, choose

$$
b=R-\frac d2,\qquad
\alpha=R+\frac d2,\qquad
\boxed{z_1=pb,\qquad z_2=\alpha.}
\tag{8}
$$

First take \(K=2\). The zero of \(H_\delta(x)\) at \(x=p^{-1}\) gives a double zero of \(A_\delta(u/z_1)\) at \(u=b\). The scalar numerator in \(A_\delta(u/z_2)\) gives a simple zero at \(u=\alpha\). Thus, in a fixed complex disk about \(u=1\),

$$
\boxed{A(u)=(u-\alpha)(u-b)^2U(u),}
\tag{9}
$$

where \(U\) is holomorphic and nonzero, uniformly for large \(N\) and the \(d\)-ranges below.

These two anchors are constrained physical divisors, not independently inserted rational factors. The other near-unit primitive poles are

$$
u=(p/v)b \quad\hbox{of order two},\qquad
u=t\alpha \quad\hbox{of order one}.
\tag{10}
$$

Their phases tend to \(-4\pi/5\) and \(2\pi/5\), respectively. Both their primitive poles and their shifted insertion zeros are inside the unit circle when \(|d|=o(\varepsilon)\). All remaining physical divisors have a fixed radial separation from that circle. In particular, for \(d\) in a small complex neighborhood of a positive real value with \(|d|=o(\varepsilon)\),

$$
|b/R|<1<|\alpha/R|,
\tag{11}
$$

and the only insertion pole between the unit circle and a fixed outer circle \(|u|=\rho=e^\eta\), \(0<\eta<\beta/8\), is the simple pole at \(\alpha/R\).

The same construction permits a macroscopic separated spectator core. For example, take the remaining \(z_j\) in a fixed sufficiently small neighborhood of \(p^{1/2}=e^{-\beta/2-i\pi/10}\), with distinct values when a nonzero core weight is desired. Their primitive divisors stay a fixed radial distance from both center circles. Then (9) holds with

$$
\left|\frac{d}{du}\log U(u)\right|\le C(K+1)
\tag{12}
$$

on a fixed disk containing the retained capture chain. Constants are uniform in the spectator positions in that neighborhood. No separation between spectator eigenvalues is required for this fiber estimate.

On the outer circle the winding of each complete physical primitive is zero. For \(z_1\), the nearest double zero and double pole of \(H_\delta\) are both enclosed, as are its scalar zero and pole; their net winding is zero. For \(z_2\), both scalar anchors are enclosed and the regular factors have zero winding. The specified spectator neighborhood has the same zero-winding property. Thus the outer fiber has no additional winding factor.

The two core points also fit an increasing logarithmic graph: their angles differ by \(\pi/5+O(|d|)\), and their logarithmic radii differ by \(\beta+O(|d|)\). The spectators can lie between them on a smooth increasing arc. Its width is less than \(7\pi/5\) and its radial span is less than \(2\beta-\delta/2\), so the [contact-local construction](finite-beta-contact-local-cycle.md) preserves this core product patch. This observation concerns the core configuration; it does not assign the mixed five-string stratum an incidence in the original rank-\(N\) contour.

## Exact common-circle jump

The algebraic capture rule alone does not determine a contour coefficient. Here it does, because there is only one external simple insertion pole at each stage.

Put

$$
\alpha_\ell=\alpha R^{-\ell},\qquad
A_\ell(u)=(u-\alpha_\ell)(u-b)^2U(u),
\qquad 0\le\ell\le m.
\tag{13}
$$

For all these \(\ell\), the only insertion pole of \(A_\ell(u)/A_\ell(Ru)\) between \(|u|=1\) and \(|u|=\rho\) is \(\alpha_{\ell+1}\). Indeed, \(m\varepsilon=O(N^{-1})\), so the entire moving chain remains close to one and below \(\rho\).

To cross this pole, first move a common radius to \(r_-\), then to \(r_+\), with

$$
1\le r_-<|\alpha_{\ell+1}|<r_+,\qquad
Rr_+<r_-,\qquad
r_+<|\alpha_{\ell+2}|.
\tag{14}
$$

The last inequality is needed only while particles remain after capture. Such radii exist, even when the insertion pole is much closer than \(1-R\) to the unit circle. The middle inequality excludes every scalar pair pole on all intermediate mixed products of the two circles. Expanding the product-contour difference therefore gives the sum of the ordinary residues at the simple external insertion pole. Terms capturing two variables there vanish because their scalar pair numerator has a double zero at coincidence.

The identity

$$
\frac{u-a}{Ru-a}S_R\!\left(\frac{u}{a/R}\right)
=R^{-1}\frac{u-a/R}{Ru-a/R}
\tag{15}
$$

absorbs each captured particle into the next shifted primitive. Its logarithmic residue is \((1-R)/R\); after the scalar self-factor and canonical label count are included, capture at rank \(r\) has multiplier \(R^{-r}\). Every remaining source factor is evaluated at the captured center. The remaining small circles can return to the unit circle: the next insertion pole lies outside them, and no other external insertion pole has appeared.

Consequently the outward jump has positive residue sign, and solving for the inner integral introduces one minus sign per capture. Iterating gives the exact finite sum

$$
\boxed{
I_m^{\mathbb T}(A;\mathcal Q_m)
=\sum_{\ell=0}^m(-1)^\ell
R^{-m\ell+\ell(\ell-1)/2}
\frac{(\alpha_\ell-b)^2}{d^2}
\frac{U(\alpha_\ell)}{U(\alpha)}
\,
I_{m-\ell}^{\rho\mathbb T}
\left(A_\ell;\mathcal Q_m(\alpha_1,\ldots,\alpha_\ell,\cdot)\right).
}
\tag{16}
$$

Here \(I_0\) is evaluation of the retained source with no remaining variables. The endpoint factor telescopes exactly; (16) is the single simple-anchor specialization of [the capture algebra](finite-beta-five-string-capture-algebra.md). Its alternating coefficients have now been fixed by the stated circle deformation. There is no sum over independently ordered copies of the same residue.

## Full-source control of the outer term

Normalize the inner fiber by its scalar vacuum:

$$
F_m(d)=(R;R)_m I_m^{\mathbb T}(A;\mathcal Q_m),
\qquad
q=R^{-m}-1.
\tag{17}
$$

Equations (2) and (1) give \(q=\Theta(N^{-1})\). Define \(E_\ell(d)\) by multiplying the outer integral in (16) by \((R;R)_{m-\ell}\) and by \(U(\alpha_\ell)/U(\alpha)\). Then (16) becomes

$$
\boxed{
F_m(d)=\sum_{\ell=0}^m(-1)^\ell C_{m,\ell}
\left(\frac{\alpha R^{-\ell}-b}{d}\right)^2E_\ell(d),
}
$$
$$
C_{m,\ell}
=R^{-m\ell+\ell(\ell-1)/2}
\frac{(R;R)_m}{(R;R)_{m-\ell}}
=\prod_{j=0}^{\ell-1}(R^{-(m-j)}-1)
\le q^\ell.
\tag{18}
$$

The complete source obeys, uniformly in the parameter domains used below,

$$
E_0=1+O(N^{-1}),\qquad
E_1=1+O(N^{-1}),\qquad
|E_\ell|\le C e^{C\ell/N}.
\tag{19}
$$

Here is a direct justification retaining all modes. On a fixed annular collar of the outer circle, each physical primitive has a uniformly bounded logarithm after its zero winding is removed. Replacing \(\alpha\) by \(\alpha_\ell\) preserves this collar uniformly. Its multiplicative difference therefore contributes a one-body Laurent field with exponentially weighted coefficient sum \(O(K\delta)\). The first-mode cloud field has coefficient size \(O(N\delta)\).

Under the positive rank-\((m-\ell)\), real-\(R\) scalar measure, common rotation makes the mean of this nonconstant field zero, and \(\mathbb E|P_n|^2\le m-\ell\) gives variance \(O(N^{-1})\). Its supremum is \(O(1)\), so the elementary exponential remainder bound gives expectation \(1+O(N^{-1})\).

The physical coefficients in (5) satisfy the all-mode estimate

$$
|\gamma_n|\le C\delta^2n^2e^{-\sigma n}
\tag{20}
$$

for some fixed \(\sigma>0\). For \(5\nmid n\) the two five-string traces each supply \(O(n\delta)\); for \(5\mid n\) the physical \(g_n\) supplies the required \(O(n^2\delta^2)\). This is the bound in the quotient note. Every free or captured center here lies between radii \(1-O(\varepsilon)\) and \(e^\eta\); choose the fixed \(\eta\) small enough in (20). The entire internal regular exponent in (5) is then \(O(m^2\delta^2)=O(N^{-2})\) pointwise, including captured-free cross terms.

Finally, the captured first-mode exponent is \(O(\ell N\delta)=O(\ell/N)\), and (12) gives

$$
\frac{U(\alpha_\ell)}{U(\alpha)}
=\exp[O((K+1)\ell\varepsilon)]
=\exp[O(\ell/N)].
\tag{21}
$$

For \(\ell=0,1\) these factors are \(1+O(N^{-1})\); for all \(\ell\le m\) they yield the last estimate in (19). This proves the required outer estimate without replacing the physical source by a rational contact model.

## Complex zero at the physical pinch

Take

$$
d=\varepsilon\sqrt q\,s,\qquad |s-1|\le\frac14.
\tag{22}
$$

This disk lies in the chamber (11) for sufficiently large \(N\). Hence \(F_m(d)\) is holomorphic in \(s\) there, using the original fixed unit contours. The \(\ell=1\) term in (18) is

$$
-q\left(1+\frac{\alpha(R^{-1}-1)}d\right)^2E_1
=-\frac1{s^2}+O(\sqrt q).
\tag{23}
$$

For the remaining terms, \(|R^{-\ell}-1|\le C\ell\varepsilon\) for \(\ell\le m\), so

$$
\left|\frac{\alpha R^{-\ell}-b}{d}\right|^2
\le C\left(1+\frac{\ell^2}{q}\right).
$$

Thus (18)–(19) give the uniform tail estimate

$$
\sum_{\ell=2}^m C_{m,\ell}
\left|\frac{\alpha R^{-\ell}-b}{d}\right|^2|E_\ell|
\le C\sum_{\ell=2}^\infty q^\ell e^{C\ell/N}
\left(1+\frac{\ell^2}{q}\right)
=O(q).
\tag{24}
$$

Combining all terms proves

$$
\boxed{
F_m(\varepsilon\sqrt q\,s)=1-s^{-2}+O(\sqrt q)
}
\tag{25}
$$

uniformly on the closed disk in (22). Rouché's theorem gives exactly one zero there for large \(N\), counted with multiplicity, and its simple limiting location gives

$$
\boxed{
d_*
=\varepsilon\sqrt q\,[1+O(\sqrt q)]
=\Theta(N^{-5/2}),\qquad F_m(d_*)=0.
}
\tag{26}
$$

The modulus interpretation is intended in the last \(\Theta\) statement. The zero is generally complex. Neither the physical field nor the meromorphic background is assumed real, so (26) does not assert a zero on the real \(d\)-axis. It is an actual zero of the full conditional physical fiber, at a nonsingular core parameter and with a well-defined center contour.

## Real separation of order \(N^{-3}\)

Let \(\kappa\) belong to a fixed compact subinterval of \((0,\infty)\), and instead take

$$
d=\kappa\varepsilon q.
\tag{27}
$$

The same exact contour formula applies. Now the \(\ell=1\) term is of order \(q^{-1}\), while the \(\ell\ge2\) tail is \(O(1)\): use

$$
\left|\frac{\alpha R^{-\ell}-b}{d}\right|^2
\le C\left(1+\frac{\ell^2}{q^2}\right)
$$

in (18). Together with (19), this yields

$$
\boxed{
F_m(\kappa\varepsilon q)
=-\frac1{\kappa^2q}[1+O(q)].
}
\tag{28}
$$

Thus the fiber is nonzero for large \(N\), has modulus \(\Theta(N)\), and has phase \(\pi+O(N^{-1})\) modulo \(2\pi\). The positive factor omitted in this normalization is

$$
\frac{t^{-10m^2}R^{-mK}}{(R;R)_m}>0,
\tag{29}
$$

whose logarithm is \(O(N\log N)\). In particular, the signed phase reversal in (28) survives the scalar normalization.

## Core normalization and scope

The selected core ratio is

$$
\frac{z_2}{z_1}
=p^{-1}\frac{\alpha}{b},\qquad
\frac{z_2}{z_1}-p^{-1}=\frac{d}{pb}.
\tag{30}
$$

At \(p^{-1}\), the full physical core pair has a vector zero of order two. The scalar pair factor and the remaining physical factors are nonzero there. Consequently its exact local form is

$$
W_{12}(d)=d^2V_\delta(d),
\tag{31}
$$

where \(V_\delta\) is holomorphic and nonzero near this contact, with uniform bounds for \(K=2\). The first-mode subtraction changes only a nonvanishing exponential. At the real scale (27),

$$
\boxed{
d^2F_m(d)=-\varepsilon^2q[1+O(q)]
=-\Theta(N^{-5}).
}
\tag{32}
$$

The conditional \(O(N)\) enhancement therefore does not survive multiplication by this core zero as an enhancement of the pair weight. The exact zero in (26) remains a zero after multiplication because \(d_*\ne0\), but a zero of one conditional fiber does not determine the signed integral over core configurations.

The construction establishes that the actual physical primitive can exhibit cancellation, a complex fiber zero, and a real asymptotic phase reversal in a shrinking collar. It rules out a uniform nonzero positive-phase extension of the separated-fiber theorem across all such physical configurations. The proven circle incidence is specific to (8) and (13)–(16). The original mixed-stratum incidence, the integration of the core vector zero together with the cloud, and any order-\(N^2\) pressure conclusion remain separate tasks.
