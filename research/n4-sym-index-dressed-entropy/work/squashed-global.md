# Squashed holonomy complement

A sharp central compact bound does not by itself control the full holonomy integral. The macroscopic complement remains uniformly suppressible near the dominant unequal-angle phase, and the weighted leading action survives independent nearby electric phases. The unresolved region is a core of rank \(N-h\) with \(h\le\kappa N\) physical external particles, especially when some core–external factors meet chiral walls.

This note proves the robust leading-action statements, gives an exact generic-period moment recurrence with its compact boundary forcing, and records the precise conditional bound that would complete the global upper estimate. It does not assume that an uninserted central determinant bound also bounds arbitrary insertions or smaller-rank minors.

Subsequent completion: [squashed-light-interface.md](squashed-light-interface.md) proves the physical conditional bound (23) using the direct compact light theorem. [squashed-closure.md](squashed-closure.md) performs the exact global summation and obtains the full-index bound. The reduction and the obstructions to weaker estimates below remain valid.

## Central input and parameter order

Assume that the actual central compact squashed integral, with its exact Cardy scalar and trace normalization, has upper bound
\[
|I_{N,\mathrm{central}}|
\le C_\beta e^{(N^2-1)\operatorname{Re}\mathcal F},
\qquad
\mathcal F=-\frac{\pi i\Delta_1\Delta_2\Delta_3}{\sigma\tau},
\tag{1}
\]
uniformly on a genuine neighborhood of the dominant phase and under nearby independent radius variations. The assumed statement includes the actual asymmetric central intervals and all FI endpoint terms. The goal here is to understand what must be added to (1) for the full exact index.

Choose a physical cover scale \(D>0\), independently of rank. The exact decomposition in [clump-decomposition.md](clump-decomposition.md) applies unchanged, because it is geometric and independent of the fugacities. In each noncentral sparse term,
\[
n=N-h,\qquad h\le\kappa N,
\qquad
[-D/2,D/2]\subset J-c\subset[-2D,2D],
\tag{2}
\]
\[
D/2\le d_e=|t_e-c|\le5/9.
\tag{3}
\]
After fixing the external variables and the SU trace branch, the remaining domain is the entire cube section over \(J-c\). Every occupancy predicate is external-only. A bound for an unrelated completed cycle cannot be substituted for this conditional integral.

The existing hierarchy is fixed geometric ratios, then \(D\), then a fixed positive \(\kappa\), then sufficiently small fixed \(\beta\), and finally \(N\to\infty\). A parameter neighborhood may be decreased after these choices but must remain independent of \(N\).

## Uniform macroscopic complement

Let the angular parameters have the form
\[
\sigma=\beta v_1,\qquad \tau=\beta v_2,
\qquad
\Delta_i=d_i+\beta e_i,
\tag{4}
\]
where \(d_i\) are real, \(\sum_i d_i=1\), and \(\sum_i e_i=v_1+v_2\). Let \(v_1,v_2,e_i\) range over a fixed compact neighborhood of the dominant Cardy ratios, with all fugacity decay rates bounded below by a positive constant times \(\beta\). Also suppose \(d_i\) lie in a sufficiently small fixed neighborhood of \(1/3\). These coordinates cover the two dominant phase neighborhoods after taking the conjugate branch separately.

Uniform Taylor expansion of the exact letter expression gives
\[
\operatorname{Re}f_m
=a_{\sigma,\tau}\frac{\sum_i\sin(2\pi m d_i)}{m^2}
+r_m,
\qquad
a_{\sigma,\tau}
=\frac1{2\pi^2}\operatorname{Re}\frac{-i}{\sigma\tau},
\tag{5}
\]
with
\[
\sum_{m\ge1}\frac{|r_m|}{m}\le\frac C\beta.
\tag{6}
\]
For \(\beta m\le1\), the numerator error is \(O(\beta m)\) and the denominator expansion gives an error \(O((\beta m)^{-1})\). For \(\beta m>1\), use the exponentially decreasing exact letter and the summable \((\beta m)^{-2}\) leading term. These are precisely the estimates of [clump-gap.md](clump-gap.md), now uniform in the compact parameter set. In this neighborhood \(a_{\sigma,\tau}\asymp\beta^{-2}>0\).

