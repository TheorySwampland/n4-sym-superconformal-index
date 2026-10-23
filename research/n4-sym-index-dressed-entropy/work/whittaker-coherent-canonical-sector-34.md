# Canonical coherent determinant and affine-sector obstruction

Date: 2026-10-23. The complete coherent source has an exact canonical determinant whose source and winding tails admit explicit bounds. A bounded phase-location experiment at rank four gives a direct, exact-metric lower bound above $8.66536\times10^{11}$ for the degree-damped operator. At the same fixed activity, rank eight raises that bound above $1.71268\times10^{44}$, with normalized logarithm above $1.59143$. The negative-activity point suggested by a formal density zero instead has normalized modulus below $0.001042$ at rank four. These are finite-rank facts. The large-rank determinant remains a complex-time fermion problem; neither the zero-winding sector nor fixed-rank scalar localization gives the required $d=\rho N^2$ asymptotic.

The exploration entry was read in full, together with the report's current continuation and relevant Whittaker state. This note uses the [affine Fourier formula](whittaker-affine-fourier-33.md) and [complete coherent probe](whittaker-positive-gram-transfer-33.md). Each successful numerical job used one core and approximately 41 MB; the phase scan and the rank-eight evaluation each took less than five seconds. The derivation and interval author calculation await separate review.

## Canonical source

Fix the physical nome

$$
p=\exp\left(-\frac{39}{510}-\frac{5\pi i}{102}\right),
\qquad
\alpha_m=\frac1{|1-p^m|},
$$

$$
A(z)=\exp\sum_{m\ge1}\frac{\alpha_m z^m}{m},
\qquad
C_N(z)=A(z)^N=\sum_{n\ge0}c_nz^n.
\tag{1}
$$

The coefficients $c_n$ are positive real numbers. Put

$$
P_{N,d}(Z)=[t^d]\prod_{i=1}^N C_N(tZ_i),
\qquad
h_{N,d}=[x^d]A(x)^{N^2}.
$$

For $|u|<1$, choose either square root $t^2=u$ and define

$$
Z_N(u)=\mathcal T_{N,p}
\prod_{i=1}^N C_N(tZ_i)C_N(t/Z_i).
\tag{2}
$$

Central invariance forces equal positive and negative source degrees, so

$$
Z_N(u)=\sum_{d\ge0}I_{N,d}u^d,
\qquad
I_{N,d}=\mathcal T_{N,p}
[P_{N,d}(Z)P_{N,d}(Z^{-1})].
\tag{3}
$$

Changing $t$ to $-t$ leaves (2) unchanged. All modes of (1) and the original finite Whittaker density are retained.

For $0<\eta<1$ and $|u|<\eta$, the exact homogeneous coherent inequality gives

$$
|I_{N,d}|\le h_{N,d}\|D_N|_{\Lambda_d}\|_+.
$$

Summing absolute values yields the canonical lower test

$$
\boxed{
\|\eta^{\mathsf E}D_N\|_+
\ge
\frac{|Z_N(u)|}{A(|u|/\eta)^{N^2}}.
}
\tag{4}
$$

Here $\mathsf E$ is the symmetric-function degree operator. Equation (4) is a norm statement, not a lower bound for the physical signed index.

## Exact determinant

For $\ell\in\mathbb Z$, put

$$
g_\ell(t)=g_{-\ell}(t)
=t^{|\ell|}\sum_{n\ge0}c_nc_{n+|\ell|}u^n.
\tag{5}
$$

For $0\le i,j<N$, define

$$
M_{ij}(y;t)
=\sum_{k\in\mathbb Z}
y^k p^{E_j(k)}g_{Nk+j-i}(t),
\qquad
E_j(k)=N\binom{k}{2}+jk.
\tag{6}
$$

Then

$$
\boxed{Z_N(u)=\operatorname{CT}_y\det M(y;t).}
\tag{7}
$$

This is the canonical form of the batch-33 affine determinant. Insert the affine denominator into the torus functional, cancel the finite alternant, and fix its permutation by symmetry. The remaining alternating sum is the determinant in (6). The auxiliary constant term imposes the zero sum of the affine translations.

Every exponent $E_j(k)$ is a nonnegative integer, including negative $k$. Hence (6) requires no choice of a square root of the nome. The original source-moment series and the winding sum converge absolutely for $|t|<1$ on any fixed compact annulus in $y$.

