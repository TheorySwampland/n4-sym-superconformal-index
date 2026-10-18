# Two-scalar reference and exterior obstruction

Date: 2026-10-18. Subtracting the complete two-scalar letter leaves a Fourier remainder whose decay, leading Bernoulli action, and exterior phase gap are uniform as both scalar decays tend to zero. The signed reference integral also has an exact Hall–Littlewood evaluation with only a linear-rank scalar singularity cost. Its total variation has a different behavior: explicit diffuse configurations produce a quadratic-rank logarithmic divergence, including at generic coincident scalar phases arbitrarily close to the dominant phases. The same lower bound holds for the total variation of the full physical integrand. Consequently the one-scalar diffuse argument cannot be transferred by taking an absolute reference-measure norm. These deductions concern the exact index integrand and await independent review; they do not determine the signed diffuse integral or prove a double-scalar coefficient theorem.

The geometric comparison is [double-scalar-geometry.md](double-scalar-geometry.md). The one-scalar estimates being compared are [scalar-onset.md](scalar-onset.md) and [scalar-exterior-pressure.md](scalar-exterior-pressure.md). The signed vacuum formula below agrees with [double-scalar-pole.md](double-scalar-pole.md).

## Exact reference

Write

\[
x=x_1,\qquad y=x_2,\qquad w=x_3,\qquad pq=xyw.
\]

The two scalar radii satisfy \(|x|,|y|<1\), with no uniform lower bound on their positive logarithmic decays. Assume the remaining three radii obey

\[
|w|,|p|,|q|\le e^{-c\beta}
\tag{1}
\]

for a fixed \(c>0\); their normalized logarithmic decays range in a fixed compact set. This includes the approach to \((b_1,b_2,b_3,b_p,b_q)=(0,0,2\beta,\beta,\beta)\).

Put \(P_m(U)=p_m(U)p_{-m}(U)\). The exact splitting is

\[
\begin{gathered}
f_m=f_m^{(0)}+g_m,\qquad
f_m^{(0)}=x^m+y^m-(xy)^m,\\
\boxed{\quad g_m=(1-x^m)(1-y^m)
\frac{w^m-p^m-q^m+(pq)^m}
{(1-p^m)(1-q^m)}.\quad}
\end{gathered}
\tag{2}
\]

In particular, the negative mixed term must be retained in the reference. Define the complex measure

\[
d\mu^{(0)}_{N;x,y}(U)
=dU_{U(N)}\exp\left(\sum_{m\ge1}\frac{f_m^{(0)}}mP_m(U)\right)
\tag{3}
\]

and the regular source

\[
R_N(U)=\sum_{m\ge1}\frac{g_m}{m}P_m(U).
\tag{4}
\]

Then, at every strict physical radius,

\[
I_N^U=\int e^{R_N}\,d\mu^{(0)}_{N;x,y}.
\tag{5}
\]

In eigenvalue coordinates \(u_i\in\mathbb T\), the density in (3), including the Weyl factor, is exactly

\[
\frac1{N!}
\prod_{i<j}|u_i-u_j|^2
\prod_{i,j=1}^N
\frac{1-xyu_i/u_j}{(1-xu_i/u_j)(1-yu_i/u_j)}
\prod_i\frac{d\theta_i}{2\pi}.
\tag{6}
\]

The abelian factor is

\[
I_1^U=\frac{1-xy}{(1-x)(1-y)}
\exp\left(\sum_{m\ge1}\frac{g_m}{m}\right).
\tag{7}
\]

The passage to \(SU(N)\) divides (5) by (7). On the whole phase torus its inverse costs at most
\(4(1-|xy|)^{-1}\exp(C/\beta^2)\). At the particular phases used below, \(x,y,xy\) remain separated from one, so this cost is bounded independently of the scalar boundary distance.

## Uniform regular source

All terms in the numerator of the fraction in (2) have a uniformly decaying fugacity. Therefore

\[
|g_m|\le
\frac{C e^{-c\beta m}}{(1-e^{-c\beta m})^2}
\le\frac{C}{\beta^2m^2},
\qquad
\sum_{m\ge1}\frac{|g_m|}{m}\le\frac C{\beta^2}.
\tag{8}
\]

The constants are uniform in both scalar decays and all fugacity phases. In particular,

