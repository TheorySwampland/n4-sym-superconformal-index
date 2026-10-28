# First-field annulus

Date: 2026-10-28. Eleventh analytic batch. **A fixed portion of the actual bounded first-Gaussian-field annulus is now complete: its entire exterior beyond \(7N/4\) has negative quadratic rate uniformly on the odd-marker domain; at the physical marker the exterior beyond \(25N/16\) has negative quadratic rate.** The remaining pressure transfers to an explicit native gauge/field region with a zero-rate complement. The full signed pressure of that region remains unestimated. The derivations below and in the two companions await independent review.

The unit entry was read in full, together with the authoritative problem, input record, tenth continuation, and both new higher-return records. The Markdown style skill is applied. This route retains the original scalar sequence, complete higher-source bath, original first-field Gaussian precision, canonical coefficient, and unmarked \(SU(N)\) subtraction. It does not insert a Fredholm return-angle mask or average an uncontrolled infinite return sum.

## Exact native current

Use the prescribed physical family
\[
x=ir,\qquad r=e^{-\delta},\qquad u=v=it,\qquad
p=te^{-i\pi/4},\quad q=rp,
\qquad t\in\{1/4,2/9\},
\]
\[
\delta_N=\frac1{\log(N+e)},\qquad
\Omega_*=[0,11/10]+i[-1/20,1/2],
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},\qquad
h_m^{(\lambda)}=
\begin{cases}\lambda h_m,&m\text{ odd},\\h_m,&m\text{ even},\end{cases}
\qquad f_m^{(\lambda)}=x^m+(1-x^m)h_m^{(\lambda)}.
\tag{1}
\]
Put
\[
g=(1-x)\lambda h_1,\quad
Z_\lambda=\prod_m(1-h_m^{(\lambda)})^{-1},\quad
K_N(\lambda)=\frac{(x;x)_N}{Z_\lambda}.
\tag{2}
\]
The full normalized observable is
\[
H_N(\lambda)=\frac{e^GD_N I_N^{(\lambda)}}{Z_\lambda},\qquad
G=\sum_m\frac{(1-x^m)h_m}{m},\qquad
D_N=\prod_{j=2}^N(1-x^j).
\tag{3}
\]
In particular, \(G\) remains unmarked. Its normalization is the original \(SU(N)\) one.

Write \(P_m=\operatorname{Tr}U^m\), \(T=|P_1|\). Completing every Gaussian field \(m\ge2\) first gives, for any radial interval \(L<s\le R\), the exact finite-rank expression
\[
\boxed{
\begin{split}
H_N[L,R](\lambda)
={}&K_N(\lambda)\int_L^R2s e^{-s^2}\,ds
\int_{U(N)}
\exp\left[xT^2+
\sum_{m\ge2}\frac{f_m^{(\lambda)}}m|P_m|^2\right]
I_0(2\sqrt g\,sT)\,dU.
\end{split}}
\tag{4}
\]
Here \(I_0(2\sqrt z)=\sum_{k\ge0}z^k/(k!)^2\); the integrand is independent of the square-root choice. This is the original radial Hubbard mask. The angular integral of the first field, or equivalently a common center rotation of \(U\), proves (4). The full scalar gauge interaction stays inside its gauge integral.

The [radial companion](first-field-radial-current.md) completes the radial contour at fixed \(T\). If \(b^2=g\), \(a=\operatorname{Re}b\ge0\), and \(c_\theta=bT\cos\theta\), then
\[
\begin{split}
\int_L^\infty2s e^{-s^2}I_0(2bsT)\,ds
={}&\frac1{2\pi}\int_0^{2\pi}
\left[e^{-L^2+2Lc_\theta}
+\sqrt\pi c_\theta e^{c_\theta^2}
\operatorname{erfc}(L-c_\theta)\right]d\theta.
\end{split}
\tag{5}
\]
The translated Gaussian ray and its endpoint are both included. For \(aT>L\), its explicit radial saddle term is
\[
\mathbf1_{\{aT>L\}}e^{gT^2}
\operatorname{erf}\!\left(b\sqrt{T^2-L^2/a^2}\right),
\tag{6}
\]
with the exact reflected endpoint complement retained. Multiplication by the bath in (4) turns \(e^{gT^2}\) into the original complete first letter \(f_1=x+g\). Thus (6) is an insertion in the unknown physical gauge current, not an evaluated full amplitude.

