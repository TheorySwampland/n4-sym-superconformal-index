# Quadratic Wick contraction on a retained physical profile

Date: 2026-10-28. Status: a quantitative obstruction to uniformly replacing the Wick product by a subquadratic contraction section. This is not a signed Haar-integral lower bound.

There are explicit smooth gauge profiles in the retained first-trace sector for which the complete physical Wick cross factor changes the modulus by

\[
 \exp\{qN^2+o(N^2)\},\qquad
 q>\frac{603}{49000}>\frac3{250}.
 \tag{1}
\]

The same gap survives the actual global bath-degree section \(B\le4N^2\). Retaining at most \(N^2/400\) ordinary cross contractions instead produces an exponentially smaller value: its ratio to the correct retained bath has upper rate below \(-1/500\). Thus a fixed, logarithmic, or general \(o(N^2)\) contraction order cannot be justified by a uniform integrand approximation on the retained class.

The joined profile has complete real original energy greater than \(1.26356724\), above \(P_*=3\pi/(2\sqrt{15})<1.217\). Its conditional real Laplace trial is supported at \(1.6328<y<1.7328\), inside the physical field annulus. The example therefore does not rely on a remote field regime or a profile already excluded by the first-trace estimate.

## Input

The root guide, unit entry, input, current report, and [the Wick-bath reduction](../work/integrable-signed-trace.md) were read. The Markdown style skill is applied. All definitions and the physical regulator are those of that note:

\[
 \zeta=e^{2\pi i/5},\quad
 \beta=\frac\pi{\sqrt{15}},\quad
 p=e^{-\beta-i\pi/5},\quad
 t_N=\zeta e^{-\beta/N^2},\quad
 v_N=p\zeta^2e^{\beta/(2N^2)},
\]
\[
 g_m=(1-t_N^m)
 \left[1-\frac{(1-v_N^m)^2}{(1-p^m)^2}\right],
 \qquad c_m=\frac{g_m}{m}.
 \tag{2}
\]

All ranks in a single Wick product use the same parameters (2). In particular the two rank blocks below do not substitute \(t_j\) or \(t_k\) for \(t_N\).

The adopted mode inequalities are recorded in [unstable-mode-trace.md](../work/unstable-mode-trace.md) and [unstable-fock.md](../work/unstable-fock.md). With \(a_m=\operatorname{Re}(f_m(0)-1)\), \(d_m=1-\cos(2\pi m/5)\), they give

\[
 a_1>\frac{547}{200},\qquad
 -\frac{2461}{1000}<a_2<-\frac{123}{50},\qquad
 a_3\le-\frac{1497}{1000}.
 \tag{3}
\]

The complete stable-remainder bound, pinned in the input, supplies

\[
 \Lambda_m|g_m(\delta)|\le\frac{89}{100}e^{-m\delta}d_m,
 \quad \Lambda_m=e^{2(m-1)/5},
 \quad m\ge2,\ 5\nmid m.
 \tag{4}
\]

No imported certificate is rerun. All new numerical thresholds below are consequences of exact rational arithmetic and these existing inequalities.

## Gauge profile

Let

\[
 d\rho_0(\theta)=\frac{|1+e^{i\theta}|^8}{140\pi}\,d\theta.
 \tag{5}
\]

Its only nonzero positive Fourier moments are

\[
 r_1=\frac45,\qquad r_2=\frac25,\qquad
 r_3=\frac4{35},\qquad r_4=\frac1{70}.
 \tag{6}
\]

This follows by dividing the binomial coefficients \(\binom8{4+m}\) by \(\binom84=70\). Let \(\rho_+\) and \(\rho_-\) be its rotations by \(\pm\pi/6\). Each has first-moment modulus \(4/5\), within \((2/3,49/50)\).

For equal asymptotic block fractions, the joined probability measure
\(\bar\rho=(\rho_++\rho_-)/2\) has

\[
 \bar\rho_1=\frac{2\sqrt3}{5},\qquad
 \bar\rho_2=\frac15,\qquad
 \bar\rho_3=0,\qquad
 \bar\rho_4=-\frac1{140},\qquad
 \bar\rho_m=0\quad(m\ge5).
 \tag{7}
\]

