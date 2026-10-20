# Relaxed thermal source transfer

Date: 2026-10-20. A universal exponential bound for the completed character source with one thermal denominator per source box would imply the full physical character target even if its unmarked bath has an arbitrary fixed finite-order essential singularity. Matching the partition pressure is unnecessary once the allowed degree factor is subexponential. This note proves that conditional reduction and explains why an additional thermal denominator per source box remains an obstruction to the same coefficient-majorant method. It does not establish the missing source estimate.

## Source hypothesis

Write $\mu=(d-b,\tau)$, where $\tau\vdash b$ and $d-b\ge\tau_1$. Use the complete extended source $\mathcal X_\tau^{\rm ext}(h)$ from [Growing character tail at generic parameters](ward-generic-growing-tail.md), whose degree-$d$ coefficient is $X_\mu$ in this valid-row range. Fix strict radii $\rho,Q,U<1$, and put $\delta=1-H$.

Suppose that there are finite constants $A,C$, a fixed $k>0$, and a numerical constant $L\ge1$ such that

$$
\boxed{
\|\mathcal X_\tau^{\rm ext}\|_{H,\rho,Q,U}
\le A f^\tau L^b\delta^{-b}\exp(C\delta^{-k}),
\qquad 0\le H<1.
}
\tag{1}
$$

Here $A,C,k$ may depend on the fixed strict radii, but not on $b$ or $\tau$. The exponential source base $L$ must be independent of the radii. The argument also applies if (1) bounds only the difference from the already controlled scalar comparison $R_\infty I$; that comparison contributes at most a fixed multiple of $p(d)f^\mu$.

An estimate for the homogeneous finite source before the external Cauchy contraction suffices. In particular, if the complete source of degree $r$ has the corresponding bound

$$
A L_0^r\delta^{-r}\exp(C\delta^{-k})
$$

in the dimension-weighted paired Schur norm, then the single-heat estimate in equation (15) of the cited note gives (1) with $L=2\max(1,L_0)$, after changing $A$. Thus the full rank sum and the original character normalization must be retained, but its bath pressure need not equal $\pi^2/6$.

If the external Cauchy factor has already been included, no extra exponential base is necessary. Suppose its complete Schur contractions obey

$$
\|\mathcal C_\eta\|_{H,\rho,Q,U}
\le A f^\eta L_0^{|\eta|}\delta^{-|\eta|}
\exp(C\delta^{-k}),
\qquad L_0>1.
$$

The Bernstein source identity is

$$
s_\tau[hV-1]
=\sum_{j=0}^b(-1)^j h^{b-j}s_{\tau/(1^j)}[V].
$$

For each $j$, the dimension sum of the skew Schur expansion is $f^{\tau/(1^j)}\le f^\tau$. Consequently its complete contraction is bounded by

$$
A f^\tau\exp(C\delta^{-k})
\sum_{r=0}^b(L_0/\delta)^r
\le\frac{L_0}{L_0-1}A f^\tau
(L_0/\delta)^b\exp(C\delta^{-k}).
$$

Thus (1) holds with $L=L_0$. This version applies directly to an already paired native rank block and retains its original source base.

## Dimension transfer

For $b\ge1$, choose

$$
H=\frac d{d+b},
\qquad
\delta=\frac b{d+b}.
\tag{2}
$$

Coefficient extraction in (1) gives

$$
\|X_\mu\|_{\rho,Q,U}
\le A f^\tau L^bH^{-d}\delta^{-b}
\exp\!\left[C\left(1+\frac db\right)^k\right].
\tag{3}
$$

The all-shape hook comparison proved in [Induced character normalization](ward-hall-induced-normalization.md) is

$$
f^\mu\ge2^{-b}\binom db f^\tau.
\tag{4}
$$

Also,

$$
H^{-d}
=\left(1+\frac bd\right)^d\le e^b,
\qquad
\binom db\ge\left(\frac db\right)^b.
$$

Since $b<d$, these inequalities imply

$$
\frac{H^{-d}\delta^{-b}}{\binom db}
\le e^b\left(1+\frac bd\right)^b
\le(2e)^b.
\tag{5}
$$

Therefore

