# A connected covariance cover of the actual middle interval

Date: 2026-10-27. A fixed rational moment-covariance inequality now gives a complete connected certificate on the actual profile \(\psi_{54}\) throughout \([0.45,0.6]\). With the Gram defined below,

\[
\boxed{
 I-\mathsf H(c(r))+C\ge\frac3{25}I,\qquad
 \mathfrak R_G(c(r))\le-\frac1{16},\qquad
 |1+ir\psi_{54}'(r)|<\frac65,
 \quad\frac9{20}\le r\le\frac35.
}
\tag{A}
\]

The physical source, transported center cycle, and original positive coarea measure remain those of the [normalization theorem](one-nome-connected-annulus-theorem-54.md). The new deductions and numerical error model await separate review; the center region above \(0.6\) is outside this certificate.

## A fixed rational Gram

Let \(g\in\mathbb Q^{24}\) be the vector whose numerator is listed in the [certificate driver](one-nome-middle-covariance-certificate-55.py) and whose denominator is \(10^8\). Set

\[
 G=\frac75gg^*,\qquad
 C=G\big|_{\{2,\ldots,24\}},\qquad
 q_G=\sum_{k=1}^{24}\frac{G_{kk}}k,
 \qquad
 \eta_n=\sqrt n\sum_{k=1}^{24-n}\frac{G_{k,k+n}}{\sqrt{k(k+n)}}
 \quad(2\le n<24).
\tag{1}
\]

Extend \(C\) and \(\eta\) by zero on the remaining centered modes. This is one exact positive semidefinite Gram throughout the interval; positivity follows from its outer-product form. The vector was proposed using a saved finite diagnostic at \(r=0.6\), but no finite diagnostic is used as a complete rate or gap certificate. In particular, the small numerical eigenvalues of that diagnostic's Gram need not be retained or certified.

For any probability measure \(\rho\) on the shape circle, Jensen's inequality for \(h_k(u)=u^k/\sqrt k\) gives the [exact covariance inequality](one-nome-covariance-shared-inverse-55.md). On the actual centered slice, \(P_1=0\), it reads

\[
 X^*CX\le N^2q_G+2N\operatorname{Re}(\eta^*X),
 \qquad X_k=P_k/\sqrt k,\quad k\ge2.
\tag{2}
\]

Mode one remains in \(G\): its diagonal contributes to \(q_G\), and its off-diagonal entries contribute to \(\eta\). Only the first harmonic of the right side vanishes under centering.

Thus the physical quadratic and linear terms admit the pointwise upper bound

\[
 X^*\mathsf H X+2N\operatorname{Re}(\tau^*X)
 \le X^*(\mathsf H-C)X
     +2N\operatorname{Re}((\tau+\eta)^*X)+N^2q_G.
\tag{3}
\]

This produces the complete covariance rate

\[
 \mathfrak R_G(c)
 =\operatorname{Re}S(c)+q_G
  +(\tau(c)+\eta)^*(I-\mathsf H(c)+C)^{-1}(\tau(c)+\eta).
\tag{4}
\]

The actual \(\mathsf H-C\) is trace class. The finite Gram adds no particle-rank factor to the original negative-quadratic Haar/coarea theorem.

## The complete numerical implication

The driver imports the positive-vector machinery developed in [batch 54](one-nome-connected-inner-certificate-54.py), using 512-bit Arb, 128 moment rows, 16 positive vector columns, 220 retained \(p\)-vector factors, and 60 remaining physical-source coefficients. The coefficient-contour radius is \(1.1\). All omitted rows and factors are bounded explicitly.

At each new midpoint \(c_0\), let \(N_0\ge0\) be the finite positive-vector Nyström operator and \(R_0\) the retained remaining operator. Its complete point errors are \(e_{\mathrm{vec}}\) and \(e_{\mathrm{rem}}\). For a radial cell of half-width \(h\), the actual path derivative gives a displacement bound \(\Delta\). A protected complex disk of radius \(\rho>\Delta\) supplies

