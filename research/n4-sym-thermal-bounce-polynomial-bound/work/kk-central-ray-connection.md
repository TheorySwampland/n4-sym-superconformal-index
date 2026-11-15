# Central-ray connection identity

The subsequent [open horizon quotient](kk-open-horizon-quotient.md) controls the actual classical incoming remainder and its fixed derivatives. The [passive tail estimate](kk-passive-tail-envelope.md) gives frequency-uniform integrability of the exact reflection-odd response. The identities below are their starting normalization; their then-open numerator estimate is advanced by those notes, while selected-core identification and effective-order transfer remain open.

## Result

At the exact canonical wall

\[
\omega=e^{i\pi/4}W,\qquad k=e^{-i\pi/4}K,
\qquad W>0,\quad K\geq0,
\]

the full classical retarded column admits an exact decomposition using the positive central-ray Frobenius source and physical-horizon Wronskians. In the central real boundary basis, write

\[
f_0=aS+bN,\qquad h=AS+BN,
\qquad a>0,\quad a,b\in\mathbb R,
\]

where $f_0(0)=1$ is the regular origin solution and $h$ is the physical incoming horizon solution continued through the outer fourth quadrant. If

\[
D=\mathscr W(f_0,h),\qquad
\mathscr W(u,v)=x(1+x^4)(uv'-u'v),
\]

then

\[
\boxed{
h=\frac Aaf_0-\frac{D}{2a}N,
\qquad
\frac BA=\frac ba-\frac{D}{2aA}.
}
\tag{1}
\]

The only source denominators in (1) are the positive central source $a$ and the actual physical-horizon source $A$. No unit-modulus compact Voros denominator occurs. This is an identity for the full incoming column. It does not identify either summand with a pure one-bounce transseries sector.

The positive Sturm comparison and lower bound for $a$ are recorded in [kk-central-ray-source.md](kk-central-ray-source.md). The identity here uses that result without interpreting the auxiliary positive problem as a physical thermal state.

## Central real equation and weighted Wronskian

Put $c=e^{-i\pi/4}$ and $r=cx$. The actual dimension-three classical radial equation becomes

\[
-\frac d{dx}\left[x(1+x^4)\frac{d\psi}{dx}\right]
+\left[K^2x+\frac{W^2x^5}{1+x^4}-3x^3\right]\psi=0.
\tag{2}
\]

All coefficients are real on $x>0$. The weighted Wronskian $\mathscr W$ is constant. Choose real boundary solutions

\[
S(x)=x^{-1}-\frac{W^2+K^2}{2}x^{-3}\log x+\cdots,
\qquad N(x)=x^{-3}+\cdots,
\tag{3}
\]

with zero finite $x^{-3}$ coefficient in $S$. The subleading logarithm is the actual boundary resonance, and

\[
\mathscr W(S,N)=-2.
\tag{4}
\]

The regular origin solution is real and has $f_0=aS+bN$. The central comparison gives $a>0$; its quantitative lower bound can be retained in (1).

For an arbitrary solution $h=AS+BN$, equation (4) gives

\[
D=\mathscr W(f_0,h)=-2(aB-bA).
\tag{5}
\]

Solving (5) proves both parts of (1). This argument is exact and does not use WKB period expansions or a factorization into Stokes matrices.

## The actual reflected horizon solution

Define the antilinear involution

\[
h^\sharp(r)=\overline{h(-i\overline r)}.
\tag{6}
\]

It fixes the central ray pointwise and is ordinary complex conjugation of the solution of (2). It therefore solves the same fixed-parameter equation. It maps the physical horizon $r=1$ to the adjacent complex horizon $r=-i$.

If $h$ is normalized as the incoming mode $(r-1)^{-i\omega/4}$, then $h^\sharp$ has local exponent

\[
\frac{i\overline\omega}{4}=\frac\omega4
\]

at $r=-i$, since $\overline\omega=-i\omega$ at the wall. This is the corresponding recessive complex-horizon mode. Its multiplicative phase is fixed by (6), rather than reset independently at the second horizon. Continuing to the central ray without winding sends its horizon detour to the right of $-i$, as required by the open contour in [kk-paired-bounce-period.md](kk-paired-bounce-period.md).

Because $S,N,f_0$ are real on that ray,

\[
A^\sharp=\overline A,\quad
B^\sharp=\overline B,\quad
D^\sharp=\overline D.
\tag{7}
\]

The two actual horizon columns therefore obey the exact Plücker identity

\[
\boxed{
\mathscr W(h,h^\sharp)
=\frac{A D^\sharp-A^\sharp D}{a},
\qquad
\frac BA-\frac{B^\sharp}{A^\sharp}
=\frac{\mathscr W(h,h^\sharp)}{2AA^\sharp}.
}
\tag{8}
\]

The second formula uses $\mathscr W(h,h^\sharp)=2(B A^\sharp-A B^\sharp)$. These are relations for the actual adjacent-horizon solutions, rather than an arbitrary square root of an origin monodromy matrix.

One can also express the outgoing coefficient directly. Let $h_{\rm out}$ be the physical-horizon partner with leading term $(r-1)^{i\omega/4}$ in the same normalization. In the original radial variable, $P_r=r^5-r$ gives

