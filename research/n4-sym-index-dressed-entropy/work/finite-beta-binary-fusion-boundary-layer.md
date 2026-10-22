# The complete fused core-face boundary layer

Date: 2026-10-22. The left scalar-fusion face left over by the exact physical completion has an endpoint expansion with a nonzero coefficient in every rank class modulo five. Its full label sum is controlled: the actual cap-source pressure increases toward the activation endpoint with derivative greater than \(1/3\), uniformly for sufficiently large \(N\). The endpoint calculation retains the microscopic vector zero and the exact hole multiplier; a first Taylor derivative at the grid would miss its sinc factor.

Let \(\mathfrak r_s\) be the actual scalar-source residue of the midpoint full-period reduction. After dividing out the common core value and tangent measure, the fused-face density is

$$
\boxed{
\mathcal E_{K,N}
=\mathcal C_{\xi_K,N}\,\mathfrak r_s
\left[1+O\!\left(\frac{\log^2 K}{K}\right)\right],
\qquad |\mathcal C_{\xi_K,N}|>0.3.
}
\tag{1}
$$

The coefficient is given explicitly below, and its nonzero bound is the companion [activation-class certificate](finite-beta-activation-class-gap.md). The estimates extend uniformly to the full folded \(N^{-5}\) boxes, with the exact hole factors retained. The independent old connector is controlled by [the steepness estimate](finite-beta-binary-core-connector-steepness.md). The final physical-current synthesis is separate; these new deductions await independent review.

## Physical face and activation coordinate

Use \(K=N-1\), \(L=-\beta-i\gamma\), \(\beta=\pi/\sqrt{15}\), \(\gamma=\pi/5\), and \(\delta=\beta/N^2\). Keep the complete physical \(W,R\), with \(W(px)=R(x)W(x)\), and the exact fusion source

$$
\Psi_j(z)=\mathcal W_S
\prod_{k\in S}W(z/w_k)W(z/(tw_k))
\left[1+\frac{R(z/w_k)R(z/(tw_k))}{A_k^S}\right].
\tag{2}
$$

Here \(S\) omits \(j\), and \(A_k^S\) is the actual spectator-only Bethe factor. The identity from [physical scalar-source cancellation](finite-beta-physical-scalar-source-cancellation.md) is

$$
E_j'(x)=\frac{r_\delta}{2\pi i}
\left[(b+i)\Psi_j(z_{j,\mathrm t})
-(a+i)\Psi_j(z_{j,\mathrm c})\right],
\tag{3}
$$

where \(a=-\beta/(4\gamma)\), \(b=\beta/\gamma\),

$$
z_{j,\mathrm t}=tp^{q_j-1},\qquad
z_{j,\mathrm c}=z_D(\gamma(3-q_j)).
\tag{4}
$$

Set

$$
c=\frac{5\beta}{4},\qquad
\alpha_N=\frac25-\frac{\delta}{c},\qquad
\mathfrak a=-\frac cL=\frac{25-5i\sqrt{15}}{32},
\qquad
\mathfrak b=1-\mathfrak a=\frac{7+5i\sqrt{15}}{32}
=\frac{a+i}{b+i}.
\tag{5}
$$

The left scalar labels satisfy \(q_j<\alpha_N\), and their exact radial displacement is

$$
z_{j,\mathrm c}=z_{j,\mathrm t}e^{-c(\alpha_N-q_j)}.
\tag{6}
$$

At the midpoint grid, \(q_j=(j+1/2)/K\). Let \(M\) be the number of active labels and write \(j=M-1-\ell\). For all sufficiently large \(N\),

$$
M=\left\lfloor\frac{2K}{5}+\frac12\right\rfloor,
\qquad
K(\alpha_N-q_j)=\xi_{K,N}+\ell,
\tag{7}
$$

with

$$
\xi_{K,N}=\xi_K-\frac{K\delta}{c},\qquad
\begin{array}{c|ccccc}
K\bmod5&0&1&2&3&4\\ \hline
\xi_K&1/2&9/10&3/10&7/10&1/10.
\end{array}
\tag{8}
$$

In particular, the endpoint offset stays bounded away from zero. This is the arithmetic offset used throughout the microscopic calculation.

## Exact two-insertion kernel

The midpoint identity \(A_k^S=R(w_j/w_k)\) is used in this section only for evaluating the source on that grid. It is not differentiated across a core box.

For \(s=(j-k)/K\) and additive displacement \(\zeta=\log(z/z_{j,\mathrm t})/L\), define