## Complete tail bound

Write $q=|p|$ and choose a real radius

$$
|t|<R<1,\qquad a=\frac{|t|}{R}<1,\qquad
B_0=\frac{A(R)^{2N}}{1-a^2}.
\tag{8}
$$

Positivity of $c_n$ gives $c_n\le A(R)^N R^{-n}$. Consequently,

$$
|g_\ell(t)|\le B_0a^{|\ell|}.
\tag{9}
$$

If (5) is kept only for $0\le n<J$, the omitted part is bounded by

$$
B_0a^{|\ell|+2J}.
\tag{10}
$$

These estimates apply to complex $u$; only the error bound takes an absolute value.

The elementary inequalities

$$
|Nk+j-i|\ge N|k|-N+1,
\qquad
E_j(k)\ge \frac N2|k|(|k|-1)
\tag{11}
$$

give the uniform entry bound, on $|y|=1$,

$$
B=
B_0a^{1-N}
\left[1+2\sum_{h\ge1}
a^{Nh}q^{Nh(h-1)/2}\right].
\tag{12}
$$

If only $|k|\le K$ is retained, its entrywise winding error is at most

$$
T_K=
\frac{
2B_0a^{1-N}a^{N(K+1)}q^{NK(K+1)/2}
}{
1-a^Nq^{N(K+1)}
}.
\tag{13}
$$

The ratio between consecutive terms of the positive tail decreases with $h$, which proves (13) by a geometric sum. The positive series in (12) has the same explicit tail bound.

Let $\widetilde M$ denote the matrix with both truncations. Its entries and the complete entries are bounded by $B$, while

$$
|M_{ij}-\widetilde M_{ij}|
\le \varepsilon:=Ba^{2J}+T_K.
$$

Replace the rows of one determinant by the other one at a time and use Hadamard's inequality. This gives

$$
\boxed{
|\det M-\det\widetilde M|
\le N^{N/2+1}\varepsilon B^{N-1}
=:T_{\mathrm{det}}.
}
\tag{14}
$$

In particular, the same bound controls the error in the constant term. It includes every omitted source coefficient and affine translation.

There is also a complete scalar bound for the $A(R)$ appearing in this planner. If its logarithm is summed through mode $m_0$, then

$$
0<
\sum_{m>m_0}\frac{\alpha_mR^m}{m}
\le
\frac{R^{m_0+1}}
{(m_0+1)(1-R)(1-q^{m_0+1})}.
\tag{15}
$$

The implementation uses this bound, rather than silently dropping the remaining physical modes. Retained coefficients depend only on the corresponding finite prefix of $\alpha_m$. They can be obtained either from the formal power-series exponential of $N\sum_{m<D}\alpha_mz^m/m$ or from its positive recurrence. The final evaluator uses the scaled positive recurrence described below to control interval propagation.

## Auxiliary projection

The determinant of the winding-truncated matrix has auxiliary powers only in $[-NK,NK]$. Therefore

$$
\boxed{
\operatorname{CT}_y\det\widetilde M(y)
=\frac1L\sum_{r=0}^{L-1}
\det\widetilde M(e^{2\pi ir/L}),
\qquad L=NK+1.
}
\tag{16}
$$

There is no quadrature or alias error in (16): the only multiple of $L$ within the allowed exponent interval is zero. An interval evaluation of the finitely many determinants, followed by the additive error (14), encloses the exact canonical value.

The implementation streams the auxiliary samples. It stores the coefficient list, $NK+N$ source moments, and $N^2(2K+1)$ matrix summands, rather than a dense homogeneous autocorrelation grid. The source moments are evaluated one polynomial at a time. The scalar planner chooses $J,K,R$ before evaluating any determinant.

## Bounded phase experiment

Use

$$
N=4,\qquad |u|=\frac{16}{25},\qquad
\eta=\frac67,\qquad
x=\frac{|u|}{\eta}=\frac{56}{75}.
$$

The [planner output](whittaker-coherent-canonical-plan-34.json) chooses

$$
R=\frac{93}{100},\quad
J=689,\quad K=35,\quad L=141.
\tag{17}
$$

