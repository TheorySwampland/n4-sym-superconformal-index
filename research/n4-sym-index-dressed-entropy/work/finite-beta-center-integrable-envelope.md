# A uniform integrable envelope for the complete bare center

Date: 2026-10-22. The finite Gaussian–vector matrices admit a rank-uniform integrable bound on all ordered minors up to the full rank. The missing region \(\sqrt K\ll|\xi|<K\) is included. A separate Frobenius estimate controls \(K\le|\xi|\le3K\), and the known far-tail estimate controls the remaining real line. The base determinant has polynomial upper and lower bounds.

Together with the compact edge convergence and positive limiting profile proved in the companion notes, these estimates give a nonzero asymptotic for the entire signed center integral, equation (31). The complete bare strip is eventually nonzero and has polynomial size in \(K\). No physical affine source is inserted here. In particular, the result is neither a full-source strip theorem nor a statement about physical caps. The new deductions await independent review.

## Finite matrix

Use the notation of [the finite Fresnel determinant](finite-beta-full-strip-fresnel-endpoint.md). For \(|\alpha|\le1/2\), let

$$
\begin{aligned}
M&=M_K(\alpha),&
M_{jk}&=\int_{-1}^{1}e^{i\pi Ku^2+2\pi i(j-k+\alpha)u}\,du,\\
U_{jk}&=\frac{e^{i\pi/4}}{\sqrt K}
e^{-i\pi(j-k+\alpha)^2/K},&
E&=U-M,\\
c_\alpha&=(-1)^Ke^{2\pi i\alpha},&
A&=c_\alpha M_K(K+\alpha),\qquad D=A-M.
\end{aligned}
\tag{1}
$$

Indices run from zero to \(K-1\). The matrix \(U\) is unitary. The [whole-cell estimate](finite-beta-center-cell-sector.md), equations (8)--(9), gives

$$
\|E\|\le\frac{59}{100},
\qquad
\|M^{-1}\|\le\frac{100}{41},
\qquad K\ge10^4,\quad |\alpha|\le\frac12.
\tag{2}
$$

All constants denoted \(C\) below are absolute and independent of \(K,\alpha,m\). Their values may increase between formulas. Only sufficiently large \(K\) is needed.

Let \(P_m\) project onto the first \(m\) coordinate vectors, and interpret compressions as matrices on its range. Define

$$
H_m=P_mAM^{-1}P_m,\qquad T=\frac m{\sqrt K},
\qquad 0\le m\le K.
\tag{3}
$$

Cyclic row replacement, with its chirp and row sign included, is the exact identity

$$
E_K(m+\alpha)=E_K(\alpha)\det H_m,
\qquad E_K(\xi)=e^{i\pi\xi^2}\det M_K(\xi).
\tag{4}
$$

The determinant at \(m=0\) is one. This is the same ordered-minor identity used in [the transfer determinant](finite-beta-center-flag-transfer-determinant.md).

## Two elementary oscillatory estimates

Put

$$
\mathcal F(x)=\int_0^x e^{i\pi u^2}\,du,\qquad
b(s)=\int_0^\infty e^{-2\pi sy-i\pi y^2}\,dy,\quad s\ge0.
\tag{5}
$$

At \(s=0\), the last integral has its Fresnel interpretation. Rotation to \(y=e^{-i\pi/4}r\) gives an absolutely convergent Gaussian integral, including at \(s=0\). Differentiation on that ray proves

$$
|b(s)|\le\frac C{1+s},\qquad
|b'(s)|\le\frac C{(1+s)^2},\qquad
\operatorname{Var}_{[s,\infty)}b\le\frac C{1+s}.
\tag{6}
$$

The exact tail formula is

$$
\mathcal F(x)
=\frac{e^{i\pi/4}}2\operatorname{sgn}x
-i\operatorname{sgn}x\,e^{i\pi x^2}b(|x|).
\tag{7}
$$

At zero either one-sided expression has the same value zero. Thus a step convention at a zero argument changes a finite sum by at most a bounded number of terms.

The second estimate is the uniform incomplete quadratic sum bound

$$
\left|\sum_{n=a}^{b}e^{i\pi(n+\eta)^2/K}\right|
\le C\sqrt K,
\qquad b-a\le2K,\quad \eta\in\mathbb R.
\tag{8}
$$

