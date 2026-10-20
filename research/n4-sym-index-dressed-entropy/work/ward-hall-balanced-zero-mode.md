# Hall zero mode at complex parameter

Date: 2026-10-20. The Hall zero mode has native Hall operator norm at most $(1-\sqrt U)^{-1}\exp(\pi\sqrt{d/6})$ in degree $d$, uniformly for $|u|\leq U<1$. Thus the square-root-in-degree exponent can be chosen independently of the radius. A separate power-sum diagonal similarity also gives a balanced Bernstein-vertex proof of degree-subexponential control. These are unrestricted complex-parameter estimates for one zero mode. They do not establish such a bound for the complete Ward operator, because its functional calculus involves powers of the same zero mode.

## Balanced similarity

Use the Hall-orthonormal power-sum basis $p_\lambda/\sqrt{z_\lambda}$ and the width-conjugated zero mode from [the width reduction](ward-hall-width.md):

$$
D_u=[z^0]\exp\!\left(\sum_{m\geq1}\frac{p_mz^m}{m}\right)
\exp\!\left(-\sum_{m\geq1}(1-u^m)z^{-m}\partial_{p_m}\right).
\tag{1}
$$

For $|u|<1$, choose the holomorphic square root

$$
s_m(u)=\sqrt{1-u^m},
\qquad s_m(0)=1,
$$

and define the invertible degree-preserving similarity

$$
S_up_\lambda
=\prod_{m\geq1}s_m(u)^{m_m(\lambda)}p_\lambda.
\tag{2}
$$

Conjugation sends $p_m$ to $s_mp_m$ and $\partial_{p_m}$ to $s_m^{-1}\partial_{p_m}$. Hence

$$
\widetilde D_u=S_uD_uS_u^{-1}
=[z^0]\exp\!\left(\sum_{m\geq1}s_m\frac{p_mz^m}{m}\right)
\exp\!\left(-\sum_{m\geq1}s_mz^{-m}\partial_{p_m}\right).
\tag{3}
$$

The character operator $\Psi_\mu$ is diagonal in the power-sum basis, so it commutes with $S_u$. Thus this similarity preserves every contracted trace of a polynomial in $D_u$.

No self-adjointness is asserted. Even at real $0<u<1$, the two degree-two off-diagonal matrix entries have opposite signs. The real-parameter contraction supplied by an oscillator attenuator is a different statement from self-adjointness.

## Bernstein perturbation

Put

$$
\delta_m(u)=s_m(u)-1,
\qquad
c(u)=\sum_{m\geq1}\frac{|\delta_m(u)|}{m}.
\tag{4}
$$

The chosen square root has positive real part. Therefore

$$
|\delta_m(u)|
=\frac{|u|^m}{|1+\sqrt{1-u^m}|}
\leq |u|^m,
\qquad
c(u)\leq-\log(1-|u|).
\tag{5}
$$

Let

$$
\begin{aligned}
\mathcal B(z)
&=\exp\!\left(\sum_{m\geq1}\frac{p_mz^m}{m}\right)
\exp\!\left(-\sum_{m\geq1}z^{-m}\partial_{p_m}\right)
=\sum_{n\in\mathbb Z}B_nz^n,\\
E_+(z)
&=\exp\!\left(\sum_{m\geq1}\delta_m\frac{p_mz^m}{m}\right)
=\sum_{r\geq0}A_rz^r,\\
E_-(z)
&=\exp\!\left(-\sum_{m\geq1}\delta_mz^{-m}\partial_{p_m}\right)
=\sum_{r\geq0}C_rz^{-r}.
\end{aligned}
\tag{6}
$$

Normal ordering, without commuting any creation factor through an annihilation factor, gives

$$
\widetilde D_u=[z^0]E_+(z)\mathcal B(z)E_-(z).
\tag{7}
$$

Every Bernstein mode $B_n$ maps a Schur basis vector to zero or one signed Schur basis vector, and the nonzero map is injective. Indeed, in its target partition the inserted row is characterized uniquely by $\beta_i-i=n-1$, since the sequence $\beta_i-i$ is strictly decreasing. Consequently each degree block of $B_n$ has operator norm at most one.

On the degree-$d$ space, (7) is the finite operator identity

$$
\widetilde D_u\big|_d
=\sum_{0\leq r,t\leq d}
A_r\,B_{t-r}\,C_t.
\tag{8}
$$

Here $C_t$ lowers the degree from $d$ to $d-t$, $B_{t-r}$ sends it to $d-r$, and $A_r$ returns it to $d$. Terms with an intermediate negative degree vanish.

## Energy bound

Write the oscillator operators as

$$
a_m^\dagger=\frac{p_m}{\sqrt m},
\qquad
a_m=\sqrt m\,\partial_{p_m}.
$$

Let $\mathcal H_{\leq d}$ be the sum of Hall spaces of degree at most $d$, and compress creation and annihilation operators to this space. Both have norm at most $\sqrt{d/m}$:

$$
\|a_m\|_{\mathcal H_{\leq d}\to\mathcal H_{\leq d}}
\leq\sqrt{\frac dm},
\qquad
\|P_{\leq d}a_m^\dagger P_{\leq d}\|
\leq\sqrt{\frac dm}.
\tag{9}
$$

For creation, an occupation state that remains inside the cutoff after the creation has occupation at most $\lfloor d/m\rfloor-1$ before it. For annihilation, the initial occupation is at most $\lfloor d/m\rfloor$. Thus each mode in the exponent of either perturbing factor has norm at most $|\delta_m|\sqrt d/m$.

