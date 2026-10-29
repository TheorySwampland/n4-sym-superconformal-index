# Native clock energy

Date: 2026-10-28. Thirteenth analytic batch, baseline 5ef911a. **The entire retained original-gauge current can be restricted to an explicit low-mode real-energy cone with a completed exponentially vanishing error. This cone has quantitative clock-energy compactness and a uniform first-harmonic phase-force variance. It still permits macroscopic neutral quartet concentration, so it does not supply a contact-free signed debit.** An explicit concentrating family lies inside the trace band, marker wedge, and positive real-energy region. The full signed rate remains unestimated.

The unit entry was reread in full, together with the twelfth continuation. This record uses the completed original-gauge carrier in [the native annulus theorem](native-signed-annulus.md), rather than inserting a mask into an auxiliary-field or Fredholm-angle representation. The first Gaussian has already been integrated with its signs. Every remaining source mode and the original singlet normalization stay in the current. No gauge contour is deformed here.

## Original carrier and source

Keep the two physical slices
\[
x=ir,\qquad r=e^{-\delta_N},\qquad
u=v=it,\quad p=te^{-i\pi/4},\quad q=rp,
\qquad
t\in\{1/4,2/9\},
\]
\[
\delta_N=\frac1{\log(N+e)},\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad
f_m=x^m+(1-x^m)h_m.
\tag{1}
\]
For \(U\in U(N)\), write
\[
P_m=\operatorname{Tr}U^m,\qquad
\mu_m=P_m/N.
\]
The exact normalized original-gauge current is
\[
\mathcal G_N^\sigma
=K_N\int_{U(N)}
\sigma(U)\exp\left[\sum_{m\ge1}\frac{f_m}{m}|P_m|^2\right]dU,
\qquad
K_N=\frac{(x;x)_N}{\prod_{m\ge1}(1-h_m)^{-1}}.
\tag{2}
\]
Here \(\sigma\) is any bounded common-phase-invariant original-gauge multiplier. The physical \(SU(N)\) observable has the exact normalization
\[
H_N=\frac{e^GD_N I_N}{Z_1},\qquad
G=\sum_{m\ge1}\frac{(1-x^m)h_m}{m},\quad
D_N=\prod_{j=2}^N(1-x^j),\quad
Z_1=\prod_m(1-h_m)^{-1}.
\tag{3}
\]
Both directions of these normalizations have subquadratic logarithmic cost.

The inherited carrier is
\[
\mathcal R_N=
\left\{
\delta_N^{1/4}<|\mu_1|<b_t,\quad
Q_N(U)\in\mathcal W_t
\right\},
\]
\[
b_{1/4}=\frac9{10},\qquad b_{2/9}=\frac45,\qquad
Q_N(U)=\sum_{m\ {\rm odd}}\frac{(1-x^m)h_m}{m}|P_m|^2.
\tag{4}
\]
The wedge \(\mathcal W_t\) is the full odd-source wedge from [the signed-boundary theorem](signed-boundary-current.md), equations (20)–(24), with no omitted odd mode. The completed native bridge proves
\[
H_N=\mathcal G_N^{\mathbf1_{\mathcal R_N}}+\mathcal E_N,
\qquad
\log(1+|\mathcal E_N|)=o(N^2).
\tag{5}
\]

Use the already established complete source bounds
\[
\Re f_1-1\le a_t,\qquad
a_{1/4}=\frac{11}{40},\quad a_{2/9}=\frac1{20},
\]
\[
\Re f_2\le-\frac76,\qquad
[\Re f_m]_+\le e^{-m\delta_N/2}\quad(m\ge2),
\qquad
|h_m|\le8t^m.
\tag{6}
\]
The first two bounds and their regulator scope are recorded in the [native radial theorem](native-radial-cancellation.md) and [native bath theorem](first-field-native-bath.md). The all-mode positive envelope is the complete-bath estimate of [higher-return-functional.md](higher-return-functional.md), equations (C4)–(C6). No new estimate is substituted for the scalar sequence \(x^m\).

## Complete real-energy restriction

