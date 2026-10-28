# Odd-return continuation at the unstable quarter root

Date: 2026-10-28. Ninth analytic batch. Status: the complete odd-marker Gaussian tilt is uniformly regular on an explicit rectangle containing the physical point, and the required canonical continuation estimate is quantified. The full physical signed amplitude and pressure on this family remain unevaluated.

The unit entry and current report were reread. This note uses the exact clock coefficient in [nonreal-clock-canonical.md](nonreal-clock-canonical.md), the central canonical estimate in [gaussian-fermion-bound.md](../work/gaussian-fermion-bound.md), and the completed Gaussian estimate in [nonreal-root-amplitude.md](../work/nonreal-root-amplitude.md). It does not read AGENTS2, delegate, edit the report, commit, rerun an unchanged certificate, or commission independent review.

There is no pole or Gaussian-integrability barrier to carrying the odd marker from zero to one on the specified unstable physical family. The missing estimate is on its complete canonical return. In particular, a bound of size

\[
 \exp\!\left(\frac{N}{5000\log(N+e)}\right)
 \tag{1}
\]

for the normalized return error on the rectangle below would already imply the full nonzero physical amplitude, with a decreasing error of the same form. For zero quadratic pressure alone, any subquadratic bound on that logarithmic return growth is sufficient; the finite quadratic debit is recorded in (32b). Neither bound is established here. The existing original-contour modulus estimate has quadratic growth and does not meet (1).

## Physical family and exact marker

Fix either \(t=1/4\) or \(t=2/9\), and retain

\[
 x=ir,\qquad u=v=it,\qquad
 p=t e^{-i\pi/4},\qquad q=rt e^{-i\pi/4},\qquad 0<r<1.
 \tag{2}
\]

Thus \(q=xuv/p\) exactly. Set

\[
 h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
 \qquad g_m=(1-x^m)h_m,\qquad f_m=x^m+g_m,
\]
\[
 G=\sum_{m\ge1}\frac{g_m}{m},\qquad
 D_N(x)=\prod_{j=2}^N(1-x^j).
 \tag{3}
\]

Only the odd pair-source occurrences are marked:

\[
 h_m^{(\lambda)}=
 \begin{cases}h_m,&m\text{ even},\\\lambda h_m,&m\text{ odd},\end{cases}
 \qquad f_m^{(\lambda)}=x^m+(1-x^m)h_m^{(\lambda)},
\]
\[
 I_N^{(\lambda)}
 =e^{-\sum_m f_m/m}
 \int_{U(N)}\exp\left[
 \sum_{m\ge1}\frac{f_m^{(\lambda)}}m|P_m(U)|^2
 \right]dU.
 \tag{4}
\]

The complete original singlet subtraction in (4) is unmarked. Consequently \(I_N^{(1)}\) is the full original index, and \(I_N^{(0)}\) is exactly the component evaluated in the previous clock note. The use of \(U(N)\) coordinates preserves this center-invariant \(SU(N)\) integral.

At each fixed rank and strict radius, (4) is entire in \(\lambda\). This follows directly from \(|P_m|\le N\) and the complete geometric envelope

\[
 |h_m|\le8t^m.
 \tag{5}
\]

No source series, Gaussian field, or canonical rank is truncated in (4).

## A regular continuation rectangle

For \(99/100\le r<1\), define

\[
 \mathcal R=\{\lambda:0\le\operatorname{Re}\lambda\le3/2,
                         \ |\operatorname{Im}\lambda|\le1/2\}.
 \tag{6}
\]

The entire tilted source satisfies

\[
 \boxed{
 \operatorname{Re}(1-h_m^{(\lambda)})\ge\frac1{10},\qquad
 \sum_m|h_m^{(\lambda)}|\le\frac{72}{25}
 \quad(\lambda\in\mathcal R).}
 \tag{7}
\]

Here is an elementary certificate for the only potentially large mode. At \(r=1\), write \(K_1=1-h_1\) and \(s=\sqrt2\). Then

\[
 K_1=\frac{(1-it)^2}{(1-t e^{-i\pi/4})^2},\qquad
 |K_1|=\frac{1+t^2}{1+t^2-st},
\]
\[
 \operatorname{Re}K_1
 =\frac{R(t)}{D(t)},\quad
 R(t)=1-st-(1+2s)t^2+(2+s)t^3,
 \quad D(t)=(1+t^2-st)^2.
 \tag{8}
\]

At the two stated values of \(t\), the numerator of \(\operatorname{Re}h_1\) is positive:

\[
 256[D(1/4)-R(1/4)]=73-44s>0,
\]
\[
 6561[D(2/9)-R(2/9)]=1492-1026s>0.
 \tag{9}
\]