The same companion gives the exact Laplace family
\[
\int_0^\infty e^{-zy}e^{-y}
\int_{U(N)}e^{xT^2+\sum_{m\ge2}f_m^{(\lambda)}|P_m|^2/m}
I_0(2\sqrt{gy}\,T)\,dU\,dy
=\frac{\mathcal Z_N(x+g/(1+z))}{1+z},
\tag{7}
\]
where \(\mathcal Z_N\) retains every higher letter. Its finite-annulus inverse is absolutely convergent. Moving the tail inversion across \(z=0\) restores the complete \(H_N\) as a residue; crossing \(z=-1\) requires its full essential residue. The original Gaussian precision cannot be replaced by a stable tilted precision without these factors and currents.

## Completed outer annulus

The [native-bath companion](first-field-native-bath.md) proves the following source bounds for all sufficiently large ranks:
\[
\kappa(g):=(\operatorname{Re}\sqrt g)^2
\le\frac53\quad(\lambda\in\Omega_*),
\qquad
\kappa(g)\le\frac32\quad(\lambda=1),
\]
\[
\operatorname{Re}f_2\le-\frac76,
\qquad
a_m:=\max(0,\operatorname{Re}f_m^{(\lambda)})
\le r^{m/2}\quad(m\ge2).
\tag{8}
\]
The second mode is unmarked. Its negative sign is used, rather than discarded in a positive bath comparison.

For \(u=T/N\), the elementary unit-circle moment relation gives
\[
\frac{|P_2|}{N}\ge(2u^2-1)_+.
\tag{9}
\]
For example, rotate so that \(N^{-1}P_1=u\), apply Jensen to \(\cos^2\theta\), and use \(\operatorname{Re}N^{-1}P_2=2\langle\cos^2\theta\rangle-1\).

The full positive character comparison, including every other mode, is
\[
\int_{U(N)}
\exp\left[v|P_1|^2+
\sum_{m\ge3}\frac{a_m}{m}|P_m|^2\right]dU
\le\frac1{1-v}\prod_{m\ge3}(1-a_m)^{-1}
\le\frac{e^{\pi^2/(3\delta)}}{1-v},
\qquad0\le v<1.
\tag{10}
\]
This follows from the finite-row character sum bounded by the complete symmetric-group orthogonality sum. It does not treat \(x^m\) as a small source.

For a chosen upper bound \(a\ge|\operatorname{Re}\sqrt g|\), define the native radial energy
\[
\boxed{
E_a(\rho,u)
=-\rho^2+2a\rho u-u^2
-\frac7{12}(2u^2-1)_+^2,
\qquad \rho=s/N,\quad0\le u\le1.
}
\tag{11}
\]
Using \(v=1-N^{-2}\) in (10), the complete radial integrand has upper exponential rate bounded by \(\max_{0\le u\le1}E_a(\rho,u)\), with only a factor \(e^{O(\delta^{-1}+\log N)}\). This bound retains the original factor \(e^{-s^2}\).

The companion supplies exact rational quartic certificates for
\[
\max_u E_{\sqrt{5/3}}(\rho,u)\le-\frac1{50}
\quad\left(\rho\ge\frac74\right),
\]
\[
\max_u E_{\sqrt{3/2}}(\rho,u)\le-\frac1{50}
\quad\left(\rho\ge\frac{25}{16}\right).
\tag{12}
\]
The derivative in \(\rho\) is strictly negative on these exteriors, so the complete infinite radial tail is integrable with the same negative quadratic gap.

Let \(J=\lfloor N\delta_N/40\rfloor\), and let \(\mathscr R_{N,J}^{>L}\) be the exact canonically projected higher-return functional on the original mask \(|Z_1|>L\). The finite low-return subtraction on this exterior remains exponentially small: its first-field precision is at least \(1/10\), while \(n\le J=o(N)\). The complete higher fields are integrated as in the inherited finite-order estimate. Consequently the new theorem concerns the actual high-return current:
\[
\boxed{
\sup_{\lambda\in\Omega_*}
|\mathscr R_{N,J}^{>7N/4}(\lambda)|
\le e^{-N^2/60},
\qquad
|\mathscr R_{N,J}^{>25N/16}(1)|
\le e^{-N^2/60}
}
\tag{13}
\]
through every sufficiently large integer rank. Every Gaussian field \(m\ge2\) remains unrestricted. No angular return selection occurs in (13).