\[
\beta^2\sum_{m>M}\frac{|g_m|}{m}\le\frac C{M^2},
\qquad
|\Re R_N(U)|\le\frac{CN^2}{\beta^2}
\quad(U\text{ on the actual torus}).
\tag{9}
\]

The source is holomorphic on a fixed gauge annulus of width proportional to \(\beta\). Both first scalar decays may vanish in this assertion. No separate flavor count is needed: (2) retains the complete three-chiral letter and the balance relation.

In a dominant chemical phase box, use the notation

\[
\Delta_i=d_i+\beta e_i,\qquad
\sigma=\beta v_1,\quad\tau=\beta v_2,\qquad
a_{\sigma,\tau}=\frac1{2\pi^2}\Re\frac{-i}{\sigma\tau}.
\]

The scaled parameters remain in a compact set, \(d_i\) are close to \(1/3\), and the first two electric decay ratios may be zero. The low-mode expansion used in scalar-onset.md applies after subtracting \(f_m^{(0)}\), which has modulus at most three. The high-mode estimate is (8). Hence

\[
\Re g_m
=a_{\sigma,\tau}\frac{\sum_i\sin(2\pi m d_i)}{m^2}
+r_m,
\qquad
\sum_{m\ge1}\frac{|r_m|}{m}\le\frac C\beta.
\tag{10}
\]

The same Bernoulli inequality consequently gives the pointwise regular-source bound

\[
\Re R_N(U)
\le N^2\Re F_0
-\frac c{\beta^2}\sum_{i,j}d_{\mathbb T}(u_i-u_j)^2
+\frac{CN^2}\beta,
\qquad
F_0=-\frac{\pi i d_1d_2d_3}{\sigma\tau}.
\tag{11}
\]

There is also a uniform exterior gap for the regular energy

\[
\mathcal E^{\rm reg}_{\beta,t,\theta}(\rho)
=\sum_{m\ge1}\frac{\Re g_m}{m}|\rho_m|^2.
\tag{12}
\]

Indeed, (9) supplies the uniform temperature-normalized tail, and \(\beta^2 f_m^{(0)}\to0\) at each fixed mode. The limiting angular-root classification and its strict equality cases are therefore the same as in scalar-onset.md. Outside fixed nested neighborhoods of the two dominant configurations,

\[
\sup_\rho\mathcal E^{\rm reg}_{\beta,t,\theta}(\rho)
\le\frac{C_0-\gamma}{\beta^2t_pt_q},
\qquad C_0=\frac{\pi^3}{6\sqrt3},
\tag{13}
\]

for a sufficiently small temperature threshold independent of both positive scalar decays. Equations (11) and (13) are statements about the regular source. Turning them into bounds on (5) requires an estimate for its complex reference functional; the signed vacuum evaluation does not itself supply that estimate.

## Signed vacuum cancellation

Let

\[
Z_N^{(0)}(x,y)=\int d\mu^{(0)}_{N;x,y}.
\]

An exact Hall–Littlewood calculation gives

\[
\boxed{
Z_N^{(0)}(x,y)
=\sum_{k=0}^N\frac{y^k}{(y;y)_k(x;x)_{N-k}}.
}
\tag{14}
\]

To see the normalization directly, first use the one-scalar measure
\(d\mu_{N;x}=dU\,\operatorname{PE}[x^mP_m/m]\). Hall–Littlewood Cauchy expansion and finite-rank orthogonality give

\[
\begin{aligned}
\operatorname{PE}\left[\frac{y^m(1-x^m)}mP_m\right]
&=\sum_{\ell(\lambda)\le N}y^{|\lambda|}
P_\lambda(U;x)Q_\lambda(U^{-1};x),\\
\int P_\lambda(U;x)Q_\lambda(U^{-1};x)\,d\mu_{N;x}
&=\frac1{(x;x)_{N-\ell(\lambda)}}.
\end{aligned}
\tag{15}
\]

The sum of \(y^{|\lambda|}\) over partitions of exact length \(k\) is \(y^k/(y;y)_k\), proving (14). The corresponding grand identity is

\[
\sum_{N\ge0}\nu^N Z_N^{(0)}(x,y)
=\frac1{(\nu;x)_\infty(\nu y;y)_\infty}
=\frac1{(1-\nu)(\nu x;x)_\infty(\nu y;y)_\infty}.
\tag{16}
\]