Its first moment also belongs strictly to the retained interval: \(12/25>4/9\) and \(12/25<(49/50)^2\).

Take \(j_N=\lfloor N/2\rfloor\) and \(k_N=N-j_N\). Quantile sampling of \(\rho_+\) and \(\rho_-\) gives diagonal unitary matrices \(U_N\in U(j_N)\), \(V_N\in U(k_N)\) whose empirical measures converge to these profiles through all integers. Arbitrarily small distinct perturbations can avoid coincidences without changing any limit. If determinant one is desired, common rotations of size \(O(1/j_N)\), \(O(1/k_N)\) impose it and still preserve all limiting moments.

The complete regular coefficient sequence is uniformly summable with the weight \(\Lambda_m\) near the physical center. For example, its elementary geometric bound has ratio \(e^{2/5}|p|<1\). Thus weak convergence of these empirical measures, a finite-mode split, and that uniform summable tail justify every full-source limit below. No higher finite-rank moment is set to zero by hand.

## Complete cross factor

At these exact finite-rank configurations, define the marker-dependent separate, cross, and joined bath exponents

\[
 S_N(z)=\sum_{m\ge2}c_m z^{m-1}
 \bigl(|P_m(U_N)|^2+|P_m(V_N)|^2\bigr),
\]
\[
 X_N(z)=\sum_{m\ge2}c_m z^{m-1}
 \bigl(P_m(U_N)P_{-m}(V_N)
      +P_{-m}(U_N)P_m(V_N)\bigr),
\]
\[
 J_N(z)=S_N(z)+X_N(z)
       =\sum_{m\ge2}c_m z^{m-1}|P_m(U_N)+P_m(V_N)|^2.
 \tag{8}
\]

The cross factor \(e^{X_N(1)}\) is precisely the factor in the actual Wick product, with the complete physical bath. Let \(c_m^0\) denote its limiting physical coefficient. Equations (6)–(8) give the exact limiting complex cross action

\[
 \lim_N\frac{X_N(1)}{N^2}
 =A=-\frac{c_2^0}{25}
     -\frac{8c_3^0}{1225}
     -\frac{c_4^0}{19600}.
 \tag{9}
\]

Every omitted mode in this formula has a zero limiting profile moment. The regulator and the complete source remain in (8) before the limit.

Since \(d_2=d_3<181/100\), (3) implies

\[
 \operatorname{Re}c_2^0
 =\frac{a_2+d_2}{2}<-\frac{13}{40},
 \qquad
 \operatorname{Re}c_3^0
 =\frac{a_3+d_3}{3}<\frac{21}{200}.
 \tag{10}
\]

The complete bound (4), using \(d_1=d_4<7/10\), also gives

\[
 \Lambda_2|c_2^0|<\frac{81}{100},\qquad
 \Lambda_3|c_3^0|<\frac{27}{50},\qquad
 \Lambda_4|c_4^0|<\frac4{25}.
 \tag{11}
\]

In particular \(|c_4^0|<4/25\). Substituting these actual physical bounds in (9) proves

\[
 \boxed{
 q:=\operatorname{Re}A>
 \frac{13}{1000}-\frac8{1225}\frac{21}{200}
                  -\frac1{19600}\frac4{25}
 =\frac{603}{49000}>\frac3{250}.}
 \tag{12}
\]

The absolute cross bound is also explicit:

\[
 |A|<\frac1{25}\frac{81}{100}
       +\frac8{1225}\frac{27}{50}
       +\frac1{19600}\frac4{25}
 =\frac{2201}{61250}<\frac9{250}.
 \tag{13}
\]

Thus dropping the cross factor changes these actual complex integrand values by a nonzero quadratic exponential rate, not only by a finite-rank Toda residual.

## Retained bath section

For a marker series \(F\), write
\(\mathcal T_KF=\sum_{b=0}^K[z^b]F(z)\), evaluated at marker one. Put \(K_N=4N^2\) and define

\[
 C_N=\mathcal T_{K_N}e^{J_N},\qquad
 O_N=\mathcal T_{K_N}e^{S_N}.
 \tag{14}
\]

