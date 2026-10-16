# Canonical upper bound retaining the Haar interaction

This record gives an upper bound for the exact local coefficient envelope by keeping the repulsion in Haar measure. It is stronger than the direct absolute-letter estimate in [envelope.md](envelope.md). It does not evaluate the signed index asymptotically or supply a coefficient lower bound. An explicit phase witness also shows why a simple confinement argument cannot contradict the largest geometric entropy per unit physical grading.

## Torus and energy

Let \(\beta\) lie in the fugacity chamber

\[
\beta_i>0\ (i=1,2,3),\qquad
\beta_4>0,\qquad
\beta_1+\beta_2+\beta_3-\beta_4>0.
\]

For \(\theta\in\mathbb T^4\), set \(x_i=e^{-\beta_i+i\theta_i}\), \(p=e^{-\beta_4+i\theta_4}\), and \(q=x_1x_2x_3/p\). Write

\[
f_m(\beta,\theta)=f(x_1^m,x_2^m,x_3^m,p^m).
\]

At every fixed \(\beta\), these functions decay geometrically in \(m\), uniformly in \(\theta\). For a probability measure \(\rho\) on the eigenvalue circle define

\[
\rho_m=\int e^{im\varphi}\,d\rho(\varphi),\qquad
\mathcal E_{\beta,\theta}(\rho)
=\sum_{m\geq1}\frac{\operatorname{Re}f_m(\beta,\theta)-1}{m}|\rho_m|^2.
\]

The sum is defined as the limit of its partial sums after the finitely many possibly positive terms. It may be \(-\infty\); its upper bound is finite. Put

\[
\mathcal C(\beta)
=\max_{\theta\in\mathbb T^4}\sup_\rho\mathcal E_{\beta,\theta}(\rho).
\tag{1}
\]

The uniform eigenvalue measure has energy zero, so \(\mathcal C\geq0\). Define the simpler relaxation

\[
\mathcal B(\beta)
=\max_{\theta\in\mathbb T^4}
\sum_{m\geq1}\frac{(\operatorname{Re}f_m(\beta,\theta)-1)_+}{m}.
\tag{2}
\]

Only finitely many summands in (2) can be nonzero, uniformly over the phase torus. Since \(|\rho_m|\leq1\),

\[
0\leq\mathcal C(\beta)\leq\mathcal B(\beta).
\]

## Exact-integral upper bound

For the specified \(SU(N)\) index,

\[
\boxed{\displaystyle
\limsup_{N\to\infty}\frac1{N^2}
\log\max_{\theta\in\mathbb T^4}|\mathcal I_N(e^{-\beta+i\theta})|
\leq\mathcal C(\beta).}
\tag{3}
\]

Here is an elementary proof, with no saddle selection or large-deviation theorem assumed. It is convenient first to include the abelian factor and work with the \(U(N)\) integral. Its Weyl representation has density

\[
\frac1{N!}\prod_{i<j}|e^{i\varphi_i}-e^{i\varphi_j}|^2
\prod_i\frac{d\varphi_i}{2\pi}.
\]

For \(0<r<1\) and \(|z|=1\),

\[
|1-z|^2\leq r^{-1}|1-rz|^2,
\qquad
\log|1-rz|^2=-2\sum_{m\geq1}\frac{r^m}{m}\operatorname{Re}z^m.
\]

Consequently, writing \(p_m(U)=\operatorname{Tr}U^m\),

\[
\prod_{i<j}|e^{i\varphi_i}-e^{i\varphi_j}|^2
\leq
r^{-N(N-1)/2}(1-r)^{-N}
\exp\!\left[-\sum_{m\geq1}\frac{r^m}{m}|p_m(U)|^2\right].
\tag{4}
\]

Take the modulus of the index integrand after this step. For \(r\) sufficiently close to one there is a fixed \(M_0\), independent of \(\theta,r,N\), such that \(|f_m|\leq r^m\) for \(m>M_0\). Dropping these nonpositive terms, for every \(M\geq M_0\) the right side of the integral is bounded by

\[
\frac{r^{-N(N-1)/2}(1-r)^{-N}}{N!}
\exp\!\left[
N^2\max_{\theta,\rho}
\sum_{m=1}^M\frac{\operatorname{Re}f_m-r^m}{m}|\rho_m|^2
\right].
\]

