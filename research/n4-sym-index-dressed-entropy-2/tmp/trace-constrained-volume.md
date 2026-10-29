# A retained source-volume floor at the basic pressure

Date: 2026-10-28. Sixteenth analytic batch, starting from `5427491`. Status: a new lower bound for the actual constrained canonical source volume, awaiting independent review. The full exploration entry, sixteenth coordination, and completion requirement were read. The proper-trace and all-end regularity theorems are closed inputs. No parameter scan or unchanged-proof rerun was used.

After removing only the isolated rank-$N$ basic packet, the positive canonical source volume still has lower quadratic rate at least $2P_0$ along $N=3m$. The witness is a polynomial-size open set near three coincident copies of the rank-$m$ basic grid. It lies inside the actual near-physical Bethe target. Its full gamma source, dynamic theta factors, vector zeros, original Cartan factor, Weyl normalization, and gauge volume are all included.

This rules out a strict $2(P_0-\varepsilon)$ upper bound for this unprojected norm. It does not rule out the endpoint $2P_0$, estimate the signed remainder, or survive the exact removal of the whole zero-center branch discussed below.

## Actual constrained mass

Keep the common supporting sequence of [the standard theorem](../work/soft-regulator-pressure.md), including its later permitted fine phase selection. Thus
\[
\tau_N\longrightarrow-\frac5{24}+\frac{i\log4}{2\pi},
\qquad \alpha_N\longrightarrow-\frac{17}{36},
\]
\[
\alpha_N=A_N^{\rm hor}+\frac{\tau_N}{2Q_N},
\qquad A_N^{\rm hor}\longrightarrow-\frac{17}{36}.
\tag{1}
\]
Here $A_N^{\rm hor}$ is a real coordinate, distinct from the Bethe multipliers $A_i$.

Use additive gauge coordinates $u_i$, with $u_N=0$ and $z_i=e^{2\pi i u_i}$. The exact source top form is the closed input
\[
\omega_N=c_NG_N\,d\mu,
\qquad c_N=\frac{\mathcal I_1^{N-1}}{N!},
\qquad
G_N=\mathcal W_N\prod_{i<N}
\frac{\theta_p(z_iA_i)}{\theta_p(z_i)}.
\tag{2}
\]
It is holomorphic over finite nonzero targets on the proper graph resolution, as proved in [the coherent trace note](coherent-bethe-trace.md).

Fix $a>0$ and put $r_N=N^{-a}$. The target condition used here is
\[
\Omega_N=\left\{u:
|A_i(u)^{-1}-1|<r_N\quad(1\le i<N)\right\}.
\tag{3}
\]
Let $\mathcal U_{{\rm basic},N}$ be the complete local continuation of the isolated rank-$N$ basic packet on this common target disk. Use its established polynomial target chart, on which distinct particles remain separated by at least $c/N$. The positive mass under consideration is
\[
M_N^{\rm rem}
=\int_{\Omega_N\setminus\mathcal U_{{\rm basic},N}}
|\omega_N|^2_{\rm can}.
\tag{4}
\]
All other proper components and contact strata remain in (4). This is a volume on the complex gauge space constrained by the actual Bethe map. It is not the original unitary-gauge total variation.

## Exact replicated center

Take $N=3m$ and label the particles by $(j,b)$, where $0\le j<m$ and $b\in\{-1,0,1\}$. At the center put
\[
h_j=\frac{j\tau_N}{m},
\qquad u^0_{j,b}=h_j,
\tag{5}
\]
and choose $(0,0)$ as the anchor.

For the source-carry convention $T_i\mathcal W_N=A_i\mathcal W_N$, the exact pair multiplier is
\[
R_N(u)=
\frac{\theta_0(u+2\alpha_N;\tau_N)
\theta_0(u-\alpha_N;\tau_N)^2}
{\theta_0(u-2\alpha_N;\tau_N)
\theta_0(u+\alpha_N;\tau_N)^2},
\qquad A_i=\prod_{l\ne i}R_N(u_i-u_l).
\tag{6}
\]
In particular $R_N(0)=-1$. The ordinary rank-$m$ basic grid obeys
\[
\prod_{l\ne j}R_N(h_j-h_l)=1.
\]
Each row at (5) consequently has two self-cluster factors $R_N(0)$ and three copies of every other basic factor. Therefore
\[
\boxed{A_i(u^0)=1\quad\text{for every particle}.}
\tag{7}
\]
The source vanishes there because particles coincide. This does not remove a neighborhood of (5) from the positive mass (4).

