# Canceling the entire spin-two contribution

There is a short complementary estimate for the physical term. It needs the spectral properties in [the spatial argument](midpoint.md), including both spectral positivities and the small spatial continuation used there, and ordinary dimension-ordered thermal expansions on the two Euclidean axes. There is no required screening gap.

Write $g_t(z)=G(z,0)$ and $g_s(z)=G(0,z)$ for the temporal and spatial axes. In the angular convention
$$
 \rho^6 G(\tau,r)=
 \sum_{E,J} a_{E,J} \rho^E\,
 \frac{C_J^{(1)}(\tau/\rho)}{J+1},\qquad
 \rho^2=\tau^2+r^2,
$$
the axis sum $g_t+3g_s$ has coefficients
$$
 b_E=\sum_{J\ {\rm even}}
 \left(1+\frac{3(-1)^{J/2}}{J+1}\right)a_{E,J}.
$$
Indeed $C_J^{(1)}(1)=J+1$, $C_J^{(1)}(0)=(-1)^{J/2}$ for even spin. Every spin-two term cancels, including the stress tensor, with no regularity requirement on its thermal coefficient. The other factors are nonnegative, but this does not fix the signs of $a_{E,J}$.

Apply the **same** local derivative test (4) of [midpoint](midpoint.md) to the two axes. On the spatial axis its positive integral is $\int_0^\infty x\widehat a(x)w(x)dx$ with $w$ from [threshold](threshold.md#controlling-the-scale-by-a-spatial-test). The time axis uses the KMS integral. Both are finite by the unit short-distance normalization. Consequently
$$
 0\le\mathcal B_t\le\mathcal B_t+3\mathcal B_s
  =4 L_d(0)+\lim_{K\to\infty}\sum_{0<E\le K} b_E L_d(E).
$$
The power test $L_d$ is the same in the two boundary evaluations, including the contact coefficients. It vanishes at every even $E\ge6$. Let $B_i=\sum_{i-1\le E<i+1}b_E$ for $i=2,4$. By spin unitarity the only spins below five are zero and two, so these windows consist of **four times the scalar contributions alone**. By [midpoint (7)–(10)](midpoint.md), for any fixed $0<d<b<1$,
$$
 |H_N^\gamma(z_b)|
 \le |\mathcal D_N|+D_{0,N}/8+
 C_{d,b}\left[1+ |B_2|+ |B_4|+
 \sum_{E>0} |b_E| b^E |\sin(\pi E/2)|\right].
$$
The single ordered test may be kept instead of taking the absolute sum. Only the physical comparison uses this cancellation. A generic nonconserved spin-two exchange can still contribute to the endpoint difference $\mathcal D_N$.

In particular this bound does not ask for a separate estimate on the pressure of the specified plasma. The two low scalar windows are independent inputs here. The [threshold alternative](threshold.md) and [moving-pole alternative](mode.md) give other estimates using angular information and positive screening measures.
