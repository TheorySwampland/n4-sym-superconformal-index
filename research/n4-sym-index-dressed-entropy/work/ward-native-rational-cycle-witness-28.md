# A negative rational paired power-sum coefficient

Date: 2026-10-23. The coefficient positivity of the complete rational $p_1$ packet does not extend to arbitrary paired power sums. The exact rank-two source $p_6p_1^2$ has a negative coefficient after the full rational Haar contraction. This excludes a particular positivity shortcut; it does not obstruct a signed norm estimate. The derivation awaits separate review.

## Complete rank-two contraction

At native $h=0$, retain the full normalization of [the rational packet](ward-native-rational-p1-thermal-resummation-27.md). Put $t=z_1/z_2$. For a globally neutral symmetric Laurent insertion $F(t)$, the exact rank-two functional is

$$
\mathcal R_2[F](q,u)
=\operatorname{CT}_t F(t)\,D(t;q,u),
$$
$$
D(t;q,u)
=\frac{2-t-t^{-1}}2
\frac{(1-qu)^2(1-qut)(1-qu/t)}
{(1-q)^2(1-u)^2(1-qt)(1-q/t)(1-ut)(1-u/t)}.
\tag{1}
$$

The first factor is the normalized $U(2)$ Haar density. The factors $(1-qu)^2$ and $(1-q)^{-2}(1-u)^{-2}$ are the two diagonal weights. Thus no bath or scalar normalization is omitted.

Define

$$
a_n(t)=[v^n]\frac1{(1-v)^2(1-vt)(1-v/t)}
=\sum_{i+j+k=n}(k+1)t^{i-j}.
\tag{2}
$$

Writing $s=t+t^{-1}$, the numerator in (1), apart from Haar, has the first four coefficients in $z=qu$

$$
(1-z)^2(1-zt)(1-z/t)
=1-(2+s)z+(2+2s)z^2-(2+s)z^3+z^4.
\tag{3}
$$

Consequently direct Laurent polynomial multiplication gives

$$
\begin{aligned}
K_{33}(t):=[q^3u^3]D(t;q,u)
&=\frac{2-t-t^{-1}}2
\left[a_3^2-(2+s)a_2^2+(2+2s)a_1^2-(2+s)\right]\\
&=1+t^3+t^{-3}
-\tfrac12\left(t^5+t^{-5}+t^6+t^{-6}+t^7+t^{-7}\right).
\end{aligned}
\tag{4}
$$

The [exact integer Laurent calculation](ward_native_rational_cycle_witness_28.py) reproduces (2)–(4) and the coefficient below. It uses no floating-point arithmetic and runs with `uv run research/n4-sym-index-dressed-entropy/work/ward_native_rational_cycle_witness_28.py`.

## Paired source

For $\nu=(6,1,1)$,

$$
F(t)=p_\nu(Z)p_\nu(Z^{-1})
=(2+t^6+t^{-6})(2+t+t^{-1})^2.
\tag{5}
$$

Its constant coefficient is $12$, its coefficients at exponents $\pm3$ vanish, and its coefficients at exponents $\pm5,\pm6,\pm7$ are respectively $4,6,4$. Equations (4)–(5) therefore give

$$
\boxed{
[q^3u^3]\mathcal R_2[p_6p_1^2p_{-6}p_{-1}^2]
=12-(4+6+4)=-2.
}
\tag{6}
$$

The source is the same power-sum product on both sides, and the contraction is complete. Hence same-source pairing alone does not restore nonnegative Taylor coefficients beyond the $p_1$ theorem. Any conversion from elementary or complete homogeneous positive packets to general power sums must retain its signs before estimation. The negative finite coefficient is not evidence for a failure of the large-rank entropy equality.
