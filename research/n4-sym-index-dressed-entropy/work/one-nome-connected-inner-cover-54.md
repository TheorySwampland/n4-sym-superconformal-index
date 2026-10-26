# A connected complete inner-center cover

Date: 2026-10-27. At the unchanged physical source \(\theta=13/10\), the actual constant-phase part of the complete \(\psi_{47}\) center cycle now has the connected bounds

\[
\boxed{
 I-\mathsf H(re^{i\phi})\ge\frac13I,\qquad
 \operatorname{Re}S(re^{i\phi})
 +\tau(re^{i\phi})^*(I-\mathsf H(re^{i\phi}))^{-1}
       \tau(re^{i\phi})
 \le-2r^2,
 \quad
 \frac1{20}\le r\le\frac9{25},
 \quad\phi=\arctan(2/3).
}
\tag{1}
\]

Every physical source factor, every centered moment, both complex moment components, and the complete infinite-dimensional inverse are included. The computation does not use a covariance multiplier. Its outward lower gap is \(0.362\), and its outward lower quadratic rate coefficient is \(2.1053668147\); the rational bounds in (1) leave a margin.

Combining (1) with the existing origin estimate gives the actual centered-shape inequality

\[
\boxed{
 \int|\Phi_G(re^{i\phi},re^{i\phi};w)|\,d\sigma_N(w)
 \le C N^4e^{-2N^2r^2},
 \qquad 0\le r\le9/25,\quad N\ge3.
}
\tag{2}
\]

Here \(\sigma_N\) is the original centered coarea measure, not a substitute Gaussian measure. In the fixed stable normalization of the signed origin theorem, the contribution through radius \(9/25\) is consequently

\[
\boxed{R_N^{\le9/25}=1+O(N^{-1}).}
\tag{3}
\]

The complete center region outside \(9/25\) is retained. This note does not estimate that region or infer a full-integral limit. The new certificate and its numerical error model await separate review.

## Artifact and connected geometry

The [certificate driver](one-nome-connected-inner-certificate-54.py) and [successful output](one-nome-connected-inner-certificate-54.json) evaluate 155 new interval witnesses on one numerical thread. They use 512-bit Arb arithmetic, 64 retained moment rows, 16 positive vector columns, 220 \(p\)-vector factors, and 60 remaining source coefficients. These are computational cutoffs; the final inequalities include their complete remainders.

The driver covers \([0.05,0.358]\) by 154 consecutive cells of width \(0.002\), then \([0.358,0.359]\) by one cell of width \(0.001\). The already-computed new-batch [endpoint witness](one-nome-inner-point-assessment-54.json), centered at \(0.36\) with half-width \(0.001\), supplies \([0.359,0.36]\). Thus the 156 closed cells meet exactly, with no unproved radial gap. Every cell is an interval theorem, not a sampled sign.

The computation took about 106 seconds on one thread; its new point input totaled about 99.5 seconds. No particle-rank calculation, covariance optimization, large full-vector matrix, or old certificate rerun was used. NumPy only proposes finite gap values. Every accepted gap is subsequently proved by an outward Arb LDL factorization. The finite inverses and all scalar operations entering the bound are evaluated in Arb.

The first connected attempt stopped when this local python-flint build returned NaN for the generic square of a zero-centered nonzero-radius Arb ball in LDL elimination. Direct interval multiplication replaced that generic power operation. The failed attempt asserted no interval. The successful output contains only cells whose full outward factorization and negative-rate tests passed.

## Positive vector reduction

Write the complete normalized quadratic operator before centering as

\[
 K(c)=V_p(c)+K_{\rm rem}(c),\qquad
 V_p(c)=-\sum_{n\ge1}D_{p^n}(c),
\]
\[
 K_{\rm rem}(c)=\sum_{m\ge1}\frac{g_m}{m}v_m(c)v_m(c)^T,
 \qquad
 g_m=\frac{3(\xi^m-\xi^{2m})}{(1-p^m)(1-q^m)}
             -\frac{q^m}{1-q^m}.
\tag{4}
\]

Here \(p=e^{-13/170-5\pi i/102}\), \(q=p^{50}\), \(\xi=ie^{-13/10}\), and \(v_m\) is the full Dirichlet coefficient vector of
\(M_c(u)^m=((u+c)/(1+cu))^m\).
Mode one is included in (4) and in the positive operator construction; the physical centered compression is taken afterward.

The exact contraction identity from [the vector-column theorem](one-nome-vector-nystrom-column-tail-48.md) gives

\[
 B(c)=\frac12I-\operatorname{Re}V_p(c)
 =\frac12(I-D_p^*)^{-1}(I-D_p^*D_p)(I-D_p)^{-1}\ge0.
\tag{5}
\]

Let \(P_M\) embed the first \(M=16\) full modes, \(F=BP_M\), and \(L=P_M^*BP_M\). Positivity implies

\[
 B\ge FL^{-1}F^*.
\tag{6}
\]