The last expression displays the symmetry between the two scalars. This evaluation is a cancellation in the full signed integral; it is not an independent-color string expansion.

For \(r=|x|<1\) and \(s=|y|<1\), coefficient positivity in (16) gives

\[
\boxed{
|Z_N^{(0)}(x,y)|
\le Z_N^{(0)}(r,s)
\le\left(\frac{1-rs}{(1-r)(1-s)}\right)^N.
}
\tag{17}
\]

For the last inequality, \(Z_N^{(0)}(r,s)\) is the complete homogeneous function of the positive alphabet \((1,r,r^2,\ldots,s,s^2,\ldots)\), and is bounded by the \(N\)-th power of its sum. Another useful bound follows directly from (14):

\[
Z_N^{(0)}(r,s)
\le\frac1{(r;r)_\infty(s;s)_\infty}.
\tag{18}
\]

Thus the full signed vacuum has the required linear-rank logarithmic singularity bound, or even a rank-independent bound at fixed strict radii. Neither inequality applies to its total variation or to its integral over a selected holonomy cell.

## Coincident-phase obstruction

Fix a phase \(\phi\) satisfying

\[
k\phi\notin2\pi\mathbb Z\qquad(1\le k\le4).
\tag{19}
\]

Such phases can be chosen arbitrarily close to \(2\pi/3\). Put

\[
x=y=(1-\delta)e^{i\phi},\qquad 0<\delta<\delta_0(\phi),\qquad N=4m.
\]

Consider three gauge clusters centered at \(1,e^{i\phi},e^{2i\phi}\), with occupancies

\[
(n_0,n_1,n_2)=(m,2m,m),
\tag{20}
\]

each in an arc of width proportional to \(\delta\). The only small intercluster denominator factors in (6) join consecutive clusters. There are two such scalar denominators for every ordered pair in the forward direction. The mixed numerator is small between the first and third clusters in the forward direction. Condition (19) excludes every other zero among these factors.

The powers of \(\delta\) are therefore

\[
\begin{array}{c|c}
\text{factor}&\text{power}\\\hline
\text{internal Haar Vandermonde}&6m^2-4m\\
\text{two consecutive scalar denominators}&-8m^2\\
\text{mixed numerator between the endpoints}&m^2\\
\text{integration measure}&4m.
\end{array}
\tag{21}
\]

The net power is \(-m^2\).

For a quantitative lower bound, choose disjoint subintervals within each cluster, centered at an equally spaced grid, with widths proportional to \(\delta/n_a\). For two labels in that cluster, their distance is bounded below by a fixed multiple of \(\delta|i-j|/n_a\). The product

\[
\prod_{1\le i<j\le n}\left(\frac{j-i}{n}\right)^2
=\frac{\left(\prod_{k=1}^{n-1}k!\right)^2}{n^{n(n-1)}}
\ge e^{-Cn^2}
\tag{22}
\]

follows, for example, by summing Stirling bounds. The subinterval volumes and \(1/N!\) cost at most \(e^{-CN\log(N+1)}\) beyond their explicit \(\delta^N\). Every other nonzero factor has a fixed phase-dependent lower or upper bound as appropriate. In particular each small numerator is bounded below by \(1-(1-\delta)^2\), while each small denominator is bounded above by \(C\delta\). Integrating the modulus over this set proves

\[
\boxed{
\int_{\mathcal D_\delta}|d\mu^{(0)}_{N;x,y}|
\ge\exp\left[
\frac{N^2}{16}\log\frac1\delta
-C_\phi N^2-CN\log(N+1)
\right].
}
\tag{23}
\]

Here \(\mathcal D_\delta\) denotes the indicated cluster set, and all constants are independent of \(\delta,N\). For \(\phi\) sufficiently close to \(2\pi/3\), the three clusters have fixed mutual angular separation. A sufficiently small fixed cover arc contains at most \(N/2\) particles. Thus \(\mathcal D_\delta\) lies in the diffuse region of the physical clump cover.

This lower bound concerns the legal order of limits: first choose a sufficiently small fixed \(\delta>0\), then let \(N\to\infty\) through multiples of four. Its coefficient of \(N^2\) is unbounded as that fixed scalar boundary distance is subsequently decreased.

