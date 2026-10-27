# Exceptional chiral geometry and complete source perturbation

Batch 59, baseline `d809b33`. The physical condition \(\operatorname{Re}f_1\ge11/8\) at \(c=1\) does not force the three chiral phases near an equal-phase configuration: a new exact phase specification lies strictly inside this exceptional set while all three equal-phase barycentric weights are below \(1/2\). Its chiral trace even lies inside the unit disk in the interior of the deltoid.

There is nevertheless a quantitative extension mechanism for actual contour bounds. The complete source difference from any equal-phase reference obeys a sharp \(m^2\) trace estimate and decays geometrically with \(X^m=e^{-m}\). Its full chiral integrand ratio is analytic on a much larger pair annulus than the original vector Fourier expansion. The resulting explicit constants extend a reference total-variation upper bound to a chiral neighborhood. They do not transfer a signed reference value through cancellation.

The [entry](../ENTRY.md) was read in full. This note uses the existing exact image and source recurrence without rerunning their checks. The new [small scalar certificate](physical-exceptional-chiral-geometry-59.py), with [saved output](physical-exceptional-chiral-geometry-59.json), verifies the physical counterexample to clustering and the complete perturbation constants. No index integral, old certificate, or independent review is evaluated.

## Exact real chiral domain

Fix \(c=1\), with

\[
X=e^{-1},\quad P=e^{-1/17},\quad Q=e^{-50/17},
\quad p=Pe^{i\alpha},\quad z=X^3e^{i\sigma},\quad q=z/p.
\]
\[
v=e^{i\sigma/3},\qquad x_j=Xvu_j,
\qquad |u_j|=1,\quad u_1u_2u_3=1,
\qquad S=u_1+u_2+u_3.
\tag{1}
\]

The cube-root choice only permutes the descriptions below. The [complete image theorem](physical-first-mode-image-hull-57.md) gives the exact filled deltoid
\(\Delta(S)=|S|^4-8\operatorname{Re}S^3+18|S|^2-27\le0\).
Let \(\omega=e^{2\pi i/3}\), and define its real barycentric coordinates by

\[
\lambda_k=\frac13+\frac29\operatorname{Re}(\omega^{-k}S),
\qquad S=3\sum_{k=0}^2\lambda_k\omega^k,
\qquad \sum_k\lambda_k=1.
\tag{2}
\]

Writing \(e_2=\lambda_0\lambda_1+\lambda_1\lambda_2+\lambda_2\lambda_0\) and \(e_3=\lambda_0\lambda_1\lambda_2\), direct substitution gives \(\Delta(S)=729(e_2^2-4e_3)\). Therefore the complete physical domain is the real semialgebraic set

\[
\boxed{
\lambda_k\ge0,\qquad \sum_k\lambda_k=1,
\qquad
(\lambda_0\lambda_1+\lambda_1\lambda_2+\lambda_2\lambda_0)^2
\le4\lambda_0\lambda_1\lambda_2.
}
\tag{3}
\]

This retains the curved physical image, rather than only its triangular convex hull. A convenient two-real-variable parametrization is

\[
\boxed{
\begin{gathered}
\lambda_0=t^2,\qquad
\lambda_1=\frac{1-t^2+s}{2},\quad
\lambda_2=\frac{1-t^2-s}{2},\qquad 0\le t\le1,\\
\max\{0,(1+t)^3(1-3t)\}
\le s^2\le(1-t)^3(1+3t),\\
S=\frac{9t^2-3}{2}+\frac{3\sqrt3}{2}is.
\end{gathered}}
\tag{4}
\]

To derive (4), substitute the last line into the deltoid polynomial and solve the resulting quadratic in \(s^2\). Its two roots are precisely \((1+t)^3(1-3t)\) and \((1-t)^3(1+3t)\). The upper root is no larger than \((1-t^2)^2\), so the nonnegativity of \(\lambda_1,\lambda_2\) is automatic. When \(t<1/3\), the two allowed signs of \(s\) are separated by a genuine excluded interval.

For fixed \((\alpha,\sigma)\), set
\(F_k=1-(1-Xv\omega^k)^3/[(1-p)(1-q)]\) and \(r_k=\operatorname{Re}F_k\). The actual first mode satisfies \(f_1=\sum_k\lambda_kF_k\), so its exceptional constraint is exactly

\[
\boxed{
\frac{r_1+r_2}{2}
+t^2\left(r_0-\frac{r_1+r_2}{2}\right)
+\frac{s}{2}(r_1-r_2)\ge\frac{11}{8}.
}
\tag{5}
\]

Equations (4)–(5) give a complete real domain for the chiral fiber over the two retained phases. Every higher mode remains the original correlated polynomial of \(S,\bar S\) given by the [Newton recurrence](physical-first-mode-ellipse-57.md), rather than an independently enlarged phase box.

## Sharp conditional distance to an equal-phase reference

For any fixed \(k\), the exact identity
\(\sum_j|u_j-\omega^k|^2=9(1-\lambda_k)\)
already measures phase dispersion. The deltoid supplies the sharper trace-distance bound