$$
R_0(s)=R(p^s),\qquad R_t(s)=R(tp^s),
\tag{9}
$$

and

$$
\boxed{
G_\zeta(s)=W(tp^{s+\zeta})W(p^{s+\zeta})
\left[
\frac1{R_t(s+\zeta)R_0(s+\zeta)}
+\frac1{R_0(s)}
\right].
}
\tag{10}
$$

Two uses of the exact \(p\)-shift of \(W\) give

$$
\frac{\Psi_j(z)}{\mathcal W_K}
=\prod_{k\ne j}\frac{G_\zeta((j-k)/K)}{W(p^{(j-k)/K})}.
\tag{11}
$$

The second denominator in (10) is fixed at \(s\), not \(s+\zeta\). It is the hole factor and is essential for the normal displacement.

At \(\zeta=0\),

$$
G_0(s)=W(tp^s)W(p^s)
\frac{1+R_t(s)}{R_t(s)R_0(s)}.
\tag{12}
$$

Near \(s=0\) the scalar pole, vector zero, and multiplier factors leave one simple zero. Thus

$$
g_N(s)=\frac{G_0(s)}{1-e^{2\pi is}}
\tag{13}
$$

is holomorphic and nonzero on a fixed neighborhood of the endpoint interval \([-3/5,2/5]\). The removable value at zero is included. The nearby parameter domains used below contain no further flavor row.

There is an exact periodic correction:

$$
G_\zeta(s)=G_0(s+\zeta)E_\zeta(s),
\qquad
E_\zeta(s)=
\frac{1+R_t(s+\zeta)R_0(s+\zeta)/R_0(s)}
{1+R_t(s+\zeta)}.
\tag{14}
$$

This isolates the moving zero without approximating the two-insertion multiplier by a one-insertion value.

## Exact microscopic zero product

Put \(\rho=K\zeta\). The complete set of spectator grid differences is the \(K\)-th root grid with its identity omitted. Therefore

$$
\boxed{
\prod_{k\ne j}
\frac{1-e^{2\pi i((j-k)/K+\zeta)}}
{1-e^{2\pi i(j-k)/K}}
=\frac{1-e^{2\pi iK\zeta}}
{K(1-e^{2\pi i\zeta})}.
}
\tag{15}
$$

For \(|\rho|\le D\log K\), analytic midpoint summation of the remaining factors gives

$$
\frac{\Psi_j(z_{j,\mathrm c})}{\Psi_j(z_{j,\mathrm t})}
=\mathcal M_N\!\left(\mathfrak a(\xi_{K,N}+\ell)\right)
\left[1+O\!\left(\frac{(\ell+1)^2}{K}\right)\right],
\tag{16}
$$

uniformly for \(0\le\ell\le D\log K\), where

$$
\boxed{
\mathcal M_N(\rho)
=e^{\rho H_N}\frac{e^{2\pi i\rho}-1}{2\pi i\rho}.
}
\tag{17}
$$

The quotient in (17) is entire. Its equivalent form is

$$
\frac{e^{2\pi i\rho}-1}{2\pi i\rho}
=e^{\pi i\rho}\frac{\sin\pi\rho}{\pi\rho}.
\tag{18}
$$

The phase \(e^{\pi i\rho}\) is part of the answer. In particular, the large-\(\ell\) growth of this zero product is \(e^{2\pi|\operatorname{Im}\rho|}\), not \(e^{\pi|\operatorname{Im}\rho|}\).

To define \(H_N\) without a logarithm ambiguity, put

$$
\Lambda_N(q)=\int_{q-1}^q\partial_s\log g_N(s)\,ds,
\qquad
J_N=\int_0^1
\partial_s\log R_0(s)\,
\frac{R_t(s)}{1+R_t(s)}\,ds,
\tag{19}
$$

and set

$$
H_N=\Lambda_N(\alpha_N)+J_N.
\tag{20}
$$

The first integral is continued through the removable point in (13). It fixes the natural phase of the full source. The expansion of the \(g_N\) product costs \(O(K\zeta^2)\), and that of (14) has the same cost. Moving \(q_j\) to \(\alpha_N\) introduces \(O((\ell+1)^2/K)\). Equation (15) handles every microscopic neighbor exactly; no \(K\)-dependent second derivative at the missing grid point is treated as a bounded Taylor coefficient.

## Natural source phase

Let \(w=e^{2\pi is}\), let \(h_N(w)\) be the complete affine multiplier series, and put \(r_t=\log t/L\), with the physical branch \(\log t=-\delta+2i\gamma\). Define

