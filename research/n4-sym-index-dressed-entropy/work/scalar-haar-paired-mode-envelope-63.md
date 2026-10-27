# Explicit paired-mode envelope for the physical Haar bound

Date: 2026-10-27. Batch 63. The complete physical coefficient transfer in [the companion note](scalar-haar-physical-coefficient-transfer-63.md) admits an elementary, explicit all-phase envelope. At the original benchmark \((5,3,3,0)\), it gives an upper rate below \(8.133312\), improving the previous pinched envelope but still exceeding the proposed entropy \(\pi\sqrt{15}/2\). This is an upper bound for the original signed coefficient window through all integer ranks. It is not a pressure evaluation or a new equality region.

## One-mode maximum

Keep the actual balanced source
\[
f=1-\frac{(1-x)(1-u)(1-v)}{(1-p)(1-q)},
\qquad pq=xuv,
\qquad |x|=1,
\qquad |u|=|v|=|p|=|q|=t<1.
\tag{1}
\]
Define the full one-mode maximum
\[
M(t)=\max_{\text{phases satisfying (1)}}(\operatorname{Re}f-1)_+.
\tag{2}
\]
The subtraction of one is essential here. In the companion transfer it comes from the regularized Haar Vandermonde, including its scalar-phase penalty. Bounding the regular letter \(g=f-x\) alone gives a different and larger quantity.

Both pairs may be made equal when maximizing (2). To see the angular-pair reduction directly, put
\[
P=\frac p{1-p},\qquad Q=\frac q{1-q},\qquad A_0=(1-u)(1-v).
\]
On the two radius-\(t\) circles, \(P,Q\) range over the circle with center \(t^2/(1-t^2)\) and radius \(t/(1-t^2)\), and
\[
f=1-A_0-A_0(P+Q)+A_0((uv)^{-1}-1)PQ.
\tag{3}
\]
Writing the two circle parameters as \(e^{i(a+b)}\) and \(e^{i(a-b)}\), the real part of (3) is affine in \(\cos b\). Its maximum is at \(\cos b=\pm1\), where \(P=Q\) and therefore \(p=q\). At fixed \(p,q\), the original expression for \(f\), written with \(u=t e^{i(c+d)}\), \(v=t e^{i(c-d)}\), is affine in \(\cos d\); its maximum likewise has \(u=v\). Applying these two maximizations successively proves
\[
M(t)=\max_{|p|=|u|=t}
\left(-\operatorname{Re}
\frac{(1-p^2/u^2)(1-u)^2}{(1-p)^2}\right)_+.
\tag{4}
\]
No assumption about equality of the two pairs in a many-mode maximizer is made. Equation (4) is a one-mode statement; the full source will be bounded by the sum of these maxima.

## Circle reduction

Set
\[
p=q=t e^{ia},\qquad u=v=t e^{ic},\qquad
V=1-t^2,\qquad A=1+t^2-2t\cos a.
\]
After maximizing over the electric phase, the exact two-real-variable form of (4) is
\[
\boxed{
M(t)=\max_{a\in\mathbb R,\ 0\le y\le1}
2w\left[-y^2+r y\bigl(1+\sqrt{1-y^2}\bigr)\right],
\quad
w=\frac VA,\quad r=\frac{2t|\sin a|}{A}.
}
\tag{5}
\]
For example, this follows by putting \(s=a-c\), choosing the sign of \(\sin s\) with \(\sin a\), and then choosing the sign of \(\cos s\) which maximizes the remaining cross term. The choice \(y=0\) gives zero, so an additional positive-part operation is unnecessary in (5).

