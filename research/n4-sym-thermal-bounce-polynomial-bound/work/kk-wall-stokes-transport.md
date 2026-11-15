# Ordered transport at the momentum wall

## Source input and its domain

[Jia–Rangamani, arXiv:2611.13261v1, equations (12.3)–(12.6)](https://arxiv.org/html/2611.13261v1#S12.SS1) gives the planar four-dimensional transport matrix for real $0<v<1$ and lateral frequency phases $0^\pm$. With $U,L$ the upper and lower unitriangular matrices,

\[
K_+=L(iX_{A+}^{-1})U(-iS_+),
\qquad
S_+=\frac{X_{B+}^{-1}+e^{-\beta\omega}X_{A+}}
{1-e^{-\beta\omega}}.
\tag{1}
\]

Here $A=\{0,u_+\}$ and $B=\{0,u_-\}$ are the boundary-to-turning-point cycles in $u=2/(1+r^2)$. The upper factor resums alternating horizon spirals; the lower factor is the final nonspiralling crossing. Appendix B supplies the leading imaginary-$v$ action, but does not extend this ordered matrix to $(\arg\omega,v)=(\pi/4,-is)$.

The source's planar wall mutation, equation (13.13), is

\[
\frac{X_A^-}{X_A^+}
=\frac{(1+X_{B'}^{-1})^2}
{(1+e^{i\pi\nu}X_B^{-1})(1+e^{-i\pi\nu}X_B^{-1})}
\tag{2}
\]

at its displayed $-\pi/4$ wall. The singularity cycle is $B'=\{u_+,2\}$; the boundary index is $\nu=\Delta-2$. Thus a wall crossing need not be represented by a single simple-zero factor. The source's core analysis treats general momentum phase after the correlated scaling, which is a different limit from fixed nonzero $s$.

## Cycle label on clockwise imaginary momentum

The following is direct continuation of the displayed turning-point formula. In the planar case,

\[
u_\pm=2(1-v^2)\pm2iv\sqrt{1-v^2},
\qquad
r_A^2=-\frac{iv}{\sqrt{1-v^2}},
\qquad r_B^2=\frac{iv}{\sqrt{1-v^2}}.
\tag{3}
\]

Continue $v$ clockwise from the positive real axis to $-is$, preserving the square root that is positive at real $0<v<1$. Define

\[
a=\frac{s}{\sqrt{1+s^2}},\qquad r_t=\sqrt a.
\]

Then

\[
u_A=2(1+s^2)+2s\sqrt{1+s^2}>2,
\qquad
u_B=2(1+s^2)-2s\sqrt{1+s^2}\in(1,2),
\]

\[
\boxed{r_A=-ir_t,\qquad r_B=+r_t.}
\tag{4}
\]

The branch in (4) is fixed by the clockwise continuation: $r_A^2$ reaches the negative real axis through its lower half-plane. Consequently the positive-real-turning-point action belongs to source label $B$, not source label $A$, on this path. Interchanging labels after reaching imaginary momentum would alter which cycle appears in the final lower-triangular factor in (1).

## Horizon period orientation

In horizon units put

\[
f(r)=1-r^{-4},\qquad F(r)=r^2-r^{-2},
\qquad
\lambda_s(r)=\frac{\sqrt{1+s^2f(r)}}{F(r)}\,dr.
\tag{5}
\]

The inherited sheet has $\sqrt{1+s^2f}=1$ at every transported horizon. Therefore

\[
\operatorname{Res}_{r=-i}\lambda_s
=\frac1{F'(-i)}=\frac i4.
\tag{6}
\]

A counterclockwise loop around $r=-i$ has period $-\pi/2$; a clockwise loop has $+\pi/2$. The boundary-to-turning-point closed cycle contains two open legs on opposite sheets, so adding the latter detour produces a $+\pi$ action shift.

This also fixes a potential square-root ambiguity in the projected coordinate $q=r^2$. On the continued lower sheet at $q=-1$, $\sqrt q=-i$ and
$\sqrt{(1+s^2)q^2-s^2}=-1$, because the latter equals $r^2\sqrt{1+s^2f}$. Using its principal value $+1$ would reverse (6).

If $\mathcal A_B(s)=\mathcal A_0+\Delta(s)$ is the positive-turning-point action, with $\mathcal A_0=\pi(1+i)/2$, the rotated representative has action $i\mathcal A_B(s)$. The clockwise horizon adjustment therefore yields the same-bounce representative

\[
i\mathcal A_B(s)+\pi
=\mathcal A_0+i\Delta(s).
\tag{7}
\]

Equation (7) is a homology and orientation statement. It does not determine the coefficient of that representative in the exact ordered transport.

## Why the two action gaps do not yet fix the multiplier

There is a direct algebraic obstruction to reading a sum of two bounce weights from (1). Its inverse has

\[
(K_+^{-1})_{21}=-iX_{A+}^{-1},\qquad
(K_+^{-1})_{22}=1.
\tag{8}
\]

Consequently the retarded boundary quotient extracted from that chamber is

\[
\frac{1+e^{i\pi\nu}X_{A+}^{-1}}
{1+e^{-i\pi\nu}X_{A+}^{-1}},
\tag{9}
\]

apart from its boundary normalization. The explicit spiral combination $S_+$, and hence its separate $B$ term, drops out of the ingoing quotient. A second exponential can still enter through the continued quantum symbol $X_A$, the boundary normalization and their Stokes mutations. It cannot be inserted by replacing the final symbol with $X_A^{-1}+X_B^{-1}$ without that calculation.

For a general continued $SL(2)$ transport matrix the same quotient is more conveniently expressed through

\[
Z=i\frac{K_{21}}{K_{11}},\qquad
\frac{1-e^{i\pi\nu}Z}{1-e^{-i\pi\nu}Z}.
\tag{9a}
\]

This follows from $(K^{-1})_{21}=-K_{21}$ and $(K^{-1})_{22}=K_{11}$. In (1), $Z=-X_{A+}^{-1}$. The object to transport to the target chamber is this ratio together with its boundary Frobenius normalization, not either raw entry or an isolated spiral summand.

At $\omega=We^{i\pi/4}$, the two candidate action differences in (7) do have equal strictly suppressive absolute weights when $\Delta(s)>0$:

\[
|e^{i\omega\Delta(s)}|
=|e^{i\omega i\Delta(s)}|
=e^{-W\Delta(s)/\sqrt2}.
\tag{10}
\]

Their relative phases are opposite. This is useful geometric information, but it does not bound the coefficient functions, quantum periods or denominators generated by the required ordered mutations. In particular, at the target's resonant value $\nu=1$, the two denominator factors in (2) become $(1-X_B^{-1})^2$ before the resonant correlator limit. Uniform separation from those zeros cannot be inferred from (10) for a differently labelled classical representative.

The precise missing source-to-target step is to continue the boundary-normalized basis and its distinguished cycle from a known lateral chamber along the actual coupled $(\omega,k)$ path, recording the ordered Stokes mutations and the associated boundary normalization. The resulting symbol must then be bounded uniformly as $s\to0$, through fixed positive $s$, and toward the large-$s$ region. The existing correlated core connection handles a different limiting scale and does not by itself supply that fixed-ratio mutation map.

No contradiction with the suppressive action geometry is found. The outcome is an explicit label and horizon-orientation dictionary, together with the uncomputed ordered-transport link that prevents promoting those action gaps alone to a global one-bounce estimate.
