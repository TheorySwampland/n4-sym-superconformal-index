# Integer center transport and a wider signed interval

Date: 2026-10-22. Integer translation of the FI parameter is exactly a change of the endpoint window in selected rows. After the center chirp is retained, every permutation and transport phase cancels. The resulting principal minor admits a quantitative trace-norm bound

$$
\|H_{K,m}(\alpha)-I_m\|_1
\le
\frac{B_Km^{3/2}+400m}{\sqrt K},
\qquad
B_K=10+2\log(2K),
\tag{1}
$$

uniformly for \(K\ge10000\), \(0\le m\le\sqrt K\), and \(|\alpha|\le1/2\). Thus the actual window minors tend to one throughout
\(m=o(K^{1/3}/(\log K)^{2/3})\). This improves the \(o(K^{1/4})\) interval obtained from a row Hilbert–Schmidt bound alone.

Combining (1) with the complete-cell phase estimate and the polynomial lower bound at zero FI gives a signed lower bound \(C(2J_K+1)K^{-\gamma}\), with \(\gamma\approx0.172567\), on the wider continuous interval specified in (19). It does not yet isolate that interval from the rest of the center integral. All new deductions await independent review.

## Exact window minor

Use the bare finite-strip matrices

$$
M_K(\xi)_{jk}
=\int_{-1}^1e^{i\pi Ku^2+2\pi i(j-k+\xi)u}\,du,
\qquad
E_K(\xi)=e^{i\pi\xi^2}\det M_K(\xi),
\tag{2}
$$

with \(0\le j,k<K\). The complete bare integral remains
\(e^{-i\pi/4}\int_{\mathbb R}E_K(\xi)\,d\xi\).
For real \(\alpha\), define

$$
A_K(\alpha)_{jk}
=\int_0^2e^{i\pi Ku^2+2\pi i(j-k+\alpha)u}\,du,
\qquad
H_K(\alpha)=A_K(\alpha)M_K(\alpha)^{-1},
\tag{3}
$$

whenever \(M_K(\alpha)\) is invertible. Let \(\Pi_m:\mathbb C^m\to\mathbb C^K\) embed the first \(m\) coordinates and put
\(H_{K,m}=\Pi_m^*H_K\Pi_m\).

For every integer \(0\le m\le K\),

$$
\boxed{
\frac{E_K(m+\alpha)}{E_K(\alpha)}
=\det H_{K,m}(\alpha).
}
\tag{4}
$$

The empty minor is one. Equation (4) holds for any real \(\alpha\) for which the base inverse exists, not only at an integer or at the center of a cell.

To prove the phase normalization, write
\(m_n(\alpha)=\int_{-1}^1e^{i\pi Ku^2+2\pi i(n+\alpha)u}\,du\).
Translation by one gives

$$
A_K(\alpha)_{jk}
=(-1)^K e^{2\pi i\alpha}\,
m_{j-k+K}(\alpha).
\tag{5}
$$