The empirical measure of every eigenvalue configuration is among the probability measures in this maximum. At fixed \(r,M\), take \(N\to\infty\), and then let \(r\uparrow1\). This bounds the left side of (3) by

\[
\mathcal C_M(\beta)
=\max_{\theta,\rho}
\sum_{m=1}^M\frac{\operatorname{Re}f_m-1}{m}|\rho_m|^2.
\tag{5}
\]

For \(M\geq M_0\), these continuous functionals decrease on the compact space \(\mathbb T^4\times\operatorname{Prob}(\mathbb T)\). Compactness implies

\[
\mathcal C_M(\beta)\downarrow\mathcal C(\beta).
\]

For completeness, choose maximizers along a convergent subnet. For each fixed cutoff, their limiting point has energy at least the limiting maximal value at that cutoff; taking the decreasing infimum proves the nontrivial direction. This establishes the \(U(N)\) version of (3). The exact abelian factor \(\exp[\sum_m f_m/m]\) and its inverse have uniformly bounded modulus on this fixed fugacity torus. Removing it changes the logarithm by \(O_\beta(1)\), proving (3) for \(SU(N)\).

## Consequence for the specified envelope

Cauchy's coefficient formula and (3) imply

\[
\boxed{\displaystyle
\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}
L_{N,\epsilon}(\alpha)
\leq
\inf_{\beta}
\left[\beta\cdot\alpha+\mathcal C(\beta)\right]
\leq
\inf_{\beta}
\left[\beta\cdot\alpha+\mathcal B(\beta)\right].}
\tag{6}
\]

Indeed a single coefficient is bounded by the torus maximum times \(e^{\beta\cdot a}\); the window contains only \(O(N^8)\) lattice points, and its variation of \(\beta\cdot a/N^2\) is at most \(\epsilon\|\beta\|_1\). For \(\alpha\) in the support cone, \(\beta\cdot\alpha\geq0\), so the additional \(1\) in the envelope does not change this upper bound. The same bound applies to the liminf rate. Parseval gives the analogous canonical squared-coefficient pressure upper bound directly.

The right side is a concave upper envelope in \(\alpha\). Thus, even if it were sharp canonically, it could not recover the entire nonconcave comparison entropy established in [small-charge.md](small-charge.md). It can nevertheless disprove the proposed equality if a certified value is strictly below the geometric entropy at one fixed point.

There is also a useful restriction on where to search for such a certificate. Every allowed \(\beta\) is nonnegative on the projected dressing cone, so either variational upper bound in (6) is monotone under nonnegative dressing. If one of these bounds \(U\) obeyed \(U(\alpha)<\widehat s_{\rm dress}(\alpha)\), choose a maximizing core \(b\). Then

\[
U(\pi b)\leq U(\alpha)<s_{\rm BH}(b).
\]

Thus a projected undressed core would already violate the same bound. Adding dressing cannot create a stronger contradiction by this class of canonical upper certificates. This reduction does not apply to a direct local coefficient calculation or to a cancellation-sensitive lower bound.

## Finite certificate

For a finite cutoff \(M\), the possible vector \((\rho_1,\ldots,\rho_M)\) is exactly the set satisfying

\[
T_M(\rho)=\big(\rho_{j-k}\big)_{j,k=0}^{M}\succeq0,
\qquad \rho_0=1,\quad \rho_{-m}=\overline{\rho_m}.
\]

One direction follows by integrating the square of a trigonometric polynomial. For the reverse, realize the positive matrix as the Gram matrix of vectors \(v_0,\ldots,v_M\). Its Toeplitz property makes the shift \(v_j\mapsto v_{j+1}\), \(j<M\), a well-defined isometry between two subspaces of the same dimension. Extend it to a unitary operator on their finite-dimensional ambient space. Its spectral measure in the unit vector \(v_0\) gives the required moments through order \(M\), and is an atomic probability measure on the circle. Thus (5) is a finite moment optimization, with a nonconvex quadratic objective and four fugacity phases. A local numerical maximum is not an upper certificate. Global optimization, a justified relaxation, or interval bounds are needed for the use in (6).

For the simpler relaxation (2), a finite cutoff and an explicit phase-grid error bound are immediate. If \(r_i=|x_i|\), \(u=|p|\), and \(v=|q|\), then