Combined with the inherited sublinear-cylinder theorem, (13) replaces the original interval
\(N\sqrt{\delta_N}<|Z_1|\le5N\) by
\[
\boxed{
N\sqrt{\delta_N}<|Z_1|\le\frac74N
\quad\text{uniformly on }\Omega_*;
\qquad
N\sqrt{\delta_N}<|Z_1|\le\frac{25}{16}N
\quad\text{at }\lambda=1.
}
\tag{14}
\]
Both lower and upper added-one quadratic pressures are preserved. This is a completed nonempty portion of the requested annulus, not an extension of a finite return cutoff.

## Native gauge carrier

There is a further exact deletion inside the annulus. It is made in (4), after the higher Gaussian fields have been completed. It is not a mask on a Fredholm return angle.

First take the marker-independent value \(a_* =\sqrt{5/3}\), and define
\[
\mathcal L_N=\left\{(s,U):
N\sqrt{\delta_N}<s\le5N,
\quad E_{a_*}(s/N,|P_1|/N)>0\right\}.
\tag{15}
\]
Let \(\mathscr L_N(\lambda)\) be (4) with the indicator of (15). Its mask is independent of \(\lambda\), so \(\mathscr L_N\) is holomorphic on the marker interior. Equation (12) already makes (15) empty for \(s\ge7N/4\).

Let \(\mathscr D_N(\lambda)\) be the complementary native contribution within the original bounded annulus. On its support, (8)–(11) imply
\[
\begin{split}
&e^{-s^2}
\left|e^{xT^2+\sum_{m\ge2}f_m^{(\lambda)}|P_m|^2/m}
I_0(2\sqrt g\,sT)\right|\\
&\hspace{12mm}\le
e\,\exp\left[(1-N^{-2})T^2+
\sum_{m\ge3}\frac{a_m}{m}|P_m|^2\right].
\end{split}
\tag{16}
\]
Indeed, the missing factor is at most
\(\exp[N^2 E_{a_*}(s/N,T/N)+T^2/N^2]\le e\).
Integrating (16), using (10) and the annular radial area at most \(25N^2\), gives the quantitative complete complement
\[
\boxed{
\sup_{\lambda\in\Omega_*}|\mathscr D_N(\lambda)|
\le C_t N^4
\exp\left[\frac{1+\pi^2/3}{\delta_N}\right].
}
\tag{17}
\]
Thus its added-one quadratic rate is zero. All scalar pair interactions, gauge configurations in the mask, and higher physical modes have been included in this estimate.

To identify the original high-return carrier, denote by \(\mathscr P_{N,J}^{\rm ann}\) the finitely many canonically extracted orders \(0\le n\le J\) on the same radial annulus. The exact relation is
\[
\mathscr R_{N,J}^{\rm ann}
=\mathscr L_N+\mathscr D_N-\mathscr P_{N,J}^{\rm ann}.
\tag{18}
\]
The inherited finite-order estimate with \(L=5N\) gives
\[
\sup_{\lambda\in\Omega_*}|\mathscr P_{N,J}^{\rm ann}|
\le C_t(J+1)\delta_N^{-1/2}
\exp\left[180J^2+35NJ+
J\log(384/\delta_N^3)\right]
=e^{o(N^2)}.
\tag{19}
\]
Only a finite sum is used. Equation (18) is therefore an exact bridge to a native gauge mask, with a controlled complete error; it does not insert that mask into an uncontrolled averaged Fredholm series.

The inherited inner cylinder, the outer theorem (13), and (17)–(19) give
\[
\boxed{
H_N(\lambda)=\mathscr L_N(\lambda)+\mathscr E_N(\lambda),
\qquad
\sup_{\lambda\in\Omega_*}\log(1+|\mathscr E_N(\lambda)|)=o(N^2).
}
\tag{20}
\]
The error is holomorphic on the same interior. Consequently (20) also passes to the fixed two-segment marker current, with its unchanged Cauchy kernel.

At \(\lambda=1\), the identical construction with \(a_* =\sqrt{3/2}\) gives a smaller native carrier, supported below \(25N/16\), and the same explicit bound (17) for its complement. The scalar and singlet factors in (3) and their inverses have subquadratic logarithms. Hence these native carriers preserve the original physical slice's lower and upper added-one quadratic pressures. Their own signed rates have not been evaluated.