For the balanced real triple define the periodic Bernoulli kernel
\[
K_d(u)=\frac12\sum_{i=1}^3
\left[B_3(d_i+u)+B_3(d_i-u)\right],
\qquad G_d(u)=K_d(0)-K_d(u).
\tag{7}
\]
There are uniform constants \(c,C>0\) such that
\[
G_d(u)\ge c\,d_{\mathbb T}(u)^2,
\qquad
K_d(0)=3d_1d_2d_3.
\tag{8}
\]
Indeed for \(|u|<\min_i d_i\), the exact kernel formula of [cardy-phase.md](cardy-phase.md) gives \(G_d(u)=3u^2/2\). On the remaining compact set, the strict symmetric inequality \(G_{(1/3,1/3,1/3)}(u)\ge d_{\mathbb T}(u)^2\) persists by continuity. This supplies a uniform quadratic gap without a phase-by-phase saddle choice.

Put
\[
F_0=-\frac{\pi i d_1d_2d_3}{\sigma\tau}.
\]
For the original non-Haar factor \(W_N\), equations (5)–(8) imply
\[
\log|W_N(U)|
\le (N^2-1)\operatorname{Re}F_0
-\frac c{\beta^2}\sum_{i,j}d_{\mathbb T}(u_i-u_j)^2
+\frac{C(N^2+1)}\beta.
\tag{9}
\]
The Haar measure is kept normalized. Since \(\mathcal F-F_0=O(\beta^{-1})\), a region with no radius-\(\delta\) ball containing \((1-\kappa)N\) particles obeys
\[
\left|\int_{\mathrm{diffuse}}W_N\,dU\right|
\le
\exp\left[(N^2-1)\operatorname{Re}\mathcal F
-c\frac{\kappa\delta^2}{\beta^2}N^2
+C\frac{N^2+1}{\beta}\right].
\tag{10}
\]
Thus the macroscopic part is strictly below the central scalar whenever
\[
\beta\le c_0\kappa\delta^2.
\tag{11}
\]
The exact cover supplies a fixed \(\delta\) comparable to its smaller geometric width. No new contour argument is needed for this actual part of the original torus.

## Sparse wall count and leading action

Independent nearby electric potentials split the three coincident walls. A physical external particle can therefore provide between zero and three light flavors. Let \(f\le3h\) be the number of light flavor factors, and let \(v\le3h\) count the crossed heavy flavor walls, each with multiplicity one. At the symmetric specialization these become \(f=3w\) and \(v=3h_{\mathrm{far}}\).

If the light bands have width \(\Gamma=C_*D\), with \(C_*\) a fixed geometric constant chosen before \(D\), each particle carrying a light flavor has \(d_e\ge1/4\) after shrinking the electric phase neighborhood. If \(w\) is the number of such particles, then
\[
w\le f\le3w,
\qquad
Q:=\sum_e d_e^2
\ge(h-w)(D/2)^2+\frac w{16}.
\tag{12}
\]
The precise light centers are the physical bracket walls, rather than a fixed absolute holonomy location. Their perturbation from the leading \(d_i\) is \(O(\beta)\).

The leading heavy polynomial remains coercive. Uniformly for all \(d_i\) sufficiently close to \(1/3\) and \(0\le x\le5/9\),
\[
x^2-\sum_{i=1}^3(x-d_i)_+^2\ge c_1x^2.
\tag{13}
\]
For \(x\le1/4\), the left side is exactly \(x^2\); on \([1/4,5/9]\), use continuity and the strict bound
\(x^2-3(x-1/3)_+^2\ge x^2/2\). Hence, with \(U=\sum_e(t_e-c)\),
\[
NQ-U^2-n\sum_{e,i}(d_e-d_i)_+^2
\ge(c_1-h/N)NQ.
\tag{14}
\]
This is the generic leading counterpart of the all-heavy inequality in [chamber-action.md](chamber-action.md). It shows that unequal scalar phases do not remove the external action budget. It does not by itself estimate a retained light hyperbolic factor or its compact integral.

After exact heavy branch changes and light extraction, the level and complementary rank have the count structure
\[
M=N-v,\qquad K=M-f/2,
\qquad H=M-n=h-v.
\tag{15}
\]
The sign of \(H\) is unrestricted. In particular the light flavor number \(f\), the complementary rank \(H\), and the physical external number \(h\) cannot be identified with one another.

## Generic-period moment recurrence