Set
\[
M_N=\lfloor\delta_N^{-1/2}\rfloor,\qquad
\mathcal A_N(U)
=\sum_{m=1}^{M_N}\frac{\Re f_m-1}{m}|\mu_m|^2.
\tag{7}
\]
Define the exact retained original-gauge region
\[
\mathcal R_N^{\rm energy}
=\mathcal R_N\cap\{\mathcal A_N\ge-\delta_N\}.
\tag{8}
\]
The entire complementary current has the uniform bound
\[
\boxed{
\sup_{\substack{|\sigma|\le1\\
\operatorname{supp}\sigma\subset\{\mathcal A_N<-\delta_N\}}}
|\mathcal G_N^\sigma|
\le e^{-\delta_NN^2/2}
}
\tag{9}
\]
for every sufficiently large integer rank. The supremum permits the original trace band and marker wedge as further multipliers.

To prove (9), use the nonnegative comparison activities
\[
v_m=
\begin{cases}
1-N^{-2},&1\le m\le M_N,\\
[\Re f_m]_+,&m>M_N.
\end{cases}
\tag{10}
\]
Positive power-sum character orthogonality gives the complete product bound
\[
\int_{U(N)}
\exp\left[\sum_{m\ge1}\frac{v_m}{m}|P_m|^2\right]dU
\le\prod_{m\ge1}(1-v_m)^{-1}
\le N^{2M_N}\exp\left[\frac{\pi^2}{3\delta_N}\right].
\tag{11}
\]
For the modes above \(M_N\), \(\Re f_m-v_m\le0\). For the first \(M_N\) modes, the difference is exactly their energy in (7), plus at most the harmonic sum \(\sum_{m\le M_N}1/m\). Therefore
\[
|\mathcal G_N^\sigma|
\le C_t
\exp\left[
N^2\sup_{\operatorname{supp}\sigma}\mathcal A_N
+2M_N\log N+\sum_{m\le M_N}\frac1m
+\frac{1+\pi^2/3}{\delta_N}
\right].
\tag{12}
\]
All high source modes remain in (10)–(12). On the region in (9), the negative term \(-\delta_NN^2\) dominates every displayed comparison cost, proving the claim.

The exact partition and (5) consequently give
\[
\boxed{
H_N=\mathcal G_N^{\mathbf1_{\mathcal R_N^{\rm energy}}}
+\widetilde{\mathcal E}_N,
\qquad
\log(1+|\widetilde{\mathcal E}_N|)=o(N^2).
}
\tag{13}
\]
Thus both upper and lower added-one quadratic pressures are those of one original-gauge current satisfying (8). This is a completed whole-current restriction; it is not a statement about a selected empirical profile.

## Clock coercivity

For the regulated scalar define
\[
\mathcal C_{r,M}^{\rm nr}(\mu)
=\sum_{\substack{2\le m\le M\\4\nmid m}}
\frac{1-\Re(ir)^m}{m}|\mu_m|^2,
\qquad
\mathcal C_{r,M}^{\rm res}(\mu)
=\sum_{\substack{m\le M\\4\mid m}}
\frac{1-r^m}{m}|\mu_m|^2.
\tag{14}
\]
On the physical family, every fourth-multiple \(h_m\) is real and satisfies
\[
0<h_m\le8t^m\le\frac1{32}\qquad(4\mid m).
\]
Hence its exact real coefficient is
\[
1-\Re f_m=(1-r^m)(1-h_m)
\ge\frac{31}{32}(1-r^m).
\tag{15}
\]
For odd \(m\ge3\), the scalar real part is zero and
\[
|(1-x^m)h_m|\le16t^m\le\frac14.
\]
For \(m\equiv2\pmod4\), \(m\ge6\),
\[
1-\Re f_m=(1+r^m)(1-\Re h_m)
\ge(1+r^m)(1-8t^m).
\]
The second mode itself is covered by (6). These complete inequalities imply
\[
1-\Re f_m\ge\frac34(1-\Re(ir)^m),
\qquad m\ge2,\quad4\nmid m.
\tag{16}
\]
Consequently the actual finite energy obeys
\[
\boxed{
\mathcal A_N
\le a_t|\mu_1|^2
-\frac34\mathcal C_{r,M_N}^{\rm nr}(\mu)
-\frac{31}{32}\mathcal C_{r,M_N}^{\rm res}(\mu).
}
\tag{17}
\]
On the entire retained region (8),
\[
\frac34\mathcal C_{r,M_N}^{\rm nr}
+\frac{31}{32}\mathcal C_{r,M_N}^{\rm res}
\le a_t|\mu_1|^2+\delta_N.
\tag{18}
\]
This bound retains the soft resonant energy rather than replacing it by a fixed positive gap.

