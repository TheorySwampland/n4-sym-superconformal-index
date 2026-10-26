# A wider all-shape center band from a positive harmonic bound

Date: 2026-10-27. Batch 49, baseline 2c8e695. The entry was reread in full. On the actual batch-47 center profile,

$$
\boxed{0.6999\le r\le0.7001
\quad\Longrightarrow\quad
\mathscr E_{c(r)}(\rho)\le-\frac1{10}.}
\tag{1}
$$

This holds for every complex centered moment sequence of a probability measure with finite Haar logarithmic energy, retaining every physical source mode. The corresponding actual complete-shape contribution obeys

$$
\boxed{\operatorname{TV}(0.6999\le r\le0.7001)
\le C N^4e^{-N^2/10},\qquad N\ge3.}
\tag{2}
$$

The outward rate before weakening it to (1) is $-0.14696823488834415$, and the certified Gaussian gap is $1/20$. The half-width is $10^{-4}$, 10,000 times the batch-48 half-width. This result is new and awaits separate review.

The proof reuses the unchanged batch-48 point input. A positive harmonic inequality carries its vector contribution across the band. Direct full-source derivative bounds control the remaining kernel, source vector, and scalar. A fixed rational rank-one correction to the covariance multiplier restores a uniform gap. No new physical source matrix, SDP scan, or radial grid was used.

## A positive harmonic inequality

Use the full Dirichlet operator of [batch 48](one-nome-center-covariance-band-48.md), including mode one before centering:

$$
V_p(c)=-\sum_{n\ge1}D_{p^n}(c)
=-D_p(c)(I-D_p(c))^{-1},
\qquad B(c)=\frac12I-\operatorname{Re}V_p(c)\ge0.
\tag{3}
$$

On a compact nested domain, the operator series converges analytically in norm: its small-factor remainder is bounded by a constant times $\sum |p|^n$. Thus $B(c)$ is positive and operator-valued harmonic. Positivity follows from the contraction Cayley identity in batch 48.

If $|c-c_0|\le R$ is nested, apply the lower Poisson-kernel bound to the nonnegative harmonic function $v^*B(c)v$, for every vector $v$. The result is the Loewner inequality

$$
\boxed{B(c)\ge\vartheta B(c_0),\qquad
\vartheta=\frac{R-d}{R+d},\quad |c-c_0|\le d<R.}
\tag{4}
$$

This carries the positive operator itself; no derivative of its inverse or its Nyström columns is needed.

Here $c_0=(7/10)e^{i\psi_{45}(7/10)}$. The [uniform profile enclosure](one-nome-vector-column-tail-interval-49.md) gives $\sup|c'(r)|<1.115$ on the band. Take

$$
R=\frac7{2000},\qquad d=\frac{223}{2000000},
\qquad\boxed{\vartheta=\frac{6777}{7223}.}
\tag{5}
$$

The complex disk has height below $0.496742995$, strictly below the full vector nesting threshold $0.497175566$. Therefore (4) applies throughout the actual radial interval. Its phase is exactly $\psi_{45}=\psi_{47}$.

## Reuse of the complete point estimate

The batch-48 certificate supplies finite matrices $R_0,N_0$ on the first 192 modes. Here $R_0$ approximates the remaining chiral and $q$ kernel, and

$$
N_0=F_0(B_{PP,0}+10^{-5}I)^{-1}F_0^*.
$$

Its separate complete-tail estimates prove

$$
B(c_0)\ge N_0-\delta_BI,\qquad
H_{\rm rem}(c_0)\le R_0+\delta_RI,\qquad
\delta_B+\delta_R\le\varepsilon_0<0.004314388.
\tag{6}
$$

Every omitted vector row, physical factor, remaining source mode, and finite arithmetic error is already included in (6); these point estimates were not recalculated. If $D_R$ bounds the complete remaining-kernel derivative on the band, then

$$
\boxed{H(c(r))\le\frac12I+R_0-\vartheta N_0
+(\varepsilon_0+D_Rd)I.}
\tag{7}
$$

The matrices are extended by zero before centered compression. The upper operator has a scalar infinite tail. It is used for the gap and inverse bound only; the Gaussian determinant still belongs to the actual trace-class operator.

## A full remaining-kernel derivative bound

The remaining source coefficients are

$$
g_m=\frac{3(\xi^m-\xi^{2m})}{(1-p^m)(1-q^m)}
-\frac{q^m}{1-q^m}.
$$

Let $v_m(c)$ be the Dirichlet coefficient vector of $M_c(u)^m$, with $v_0=0$, and put $\nu_m=\|v_m\|$. The exact identity
$(1-c^2)\partial_cM_c^m=m(M_c^{m-1}-M_c^{m+1})$ implies

$$
\|K_{\rm rem}'(c)\|
\le\frac{2}{|1-c^2|}\sum_{m\ge1}|g_m|\nu_m(\nu_{m-1}+\nu_{m+1}).
\tag{8}
$$

The image disk of $M_c$ has center $iy$ and radius $a=\sqrt{1+y^2}$, where $y=2\operatorname{Im}c/(1-|c|^2)$. Its exact area moment gives

$$
\boxed{\nu_m^2=m^2\sum_{j=0}^{m-1}
\binom{m-1}{j}^2
\frac{y^{2(m-1-j)}a^{2j+2}}{j+1}.}
\tag{9}
$$