Here is an elementary proof sufficient for all uses below. Write the phase as \(2\pi f(n)\), with \(f'(x)=(x+\eta)/K\). On an interval of length at most \(2K\), this derivative passes at most four integers. Remove the places where its distance to an integer is at most \(2/\sqrt K\). They contain \(O(\sqrt K)\) terms. The remaining intervals have monotone phase increments separated from integers by at least \(1/\sqrt K\), up to a bounded endpoint adjustment. Summation by parts with
\[
\frac1{1-e^{2\pi it}}=\frac12+\frac i2\cot(\pi t)
\]
bounds each remaining exponential sum by \(C\sqrt K\): the imaginary part is monotone between consecutive integers and has total variation \(O(\sqrt K)\). There are only a bounded number of such intervals. This proves (8), with an enlarged constant also covering small \(K\).

Abel summation consequently gives

$$
\left|\sum_{n=a}^{b}e^{i\pi(n+\eta)^2/K}h_n\right|
\le C\sqrt K\left(\sup_n|h_n|+
\sum_{n=a}^{b-1}|h_{n+1}-h_n|\right).
\tag{9}
$$

The estimates are uniform in the linear part of the phase. No irrationality or genericity of a phase parameter is assumed.

## Trace and Hilbert–Schmidt estimate

The change of variable \(u\mapsto u+1\), including \(c_\alpha\), gives the exact difference

$$
D_{jk}
=\left[\int_1^2-\int_{-1}^0\right]
e^{i\pi Ku^2+2\pi i(j-k+\alpha)u}\,du.
\tag{10}
$$

For \(q=j-k+\alpha\), completion of the square yields

$$
\begin{aligned}
D_{jk}&=\frac{e^{-i\pi q^2/K}}{\sqrt K}\,G_K(q),\\
G_K(q)&=
\mathcal F\left(\frac{2K+q}{\sqrt K}\right)
-\mathcal F\left(\frac{K+q}{\sqrt K}\right)
+\mathcal F\left(\frac{-K+q}{\sqrt K}\right)
-\mathcal F\left(\frac q{\sqrt K}\right).
\end{aligned}
\tag{11}
$$

Throughout the matrix, \(-K+1/2\le q\le K-1/2\). The step part of (7) is therefore exactly
\(-e^{i\pi/4}\mathbf1_{q>0}\), with the harmless half-step convention at zero. Write the remainder as \(r_K(q)\). It is a sum of four Fresnel tails.

On every interval of integer \(q-\alpha\) of length at most \(K\),

$$
\left|\sum r_K(q)\right|\le C\sqrt K,
\qquad
\sum|r_K(q)|^2\le C\sqrt K.
\tag{12}
$$

For the first bound, each tail in (7) has phase
\[
e^{i\pi(q+\ell K)^2/K}
=e^{i\pi q^2/K}(-1)^{\ell^2K}e^{2\pi i\ell\alpha},
\qquad \ell=-1,0,1,2.
\]
Its remaining amplitude is \(b(|q+\ell K|/\sqrt K)\), with a sign, on at most two monotone pieces. Equation (6) bounds its supremum and total variation uniformly; (9) applies. For the second bound, use (6) and
\(\sum_n(1+|n-a|/\sqrt K)^{-2}\le C\sqrt K\).
The same proof bounds a sum restricted to \(q>0\).

Define

$$
L_m=P_mDU^\dagger P_m.
\tag{13}
$$

In a diagonal entry of \(DU^\dagger\), the two completion chirps cancel. The row \(j\) contains \(j+O(1)\) positive values of \(q\). Equations (11)--(12) therefore give

$$
(DU^\dagger)_{jj}
=-\frac jK+O(K^{-1/2}),
\qquad
\sum_{k=0}^{K-1}|D_{jk}|^2
\le\frac jK+O(K^{-1/2}).
\tag{14}
$$

For the second assertion, the cross term between the step and \(r_K\) is controlled by the first estimate in (12); it must not be bounded by the sum of absolute tail amplitudes. Summing (14) proves

$$
\boxed{
\left|\operatorname{Tr}L_m+\frac{T^2}{2}\right|\le CT,
\qquad
\|P_mD\|_{\rm HS}^2\le\frac{T^2}{2}+CT,
\qquad
\|L_m\|_{\rm HS}^2\le\frac{T^2}{2}+CT.
}
\tag{15}
$$

These bounds hold for the entire range \(0\le m\le K\). In particular, their constants do not deteriorate as \(T\) grows.

## Localized endpoint error

The endpoint-ray formula of the Fresnel note is, with the actual fractional center retained,

$$
E_{ik}
=\frac{i(-1)^K}{\sqrt K}
\left[
e^{2\pi i\alpha}
b\left(\frac{K+i-k+\alpha}{\sqrt K}\right)
+
e^{-2\pi i\alpha}
b\left(\frac{K-i+k-\alpha}{\sqrt K}\right)
\right].
\tag{16}
$$

All arguments are positive. Multiply (16) by the \(j\)-th column of \(U^\dagger\). In each of the two sums over \(k\), the chirp has the form in (8); the \(b\) amplitude has total variation bounded by its value scale at the smallest argument. Equations (6) and (9) give the entrywise estimate

$$
|(EU^\dagger)_{ij}|
\le C\left[
\frac1{\sqrt K+i+1/2}
+\frac1{\sqrt K+K-i-1/2}
\right],
\qquad 0\le i,j<K.
\tag{17}
$$

This is an oscillatory estimate for a completed column, not an entrywise bound on \(E\) alone. Summing its square over \(i\) yields

$$
\boxed{
\|EU^\dagger e_j\|^2\le\frac C{\sqrt K},
\qquad
\|EU^\dagger P_m\|_{\rm HS}^2\le CT.
}
\tag{18}
$$

The identity
\[
EM^{-1}=(I-EU^\dagger)^{-1}EU^\dagger
\]
and (2) give the same bound for \(EM^{-1}P_m\).

The matrix \(D\) is a compression of a one-period multiplication operator whose symbol is the fold of the two intervals in (10). Its modulus is at most two, so \(\|D\|\le2\). Write

$$
H_m=I+L_m+R_m,\qquad
R_m=P_mDU^\dagger EM^{-1}P_m.
\tag{19}
$$

Using the Hilbert–Schmidt product inequality for the trace norm, (15), and (18), one obtains

$$
\boxed{
\|R_m\|_{\rm HS}^2\le CT,\qquad
\|R_m\|_1\le C(T^{3/2}+T).
}
\tag{20}
$$

The Hilbert–Schmidt estimate in (20) is stronger than what would follow merely from its trace-norm estimate. It is needed to preserve the leading negative quadratic coefficient below.

## An integrable determinant envelope

Every finite complex matrix \(B\) satisfies

$$
|\det(I+B)|
\le\exp\left(\operatorname{Re}\operatorname{Tr}B+
\frac12\|B\|_{\rm HS}^2\right).
\tag{21}
$$

Indeed, \(|1+z|^2\le e^{2\operatorname{Re}z+|z|^2}\), and a unitary Schur form gives
\(\sum|\lambda_j(B)|^2\le\|B\|_{\rm HS}^2\).
The inequality also holds when a determinant vanishes.

Apply (21) to \(B=L_m+R_m\). Equations (15) and (20) imply

$$
\begin{aligned}
\operatorname{Re}\operatorname{Tr}(L_m+R_m)
&\le-\frac{T^2}{2}+C(T^{3/2}+T),\\
\|L_m+R_m\|_{\rm HS}^2
&\le\frac{T^2}{2}+C(T^{3/2}+T).
\end{aligned}
$$

Consequently,

$$
\boxed{
|\det H_m|
\le\Psi(T):=
\exp\left[-\frac{T^2}{4}+C(T^{3/2}+T)\right],
\quad T=\frac m{\sqrt K},\quad 0\le m\le K.
}
\tag{22}
$$

The function \(\Psi\) is integrable on \([0,\infty)\). The proof does not assume that the finite matrix \(H_m\) is Hermitian or positive. Positivity is needed separately for the limiting signed profile, not for this finite-rank envelope.

## Polynomial size of the base determinant

The elementary endpoint bound in the Fresnel note gives

$$
\|E\|_{\rm HS}^2\le C\log(K+1).
\tag{23}
$$

To see the scale directly, group entries by \(n=i-k\); their multiplicity is \(K-|n|\), and the squared endpoint majorant is bounded by a constant times
\((K+n+\alpha)^{-2}+(K-n-\alpha)^{-2}\).
The resulting two sums are harmonic.

Equation (17), restricted to \(i=j\), also gives

$$
|\operatorname{Tr}(EU^\dagger)|\le C\log(K+1).
\tag{24}
$$

Since \(\|EU^\dagger\|\le59/100\), the convergent logarithm series and
\[
|\operatorname{Tr}(EU^\dagger)^\ell|
\le\|E\|_{\rm HS}^2\|E\|^{\ell-2},
\qquad\ell\ge2,
\]
prove

$$
\boxed{
(K+1)^{-C}\le|\det M_K(\alpha)|\le(K+1)^C,
\qquad |\alpha|\le\frac12.
}
\tag{25}
$$

The unitary determinant has modulus one. This strengthens the earlier exponential-in-\(K\) base bound enough to compare it with the outer-center estimate.

For completeness, the exact endpoint flow and (2) imply

$$
\left|\frac{E_K(\alpha)}{E_K(0)}\right|
+\left|\frac{E_K(0)}{E_K(\alpha)}\right|\le C,
\qquad |\alpha|\le\frac12.
\tag{26}
$$

In fact the logarithmic derivative has modulus at most
\(2\|M_K(\alpha)^{-1}\||\sin(2\pi\alpha)|\).
Thus (22) and (26) give an integrable envelope relative to the same base value \(E_K(0)\), for every retained integer cell.

## The outer center interval

For real \(\xi\ge K\), set \(q=n+\xi\) in the exact moment formula. Its completed step is present only if \(q<K\), and \(q\) is positive throughout the moment range. Since the multiplicity of \(n\) is \(K-|n|\), the step contribution to the squared Frobenius norm is at most \(K/2+O(1)\).

The two Fresnel remainders have squared sum \(O(\sqrt K)\). Their cross term with the step has the same bound by (9), now with the additional weight \((K-|n|)/K\). This weight has bounded supremum and total variation. Therefore, uniformly for every real \(\xi\ge K\),

$$
\boxed{
\|M_K(\xi)\|_{\rm HS}^2\le\frac K2+C\sqrt K.
}
\tag{27}
$$

The arithmetic-geometric mean inequality for the squared singular values yields

$$
|\det M_K(\xi)|
\le\left(\frac12+\frac C{\sqrt K}\right)^{K/2}
=\exp\left[-\frac{\log2}{2}K+O(\sqrt K)\right].
\tag{28}
$$

Use (28) on \(K\le|\xi|\le3K\), reflection for negative \(\xi\), and the already proved [absolute tail beyond \(3K\)](finite-beta-center-tail-sector.md). With (25),

$$
\boxed{
\frac1{\sqrt K\,|E_K(0)|}
\int_{|\xi|\ge K}|E_K(\xi)|\,d\xi\longrightarrow0.
}
\tag{29}
$$

The far-tail bound has a negative quadratic exponent and is stronger than what is needed here. No integration of the constant bound (28) over an infinite line is used.

## Complete signed center limit

The [finite-to-edge trace-norm limit](finite-beta-center-edge-trace-limit.md) and [the cell phase limit](finite-beta-center-cell-phase-limit.md) establish, uniformly for bounded \(t\ge0\) and \(|\alpha|\le1/2\),

$$
\frac{E_K(\lfloor t\sqrt K\rfloor+\alpha)}{E_K(0)}
\longrightarrow F_\sigma(\alpha)p(t),
\qquad \sigma=(-1)^K,
\tag{30}
$$

where \(p(t)>0\), \(p\) is continuous, and
\(C_\sigma=\int_{-1/2}^{1/2}F_\sigma(\alpha)\,d\alpha\ne0\).
The positive edge profile and its integrability are proved in
[the positive edge transfer](finite-beta-positive-edge-transfer.md).
The cell phase theorem gives \(C_\sigma=e^{i\sigma\phi/2}c_*\), where \(c_*>0\). The finite-to-edge theorem uses \(T=m/\sqrt K\), and its profile is independent of both \(\alpha\) and parity.

Decompose the real line into integer cells, use (22), (26), and (29), and apply dominated convergence to the Riemann sums. The central cell, counted twice by reflection, has relative size \(O(K^{-1/2})\). The exact full-center identity then gives

$$
\boxed{
\frac{\mathcal Z_K}{\sqrt K\,E_K(0)}
\longrightarrow
2e^{-i\pi/4}C_\sigma\int_0^\infty p(t)\,dt
\ne0
}
\tag{31}
$$

along each parity subsequence. Thus the complete bare strip is nonzero for all sufficiently large \(K\), and (25) gives the stronger bound
\(\log|\mathcal Z_K|=O(\log K)\). In particular,
\(K^{-2}\log|\mathcal Z_K|\to0\).

The compact convergence input, the positive limiting profile, and the whole-domain envelope are all needed for (31). No part of this argument can be transferred to the actual affine source by deleting its field derivatives or endpoint values. The complete affine source and the physical cap cycle remain separate unresolved problems.