For a limiting probability measure on the circle, write
\[
\mathcal C_0(\mu)=
\sum_{\substack{m\ge1\\m\ {\rm odd}}}
\frac{|\mu_m|^2}{m}
+2\sum_{\substack{m\ge1\\m\equiv2\ (4)}}
\frac{|\mu_m|^2}{m}.
\tag{19}
\]
Suppose a sequence of empirical measures belongs to (8) and converges weakly to \(\mu\). Since \(M_N\to\infty\), Fatou's inequality applied first to each fixed finite Fourier section of (18) proves
\[
\boxed{
\mathcal C_0(\mu)
\le
\begin{cases}
\dfrac{41}{30}|\mu_1|^2,&t=1/4,\\[1mm]
\dfrac{16}{15}|\mu_1|^2,&t=2/9.
\end{cases}
}
\tag{20}
\]
The regulated weights converge to one on odd modes and two on modes congruent to two modulo four. The first mode is then added explicitly to the tail estimate.
The classes in (20) are weakly closed subsets of the compact space of probability measures: the Fourier energy is lower semicontinuous and the first moment is continuous. Thus this is a compactness statement for the entire sequence of retained empirical measures, with no assertion of a bounded limiting density.

Let \(R\) denote rotation by \(\pi/2\). The scalar energy has the exact quotient identity
\[
\boxed{
\mathcal C_0(\mu)
=\frac12\sum_{m\ge1}
\frac{|(\mu-R_*\mu)_m|^2}{m}.
}
\tag{21}
\]
Thus (20) is coercivity on the part of the measure changed by a quarter rotation. The neutral quarter-invariant component is invisible to this limiting energy.

There is a precise atomic consequence. If \(\mathcal C_0(\mu)<\infty\), every atom has the same mass as its three quarter rotations. To see this, put \(\nu=\mu-R_*\mu\). Convergence of the series in (21) implies
\[
\frac1M\sum_{m=1}^M|\nu_m|^2\longrightarrow0.
\]
On the other hand, expanding this average as a double integral and using
\(M^{-1}\sum_{m=1}^M e^{im(\theta-\phi)}\to
\mathbf1_{\{\theta=\phi\}}\), with modulus at most one, gives its limit
\(\sum_\theta|\nu(\{\theta\})|^2\). Hence \(\nu\) has no atom. This proves the claimed equal quartet masses without asserting absolute continuity of \(\mu\).

## Uniform first-harmonic force

The exact second-mode coefficient gives a sharper consequence of the same retained energy:
\[
\mathcal A_N
\le a_t|\mu_1|^2-\frac{13}{12}|\mu_2|^2.
\]
Every point of (8) therefore satisfies
\[
\boxed{
|\mu_2|^2\le\frac{12}{13}
\left(a_t|\mu_1|^2+\delta_N\right).
}
\tag{22}
\]
Together with the complete trace band (4), this gives
\[
\limsup|\mu_2|
\le
\begin{cases}
\sqrt{2673/13000}<1/2,&t=1/4,\\
\sqrt{48/1625}<1/4,&t=2/9.
\end{cases}
\tag{23}
\]
In particular, the clean bounds \(1/2\) and \(1/4\) hold throughout the retained current for all sufficiently large \(N\).

