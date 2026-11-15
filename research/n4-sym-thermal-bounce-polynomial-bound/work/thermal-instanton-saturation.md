# Thermal saturation of the protected instanton vertex

## Result and scope

The protected type-IIB eight-derivative interaction gives a concrete strongly coupled **ordinary thermal** instanton quantity whose saturation, radial integration, and coupling dependence can all be kept. It is the contribution of that interaction to the Euclidean black-brane free-energy density, not the local cubic two-point function.

Use the lattice-normalized Eisenstein series

\[
\mathfrak E_{3/2}(\tau)=
\sum_{(m,n)\ne(0,0)}\frac{v^{3/2}}{|m+n\tau|^3},
\qquad \tau=\frac{\theta}{2\pi}+iv,
\qquad v=\frac{4\pi N}{\lambda}.
\tag{1}
\]

At first order in the complete protected eight-derivative vertex, evaluated on the uncorrected ordinary Euclidean black D3-brane, its free-energy density is

\[
\boxed{
\delta f_{[8]}(T,\tau)
=-\frac{15\sqrt\pi}{1024}\sqrt N\,T^4\,
\mathfrak E_{3/2}(\tau).
}
\tag{2}
\]

The bracket $[8]$ specifies the effective-action order. The modular coefficient in this term is exact; equation (2) is not an exact formula for the complete thermal free energy. Its nonzero-charge part has the convergent sum

\[
\boxed{
\delta f_{[8]}^{\rm inst}
=-\frac{15\pi^{3/2}}{64}\sqrt N\,T^4\sqrt v
\sum_{k=1}^\infty k\sigma_{-2}(k)K_1(2\pi k v)\cos(k\theta).
}
\tag{3}
\]

Along $\lambda_N=\sqrt N$, at $\theta=0$,

\[
\boxed{
\delta f_{[8]}^{\rm inst}
=-\frac{15\pi^{3/2}}{128}\sqrt N\,T^4
e^{-8\pi^2\sqrt N}
\left[1+\frac{3}{64\pi^2\sqrt N}+O(N^{-1})\right].
}
\tag{4}
\]

The entire charge sum obeys this asymptotic. All fixed dilaton and theta derivatives remain an explicitly polynomial prefactor times the same exponential suppression. This is stronger than bounding a modular coefficient without evaluating its thermal vertex: here the sixteen-fermion saturation is represented by the nonzero background superinvariant, and its complete exterior radial integral is finite.

The normalized radial distribution at this order is $12u^{11}du$, where $u=z/z_h\in[0,1]$. It has no rank-growing localization toward the boundary. Its near-boundary power agrees with the $\rho^{11}d\rho$ of the completely saturated weak-coupling caloron measure, but no equality of the full two measures is inferred. The finite-temperature dictionary $z=\rho$ has only been justified near the boundary.

## Background invariant and saturation

In Einstein frame, write the uncorrected planar metric as

\[
ds_5^2=\frac{L_E^2}{z^2}
\left[f(z)d\tau_E^2+d\mathbf x^2+\frac{dz^2}{f(z)}\right],
\quad f(z)=1-(z/z_h)^4,
\quad z_h=(\pi T)^{-1}.
\tag{5}
\]

