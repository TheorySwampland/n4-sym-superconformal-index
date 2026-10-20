# A transmission energy identity for the higher sheet

Date: 2026-10-20. On the real slice \(0<q<1\), the first remaining sheet condition \(D_{\rm s}=0\) is a singular transmission eigenproblem with a strictly positive imaginary boundary term. It forces \(\operatorname{Im}h>0\). The reflected second sheet therefore forces \(\operatorname{Im}h<0\). A fixed-interval version also gives a limited complex-\(q\) extension, but not the second sector inequality needed for a new global exclusion.

The conventions are the corrected [upper-stem value-space convention](complex-gap-sheet-braid.md): \(DCBA=I\), \(P=CB\), and

$$
4\pi^2hD_{\rm c}^2+1=0,\qquad
\begin{cases}
D_{\rm s}=0,&n\equiv1\pmod3,\\
D_{\rm r}+2\pi iD_{\rm c}D_{\rm s}=0,
&n\equiv2\pmod3.
\end{cases}
\tag{1}
$$

The transmission theorem itself applies to every nonzero-\(h\) zero of \(D_{\rm s}\), whether or not the central trace condition in (1) holds. The derivation awaits independent review.

## Joined real interval

Suppose \(0<q<1\), \(h\ne0\), and \(D_{\rm s}(q,h)=0\). There is a nonzero horizontal column \((Y,V)^{\mathsf T}\) analytic at both \(u=-q\) and \(u=1\), with continuation through an upper semicircle around \(u=q\). Its second component vanishes at both endpoints, because both analytic endpoint lines are \(\mathbb C e_1\).

The connection equations give

$$
V'=hF_2Y,\qquad Y'=F_1V.
$$

Set

$$
p(u)=\frac1{F_2(u)}
=\frac{(u-q)(u+1)}{1+q},
\qquad
w(u)=-F_1(u)
=\frac{1+q}{(1-u)(u+q)}.
$$

Then