$$
\boxed{
\|X_\mu\|_{\rho,Q,U}
\le A f^\mu(4eL)^b
\exp\!\left[C\left(1+\frac db\right)^k\right].
}
\tag{6}
$$

This transfer uses neither a sharp saddle estimate nor partition-number asymptotics.

## Complete degree allowance

The already proved [universal factorial-tail bound](ward-macdonald-factorial-tail.md) controls every shape with

$$
b\le\frac d{\log^2(d+2)}
$$

by

$$
A_0 f^\mu p(d)
\exp\!\left(\frac{20d}{\log(d+2)}\right).
\tag{7}
$$

On the complementary range, the remaining factor in (6) is at most

$$
\exp\!\left[C\bigl(1+\log^2(d+2)\bigr)^k\right].
\tag{8}
$$

For $d\ge1$, define

$$
a_d
=p(d)\exp\!\left(\frac{20d}{\log(d+2)}\right)
+\exp\!\left[C\bigl(1+\log^2(d+2)\bigr)^k\right],
\qquad a_0=1.
\tag{9}
$$

For every fixed $C,k$, one has $\log a_d=o(d)$. Combining (6)–(9), including the scalar comparison when necessary, proves

$$
\boxed{
\|X_\mu\|_{\rho,Q,U}
\le A' f^\mu a_d B^{\kappa_*(\tau)},
\qquad
B=4eL,
\qquad
\kappa_*(\tau)=\sum_{(i,j)\in\tau}\min(i,j).
}
\tag{10}
$$

Indeed $\kappa_*(\tau)\ge b$. The same $a_d$ works for every shape at the fixed strict radii; only its subexponential rate matters for the physical sum. The base $B$ is independent of all those radii.

Consequently, the positive supersymmetric majorant in [Physical activity and near-row character](ward-physical-character.md) would give convergence of the entire physical character expansion whenever

$$
H_{\rm phys}+B^2(1+H_{\rm phys})S+2B^2Z<1.
\tag{11}
$$

The scalar partition series in the original version is simply replaced by $\sum_da_dg^d$, with

$$
g=\frac{H_{\rm phys}+B^2(1+H_{\rm phys})S+B^2Z}{1-B^2Z}<1.
$$

Thus (1), if proved, closes the full character estimate required by that physical argument. A sharp $\mathcal Z(H)$ factor, or a pressure deficit relative to it, is not required.

## Extra denominator obstruction

The preceding relaxation concerns the bath factor, not the number of thermal denominators paid by each source box. To isolate the distinction, replace $\delta^{-b}$ in (1) by $\delta^{-pb}$ for a fixed $p>1$, and omit every bath factor. Even that positive majorant cannot produce a bound with fixed exponential source base and subexponential degree allowance by direct Cauchy extraction and the binomial dimension comparison.

For $b/d\to x\in(0,1)$, the optimal radius for $H^{-d}(1-H)^{-pb}$ is

$$
H=\frac1{1+px}.
$$

Stirling's formula gives the resulting normalized exponential rate

$$
\begin{aligned}
\phi_p(x)
&=\lim_{\substack{d\to\infty\\b/d\to x}}
\frac1d\log
\frac{\inf_{0<H<1}H^{-d}(1-H)^{-pb}}{\binom db}\\
&=(1+px)\log(1+px)-px\log(px)
+x\log x+(1-x)\log(1-x).
\end{aligned}
\tag{12}
$$

As $x\downarrow0$,

$$
\frac{\phi_p(x)}x
=(p-1)\log\frac1x-p\log p+p-1+O(x)
\longrightarrow+\infty.
\tag{13}
$$

Given any fixed proposed base $B_0$, choose a sufficiently small fixed $x>0$ so that $\phi_p(x)>x\log B_0$. At that density the extracted positive majorant divided by $\binom db B_0^b$ has positive exponential growth in $d$; no common $\exp(o(d))$ degree factor absorbs it. The harmless $2^b$ in (4) only changes $B_0$ and does not alter this conclusion.

This is an obstruction to the stated coefficient-majorant method, not a lower bound for $X_\mu$. Signed cancellation, a different dimension estimate, or an exact resummation of the source may eliminate the extra denominator. The useful remaining target is therefore a universal one-denominator source bound with any fixed finite-order thermal bath growth.
