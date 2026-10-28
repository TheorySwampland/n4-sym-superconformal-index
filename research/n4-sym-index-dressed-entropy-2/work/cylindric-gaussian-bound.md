# Cylindric Gaussian bound

Date: 2026-10-28. Status: an explicit complete-mode estimate for the Gaussian-integrated periodic-Schur return integrand. Keeping the sign of the resonant fourth-multiple modes improves the bound to
\[
|\mathcal E_n|\le e^{11n^2},\qquad
|\mathcal E_n^{\lambda}|\le e^{172n^2}
\]
on the physical family and the stated marker rectangle, respectively. This note does not estimate the full sum over return order. The constants are proved analytically and are uniform through all sufficiently large integer ranks on the prescribed slow-radius family.

## Statement

Let
\[
x=ir,\qquad r=e^{-\delta},\qquad 0<\delta\le\frac1{100},
\]
\[
u=v=it,\qquad p=te^{-i\pi/4},\qquad
q=rte^{-i\pi/4},\qquad 0<t\le\frac14.
\]
Retain every physical mode, and define
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad v_m=\frac{h_m}{1-h_m}.
\]
Then the complete weighted mode sum satisfies
\[
\boxed{
S(\delta):=
\sum_{m\ge1}\frac{|v_m|e^{m\delta/2}}{m|1-x^m|}
\le\frac{400}{149}+\frac{25}{12238\delta}
<\frac{3}{100\delta}.}
\tag{1}
\]

For the odd-source marker, write
\[
h_m^{\lambda}=
\begin{cases}\lambda h_m,&m\text{ odd},\\h_m,&m\text{ even},\end{cases}
\qquad v_m^{\lambda}=\frac{h_m^{\lambda}}{1-h_m^{\lambda}}.
\]
On any parameter set satisfying the existing rectangle bounds
\[
|\lambda|\le\frac85,\qquad
\Re(1-h_m^{\lambda})\ge\frac1{10}
\quad(m\ge1),
\tag{2}
\]
the corresponding complete sum obeys
\[
\boxed{
S^{\lambda}(\delta)
\le\frac{6400}{149}+\frac{25}{12238\delta}
<\frac{11}{25\delta}.}
\tag{3}
\]
The second assertion uses the stated existing rectangle assumptions; this note does not reprove the marker rectangle. It does not require positivity of any Schur weight, Gaussian tilt, or return coefficient.

## Physical tail

The exact algebraic identity
\[
v_m=
\frac{u^m+v^m-(uv)^m-p^m-q^m+(pq)^m}
{(1-u^m)(1-v^m)}
\tag{4}
\]
gives
\[
|v_m|
\le\frac{4t^m+2t^{2m}}{(1-t^m)^2}
\le8t^m.
\tag{5}
\]
The same elementary estimate gives \(|h_m|\le8t^m\). Under (2),
\[
|h_m^{\lambda}|\le\frac{64}{5}t^m,
\qquad |v_m^{\lambda}|\le128t^m.
\tag{6}
\]
For \(4\mid m\), the marker is absent and the sharper physical estimate (5) remains available.

## Residue class

For every mode not divisible by four,
\[
|1-(ir)^m|\ge1.
\tag{7}
\]
Indeed the odd modes have modulus \(\sqrt{1+r^{2m}}\), and the modes congruent to two have modulus \(1+r^m\). Hence
\[
S_{4\nmid m}
\le8\sum_{m\ge1}\frac{(te^{\delta/2})^m}{m}
\le8\frac{te^{\delta/2}}{1-te^{\delta/2}}
\le\frac{400}{149}.
\tag{8}
\]
The last inequality uses
\[
e^{\delta/2}\le\frac1{1-\delta/2}\le\frac{200}{199},
\qquad te^{\delta/2}\le\frac{50}{199}.
\]
For the marked source, the same argument with \(128\) instead of \(8\) gives \(6400/149\).

For the modes \(m=4k\), the elementary inequality
\[
1-e^{-y}=2e^{-y/2}\sinh(y/2)\ge ye^{-y/2}
\quad(y\ge0)
\tag{9}
\]
implies
\[
S_{4\mid m}
\le\sum_{k\ge1}
\frac{8t^{4k}e^{2k\delta}e^{2k\delta}}{16k^2\delta}
=\frac1{2\delta}\operatorname{Li}_2(t^4e^{4\delta}).
\tag{10}
\]
Now
\[
e^{4\delta}\le\frac1{1-4\delta}\le\frac{25}{24},
\qquad t^4e^{4\delta}\le\frac{25}{6144},
\]
and the positive scalar series majorant \(\operatorname{Li}_2(z)\le z/(1-z)\), \(0\le z<1\), gives
\[
S_{4\mid m}\le\frac{25}{12238\delta}.
\tag{11}
\]
The marker does not alter this estimate. Combining (8) and (11) proves the first bounds in (1) and (3). The final rational inequalities follow from
\[
\frac4{149}+\frac{25}{12238}<\frac3{100},
\qquad
\frac{64}{149}+\frac{25}{12238}<\frac{11}{25}.
\tag{12}
\]

## Integrated dressing

