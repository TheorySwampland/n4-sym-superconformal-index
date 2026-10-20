# A growing signed cap slab of the binary core packet

Date: 2026-10-20. At the actual regulator \(\delta_N=\beta/N^2\), a fixed, contact-free slab of the physical cap has a nonzero signed integral after the complete binary core sum. Its modulus exceeds the signed strip integral by at least \(cK^{-1/2}e^{K/10}\), where \(K=N-1\). Both statements remain true after the same \(2^K\) polynomial-width core boxes are integrated. The slab has an open endpoint: its asymptotic is a boundary term and does not imply a full-cap or full-angle lower bound. The new deduction awaits independent review.

The input is the complete-source analytic factorization and strip theorem in [the binary-core strip calculation](finite-beta-binary-core-strip-saddle.md). The [exact contact completion](finite-beta-binary-core-contact-completion.md) gives the finite-regulator residue and core-boundary terms required when the rest of the cap is restored. No source mode is omitted here.

## Parameter and physical slab

Use

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\gamma=\frac{\pi}{5},\qquad
L=-\beta-i\gamma,\qquad p=e^L,\qquad
\delta_N=\frac{\beta}{N^2},\qquad K=N-1.
\tag{1}
$$

Write

$$
\nu=\frac{\sqrt{15}}4,\qquad
d=\frac7{20}+i\nu,\qquad
u(\lambda)=-1-d\lambda.
\tag{2}
$$

The cap with increasing physical angle is \(z=p^{u(\lambda)}\), \(0\le\lambda\le5\). Indeed,

$$
\frac{\theta(\lambda)}{\gamma}=1+\frac85\lambda,\qquad
\log|z|=\beta-\frac{2\beta}{5}\lambda,\qquad
d\log z=-Ld\,d\lambda.
\tag{3}
$$

Fix the closed parameter interval

$$
\lambda_-=\frac1{40},\qquad
\lambda_+=\frac1{20},\qquad
u_+=u(\lambda_+).
\tag{4}
$$

Its physical angles satisfy \(1.04\le\theta/\gamma\le1.08\). All binary core coordinates remain on their strip lifts. The contact classification in the companion completion note shows that no correction acts on this slab: the first active left \(t\)-band has \(\theta/\gamma=3-q_j>13/5\), the active left \(v\)-band is still farther away, and the right bands occur near the other end of the cap. The remaining selected \(tp,vp\) edges do not lower this product contour. These separations persist uniformly for folded core boxes of width \(N^{-5}\).

Thus the coupled physical representative on this slab is exactly the product representative, including its Jacobian. This fact concerns the short interval (4), without assuming that the entire cap is a product contour.

## Complete binary source

Retain \(c_N,h_N,P_N,g_{0,N}\) from the strip calculation. Explicitly, the complete physical pair and multiplier obey

$$
\begin{aligned}
W_N(p^x)
&=c_N e^{i\pi x^2+x h_N(e^{2\pi ix})+v_N(e^{2\pi ix})}
(2\sin\pi x)^2,\\
R_N(p^x)&=-e^{2\pi ix}e^{h_N(e^{2\pi ix})},\\
h_N(w)&=\sum_{n\ge1}C_{n,N}(w^n-w^{-n}),\\
P_N(u)&=\sum_{n\ge1}\frac{C_{n,N}}{2\pi in}
(e^{2\pi inu}+e^{-2\pi inu}),\qquad
P_N'(u)=h_N(e^{2\pi iu}).
\end{aligned}
\tag{5}
$$

All these quantities are evaluated at \(\delta_N\). Put

$$
\epsilon=e^{-\pi\sqrt{15}/2}<0.003.
$$

The established full-mode estimate is

$$
|C_{n,N}|\le\frac{6\epsilon^n}{n(1-\epsilon^5)}.
\tag{6}
$$

The logarithm of

$$
J_N(w)=\frac{1-w e^{h_N(w)}}{1-w}
\tag{7}
$$