For any real first-harmonic phase \(W(\theta)=A\cos(\theta-\phi)\), the empirical force has the exact identity
\[
\int|W'(\theta)|^2\,d\mu(\theta)
=\frac{A^2}{2}
\left[1-\Re(e^{-2i\phi}\mu_2)\right].
\tag{24}
\]
Consequently
\[
\boxed{
\int|W'|^2d\mu\ge
\begin{cases}
A^2/4,&t=1/4,\\
3A^2/8,&t=2/9,
\end{cases}
}
\tag{25}
\]
uniformly in its direction \(\phi\), on the entire retained original-gauge current.

There is also a positive-mass form of the criterion. At least \(1/7\) of the empirical mass lies where
\[
|W'|\ge |A|/(2\sqrt2)
\qquad(t=1/4),
\]
and at least \(3/13\) lies where
\[
|W'|\ge\sqrt3|A|/4
\qquad(t=2/9).
\tag{26}
\]
Indeed, if \(0\le Y\le1\) and \(\int Y\ge v\), then
\(\mu\{Y\ge v/2\}\ge v/(2-v)\); apply this to \(Y=\sin^2(\theta-\phi)\).

For completeness, the excluded second-mode sectors already have fixed negative quadratic rates, without first imposing the whole energy cone. Repeat (10) with only \(v_1=v_2=1-N^{-2}\) and keep the complete higher comparison bath. Inside the original trace band,
\[
\boxed{
\limsup_N\frac1{N^2}
\log\sup_{\substack{|\sigma|\le1\\
\operatorname{supp}\sigma\subset\mathcal R_N\cap\{|\mu_2|>d_t\}}}
|\mathcal G_N^\sigma|
\le-\gamma_t,
}
\tag{27}
\]
\[
(d_{1/4},\gamma_{1/4})
=\left(\frac12,\frac{577}{12000}\right),
\qquad
(d_{2/9},\gamma_{2/9})
=\left(\frac14,\frac{857}{24000}\right).
\tag{28}
\]
The two exact debits are
\[
\frac{13}{12}\left(\frac12\right)^2
-\frac{11}{40}\left(\frac9{10}\right)^2
=\frac{577}{12000},
\]
\[
\frac{13}{12}\left(\frac14\right)^2
-\frac1{20}\left(\frac45\right)^2
=\frac{857}{24000}.
\]
The comparison product costs only \(N^4e^{O(1/\delta_N)}\).

Equation (25) concerns any specified first-harmonic phase. It is not a lower bound for the derivative of the entire nonlinear original gauge phase, whose higher scalar and regular terms also vary. Nor is a hard mask in (8) or (27) transported through a contour deformation. These distinctions are necessary when using the criterion in a signed whole-cycle argument.

## Concentration that survives the criterion

The energy and trace constraints do not imply a fixed density bound, a fixed analytic strip, or absence of quartet concentration. This failure occurs inside the actual retained wedge.

Let \(P_w(\theta)\,d\theta/(2\pi)\) be the Poisson probability measure with Fourier coefficient \(e^{-w|m|}\), and let
\[
\omega_w=\frac14\sum_{j=0}^3R_*^jP_w.
\]
Fix \(0<\zeta<1/2\), choose \(w=\sqrt{\delta_N}\), and define the smooth positive probability measure
\[
\boxed{
\mu_{\zeta,N}
=(1-2\zeta)\omega_{\sqrt{\delta_N}}
+2\zeta(1+\cos\theta)\frac{d\theta}{2\pi}.
}
\tag{29}
\]
Its complete moments are
\[
(\mu_{\zeta,N})_1=\zeta,\qquad
(\mu_{\zeta,N})_2=0,
\]
\[
(\mu_{\zeta,N})_{4k}
=(1-2\zeta)e^{-4k\sqrt{\delta_N}},
\qquad
(\mu_{\zeta,N})_m=0
\quad(4\nmid m,\ m\ne1).
\tag{30}
\]
Thus its odd-source action is exactly \(g_1(r_N)\zeta^2\) after division by \(N^2\). This belongs to the physical wedge for sufficiently large \(N\): at the boundary root, both endpoint inequalities reduce to \(1-\Re g_1^{(0)}<0\). Its first moment is inside both trace bands.