$$
h_{{\rm rem},N}(w)
=h_N(e^{2\pi ir_t}w)+\Log(1-w).
\tag{21}
$$

This removes the scalar-row mode. The [actual scalar-source calculation](finite-beta-binary-scalar-residue-asymptotic.md) fixes the analytic logarithm of the regularized gamma source and gives

$$
\begin{aligned}
\mathcal L_N(q)
&:=\int_{q-1}^q\partial_s
\log\!\left[(1-e^{2\pi is})W(tp^s)\right]ds\\
&=2\pi i(r_t+q)+i\pi
-\Log(1-e^{2\pi iq})
+h_{{\rm rem},N}(e^{2\pi iq}).
\end{aligned}
\tag{22}
$$

Using the affine formula for \(W(p^s)\) in (13) gives the exact identity

$$
\boxed{
\Lambda_N(q)=
\mathcal L_N(q)+i\pi(2q-1)-4\pi i+h_N(e^{2\pi iq}).
}
\tag{23}
$$

The factor \(1+R_t^{-1}\) has zero winding because \(|R_t^{-1}|<1/50\) on the real row. Also

$$
J_N=2\pi i-
\int_0^1\frac{\partial_s\log R_0(s)}{1+R_t(s)}\,ds,
\tag{24}
$$

since \(R_0(s)=-e^{2\pi is}e^{h_N(e^{2\pi is})}\). Equations (22)–(24), rather than a principal logarithm of a multiplier value, determine the phase in (20).

At zero regulator and \(q=2/5\), the leading terms are

$$
H_N=
\frac{\pi\sqrt{15}}2
-\log\!\left(2\sin\frac{2\pi}{5}\right)
-\frac{9\pi i}{5}+O(\epsilon),
\qquad
\epsilon=e^{-\pi\sqrt{15}/2}.
\tag{25}
$$

The full-mode value and its certified error, rather than (25) alone, enter the final five-class coefficient.

## Uniform cap-source pressure

It remains necessary to control labels farther from the endpoint; top-source geometric decay alone would not do that. For real \(0<q<\alpha_N\), put

$$
\zeta=\mathfrak a(\alpha_N-q),\qquad z=q+\zeta.
\tag{26}
$$

At zero regulator,

$$
\frac5{16}\le\operatorname{Re}z\le\frac25,
\qquad
-\frac{\sqrt{15}}{16}\le\operatorname{Im}z\le0.
\tag{27}
$$

The actual regulator changes these endpoints by \(O(\delta)\). The original core lies in the central affine strip and the fused outlier in the immediately adjacent scalar strip. No further flavor row is crossed.

Define the real continuum pressure \(V_N(q)\) by integrating the logarithmic modulus of the exact normalized kernel in (11) over \([q-1,q]\), with its integrable zero and pole factors retained. To control the periodic part, set

$$
B_N(v)=R_t(s)^{-1}\quad(v=e^{2\pi is})
=e^{-2\pi ir_t}(1-v^{-1})e^{-h_{{\rm rem},N}(v)}.
\tag{28}
$$

If \(\eta=e^{2\pi i\zeta}\), the correction in (14) has mean logarithm \(2\pi i\zeta+I_N(\zeta)\), where

$$
\begin{aligned}
I_N(\zeta)=\int_0^1\bigg\{
&\log\!\left[1+B_N(\eta w)\eta^{-1}
e^{h_N(w)-h_N(\eta w)}\right]\\
&-\log[1+B_N(\eta w)]\bigg\}\,ds,
\qquad w=e^{2\pi is}.
\end{aligned}
\tag{29}
$$

Both logarithms are their analytic branches near one. The mean of the moving zero contributes \(\log|\eta|=\operatorname{Re}(2\pi i\zeta)\). Differentiating the resulting exact pressure expression, and using (23), gives

$$
\boxed{
\begin{aligned}
V_N'(q)=\operatorname{Re}\bigg\{
&-h_N(e^{2\pi iq})-\mathfrak a I_N'(\zeta)\\
&+\mathfrak b\Big[
2\pi ir_t+4\pi iz-\Log(1-e^{2\pi iz})
+h_{{\rm rem},N}(e^{2\pi iz})+h_N(e^{2\pi iz})
\Big]\bigg\}.
\end{aligned}
}
\tag{30}
$$

All logarithmic branches in (30) are inherited from (22) and (29). A discarded purely imaginary term \(-i\pi(2q-1)\) has no effect on this real derivative.