There is a concrete algebraic replacement for the equal-period Bethe polynomial. Let the hyperbolic periods be
\[
\omega_1=ib,\qquad \omega_2=i/b,
\qquad \Gamma_b(z)=\Gamma_h(z;ib,i/b),
\]
and consider the one-body weight
\[
\mathfrak w(x)=e^{-\pi iKx^2+2\pi i\ell x}
\prod_{a=1}^{p}\Gamma_b(\mu_a+x)
\prod_{c=1}^{q}\Gamma_b(\nu_c-x),
\qquad f=p+q.
\tag{16}
\]
The FI convention in (16) is local to this section. Put
\[
z=e^{2\pi bx},\qquad y=e^{2\pi x/b},\qquad
q_b=e^{2\pi ib^2},\qquad M=K+f/2,
\]
\[
P(z)=\prod_{a=1}^{p}(z-e^{-2\pi b\mu_a}),
\qquad
Q(z)=\prod_{c=1}^{q}(1-q_b e^{-2\pi b\nu_c}z).
\tag{17}
\]
The hyperbolic shift equation gives exactly
\[
\boxed{
\frac{\mathfrak w(x+ib)}{\mathfrak w(x)}
=C z^{M-p}\frac{P(z)}{Q(z)},
}
\tag{18}
\]
where \(C\ne0\) is independent of \(x\). Each fundamental contributes a factor proportional to \(z^{-1/2}(z-e^{-2\pi b\mu})\); each antifundamental contributes a factor proportional to \(z^{1/2}/(1-q_b e^{-2\pi b\nu}z)\). The Gaussian contributes \(z^K\), proving the power \(M-p\).

Let
\[
A_{j,k}=\int_{\mathcal S}\mathfrak w(x)z^jy^k\,dx,
\qquad P(z)=\sum_{r=0}^{p}P_rz^r,
\qquad Q(z)=\sum_{r=0}^{q}Q_rz^r.
\tag{19}
\]
The row and column indices lie on their fixed integer or half-integer Weyl lattices. Applying the contour translation to
\(\mathfrak w(x)Q(z/q_b)z^jy^k\) gives
\[
\boxed{
\sum_{r=0}^{q}Q_rq_b^{-r}A_{j+r,k}
-Cq_b^j\sum_{r=0}^{p}P_rA_{j+M-p+r,k}
=B_{j,k}.
}
\tag{20}
\]
The constant sign \(e^{2\pi ik}\), independent of the column on its Weyl lattice, is absorbed into \(C\). The forcing \(B\) is the exact difference of the original and translated chains, including every crossed residue.

In the sparse regime \(K>|p-q|/2\), one has \(M>\max(p,q)\), and (20) is an order-\(M\) recurrence. Both its lowest and highest coefficients are nonzero. On an admissible completed cycle for which the regularized translation has no boundary or residue term, the infinite moment matrix consequently has rank at most \(M\). This gives overfilled vanishing when \(n>M\), without selecting Bethe roots. At \(b=1\), \(q_b=1\), and the recurrence becomes the constant-coefficient polynomial relation used by the equal-period method.

For the actual compact segment, \(B\) is present. A residue at a pole of multiplicity \(r\) gives a sum of at most \(r\) row–column outer products: derivatives of \(z^jy^k\) produce a polynomial of total degree at most \(r-1\) in \(j,k\), times separate exponentials. Endpoint-chain integrals generally have infinite rank. Thus the recurrence is finite order, but a finite number of light gamma factors is not a literal finite-rank perturbation of the compact moment matrix.

## Shift of the physical source

For one alphabet, write
\[
P_m=p_m(z)p_{-m}(z).
\]
Shifting one coordinate \(x_a\mapsto x_a+ib\) gives exactly
\[
\Delta P_m
=(q_b^m-1)z_a^m p_{-m}^{\mathrm{others}}
+(q_b^{-m}-1)z_a^{-m}p_m^{\mathrm{others}}.
\tag{21}
\]
The other alphabet is unchanged. In the modular coefficient of [squashed-core.md, equation (29)](squashed-core.md), the first factor satisfies
\[
\begin{aligned}
(q_b^m-1)a_{\tau,m}
=-\frac{
\sum_i(R_{i,\tau}^m-q_b^mT_{i,\tau}^m)
-H_\tau^m(1-q_b^m)
}{m(1-H_\tau^m)}.
\end{aligned}
\tag{22}
\]
The negative-shift coefficient has the same numerator divided additionally by \(-q_b^m\). Therefore the apparent coalescing-period denominator cancels in the source shift itself. This identity holds on the common compact annulus where the original modular expansions converge, and then by analytic continuation within that domain. It does not authorize an infinite Fourier completion.