is analytic on \(1/2\le |w|\le2\), with its branch determined by \(|J_N-1|<0.2\). Its constant Laurent coefficient is \(g_{0,N}\).

At the exact folded midpoint grid

$$
s_j=\frac{j+1/2}{K},\qquad 0\le j<K,
$$

all core-only Bethe factors equal one. Consequently the complete binary interaction packet is exactly

$$
H_{K,N}(u)=
\prod_{j=0}^{K-1}
\left[W_N(p^{u-s_j})+W_N(p^{u-s_j+1})\right].
\tag{8}
$$

The strip calculation proves the analytic identity with controlled remainder

$$
H_{K,N}(u)=
8c_N^K e^{K(g_{0,N}+i\pi/3)-i\pi/(12K)}
\cos^3(\pi Ku)\,
e^{K[i\pi u^2+P_N(u)]}a_{K,N}(u),
\tag{9}
$$

where \(a_{K,N}=1+O(K^{-1})\), including each fixed analytic derivative, on a fixed smaller annulus in the variable \(w=e^{2\pi iu}\). Formula (9) holds through the vector zeros and retains all source modes.

On (4),

$$
1<e^{2\pi\nu/40}\le |w|
\le e^{2\pi\nu/20}<\sqrt2.
\tag{10}
$$

There is a fixed positive margin to the boundary of the analytic annulus. Since \(\operatorname{Im}u=-\nu\lambda<0\),

$$
8\cos^3(\pi Ku)
=e^{3\pi iKu}
\left[1+O(e^{-2\pi\nu\lambda_-K})\right]
\tag{11}
$$

uniformly on the slab, with the corresponding fixed-derivative bounds after a slightly smaller exponential rate is chosen.

Define

$$
\mathcal B_N=c_N e^{g_{0,N}+i\pi/3},\qquad
\Phi_{3,N}(u)=i\pi(u^2+3u)+P_N(u).
\tag{12}
$$

Combining (9)--(11) gives

$$
H_{K,N}(u(\lambda))
=\mathcal B_N^K e^{K\Phi_{3,N}(u(\lambda))}
\left[1+O(K^{-1})\right].
\tag{13}
$$

The remainder is analytic and uniform. The phase in (12) is the actual complete-source phase of the dominant third harmonic on this slab.

## Signed endpoint asymptotic

The real part of the phase increases strictly along (4). Set \(a=7/20\). Its quadratic part has the exact derivative

$$
\frac{d}{d\lambda}\operatorname{Re}
\{i\pi[u(\lambda)^2+3u(\lambda)]\}
=\pi\nu(1-4a\lambda).
\tag{14}
$$

For \(R=\sqrt2\), (6) implies

$$
\sup_{R^{-1}\le |w|\le R}|h_N(w)|
\le
\frac{12\epsilon R}
{(1-\epsilon^5)(1-\epsilon R)}.
\tag{15}
$$

The right side times \(|d|\) is less than \(0.06\). Since the right side of (14) is at least \(0.93\pi\nu>2.79\), one has, uniformly for all sufficiently large \(N\),

$$
\frac{d}{d\lambda}\operatorname{Re}\Phi_{3,N}(u(\lambda))>2.
\tag{16}
$$

In particular,

$$
V_N:=\Phi_{3,N}'(u_+)
=i\pi(2u_++3)+h_N(e^{2\pi iu_+})
\tag{17}
$$

is bounded and bounded away from zero. The endpoint version of integration by parts now applies directly to the complete complex phase. With
\(\phi_N(\lambda)=\Phi_{3,N}(u(\lambda))\), one has \(\phi_N'=-d\Phi_{3,N}'\), and