## Distinct-phase obstruction

The phenomenon does not require coincident scalar phases. Choose distinct \(\alpha,\gamma\), both arbitrarily close to \(2\pi/3\), so that no nonzero integer pair \((a,b)\) with \(|a|,|b|\le6\) satisfies \(a\alpha+b\gamma\in2\pi\mathbb Z\). Set

\[
x=(1-\delta)e^{i\alpha},\qquad
y=(1-\delta)e^{i\gamma}.
\]

Use the finite orbit grid with centers \(e^{i(i\alpha+j\gamma)}\), \(0\le i,j\le5\), and occupancies \(m w_{ij}\), where

\[
w_{ij}=v_{(i+j)\bmod6},\qquad
(v_0,\ldots,v_5)=(4,3,1,0,1,3).
\tag{24}
\]

Zero occupancies are omitted. The total rank is \(N=72m\). Scalar poles connect horizontal and vertical neighboring grid points, while the mixed numerator vanishes on the \((1,1)\) diagonals. The quadratic exponent is

\[
\begin{aligned}
Q(w)&=\sum_{i,j}w_{ij}^2
-\sum_{i<5,j}w_{ij}w_{i+1,j}
-\sum_{i,j<5}w_{ij}w_{i,j+1}
+\sum_{i,j<5}w_{ij}w_{i+1,j+1}\\
&=216-150-150+76=-8.
\end{aligned}
\tag{25}
\]

As before, the linear Haar power cancels the measure power. The same subinterval construction gives

\[
\int_{\mathcal D_\delta}|d\mu^{(0)}_{N;x,y}|
\ge\exp\left[
\frac{N^2}{648}\log\frac1\delta
-C_{\alpha,\gamma}N^2-CN\log(N+1)
\right].
\tag{26}
\]

For phases sufficiently close to \(2\pi/3\), the grid falls into three separated groups according to \(i+j\bmod3\), each carrying rank \(N/3\). This is again diffuse. The finite nonresonance condition is open around any chosen pair that satisfies it; \(\delta\) is then chosen smaller than its fixed separation scale.

## Full physical integrand

By (9), the regular physical factor obeys

\[
e^{\Re R_N(U)}\ge e^{-CN^2/\beta^2}
\tag{27}
\]

on the actual torus, uniformly as the scalar decays vanish. Choose \(p,q\) in their dominant angular boxes and put \(w=pq/(xy)\). For sufficiently small \(\delta\), condition (1) holds uniformly, and the phases of all three chirals remain in the dominant chemical box when the scalar phases above are chosen sufficiently close to its common value. Multiplying (23) by (27) therefore gives

\[
\boxed{
\int_{\mathcal D_\delta}
\left|e^{R_N}\,d\mu^{(0)}_{N;x,y}\right|
\ge\exp\left[
\frac{N^2}{16}\log\frac1\delta
-C_{\beta,\phi}N^2-CN\log(N+1)
\right].
}
\tag{28}
\]

The distinct-phase analogue has coefficient \(1/648\). The abelian inverse in (7) has no scalar singularity at these chosen phases and only changes the finite \(\beta\)-dependent constant. Enlarge the cluster set by simultaneous gauge rotations, which preserves diffuseness and cannot decrease its total variation. The density and this enlarged event depend only on eigenvalue ratios. Factoring the common gauge rotation therefore gives the same lower bound on the normalized \(SU(N)\) quotient; imposing its trace does not remove the cluster construction.

Thus even the full physical diffuse total variation cannot have a uniform estimate consisting of the formal pressure, a fixed \(N^2/\beta^2\) action gap, and only \(O(N\log(1/\delta))\) scalar costs. At a fixed temperature, (28) exceeds every such bound when the fixed \(\delta\) is chosen sufficiently small.

This is an obstruction to that absolute-value argument, not a lower bound on the signed diffuse contribution. The signed vacuum (14) demonstrates that cancellations can remove precisely this large absolute mass. In particular, replacing the complex measure in (5) by its signed total mass and multiplying by \(e^{\sup\Re R_N}\) is not a valid inequality. A successful double-scalar exterior estimate needs a signed reference functional bound with the physical source retained, or a global recombination that remains valid after the physical cover. The one-scalar determinant bound and independent pure-color strings do not furnish either step.