Only $c_0,\ldots,c_{831}$ and $g_0,\ldots,g_{143}$ are needed. Its complete determinant-tail bound satisfies

$$
\frac{T_{\mathrm{det}}}{A(56/75)^{16}}
<0.001042.
\tag{18}
$$

The [small algorithm check](whittaker-coherent-canonical-hall-check-34.json) uses $p=0$, $N=2$, and $u=-1/16$, where the exact answer is $(1-u)^{-4}$. The computed discrepancy is below $1.84\times10^{-18}$ and lies within the proved tail enclosure. This is a check of the new canonical projection, not another finite-degree norm calculation.

The first [physical point](whittaker-coherent-canonical-rank-four-34.json) gives

$$
\boxed{
\frac{|Z_4(-16/25)|}{A(56/75)^{16}}
<0.001042.
}
\tag{19}
$$

The raw truncated center is of order $10^{-13}$ before normalization, but the additive rigorous tail does not resolve that tiny value. Only the displayed normalized upper bound is claimed.

The subsequent authorized [32-phase experiment](whittaker-coherent-canonical-phase-scan-34.json) evaluates
$u_j=(16/25)e^{2\pi ij/32}$. It reuses the already certified negative point and the same phase-independent planner. The strongest certified sampled point is $j=31$:

$$
\boxed{
866536237074.8146
<
\frac{
|Z_4((16/25)e^{-i\pi/16})|
}{
A(56/75)^{16}
}
<
866536237074.8169.
}
\tag{20}
$$

Thus (4) proves

$$
\|(6/7)^{\mathsf E}D_4\|_+
>8.665362370748146\times10^{11}.
\tag{21}
$$

The positive-axis sampled point already exceeds $1.3477\times10^{11}$. Equation (20) is the strongest of these thirty-two points; no continuous phase maximum is claimed.

For the exact positive source, the same computation also encloses the degree-140 mass

$$
\frac{h_{4,140}(56/75)^{140}}{A(56/75)^{16}}
=0.0219970364040995272443353936221\ldots .
\tag{22}
$$

The new canonical lower bound uses the exact metric directly. It does not rely on transferring the earlier dyadic coherent polynomial into the exact canonical coefficient.

The [evaluator](whittaker-coherent-canonical-34.py) used 512-bit Arb arithmetic and one FLINT thread for these rank-four values. The single negative point took about $0.113$ seconds; the [phase driver](whittaker-coherent-canonical-phase-scan-34.py) took about $4.19$ seconds with peak memory about $40.4$ MB.

## Fixed-activity continuation

The next bounded experiment tests the same activity

$$
u_*=\frac{16}{25}e^{-i\pi/16},
\qquad x=\frac{56}{75},
$$

at rank eight, rather than choosing a new activity at each rank. Its [scalar plan](whittaker-coherent-canonical-plan-rank-eight-34.json) uses

$$
R=\frac9{10},\qquad J=2991,\qquad K=46,\qquad L=369,
$$

with 3366 source coefficients and 376 moment values. The complete normalized truncation error is below $0.001705$. The job was authorized with one core, a 3 GB memory ceiling, and a 60-second limit.

The initial 768-bit fast power-series exponential suffered severe interval propagation in high coefficients. The resulting determinant enclosure contained zero and had an enormous radius; it supplied no pressure information. Scaling alone did not cure that algorithmic propagation. The completed evaluation instead uses

$$
d_n=c_n|t|^n,\qquad d_0=1,\qquad
nd_n=N\sum_{m=1}^n\alpha_m|t|^m d_{n-m},
\tag{22a}
$$

whose summands are all positive. The moments are then

$$
g_\ell(t)=
\left(\frac{t}{|t|}\right)^{|\ell|}
\sum_{n=0}^{J-1}
d_nd_{n+|\ell|}
\left(\frac{u}{|u|}\right)^n
\quad+\quad\text{the bounded tail}.
\tag{22b}
$$

This preserves the original phases while avoiding inverse-series propagation. The recurrence uses approximately $5.66$ million positive products at the planned coefficient count, in addition to approximately $3.51$ million moment and determinant operations. All subsequent arithmetic remains interval arithmetic.

The successful [rank-eight output](whittaker-coherent-canonical-rank-eight-34.json) proves

