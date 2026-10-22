# Trace-norm convergence of the finite center edge

Date: 2026-10-22. The compressed transfer matrix of the actual finite Gaussian windows converges in trace norm to the positive edge transfer, uniformly on every fixed square-root center range and throughout the FI cell. In particular,

$$
\boxed{
\sup_{\substack{0\leq m\leq T_0\sqrt K\\|\alpha|\leq1/2}}
\left|
\frac{E_K(m+\alpha)}{E_K(\alpha)}
-p\!\left(\frac m{\sqrt K}\right)
\right|\longrightarrow0
\qquad(T_0<\infty).
}
\tag{1}
$$

Here \(p(T)>0\) is the Fredholm determinant constructed in [the positive edge transfer](finite-beta-positive-edge-transfer.md). The proof retains the full base-window inverse. Its main step upgrades Hilbert–Schmidt convergence of the leading term to trace-norm convergence using a discrete derivative bound. The derivative introduces a factor vanishing at every endpoint of the window difference.

Together with the [collective cell-phase limit](finite-beta-center-cell-phase-limit.md), this identifies the signed asymptotic on every fixed square-root center interval. The companion [finite integrable envelope](finite-beta-center-integrable-envelope.md) supplies the uniform tail estimate needed for the entire center line. No actual affine-source transfer is proved here. These deductions await independent review.

## Exact finite decomposition

Use \(M=M_K(\alpha)\), \(U=U_K(\alpha)\), and \(E_K(\xi)\) as in the cell-phase note, and put

$$
\begin{aligned}
A_{jk}
&=\int_0^2e^{i\pi Ku^2+2\pi i(j-k+\alpha)u}\,du,\\
D&=A-M,\qquad Q_K=U-M,\\
H_{K,m}&=\Pi_m^*AM^{-1}\Pi_m,
\end{aligned}
\tag{2}
$$

where \(\Pi_m\) embeds the first \(m\) coordinates. The exact integer-window identity is

$$
\det H_{K,m}=\frac{E_K(m+\alpha)}{E_K(\alpha)}.
\tag{3}
$$

The resolvent identity gives the convenient ordering

$$
\boxed{
H_{K,m}-I_m
=L_{K,m}+R_{K,m},
\quad
L_{K,m}=\Pi_m^*DU^*\Pi_m,
\quad
R_{K,m}=\Pi_m^*DM^{-1}Q_KU^*\Pi_m.
}
\tag{4}
$$

This is equivalent to the ordering used in the positive-edge note. It exposes the two Hilbert–Schmidt factors needed below.

Throughout the proof,

$$
\sup_{|\alpha|\leq1/2}\|M_K(\alpha)^{-1}\|_{\rm op}
\leq\frac{100}{41},
\qquad K\geq10000,
\tag{5}
$$

by the [complete-cell inverse bound](finite-beta-center-cell-sector.md). No inverse of \(A\) is used.

## Edge embedding and strong operator limit

Set \(h=K^{-1/2}\). Assign the coordinate

$$
x_j=
\begin{cases}
jh,&j<K/2,\\
(j-K)h,&j\geq K/2.
\end{cases}
\tag{6}
$$

Embed a vector as the constant \(h^{-1/2}v_j\) on \([x_j,x_j+h)\). These cells form an interval tending to the whole real line. On its orthogonal complement lift a unitary matrix by the identity.

Before embedding, conjugate every matrix by the same diagonal unitary \(G\), with

$$
G_{jj}=
\begin{cases}
1,&j<K/2,\\
(-1)^K e^{-2\pi i\alpha},&j\geq K/2.
\end{cases}
\tag{7}
$$

The leading \(m=O(\sqrt K)\) coordinates have gauge one, so this conjugation leaves \(H_{K,m}\) unchanged.

Use the continuum notation of the positive-edge note:

$$
\begin{aligned}
C&=\mathcal F^{-1}e^{i\pi t^2}\mathcal F,
&C(x,y)&=e^{i\pi/4-i\pi(x-y)^2},\\
P&=\mathbf1_{(0,\infty)}(x),
&R&=I-P,\\
Q_\pm&=\mathcal F^{-1}\mathbf1_{\mathbb R_\pm}(t)\mathcal F,
&C_\pm&=CQ_\pm.
\end{aligned}
\tag{8}
$$

Then

$$
\mathsf E=PC_+R+RC_-P,
\qquad
\mathsf M=C-\mathsf E,
\qquad
\mathsf D=-PC_-P+PC_+R.
\tag{9}
$$

The embedded matrices \(U,Q_K,M^{-1}\) converge strongly to
\(C,\mathsf E,\mathsf M^{-1}\), respectively, uniformly in \(|\alpha|\leq1/2\). Their adjoints also converge strongly.