$$
-(pV')'=h\,wV,\qquad
-q<u<q\ \text{or}\ q<u<1,
\tag{2}
$$

with \(w>0\) throughout the two intervals. The coefficient \(p\) changes sign at the internal logarithmic singularity \(q\); its derivative there is exactly one.

Near \(q\), write the two real-side expansions as

$$
V(u)=c\log|u-q|+b_\pm+o(1),
\qquad
pV'\longrightarrow c=hY(q).
\tag{3}
$$

The upper detour fixes the finite-part jump

$$
b_--b_+=i\pi c.
\tag{4}
$$

It follows from \(\log(u-q)=\log|u-q|+i\pi\) on the left bank and the real logarithm on the right bank. The analytic coefficient of the logarithm has value \(c\) at the pole; its higher terms do not affect (4).

Multiply (2) by \(\overline V\), integrate on \((-q,q-\epsilon)\) and \((q+\epsilon,1)\), and add. The outer endpoint terms vanish. The two internal boundary terms have limiting imaginary part

$$
\operatorname{Im}\left[
\overline V(q+\epsilon)pV'(q+\epsilon)
-\overline V(q-\epsilon)pV'(q-\epsilon)
\right]
\longrightarrow\pi|c|^2.
$$

Each truncated derivative integral has real coefficients, so it contributes no imaginary part. The weighted norm converges: \(V\) vanishes linearly at the two outer endpoints and grows only logarithmically at the internal point. Therefore

$$
\boxed{
\operatorname{Im}h
\int_{-q}^{1}w(u)|V(u)|^2\,du
=\pi|c|^2.}
\tag{5}
$$

The right side is strictly positive. If \(c=0\), the solution would be analytic at \(q\) as well as at \(-q,1\). Three local unipotents would then share its fixed line; the sphere relation makes the fourth preserve that line too. This contradicts the [irreducibility of every \(h\ne0\) connection](complex-gap-canonical-extension.md#irreducibility).

Consequently

$$
\boxed{
0<q<1,\quad h\ne0,\quad D_{\rm s}(q,h)=0
\quad\Longrightarrow\quad \operatorname{Im}h>0.}
\tag{6}
$$

The [marked reflection identity](complex-gap-real-marking.md) exchanges the two conditions in (1) on the central trace-one locus. Hence actual higher-sheet matches at real \(q\) obey

$$
\boxed{
n\equiv1\pmod3:\ \operatorname{Im}h>0,
\qquad
n\equiv2\pmod3:\ \operatorname{Im}h<0.}
\tag{7}
$$

Together with fixed-\(q\) uniqueness, any such matches can only form one distinct conjugate pair. Equation (7) does not assert that this pair exists.

## Fixed-interval form

There is an exact coordinate that retains the transmission point while making the weight independent of \(q\). Define

$$
\tau=2\left(\frac{1-q}{1+q}\right)^2-1,
\qquad
u(x)=
\frac{q(3-q)x+q(1+q)}
{(3q-1)x+1+q},
\qquad -1\le x\le1.
\tag{8}
$$

It sends \((-1,0,1)\) to \((-q,q,1)\). Direct substitution gives

$$
\frac{p(u(x))}{u'(x)}=x(1-\tau x),
\qquad
w(u(x))u'(x)=\frac2{1-x^2}.
\tag{9}
$$

For \(q\in\mathcal Q\), this path and its upper detour at zero continue the real reference path without another pole crossing. For nonreal \(q\), both its Möbius denominator zero and the fourth singularity \(x=1/\tau\) are off the real integration interval. For \(0<q<1\), one has \(-1<\tau<1\), so the same assertion holds. The connection therefore becomes

$$
-\frac{d}{dx}\left[x(1-\tau x)V'(x)\right]
=\frac{2h}{1-x^2}V(x),
\qquad V(-1)=V(1)=0,
\tag{10}
$$

with the same finite-part jump \(b_--b_+=i\pi c\) at zero.

The full Green identity can be written

$$
\boxed{
hN=A-\tau B+i\pi|c|^2,}
\tag{11}
$$

where

$$
N=\int_{-1}^1\frac{2|V|^2}{1-x^2}\,dx>0,\qquad
B=\int_{-1}^1x^2|V'|^2\,dx>0,
$$
$$
A=\operatorname{PV}\int_{-1}^1x|V'|^2\,dx\in\mathbb R.
$$

The principal value in \(A\) cancels the leading odd term \(|c|^2/x\); the remaining terms are integrable. In particular,

$$
\boxed{\operatorname{Im}h\,N
=-\operatorname{Im}\tau\,B+\pi|c|^2.}
\tag{12}
$$

Within \(\mathcal Q\), the sign of \(\operatorname{Im}\tau\) is opposite to the sign of \(\operatorname{Im}q\). Thus every nonzero-\(h\) zero of \(D_{\rm s}\) with \(\operatorname{Im}q\ge0\) has \(\operatorname{Im}h>0\). By marked reflection, a second-class match with \(\operatorname{Im}q\le0\) has \(\operatorname{Im}h<0\). These are only one-sided parameter constraints.

The real term \(A\) in (11) is indefinite. The identity supplies no fixed sign for \(\operatorname{Im}[h/(1-m)]\), where \(m=((1-q)/(1+q))^2\), and therefore does not give the second sign contradiction used in the first-strip coercivity proof. The central trace-one condition remains an additional, unresolved requirement for the two higher classes.

## Central-circle reality check

For real \(0<q<1\), the central circle \(u=\sqrt q\,e^{it}\) gives

$$
Y'=g(t)V,\qquad V'=h\,\overline{g(t)}Y,
\qquad
g(t)=-\frac{i}{k-ib\sin t},
$$
$$
k=\frac{1-q}{1+q}>0,\qquad
b=\frac{2\sqrt q}{1+q}>0.
\tag{13}
$$

There is a useful implication in one direction. If \(h=-\lambda^2\), with real \(\lambda\ne0\), the scaled vector \(U=(\lambda Y,V)^{\mathsf T}\) satisfies

$$
U'=\lambda J_gU,\qquad
J_g=\begin{pmatrix}0&g\\-\overline g&0\end{pmatrix},
\qquad J_g^*=-J_g.
\tag{14}
$$

Its monodromy is unitary, so its central trace lies in \([-2,2]\). This does not prove the converse that a unit-modulus Floquet multiplier forces \(h\) to be negative real.

Indeed, multiplying (14) by \(i\) gives a generalized selfadjoint pencil with Hermitian weight \(iJ_g\), whose pointwise eigenvalues are \(\pm|g|\). The weight is indefinite. Alternatively, write \(g=|g|e^{i\varphi}\) and remove its phase by a diagonal unitary gauge. The resulting equation contains

$$
U'=\lambda|g|J_0U-\frac{i\varphi'}2\sigma_3U,
\qquad
J_0=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

Multiplication by \(-J_0\) produces a potential term proportional to \(iJ_0\sigma_3\), which is anti-Hermitian rather than Hermitian. Here \(\varphi'\) is nonzero for a nondegenerate gap. Thus this gauge does not turn the unitary Floquet condition into a positive-weight selfadjoint spectral problem.

This direct check supplies no second sign contradiction with (7). The clean conclusions of this batch are the transmission half-plane constraints, the marked conjugate pairing and real-\(h\) trace bound, and the isolated, unique-at-fixed-\(q\) character matching. The two nonreal matching classes remain unresolved.