These are the correctly coupled and ordinary-product bath factors after the same total weighted bath cutoff. The scalar measures, first linear fields, and full special-unitary factors can be included as common multiplicative factors; none is changed here.

On \(|z|=e^{2/5}\), let \(\|\cdot\|_\Lambda\) denote the sum of the absolute marked coefficients. From (6), (7), and (11), the limiting bounds are

\[
 \limsup_N\frac{\|S_N\|_\Lambda}{N^2}
 <\frac12\left[
 \frac{81}{100}\frac4{25}
 +\frac{27}{50}\frac{16}{1225}
 +\frac4{25}\frac1{4900}\right]
 =\frac{299}{4375}<\frac7{100},
 \tag{15}
\]
\[
 \limsup_N\frac{\|J_N\|_\Lambda}{N^2}
 <\frac1{25}\frac{81}{100}
       +\frac1{19600}\frac4{25}
 =\frac{397}{12250}<\frac1{30},
 \tag{16}
\]
\[
 \limsup_N\frac{\|X_N\|_\Lambda}{N^2}
 <\frac{2201}{61250}<\frac9{250}.
 \tag{17}
\]

The finite-rank sums include all modes; their limits use the full summable-tail argument after (7).

For any one of these marked exponents \(Y_N\), the complete tail obeys

\[
 \left|\mathcal T_{K_N}e^{Y_N}-e^{Y_N(1)}\right|
 \le e^{-(2/5)(K_N+1)}e^{\|Y_N\|_\Lambda}.
 \tag{18}
\]

Since \(|e^{Y_N(1)}|\ge e^{-\|Y_N\|_\Lambda}\), equations (15)–(18) imply, with a common conservative constant,

\[
 C_N=e^{J_N(1)}\left[1+O\!\left(e^{-(7/5+o(1))N^2}\right)\right],
\]
\[
 O_N=e^{S_N(1)}\left[1+O\!\left(e^{-(7/5+o(1))N^2}\right)\right].
 \tag{19}
\]

In particular these finite retained factors are nonzero for all sufficiently large ranks, and

\[
 \boxed{\lim_N\frac1{N^2}\log\left|\frac{C_N}{O_N}\right|=q>\frac3{250}.}
 \tag{20}
\]

This is a relative asymptotic for explicit bath factors on a retained profile. It does not evaluate their subsequent signed gauge integral.

## Required contraction order

Let

\[
 T_L(w)=\sum_{r=0}^L\frac{w^r}{r!},\qquad
 C_{N,L}=\mathcal T_{K_N}\left(e^{S_N(z)}T_L(X_N(z))\right).
 \tag{21}
\]

This is the actual pointwise approximation obtained by retaining at most \(L\) cross contractions, followed by the same total bath cutoff. It includes the ordinary product at \(L=0\).

For \(0\le L_N\le N^2/400\), (13) gives \(|X_N(1)|<N^2/25\) eventually. The elementary factorial bound and monotonicity of \(u\log(ea/u)\) for \(u<a\) give

\[
 \limsup_N\frac1{N^2}\log|T_{L_N}(X_N(1))|
 \le\frac1{400}\log(16e)<\frac1{100}.
 \tag{22}
\]

For general \(L_N=o(N^2)\), the same estimate gives upper rate zero. There is no positivity assumption in this upper bound for the complex Taylor section.

The marker tail of the approximate product is also complete:

\[
 \left|C_{N,L}-e^{S_N(1)}T_L(X_N(1))\right|
 \le e^{-(2/5)(K_N+1)}
       e^{\|S_N\|_\Lambda+\|X_N\|_\Lambda}.
 \tag{23}
\]

By (15)–(17), this error is exponentially negligible relative to \(e^{J_N(1)}\), with relative rate less than \(-7/5\). Combining (12), (19), and (22)–(23) proves

\[
 \boxed{
 \limsup_N\frac1{N^2}\log\left|\frac{C_{N,L_N}}{C_N}\right|
 \le\frac1{100}-q<-\frac1{500},
 \qquad L_N\le\frac{N^2}{400}.}
 \tag{24}
\]