For \(U\), compactly supported input and output tests reduce the assertion to ordinary Riemann sums of the Gaussian kernel after (7). This first gives weak convergence. Both the finite lifts and \(C\) are unitary, so preservation of norms upgrades it to strong convergence and gives the adjoint limit.

For \(Q_K\), the exact two-tail formula and
\(F_K(a)=hF_1(ha)\) give the cross-end kernels \(C_+(x-y)\) and \(C_-(x-y)\); the same-end correction tends to zero. On compact input support, the output tails are bounded by
\(C_T/(1+|x|)+O_T(h)\), with the latter term supported on an interval of length \(O(h^{-1})\). Their squared tail integrals tend to zero as the spatial cutoff tends to infinity and then \(K\) tends to infinity. This proves strong convergence on a dense set. The uniform operator bound for \(Q_K\), and the identical argument for its adjoint, complete the assertion.

Finally, (5) and \(\|\mathsf M^{-1}\|\leq2\) from the positive-edge note give strong inverse convergence by the resolvent identity. Uniformity in \(\alpha\) follows from the uniform kernel estimates and compactness of its interval.

## Hilbert–Schmidt convergence of the window row

Fix \(T<\infty\), and let \(m/\sqrt K\to T\). For the positive output interval, the embedded window rows have the kernel limit

$$
\boxed{
\Pi_m^*D
\longrightarrow
P_T\mathsf D
\quad\text{in Hilbert--Schmidt norm},
\qquad P_T=\mathbf1_{(0,T)}.
}
\tag{10}
$$

All operators in (10) are embedded as above; a harmless linear rescaling identifies the output intervals of length \(mh\) with \((0,T)\).

For \(x,y>0\), scaling the lower endpoint of \([-1,0]\) at zero gives the kernel \(-C_-(x-y)\). For \(x>0>y\), scaling the lower endpoint of \([1,2]\) at one gives \(C_+(x-y)\); the constant phase cancels exactly against (7). The other endpoint contributions vanish on compact sets.

These local limits have an integrable square majorant in the input variable. Outside a fixed interval containing \(0<x<T\), the relevant moment has no stationary point; its first-derivative bound gives a scaled kernel bounded by \(C_T/(1+|y|)\). The unused endpoint contributes \(O_T(h)\), also bounded by this majorant on the finite embedded interval. Thus dominated convergence proves (10), uniformly in \(\alpha\).

The same elementary estimates give a useful finite bound:

$$
\boxed{
\|\Pi_m^*D\|_{\rm HS}^2
\leq C\,T(1+T),
\qquad m\leq T\sqrt K,
}
\tag{11}
$$

for fixed \(T\) and all sufficiently large \(K\). Constants denoted by \(C\) below are absolute and need not be optimal.

Equation (10), the strong and adjoint-strong limits of \(U\), and convergence of the interval projections now give

$$
L_{K,m}\longrightarrow
L_T:=P_T\mathsf D C^*P_T
\quad\text{in Hilbert--Schmidt norm}.
\tag{12}
$$

This step alone would not suffice for determinants.

## A weighted endpoint estimate

Put \(g(v)=e^{2\pi iv}-1\). The key point is \(g(0)=g(1)=0\). For real \(a\), define

$$
J_K(a)=\int_0^1g(v)e^{i\pi Kv^2+2\pi iav}\,dv.
\tag{13}
$$

For \(0<a\leq2K\), two integrations by parts give

$$
|J_K(a)|\leq\frac3{a^2}.
\tag{14}
$$