In \(M_K(m+\alpha)\), replace the row label \(j\) by
\(j'=(j+m)\bmod K\). For \(j'\ge m\), the new row is the corresponding row of \(M_K(\alpha)\). For \(j'<m\), it is the corresponding row of \(A_K(\alpha)\), multiplied by
\(c_\alpha=(-1)^Ke^{-2\pi i\alpha}\).
The cyclic permutation sign, these row factors, and the center chirp give

$$
(-1)^{m(K-m)}
c_\alpha^m
e^{i\pi[(m+\alpha)^2-\alpha^2]}
=1.
\tag{6}
$$

After multiplication on the right by \(M_K(\alpha)^{-1}\), the unchanged rows are rows of the identity. Expanding the determinant in those rows leaves precisely the leading minor in (4).

## Quantitative input on the complete cell

Write

$$
U_K(\alpha)_{jk}
=\frac{e^{i\pi/4}}{\sqrt K}
e^{-i\pi(j-k+\alpha)^2/K},
\qquad
Q_K=U_K-M_K,
\qquad
D_K=A_K-M_K.
\tag{7}
$$

The matrix \(U_K(\alpha)\) is unitary for real \(\alpha\). The [complete-cell estimate](finite-beta-center-cell-sector.md) proves, for \(K\ge10000\) and \(|\alpha|\le1/2\),

$$
\|M_K(\alpha)^{-1}\|_{\rm op}\le\frac{100}{41},
\qquad
|E_K(\alpha)|\ge
e^{-33-\gamma-\theta_0}K^{-\gamma},
\tag{8}
$$

$$
\left|\arg\frac{E_K(\alpha)}{E_K(0)}\right|
\le\theta_0:=\frac{200}{41\pi}<\frac\pi2.
\tag{9}
$$

Here

$$
c_0=\frac1{\sqrt3},
\qquad
\gamma=
\frac{2[-\log(1-c_0)-c_0]}{\pi^2c_0^2}
=0.1725669369\ldots.
$$

The polynomial modulus estimate follows from that companion's bound
\(|E_K(0)|\ge e^{-33-\gamma}K^{-\gamma}\) and its complete-cell complex logarithm bound
\(|\log(E_K(\alpha)/E_K(0))|\le\theta_0\).
The latter also proves (9).

That note's chirp-column localization also gives

$$
\|Q_KU_K^{-1}\Pi_m\|_{\rm HS}^2
\le\frac{1024m}{\sqrt K}.
\tag{10}
$$

This estimate controls the modulated columns \(U_K^{-1}\Pi_m\), rather than unmodulated coordinate columns.
The [window row estimate](finite-beta-center-growing-sector.md), applied to the complete difference

$$
(D_K)_{jk}
=\int_1^2e^{i\pi Ku^2+2\pi i(j-k+\alpha)u}\,du
-\int_{-1}^0e^{i\pi Ku^2+2\pi i(j-k+\alpha)u}\,du,
\tag{11}
$$

proves

$$
\|\Pi_m^*D_K\|_{\rm HS}^2
\le\frac{26m}{\sqrt K},
\qquad m\le\sqrt K.
\tag{12}
$$

All of (8)–(12) are uniform up to both endpoints of the real cell.

## An absolute row sum

The same finite intervals provide a useful row \(\ell^1\) bound:

$$
\boxed{
\sum_{k=0}^{K-1}|(D_K)_{jk}|
\le B_K=10+2\log(2K),
\qquad 0\le j<m\le\sqrt K.
}
\tag{13}
$$

Here is an explicit derivation with slack in the constants. Put \(n=j-k+\alpha\).
For the interval \([1,2]\), the phase derivative is positive and its minimum is
\(2\pi(K+n)\). The first-derivative estimate therefore gives

$$
\left|\int_1^2e^{i\pi Ku^2+2\pi inu}\,du\right|
\le\frac1{\pi(K+n)}.
$$

Since \(K+n=K-k+j+\alpha\ge K-k-1/2\), summing these entries is bounded by
\(\pi^{-1}[2+\log(2K)]\).

For the interval \([-1,0]\), the at most \(j+1\le m\) columns with \(k\le j\) use the uniform Fresnel interval bound \(3/\sqrt K\), contributing at most three. Every remaining column has negative phase derivative throughout the interval, with endpoint minimum
\(2\pi(k-j-\alpha)\). Their sum is again at most
\(\pi^{-1}[2+\log(2K)]\), because \(k-j-\alpha\ge k-j-1/2\).

The elementary harmonic estimate used twice here is

$$
\sum_{r=1}^K\frac1{r-1/2}
\le 2+\log(2K).
$$

Thus the left side of (13) is at most
\(3+2[2+\log(2K)]/\pi\), which is less than the stated \(B_K\).
This proof includes columns whose stationary point approaches zero; those columns used the Fresnel estimate rather than a vanishing derivative denominator.

## Trace-norm transport bound

The inverse identity

$$
M_K^{-1}-U_K^{-1}
=M_K^{-1}Q_KU_K^{-1}
$$

gives the exact decomposition

$$
\begin{aligned}
H_{K,m}-I_m
={}&L_{K,m}+R_{K,m},\\
L_{K,m}
={}&\Pi_m^*D_KU_K^{-1}\Pi_m,\\
R_{K,m}
={}&\Pi_m^*D_KM_K^{-1}Q_KU_K^{-1}\Pi_m.
\end{aligned}
\tag{14}
$$

This ordering exposes precisely the localized columns in (10).
Every entry of \(U_K^{-1}\) has modulus \(K^{-1/2}\), so (13) gives
\(|(L_{K,m})_{j\ell}|\le B_K/\sqrt K\).
Consequently

$$
\|L_{K,m}\|_1
\le\sqrt m\,\|L_{K,m}\|_{\rm HS}
\le\frac{B_Km^{3/2}}{\sqrt K}.
\tag{15}
$$

For the inverse correction, use the Hilbert–Schmidt product inequality together with (8), (10), and (12):

$$
\begin{aligned}
\|R_{K,m}\|_1
&\le
\|\Pi_m^*D_K\|_{\rm HS}
\|M_K^{-1}\|_{\rm op}
\|Q_KU_K^{-1}\Pi_m\|_{\rm HS}\\
&\le\frac{3200\sqrt{26}}{41}\frac m{\sqrt K}
<400\frac m{\sqrt K}.
\end{aligned}
\tag{16}
$$

Equations (15) and (16) prove (1). In particular,

$$
\boxed{
\sup_{|\alpha|\le1/2}
|\det H_{K,m}(\alpha)-1|
\le
\exp\!\left[
\frac{B_Km^{3/2}+400m}{\sqrt K}
\right]-1.
}
\tag{17}
$$

This follows from the determinant exterior-power inequality
\(|\det(I+B)-1|\le e^{\|B\|_1}-1\).
No limiting kernel or positivity conjecture is used in (17).

## Signed integral on the wider interval

For \(K\ge10000\), define

$$
J_K=
\left\lfloor
\min\left\{
\left(\frac{\sqrt K}{200B_K}\right)^{2/3},
\frac{\sqrt K}{80000}
\right\}
\right\rfloor.
\tag{18}
$$

Then \(J_K\le\sqrt K\), and the exponent in (17) is at most \(1/100\) for every \(m\le J_K\). Asymptotically,
\(J_K\asymp K^{1/3}/(\log K)^{2/3}\); the second cutoff in (18) only supplies an explicit finite-\(K\) bound on the inverse correction.

Combining (4), (8), (9), and (17), and using \(E_K(-\xi)=E_K(\xi)\), gives

$$
\boxed{
\operatorname{Re}\!\left[
\frac{\overline{E_K(0)}}{|E_K(0)|}
\int_{-J_K-1/2}^{J_K+1/2}E_K(\xi)\,d\xi
\right]
\ge
\frac{e^{-33-\gamma-\theta_0}}{200}
(2J_K+1)K^{-\gamma}.
}
\tag{19}
$$

Indeed, put \(\varepsilon_*=e^{1/100}-1\). In each cell, the minor differs from one by at most \(\varepsilon_*\), so the projection of \(E_K(m+\alpha)\) onto the phase of \(E_K(0)\) is at least

$$
|E_K(\alpha)|(\cos\theta_0-\varepsilon_*)
>\frac{e^{-33-\gamma-\theta_0}}{200}K^{-\gamma}.
$$

Every cell is projected onto this same phase before integration. Equation (19) is therefore a lower bound for the signed integral of the complete displayed interval, not a sum of modulus estimates. The elementary upper bound \(|E_K(\xi)|\le2^K\) on the real axis shows that its logarithm has zero quadratic rate.

## Remaining complete-center problem

The nonstationary-column estimate controls the far complement beyond \(K+c\sqrt K\) for suitable fixed \(c\), and beyond \((1+\eta)K\) with a negative quadratic exponent. It does not isolate the interval in (19) from

$$
J_K+\frac12<|\xi|<K+c\sqrt K.
$$

The possible signed cancellation from that region is still uncontrolled. In particular, (19) is not yet a lower bound for the entire finite-strip integral.

Deterministic exploration suggests a positive limiting envelope for the window minors on the larger scale \(m\asymp\sqrt K\). A natural Hermitian candidate involves the kernel

$$
\mathcal K(x,y)
=\frac{1-e^{-i\pi(x^2-y^2)}}{2\pi i(x-y)},
\qquad \mathcal K(x,x)=x,
$$

on a finite positive interval. This kernel is a compression of the difference of two orthogonal Hardy projections, so \(I-\mathcal K\) is positive. However, convergence of the actual finite-window minors to this candidate has not been proved; the full base inverse correction cannot be omitted. None of (1), (17), or (19) depends on that candidate.

Finally, the complete physical \(h/v\) source changes the moments and their endpoint flow. The source is not uniformly small in rank. Neither this bare signed interval nor its exact integer transport supplies the still-missing global signed transfer through that source.