\[
P_r\operatorname{Wr}_r(h,h_{\rm out})=2i\omega.
\]

The rotation satisfies $P_r\operatorname{Wr}_r=-\mathscr W$, so if $h^\sharp=C_{\rm in}h+C_{\rm out}h_{\rm out}$,

\[
\boxed{
C_{\rm out}=
\frac{\mathscr W(h,h^\sharp)}{-2i\omega}
=\frac{A D^\sharp-A^\sharp D}{-2i\omega a}.
}
\tag{9}
\]

Only the known horizon Wronskian and the positive source $a$ divide this expression. Estimating its numerator remains a dynamical connection problem.

## Boundary resonance and the standard radial ratio

The relation to the standard $r$-basis includes a contact term. Let

\[
L=\frac{\omega^2-k^2}{2}
=\frac i2(W^2+K^2),
\]

and choose

\[
S_r=r^{-1}+Lr^{-3}\log r+\cdots,
\qquad N_r=r^{-3}+\cdots,
\tag{10}
\]

again with zero finite $r^{-3}$ coefficient in the source solution. Use the inherited $\log c=-i\pi/4$. The central real basis is exactly

\[
S=c(S_r-L\log c\,N_r),\qquad N=c^3N_r.
\tag{11}
\]

Indeed, substituting $r=cx$ makes the logarithmic coefficient $Lc^{-2}=-(W^2+K^2)/2$ and removes the finite imaginary constant. For $h=A_rS_r+B_rN_r=AS+BN$, equation (11) gives

\[
A=c^{-1}A_r,\qquad
B=c^{-3}(B_r+A_rL\log c).
\]

Thus the two source-response ratios are related by

\[
\boxed{
m_r:=\frac{B_r}{A_r}
=-i\frac BA+\frac{i\pi L}{4}
=-i\frac BA-\frac\pi8(W^2+K^2).
}
\tag{12}
\]

The last term is a fixed contact polynomial. It carries no bounce singularity, but retaining it prevents a spurious phase mismatch in the full retarded column. Other consistent local subtraction conventions shift the source basis and both ratios by the corresponding polynomial; (1) and (8) continue to hold in the transformed basis.

## Exact reflection-odd response

The central reflection also defines an exact projection of the full response. In the displayed subtraction convention, the unit-normalized retarded coefficient is $G_R=-2\kappa_3m_r$, with $\kappa_3=\pi^2/4$. Equation (12) gives

\[
G_R[h]=\frac{i\pi^2}{2}m_c+\frac{\pi^3}{16}(W^2+K^2),
\qquad m_c=B/A.
\tag{13}
\]

Define $G_R[h^\sharp]$ by the same boundary functional on the reflected adjacent-horizon solution. Its central ratio is $\overline{m_c}$; it is not being identified with a second physical thermal state. The reflection-odd half-difference is therefore

\[
\boxed{\begin{aligned}
\mathcal G_{\rm odd}
&=\frac{G_R[h]-G_R[h^\sharp]}2\\
&=\operatorname{Re}G_R[h]-\frac{\pi^3}{16}(W^2+K^2)
=-\frac{\pi^2}{2}\operatorname{Im}m_c\\
&=\frac{i\pi^2}{8}\frac{\mathscr W(h,h^\sharp)}{|A|^2}.
\end{aligned}}
\tag{14}
\]

The exact real central comparison $b/a$ cancels from this expression. Any real local formal parametrix for the central equation cancels for the same reason. Thus (14) supplies an exact way to retain the part invisible to that real comparison without subtracting a guessed asymptotic series. Common local contact conventions must be transported with (13); their positive-time inverse transform remains unaffected.

Equation (14) still contains every global contribution to the indicated horizon-pair difference. It is not by itself a projection onto the single future-bounce exponential. A bound for its numerator or a separation of its leading exponential remains necessary. In particular, no exponential upper bound follows merely from the cancellation of the real formal terms.

## What this representation does and does not close

The central comparison supplies an actual zero-free source factor in (1), (8) and (9). The physical-horizon source $A$ can be treated by the separate exterior matching construction. Thus an estimate can be formulated directly in terms of genuine Frobenius and horizon Wronskians, avoiding a bound on each intermediate mutation denominator such as $1+X$ when $|X|=1$.

The remaining quantity is not removed by this change of representation. The numerator $D$, its reflected partner and the central response $b/a$ must be estimated with the boundary normalization intact. The difference in (1) can involve cancellation of large terms, and $D$ is not automatically an exponentially small one-bounce numerator. Isolating that sector still requires a matched asymptotic argument or an exact connection identity separating its perturbative part.

The antilinear construction is stated at the exact wall. The central source itself has a zero-free analytic neighborhood by the accretive determinant estimate in [kk-central-ray-source.md](kk-central-ray-source.md); analytic control of the connection numerator in that neighborhood remains additional. The identities are classical and do not assume that the finite-$\Gamma$ singular effective equation has the same positive central comparison or regular-singular origin. No all-order or finite-rank thermal bound follows here.