For completeness, write \(r=a+Kv\). The endpoint term after the second integration is bounded by \(1/(\pi a^2)\). The remaining integrand, before the factor \(1/(4\pi^2)\), is
\[
\frac{g''}{r^2}-\frac{3Kg'}{r^3}+\frac{3K^2g}{r^4}.
\]
Use \(|g'|\leq2\pi\), \(|g''|\leq4\pi^2\), \(|g|\leq2\pi v\), and
\[
\int_0^1r^{-2}dv\leq\frac1{Ka},
\quad
\int_0^\infty r^{-3}dv=\frac1{2Ka^2},
\quad
\int_0^\infty vr^{-4}dv=\frac1{6K^2a^2}.
\]
Since \(a\leq2K\), the resulting constant is at most \(2+2/\pi<3\). Replacing \(g\) by its complex conjugate gives the same bound.

There is also a uniform estimate near the endpoint stationary point. Write \(g(v)=v b(v)\). Then
\(\|b\|_\infty\leq2\pi\) and \(\int_0^1|b'|\leq2\pi^2\). The uniform Fresnel interval bound \(3/\sqrt K\), followed by one integration by parts using
\[
v e^{i\pi Kv^2+2\pi iav}
=\frac1{2\pi iK}\frac{d}{dv}e^{i\pi Kv^2+2\pi iav}
-\frac aK e^{i\pi Kv^2+2\pi iav},
\]
gives

$$
\boxed{
|J_K(a)|
\leq \frac{84}{K}
\left(1+\frac{|a|}{\sqrt K}\right).
}
\tag{15}
$$

The same estimate holds with either sign of the linear phase and with \(g\) replaced by its conjugate. The loose constant follows from
\(1+\pi+6\pi(1+\pi)|a|/\sqrt K\).

## Uniform discrete derivative

For \(n=j-k+\alpha\), the exact row difference is

$$
D_{j+1,k}-D_{jk}
=\left[\int_1^2-\int_{-1}^0\right]
e^{i\pi Ku^2+2\pi inu}
\left(e^{2\pi iu}-1\right)\,du.
\tag{16}
$$

On \([1,2]\), set \(u=1+v\): the parameter in (13) is \(a=K+n\geq1/2\). On \([-1,0]\), set \(u=-v\): the parameter is \(a=-n\), with the conjugate \(g\). The latter integral can have a stationary point only when \(n\geq0\), and then \(n\leq T\sqrt K+1/2\) for \(j<m\leq T\sqrt K\).

Apply (15) to the \(O((1+T)\sqrt K)\) entries within a distance \(\sqrt K\) of the stationary range. Their squared contribution is \(O((1+T)^3K^{-3/2})\). For the remaining entries, (14) and the summable tail \(\sum_{a>\sqrt K}a^{-4}=O(K^{-3/2})\) give the same bound. Thus

$$
\boxed{
\sum_{k=0}^{K-1}|D_{j+1,k}-D_{jk}|^2
\leq C(1+T)^3K^{-3/2},
\qquad 0\leq j<m-1,\quad m\leq T\sqrt K.
}
\tag{17}
$$

This is uniform in \(|\alpha|\leq1/2\). For fixed \(T\), all parameters to which (14) is applied lie below \(2K\) once \(K\) is large.

Right multiplication by \(U^*\Pi_m\) is a contraction on each row. Combining (11) and (17) proves

$$
\boxed{
\|L_{K,m}\|_{\rm HS}^2
+K\sum_{\substack{0\leq j<m-1\\0\leq\ell<m}}
|(L_{K,m})_{j+1,\ell}-(L_{K,m})_{j\ell}|^2
\leq C\,T(1+T)^3.
}
\tag{18}
$$

The derivative acts only on the output coordinate. It is enough for a trace-norm compactness argument.

## Neumann frequency tail and trace norm

Let \(\Delta_{K,m}\) be the nonnegative discrete Neumann Laplacian with quadratic form
\(K\sum_{j=0}^{m-2}|v_{j+1}-v_j|^2\). Its eigenvalues are

$$
\lambda_r=4K\sin^2\!\left(\frac{\pi r}{2m}\right),
\qquad
0\leq r<m,
\qquad
\lambda_r\geq\frac{4r^2}{(mh)^2}.
\tag{19}
$$

Let \(P_{K,m}^{[R]}\) project onto its first \(R+1\) cosine modes. The Hilbert–Schmidt product inequality and (18) give

$$
\boxed{
\begin{aligned}
\|(I-P_{K,m}^{[R]})L_{K,m}\|_1
&\leq
\left[\sum_{r>R}(1+\lambda_r)^{-1}\right]^{1/2}
\|(I+\Delta_{K,m})^{1/2}L_{K,m}\|_{\rm HS}\\
&\leq \frac{C_T}{\sqrt R},
\qquad R\geq1.
\end{aligned}
}
\tag{20}
$$

For fixed \(R\), the embedded discrete cosine modes converge to the continuum Neumann cosine modes on \((0,T)\). Equation (12) therefore gives convergence in trace norm after this fixed finite-rank output projection. The uniform tail (20), followed by \(R\to\infty\), proves

$$
\boxed{\|L_{K,m}-L_T\|_1\longrightarrow0.}
\tag{21}
$$

This argument avoids the dimension-dependent estimate
\(\|B\|_1\leq\sqrt m\,\|B\|_{\rm HS}\). It also proves trace-class localization of the limit directly. The explicit smooth kernel of \(L_T\) in the positive-edge note is consistent with (21).

## The propagated endpoint column

The remaining Hilbert–Schmidt convergence is

$$
\boxed{
Q_KU^*\Pi_m
\longrightarrow \mathsf E C^*P_T
\quad\text{in Hilbert--Schmidt norm}.
}
\tag{22}
$$

Here is a direct oscillatory-sum verification. For a positive output coordinate \(x=jh\) and positive input coordinate \(y=\ell h\), the principal term of the scaled kernel is exactly

$$
i e^{-i\pi/4}h
\sum_{r=1}^{K}
F_1(x+rh+\alpha h)
e^{i\pi(y+rh+\alpha h)^2}.
\tag{23}
$$

It comes from \(k=K-r\) in the first endpoint tail. The parity and \(\alpha\) phases cancel exactly against the Gaussian column. The other endpoint has \(F_1\)-argument at least \(\sqrt K-O_T(1)\). Its supremum plus total variation is \(O_T(K^{-1/2})\), so the quadratic partial-sum bound \(8\sqrt K\), together with the prefactor \(h\), makes its contribution \(O_T(K^{-1/2})\).

On \(rh\leq R\), (23) is an ordinary Riemann sum. For \(R>2T+2\) and \(R\sqrt K\leq r\leq K/2\), the quadratic phase increments stay a distance at least \(cR/\sqrt K\) from an integer multiple of \(2\pi\). The monotone-increment summation bound gives partial sums \(O(\sqrt K/R)\); the amplitude supremum plus variation is \(O(1/R)\). Abel summation therefore bounds this part, after its prefactor \(h\), by \(O_T(R^{-2})\). On \(r\geq K/2\), use the full \(8\sqrt K\) quadratic bound and the amplitude bound \(O(K^{-1/2})\), giving \(O_T(K^{-1/2})\). This proves compact kernel convergence to
\[
i e^{-i\pi/4}\int_0^\infty
F_1(x+t)e^{i\pi(y+t)^2}\,dt.
\]
For negative output \(x\), the same computation gives \(F_1(|x|+t)\) and the phase \((y-t)^2\). These are precisely the two kernels of \(\mathsf E C^*P_T\).

To pass from compact convergence to (22), use the actual entrywise chirp-column bound from the [complete-cell construction](finite-beta-center-cell-sector.md):

$$
|(Q_KU^*)_{j\ell}|
\leq16\left[
\frac1{j+1/2+\sqrt K}
+\frac1{K-j-1/2+\sqrt K}
\right].
\tag{24}
$$

After edge scaling this is bounded by \(C/(1+|x|)\), uniformly in the input column and in \(\alpha\). Its square is integrable on \(\mathbb R\times(0,T)\). Dominated convergence proves (22).

## Full determinant limit

Combine (10), (22), and the uniformly bounded strong inverse limit in (5), (9). The second term in (4) is a product of two convergent Hilbert–Schmidt factors:

$$
\boxed{
R_{K,m}\longrightarrow
P_T\mathsf D\mathsf M^{-1}\mathsf E C^*P_T
\quad\text{in trace norm}.
}
\tag{25}
$$

The continuum resolvent identity identifies this expression with the inverse correction in the positive-edge note. Equations (21) and (25) therefore prove trace-norm convergence of \(H_{K,m}-I_m\) to \(\mathsf H_T-I_T\).

All estimates are uniform in \(\alpha\). Uniformity for \(0\leq m/\sqrt K\leq T_0\) follows by first proving the convergence on the largest interval \((0,T_0)\), then compressing by the shorter interval projections. These projections are uniformly strongly continuous on each compact set of test vectors; compression of a fixed trace-class operator is consequently uniformly continuous in trace norm. The rounded interval endpoints differ by at most \(h\).

Continuity of the Fredholm determinant in trace norm proves (1). In particular, the entire inverse correction survives in the limit, and its strict positivity comes from the continuum transfer rather than from a positivity assertion about the finite matrices.

## Signed compact-center asymptotic

Let \(C_\sigma=e^{i\sigma\phi/2}c_*\) be the nonzero collective cell average in the cell-phase note. Equations (1) and that note's uniform base-cell limit imply, for every fixed \(T>0\),

$$
\boxed{
\frac{e^{-i\pi/4}}{\sqrt K\,E_K(0)}
\int_{-T\sqrt K}^{T\sqrt K}E_K(\xi)\,d\xi
\longrightarrow
2e^{-i\pi/4}C_{\sigma_K}
\int_0^T p(t)\,dt,
}
\tag{26}
$$

with the indicated parity dependence. Endpoint partial cells contribute \(o(1)\) after normalization. The limiting coefficient is nonzero because \(c_*>0\) and \(p(t)>0\).

The \(T\to\infty\) limit in (26) is not obtained merely from integrability of \(p\). It uses the integrable finite-profile bound and the farther-center estimate proved in [the finite envelope](finite-beta-center-integrable-envelope.md). With those inputs, (26) gives
\[
\frac{\mathcal Z_K}{\sqrt K\,E_K(0)}
\longrightarrow
2e^{-i\pi/4}C_{\sigma_K}\int_0^\infty p(t)\,dt\ne0
\]
along each parity subsequence. Thus the combined notes establish eventual nonvanishing and zero quadratic logarithmic rate for the complete bare strip. The actual affine source remains outside this conclusion.
