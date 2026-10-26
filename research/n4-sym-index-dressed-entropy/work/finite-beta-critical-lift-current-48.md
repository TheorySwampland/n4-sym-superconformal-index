# Physical lift of an exact critical array

Date: 2026-10-27. Batch 48. A centered modular color shift has two concrete effects on the exact critical arrays of batch 47. Its translated array has a uniformly nonzero complete force, so modular seam identification cannot intertwine the physical gradient flow. Nevertheless a single-particle shift has a trace-preserving connector inside the full physical pole complement whose complete real action changes by only \(O_M(N\log N)\).

There is also a signed statement. The complete corrected Bethe coordinate has a universal imaginary cusp at every logarithmic seam. Consequently some particles of every sufficiently large fixed-stage exact array have lift multipliers of modulus at least \(e^{c_MN}\). Translating a polynomially small nonzero local period at such a particle forces a nonzero side period with the same \(N^2\) action rate. This holds for every admissible connector implementing that translation. It obstructs a closure which identifies modular seam faces while dropping their side current. It does not determine the invariant intersection with a completed ascending cycle or exclude cancellation after adding the remaining physical complement.

## Complete force cocycle

Retain the parameters, original regulator \(\delta_N=\beta/N^2\), Cartan normalization and complete pair identity of [the affine form](finite-beta-affine-pair-normal-form.md). Write its periodic functions additively as \(h_\delta(s)\) and \(v_\delta(s)\). In a strict common source strip,

\[
 W_\delta(p^s)=C_\delta
 (2\sin\pi s)^2
 \exp\{i\pi s^2+s h_\delta(s)+v_\delta(s)\},
 \qquad h_\delta(-s)=-h_\delta(s).
 \tag{1}
\]

Let \(H_N=\{r:\sum_i r_i=0\}\), let \(\omega_N=D_N(r)\Omega\) be the full physical trace form, and normalize the complete individual force by