Also

\[
 256[8R(1/4)-7D(1/4)]=216s-263>0,
\]
\[
 6561[8R(2/9)-7D(2/9)]=5148s-4063>0.
 \tag{10}
\]

The bounds \(7/5<s<17/12\) prove all signs in (9)–(10). Hence \(0<\operatorname{Re}h_1<1/8\) at \(r=1\). Moreover \(|K_1|<17/11\), so

\[
 |h_1|^2=1+|K_1|^2-2\operatorname{Re}K_1
 <\frac{793}{484}<\left(\frac{13}{10}\right)^2.
 \tag{11}
\]

The exact derivative along the physical radial family obeys

\[
 \left|\frac{\partial h_1}{\partial r}\right|
 \le\frac{t(1+t)^2}{(1-t)^3}\le\frac{25}{27}<1.
 \tag{12}
\]

Thus throughout the stated radial range,

\[
 -\frac1{100}<\operatorname{Re}h_1<\frac7{50},\qquad
 |h_1|<\frac43,
\]
\[
 |\operatorname{Re}g_1|,\ |\operatorname{Im}g_1|<\frac32.
 \tag{13}
\]

For \(\lambda=a+ib\in\mathcal R\), (13) gives

\[
 \operatorname{Re}(\lambda h_1)
 \le\frac32\frac7{50}+\frac12\frac43
 =\frac{263}{300}<\frac9{10}.
 \tag{14}
\]

For odd \(m\ge3\), use \(|\lambda|\le\sqrt{5/2}<8/5\) and \(|h_m|\le1/8\), giving \(|\lambda h_m|<1/5\). For every even mode, \(|h_m|\le1/2\). This proves the first part of (7), with stronger margins away from the first mode. Finally,

\[
 \sum_{m\text{ odd}}|h_m|
 \le\frac43+\frac{8t^3}{1-t^2}\le\frac{22}{15},\qquad
 \sum_{m\text{ even}}|h_m|
 \le\frac{8t^2}{1-t^2}\le\frac8{15},
\]
\[
 \sum_m|h_m^{(\lambda)}|
 \le\frac85\frac{22}{15}+\frac8{15}=\frac{72}{25}.
 \tag{15}
\]

All inequalities are strict before their conservative final constants. They therefore hold on an open neighborhood of the closed rectangle. The expected stable product

\[
 Z_\lambda=\prod_{m\ge1}(1-h_m^{(\lambda)})^{-1}
 \tag{16}
\]

is holomorphic, uniformly bounded, and uniformly bounded away from zero there. For example,

\[
 e^{-72/25}\le|Z_\lambda|\le e^{144/5}.
 \tag{17}
\]

In particular, the continuation from \(\lambda=0\) to one encounters no stable-product pole. This fact alone is not a canonical bound.

## Complete tilted return

Let \(Z_m\) be independent standard complex Gaussians. With the same square root in the two Fourier coefficients, put

\[
 V_\lambda(z)=\sum_{m\ge1}
 \sqrt{\frac{(1-x^m)h_m^{(\lambda)}}m}
 (Z_mz^m+\overline{Z_m}z^{-m}).
 \tag{18}
\]

The normalized canonical coefficient is

\[
 F_{N,\lambda}(Z)
 =\frac{[s^N]\det(1+sD_xT(e^{V_\lambda}))}{a_N(x)},
 \qquad a_N(x)=\frac{x^{N(N-1)/2}}{(x;x)_N}.
 \tag{19}
\]

After its Gaussian average, (19) is single-valued and analytic in \(\lambda\), including at zero. The branch chosen for each square root does not change that average. Define

\[
 \mathscr K_{N,\lambda}(Z)
 =e^{-\sum_mh_m^{(\lambda)}|Z_m|^2}F_{N,\lambda}(Z),
\]
\[
 d\nu_{\lambda,N}(Z)
 =Z_\lambda^{-1}e^{\sum_mh_m^{(\lambda)}|Z_m|^2}d\gamma(Z).
 \tag{20}
\]

The tilt is a complete complex Gaussian measure of total mass one. Equations (7) and (15) give the uniform total-variation bound

\[
 \|\nu_{\lambda,N}\|_{\mathrm{TV}}
 \le e^{792/25}.
 \tag{21}
\]

Indeed, each real precision is at least \(1/10\), and
\(-\log(1-a)\le10a\) for \(0\le a\le9/10\); the negative values of \(a=\operatorname{Re}h_m^{(\lambda)}\) can be discarded in this upper bound. The lower bound in (17) supplies the normalization cost.