\[
|f|\leq
\frac{\sum_i r_i+\sum_{i<j}r_ir_j+u+v+2uv}{(1-u)(1-v)}.
\tag{7}
\]

Apply (7) at the \(m\)-th powers. The bound decreases with \(m\), so once it is below one all higher summands of (2) vanish. The remaining phase function is Lipschitz. With \(D=(1-u)(1-v)\) and \(A=\sum r_i+\sum r_ir_j+u+v+2uv\), valid bounds for quotient Euler derivatives are

\[
|D_i f|\leq
\frac{r_i+\sum_{j\ne i}r_ir_j+v+2uv}{D}
+\frac{Av(1+u)}{D^2},\qquad i=1,2,3,
\]

\[
|D_4 f|\leq\frac{u+v}{D}+\frac{A(u+v)}{D^2}.
\]

Here \(D_i=x_i\partial_{x_i}\) and \(D_4=p\partial_p\) differentiate with \(q=x_1x_2x_3/p\). The factor \(m\) from the Adams operation cancels the \(1/m\) in (2). Summing these derivative bounds at the \(m\)-th radii gives constants \(K_i\). A phase grid with maximum coordinate distance \(\delta_i\) therefore certifies

\[
\max_{\theta}\sum_{m\leq M}\frac{(\operatorname{Re}f_m-1)_+}{m}
\leq
\max_{\theta\text{ on grid}}\sum_{m\leq M}\frac{(\operatorname{Re}f_m-1)_+}{m}
+\sum_iK_i\delta_i.
\]

This provides an explicit route to numerical upper certificates; no such optimized certificate below the target entropy has been obtained in this record.

## Explicit obstruction to a zero-pressure argument

Take physical radii \(\beta=(2\tau,2\tau,2\tau,3\tau)\), so \(\beta\cdot\alpha=\tau h(\alpha)\), with \(h=2(\alpha_1+\alpha_2+\alpha_3)+3\alpha_4\). A tempting contradiction would be \(\mathcal C=0\) at a cost \(\tau\) below the maximum geometric ratio \(\widehat s_{\rm dress}/h\). The geometric optimization in [entropy-bound.md](entropy-bound.md) gives that maximum as

\[
\tau_{\rm geom}
=\frac{\pi}{6}\frac{\sqrt{(s-1)(3s+1)}}{s^2},
\qquad s=\frac{3+\sqrt{33}}6,
\qquad \tau_{\rm geom}\simeq0.386425.
\]

The proposed zero-pressure mechanism cannot occur. For every
\(0<\tau\leq\log(3/2)\simeq0.405465\), put \(r=e^{-\tau}\) and choose phases

\[
x_1=x_2=x_3=-ir^2,\qquad p=q=e^{i\pi/4}r^3.
\]

These obey \(x_1x_2x_3=pq\). Writing \((1+ir^2)^3=A+iB\) and \((1-e^{i\pi/4}r^3)^2=C+iD\), the numerator of \(\operatorname{Re}(1-f_1)\) is

\[
AC+BD
=(1-r^2)\left[(1-r^2)^2(1+r^2)^3
-\sqrt2\,r^3(1+4r^2+r^4)\right].
\]

At \(r=2/3\), using \(\sqrt2>7/5\) bounds the full numerator above by \(-89767/531441<0\). For \(r\geq2/3\), the first term in brackets decreases and the second increases: the logarithmic derivative of \((1-u)^2(1+u)^3\), with \(u=r^2\), has the sign of \(1-5u\). Hence \(\operatorname{Re}f_1>1\) throughout this interval. The nonnegative density

\[
d\rho(\varphi)=\frac{1+\cos\varphi}{2\pi}\,d\varphi
\]

has \(\rho_1=1/2\) and all higher moments zero. It follows that

\[
\mathcal C(2\tau,2\tau,2\tau,3\tau)
\geq\frac{\operatorname{Re}f_1-1}{4}>0
\qquad(0<\tau\leq\log(3/2)).
\]

This is a lower bound on the positive upper-bound model, not a lower bound on the signed index. It excludes this particular route to a contradiction while leaving other comparisons using (6) open. In particular, positivity of the majorant energy does not prove deconfinement of the original complex integral.