All pair differences in (5) lie on the vertical subgroup circle. The horizontal coordinates of the electric divisors tend to $\pm17/36$ and $\pm1/18$ modulo one. They stay a fixed distance from that circle. Thus $R_N$, its reciprocal, and every fixed derivative are uniformly bounded on one fixed tubular neighborhood of the entire circle. There is no contact denominator in the following row estimates.

## Internal response and the anchor factor

Write $K_N(u)=\partial_u\log R_N(u)$ and
\[
S_{m,N}=\sum_{j=0}^{m-1}K_N(h_j).
\]
The exact mean on the basic circle is
\[
\int_0^1K_N(\tau_N t)\,dt=\frac{2\pi i}{\tau_N}.
\tag{8}
\]
One way to evaluate it is to use the modular coordinate $u/\tau_N$. The positive shifts $\alpha_N/\tau_N$ and $2\alpha_N/\tau_N$ lie strictly between the horizontal theta divisors, uniformly on this supporting family. The horizontal mean of the odd theta logarithmic derivative is $-\pi i$ at either positive shift and $+\pi i$ at either negative shift. In the four terms of (6), the means add to $2\pi i$. The modular Gaussian derivatives cancel because both the total shift coefficient and its first moment vanish.

Uniform strip analyticity then makes the trapezoidal alias error exponentially small:
\[
S_{m,N}=\frac{2\pi i m}{\tau_N}
\left[1+O(e^{-cm})\right].
\tag{9}
\]
This is a new internal-cluster estimate; no assertion about the unknown nonstandard determinant is used.

For the displacement $v_{j,b}=b$, the linearized logarithmic row map satisfies exactly
\[
(D\log A)_{u^0}v=3S_{m,N}v.
\]
Indeed the offsets in each cluster sum to zero. Define its normalized eigenvalue by
\[
\lambda_N=\frac{3S_{m,N}}{2\pi i}
=\frac{N}{\tau_N}\left[1+O(e^{-cm})\right].
\tag{10}
\]
In particular $cN\le|1+\lambda_N|\le CN$ for large $N$. This factor is needed for the dynamic theta numerator at the two nonanchor particles of the anchor cluster; replacing that numerator by one would miss it.

## An actual polynomial box

Choose
\[
\epsilon_N=N^{-(a+6)},\qquad
\rho_N=\epsilon_NN^{-3},
\qquad u^\epsilon_{j,b}=h_j+b\epsilon_N.
\tag{11}
\]
Let $B_N$ be the product of the $N-1$ additive disks of radius $\rho_N$ centered at these nonanchor coordinates, keeping the anchor fixed at zero.

The row derivative bound from (6) gives, uniformly on $B_N$,
\[
|\log A_i|\le CN\epsilon_N,
\qquad |A_i^{-1}-1|<r_N.
\tag{12}
\]
The local logarithms are chosen at $A_i(u^0)=1$. Thus $B_N\subset\Omega_N$. Distinct particles in each cluster have separation comparable to $\epsilon_N$, and different clusters have separation at least $c/m$. Since $\epsilon_N=o(1/N)$, this box is disjoint from the continued rank-$N$ basic packet. It is an ordinary chart of the graph resolution, so its canonical volume is computed by the original additive coordinates without an exceptional Jacobian.

For $j\ne0$, the distance from $h_j$ to the period lattice is at least $c/m$. Equation (12) therefore gives
\[
\prod_{\substack{j\ne0\\b=-1,0,1}}
\left|
\frac{\theta_p(z_{j,b}A_{j,b})}{\theta_p(z_{j,b})}
\right|=\exp\!\left[O(N^3\epsilon_N)\right].
\tag{13}
\]
At $j=0$, $b=\pm1$, expansion at the replicated center uses (10):
\[
u_{0,b}+\frac{\log A_{0,b}}{2\pi i}
=b(1+\lambda_N)\epsilon_N
+O(N\epsilon_N^2+N\rho_N).
\]
Both the numerator and denominator theta functions have their simple zero at the same local period point. Consequently
\[
\left|
\frac{\theta_p(z_{0,b}A_{0,b})}{\theta_p(z_{0,b})}
\right|
=|1+\lambda_N|\,[1+o(1)]
\asymp N,
\tag{14}
\]
uniformly throughout $B_N$. Equations (13)–(14) retain all dynamic theta factors and give only a polynomial change in the source modulus.