The periodic-Schur Gaussian representation uses
\[
g_m=(1-x^m)h_m,
\quad p_m(a)=\sqrt{mg_m}\,Z_m,
\quad p_m(b)=\sqrt{mg_m}\,\overline Z_m,
\]
with one common branch of the displayed square root; the second factor is the same complex square root, not its conjugate. After dividing by the unrestricted periodic partition function, the normalized Gaussian covariance is \(1/(1-h_m)\). Completing each complex Gaussian integral gives the exact \(n\)-return dressing
\[
\mathcal E_n(\mathbf z,\mathbf w)
=\exp\left[
-\sum_{m\ge1}\frac{v_m}{m(1-x^m)}
\left(\sum_{i=1}^n(z_i^m-w_i^m)\right)
\left(\sum_{j=1}^n(z_j^{-m}-w_j^{-m})\right)
\right].
\tag{13}
\]
This identity retains complex signs. It can first be proved with finitely many modes, where it is an ordinary Gaussian identity, and then continued to the absolutely convergent mode series on the contours below. Under (2), the marked Gaussian completion is justified by the positive real part of each quadratic coefficient.

On the standard symmetric return contours
\[
|z_i|=e^{\delta/4},\qquad |w_i|=e^{-\delta/4},
\]
or with the two radii interchanged, each product of mode differences in (13) has modulus at most \(4n^2e^{m\delta/2}\). Therefore (1) and (3) imply the complete-mode bounds
\[
\boxed{|\mathcal E_n|\le
\exp\left[\frac{3n^2}{25\delta}\right]}
\tag{14}
\]
for the physical source, and
\[
\boxed{|\mathcal E_n^{\lambda}|\le
\exp\left[\frac{44n^2}{25\delta}\right]}
\tag{15}
\]
on the stated marker rectangle.

These estimates apply to the Gaussian-integrated integrand. To obtain a complete return coefficient, the canonical charge extraction and the thermal fermion factor must still be retained. In particular (14)–(15) do not authorize replacing the signed return by a positive Fredholm determinant or summing an uncontrolled high-return tail. For \(\delta_N=1/\log(N+e)\), the assumption \(\delta_N\le1/100\) holds eventually through every integer rank, without a rank subsequence.

## Resonant sign

The bounds (14)–(15) can be strengthened by retaining the real sign of the fourth-multiple modes. Write \(m=4j\), and put
\[
a=t^{4j},\qquad b=r^{4j},\qquad \sigma=(-1)^j.
\]
Equation (4) becomes the exact positive expression
\[
v_{4j}
=\frac{a[2-\sigma(1+b)-(1-b)a]}{(1-a)^2}
=\begin{cases}
\displaystyle\frac{a[(3-a)+b(1+a)]}{(1-a)^2},&j\text{ odd},\\[6pt]
\displaystyle\frac{(1-b)a}{1-a},&j\text{ even}.
\end{cases}
\tag{16}
\]
Thus every resonant coefficient is real and strictly positive for \(0<r<1\). At \(r=1\), the \(m\equiv0\pmod8\) coefficients vanish and the \(m\equiv4\pmod8\) coefficients remain positive. All these modes are unchanged by the odd marker.

On the symmetric contours write
\[
z_i=e^{\delta/4+i\theta_i},\qquad
w_i=e^{-\delta/4+i\phi_i},\qquad
U_m=\sum_i e^{im\theta_i},\quad V_m=\sum_i e^{im\phi_i}.
\]
With \(c=e^{m\delta/4}\), the two mode sums in (13) are \(cU_m-c^{-1}V_m\) and \(c^{-1}\overline U_m-c\overline V_m\). Their product has real part
\[
|U_m-V_m|^2-(c-c^{-1})^2\Re(U_m\overline V_m)
\ge-n^2(c-c^{-1})^2.
\tag{17}
\]
Consequently the entire resonant contribution to \(\log|\mathcal E_n|\) is at most
\[
n^2\sum_{4\mid m}\frac{v_m}{m}
\frac{(e^{m\delta/4}-e^{-m\delta/4})^2}{1-e^{-m\delta}}
\le\frac{\delta n^2}{4}\sum_{4\mid m}v_me^{m\delta/2}.
\tag{18}
\]
Here the exact ratio is \(e^{m\delta/2}\tanh(m\delta/4)\), and \(\tanh y\le y\). The complete tail (5) gives
\[
\sum_{4\mid m}v_me^{m\delta/2}
\le8\frac{t^4e^{2\delta}}{1-t^4e^{2\delta}}
\le\frac{200}{6247}<\frac1{31},
\tag{19}
\]
using \(e^{2\delta}\le50/49\) and \(t^4e^{2\delta}\le25/6272\). The resonant growth cost is therefore at most \(\delta n^2/124\), equally for the marked source.

For the nonresonant modes, the direct absolute estimate (8) suffices. Combining it with (18)–(19) yields the stronger complete-mode bounds
\[
\boxed{
|\mathcal E_n|
\le\exp\left[\left(\frac{1600}{149}+\frac{\delta}{124}\right)n^2\right]
\le e^{11n^2},}
\tag{20}
\]
\[
\boxed{
|\mathcal E_n^{\lambda}|
\le\exp\left[\left(\frac{25600}{149}+\frac{\delta}{124}\right)n^2\right]
\le e^{172n^2}.}
\tag{21}
\]
The same argument holds with the contour radii interchanged. The improvement removes the artificial \(1/\delta\) growth in the Gaussian dressing. It uses a sign of the exact resonant interaction, not positivity of the underlying process. The return-order estimate is kept in the parent route's record; the complementary high-return sum remains a separate task.
