# Application of a connected inner-center certificate

Date: 2026-10-27. This note gives the exact theorem that a complete operator-and-rate certificate on the connected interval \([1/20,R]\), \(R\le0.36\), can apply to the original one-nome integral. It retains the centered coarea measure, both center directions, the center Jacobian, every physical source factor, and every centered moment. It also records a sufficient version using a non-trace-class upper operator.

The computational certificate is separate: [the batch-54 driver](one-nome-connected-inner-certificate-54.py), [its output](one-nome-connected-inner-certificate-54.json), and [the cover conclusion](one-nome-connected-inner-cover-54.md). This application theorem by itself does not assert that all those interval cells have passed.

## The original measure and its transported center

Keep the physical source \(\theta=13/10\), with
\(p=e^{-13/170-5\pi i/102}\), \(q=p^{50}\), and \(\xi=ie^{-13/10}\). The probability CUE measure and the positive centered coarea measure are

\[
 d\mu_N(z)=\frac1{N!}\prod_{i<j}(1-z_i/z_j)(1-z_j/z_i)
                  \prod_j\frac{dz_j}{2\pi iz_j},
 \qquad
 d\sigma_N(w)=(N^2-|P_2(w)|^2)
              \delta^{(2)}(P_1(w))\,d\mu_N(w).
 \tag{1}
\]

Here \(N\ge3\), \(P_k=\sum_jw_j^k\), and the delta distribution uses ordinary two-dimensional Lebesgue measure. The measure \(\sigma_N\) is finite and positive; it is not normalized to mass one.

For the complete physical insertion, including its scalar normalization,

\[
 G_{\rm full}(z)=\mathcal C^N
       \prod_{i<j}\frac{W(z_i/z_j)}{(1-z_i/z_j)(1-z_j/z_i)},
 \qquad
 \mathcal I_N=\mathcal C^{-1}\mathbb E_{\mu_N}G_{\rm full}.
 \tag{2}
\]

The exact centered integrand is

\[
 \Phi_G(a,b;w)=(1-ab)^{N^2-2}
 \prod_j(1+bw_j)^{-N}(1+a/w_j)^{-N}
 G\!\left(\frac{w+a}{1+bw}\right).
 \tag{3}
\]

Use the complete profile \(\psi_{47}\) from [the origin construction](one-nome-origin-all-shape-bound-47.md). It equals
\(\phi=\arctan(2/3)\) for \(r\le0.36\), blends on \([0.36,0.37]\), and equals the original global profile thereafter. The exact global transport formula is