\[
 \vartheta=\frac{\rho-\Delta}{\rho+\Delta},\qquad
 e_I=\vartheta e_{\mathrm{vec}}+e_{\mathrm{rem}}+\Delta D_{\mathrm{rem}},
 \qquad
 \mathsf H(c(r))\le
 \left(\frac12+e_I\right)I+R_0-\vartheta N_0.
\tag{5}
\]

The driver adds \(C\) in the original centered coordinate and checks

\[
 A_I=\left(\frac12-e_I\right)I+\vartheta N_0-R_0+C
 \ge\alpha_I I.
\tag{6}
\]

Its finite block has modes \(2,\ldots,128\); the infinite complement is the scalar \(1/2-e_I\). An outward Arb LDL factorization certifies every finite gap. NumPy only proposes the rational gap to be checked.

Writing \(w_0=\tau_0+\eta\), the finite Arb solve encloses \(T_I=w_0^*A_I^{-1}w_0\). The complete source error \(\varepsilon_{\tau,I}\) includes the point source tail and \(\Delta D_\tau\). The rate is bounded by

\[
 \mathfrak R_G(c(r))
 \le S_0+\Delta D_S+q_G
   +\left(\sqrt{T_I}+\frac{\varepsilon_{\tau,I}}{\sqrt{\alpha_I}}\right)^2.
\tag{7}
\]

The scalar-identity tail in (5) is used for the gap and inverse bounds only. The Gaussian determinant belongs to the actual trace-class \(\mathsf H-C\).

The [shared-inverse lemma](one-nome-covariance-shared-inverse-55.md) provides an optional way to reuse one midpoint inverse on several panels. The present computation uses the direct panel matrix (6), so it requires no separate relative-operator estimate.

## The physical derivative tail and path measure

The slow unweighted source tail is replaced by its geometric physical bound. With \(P=|p|\), \(Q=|q|\), \(X=|\xi|\), and \(n=61\), set

\[
 C_f=\frac1{1-P^n}+
      \frac{(Q/P)^n}{1-Q^n}
      +\frac{3\big((X/P)^n+(X^2/P)^n\big)}{(1-P^n)(1-Q^n)}.
\tag{8}
\]

Then \(|f_m|\le C_fP^m\) for every \(m\ge n\). If \(a\) and \(b\) are the radius and outer radius of the image circle, put \(z=Prb<1\) and \(T_j(z)=\sum_{m\ge n}m^jz^m\). The complete omitted linear derivative is bounded by

\[
 C_fa\left[
   \frac{P T_1(z)}z+
   \frac{(T_1(z)-T_0(z))/b^2+T_1(z)+T_0(z)}{1-r^2}
 \right].
\tag{9}
\]

The omitted physical scalar derivative is bounded by
\(2C_fP^nr^{2n-1}/(1-Pr^2)\), and the measure derivative \(2r/(1-r^2)\) remains separate. This retains every source coefficient; it does not replace the original physical source by a truncation.

The [profile construction](one-nome-earlier-plateau-profile-54.md) has \(\psi_{54}=\psi_{45}\) throughout the present interval. The driver evaluates this exact phase and its derivative, using the [actual path formula](one-nome-first-join-path-54.md). Its complex displacement and height bounds therefore follow the curved contour. The actual center Jacobian is

\[
 \left|-\frac{da\wedge db}{2i}\right|
 =r\,|1+ir\psi_{54}'(r)|\,dr\,d\varphi,
 \qquad0\le\varphi<2\pi.
\tag{10}
\]

The original positive factor \((N^2-|P_2|^2)\delta^{(2)}(P_1)d\mu_N\), the full center angle, and \(|1-c^2|^{-2}\) remain in the estimate.

## Certificate status