The sphere has radius $L_E$, and the five-form is the Freund–Rubin flux. With the curvature contraction convention of [Gubser, Klebanov and Tseytlin, hep-th/9805156v4, equations (17)–(25)](https://arxiv.org/html/hep-th/9805156v4), the relevant invariant on this background is

\[
\mathcal W=\frac{180}{L_E^8}u^{16}.
\tag{6}
\]

The five-form completion is relevant to the meaning of (6). The tensor $\mathcal T$ combines the irreducibly projected $\nabla F_5$ and $F_5^2$ terms, and the full invariant contains $C^4,C^3\mathcal T,\ldots,\mathcal T^4$. On the neutral product background $\mathcal T=0$, and the surviving value is (6). The explicit completion and the validity of this simplification for the neutral black-brane calculation are established in [Paulos, arXiv:0804.0763v2, sections 2.1 and 5](https://arxiv.org/html/0804.0763v2). It would not be legitimate to omit the completion when varying the background to obtain general KK fluctuation vertices.

The same completion has the superspace organization

\[
\int d^{16}\vartheta\,
\left[(\vartheta\Gamma^{MNP}\vartheta)
(\vartheta\Gamma^{QRS}\vartheta)
\mathcal R_{MNPQRS}\right]^4+\mathrm{c.c.},
\tag{7}
\]

in the metric/five-form sector. Each curvature factor supplies four Grassmann variables. Thus the nonzero thermal curvature supplies the degree sixteen required by the D-instanton vertex. At zero temperature the corresponding invariant vanishes on $AdS_5\times S^5$.

Equation (7) is a statement about the already integrated local D-instanton supervertex. It does not assert sixteen unlifted fermion modes in the ordinary antiperiodic thermal gauge path integral. In particular, it does not divide by the vanishing unsaturated vacuum instanton partition function. The relation between fermionic D-instanton saturation and the protected $R^4$ interaction is explicit in [Green and Gutperle, hep-th/9701093v3, sections 3–6](https://arxiv.org/html/hep-th/9701093v3).

## Coefficient and thermal integral

At fixed flux number, $L_E^4=4\pi N\alpha'^2$. Define the dimensionless coefficient

\[
\gamma_{[8]}(N,\tau)=
\frac{\mathfrak E_{3/2}(\tau)}{16(4\pi N)^{3/2}}.
\tag{8}
\]

Its tree component is $\zeta(3)/(8\lambda^{3/2})$, fixing the normalization against the known GKT coefficient in the problem's convention $g_{\rm YM}^2=4\pi g_s$. The modular completion of this protected interaction is also obtained from the large-rank vacuum correlator in [Chester et al., arXiv:1912.13365v2, section 2.1](https://arxiv.org/html/1912.13365v2#S2.SS1); only the coefficient of the local interaction is transferred here, not a claim of thermal nonrenormalization.

The leading Einstein prefactor is $L_E^3/(16\pi G_5)=N^2/(8\pi^2)$. Since $\sqrt{g_5}=L_E^5z^{-5}$, the on-shell correction per thermal volume is

\[
\begin{aligned}
\delta f_{[8]}
&=-\frac{N^2}{8\pi^2}\gamma_{[8]}
180 z_h^{-16}\int_0^{z_h}z^{11}\,dz\\
&=-\frac{15\pi^2}{8}N^2T^4\gamma_{[8]}.
\end{aligned}
\tag{9}
\]

This proves (2). The background correction does not need to be inserted again at this order: the uncorrected saddle is stationary at fixed boundary temperature and sources. The full fixed-temperature GKT calculation confirms the first-order on-shell evaluation. Dilaton and axion gradients induced by the modular coefficient change the action only at higher effective order.

The integral in (9) converges at the boundary and at the smooth Euclidean horizon. The zero-temperature reference invariant is zero, so no subtraction of a nonzero bulk $\mathcal W$ density is required. There is no distant-center divergence of this already resummed, homogeneous local-action contribution.

Dividing the radial integrand by its integral gives

\[
\boxed{
d\mu_{[8]}(u)=12u^{11}du,
\qquad
\mu_{[8]}([0,\varepsilon])=\varepsilon^{12}.
}
\tag{10}
\]

The same profile applies to every charge coefficient because $\tau$ is constant on the uncorrected background. In particular, a region $u\leq N^{-a}$ captures only $N^{-12a}$ of this specified contribution. Its bulk support is at $u=O(1)$ even on the target sequence. This supplies a concrete failure of a universal small-size-localization picture at this strong-coupling effective order.

Near the boundary $z/\rho\to1$, (9) has local density $z^{11}T^{16}dz$, while [caloron-residue-weight.md](caloron-residue-weight.md) gives $\rho^{11}\beta^{-16}d\rho$ after the complete weak core saturation. The matched power follows from the sixteen-variable saturation and scale invariance. It does not identify the weak rank potential $e^{-N\mathfrak F((\pi\rho T)^2)}$ with a strong-coupling factor.

## Charge normalization and uniform sum

For the lattice definition (1), Poisson summation gives

\[
\mathfrak E_{3/2}(\tau)
=2\zeta(3)v^{3/2}+\frac{2\pi^2}{3}v^{-1/2}
+8\pi\sqrt v\sum_{k\ne0}|k|\sigma_{-2}(|k|)
K_1(2\pi|k|v)e^{ik\theta}.
\tag{11}
\]

The coefficient $8\pi$ per signed Fourier mode follows directly from the all-pairs sum in (1) and agrees with the first line of Green–Gutperle equation (66). To fix the convention without relying on alternative normalizations, Mellin-transform the $n\ne0$ terms of (1), Poisson-sum $m$, and use

\[
\int_0^\infty
\exp[-n^2v^2t-\pi^2\ell^2/t]dt
=\frac{2\pi|\ell|}{|n|v}K_1(2\pi|n\ell|v).
\tag{12}
\]

The positive and negative divisors $n$ produce the factor two converting the single-image prefactor to $8\pi$ at charge $k=n\ell$. Pairing $k$ and $-k$ produces $16\pi$ multiplying $\cos(k\theta)$. Equation (3) follows.

For $x\geq x_0>0$, $K_1(x)\leq C_{x_0}x^{-1/2}e^{-x}$, and $\sigma_{-2}(k)\leq\zeta(2)$. Therefore, uniformly for sufficiently large $N$ on the target sequence,

\[
\left|\delta f_{[8]}^{\rm inst}\right|
\leq C\sqrt N\,T^4
\sum_{k\geq1}k^{1/2}e^{-8\pi^2k\sqrt N}
\leq C'\sqrt N\,T^4e^{-8\pi^2\sqrt N}.
\tag{13}
\]

The same estimate is uniform on every fixed compact complex theta strip. This complexification concerns the coupling angle, not the Euclidean insertion time of problem 117.

The $k=1$ Bessel expansion gives (4); the $k\geq2$ remainder is exponentially smaller than its displayed algebraic error. For any fixed nonnegative integers $a,b$,

\[
\boxed{
\left|\partial_{\Phi_0}^{a}\partial_\theta^{b}
\delta f_{[8]}^{\rm inst}\right|
\leq C_{a,b}N^{(a+1)/2}T^4e^{-8\pi^2\sqrt N},
\qquad \Phi_0=\log\lambda+\mathrm{constant},
}
\tag{14}
\]

because $\partial_{\Phi_0}=-v\partial_v$ and a fixed number of Bessel derivatives changes only the polynomial weight in $k v$. Differentiation is performed at fixed $N,T$, before substituting the sequence.

For example, the contribution to the theta susceptibility is positive:

\[
\chi_{[8]}^{\rm inst}:=
\left.\partial_\theta^2\delta f_{[8]}^{\rm inst}\right|_{\theta=0}
=\frac{15\pi^{3/2}}{64}\sqrt N\,T^4\sqrt v
\sum_{k\geq1}k^3\sigma_{-2}(k)K_1(2\pi kv)>0.
\tag{15}
\]

Its leading value equals the magnitude in (4). This is the susceptibility of the specified protected-interaction contribution, not a lower bound on the exact susceptibility after omitted effective interactions.

## A saturated marginal response

The local radial density of a single charge coefficient in (9) is proportional to $\sqrt v K_1(x)$, with $x=2\pi k v$. Its normalized logarithmic real-dilaton response is exactly

\[
\boxed{
\partial_{\Phi_0}\log[\sqrt vK_1(2\pi kv)]
=\frac12+x\frac{K_0(x)}{K_1(x)}.
}
\tag{16}
\]

The same derivative applies to its radially integrated thermal free-energy coefficient. The effective real-dilaton charge with the action-insertion sign is the negative of (16). Its magnitude equals $x+O(x^{-1})$, rather than exactly the bare action $x$.

The independent [saturated Ward calculation](saturated-instanton-ward.md) derives the same Bessel ratio in a protected vacuum coefficient and proves $x<\frac12+xK_0(x)/K_1(x)<x+1/2$. That note also distinguishes derivatives of an unnormalized saturated amplitude from the physical marginal insertion, including coupling-dependent saturators and contact terms. In the present calculation the thermal saturation is already encoded in the local vertex, so (16) is an actual coupling response of the defined thermal effective-action contribution. It does not define the unsaturated fixed-size vacuum functional assumed in the earlier conditional OPE argument.

The DBI-plus-corrected-dilaton potential of [caloron-strong-coupling.md](caloron-strong-coupling.md) is a different object: it gives the position-dependent action of a bare probe in the corrected background. Equation (2) includes the nonzero background supervertex that saturates the instanton fermions. Treating the former as the complete thermal instanton density omits the latter. Their corrections organize at different stages of the effective description and should not be multiplied or identified without a matched expansion.

## Remaining step for the cubic probe

The natural next local-action calculation is the complete quadratic variation of the protected eight-derivative superinvariant in the actual dimension-three KK scalar, including its metric/five-form mixture, background shift, and normalization. The absence of $\mathcal T$ on the background does not set its first or second variations to zero. The resulting thermal two-point correction can carry singular behavior in a fixed-order continuation even though (2) is finite.

Neither (13) nor (14) bounds the bounce amplitude: the time-dependent KK vertex and its entire high-frequency response are absent from the free-energy calculation. More generally, (2) is only one derivative order. A remainder that is small on the real Euclidean exterior is not automatically small on the selected continued branch. The all-order thermal response and a rank-uniform continued remainder remain the requirements for problem 117.

This calculation nevertheless supplies a definite strong-coupling thermal saturation and all-charge sum, with the same small-size power as the weak measure and a different global radial distribution. It replaces an unspecified strong-coupling prefactor at this effective order by an explicit one, while leaving the exact SYM proposition unresolved.