At each reference point, compute the first \(J=64\) rows of the first \(M\) columns from \(1\le n\le220\), denoting the exact finite Arb matrix by \(F_0\), and let \(L_0\) be its first \(M\) rows. The complete omitted \(p\)-factor operator has norm below \(7.524\times10^{-7}\). Consequently

\[
 D=L_0+10^{-5}I\ge L.
\tag{7}
\]

A positive rational lower bound for \(D\) is proved by Arb LDL, so its inverse is enclosed. With \(\|F-F_0\|\le\varepsilon_F\), the finite Nyström matrix \(N_0=F_0D^{-1}F_0^*\) gives

\[
\boxed{
 B(c_0)\ge N_0-\varepsilon_B I,\qquad
 \varepsilon_B=
 \|D^{-1}\|\left(2\|F_0\|\varepsilon_F+\varepsilon_F^2\right).
}
\tag{8}
\]

The code uses the valid Frobenius upper bound for \(\|F_0\|\). It never replaces the full positive operator by a principal block without its omitted rows.

## Complete vector column and source tail

For a physical vector factor \(A=p^n\),

\[
 T_A(u)=-d_A+\frac{t_Au}{1+d_Au},\qquad
 d_A=\frac{c(1-A)}{1-Ac^2},\qquad
 t_A=\frac{A(1-c^2)^2}{(1-Ac^2)^2}.
\tag{9}
\]

For any checked \(1<R<|d_A|^{-1}\), its image disk has center and radius

\[
 z_R=-d_A-\frac{R^2t_A\overline d_A}{1-R^2|d_A|^2},
 \qquad s_R=\frac{R|t_A|}{1-R^2|d_A|^2},
 \qquad q_R=|z_R|+s_R.
\]

The Dirichlet area formula gives the sufficient full-column tail

\[
\boxed{
 \|(I-P_J)D_AP_M\|
 \le R^{-J-1}s_R
       \left(\sum_{\ell=1}^M\ell q_R^{2\ell-2}\right)^{1/2}.
}
\tag{10}
\]

Indeed the normalized \(\ell\)-th column has weighted squared norm at most
\(\ell s_R^2q_R^{2\ell-2}\).
The driver chooses the smallest outward bound from five rational radii and checks each used denominator. Summing (10) over all 220 retained factors, then adding the complete omitted-factor operator, proves \(\varepsilon_F\). The entire vector row tail is below \(2.770\times10^{-8}\) at every reference point.

For the remaining source, let \(\nu_m(R)\) be the Dirichlet norm of \(M_c(u)^m\) on \(|u|<R\). If that image disk has center modulus \(y_R\) and radius \(a_R\), then

\[
 \nu_m(R)^2=m^2\sum_{j=0}^{m-1}
 \binom{m-1}{j}^2
 \frac{y_R^{2(m-1-j)}a_R^{2j+2}}{j+1}.
\tag{11}
\]

With coefficient-contour radius \(R_u=6/5\),

\[
 \|K_{\rm rem}-P_JK_{\rm rem}P_J\|
 \le2R_u^{-J-1}
       \sum_{m\ge1}\frac{|g_m|}{m}\nu_m(1)\nu_m(R_u).
\tag{12}
\]

The first 60 terms use (11), and the entire complement uses
\(\nu_m(R)\le ma_R(a_R+y_R)^{m-1}\) and the complete geometric tails of \(g_m\). The convergence ratio
\(|\xi|(a_1+y_1)(a_{R_u}+y_{R_u})<1\)
is checked at every point. The omitted physical source \(m>60\) is also bounded as a full operator, independently of the moment compression.

The linear source uses the exact finite logarithmic vector contribution, the full first 60 remaining source terms, and the complete moment and source tails. The scalar uses
\[
 S(c)=\log(1-c^2)+\sum_{m\ge1}\frac{f_mc^{2m}}m.
\]
The retained coefficients are evaluated in Arb; the physical factor sum proves \(|f_m|<30\), which bounds the complete scalar complement. No omitted physical source is assigned the value zero.

## Interval transport and the inverse

For each reference point \(c_0=r_0e^{i\phi}\), choose a complex control disk of radius \(R_c\) and check

\[
 \frac{2(\operatorname{Im}c_0+R_c)}
 {1-(|c_0|+R_c)^2}
 <Y_*=\frac{\sinh(13/340)}{\sin(5\pi/204)}.
\tag{13}
\]

The largest checked left-hand side is below \(0.495233\), whereas \(Y_*>0.497175\). Thus \(B(c)\) remains positive and operator-valued harmonic on every full control disk. For a radial cell of half-width \(h<R_c\), Harnack gives

\[
 B(c)\ge\vartheta B(c_0),\qquad
 \vartheta=\frac{R_c-h}{R_c+h}.
\tag{14}
\]

The complete remainder derivative is bounded by the exact area moments:

\[
 D_{\rm rem}
 \le\frac2{\min|1-c^2|}
 \sum_{m\ge1}|g_m|\nu_m(1)
              [\nu_{m-1}(1)+\nu_{m+1}(1)].
\tag{15}
\]