The full marked index therefore has the exact form

\[
 \boxed{
 H_N(\lambda):=
 \frac{e^GD_N(x)I_N^{(\lambda)}}{Z_\lambda}
 =\int\mathscr K_{N,\lambda}(Z)\,d\nu_{\lambda,N}(Z).}
 \tag{22}
\]

Canonical extraction is performed before the integral in (22). It is integrable at every fixed rank, since its absolute integrand is precisely a bounded constant times the original, already integrable fixed-rank Gaussian canonical response. Equation (21) does not bound \(\mathscr K_{N,\lambda}\).

The return in (22) is the same one as in the clock block, not an independent Gaussian bath. With \(w=z^2\), \(y=x^2\), and \(V_\lambda=V_{\mathrm e}+V_{\mathrm o,\lambda}\), the exact symbol is

\[
 \begin{pmatrix}E_\lambda&wO_\lambda\\O_\lambda&E_\lambda\end{pmatrix},
 \qquad E_\lambda=e^{V_{\mathrm e}}\cosh V_{\mathrm o,\lambda},
 \qquad zO_\lambda=e^{V_{\mathrm e}}\sinh V_{\mathrm o,\lambda}.
 \tag{23}
\]

If \(A_s=1+sD_yT(E_\lambda)\), \(B_s=1+sxD_yT(E_\lambda)\), then the complete determinant is

\[
 \det A_s\det B_s\,
 \det\!\left(1-s^2xB_s^{-1}D_yT(O_\lambda)
                      A_s^{-1}D_yT(wO_\lambda)\right).
 \tag{24}
\]

The product is continued as a single entire determinant when individual inverses have poles. Its Hardy identity remains

\[
 T(wO_\lambda)=ST(O_\lambda)+|0\rangle\langle b_{O_\lambda}|.
 \tag{25}
\]

Both the diagonal \(\cosh\) terms and the return determinant, including (25), occur inside the one coefficient in (19). Setting only the last determinant to one would not implement \(\lambda=0\).

## Evaluated left edge

Now choose the legal radius

\[
 \delta_N=\frac1{\log(N+e)},\qquad r_N=e^{-\delta_N}.
 \tag{26}
\]

For \(\lambda=ib\), \(|b|\le1/2\), the first marked Gaussian activity has the strict bound

\[
 \kappa(\lambda g_1)
 :=\frac{|\lambda g_1|+\operatorname{Re}(\lambda g_1)}2
 \le\frac{3(1+\sqrt2)}8<\frac{29}{32}.
 \tag{27}
\]

Here (13) gives \(|g_1|<3\sqrt2/2\), and the last inequality follows from \(\sqrt2<17/12\). Thus this whole left edge has a Gaussian margin greater than \(3/32\). Odd modes \(m\ge3\) have
\(\kappa(\lambda g_m)\le|h_m|\le1/8\); every even mode is unchanged. The complete higher-mode estimate used in the full Gaussian theorem is therefore still valid, including the resonant modes. Also \(|h_m^{(\lambda)}|\le|h_m|\) on this edge.

The weighted central theorem and its completed Gaussian complement consequently apply to this marked family with their original common cutoff. They prove, uniformly for \(\lambda\in i[-1/2,1/2]\),

\[
 \boxed{|H_N(\lambda)-1|\le e^{-N\delta_N/100}}
 \tag{28}
\]

for all sufficiently large ranks. This is a convenient conservative version of the existing estimates, not a new saddle assertion. To see the rate, their central trace bound at \(W\le\delta_N^2N/64\) has exponent at most
\(-277N\delta_N/640+2\log N+O(1)\) when \(\delta_N\le1/10\). Canonical extraction costs \(O(1/\delta_N)\), so its error is smaller than \(e^{-N\delta_N/4}\) eventually. The full complementary Gaussian bound has negative term of order \(N^2\delta_N^4\), which dominates \(N\delta_N\) on (26). The uniform nonzero factor (17) then permits the conservative normalized bound (28). All Gaussian fields, including the macroscopic and rarer field, enter this edge estimate.

## Exact continuation threshold

Let

\[
 R_N(\lambda)=H_N(\lambda)-1,\qquad
 b_N=\log\max\{1,\sup_{\lambda\in\mathcal R}|R_N(\lambda)|\},
 \qquad a_N=\frac{N\delta_N}{100}.
 \tag{29}
\]

The function \(R_N\) is analytic on a neighborhood of \(\mathcal R\). The harmonic measure of its left edge at \(\lambda=1\) is at least

\[
 \omega_0=\frac{\sinh(\pi/2)}{\sinh(3\pi/2)}
 =\frac1{1+2\cosh\pi}>\frac1{25}.
 \tag{30}
\]