$$
\boxed{
\frac{|Z_8(u_*)|}{A(56/75)^{64}}
>1.7126821412309977\times10^{44},
}
\tag{22c}
$$

and therefore the same lower bound for $\|(6/7)^{\mathsf E}D_8\|_+$. In normalized logarithmic form, the two evaluations at exactly the same activity give

| Rank | Certified lower bound on $N^{-2}\log\{|Z_N(u_*)|/A(56/75)^{N^2}\}$ |
| --- | ---: |
| 4 | $1.71798561032995$ |
| 8 | $1.59143444901686$ |

The rank-eight run took $3.41$ seconds and approximately $40.6$ MB at 768-bit precision. The failed wide enclosure was not used in either bound. The planned rank-twelve extension was canceled at the requested research checkpoint; no further rank or phase was evaluated.

These two positive values are evidence relevant to a fixed-activity pressure hypothesis. They do not establish convergence or a positive lower limit as $N\to\infty$. A numerical continuation of the complex equilibrium, its exterior contribution, and a uniform noncancellation argument remain necessary before making such a claim.

## Fermion interpretation

Let $\tau=-\operatorname{Log}p$ on the physical branch. In the symmetric energy gauge, (6) becomes

$$
\widehat M_{ij}(y)
=\sum_{\ell\equiv j\;(\mathrm{mod}\,N)}
y^{(\ell-j)/N}
\exp\left[-\frac{\tau}{2N}(\ell^2-j^2)\right]
g_{\ell-i}.
\tag{23}
$$

The determinant constant term is unchanged: the difference from (6) is a scalar shift of the auxiliary variable, whose total exponent vanishes in the constant term.

Equation (23) is quadratic-momentum evolution of $N$ fermions, with complex time $\tau/N$, from a residue-comb state to the filled sea of momenta $0,\ldots,N-1$, with multiplication by the complete source inserted. The determinant enforces antisymmetry and the auxiliary projection fixes total momentum. It is the explicit-source version of the existing [clock heat functional](ward-native-coxeter-heat-source-30.md). For nonreal $p$, it does not define a positive heat average.

The zero-winding sector $k=0$ is the ordinary Toeplitz determinant with symbol $C_N(tz)C_N(t/z)$. It cannot approximate the full quadratic pressure merely because some theta factors contain $p^N$. An allowed excitation moves the orbital $j=0$ to $N$ and $j=N-1$ to $-1$. Its total winding is zero, but its total nome energy is only one.

There is a sharper exact obstruction. Let $Z_N^{\mathrm{Haar}}(u)$ be the zero-winding Toeplitz sector, using the same physical source $C_N$. Stable agreement below degree $N$ gives

$$
\log Z_N(u)
\equiv
N^2\sum_{m<N}\frac{u^m}{m(1-\overline p^{\,m})}
\pmod{u^N},
$$

$$
\log Z_N^{\mathrm{Haar}}(u)
\equiv
N^2\sum_{m<N}\frac{\alpha_m^2u^m}{m}
\pmod{u^N}.
$$

Therefore

$$
\boxed{
\log\frac{Z_N(u)}{Z_N^{\mathrm{Haar}}(u)}
\equiv
-N^2\sum_{m<N}
\frac{p^m u^m}{m|1-p^m|^2}
\pmod{u^N}.
}
\tag{24}
$$

Nonzero affine sectors already alter the first pressure coefficient by
$-N^2p/|1-p|^2$. Equation (24) is a formal identity with an increasing exact degree range; it is not a fixed-$u$ pressure theorem without uniform control of the remainder.

## Exact pole removal

Write

$$
b(z)=\log A(z)+\log(1-z)
=\sum_{m\ge1}\frac{(\alpha_m-1)z^m}{m}.
$$

This function is analytic on a disk larger than the unit disk. Let $R_{N,p}(U)$ be the complete density relative to normalized Haar measure, so that

$$
R_{N,p}(U)
=\frac1{(p;p)_\infty}
\exp\sum_{m\ge1}\frac{1-(1-p^m)^{-1}}m
|\operatorname{Tr}U^m|^2.
\tag{25}
$$

For real $0<r<1$, put

$$
\phi_r(z)=\frac{r+z}{1+rz}.
$$

The eigenangle Jacobian and Vandermonde identity give the exact change of measure