The factor is $m^2$ because $v_m$ represents the unnormalized power $M_c^m$. The first 100 terms of (8) use (9), with an outward upper band height. For the complete tail, use $\nu_m\le ma b^{m-1}$, $b=a+y$, and sum the positive geometric series in $|\xi|b^2$, $|\xi|^2b^2$, and $|q|b^2$ with their denominator bounds. All ratios are below one. This proves the uniform full-operator bound

$$
\boxed{D_R<102.891223.}
\tag{10}
$$

## Complete source and scalar variation

For a physical factor $A$, set $d_A=c(1-A)/(1-Ac^2)$. The full linear coefficients satisfy

$$
\ell_k'(c)=(-1)^k\sqrt{k}
\left[c^{k-1}+\sum_A m_A(d_A^{k-1}d_A'-c^{k-1})\right],
\qquad k\ge2.
\tag{11}
$$

The first 64 coefficients are enclosed on the certified complex rectangle containing the entire band. The small-factor cancellation is retained through

$$
d_A-c=-\frac{cA(1-c^2)}{1-Ac^2},\qquad
d_A'-1=\frac{A[-1+3c^2-Ac^2(1+c^2)]}{(1-Ac^2)^2}.
$$

For stable interval evaluation, put $\Delta_A=d_A/c-1=-A(1-c^2)/(1-Ac^2)$ and use

$$
d_A^n-c^n=c^n\operatorname{expm1}
\left(n\operatorname{log1p}\Delta_A\right).
\tag{12}
$$

Direct repeated interval multiplication produced a uselessly large derivative enclosure during development. Formula (12) removes that dependency inflation while retaining the $O(|A|)$ physical-factor size. No failed enclosure enters the final witness.

The full derivative tail above mode 64 uses

$$
\sum_{k>J}kx^{2k-2}
=\frac{x^{2J}[(J+1)-Jx^2]}{(1-x^2)^2},
\qquad
\sum_{k\ge2}k(k-1)^2x^{2k-4}
=\frac{2(1+2x^2)}{(1-x^2)^4}.
$$

The retained physical factors are unchanged from batch 48; their complete geometric complement is included using the displayed $O(|A|)$ identities. The scalar uses
$S'(c)=-2c/(1-c^2)+2\sum_{m\ge1}f_mc^{2m-1}$, with 100 enclosed terms and the complete $|f_m|<30$ tail. The resulting bounds are

$$
\boxed{\|\ell'(c)\|<11.731774,\qquad |S'(c)|<10.520533.}
\tag{13}
$$

Multiplication by the certified path length $d$, with the point source error added, gives

$$
\delta_\tau<0.001311303,\qquad
\delta_S<0.001173040,\qquad
\varepsilon_0+D_Rd<0.015786760.
\tag{14}
$$

## A fixed covariance correction

Use the covariance inequality of batch 48 with

$$
\boxed{G_{49}=G_{48}+\frac1{10}uu^*.}
\tag{15}
$$

The real vector $u$, with $u_1=0$, is recorded in [the rational update](one-nome-center-covariance-gram-49.json); its entries have denominator $10^8$. Positivity follows directly from the certified $G_{48}$ and the positive rank-one addition. The direction was selected from the low-mode direction that lost its gap under the Harnack scaling. No optimizer or scan was needed.

Let $C_{49}$ be its centered compression and $q_0,\eta$ its exact covariance polynomial coefficients. An outward LDL factorization proves, for the upper operator in (7),

$$
I-\overline H+C_{49}\ge\frac1{20}I.
\tag{16}
$$

The scalar infinite tail has the same lower bound. The complete source error is included in the resolvent inequality of batch 48. The resulting budget is:

| Quantity | Outward upper bound |
| --- | ---: |
| Covariance constant $q_0$ | $0.623531$ |
| Finite resolvent quadratic | $0.010285$ |
| Complete resolvent source rate | $0.011509$ |
| Scalar variation | $0.001174$ |
| Complete pressure rate | $-0.14696823488834415$ |

This proves (1). The exact finite-rank covariance inequality and negative-quadratic centered Haar estimate then give (2). The determinant uses the actual trace-class $H-C_{49}$. The actual center Jacobian is bounded by $1.115$. Both collective center directions and every complex centered moment are retained.

## Artifact and scope

The [certificate script](one-nome-center-harnack-band-certificate-49.py) and [successful output](one-nome-center-harnack-band-certificate-49.json) use outward Arb arithmetic and fixed inputs. From the repository root:

~~~sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 uv run --with python-flint python research/n4-sym-index-dressed-entropy/work/one-nome-center-harnack-band-certificate-49.py
~~~

Its inputs are the unchanged batch-48 point data, point certificate, and Gram matrix; the new rational rank-one update; and the [uniform profile enclosure](one-nome-vector-column-tail-interval-49.json). The [profile-jet certificate](one-nome-center-profile-jet-49.json) and [uniform vector-column tail proof](one-nome-vector-column-tail-interval-49.md) are independent reusable results. Their new vector-tail numbers are not substituted for the unchanged point certificate in the Harnack proof.

This replaces the batch-48 band near $r=0.7$ by $[0.6999,0.7001]$ on the single admissible $\psi_{47}$ cycle. The origin interval $[0,1/20]$, the batch-46 shell near $\sqrt{13}/12$, and the previous outer boundary annulus remain available. The intervening compact gaps, including the phase transition on $[0.36,0.37]$, remain unresolved.

All workers exited. No report edit, commit, or full-cover sweep was made by this branch. The batch stops at the wider interval; an adaptive cover is subsequent work.