The [successful connected output](one-nome-middle-covariance-certificate-55.json) contains 151 adjoining cells. Of these, 149 are new width-\(0.001\) intervals from \(0.4505\) through \(0.5995\). The two new endpoint assessments at [\(r=0.45\)](one-nome-middle-covariance-assessment-0.45-7-55.json) and [\(r=0.6\)](one-nome-middle-covariance-assessment-0.6-7-55.json) are reused by restricting \([0.4495,0.4505]\) to \([0.45,0.4505]\) and \([0.5995,0.6005]\) to \([0.5995,0.6]\). The endpoint matrices and derivative bounds retain their original larger parent intervals, so no narrower-cell recomputation is implicit. No old cell is rerun.

| Quantity | Certified value |
| --- | ---: |
| Minimum complete covariance gap | \(0.127\) |
| Largest complete rate upper bound | \(-0.07132889514223266\) |
| Maximum actual center Jacobian factor | \(1.1156835779547694\) |
| Gram constant upper bound | \(0.5097600278884028\) |
| Maximum complex control-disk height | \(0.4955806808475498\) |
| Maximum actual path-height bound | \(0.4658433662989962\) |

Every complex control disk lies below the full-source nesting threshold \(Y_*>0.497175\). The following maxima include both reused endpoint witnesses:

| Complete point error | Upper bound |
| --- | ---: |
| Positive-vector column row tail | \(1.302646\times10^{-6}\) |
| Omitted \(p\)-factor operator | \(7.563038\times10^{-7}\) |
| Positive-vector Nyström error | \(0.000801857\) |
| Remaining moment-compression tail | \(0.000122316\) |
| Remaining physical-source tail | \(7.602700\times10^{-9}\) |
| Complete point linear-source error | \(0.000022388\) |

After actual-path variation, the largest upper-operator error is below \(0.048877\), and the largest complete source error is below \(0.040210\). All inverse quadratics and rational gap tests use outward Arb arithmetic. The connected run took approximately 248.8 seconds on one thread, with 208.1 seconds spent obtaining new point data. The Gram was fixed in advance; no covariance optimization or particle-rank scan occurs in the certificate.

## Complete middle contribution and signed extension

Apply the unchanged negative-quadratic Haar/coarea theorem to (3), with the actual trace-class operator \(\mathsf H-C\) and source \(\tau+\eta\). The strict uniform gap in (A), finite-rank Gram, and compact actual path bound its determinant and weighted coefficient constants uniformly. Equation (7) gives

\[
\boxed{
 \int|\Phi_G(c(r),c(r);w)|\,d\sigma_N(w)
 \le C_{\mathrm{mid}}N^4e^{-N^2/16},
 \qquad0.45\le r\le0.6,\quad N\ge3.
}
\tag{11}
\]

Integrating the true center measure (10), including the full center angle, gives

\[
\boxed{
 \operatorname{TV}(0.45\le r\le0.6)
 \le C'_{\mathrm{mid}}N^4e^{-N^2/16},\qquad N\ge3.
}
\tag{12}
\]

The [completed first join](one-nome-first-join-cover-54.md) already proves the normalized signed contribution through \(0.45\) is \(1+O(N^{-1})\). Adding (12) therefore gives

\[
\boxed{
 R_N^{\le0.6}=1+O(N^{-1}),\qquad
 Z_N^{\le0.6}=C_{\mathrm{st}}^{-1}+O(N^{-1}),\qquad
 \mathcal I_N^{\le0.6}=(\mathcal C C_{\mathrm{st}})^{-1}+O(N^{-1}).
}
\tag{13}
\]

The fixed factors and their phases are exactly those of the normalization theorem: \(R_N=C_{\mathrm{st}}Z_N\) and \(\mathcal I_N=\mathcal C^{-1}Z_N\). The actual contour itself has not changed. The signed conclusion extends because the added middle interval has exponentially small total variation.

The remaining exact decomposition is

\[
 R_N=1+R_N^{>0.6}+O(N^{-1}).
\tag{14}
\]

This branch does not estimate that remaining contribution or close the original all-charge target.