The remaining angular variables satisfy one elementary circle equation:
\[
(w-c_0)^2+r^2=k^2,
\qquad
c_0=\frac{1+t^2}{1-t^2},\qquad
k=\frac{2t}{1-t^2},\qquad
c_0-k>0.
\tag{6}
\]
In particular, \(c_0-k\le w\le c_0+k\). The estimate
\[
-y^2+r y(1+\sqrt{1-y^2})
\le-y^2+2ry\le r^2
\tag{7}
\]
therefore reduces the upper bound to a cubic polynomial on a compact interval. Its unique positive critical maximum is at
\[
w_*(t)=\frac{2c_0+\sqrt{c_0^2+3k^2}}3.
\tag{8}
\]
It belongs to the interval in (6). Both endpoints of \(w[k^2-(w-c_0)^2]\) are zero, and its other critical point is outside the positive maximizing branch. Consequently
\[
\boxed{
M(t)\le B(t):=
2w_*(t)\left[k^2-(w_*(t)-c_0)^2\right].
}
\tag{9}
\]
This function is explicit and nonnegative on \(0<t<1\). It has \(B(t)=8t^2+O(t^4)\). The leading coefficient is also sharp for the one-mode maximum: taking \(w=c_0\), \(r=k\), and \(y=k\) for sufficiently small \(t\) in (5) gives \(M(t)=8t^2+O(t^4)\). The finite-\(t\) inequality (7) is generally strict.

## Complete mode sum

Every Adams mode of (1) satisfies the same radius conditions with \(t\) replaced by \(t^m\). The simultaneous physical phases need not maximize the different modes separately, but the inequality
\[
\sup_{\text{physical phases}}
\sum_{m\ge1}\frac{(\operatorname{Re}f_m-1)_+}{m}
\le\sum_{m\ge1}\frac{M(t^m)}m
\le\mathcal B(t):=\sum_{m\ge1}\frac{B(t^m)}m
\tag{10}
\]
holds without that assumption. Thus all descendants and all original phases are included.

For a finite evaluation, (6) and (9) give
\[
B(s)\le2(c_0+k)k^2
=\frac{8s^2}{(1-s)^3(1+s)}
\le\frac{8s^2}{(1-s)^3}.
\tag{11}
\]
Hence, for every integer \(J\ge0\),
\[
\boxed{
0\le\sum_{m>J}\frac{B(t^m)}m
\le
\frac{8t^{2(J+1)}}{(J+1)(1-t^2)(1-t^{J+1})^3}.
}
\tag{12}
\]
In particular the complete series in (10) converges at each fixed \(t<1\).

The companion coefficient transfer, followed by the half-BPS denominator estimate, now gives the original window bound
\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}
L_{N,\epsilon}(\alpha)
\le\inf_{0<t<1}
\left[-\eta_*\log t+\mathcal B(t)\right],
\quad
\eta_*=\sum_{i=1}^3\alpha_i+\alpha_4-\max_{1\le i\le3}\alpha_i\ge0.
}
\tag{13}
\]
The finite-degree transfer pays only subquadratic scalar-contour and coefficient-count costs. The actual SU scalar and all original signed coefficients are included by that transfer before (10) is applied. Equation (13) needs no scalar-charge capture theorem. It bounds the already-signed coefficient norm; it is not an unsigned cohomology estimate.

## Finite certificate and limitation

At the benchmark \(\alpha=(5,3,3,0)\), \(\eta_*=6\). The new [192-bit Arb calculation](scalar-haar-paired-mode-envelope-63.py), with [saved output](scalar-haar-paired-mode-envelope-63.json), takes \(t=7/20\), retains \(J=16\) modes, and applies (12) to the full omitted tail. It proves
\[
\mathcal B(7/20)<1.834378916,
\qquad
-6\log(7/20)+\mathcal B(7/20)
<8.133311663<8.133312.
\tag{14}
\]
The tail in (12) is below \(1.690\times10^{-16}\). The calculation evaluates a proved explicit envelope; it does not certify a phase optimizer or replace the all-phase argument by a sampled torus.

The proposed benchmark entropy is \(\pi\sqrt{15}/2\approx6.08367\), below (14). Thus the result supplies a substantially smaller rigorous upper envelope than the batch-62 pinched estimate, but establishes neither a different benchmark rate nor the claimed equality. Improvements may use the exact expression (5), shared phases between modes, the actual eigenvalue moment constraints in the companion Haar energy, or signed cancellation beyond that energy. Matching lower bounds and four-charge capture remain separate obligations.