The full source turns (20) into a finite-order recurrence with an additional infinite-band analytic multiplier. Removing the explicit small divisor is useful, but the multiplier contains the other core power sums, which can be of order \(N\). A rank-uniform operator bound is still required. Neither (18) nor cancellation in (22) alone supplies it.

## Sufficient conditional compact bound

The exact geometric summation would close if the normalized actual conditional density satisfied, uniformly for all (2)–(3) and nearby parameters,
\[
\begin{aligned}
\log|\rho_h|-\log\frac{(C/\beta)^h}{h!}
\le{}&-c\frac{NQ}{\beta^2}
+A\frac{Nf\Gamma^2}{\beta^2}
+B\frac{h^2}{\beta^2}\\
&+C\frac{Nh}{\beta}
+C'Nh\epsilon_{\beta,D},
\qquad
\epsilon_{\beta,D}\le C\beta^{-P}e^{-cD/\beta}.
\end{aligned}
\tag{23}
\]
The exact scalar extraction, external–external pair factors, FI projection, physical vector factors, and all completion boundaries must be included once in this density. The constants \(A,B,C\) must be fixed uniformly as \(D\) is decreased with the geometric ratios held fixed. An uninserted central value is not (23).

Equation (12) shows why this is the right count. First choose \(D\) so that \(3A\Gamma^2\) is a small fraction of the fixed wall budget \(c/16\). Then choose \(\kappa\ll D^2\) to absorb \(Bh^2/\beta^2\). Finally choose \(\beta\ll\kappa\delta^2\) and \(\beta\ll D^2\), absorbing the linear and exponentially small terms and satisfying (11). One obtains
\[
|\rho_h|\le\frac{(C/\beta)^h}{h!}
\exp\left[-c'\frac{NhD^2}{\beta^2}\right].
\tag{24}
\]
The existing exact cover multiplicities then sum as
\[
\sum_{h\ge1}\frac h{h!}
\left(\frac C\beta e^{-c'ND^2/\beta^2}\right)^h
=x_Ne^{x_N},
\tag{25}
\]
up to the already tracked polynomial trace factors. Together with (1) and (10), this would give the desired full-index upper bound on each dominant phase neighborhood. For an upper bound, the \(N\) central copies cost only \(\log N\); no lower-bound noncancellation claim is needed.

## Two losses that do not close the hierarchy

Replacing \(f\) by \(|H|\) in the quadratic allowance is not harmless. A cell can have \(f=0\), \(H=h\), and all external distances of order \(D\). An allowance \(CNHD^2/\beta^2\) then has the same scale as its entire external action. Decreasing \(D\) does not improve their ratio. By contrast, a light flavor is attached to a distance bounded below near \(1/3\), which is precisely the extra room used in (12).

A generic analytic-field estimate quadratic in a norm of size \(h/\beta^2\) gives \(Ch^2/\beta^4\). Absorbing that into the ordinary external action would require
\[
\kappa\ll\beta^2D^2.
\tag{26}
\]
The available macroscopic bound (11), with \(\delta\asymp D\) at fixed geometric ratios, requires
\[
\kappa\gg\beta/D^2.
\tag{27}
\]
These cannot both hold as \(\beta\downarrow0\). Even a light-only norm \(fD^2/\beta^2\), squared by the insertion theorem, requires \(\kappa\ll\beta^2/D^4\), again incompatible with (27) in the needed regime \(\beta\ll D^2\). Choosing a smaller \(\kappa(\beta)\) therefore does not repair the current proof. A stronger macroscopic estimate, or a different light-source estimate, is necessary for that route.

The finite analytic-field theorem in [squashed-contour.md](squashed-contour.md) does provide exterior-power control useful for source-free or heavy analytic minors. Light hyperbolic gamma factors have an infinite two-period divisor and need not be analytic on the full annuli required there. Their compact recurrence (20), with its source deformation (22), specifies a concrete additional operator problem. Generic-period hyperbolic electric–magnetic duality is another possible route to this same conditional estimate, but its low magnetic rank, mass contacts, pole crossings, and compact endpoints must all be controlled with the count in (23).

The conclusion of this reduction is that the macroscopic region and leading external action are stable off the equal-period slice, while the central theorem alone does not establish (23). That additional input is now proved in squashed-light-interface.md, with the original light-flavor count and every physical scalar and measure factor retained. The full-index consequence is in squashed-closure.md.