\[
 f_i(r)=\frac1N\partial_{r_i}\log D_N(r)
 =\frac1N\sum_{j\ne i}
 \{2\pi\cot\pi s_{ij}+2\pi i s_{ij}
    +h_\delta(s_{ij})+s_{ij}h_\delta'(s_{ij})
    +v_\delta'(s_{ij})\},
 \quad s_{ij}=r_i-r_j.
 \tag{2}
\]

The ambient gradient on the right has sum zero and therefore is the gradient on the trace hyperplane. Put

\[
 P_N=\left\{n-\frac{\sum_i n_i}{N}\mathbf1:n\in\mathbb Z^N\right\}.
 \tag{3}
\]

Every \(k\in P_N\) preserves the trace and has integer pair differences. Exact periodicity of \(h,v,\cot\) gives

\[
 \boxed{
 f_i(r+k)-f_i(r)
 =2\pi i k_i+\frac1N\sum_{j\ne i}(k_i-k_j)h_\delta'(s_{ij}).
 }
 \tag{4}
\]

No asymptotic approximation is involved. Both endpoints have identical pair imaginary parts, so the same source strip applies even to large integer shifts. The physical density multiplier is

\[
 \frac{D_N(r+k)}{D_N(r)}
 =\exp\left\{i\pi N\sum_i k_i^2
       +2\pi iN\sum_i k_i r_i
       +\sum_{i<j}(k_i-k_j)h_\delta(s_{ij})\right\}.
 \tag{5}
\]

The constant quadratic phase is retained. Formula (5), or its original gamma-product ratio, fixes every phase without making a new logarithmic-sheet choice.

These shifts are physical transports. The covering periods of \(Z_i=p^{r_i}\) on the trace fiber are \(m/\tau\), with integer \(m_i\) and \(\sum_i m_i=0\), rather than \(P_N\). For example, lowering particle \(i\) sends \(Z_i\) to \(p^{-1+1/N}Z_i\) and every other \(Z_j\) to \(p^{1/N}Z_j\). The exponential definition of \(p\) fixes the fractional powers. The relative folded coordinates return, while the physical configuration and density change by (5).

Here is an elementary uniform bound sufficient for (4). Let \(\epsilon=e^{-\pi\sqrt{15}/2}<1/400\). The full coefficient majorant from the affine identity is

\[
 |C_m(\delta)|\le\frac{6\epsilon^m}{m(1-\epsilon^5)},
 \qquad 0\le\delta\le\beta.
 \tag{6}
\]

On \(|\operatorname{Im}s|\le1/4\), termwise differentiation of the normally convergent series gives

\[
 H_1:=\sup|h_\delta'(s)|
 \le\frac{24\pi}{1-\epsilon^5}
       \frac{\epsilon e^{\pi/2}}{1-\epsilon e^{\pi/2}}
 <1.
 \tag{7}
\]

For the last strict inequality one may use \(e^{\pi/2}<5\), \(\epsilon<1/400\), and \(24\pi/[79(1-400^{-5})]<1\). This bound retains every physical mode and the whole regulator interval.

Let \(L_h(r)k=N^{-1}(\sum_{j\ne i}(k_i-k_j)h_\delta'(s_{ij}))_i\). Evenness of \(h'\) makes this matrix complex symmetric. Its absolute row and column sums are at most \(2H_1\), so its Euclidean operator norm is at most \(2H_1\). Hence

\[
 \boxed{
 \|f(r+k)-f(r)\|_2
 \ge(2\pi-2H_1)\|k\|_2>(2\pi-2)\|k\|_2.
 }
 \tag{8}
\]

In particular, no nonzero centered integer lift of a complete critical configuration in this tube is critical. For a single-particle shift \(E_i=e_i-N^{-1}\mathbf1\), the lower bound is \((2\pi-2)\sqrt{1-1/N}\).

A gradient vector field for the complete logarithmic action therefore cannot descend through the identification \(r\sim r+k\) in this tube. This conclusion is independent of the choice of nondegenerate Hermitian metric: the zero of the vector field at a critical point would otherwise have to map to a zero at its translated point. The complete period-map coercivity of batch 47 does not remove (4). It supplies actual critical arrays, whereas (4) describes physical transport between different modular lifts of the same folded configuration. A multiplier equal to one at a particular point would not remove the nonzero derivative in (4).

## Universal cusp of the corrected coordinate

Fix a sufficiently large consecutive-grid stage \(M\), and use its complete positive contour and its exact critical arrays from [batch 47](finite-beta-consecutive-grid-critical-array-47.md). Write the folded contour as \(z=z(t)\), with positive mass parameter \(t\), and the physical lift as \(r(t)=z(t)-q(t)\). Define

\[
 \mathcal Z(z)=z+\frac{(h_\delta*\rho)(z)}{2\pi i},
 \qquad \mathcal R_\mu(t)=\mathcal Z(z(t))-q(t).
 \tag{9}
\]

The convolution uses the full periodic source and the positive folded mass. Its discrete counterpart is

\[
 R_{N,i}(r)=r_i+\frac1{2\pi iN}\sum_jh_\delta(r_i-r_j),
 \qquad \sum_iR_{N,i}=0.
 \tag{10}
\]

The last identity is exact by oddness of \(h\) and trace zero. Likewise \(\int_0^1\mathcal R_\mu(t)dt=0\).

At seam \(z_j=z(T_j)\), let its color jump be \(\sigma_j=\pm1\). The complete logarithmic density coefficient established in [the physical seam calculation](finite-beta-log-seam-weak-contact-46.md) is

\[
 C_j=-\frac{\sigma_j}{\pi}[i+a(z_j)],
 \qquad a(z)=\frac{(h_\delta'*\rho)(z)}{2\pi}.
 \tag{11}
\]

Since \(\mathcal Z'=1-ia\), this is the exact relation

\[
 \boxed{C_j=-\frac{i\sigma_j}{\pi}\mathcal Z'(z_j).}
 \tag{12}
\]

The same complete source occurs on both sides; no bare replacement is made. The coefficient is nonzero, and the matched oriented germs have the form

\[
 t-T_j=C_j w\operatorname{Log}_{\rm or}w+O_M(w),
 \qquad w=z-z_j.
 \tag{13}
\]

For real \(s=t-T_j\to0\), inversion gives

\[
 w=-\frac{s}{C_j\log(1/|s|)}
 \left[1+O_M\!\left(\frac{\log\log(1/|s|)}{\log(1/|s|)}\right)\right].
 \tag{14}
\]

Taylor expansion of \(\mathcal Z\), followed by (12), yields the universal transformed cusp

\[
 \boxed{
 \mathcal Z(z(T_j+s))-\mathcal Z(z_j)
 =-\frac{i\pi\sigma_j s}{\log(1/|s|)}
   +o_M\!\left(\frac{|s|}{\log(1/|s|)}\right).
 }
 \tag{15}
\]

The physical color jump in \(\mathcal R_\mu\) is real, so its imaginary part is continuous across the seam and has exactly the imaginary variation in (15). In particular, \(\operatorname{Im}\mathcal R_\mu\) is not identically zero. Its mass mean is zero. It therefore has a strictly positive maximum and a strictly negative minimum at each fixed stage.

Choose two compact open-band points where these signs are strict, first at \(\delta=0\). Continuity of the complete fixed-stage family preserves the strict signs for all sufficiently small positive \(\delta\). The raw quantiles converge to the contour and the exact particle correction tends uniformly to zero. Normal convergence of the analytic source then gives indices \(i_+(N),i_-(N)\) and a constant \(c_M>0\) such that, at the actual critical array,

\[
 \boxed{
 \operatorname{Im}R_{N,i_+}(r_N^*)\ge c_M,
 \qquad
 \operatorname{Im}R_{N,i_-}(r_N^*)\le-c_M.
 }
 \tag{16}
\]

This is an assertion along the original \(\delta_N\) sequence. The zero-regulator contour is used only to choose compact sign witnesses in its continuous analytic family.

For the centered lowering \(T_i^-r=r-E_i\), the exact physical multiplier from [the closed-cycle current calculation](finite-beta-closed-cycle-seam-ward-47.md) is

\[
 M_i^-(r)=(-1)^{N-1}e^{-2\pi iN R_{N,i}(r)}.
 \tag{17}
\]

Thus (16) proves

\[
 |M_{i_+}^-(r_N^*)|\ge e^{2\pi c_MN},
 \qquad |M_{i_-}^-(r_N^*)|\le e^{-2\pi c_MN}.
 \tag{18}
\]

This multiplier separation is obtained at genuine complete critical arrays. It is not the physical two-cluster example of a noncritical array, nor a claim that the phase of the multiplier is positive. The sign and full complex phase remain those in (17).

## A pole-free single-particle connector

For large fixed \(M\), then sufficiently large \(N\), the exact arrays have bounded real coordinates and pair imaginary parts below \(1/16\). Their actual-gap estimates imply

\[
 d_N:=\min_{i\ne j}\operatorname{dist}(r_{N,i}^*-r_{N,j}^*,\mathbb Z)
 \ge\frac{c_M}{N(1+\log N)}.
 \tag{19}
\]

Indeed the quantile chord guard and the local logarithmic gap bound give (19), and the small relative-strain correction preserves each such chord by a fixed relative factor. These are the geometric inputs of [the actual particle inverse](finite-beta-pure-band-particle-inverse-46.md), rather than a soft-edge spacing assumption.

Fix \(i\). Move it by

\[
 r(u)=r_N^*-uE_i,
 \tag{20}
\]

where \(u\) follows a path from (0) to (1). Every pair not incident on \(i\) is exactly unchanged. The possible vector zeros for the changed pairs occur at

\[
 u=r_{N,i}^*-r_{N,j}^*-k,
 \qquad j\ne i,\quad k\in\mathbb Z.
 \tag{21}
\]

Choose \(d\le\min(d_N,1/16)\) with \(d\ge c_M/[N(1+\log N)]\). There is an \(a\in[d/8,d/4]\) whose circular distance from every real part of (21), modulo one, is at least \(d/(64N)\): delete circular intervals of radius \(d/(64N)\) around the at most \(N-1\) points. Their total length is less than \(d/32\), whereas the choice interval has length \(d/8\).

Use the polygon

\[
 0\longrightarrow a\longrightarrow a+i/8
 \longrightarrow1+a+i/8\longrightarrow1+a
 \longrightarrow1.
 \tag{22}
\]

The short end segments lie inside the protected endpoint disks. The two vertical segments have the real-part clearance just chosen, and the horizontal top has imaginary distance at least \(1/16\) from (21). Its length is bounded by an absolute constant, and all changed pair differences have imaginary modulus below \(3/16\). Consequently every pair remains in the fixed full-source strip. Equations (1) and (7) show that there is no chiral pole or chiral zero there; the only zeros are the integer vector zeros explicitly excluded above. The full physical divisor list, with multiplicities, is therefore respected at the original regulator.

Along this path the vector-zero clearance is at least

\[
 \eta_N\ge\frac{c_M}{N^2(1+\log N)}.
 \tag{23}
\]

The Gaussian and full analytic source in (1) are bounded above and below on the bounded real range and this fixed strip. The changed sine factors have modulus between a constant times \(\eta_N\) and a fixed constant. At most \(N-1\) pair factors change. It follows that the complete real action satisfies

\[
 \boxed{
 \sup_{u\in(22)}
 \left|\log\left|\frac{D_N(r_N^*-uE_i)}{D_N(r_N^*)}\right|\right|
 \le C_MN\log N.
 }
 \tag{24}
\]

All Cartan, Weyl and trace-volume factors cancel from this ratio. This is a pole-free geometric path, not a gradient trajectory. Together with (8), it shows that a modular lift is accessible without an \(N^2\) real-action barrier while landing a definite distance away from the critical-force equation.

## Exact signed side period

The connector can be thickened without invoking a global thimble. Choose an oriented real orthonormal trace embedding \(E:\mathbb R^{N-1}\to H_N\) and set

\[
 D_N^0=\{r_N^*+Ex:|x|\le a_N\},
 \qquad a_N=N^{-6}.
 \tag{25}
\]

For sufficiently large \(N\), the entire translation homotopy of this disk along (22) stays inside the clearance (23). The disk has nonzero signed period. To see this directly, the full Hessian on its protected complex neighborhood has the crude bound \(C_MN^4(1+\log N)^2\), obtained by summing the pair second-derivative bounds from (19). The force at its center is zero. Hence

\[
 I_N^0:=\int_{D_N^0}\omega_N
 =D_N(r_N^*)\det(E_{\rm tr})
    \operatorname{Vol}(B_{N-1}(a_N))
 [1+O_M(N^{-8}(1+\log N)^2)],
 \tag{26}
\]

where \(E_{\rm tr}\) is the matrix in the independent trace coordinates. Its modulus is \(N^{-1/2}\), and its sign is fixed by the chosen orientation. In particular, no absolute value replaces its complex density factor. The volume and determinant have logarithmic modulus \(O(N\log N)\).

Let \(D_N^1=T_i^-D_N^0\), with its translated orientation. The exact multiplier (17) has logarithmic derivative bounded by \(C N\) on this disk, by (7). Therefore

\[
 I_N^1:=\int_{D_N^1}\omega_N
 =M_i^-(r_N^*)I_N^0[1+O_M(N^{-5})].
 \tag{27}
\]

Let \(\Sigma_N\) be the side current of any admissible homotopy of the entire disk implementing this same translation, with

\[
 \partial\mathcal H_N=D_N^1-D_N^0+\Sigma_N.
 \tag{28}
\]

The full physical top form is closed on that homotopy, so Stokes gives the exact relation

\[
 \boxed{\int_{\Sigma_N}\omega_N=I_N^0-I_N^1.}
 \tag{29}
\]

Choose \(i=i_+(N)\) from (16). Equations (18), (26), and (27) now imply the signed asymptotic

\[
 \boxed{
 \int_{\Sigma_N}\omega_N
 =-M_i^-(r_N^*)I_N^0
  [1+O_M(N^{-5})+O(e^{-2\pi c_MN})]\ne0.
 }
 \tag{30}
\]

The result is independent of the connector's shape as long as its homotopy remains admissible and its endpoints are the specified disks. In particular, its side period cannot be deleted by choosing a different small detour around a vector zero. At fixed stage,

\[
 \frac1{N^2}\log\left|\int_{\Sigma_N}\omega_N\right|
 =\frac1{N^2}\log|D_N(r_N^*)|+o_M(1).
 \tag{31}
\]

Refine the slow all-rank stage diagonal of batch 47 so that the fixed-stage estimates above and \(c_MN\to\infty\) hold before increasing \(M\). Its complete action theorem then gives

\[
 \boxed{
 \lim_{N\to\infty}\frac1{N^2}
 \log\left|\int_{\Sigma_N}\omega_N\right|
 =\frac{\pi\sqrt{15}}{10}.
 }
 \tag{32}
\]

Thus a genuine signed side period of a physical modular color transport is forced to match the proposed critical \(N^2\) rate. The conclusion is stronger than a pointwise action bound and narrower than a bound for the whole physical complement.

## Consequence for a physical closure

The geometric corridor argument of [the physical patch construction](finite-beta-physical-morse-patch-44.md) uses bounded coordinates in a common chiral pole-free strip. Those conditions hold for the new exact arrays. Its ambient transport may therefore insert the small flat disk (25), with its actual orientation, into a representative of the original determinant-one cycle. No Morse or Bloch hypothesis is needed for this flat-disk insertion.

Write such a representative as \(D_N^0+K_N\). Replacing the disk by its centered color translate gives the homologous current

\[
 D_N^1+(K_N+\Sigma_N).
 \tag{33}
\]

Equation (30) is the compulsory signed side term in this operation. A prescription that glues these physical color faces as though their full density were periodic misses a term at the same \(N^2\) rate. Equation (8) additionally prevents that gluing from defining the physical downward or ascending flow near the critical array.

Nothing here proves a lower bound for \(\int_{K_N+\Sigma_N}\omega_N\): the already present \(K_N\) may cancel the displayed side period. Nor does the local disk acquire an invariant thimble coefficient from (33). To settle incidence one still needs the completed ascending chain, or a full signed decomposition retaining all of these seam side periods and the genuine physical pole contributions. The present theorem identifies an unavoidable, explicitly normalized term for every single-particle modular transport of the chosen local period, while showing exactly why such transport is not a symmetry of the critical flow.

The complementary [critical Ward calculation](finite-beta-critical-period-neutral-ward-48.md) gives a separate restriction on a possible proof: the old \((\log N)/N\) raw-grid Ward insertion is removed by the global force correction, and each full local saddle expansion satisfies its neutral Ward identity internally. The compulsory side period in (30) instead follows from the exact nonperiodic physical lift multiplier.