There is a direct uniform positive lower bound. Put \(\kappa_0=\pi\sqrt{15}/2\). For \(z=r-iv\) in (27), \(R=e^{2\pi v}\ge1\) and \(\theta=2\pi r\in[5\pi/8,4\pi/5]\). The elementary inequalities

$$
4\pi v-\log(1+e^{2\pi v})\ge-\log2,
\qquad
-\arg(1-Re^{i\theta})\le\pi-\theta
\tag{31}
$$

give

$$
\begin{aligned}
\operatorname{Re}\left\{
\mathfrak b[2\pi ir_{t,0}+4\pi iz-\Log(1-e^{2\pi iz})]
\right\}
&\ge
\frac7{32}(\kappa_0-\log2)
-\frac{5\sqrt{15}}{32}\frac{3\pi}{10}\\
&>0.60.
\end{aligned}
\tag{32}
$$

The full-mode errors are smaller than this margin. The established Fourier coefficient bound with \(\epsilon<0.003\) gives

$$
|h_N|<0.037\quad(|w|=1),\qquad
|h_N|<0.110,\quad |w\partial_wh_N|<0.110
\quad(1\le|w|\le5).
\tag{33}
$$

The scalar-row theta product gives

$$
|h_{{\rm rem},N}|<0.04,\qquad
|w\partial_wh_{{\rm rem},N}|<0.04
\quad(1\le|w|\le5).
\tag{34}
$$

These bounds are uniform at the actual regulator for all sufficiently large \(N\). On the whole cap \(|\eta|<4.6\). Equation (28) then gives

$$
|B_N|<0.0063,\qquad
|v\partial_vB_N|<0.0034.
\tag{35}
$$

The first small term inside (29) has modulus below \(0.0074\). Differentiating the two logarithms explicitly, using (33) and (35), gives

$$
|I_N'(\zeta)|<0.1.
\tag{36}
$$

Thus the total error in (32) is less than

$$
0.037+|\mathfrak b|(0.110+0.04)
+|\mathfrak a|0.1+O(\delta)<0.24+O(\delta).
$$

We obtain the actual full-source monotonicity