For the lower bound use the explicit barrier

\[
 v(a+ib)=\frac{\sinh(\pi(3/2-a))\cos(\pi b)}
                      {\sinh(3\pi/2)}.
 \tag{31}
\]

It is zero on the other three edges and lies between zero and one on the left edge. Applying the two-constants principle to \(\log|R_N|\), with (28) on that edge, gives

\[
 \boxed{
 \log|H_N(1)-1|
 \le(1-\omega_0)b_N-\omega_0\frac{N\delta_N}{100}.}
 \tag{32}
\]

Zeros cause no difficulty for this subharmonic inequality. The pressure consequence requires substantially less than convergence to one. The exact normalization is \(I_N=e^{-G}Z_1D_N(x)^{-1}H_N(1)\), and its prefactor has logarithmic size \(O_t(1/\delta_N)\). Since \(1+|H_N(1)|\le2+|H_N(1)-1|\), equation (32) gives

\[
\log(1+|I_N|)
\le\left[(1-\omega_0)b_N-\omega_0N\delta_N/100\right]_+
+O_t(1/\delta_N+1).
\tag{32a}
\]

Thus, for any finite \(B=\limsup_N b_N/N^2\),

\[
\boxed{
\limsup_N\frac1{N^2}\log(1+|I_N|)
\le(1-\omega_0)B.}
\tag{32b}
\]

In particular \(b_N=o(N^2)\) would already prove zero added-one quadratic pressure. It need not prove convergence to the stable amplitude or eventual nonvanishing. More generally, a pressure cap \(P>0\) only requires \(B<P/(1-\omega_0)\). No subquadratic bound or finite value of \(B\) meeting a desired cap is asserted here.

For the stronger amplitude conclusion, either of the following genuinely additional canonical estimates would close this slice:

* \(b_N=o(N/\log(N+e))\);
* the explicit eventual bound \(b_N\le N/[5000\log(N+e)]\).

Under the second bound, (30)–(32) imply

\[
 |H_N(1)-1|\le e^{-N/[5000\log(N+e)]}.
 \tag{33}
\]

Thus the original full physical amplitude would be

\[
 D_N(x)I_N
 =e^{-G}\prod_{m\ge1}(1-h_m)^{-1}
 \left[1+O\!\left(e^{-N/[5000\log(N+e)]}\right)\right].
 \tag{34}
\]

Its raw quadratic pressure would be zero. A polynomial bound on the complete tilted canonical return (22), or even \(\exp[O((\log N)^A)]\) for any fixed \(A\), would be more than sufficient for this argument. The requirement is on the averaged single canonical coefficient throughout (6); a bound on a rotated grand determinant or on the unweighted relative clock determinant is not enough.

## What remains unknown

No estimate sufficient for the pressure criterion (32b) or the stronger amplitude criterion (33) has been proved. The complete tilt (20) has no singularity on the proposed continuation rectangle, but its canonical return can still carry a quadratic exponential rate. The exact even-source amplitude at \(\lambda=0\), the stable left edge, and analyticity at each finite rank do not bound that rate.

A constant rotation of the first Gaussian radial contour does not supply the missing estimate. If its radial variable is rotated by \(e^{i\phi}\), the usual absolute quadratic comparison would require

\[
 \kappa(g_1e^{i\phi})<\cos\phi,\qquad\cos\phi>0.
 \tag{35}
\]

Writing \(g_1=A+iB\), this demands

\[
 |g_1|<(2-A)\cos\phi+B\sin\phi
 \le\sqrt{(2-A)^2+B^2}.
 \tag{36}
\]

It is impossible when \(A\ge1\). The stated physical family has \(\operatorname{Re}g_1>1\) near its boundary at both transverse radii, as recorded in the complete eighth-batch calculation. A useful new contour must therefore retain cancellation of the actual canonical return, including the diagonal symbol and the Hardy correction in (23)–(25).

The relevant qualitative phenomenon is studied for simpler complex matrix models in [Copetti–Grassi–Komargodski–Tizzano, *Delayed Deconfinement and the Hawking–Page Transition*](https://arxiv.org/abs/2008.04950). That source is motivation for a signed contour analysis; it is not a uniform theorem for the present complete scalar-resonant bath.

The strongest conclusion of this note is the explicit regular marker domain and the continuation threshold (32), with its weaker pressure debit (32b). They separate the canonical input needed for a pressure bound from the stronger input needed for a full physical amplitude on this phase slice. Neither a new bound on that growth, the amplitude, a complete pressure cap, nor a four-charge coefficient conclusion is claimed here.