\[
\boxed{
d_k:=|S-3\omega^k|
\le M(\lambda_k):=
3\sqrt3(1-\sqrt{\lambda_k})\sqrt{1+2\sqrt{\lambda_k}}.
}
\tag{6}
\]

This is sharp at each fixed \(\lambda_k\). For \(k=0\), put \(x=\operatorname{Re}S=(9\lambda_0-3)/2\) and \(y=\operatorname{Im}S\). The deltoid inequality is quadratic in \(y^2\). Its upper root, or equivalently the upper bound in (4), gives
\(|S-3|^2\le27(1-\sqrt{\lambda_0})^2(1+2\sqrt{\lambda_0})\).
The corresponding boundary point is physical, proving sharpness. Rotation proves the other cases. The function \(M\) decreases on \([0,1]\), and \(M(1-\varepsilon)=(9/2)\varepsilon+O(\varepsilon^2)\).

This becomes an actual clustering conclusion only when the first-mode vertex values provide a gap. Suppose, after relabeling,
\(r_0>\tau>r_1\ge r_2\), with \(\tau=11/8\) or another chosen threshold. Then

\[
\boxed{
\operatorname{Re}f_1\ge\tau
\quad\Longrightarrow\quad
\lambda_0\ge\frac{\tau-r_1}{r_0-r_1},
\qquad
d_0\le M\left(\frac{\tau-r_1}{r_0-r_1}\right).
}
\tag{7}
\]

Indeed \(\sum_k\lambda_kr_k\le\lambda_0r_0+(1-\lambda_0)r_1\). This statement can be used over a phase box after enclosing its vertex values. It does not apply when a second vertex also exceeds the threshold.

## A physical exceptional point without clustering

Take the following exact data:

\[
\boxed{
\alpha=-\frac{2\pi}{25},\qquad
\sigma=-\frac\pi5,\qquad
S=\frac{1+9i}{10}.
}
\tag{8}
\]

The physical \(u_j\) are the roots of
\(w^3-Sw^2+\bar S w-1\).
Here \(|S|^2=41/50<1\) and \(\Delta(S)=-24079/2500<0\), so the exact image theorem proves that these are three distinct unit roots with product one. Thus (8), together with (1), specifies an actual balanced four-phase source. In particular \(\arg q=-3\pi/25\).

Its barycentric weights are exactly

\[
\boxed{
\lambda_0=\frac{16}{45},\qquad
\lambda_1=\frac{29}{90}+\frac{\sqrt3}{10},\qquad
\lambda_2=\frac{29}{90}-\frac{\sqrt3}{10},
\qquad 0<\lambda_k<\frac12.
}
\tag{9}
\]

The new outward 192-bit calculation retains the balanced denominator and certifies

\[
\boxed{
f_1=1.4770035254822102466\ldots
+3.8053339883058419111\ldots i,
\qquad \operatorname{Re}f_1>\frac{147}{100}>\frac{11}{8}.
}
\tag{10}
\]

Its distance to the nearest equal-phase cusp is
\(\sqrt{253/25-(27/10)\sqrt3}=2.3331229756\ldots>23/10\).
No cusp has even a majority barycentric weight. These strict inequalities persist on a nonempty open set of original physical phases.

The lack of phase clustering is also visible without a choice of fixed-product cusp. If three unit phases all lie in an arc of width \(2\pi/3\), rotation to its midpoint gives a real sum of at least \(3\cos(\pi/3)=3/2\). That would imply \(|S|\ge3/2\), contradicting \(|S|<1\) here. Thus the three chirals in this example do not fit in any arc of width \(2\pi/3\). The exceptional threshold alone cannot justify an equal-flavor neighborhood cover.

## Sharp complete power-sum perturbation

Let \(T_m=\sum_ju_j^m\). For every \(|u|=1\) and integer \(m\ge1\),

\[
u^m-1
=m(u-1)+(u-1)^2
\sum_{a=0}^{m-2}(m-1-a)u^a,
\tag{11}
\]

where the sum is empty for \(m=1\). Summing this identity and using
\(\sum_j|u_j-1|^2=2(3-\operatorname{Re}S)\) gives

\[
|T_m-3-m(S-3)|
\le m(m-1)(3-\operatorname{Re}S).
\tag{12}
\]

Consequently, for every physical trace and every mode,

\[
\boxed{
|T_m-3\omega^{km}|
\le m^2|S-3\omega^k|=m^2d_k.
}
\tag{13}
\]

The factor \(m^2\) is sharp. With \((u_1,u_2,u_3)=(e^{it},e^{-it},1)\), the ratio \(|T_m-3|/|S-3|\) tends to \(m^2\) as \(t\to0\). No small-phase assumption or root-separation condition is used in (13).

Keep \(p,q,z\) fixed and compare the actual source with the equal-phase reference \(x_j^{(k)}=Xv\omega^k\). The exact source recurrence gives