For \(L_N=o(N^2)\), the right side improves to \(-q\). Consequently the relative error \(|C_N-C_{N,L_N}|/|C_N|\) tends to one. In particular, the established \(B\le4N^2\) deletion does not authorize replacement of the Wick product by a fixed or subquadratic number of cross derivatives.

## Physical field and real energy

The original joined real moment energy includes every source mode and has the exact finite expression

\[
 E(\bar\rho)=\frac{12}{25}a_1+\frac1{50}a_2+
                              \frac1{78400}a_4.
 \tag{25}
\]

There is no omitted Fourier tail because (7) has degree four. Equation (4), \(d_1<7/10\), and \(e^{-6/5}<1/3\) give

\[
 a_4\ge-d_1-|g_4|>
 -\frac7{10}\left(1+\frac{89}{300}\right)>-1.
\]

Together with (3), this proves

\[
 \boxed{
 E(\bar\rho)>
 \frac{12}{25}\frac{547}{200}
 -\frac1{50}\frac{2461}{1000}
 -\frac1{78400}
 =\frac{12382959}{9800000}>1.2635>P_*.}
 \tag{26}
\]

It is also directly inside the physical conditional field range. Choose the square root of \(g_1(0)\) with positive real part and write \(\chi=\operatorname{Re}\sqrt{g_1(0)}\). The complete conditional real Laplace trial at this joined density is

\[
 F(y)=-y+2\chi\bar\rho_1\sqrt y+R(\bar\rho),
 \qquad
 E(\bar\rho)=\operatorname{Re}g_1(0)\bar\rho_1^2+R(\bar\rho).
 \tag{27}
\]

Here \(R\) is the full scalar/Haar plus higher-bath real energy. The maximum of (27) is at \(y_*=\chi^2\bar\rho_1^2\). The imported \(\chi<19/10\), together with
\(\chi^2\ge\operatorname{Re}g_1=a_1+d_1>2041/600\), gives

\[
 \boxed{\frac{2041}{1250}<y_*<\frac{1083}{625};}
 \tag{28}
\]

this lies strictly inside \([1/4,16]\). Moreover

\[
 F(y_*)=E(\bar\rho)
  +(\chi^2-\operatorname{Re}g_1(0))\bar\rho_1^2
 \ge E(\bar\rho)>P_*.
 \tag{29}
\]

These are values of the complete real estimator. They are not lower bounds on the signed conditional function or on its Laplace integral. The first-field factor is common to both sides of every bath comparison (19)–(24), so their ratios are independent of \(A,B\) and hold uniformly on the entire physical field annulus, including (28).

## Uniformity and limit

All profile inequalities are strict. The moment functionals defined by the uniformly summable regular source are continuous on the compact space of probability measures. Hence the cross-factor nonclosure and first-trace inequalities persist on fixed weak-open neighborhoods of \((\rho_+,\rho_-)\), rather than only at isolated empirical configurations. The full scalar/Haar energy is not weakly continuous on all probability measures. Its above-comparison condition is asserted to persist only within the positive finite-degree Fourier-profile family, where the relevant energy sum remains finite, or in a smooth-density topology controlling its Fourier tail. A sufficiently small mixture of each profile with the uniform density makes the density strictly positive while retaining the conservative strict gaps.

The fixed physical phase box can be retained as well. The proved bound in [integrable-signed-trace.md](../work/integrable-signed-trace.md) is
\(\sum_{m\ge2}\Lambda_m|\Delta c_m|<129\cdot10^{-8}\).
It changes the normalized cross action by at most \(129\cdot10^{-8}/2\), smaller than the strict gap between \(603/49000\) and \(3/250\). The norm margins in (15)–(17) also exceed this perturbation. Thus the conservative error constants and strict rate bounds in (19), (20), and (24) remain valid on that box for sufficiently large ranks, with the limiting action \(q\) replaced by its phase-dependent value where appropriate.

This is a precise limitation of a proposed leading closure: a uniform approximation of the full Wick integrand by ordinary products or subquadratic cross derivatives fails by an evaluated quadratic exponential factor inside the retained profile and field domain. A signed gauge integral could still cancel this entire profile neighborhood, or an integrated identity could sum its contributions by another mechanism. No such cancellation is evaluated here, and (26)–(29) must not be read as signed lower amplitudes.
