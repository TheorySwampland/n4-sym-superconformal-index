# From symmetric moments to a physical local field norm

## What changes

A symmetric $L_p$ estimate does not by itself control the $p$-th measurement moment at the same order. For a *smeared* field one can instead raise the order separately in each modular frequency band and remove the left weight. The change of exponent can be made at polynomial cost. The result pairs directly with a local state of order only slightly above one. For the cubic of [#117](../input/problem.md) this dispenses with an independent all-state Minkowski energy bound on the interacting point operator in the [earlier localization criterion][localization].

The estimate is conditional on a vacuum moment growth constant and a thermal local comparison. The [three-region theorem](contract.md) supplies the former from a single vacuum test. Neither constant is bounded here along the SYM sequence.

## A one-sided estimate

Fix a von Neumann algebra with faithful normal reference $\omega$, Haagerup density $h$ and symmetric $L_p$ spaces in the notation of [the contraction proof](contract.md). Use modular time $\sigma_t(x)=h^{it}x h^{-it}$. Let $X$ be a common symmetric element satisfying
$$
 \|X\|_{r,\omega}\le B r^u\qquad (2\le r<\infty),
 \quad u\ge0.
 \tag{1}
$$
By a common element we mean a single predual element $j(X)$ with compatible representations in every indicated space. For $f\in C_c^\infty(\mathbb R)$ let $X_f=\int f(t)\sigma_t(X)\,dt$ in those spaces. If $m>u$ is an integer, then for $r\ge2$ there exists $Y_r\in L_r(M)$ such that
$$
 \boxed{\displaystyle
 j(X_f)=h^{1/2}Y_r h^{1/2-1/r},\qquad
 \|Y_r\|_r\le C_{m,u} B r^u
                 \big(\|f\|_1+\|f^{(m)}\|_1\big).}
 \tag{2}
$$
In the bounded case $Y_r=X_f h^{1/r}$. More precisely, the right side of (2) can use
$$
 C_{m,u} B
 \left(r^u\|f\|_1+\sum_{2^j>r}2^{ju}
       \min\{\|f\|_1,2^{-jm}\|f^{(m)}\|_1\}\right).
 \tag{3}
$$

**Proof.** Use frequency convention $e^{it\lambda}$ for modular motion. Take a real smooth cutoff equal to one on $[-1,1]$ and zero outside $[-2,2]$. Split the Fourier multiplier of $f$ into a low part with this cutoff at the largest dyadic scale $\le r$ and differences at successive doubled scales $K>r$. For each piece $f_K$ use the larger order $l=\max(K,r)$ and the symmetric input coordinate $y_l$ with $j(X)=h^{(1-1/l)/2}y_l h^{(1-1/l)/2}$. The operator
$$
 Z_K=\int g_K(t)\,h^{it} y_l h^{-it}\,dt,\qquad
 \widehat g_K(\lambda)=e^{-\lambda/(2l)}\widehat f_K(\lambda)
$$
belongs to $L_l$, with norm at most $\|g_K\|_1 B l^u$. The sign is for the convention $\widehat f(\lambda)=\int f(t)e^{it\lambda}dt$. Dilation of the smooth frequency cutoff to unit scale leaves the additional exponential and a fixed number of its derivatives uniformly bounded since $K/l\le1$. The inverse-transform kernel has uniformly bounded $L_1$ norm by two integrations by parts. On a high piece one can also divide the multiplier by $(-i\lambda)^m$, with inverse-kernel norm $O_m(K^{-m})$. Thus
$$
 \|g_K\|_1\le C_m
 \begin{cases}
 \|f\|_1&\text{low piece},\\
 \min\{\|f\|_1,K^{-m}\|f^{(m)}\|_1\}&\text{high piece}.
 \end{cases}
$$

The exact identity is
$$
 j(X_{f_K})=h^{1/2} Z_K h^{1/2-1/l}.
$$
Indeed for a bounded input the band convolution is entire for modular translations and the multiplier $e^{-\lambda/(2l)}$ applies the shift $t=i/(2l)$. Hence $Z_K=h^{-1/(2l)}(h^{1/(2l)}X_{f_K}h^{1/(2l)})h^{1/(2l)}=X_{f_K}h^{1/l}$. First use analytic tests, or move the density powers at the analytic band convolution. Bounded inputs are dense at order $l$, and both sides in the claimed identity converge in $L_1$ by Hölder. Finally $Z_K h^{1/r-1/l}$ has $L_r$ norm at most $\|Z_K\|_l$. Sum these elements in $L_r$ to obtain $Y_r$. The frequency pieces sum to $f$ in $L_1$ by the same bounds without the shift. This proves (2)–(3).

## Pairing with a noncommuting state

Suppose $X_f$ is represented by a closed affiliated operator on the vacuum Hilbert space, with $\Omega$ in its domain and $j(X_f)=h^{1/2}(X_f\Omega)$ in the standard representation. For any normal state $\varphi$, take $p>1$, $q=p/(p-1)$, and let $L_q=\widetilde D_q(\varphi\Vert\omega)<\infty$. Then
$$
 \boxed{\displaystyle
  \varphi(X_f^* X_f)\le
     e^{L_q/p}\|Y_{2p}\|_{2p}^2.}
 \tag{4}
$$
Here $L_q$ denotes a divergence, and $L_r(M)$ a space. In density coordinates, finiteness of the sandwiched quantity means $h_\varphi=h^{1/(2p)} k h^{1/(2p)}$ for $k\in L_q^+$ with $\|k\|_q=e^{L_q/p}$. Use $h^{1/(2p)} k^{1/2}$ as a vector representative of $\varphi$. By (2) and faithfulness,
$$
 X_f\Omega=Y_{2p}h^{1/(2q)} .
$$
The set $h^{1/(2q)}M$ is dense in $L_{2q}$ by trace duality and faithfulness. Approximate $k^{1/2}$ there by $h^{1/(2q)}z_i$. Then $\Omega z_i$ converge in $L_2$ to the stated representative. By affiliation their images under $X_f$ equal $(X_f\Omega)z_i$ and converge in $L_2$ to $Y_{2p} k^{1/2}$. Closedness proves membership in the domain and Hölder proves (4). In particular we did not presume that the vacuum commutant orbit is a core for the operator. This argument controls a physical second moment without converting a symmetric $2p$-norm into an ordinary $2p$-th moment.

## Application to the local cubic

Take $\beta=1$ and the vacuum algebra of a double cone $B_R$ of radius $R\le1$. Assume the usual modular identification of the center field with its radial vector, the closed affiliated smear and density compatibility above, and local normality with divergence
$$
 L_q(R)=\widetilde D_q^{B_R}(\varphi_\beta\Vert\omega).
$$
These field and state inputs are distinct from convergence of the time-axis two-point OPE. Use the [symmetric estimate (2)](contract.md) with $d=3$, hence
$$
 X=R^3 O_N(0),\qquad B=\Xi_\alpha,\qquad
 u=18\cot\alpha .
$$
The symmetric $L_2$ norm is one in vacuum normalization. Only (1) for this **one** field is needed if another argument supplies it.

The modular orbit of the center has Minkowski time $\tau=\pm R\tanh(\pi t)$ and conformal scale $1-\tanh^2(\pi t)$. The sign depends on the modular-time convention. Thus for any fixed real smooth probability density $g$ supported in $(-1/2,1/2)$ there is a fixed smooth compact $f$, independent of $N,R$, such that
$$
 X_f=R^3\int_{\mathbb R}g(s)O_N(Rs,\mathbf0)\,ds .
$$
Here the field on the right is in real time. One takes $s=\pm\tanh(\pi t)$ and $f(t)=\pi g(s)(1-s^2)^{-2}$. The estimates apply also to the same tests in a smaller ball of radius $R'\le R$ with the **same** bound on the state divergence, by data processing.

Let $\mu_N$ be the entire positive real-time spectral measure at zero spatial separation, including both signs and any atom at zero. For $|\lambda|\le1$, $|\widehat g(\lambda)|\ge\cos(1/2)$. Apply (4) at radius $R'=R/(1+R\Lambda)$ to get
$$
 \boxed{\displaystyle
 \mu_N([-\Lambda,\Lambda])
 \le C_\alpha\,\Xi_\alpha^2 p^{36\cot\alpha}
           e^{L_q(R)/p}(R^{-1}+\Lambda)^6 .}
 \tag{5}
$$
In particular the ultraviolet power is the exact one for this dimension. No uniform Tauberian threshold is needed. KMS reflection and summation of the damped positive-frequency shells give, for $a=\min(\Re z,1-\Re z)>0$,
$$
 |G_N(z)|\le C_\alpha'\,\Xi_\alpha^2 p^{36\cot\alpha}
           e^{L_q(R)/p}(R^{-1}+a^{-1})^6 .
 \tag{6}
$$
At the physical point $-z_b$ this controls the term compared to the selected lift. Thus for the actual problem,
$$
 |H_N^\gamma(z_b)|\le |\mathcal D_N|
    + C_\alpha''\,\Xi_\alpha^2 p^{36\cot\alpha}
                    e^{L_q(R)/p} R^{-6}
$$
with $\mathcal D_N$ the signed branch change in [the strip identity](strip.md).

A polynomial bound on $\Xi_\alpha$, on $p$ and on $R^{-1}$, and $L_q(R)=O(p\log c_N)$ at just this $q$ suffice for the physical comparison and a polynomial bound on every polynomial real-frequency interval. In the [finite contour theorem](sector.md) this would control the **mass** hypothesis for a polynomial cutoff. It would leave the complex-measure approximation and its variation. There is no argument here that replaces those hypotheses by positivity of the real measure.

[localization]: https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/f94b4ebd44939461591aad7d4e1e8514ba9c7a06/research/n4-sym-thermal-bounce-polynomial-bound/work/shrinking-ball-midpoint.md
