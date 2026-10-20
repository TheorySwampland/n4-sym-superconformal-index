# Half-interval Weyl reduction of the transmission condition

The upper-detour condition \(D_{\rm s}=0\) has an exact Weyl-function formulation. For real \(0<q<1\), it is an equation \(H_\tau(h)=i\pi\) for a Nevanlinna–Herglotz function. This recovers the strict upper-half-plane location of its nonzero roots and gives a quantitative root bound. The Pick property alone does not exclude the value \(i\pi\), so the central trace-one requirement still needs additional information.

For complex \(q\), the same construction gives a two-parameter positive-kernel identity. It yields a quantitative restriction when both \(\operatorname{Im}h\) and \(\operatorname{Im}\tau\) are positive, but it supplies no new global sector contradiction in the opposite-sign region.

## Half-interval normalization

Use the fixed coordinate of [complex-gap-dissipative-transmission.md](complex-gap-dissipative-transmission.md):

$$
p_\tau(x)=x(1-\tau x),\qquad
w(x)=\frac2{1-x^2},\qquad
\tau=2\left(\frac{1-q}{1+q}\right)^2-1.
$$

Initially let \(-1<\tau<1\). On \(0<x<1\), define \(s_\tau(x,z)\) by

$$
-(p_\tau s_\tau')'=zws_\tau,
\qquad
s_\tau(1,z)=0,\qquad
p_\tau(1)s_\tau'(1,z)=1.
\tag{1}
$$

The vanishing endpoint solution is analytic at \(1\). At zero write

$$
s_\tau(x,z)
=a_\tau(z)\log x+b_\tau(z)+o(1),
\qquad
p_\tau s_\tau'\longrightarrow a_\tau(z).
\tag{2}
$$

Both coefficients are entire in \(z\). A zero of \(a_\tau\) is a solution analytic at zero and vanishing at one. Its Green identity gives

$$
z\int_0^1w|s_\tau|^2\,dx
=\int_0^1p_\tau|s_\tau'|^2\,dx>0.
$$

Thus all such zeros are positive real. In particular \(a_\tau(z)\ne0\) for nonreal \(z\).

Normalize the logarithmic flux to one:

$$
\psi_\tau(x,z)=\frac{s_\tau(x,z)}{a_\tau(z)}
=\log x+m_\tau(z)+o(1),
\qquad
m_\tau(z)=\frac{b_\tau(z)}{a_\tau(z)}.
\tag{3}
$$

The finite part \(m_\tau\) has the opposite sign from the Herglotz convention. Define

$$
M_\tau(z)=-m_\tau(z).
\tag{4}
$$

The Lagrange identity, with the logarithmic divergences canceled at zero, gives

$$
M_\tau(z)-\overline{M_\tau(v)}
=(z-\bar v)
\int_0^1w(x)\psi_\tau(x,z)
\overline{\psi_\tau(x,v)}\,dx.
\tag{5}
$$

In particular,

$$
\boxed{
\operatorname{Im}M_\tau(z)
=\operatorname{Im}z
\int_0^1w|\psi_\tau(x,z)|^2\,dx.
}
\tag{6}
$$

Thus \(M_\tau\) is Herglotz and \(m_\tau\) is anti-Herglotz. This normalization-specific proof is the usual limit-circle Weyl identity; the general framework appears in Eckhardt–Gesztesy–Nichols–Teschl, [Corollary 8.5 and equation (8.19)](https://arxiv.org/pdf/1208.4677). No converse from a unit-modulus central Floquet multiplier to a selfadjoint spectral parameter is used.

## Exact upper-detour equation

On the negative interval set \(t=-x\). Then \(U(t)=V(-t)\) satisfies

$$
-(p_{-\tau}U')'=-h\,wU.
$$

The oriented flux is unchanged: \(p_\tau(x)V'(x)=p_{-\tau}(t)U'(t)\). If the common logarithmic coefficient is normalized to one, the two finite parts are

$$
b_+=m_\tau(h),\qquad b_-=m_{-\tau}(-h).
$$

The prescribed upper detour has \(b_--b_+=i\pi\). Therefore

$$
\boxed{
m_{-\tau}(-h)-m_\tau(h)=i\pi.
}
\tag{7}
$$

Equivalently, put

$$
H_\tau(h)=M_\tau(h)-M_{-\tau}(-h).
\tag{8}
$$

Then \(D_{\rm s}=0\), at nonreal \(h\), is exactly

$$
\boxed{H_\tau(h)=i\pi.}
\tag{9}
$$

Although the second Weyl function is evaluated at \(-h\), the minus sign in (8) makes \(H_\tau\) Herglotz:

$$
\operatorname{Im}H_\tau(h)
=\operatorname{Im}h\,N_\tau(h),
$$

$$
N_\tau(h)=
\int_0^1w\left(
|\psi_\tau(x,h)|^2+
|\psi_{-\tau}(x,-h)|^2
\right)\,dx>0.
\tag{10}
$$

Equation (9) consequently requires \(\operatorname{Im}h>0\). The lower sheet follows by the marked conjugation in [complex-gap-real-marking.md](complex-gap-real-marking.md).

The exact coefficient symmetries are

$$
H_{-\tau}(-h)=-H_\tau(h),
\qquad
H_{\bar\tau}(\bar h)=\overline{H_\tau(h)}.
\tag{11}
$$

Thus an upper-detour transmission root at \((\tau,h)\) is reflected to another such root at \((-\bar\tau,-\bar h)\). This does not preserve the full higher target character in general.

## Canonical determinant relation

The scalar normalization also fixes its relation to the connection columns, with no unspecified factor. The coordinate change preserves the flux

$$
p_\tau V'=hY.
$$

The right endpoint column \(f_1\) has \(Y(1)=1\), so its second component is \(h\,s_\tau(x,h)\). On the left half interval, the column \(f_{-q}\) has second component \(h\,s_{-\tau}(t,-h)\). Hence

$$
\boxed{
D_{\rm r}(q,h)=-a_\tau(h),
\qquad
D_{\rm c}(q,h)=a_{-\tau}(-h).
}
\tag{12}
$$

After upper continuation of the left solution, its right finite part is \(m_{-\tau}(-h)-i\pi\). Taking the determinant with \(f_1\) near zero gives

$$
\boxed{
D_{\rm s}
=hD_{\rm c}D_{\rm r}\,[H_\tau(h)-i\pi].
}
\tag{13}
$$

All factors on the right other than \(H_\tau-i\pi\) are nonzero for nonreal \(h\). Combining (13) with the centered determinant identity in [complex-gap-real-marking.md](complex-gap-real-marking.md) yields

$$
G=D_{\rm s}+\pi i hD_{\rm c}D_{\rm r}
=hD_{\rm c}D_{\rm r}H_\tau(h),
$$

$$
\boxed{
H_\tau(h)^2+\pi^2
=\frac{D_{\rm c}^2-D_{\rm r}^2}
{hD_{\rm c}^2D_{\rm r}^2}.
}
\tag{14}
$$

For real \(\tau\) and \(\operatorname{Im}h>0\), positivity of \(\operatorname{Im}H_\tau\) selects \(+i\pi\) from the two algebraic alternatives. Thus

$$
D_{\rm s}=0
\quad\Longleftrightarrow\quad
D_{\rm r}^2=D_{\rm c}^2
\qquad
(\operatorname{Im}h>0,\ \tau\in(-1,1)).
\tag{15}
$$

The additional modular requirement remains

$$
hD_{\rm c}^2=-\frac1{4\pi^2}.
\tag{16}
$$

Qualitative Herglotz positivity does not impose the magnitude and phase in (16). The separate [canonical-product argument](complex-gap-real-spectral-product.md) uses this extra normalization.

## Quantitative bound from the zero-energy solution

At \(z=0\), the flux-one solution is explicit:

$$
\psi_\tau(x,0)
=\log\left(\frac{x(1-\tau)}{1-\tau x}\right).
$$

Consequently,

$$
A_\tau:=H_\tau(0)
=\log\frac{1+\tau}{1-\tau},
$$

$$
D_\tau:=H_\tau'(0)
=\int_0^1\frac{2}{1-x^2}
\left[
\log^2\left(\frac{x(1-\tau)}{1-\tau x}\right)
+\log^2\left(\frac{x(1+\tau)}{1+\tau x}\right)
\right]dx>0.
\tag{17}
$$

Apply (5) to each half interval with the second spectral parameter zero. Cauchy–Schwarz gives

$$
|H_\tau(h)-A_\tau|^2
\le |h|^2N_\tau(h)D_\tau.
$$

At a transmission root, \(H_\tau(h)=i\pi\) and \(N_\tau(h)=\pi/\operatorname{Im}h\). Therefore

$$
\boxed{
|h|^2\ge
\frac{A_\tau^2+\pi^2}{\pi D_\tau}
\operatorname{Im}h.
}
\tag{18}
$$

This excludes the open disk tangent to the real axis at zero, with center \(i\kappa_\tau/2\) and radius \(\kappa_\tau/2\), where

$$
\kappa_\tau=\frac{A_\tau^2+\pi^2}{\pi D_\tau}.
$$

At the self-dual endpoint \(q_*=3-2\sqrt2\), one has \(\tau=0\), \(A_0=0\), and

$$
D_0=4\int_0^1\frac{\log^2x}{1-x^2}\,dx
=7\zeta(3).
$$

Every purely imaginary transmission root \(h=i\eta\), \(\eta>0\), therefore satisfies

$$
\boxed{\eta\ge\frac{\pi}{7\zeta(3)}.}
\tag{19}
$$

The canonical-product comparison places all nonzero transmission roots at this self-dual point on that imaginary axis. The Weyl argument supplies the explicit lower bound independently of that localization.

## Self-dual Heun characteristic

At \(\tau=0\), the analytic solution \(\phi(0,h)=1\) has equation

$$
\phi''+\frac1x\phi'
-\frac{2h}{x(x-1)(x+1)}\phi=0.
$$

In the [DLMF Heun convention](https://dlmf.nist.gov/31.2.E1), it is

$$
\phi(x,h)=\operatorname{Hl}(-1,2h;0,0,1,0;x).
\tag{20}
$$

The constant Wronskian of \(\phi\) and the endpoint-normalized solution \(s_0\) gives

$$
a_0(h)=\phi(1,h)
=\operatorname{Hl}(-1,2h;0,0,1,0;1).
\tag{21}
$$

This is an exact special-function characteristic, not a hypergeometric reduction. In particular \(t=x^2\), \(\phi(x)=F(t)\), gives

$$
tF''+F'+\frac{h}{2\sqrt t(1-t)}F=0.
$$

The square-root accessory term prevents that substitution from descending to a hypergeometric equation for nonzero \(h\).

Using the canonical product \(a_0(h)=\prod_n(1-h/\alpha_n)\), the imaginary-axis roots in (15) obey the explicit phase equation

$$
\boxed{
\sum_n\arctan\frac{\eta}{\alpha_n}
=\frac{k\pi}{2},
\qquad k=1,2,\ldots.
}
\tag{22}
$$

The summand is positive and increasing in \(\eta\); this provides a directed starting condition for continuation from the lowest transmission root.

## Complex-parameter kernel

Allow \(\tau\) to be complex, continuing the half-interval solutions on a domain with no pole \(1/\tau\) on the path and no zero of the flux coefficient. The full two-parameter Lagrange identity is

$$
\begin{aligned}
M_\tau(h)-\overline{M_\sigma(k)}
={}&(h-\bar k)
\int_0^1w\psi_\tau(x,h)\overline{\psi_\sigma(x,k)}\,dx\\
&+(\tau-\bar\sigma)
\int_0^1x^2\psi_\tau'(x,h)
\overline{\psi_\sigma'(x,k)}\,dx.
\end{aligned}
\tag{23}
$$

The boundary normalization at zero is unchanged because \(p_\tau(x)=x+O(x^2)\). Applying (23) to both terms of (8) gives

$$
H_\tau(h)-\overline{H_\sigma(k)}
=(h-\bar k)\mathcal N+(\tau-\bar\sigma)\mathcal B,
\tag{24}
$$

where \(\mathcal N\) and \(\mathcal B\) are positive Gram kernels formed by the two half-interval solutions with weights \(w\) and \(x^2\), respectively. On the diagonal,

$$
\boxed{
\operatorname{Im}H_\tau(h)
=\operatorname{Im}h\,N
+\operatorname{Im}\tau\,B,
\qquad N>0,\quad B>0.
}
\tag{25}
$$

The flux-zero problem has no eigenvalue when \(\operatorname{Im}h\) and \(\operatorname{Im}\tau\) are both positive, by the same imaginary-part identity. Thus \(H\) is holomorphic and Pick on this product of upper half-planes.

There is a quantitative consequence. Fix a real \(\tau_0\in(-1,1)\), and let \(A_{\tau_0},D_{\tau_0}\) be (17). The derivative norm of the two zero-energy solutions is

$$
E_{\tau_0}
=\int_0^1x^2\left(
|\psi_{\tau_0}'(x,0)|^2+
|\psi_{-\tau_0}'(x,0)|^2
\right)dx
=\frac2{1-\tau_0^2}.
$$

If \(H_\tau(h)=i\pi\), \(v=\operatorname{Im}h>0\), and \(t=\operatorname{Im}\tau>0\), weighted Cauchy–Schwarz in (24) gives

$$
\boxed{
A_{\tau_0}^2+\pi^2
\le
\pi\left[
D_{\tau_0}\frac{|h|^2}{v}
+E_{\tau_0}\frac{|\tau-\tau_0|^2}{t}
\right].
}
\tag{26}
$$

This is a complex-parameter root enclosure. It does not exclude all candidate matches.

At a transmission root, (25) is exactly

$$
\pi=\operatorname{Im}h\,N+\operatorname{Im}\tau\,B.
$$

For \(\operatorname{Im}\tau\le0\), it forces \(\operatorname{Im}h>0\), reproducing the existing upper-\(q\) transmission constraint. When the two imaginary parts have opposite signs, the right side of (25) is indefinite; the Herglotz argument gives no further sign for a rotated spectral parameter. The positive-kernel formulation therefore adds a normalized Weyl representation and the bounds (18), (19), and (26), while leaving the complex-\(q\) exclusion to an additional argument.