$$
\int_{\lambda_-}^{\lambda_+}
e^{K\phi_N(\lambda)}
[1+O(K^{-1})]\,d\lambda
=
\frac{e^{K\phi_N(\lambda_+)}}
{K\phi_N'(\lambda_+)}
[1+O(K^{-1})].
\tag{18}
$$

The lower endpoint has a fixed exponential loss by (16). The error estimate follows from one further integration by parts and the uniform analytic derivatives; equivalently, its absolute envelope has integral \(O(e^{K\operatorname{Re}\phi_N(\lambda_+)}/K)\).

The conditional physical slab integral, with its increasing-angle orientation, is therefore

$$
\boxed{
\begin{aligned}
\mathfrak C_{K,N}
&:=
-\frac{Ld}{2\pi i}
\int_{\lambda_-}^{\lambda_+}H_{K,N}(u(\lambda))\,d\lambda\\
&=
\frac{L}{2\pi i K V_N}
\left[\mathcal B_N e^{\Phi_{3,N}(u_+)}\right]^K
[1+O(K^{-1})].
\end{aligned}}
\tag{19}
$$

Its coefficient is nonzero. This is a signed integral, rather than a statement about the absolute value of the integrand.

## Comparison with the signed strip

The same packet has the established physical strip integral

$$
\mathfrak B_{K,N}
=-\frac{3L}{\pi i}\,
\mathcal A_N^K
\sqrt{\frac{2\pi}{-KD_N}}\,[1+O(K^{-1})],
\tag{20}
$$
$$
\mathcal A_N=c_N e^{g_{0,N}+P_N(1/2)+i\pi/12},
\qquad D_N=2\pi i+P_N''(1/2),
\qquad \operatorname{Re}D_N\le-2\pi\epsilon.
\tag{21}
$$

The square root is the Gaussian branch with \(\operatorname{Re}(-D_N)>0\). Define

$$
\Gamma_N=\Phi_{3,N}(u_+)-P_N(1/2)+\frac{i\pi}{4}.
\tag{22}
$$

Division of the two actual signed formulas gives

$$
\boxed{
\frac{\mathfrak C_{K,N}}{\mathfrak B_{K,N}}
=-\frac{1}{6V_N}
\sqrt{\frac{-D_N}{2\pi K}}\,
e^{K\Gamma_N}[1+O(K^{-1})].}
\tag{23}
$$

Its exponential gain is uniformly positive. The exact quadratic contribution is

$$
\operatorname{Re}\{i\pi(u_+^2+3u_+)\}
=\pi\nu\lambda_+(1-2a\lambda_+).
\tag{24}
$$

From (6),

$$
\sup_{R^{-1}\le |e^{2\pi iu}|\le R}|P_N(u)|
\le\frac{6\epsilon R}
{\pi(1-\epsilon^5)(1-\epsilon R)}.
\tag{25}
$$

Using \(R=\sqrt2\) for \(u_+\) and \(R=1\) for \(1/2\) shows

$$
|P_N(u_+)-P_N(1/2)|<0.02.
$$

Since \(\lambda_+=1/20\), \(1-2a\lambda_+=0.965\), and \(\pi\nu>3\), (22)--(25) imply

$$
\operatorname{Re}\Gamma_N>0.12.
\tag{26}
$$

The limiting coefficients in (17) and (21) are finite, with nonzero denominators and Gaussian coefficient. In particular, there is a fixed \(c>0\) such that

$$
\left|\frac{\mathfrak C_{K,N}}{\mathfrak B_{K,N}}\right|
\ge cK^{-1/2}e^{K/10}
\tag{27}
$$

for all sufficiently large \(N\). An exponential absolute cap gap relative to this complete binary-core strip packet is therefore false already on a contact-free piece of the actual cap.

For orientation only, the bare quadratic gain along the cap would be \(\pi\nu\lambda(1-2a\lambda)\). Its maximum is at \(\lambda=5/7\). This algebraic identity is not a bound for the complete source there: the proof above controls \(P_N\) only on the fixed slab (4), and makes no extrapolation to that point or to the cap midpoint.

## Integration over all binary core boxes

Perturb the folded coordinates to \(q_j=s_j+d_j\), \(|d_j|\le\eta_N\), and retain both physical strip lifts of every core coordinate. With

$$
A_j^{\mathrm{core}}
=\prod_{\ell\ne j}R_N(p^{q_j-q_\ell}),
\qquad a_j=\log A_j^{\mathrm{core}}=O(K\eta_N),
\tag{28}
$$

the complete binary source is exactly

$$
\mathcal W_K(p^{\mathbf q})
\prod_{j=0}^{K-1}
W_N(p^{u-q_j})
\left[1+e^{-a_j}R_N(p^{u-q_j})\right].
\tag{29}
$$

This includes the variation of the core-core lift multipliers. The analytic division in the strip proof writes the bracket in (29) as its one displaced simple zero times a nonzero analytic factor. Its zero shifts by \(O(K\eta_N)\), while each vector zero shifts by \(O(\eta_N)\). On the slab (10), all three original root sets lie on \(|w|=1\), separated from the evaluation points by a fixed positive distance. Their products therefore change relatively by \(1+O(K^2\eta_N)\). The logarithm of the remaining analytic factor changes by \(O(K^2\eta_N)\), and the original core factor changes relatively by \(1+O(K^3\eta_N)\), exactly as in the strip proof.

Consequently the entire conditional slab integrand changes relatively by

$$
O(K^3\eta_N)
\tag{30}
$$

uniformly. The absolute envelope of (13) integrates on the same \(K^{-1}\) scale as the nonzero leading term (19), by (16). Thus (30) also bounds the relative error of the signed integral. No absolute sum over the \(2^K\) lift patterns is introduced.

Choose physical core angle intervals of length

$$
\varepsilon_N=N^{-5},\qquad \eta_N=O(\varepsilon_N),
\tag{31}
$$

with both strip lifts included, and leave the outlier free on (4). Denote their union by \(\mathcal P_N^{\mathrm{bin,slab}}\). Let \(T_J=-L/\gamma\) and retain the original fugacity and Weyl normalization \(\mathscr N_{N,\delta_N}\). The integrated physical top form is

$$
\boxed{
\begin{aligned}
\int_{\mathcal P_N^{\mathrm{bin,slab}}}\Omega_N
={}&
\mathscr N_{N,\delta_N}\,
\mathcal W_K(\widetilde{\mathbf w})
\left(\frac{\varepsilon_NT_J}{2\pi i}\right)^K\\
&\times
\frac{L}{2\pi iKV_N}
\left[\mathcal B_Ne^{\Phi_{3,N}(u_+)}\right]^K
[1+O(K^{-1})].
\end{aligned}}
\tag{32}
$$

Here \(K^3\eta_N=O(N^{-2})\) is smaller than the endpoint error. The prefactor on the first line is exactly the one for the integrated binary strip packet. Hence (23) and (27) also hold for the ratio of the two integrated physical subcurrents, with the same leading coefficient.

The known core-grid weight has quadratic rate \(3\beta/2\); all extra factors in (32) have logarithms \(O(N\log N)\). Thus

$$
\lim_{N\to\infty}\frac1{N^2}
\log\left|
\int_{\mathcal P_N^{\mathrm{bin,slab}}}\Omega_N
\right|=\frac{3\beta}{2}.
\tag{33}
$$

The gain in (27) distinguishes the slab and strip at order \(N\), while their quadratic rates agree.

## Boundary limitation

The leading term in (19) is the value of an endpoint primitive at the artificial cut \(\lambda_+\). When an adjacent cap interval is added, its lower-endpoint expansion has the opposite sign at exactly this cut. Smooth subleading endpoint terms match in the same way. A large signed open-slab integral can therefore cancel against the adjacent slab without contradicting any formula above.

For the complete physical angle, the contact-completion identity additionally requires scalar fusion residues and differences of contacted-core box-boundary connectors. The inactive companion core lift does not cancel those connectors by itself. Formula (32) proves nonvanishing only for its specified physical subcurrent. It neither establishes a dominant full-cap saddle nor a full-angle or full-core pressure lower bound.