\[
 \mathbb E_{\mu_N}G_{\rm full}
 =\int_0^1\!\int_0^{2\pi}
 r e^{2i\psi(r)}(1+ir\psi'(r))
 \int\Phi_G(ce^{i\varphi},ce^{-i\varphi};w)\,d\sigma_N(w)
 \,d\varphi\,dr,\qquad c=re^{i\psi(r)}.
 \tag{4}
\]

The coarea normalization and the vanishing global boundary current are proved in
[the center identity](one-nome-conformal-center-cycle-44.md) and
[global transport](one-nome-global-center-transport-45.md). In particular, no extra factor \(1/\pi\) or \(1/(2\pi)\) should be inserted into (4).

On the constant-phase interval, the modulus of the center Jacobian is exactly \(r\). Common rotation of the centered shape removes \(\varphi\) from the complete insertion and preserves \(\sigma_N\), so the estimates below are uniform over the entire center angle. The two first-mode directions removed from the shape are present in this two-dimensional center integral.

## The complete rate and a finite residual

Set \(X_k=P_k/\sqrt{k}\), \(k\ge2\). On every compact nested center set, the exact full interaction is

\[
 |\Phi_G(c,c;w)|
 =|1-c^2|^{-2}
 \exp\!\left[
 N^2\operatorname{Re}S(c)
 +2N\operatorname{Re}(\tau(c)^*X)
 +X^*H(c)X\right].
 \tag{5}
\]

Both complex components of every moment occur in (5). The full \(H\) is Hermitian and trace class. Suppose a certificate proves

\[
 H(c)\le\beta I,\qquad \beta<1.
 \tag{6}
\]

The rate to bound is

\[
 \mathfrak R(c)=\operatorname{Re}S(c)
          +\tau(c)^*(I-H(c))^{-1}\tau(c).
 \tag{7}
\]

Negative eigenvalues of \(H\) remain in this inverse. The positive part is needed only in the determinant prefactor of the
[negative-quadratic theorem](one-nome-negative-quadratic-rate-47.md).

For a finite-support vector \(v=P_Jv\), let \(A=I-H\). The exact completion of the square is

\[
 \tau^*A^{-1}\tau
 =2\operatorname{Re}(\tau_J^*v)-v^*(I-H_{JJ})v
       +\|\tau-Av\|_{A^{-1}}^2.
 \tag{8}
\]

The finite quadratic term has no omitted-mode contribution. The residual splits orthogonally:

\[
 \|\tau-Av\|^2
 =\|\tau_J-(I-H_{JJ})v\|^2
       +\|\tau_{>J}+H_{>J,J}v\|^2.
 \tag{9}
\]

Thus interval bounds \(s,e_J,t_\tau,t_{Hv}\), valid throughout a cell, suffice when

\[
 \operatorname{Re}S\le s,\quad
 \|\tau_J-(I-H_{JJ})v\|\le e_J,\quad
 \|\tau_{>J}\|\le t_\tau,\quad
 \|H_{>J,J}v\|\le t_{Hv}.
\]

Writing \(Q_J\) for an upper enclosure of the finite quadratic term in (8),

\[
 \boxed{
 \mathfrak R(c)\le
 s+Q_J+\frac{e_J^2+(t_\tau+t_{Hv})^2}{1-\beta}.
 }
 \tag{10}
\]

If only a full compression error \(\varepsilon_H\) is available, one may use
\(t_{Hv}\le\varepsilon_H\|v\|\). Complete omitted-row or directional column bounds can be sharper. A finite inverse solve selects \(v\); its equation residual is still included in \(e_J\).

Every bound in (6) and (10) must include the retained finite arithmetic enclosure, interval variation, all omitted moment rows, all omitted physical factors, and the full linear and scalar tails. A finite principal eigenvalue or a finite inverse by itself supplies neither (6) nor (10).

## Optional upper-operator version

A certificate may instead construct

\[
 H\le\overline H\le\beta I,\qquad \beta<1.
 \tag{11}
\]

Inverse monotonicity gives

\[
 \tau^*(I-H)^{-1}\tau
       \le\tau^*(I-\overline H)^{-1}\tau.
 \tag{12}
\]

The upper operator \(\overline H\) need not be trace class. In particular it may have a scalar identity tail, as in the positive vector-column construction. Formula (10) applies with \(H\) replaced by \(\overline H\), using the residual of that upper operator.

If
\(\overline H=\overline H_{JJ}\oplus\gamma I_{>J}\), then

\[
 \tau^*(I-\overline H)^{-1}\tau
 =\tau_J^*(I-\overline H_{JJ})^{-1}\tau_J
       +\frac{\|\tau_{>J}\|^2}{1-\gamma}.
 \tag{13}
\]

Alternatively, with a finite source approximation \(\tau_0\) and
\(\|\tau-\tau_0\|\le\varepsilon_\tau\),

\[
 \tau^*(I-\overline H)^{-1}\tau
 \le\left[
 \sqrt{\tau_0^*(I-\overline H)^{-1}\tau_0}
 +\frac{\varepsilon_\tau}{\sqrt{1-\beta}}
 \right]^2.
 \tag{14}
\]

The finite solve in (13) or (14) still needs an outward enclosure.

Crucially, the Gaussian theorem is applied to the actual trace-class \(H\), using (12) only to bound its rate. It is not applied with \(\overline H\) in the determinant. An infinite scalar tail in \(\overline H\) must never be interpreted as a finite Gaussian determinant.

## From a connected certificate to the rank-uniform bound

Suppose finitely many closed cells \([a_j,b_j]\) cover \([1/20,R]\) without gaps, and the complete certificate proves on each cell

\[
 H\le\beta_j I,\qquad \beta_j<1,\qquad
 \mathfrak R(re^{i\phi})\le-\gamma_j,\qquad \gamma_j>0.
 \tag{15}
\]

Define

\[
 \kappa_{\rm ann}=\min_j\frac{\gamma_j}{b_j^2}>0,\qquad
 \kappa=\min\left(\frac{18}{5},\kappa_{\rm ann}\right)>0.
 \tag{16}
\]

A directly certified bound \(\mathfrak R\le-\kappa_jr^2\) may be used instead. The established
[origin certificate](one-nome-origin-all-shape-certificate-48.md) supplies the rate
\(-18r^2/5\) on \([0,1/20]\). Thus (15) proves, on the same complete cycle,

\[
 \mathfrak R(re^{i\phi})\le-\kappa r^2,\qquad 0\le r\le R.
 \tag{17}
\]

On this compact nested set, put

\[
 D_H=\sum_{k,l\ge2}|H_{kl}|
       \left(\sqrt{k/l}+\sqrt{l/k}\right),\qquad
 D_\tau=\sum_{k\ge2}\sqrt{k}|\tau_k|.
 \tag{18}
\]

The nested analytic kernel makes these quantities and \(\operatorname{Tr}H_+\) uniformly finite. With
\(\beta_*=\max(7/20,\max_j\beta_j)<1\), the exact centered-shape comparison gives

\[
 \int e^{X^*HX+2N\operatorname{Re}(\tau^*X)}\,d\sigma_N
 \le\frac{16e^3}{\pi}N^4(1+D_H+2D_\tau)^2
 \exp\!\left[\frac{\operatorname{Tr}H_+}{1-\beta_*}\right]
 e^{N^2\tau^*(I-H)^{-1}\tau}.
 \tag{19}
\]

This is the finite-rank Haar/coarea inequality. No Gaussian probability distribution replaces \(\sigma_N\). The auxiliary physical center disk used in its proof has radius
\([4N^2(1+D_H+2D_\tau)]^{-1}\); it is a comparison device, not a cutoff of the actual center cycle.

The remaining factor in (5) is uniformly bounded by
\((1-R^2)^{-2}\). Consequently a constant \(C\), independent of \(r\) and \(N\), satisfies

\[
 \boxed{
 \int|\Phi_G(re^{i\phi},re^{i\phi};w)|\,d\sigma_N(w)
       \le C N^4e^{-\kappa N^2r^2},
 \qquad 0\le r\le R,\quad N\ge3.
 }
 \tag{20}
\]

Integrating the original center form, including its full angle, yields

\[
 \boxed{
 \operatorname{TV}(a\le r\le b)
 \le\frac{\pi C}{\kappa}N^2
 \left(e^{-\kappa N^2a^2}-e^{-\kappa N^2b^2}\right),
 \qquad 0\le a<b\le R.
 }
 \tag{21}
\]

In particular the connected inner disk has total variation \(O(N^2)\), and every fixed annulus with positive inner radius is exponentially suppressed. The same bound controls its signed contribution. For the physical index in (2), multiply the bound by the rank-independent factor \(|\mathcal C|^{-1}\).

There is no new renormalization at \(r=0\), no additional lower-rank cutoff beyond \(N\ge3\), and no special phase restriction there: the origin certificate already uses the same constant \(\phi\). Dividing an annular rate by \(r^2\) in (16) is harmless because its inner endpoint is \(1/20\); the existing origin bound treats zero separately.

## The phase restriction beyond radius \(0.36\)

The constant-phase image-circle height is

\[
 y(r)=\frac{4r}{\sqrt{13}(1-r^2)}.
 \tag{22}
\]

The complete logarithmic/Dirichlet expansion requires vector nesting,

\[
 |y|<Y_*=\frac{\sinh(13/340)}{\sin(5\pi/204)}.
 \tag{23}
\]

The exact constant-phase nesting limit is

\[
 r_{\rm nest}=
 \frac{\sqrt{13}\,Y_*}{\sqrt{4+13Y_*^2}+2}.
 \tag{24}
\]

At \(r=2/5\), \(y=40/(21\sqrt{13})>1/2\), whereas \(Y_*<1/2\). The latter follows already from
\(\sinh(13/340)<0.03825\) and
\(\sin(5\pi/204)>0.0768\).
Thus this full-mode theorem cannot be used at constant phase through \(r=0.4\). Pole avoidance of the physical product alone would not restore the missing nested logarithmic expansion.

Moreover, the existing \(\psi_{47}\) cycle ceases to be constant at \(0.36\). A constant-phase certificate beyond that radius does not automatically apply to its transition. To extend the connected cover through \(0.4\) on the existing cycle, certify the actual points
\(c(r)=re^{i\psi_{47}(r)}\), including the complete transition \([0.36,0.37]\). That profile stays within the nesting cap \(0.49<Y_*\). Formula (20) then holds with the certified profile rate, and (21) acquires the fixed Jacobian factor
\(\sup|1+ir\psi_{47}'|\le500\).

The finite cells are subdivisions of one already transported global cycle. They create no new contour boundary currents. The unestimated center region and the outer boundary remain in (4); a connected inner cover does not by itself bound the complete physical index or establish a nonzero signed limit.

## Scalar-series derivative bound for a radial panel

The scalar and complete linear vector can be varied without another source matrix evaluation. Let a panel have
\[
 |c|\le R<1,\qquad |1-c^2|\ge d_*>0,\qquad
 \left|\frac{2\operatorname{Im}c}{1-|c|^2}\right|\le Y,
 \qquad a_Y=\sqrt{1+Y^2},\quad b_Y=a_Y+Y.
\]
For a constant-phase radial panel, \(|dc/dr|=1\). Define
\(\nu_m=\|M_c^m\|_{\mathcal D}\), with \(\nu_0=0\), and
\(\mu_m=\|\Pi_{\ge2}M_c^m\|_{\mathcal D}\). The exact area formula is
\[
 \nu_m^2=m^2\sum_{j=0}^{m-1}
 \binom{m-1}{j}^2
 \frac{y^{2(m-1-j)}(1+y^2)^{j+1}}{j+1}.
 \tag{26}
\]
It is increasing in \(|y|\), so \(Y\) gives a uniform upper bound. Also
\[
 \mu_m^2=\nu_m^2-m^2|1-c^2|^2|c|^{2m-2},
 \qquad
 \mu_1^2=|1-c^2|^2
       \frac{|c|^2(2-|c|^2)}{(1-|c|^2)^2}.
 \tag{27}
\]
One may simply use \(\mu_m\le\nu_m\) for \(m\ge2\) and the explicit last expression for \(\mu_1\). This avoids subtracting nearly equal intervals. On the constant phase \(\phi\) and \(R\le0.36\), \(|1-c^2|\le1\).

Differentiating the exact generating function
\[
 L(c,u)=-\log(1+cu)
       +\sum_{m\ge1}\frac{f_m}{m}c^mM_c(u)^m
\]
and using
\((1-c^2)\partial_cM_c^m=m(M_c^{m-1}-M_c^{m+1})\) gives
\[
 \boxed{
 D_{\tau,1}\le
 \frac{R\sqrt{2-R^2}}{1-R^2}
 +\sum_{m\ge1}|f_m|
 \left[
 R^{m-1}\mu_m+
 \frac{R^m}{d_*}(\mu_{m-1}+\mu_{m+1})
 \right],
 \quad
 \left\|\frac{d\tau}{dr}\right\|_2\le D_{\tau,1}.
 }
 \tag{28}
\]
The \(\mu_m\)'s on the right are uniform upper bounds. The first term is the exact centered Dirichlet norm of \(u/(1+cu)\). Keeping mode one would replace it by \((1-R^2)^{-1}\), which is valid but unnecessarily large near the origin.

Here is a closed full-source tail. Suppose \(|f_m|\le C_fP^m\) for \(m>K\), \(K\ge1\), and put \(t=PRb_Y<1\). Since
\(\nu_m\le m a_Y b_Y^{m-1}\), the omitted part of the sum in (28) is at most
\[
 \boxed{
 C_fa_Y\left[
 P\,\frac{t^K[(K+1)-Kt]}{(1-t)^2}
 +\frac{(PR)^2}{d_*}
       \frac{t^{K-1}[K-(K-1)t]}{(1-t)^2}
 +\frac1{d_*}
       \frac{t^{K+1}[(K+2)-(K+1)t]}{(1-t)^2}
 \right].
 }
 \tag{29}
\]
No division by \(R\) occurs. Together with (27), this preserves the \(O(R)\) behavior of the complete derivative bound as \(R\to0\). At the target outer radius \(R\le0.36\), \(Y<0.459\), the ratio \(PRb_Y\) is below \(0.53\), so a modest retained scalar source list has a rapidly convergent rigorous tail.

An explicit physical tail constant can be selected at \(L=K+1\). Write
\(P=|p|\), \(Q=|q|=P^{50}\), and \(\Xi=|\xi|\). The exact physical source is
\[
 f_m=-\frac{p^m}{1-p^m}-\frac{q^m}{1-q^m}
       +\frac{3(\xi^m-\xi^{2m})}{(1-p^m)(1-q^m)}.
\]
Since \(Q,\Xi,\Xi^2<P\), the choice
\[
 C_f=
 \frac1{1-P^L}
 +\frac{(Q/P)^L}{1-Q^L}
 +\frac{3[(\Xi/P)^L+(\Xi^2/P)^L]}
       {(1-P^L)(1-Q^L)}
 \tag{30}
\]
bounds every \(m\ge L\). This retains all omitted physical factors through a scalar geometric estimate.

For the rate only the radial derivative of \(\operatorname{Re}S\) is needed. Let
\[
 \omega=e^{2i\phi}=\frac{5+12i}{13},\qquad
 \alpha_m=\operatorname{Re}[(f_m-1)\omega^m].
\]
Then
\[
 \frac{d}{dr}\operatorname{Re}S(re^{i\phi})
       =2\sum_{m\ge1}\alpha_m r^{2m-1}.
 \tag{31}
\]
A finite interval polynomial enclosure retains its signs. A simpler absolute bound, using (30) for \(m>K\), is
\[
 \boxed{
 D_{S,1}=
 2\sum_{m=1}^K|\alpha_m|R^{2m-1}
 +\frac{2R^{2K+1}}{1-R^2}
 +\frac{2C_fP^{K+1}R^{2K+1}}{1-PR^2},
 \qquad
 \left|\frac{d}{dr}\operatorname{Re}S\right|\le D_{S,1}.
 }
 \tag{32}
\]
Thus a panel of half-width \(h_{\rm pan}\) uses linear-source error
\(h_{\rm pan}D_{\tau,1}\) and scalar error \(h_{\rm pan}D_{S,1}\), added to the point arithmetic and tail enclosures. These scalar-series bounds coexist with a Harnack transport of the positive vector operator and the separate full remainder-operator derivative. They impose no extra centering, source cutoff, or phase renormalization.

## Conditional signed normalization through the connected cover

The signed origin result from
[the actual origin-core theorem](one-nome-actual-center-origin-core-49.md)
uses the fixed stable normalization
\[
 C_{\rm st}=\prod_{m\ge1}(1-f_m),\qquad
 B_\infty=\prod_{m\ge2}(1-f_m)^{-1},\qquad
 C_{\rm st}B_\infty=1-f_1.
 \tag{33}
\]
These nonzero complex factors retain their phases. They are distinct from the physical scalar \(\mathcal C\) in (2).

Let \(Z_N^{\le R}\) denote the exact contribution of \(0\le r\le R\) to the trace-form integral \(Z_N=\mathbb E_{\mu_N}G_{\rm full}\) on the same \(\psi_{47}\) cycle. For \(R\le0.36\),
\[
 Z_N^{\le R}
 =2\pi e^{2i\phi}\int_0^R r
       \int\Phi_G(re^{i\phi},re^{i\phi};w)\,d\sigma_N(w)\,dr,
 \qquad
 R_N^{\le R}=C_{\rm st}Z_N^{\le R}.
 \tag{34}
\]
The existing theorem proves \(R_N^{\le1/20}=1+O(N^{-1})\).

**Conditional on the complete connected certificate (15)**, equation (21) bounds the added annulus by
\[
 |R_N^{\le R}-R_N^{\le1/20}|
 \le C_RN^2e^{-\kappa N^2/400}.
 \tag{35}
\]
Consequently, if the certificate reaches \(R=0.36\),
\[
 \boxed{
 R_N^{\le0.36}
 =1+O(N^{-1})+O\!\left(N^2e^{-\kappa N^2/400}\right)
 =1+O(N^{-1}).
 }
 \tag{36}
\]
The normalization in the other two conventions is therefore
\[
 \boxed{
 Z_N^{\le0.36}
 =\frac1{C_{\rm st}}+O(N^{-1})
 =\frac{B_\infty}{1-f_1}+O(N^{-1}),\qquad
 \mathcal I_N^{\le0.36}
 =\frac1{\mathcal C C_{\rm st}}+O(N^{-1}).
 }
 \tag{37}
\]

Only the old microscopic origin argument evaluates a signed Gaussian core. The added fixed annulus is controlled by its actual total variation, with its original Haar/coarea measure. No signed Gaussian approximation is extended to a fixed radius \(0.36\).

When that cover has passed, the full normalized target can be written as
\[
 R_N=1+R_N^{>0.36}+O(N^{-1}).
 \tag{38}
\]
The outer term is still the exact retained contribution. Equations (36)–(38) do not assert it is small, and no completed-cover conclusion is taken from an endpoint certificate alone.