Its entire tail is summed geometrically. The complete scalar and linear derivatives are bounded by differentiating their original convergent source series, using the same \(\nu_m\) bounds. The driver conservatively retains mode one in the derivative norm; this only enlarges its error bound. These scalar calculations do not require another source matrix at a displaced point.

Let \(R_0\) be the finite remaining Hermitian matrix and \(\varepsilon_R\) its complete point error. Equations (8), (14), and (15) produce

\[
\boxed{
 \mathsf H(c)\le\overline H
 =\frac12I+R_0-\vartheta N_0+
       [\vartheta\varepsilon_B+\varepsilon_R+hD_{\rm rem}]I.
}
\tag{16}
\]

The finite matrices are extended by zero before the centered compression. The upper operator has a scalar infinite tail. A rational lower gap \(\gamma>0\) for \(I-\overline H\) is proved by an Arb LDL factorization of its finite block and a separate scalar-tail test.

If \(\tau_0\) is the finite point source and
\(\|\tau(c)-\tau_0\|\le\delta_\tau\), an enclosed finite solve gives

\[
 \tau(c)^*(I-\mathsf H(c))^{-1}\tau(c)
 \le
 \left[
 \sqrt{\tau_0^*(I-\overline H)^{-1}\tau_0}
 +\frac{\delta_\tau}{\sqrt\gamma}
 \right]^2.
\tag{17}
\]

This is inverse monotonicity followed by the norm triangle inequality. It retains negative quadratic directions. The scalar identity tail in (16) is used only for the gap and inverse; the Gaussian determinant prefactor remains attached to the actual trace-class \(\mathsf H\).

The largest point or cell errors in the connected certificate are:

| Quantity | Upper bound |
| --- | ---: |
| Omitted \(p\)-factor operator | \(7.524\times10^{-7}\) |
| Retained vector-column row tail | \(2.770\times10^{-8}\) |
| Complete vector Nyström error | \(0.000225720\) |
| Remaining moment-compression tail | \(0.000199044\) |
| Remaining physical-source tail | \(3.470\times10^{-9}\) |
| Complete point linear-source error | \(0.000020082\) |
| Complete upper-operator cell error | \(0.062364623\) |

All 156 cells pass \(\gamma>1/3\) and
\(-\mathfrak R/b_{\rm cell}^2>2\).
Since \(r\le b_{\rm cell}\) on each cell, this proves (1) on the entire closed interval.

## Original coarea and signed normalization

The [application theorem](one-nome-connected-annulus-theorem-54.md) records the exact coarea measure and transported center form. The [old origin certificate](one-nome-origin-all-shape-certificate-48.md) bounds the same \(\psi_{47}\) cycle on \(0\le r\le1/20\) by the stronger rate \(-18r^2/5\). Thus the two results join at the unchanged endpoint and prove (2).

The constant-phase center Jacobian has modulus exactly \(r\). Including the complete center angle,

\[
\boxed{
 \operatorname{TV}(a\le r\le b)
 \le\frac{\pi C}{2}N^2
       \left(e^{-2N^2a^2}-e^{-2N^2b^2}\right),
 \qquad0\le a<b\le9/25.
}
\tag{18}
\]

In particular, the new annulus \(1/20\le r\le9/25\) has total variation
\(O(N^2e^{-N^2/200})\).
This is a bound on the actual finite-rank shape and center integral. The two collective first-mode directions and all remaining complex moments are present.

For the signed conclusion, use exactly the normalization of
[the origin-core theorem](one-nome-actual-center-origin-core-49.md):

\[
 C_{\rm st}=\prod_{m\ge1}(1-f_m),\qquad
 B_\infty=\prod_{m\ge2}(1-f_m)^{-1},\qquad
 R_N=C_{\rm st}Z_N,\qquad
 C_{\rm st}B_\infty=1-f_1.
\tag{19}
\]

The old theorem evaluates the normalized contribution through \(1/20\) as \(1+O(N^{-1})\). Adding the actually bounded annulus in (18) proves

\[
 R_N^{\le9/25}
 =1+O(N^{-1})+O(N^2e^{-N^2/200})
 =1+O(N^{-1}),
\tag{20}
\]

which is (3). In the trace-form and physical-index conventions, respectively,

\[
\boxed{
 Z_N^{\le9/25}
 =C_{\rm st}^{-1}+O(N^{-1})
 =\frac{B_\infty}{1-f_1}+O(N^{-1}),\qquad
 \mathcal I_N^{\le9/25}
 =(\mathcal C C_{\rm st})^{-1}+O(N^{-1}).
}
\tag{21}
\]

The physical scalar \(\mathcal C\) is the rank-independent factor in
\(\mathcal I_N=\mathcal C^{-1}Z_N\); it is distinct from \(C_{\rm st}\). Their phases are retained.

The first phase join \([0.36,0.37]\) is outside this constant-phase certificate. The companion [actual first-join cover](one-nome-first-join-cover-54.md) now extends the connected result through \(0.45\), using the actual \(\psi_{47}\) transition and its center Jacobian. It does not extrapolate a constant \(\phi\) to \(0.4\). The remaining compact middle region stays an explicit complementary contribution.