$$
\boxed{V_N'(q)>\frac13,\qquad 0<q<\alpha_N.}
\tag{37}
$$

This is a bound on the complete fused source after the binary spectator sum. It does not estimate the cap by a pointwise first-mode approximation.

## Far-label tail and matching

The finite products in (11) have a uniform logarithmic Riemann-sum error \(O(\log K)\). To see the uniformity, remove the finitely many zero and pole factors in the compact two-strip domain. Their distances from the sampled spectator points are at least \(c/K\); the contacted point is omitted. The midpoint discrepancy applied to each truncated logarithm costs \(O(\log K)\). The remaining analytic factors and the nonzero binary bracket are uniformly regular. This also covers labels close to the lower core endpoint.

The cap and top pressures agree at \(q=\alpha_N\). Equation (37), together with the finite-product error, therefore yields a fixed \(A\) such that

$$
\boxed{
\left|\frac{\Psi_{M-1-\ell}(z_{M-1-\ell,\mathrm c})}
{\Psi_{M-1}(z_{M-1,\mathrm t})}\right|
\le K^A e^{-\ell/3},
\qquad 0\le\ell<M.
}
\tag{38}
$$

This supplies the missing full-label tail estimate. Choose \(D\log K\) labels with \(D\) fixed and large enough to absorb the polynomial in (38); the omitted tail is \(O(K^{-2})\) on the top endpoint scale. Inside this range use the exact microscopic formula (16).

The [scalar-residue endpoint theorem](finite-beta-binary-scalar-residue-asymptotic.md) gives, with \(R_N^*=R_t(\alpha_N)\),

$$
\frac{\Psi_{M-1-\ell}(z_{M-1-\ell,\mathrm t})}
{\Psi_{M-1}(z_{M-1,\mathrm t})}
=(R_N^*)^{-\ell}
\left[1+O\!\left(\frac{(\ell+1)^2}{K}\right)\right].
\tag{39}
$$

The actual exponential ratios in the microscopic series satisfy

$$
\left|(R_N^*)^{-1}e^{\mathfrak aH_N}\right|<0.46,
\qquad
\left|(R_N^*)^{-1}e^{\mathfrak a(H_N+2\pi i)}\right|<0.46.
\tag{40}
$$

These are included in the activation-class certificate. Thus both microscopic tails converge geometrically. Combining (16), (38), and (39) proves

$$
\frac{\sum_{j<M}\Psi_j(z_{j,\mathrm c})}
{\sum_{j<M}\Psi_j(z_{j,\mathrm t})}
=(1-(R_N^*)^{-1})
\sum_{\ell=0}^{\infty}(R_N^*)^{-\ell}
\mathcal M_N\!\left(\mathfrak a(\xi_{K,N}+\ell)\right)
+O\!\left(\frac{\log^2K}{K}\right).
\tag{41}
$$

This matching, rather than an extrapolation of a fixed-layer Taylor expansion, justifies the infinite label sum.

## Five nonzero coefficients

Define

$$
\boxed{
\mathcal C_{\xi,N}
=1-\mathfrak b(1-(R_N^*)^{-1})
\sum_{\ell=0}^{\infty}(R_N^*)^{-\ell}
e^{\mathfrak aH_N(\xi+\ell)}
\frac{e^{2\pi i\mathfrak a(\xi+\ell)}-1}
{2\pi i\mathfrak a(\xi+\ell)}.
}
\tag{42}
$$

This is a convergent one-dimensional Lerch-type series of the actual source. It can equivalently be written using two instances of \(\Phi(z,1,\xi)\), with arguments \((R_N^*)^{-1}e^{\mathfrak aH_N}\) and \((R_N^*)^{-1}e^{\mathfrak a(H_N+2\pi i)}\). No absolute value is taken before the signed subtraction in (42).

The companion certificate retains the full theta/Fourier data and the series tail. Uniformly for the actual small regulator, activation point, and offsets in (8), it proves the following lower bounds:

| \(K\bmod5\) | \(\xi_K\) | Lower bound for \(|\mathcal C_{\xi_{K,N},N}|\) |
| --- | --- | --- |
| \(0\) | \(1/2\) | \(1.71\) |
| \(1\) | \(9/10\) | \(6.93\) |
| \(2\) | \(3/10\) | \(0.344\) |
| \(3\) | \(7/10\) | \(3.66\) |
| \(4\) | \(1/10\) | \(0.625\) |

The exact top fusion sum is the scalar-source residue \(\mathfrak r_s\), after the common core value and tangent measure are removed. Equations (3), (41), and (42) therefore prove (1). Its coefficient preserves the phase of the scalar source and of the boundary orientation.

## The full folded box

The source estimates needed to extend the result off the midpoint are uniform over the whole cap, not just its last \(O(\log K)\) labels. On a complex polydisk \(|q_j-s_j|\le\eta_N=O(N^{-5})\), every spectator phase separation from the fused pair remains at least

$$
c\,\frac{\min(|k-j|,K-|k-j|)}K.
\tag{43}
$$

The exact hole factor obeys

$$
A_k^S=A_k^{\rm core}R(w_j/w_k),\qquad
\log A_k^{\rm core}=O(K\eta_N).
\tag{44}
$$

The fused lift ratio has modulus greater than \(100\) for all sufficiently large \(N\): equations (33)–(35) give \(|R_t^{-1}|<0.0063\), the core-shift multiplier has modulus at least \(e^{-0.110}\), and the hole modulus is at most \(e^{0.037}(1+o(1))\). Therefore its bracket in (2) has no zero in these complex polydisks.

The logarithmic derivative of each physical kernel is bounded by \(CK/d\) at a spectator separation \(d/K\). This follows by separating the finitely many nearby zero and pole factors; their orders are fixed and the gamma tail is normally convergent. Summing over the core pairs costs \(O(K^2\log K)\), over the two insertion rows costs \(O(K\log K)\), and the hole variations in (44) cost \(O(K^2)\). Consequently the complete exact source varies relatively by

$$
\boxed{
\exp[O(K^2\eta_N\log K)]=1+O(K^2\eta_N\log K)
}
\tag{45}
$$

uniformly over every active label and the entire cap endpoint path. This uses the full source (2); it does not differentiate a midpoint hole identity.

Equation (45) preserves the far-label envelope (38), while the endpoint terms have the same controlled relative variation. The two signed sums in (41) have bounded absolute-sum to endpoint ratios by (38)–(40), and the final coefficient is bounded away from zero. Hence integration over all folded boxes preserves (1), with the same \(O(\log^2K/K)\) error; \(K^2\eta_N\log K\) is smaller. The original source normalization, box tangent factors, and positive binary-lift orientations are unchanged.

This closes the actual fused-face comparison, including its common-dilation origin, microscopic hole product, far-label tail, and full-box stability. It does not make that face negligible: its nonzero coefficient retains the larger scalar-residue scale. The final combination with the remaining period and the independently suppressed old connector must use this coefficient and its sign.