$$
(1-r^2)^{N^2}
|\det(1-rU)|^{-2N}\,dU=dV,
\qquad U=\phi_r(V).
\tag{26}
$$

Consequently the universal Cauchy pole can be removed:

$$
\boxed{
\frac{Z_N(r^2)}{A(r^2)^{N^2}}
=e^{-N^2b(r^2)}
\int R_{N,p}(\phi_r(V))
\exp\!\left[
N\sum_{i=1}^N
\{b(r\phi_r(v_i))+b(r/\phi_r(v_i))\}
\right]dV.
}
\tag{27}
$$

This is an exact transformed Haar integral retaining the entire complex phase.

At each fixed $N$, $\phi_r(V)\to I$ for Haar-almost every $V$ as $r\uparrow1$. The residual factors in (27) are uniformly bounded at that fixed rank. Dominated convergence therefore proves the Abelian saturation formula

$$
\boxed{
\lim_{r\uparrow1}
\frac{Z_N(r^2)}{A(r^2)^{N^2}}
=\frac1{(p;p)_\infty}
\exp\!\left[
N^2\sum_{m\ge1}
\frac{\alpha_m-(1-p^m)^{-1}}m
\right].
}
\tag{28}
$$

Its modulus is the known unweighted lower scale
$|(p;p)_\infty|^{-1}e^{\mathfrak A(p)N^2}$.
Thus these complete coherent vectors themselves reach that scale in the fixed-rank Abelian limit. Equation (28) supplies no uniform source-degree cutoff.

## Nonuniformity at quadratic degree

The pole removal also identifies why fixed-rank localization cannot simply be inserted into the requested rank asymptotic. For Haar $V\in U(N)$,

$$
\phi_r(z)=r+(1-r^2)\sum_{k\ge1}(-r)^{k-1}z^k.
$$

Schur orthogonality gives
$\mathbb E[\operatorname{Tr}V^k\overline{\operatorname{Tr}V^\ell}]
=\delta_{k\ell}\min(k,N)$. Hence

$$
\boxed{
\operatorname{Var}\operatorname{Tr}\phi_r(V)
=(1-r^2)^2\sum_{k\ge1}\min(k,N)r^{2k-2}
=1-r^{2N}.
}
\tag{29}
$$

For the Hall Cauchy reference, mean source degree $d$ corresponds to
$r^2=d/(d+N^2)$. Then

$$
\operatorname{Var}\operatorname{Tr}\phi_r(V)
=1-\left(\frac d{d+N^2}\right)^N.
\tag{30}
$$

At $d=\rho N^2$ with fixed $\rho>0$, this tends to one. Vanishing of this unscaled trace variance requires $d/N^3\to\infty$. Thus scalar point evaluation of an $N$-scaled residual phase is not justified at quadratic degree by (28).

This variance statement does not rule out a nonlinear gapped analysis. For example, adding the simple real residual source
$Na(\operatorname{Tr}\phi_r(V)+\mathrm{c.c.}-2Nr)$ gives the formal full-support density

$$
\frac1{2\pi}
\left[1+
2a\,\operatorname{Re}
\frac{(1-r^2)z}{(1+rz)^2}
\right].
$$

For $a\ge0$ it is nonnegative exactly while
$a\le(1-r)/(2(1+r))$. The admissible interval shrinks to zero as the pole is approached. A fixed residual field therefore leaves the small-field full-support regime before scalar localization. Exponentiating a fixed-$r$ fluctuation limit at source amplitude $N$ would miss that change.

## Remaining rank asymptotic

The determinant and tail bound make a specific complex canonical branch directly testable. The sampled negative activity fails to amplify, whereas a nearby positive activity with a small negative phase gives a large exact finite-rank norm lower bound. Neither observation proves the rank limit.

The useful analytic target is the complete complex-time fermion determinant or the transformed integral (27), with its nonlinear equilibrium, affine sectors, and phase retained. A zero-winding approximation fails already in the pressure germ. The fixed-rank pole limit requires a uniform nonlinear continuation before it can control $d=\rho N^2$. The coefficient saddle and positive normalization remain distinct from that signed canonical problem. No exponential-in-$N^2$ growth of the damped norm, and no failure of a rank-uniform degree-weighted bound, is established here.