\[
f_m-f_m^{(k)}
=\frac{X^mv^m(T_m-3\omega^{km})
-X^{2m}v^{2m}(\overline{T_m}-3\omega^{-km})}
{(1-p^m)(1-q^m)}.
\tag{14}
\]

Hence the complete correlated difference obeys

\[
\boxed{
|f_m-f_m^{(k)}|
\le m^2d_k\,
\frac{X^m+X^{2m}}{(1-P^m)(1-Q^m)}.
}
\tag{15}
\]

The difference decays with \(X^m=e^{-m}\), even though a phase-uniform bound on the full source decays only with \(P^m=e^{-m/17}\). The vector and fixed-product parts cancel before any modulus is taken. This distinction permits a useful strip of analytic continuation for the ratio.

## Complete integrand ratio on a common contour

Let \(w_1,\ldots,w_N\in\mathbb C^*\) be the gauge eigenvalues on a common contour, and suppose their logarithmic modulus spread obeys

\[
\max_j\log|w_j|-\min_j\log|w_j|\le a<1.
\tag{16}
\]

Every pair ratio then lies in the annulus \(e^{-1}<|w_i/w_j|<e\). Each physical chiral gamma pair, for either source, is analytic and nonzero there: its nearest possible outer pole has modulus \(X^{-1}=e\), and its nearest possible inner pole has modulus \(X=e^{-1}\); its zeros lie farther out. The unchanged vector part need not admit its Fourier expansion on this larger annulus and is not expanded here.

Set \(\delta f_m=f_m-f_m^{(k)}\), \(P_m(W)=\sum_jw_j^m\). The full physical \(SU(N)\) integrand ratio, including its scalar subtraction, has the exact convergent logarithm

\[
\boxed{
\mathcal R_N(W)
=\exp\left\{\sum_{m\ge1}\frac{\delta f_m}{m}
\bigl(P_m(W)P_{-m}(W)-1\bigr)\right\}.
}
\tag{17}
\]

The identity first holds on the original unit contour and extends throughout the pair annulus by the convergent difference series. It retains all source modes and the physical singlet removal once. No logarithm of the unchanged vector factor is required.

Define the finite positive constants

\[
C(a)=\sum_{m\ge1}
\frac{m(X^m+X^{2m})e^{am}}{(1-P^m)(1-Q^m)},
\qquad
C_{\ge2}(a)=C(a)-\frac{(X+X^2)e^a}{(1-P)(1-Q)}.
\tag{18}
\]

Using \(|P_mP_{-m}|\le N^2e^{am}\), (15) proves the complete estimate

\[
\boxed{
|\log\mathcal R_N(W)|
\le d_k\{N^2C(a)+C(0)\},
\qquad
|\mathcal R_N(W)|^{\pm1}
\le e^{d_k[N^2C(a)+C(0)]}.
}
\tag{19}
\]

Here \(\log\mathcal R_N\) means the particular analytic logarithm defined by (17). If the first mode is treated exactly, the sharper separated form is

\[
\boxed{
|\log\mathcal R_N(W)|
\le |\delta f_1|(N^2e^a+1)
+d_k\{N^2C_{\ge2}(a)+C_{\ge2}(0)\}.
}
\tag{20}
\]

Thus an actual reference contour total-variation upper exponent \(B\) extends, on the same contour, to upper exponent \(B+d_kC(a)\). A strict margin survives when this additional cost is smaller than that margin. To assert equality with the original period, the reference contour and its deformation must already be valid; a deformation staying in the pair annulus introduces no new chiral obstruction under this comparison. A lower bound or cancellation-sensitive value of the reference integral alone does not imply a relative comparison of the two signed periods.

## Outward constant and tail

The omitted tail after mode \(M\) has the explicit bound

\[
\boxed{
\begin{aligned}
\sum_{m>M}
\frac{m(X^m+X^{2m})e^{am}}{(1-P^m)(1-Q^m)}
&\le\frac{L_M(Xe^a)+L_M(X^2e^a)}
{(1-P^{M+1})(1-Q^{M+1})},\\
L_M(r)&=\frac{r^{M+1}[(M+1)-Mr]}{(1-r)^2}.
\end{aligned}}
\tag{21}
\]

The new certificate retains \(M=128\), evaluates the head with outward arithmetic, and adds the whole nonnegative tail (21). It gives the following rounded upper bounds:

| Pair logarithmic spread \(a\) | \(C(a)\) upper bound | \(C_{\ge2}(a)\) upper bound |
| --- | ---: | ---: |
| \(0\) | 13.615122 | 4.315336 |
| \(1/4\) | 20.439031 | 8.497869 |
| \(1/2\) | 34.144169 | 18.811414 |
| \(3/4\) | 76.621434 | 56.933787 |

The constants are uniform over the two retained physical phases and every chiral trace in (3). Together with (6)–(7), they provide an explicit local enlargement rule for any successful equal-phase contour certificate. The open example (8)–(10) explains why the rest of the exceptional four-phase set still requires its own treatment, retaining the exact deltoid domain or other complete correlated-source estimates.