The retained set is explicit. For \(u\le1/\sqrt2\), it requires
\[
(a_*-\sqrt{a_*^2-1})u<\rho
<(a_*+\sqrt{a_*^2-1})u.
\tag{21}
\]
For larger \(u\), the negative second-mode term narrows that interval through (11). In particular a first field of macroscopic size in the remaining current must be accompanied by a macroscopic first gauge trace. The exact signed carrier is still (15), rather than a probabilistic assertion about independent field and gauge variables.

## Clock-equivariant contour test

A possible native gauge deformation has a precise limitation. On the complete conditional gauge cycle of (4), before imposing the mask (15), consider
\[
z(\theta)=e^{i\theta-\varepsilon\cos4\theta}.
\tag{22}
\]
The graph height is \(\pi/2\)-periodic. A scalar pair pole requires the relative phase \(\pm\pi/2\); at either phase the two graph heights coincide, so the relative modulus remains one and cannot equal \(r\) or \(r^{-1}\). Therefore (22) crosses no approaching scalar pair pole for any fixed strict \(r<1\). The regular source remains analytic for sufficiently small fixed \(|\varepsilon|\), by its geometric mode envelope. This checks the actual scalar contour, rather than importing a plain Haar theorem.

Nevertheless this graph misses the relevant first-harmonic phase force. Take the strictly positive density
\[
d\rho_b(\theta)=\frac{1+2b\cos\theta}{2\pi}\,d\theta,
\qquad0<b<\frac12,
\tag{23}
\]
and an original first field \(s=N\rho\) oriented along its real first moment. Its only positive Fourier moment is \(\rho_1=b\). At the physical marker, if \(a=\operatorname{Re}\sqrt g\), the native real action at \(\rho=ab\) is
\[
-\rho^2-b^2+2a\rho b=(a^2-1)b^2>0
\tag{24}
\]
for both prescribed values of \(t\) and all sufficiently large ranks. Thus this profile lies in the remaining positive-energy region; the test is not confined to a zero-energy boundary.

Every first variation under (22) vanishes. The quadratic real variation of the complete conditional action, including Haar repulsion, is
\[
\boxed{
\operatorname{Re}\{S(\varepsilon)-S(0)\}
=\varepsilon^2\left[
b^2\left\{-\frac12+
\frac34(1-\operatorname{Re}f_3)+
\frac54(1-\operatorname{Re}f_5)\right\}
(1-f_4)+\frac{a\rho b}{2}
\right]+o(\varepsilon^2).
}
\tag{25}
\]
For each fixed strict radius this follows by differentiating the actual scalar pair product and the Haar sine kernel. Equivalently, only modes \(1,3,4,5\) enter its second variation: the deformed first moments have product \(b^2(1+\varepsilon^2/2)\), the new third and fifth products are \(-9b^2\varepsilon^2/4\) and \(-25b^2\varepsilon^2/4\), and the fourth product is \(-4\varepsilon^2\). The regular source is kept in full; all other modes have zero second variation. The Haar Jacobian contributes only order \(N\), rather than order \(N^2\).

The existing complete-source bounds give
\[
\operatorname{Re}f_3\le\frac3{16},\qquad
\operatorname{Re}f_5\le\frac3{256},\qquad f_4<1.
\]
The coefficient in braces in (25) is consequently at least \(1377/1024\). The total quadratic real variation is strictly positive. Thus this legal clock-equivariant graph initially increases the modulus on the explicit retained profile; it supplies no uniform first-harmonic debit.

Equation (22) is a deformation test for the complete native gauge cycle. Deforming a hard subregion such as (15) would additionally require its boundary currents. No equality of a deformed masked current is claimed here. A non-equivariant graph would again encounter the approaching quarter-clock scalar contacts described in the functional record; those contacts cannot be omitted.

## Remaining task

The completed result is (13)–(14), with the original first-field annulus reduced to a fixed smaller radius, and the exact native carrier (20) with its quantitative complement (17). The radial saddle and endpoint decomposition is complete, and the direct stable Laplace substitution has its missing residue identified. The signed gauge amplitude inside the native carrier remains open.

The scalar pair interaction and finite-rank wall have not disappeared. The native gauge region cannot be intersected with the return-angle localization or the marker residue wedge without a further exact bridge. No full unstable pressure, full nonzero amplitude, original four-charge coefficient-window rate, or conclusion on the universal entropy equality follows from this batch.