## Complete source on the box

Let $F_N(v)$ denote the complete physical unordered-pair gamma factor, so that
\[
\mathcal W_N(u)=\prod_{i<l}F_N(u_i-u_l).
\]
Its vector divisor at zero has the uniform expansion
\[
F_N(v)=q_Nv^2[1+O(v)],
\qquad c\le|q_N|\le C.
\tag{15}
\]
The scalar and repeated electric factors are regular and nonzero there. Away from the vector divisor on the basic circle,
\[
|\partial_v\log F_N(v)|
\le C\left(1+\operatorname{dist}(v,\mathbb Z+\tau_N\mathbb Z)^{-1}\right).
\]
Thus the intercluster product on $B_N$ differs from the ninth power of the actual rank-$m$ basic pair product by $\exp[O(N^3\epsilon_N)]$. The three pairs within each cluster supply six powers of $\epsilon_N$. Their complete product is bounded above and below by
\[
\exp[O(N)]\epsilon_N^{6m}
=\exp[O(N)]\epsilon_N^{2N}.
\tag{16}
\]
There are only $O(N)$ vector-zero powers, despite the quadratic intercluster action.

Write $\mathcal Z_m(\tau_N,\alpha_N)$ for the actual rank-$m$ basic numerator evaluated at the current rank-$N$ physical parameters. The uniform basic theorem on its fixed modular rectangle gives
\[
\log|\mathcal Z_m(\tau_N,\alpha_N)|
=m^2P_N+O(m\log m),
\qquad P_N\longrightarrow P_0.
\tag{17}
\]
This use of the closed basic theorem does not replace the parameters by a different rank-dependent sequence. The original $\mathcal I_1$ is bounded above and away from zero. Since
\[
c_N\mathcal W_m^9
=\frac{\mathcal I_1^{N-1-9(m-1)}}{N!}
\mathcal Z_m^9,
\]
its normalization changes (17) by only $O(N\log N)$.

Combining every factor in (13)–(17), uniformly for $u\in B_N$,
\[
\boxed{
\log|c_NG_N(u)|
=N^2P_N+2N\log\epsilon_N+O(N\log N)
=N^2P_0+o(N^2).}
\tag{18}
\]
No scalar mode, Cartan term, or Weyl factor has been dropped. The only asymptotic source input is the already proved uniform basic numerator theorem.

## Actual mass estimate and its limit

The canonical coordinate volume of $B_N$ has logarithm
\[
\log\operatorname{Vol}_{\rm can}(B_N)
=2(N-1)\log\rho_N+O(N)
=-O(N\log N).
\tag{19}
\]
Hence (18) yields an evaluated mass for this genuine retained open region:
\[
\boxed{
\lim_{m\to\infty}\frac1{(3m)^2}
\log\int_{B_{3m}}|\omega_{3m}|^2_{\rm can}
=2P_0.}
\tag{20}
\]
Positivity and the inclusion proved above imply
\[
\boxed{
\liminf_{m\to\infty}\frac1{(3m)^2}
\log M_{3m}^{\rm rem}\ge2P_0.}
\tag{21}
\]
In particular, an upper bound $\log M_N^{\rm rem}\le2(P_0-\varepsilon)N^2+o(N^2)$ through all integer ranks is impossible for any fixed $\varepsilon>0$. A polynomial target-volume normalization and the ordinary map-degree factor have only subquadratic logarithms, so they do not change this obstruction.

The witness does not establish an upper bound $2P_0$ for the full mass. It also does not establish any lower rate for the signed proper trace. At the exact physical center (5), the source is zero. Removing its entire nonsingular holomorphic local branch by a justified zero-center projector would remove the box $B_N$ with it. That is an additional current projection beyond subtraction of the isolated basic packet, and it is not used in this theorem. A zero source at one point alone does not justify removal of a singular or rank-drop packet; no projector for all such packets is asserted here. Equations (20)–(21) test only the unprojected positive norm and provide no obstruction to a projected norm once its complete projector has been proved.

Every other component remains in (4), but positivity permits this lower estimate without classifying it. The signed remaining trace, the projected complete source mass, the independent fourth-charge extraction, and the universal entropy comparison remain unresolved.