Its complete regulated real Coulomb action is
\[
\begin{split}
\mathscr E_N(\mu_{\zeta,N})
:={}&\sum_{m\ge1}\frac{\Re f_m-1}{m}
|(\mu_{\zeta,N})_m|^2\\
={}&(\Re g_1(r_N)-1)\zeta^2\\
&-\frac{(1-2\zeta)^2}{4}
\sum_{k\ge1}
\frac{(1-r_N^{4k})(1-h_{4k})}{k}
e^{-8k\sqrt{\delta_N}}.
\end{split}
\tag{31}
\]
The complete scalar part of the last line is exactly
\[
\frac{(1-2\zeta)^2}{4}
\log\frac{1-r_N^4e^{-8\sqrt{\delta_N}}}
{1-e^{-8\sqrt{\delta_N}}}
=O(\sqrt{\delta_N}).
\tag{32}
\]
Its regular-source correction is \(O(\delta_N)\), since
\(1-r_N^{4k}\le4k\delta_N\) and \(\sum_k|h_{4k}|<\infty\) uniformly. Therefore
\[
\boxed{
\mathscr E_N(\mu_{\zeta,N})
\longrightarrow
(\Re g_1^{(0)}-1)\zeta^2>0.
}
\tag{33}
\]
The truncated energy (7) is also positive eventually, because every omitted term of (31) is nonpositive. Hence this family is compatible with (8), not merely with a larger unconstrained space.

Nevertheless its weak limit contains the quartet atomic mass
\[
\frac{1-2\zeta}{4}
\sum_{j=0}^3\delta_{j\pi/2}.
\tag{34}
\]
Its limiting clock energy is exactly \(\zeta^2\), and \(\mu_2=0\) makes the first-harmonic force variance in (24) exactly \(A^2/2\). Thus neutral concentration and a strong first-harmonic force can occur simultaneously.

These are legal empirical-profile witnesses. For each \(N\), quantile discretization of the smooth measure (29) gives \(N\) distinct angles with
\[
|\mu_m^{\rm empirical}-(\mu_{\zeta,N})_m|
\le2\pi m/N.
\]
This changes the first \(M_N\) energy and the complete geometrically weighted odd source by \(o(1)\). Strict trace, wedge, and positive-energy conditions therefore persist on nonempty neighborhoods of actual unitary configurations. This observation establishes compatibility with the original current; it is not a lower bound on its signed integral.

## Contact implication

The original first-harmonic non-clock graph is
\[
z(\theta;\epsilon)=e^{i\theta+\epsilon\sin\theta}.
\tag{35}
\]
For a pair separated by \(\pi/2\), its genuine scalar pole is crossed when
\[
\epsilon_*=
\frac{\delta_N}
{\sin\theta-\sin(\theta+\pi/2)}
\]
whenever the denominator is positive. On every quarter orbit, the four consecutive differences are
\[
\sin\theta-\cos\theta,\quad
\sin\theta+\cos\theta,\quad
-\sin\theta+\cos\theta,\quad
-\sin\theta-\cos\theta.
\]
Their positive maximum is
\[
\max\{|\sin\theta-\cos\theta|,
|\sin\theta+\cos\theta|\}\ge1.
\tag{36}
\]
Thus such an orbit has a scalar crossing by \(\epsilon\le\delta_N\). The regular physical source is analytic and nonzero at this strict scalar contact, so it does not erase the pole.

The concentrating family (29) shows why the whole-current energy criterion cannot justify a fixed non-clock deformation by excluding those configurations. Its neutral quartet component survives the trace, wedge, and positive-energy conditions, even though (25) gives a fixed phase-force variance. The complete contact current is consequently required to turn this force into a fixed signed debit.

The established result is the exact carrier (13), the quotient-energy bound (20), and the uniform first-harmonic force criterion (25)–(26). The nonlinear signed force of the full physical action, its complete non-clock contact transport, and the pressure of the remaining original-gauge current have not been evaluated. No full slice rate or four-charge entropy consequence follows yet.