Expand each exponential into products of modes, retain its homogeneous degree, and apply the triangle inequality to each product. A monotone sequence of creation steps with final degree at most $d$ never crosses the cutoff; the same holds for annihilation. Summing the resulting homogeneous operator norm bounds therefore gives

$$
\begin{aligned}
\sum_{r=0}^d
\|A_r:\mathcal H_{d-r}\to\mathcal H_d\|
&\leq \exp(c(u)\sqrt d),\\
\sum_{t=0}^d
\|C_t:\mathcal H_d\to\mathcal H_{d-t}\|
&\leq \exp(c(u)\sqrt d).
\end{aligned}
\tag{10}
$$

Apply (10) and $\|B_n\|\leq1$ to (8). This proves

$$
\boxed{
\|\widetilde D_u|_d\|
\leq \exp(2c(u)\sqrt d)
\leq \exp\!\left(2\sqrt d\log\frac1{1-U}\right),
\qquad |u|\leq U<1.
}
\tag{11}
$$

The bound includes $u=0$, where the perturbations disappear and $\widetilde D_0=B_0$ is a signed partial permutation.

## Native Hall strengthening

The similarity is not essential for a one-step estimate. The original Bernstein expansion is

$$
D_u=\sum_{r\geq0}B_rH_r(u),
\qquad
\sum_{r\geq0}H_r(u)z^r
=\exp\!\left(\sum_{m\geq1}(uz)^m\partial_{p_m}\right),
\qquad H_r(u)=u^rh_r^\perp.
\tag{12}
$$

Only $0\leq r\leq d$ acts nontrivially on degree $d$. To estimate all homogeneous annihilation terms, use the energy operator

$$
\mathsf E=\sum_{m\geq1}m\,a_m^\dagger a_m.
$$

For a vector $v\in\mathcal H_{\leq d}$, weighted Cauchy–Schwarz gives

$$
\begin{aligned}
\left\|\sum_{m\geq1}(uz)^m\partial_{p_m}v\right\|
&=\left\|\sum_{m\geq1}\frac{(uz)^m}{\sqrt m}a_mv\right\|\\
&\leq
\left(\sum_{m\geq1}\frac{|uz|^{2m}}{m^2}\right)^{1/2}
\left(\sum_{m\geq1}m\|a_mv\|^2\right)^{1/2}\\
&\leq\sqrt{d\,\operatorname{Li}_2(|uz|^2)}\,\|v\|,
\qquad |uz|<1.
\end{aligned}
\tag{13}
$$

Consequently the exponential in (12), acting on $\mathcal H_{\leq d}$, has norm at most $\exp(\sqrt{d\,\operatorname{Li}_2(U^2R^2)})$ on $|z|=R$ whenever $1<R<U^{-1}$. The operator-valued Cauchy estimate and $\|B_r\|\leq1$ then imply

$$
\begin{aligned}
\|D_u|_d\|
&\leq\sum_{r=0}^d\|H_r(u)|_d\|\\
&\leq
\frac1{1-R^{-1}}
\exp\!\left(\sqrt{d\,\operatorname{Li}_2(U^2R^2)}\right).
\end{aligned}
\tag{14}
$$

For $0<U<1$, choose $R=U^{-1/2}$. This yields the stronger native Hall bound

$$
\boxed{
\|D_u|_d\|
\leq\frac{\exp(\sqrt{d\,\operatorname{Li}_2(U)})}{1-\sqrt U}
\leq\frac{\exp(\pi\sqrt{d/6})}{1-\sqrt U},
\qquad |u|\leq U<1.
}
\tag{15}
$$

At $U=0$, use $\|D_0\|\leq1$ directly, agreeing with the limit of the first bound in (15). The degree-independent prefactor is allowed to diverge as $U\uparrow1$; the square-root-in-degree exponent in the second bound does not depend on $U$.

## Character consequence and remaining gap

In degree $d$, the power-sum character operator has norm

$$
\|\Psi_\mu\|
=\max_{\lambda\vdash d}|\chi^\mu(\lambda)|
=f^\mu.
$$

Since the degree-$d$ space has dimension $p(d)$, (15) gives

$$
\left|\operatorname{Tr}(\Psi_\mu D_u)\right|
\leq\frac{p(d)f^\mu}{1-\sqrt U}
\exp\!\left(\sqrt{d\,\operatorname{Li}_2(U)}\right),
\qquad |u|\leq U<1.
\tag{16}
$$

The single-step Schur-entry contraction already gives a stronger bound for the off-diagonal part by another argument. The operator estimates (11) and (15) show that degree-subexponential control is available at genuinely complex parameter, both in the balanced frame and in the native Hall norm.

For the complete Ward function, bounding each factor of $\widetilde D_u^j$ separately would give $\exp(2jc(u)\sqrt d)$, and using (15) separately for each factor has the same dependence on $j$ in its exponent. Its scalar coefficients do not by themselves justify removing this dependence on $j$. Thus neither a full Ward bound of size $\exp(C(U)\sqrt d)$ nor the desired radius-independent exponential character-tail bound follows from these one-step bounds.

This distinction also avoids the previous metric obstruction: the similarity (2) is allowed to have a degree-exponential condition number, and the argument does not make the Ward operator self-adjoint or bound isolated spectral projectors.
