# Complete sector beyond the forward spectral barrier

Date: 2026-10-25. Batch 41, based on commit `05dc3aa`. The exploration entry was reread in full. This note retains the finite Schur projection of the forward kernel before taking its operator norm. Its trace supplies a rank-dependent replacement for the unrestricted spectral radius. Paired with the complete reverse-profile contraction, this proves a complete-sector bound through $m\le19N/25$, including every physical surplus, on the same explicit complex neighborhood as batch 40.

The auxiliary forward radius used here lies strictly beyond the unrestricted spectral barrier. Thus the new bound is not obtained merely by decreasing the old scalar spectral constant. A finite trigonometric majorant also sharpens the pressure estimate. The exact determinant-charge projector and the reverse phases are still partly discarded; neither the larger sector tail nor the coefficient-window entropy equality is resolved.

## Result

Fix

$$
p=\frac9{10}-\frac i4,\qquad
x_* =\frac{99i}{350},\qquad
\mathcal U=\{x:|x-x_*|\le10^{-6}\},\qquad
r=\frac27.
\tag{1}
$$

For all positive integers $m,N$ with $m\le19N/25$,

$$
\boxed{
\sup_{x\in\mathcal U}|G_N^{(m)}(x)|
\le\exp\left(25m-\frac{mN}{300}\right).
}
\tag{2}
$$

In particular, for every integer $N\ge15000$,

$$
\boxed{
\sup_{x\in\mathcal U}|G_N^{(m)}(x)|
\le e^{-mN/600},\qquad m\le19N/25.
}
\tag{3}
$$

Every source mode and every physical degree remains present in (2). The result is local in the scalar fugacity, not a bound on the full disk $|x|\le r$.

The complete Taylor jet needed for the finite reconstruction is also controlled. Write $T_D$ for Taylor truncation in $x$ through degree $D$, and put

$$
K_N^{[41]}(x)=
\sum_{m=\lfloor2N/3\rfloor+1}^{\lfloor19N/25\rfloor}
T_{24N^2}G_N^{(m)}(x).
\tag{4}
$$

Then, for every integer $N\ge15000$,

$$
\boxed{
\sup_{x\in\mathcal U}|K_N^{[41]}(x)|
\le
\frac{e^{-N^2/900}}{1-e^{-N/600}}
+\frac43\,2^{128}N e^{-6N^2}.
}
\tag{5}
$$

This is a further entire sector range of the signed reconstruction polynomial, disjoint from the complete range removed in [batch 40](global-fredholm-reverse-profile-40.md).

## Forward trace before the norm

Use the complete source sequences

$$
\begin{aligned}
\delta_k(x)&=(1-p^k)
\left[\frac{1-x^{3k}/p^k}{(1-x^k)^3}-1\right],\\
\eta_k&=2-p^k-p^{-k},\\
\alpha_k(x)&=x^{-k}\delta_k(x),\qquad
\beta_k(x)=x^k[\delta_k(x)+\eta_k],\\
F_x(U)&=\exp\sum_{k\ge1}\frac{p^k-\delta_k(x)}k
|\operatorname{Tr}U^k|^2.
\end{aligned}
\tag{6}
$$

The [exact signed block contraction](global-fredholm-signed-contraction-39.md), with $d=mN$, is

$$
x^{-d}G_N^{(m)}(x)
=p^{m^2}\sum_{j\ge0}
\operatorname{Tr}\left(A_{d+j}C_{d+j,j}B_jC_{d+j,j}^{\mathsf T}\right).
\tag{7}
$$

Here $A_h$ and $B_j$ are the Schur compressions of $\Psi_\alpha$ and $\Psi_\beta$ to partitions of the indicated degree and length at most $m$. The coefficient matrix $C$ retains the complete complex multiplier $F_x$ and the determinant charge. The final transpose in (7) is not an adjoint.

Let

$$
Q_h=\Pi_m\Psi_{|\alpha|}\Pi_m
\tag{8}
$$

on homogeneous degree $h$. It is positive semidefinite. Indeed, the normalized power-sum basis diagonalizes the uncompressed operator, with eigenvalues $\prod_i|\alpha_{\nu_i}|\ge0$. Weighted Cauchy–Schwarz in that basis shows, for unit vectors $u,v$ in the finite Schur space,

$$
|u^*A_hv|^2\le(u^*Q_hu)(v^*Q_hv).
$$

Consequently,

$$
\|A_h\|\le\|Q_h\|\le\operatorname{Tr}Q_h.
\tag{9}
$$

Fix a real $0<t<1$, and define

$$
c_k(x;t)=t^k|\alpha_k(x)|,
\qquad
Z_m(c)=\int_{U(m)}
\exp\sum_{k\ge1}\frac{c_k}{k}|\operatorname{Tr}U^k|^2\,dU.
\tag{10}
$$

At the parameters below, the scalar series in (10) is absolutely summable. Finite-variable Schur orthogonality gives the exact nonnegative trace identity

$$
\boxed{
Z_m(c(x;t))=\sum_{h\ge0}t^h\operatorname{Tr}Q_h.
}
\tag{11}
$$

To see this directly, expand the Cauchy kernel

$$
\exp\sum_{k\ge1}\frac{t^k|\alpha_k|}{k}
p_k(U)p_k(V^{-1})
$$

in Schur degree blocks, put $V=U$, and integrate. Its degree-$h$ integral is precisely $t^h\operatorname{Tr}Q_h$. Every diagonal block trace is nonnegative. Monotone convergence can also be applied to the power-sum expansion, whose diagonal terms are nonnegative multiples of $|p_\nu(U)|^2$.

Equations (9)–(11) give the rank-dependent bound

$$
\boxed{
\|A_h\|\le t^{-h}Z_m(c(x;t)).
}
\tag{12}
$$

Unlike the unrestricted estimate $\|A_h\|\le A^h$, (12) does not require $t|\alpha_k|^{1/k}\le1$. It pays a finite-rank pressure cost for going beyond that radius. The length restriction must remain inside $Q_h$ before taking its trace; tracing the uncompressed symmetric-function space would lose this mechanism.

## Complete two-pressure bound

Let $P_j=\Pi_m\Psi_{|\beta|}\Pi_m$. The reverse block factorization from [batch 40](global-fredholm-reverse-profile-40.md) gives, for any $C$,

$$
\left|\operatorname{Tr}(A_hCB_jC^{\mathsf T})\right|
\le\|A_h\|\operatorname{Tr}(CP_jC^*).
\tag{13}
$$

Insert (12) into (7), use Bessel's inequality only after the signed contraction, and sum every reverse degree by its positive Cauchy kernel. Writing $s=|p|$ and

$$
\kappa=\frac{|x|}{t},\qquad
g_k(x;t)=2\Re[p^k-\delta_k(x)]
+\kappa^k|\delta_k(x)+\eta_k|,
\tag{14}
$$

one obtains

$$
\boxed{
|G_N^{(m)}(x)|
\le s^{m^2}\kappa^{mN}
Z_m(c(x;t))Z_m(g(x;t)).
}
\tag{15}
$$

The two factors have different roles. The first is the finite forward projection cost; the second retains the full complex self weight until after contraction and then sums the complete reverse profile. No physical-surplus truncation is involved.

The exact block identity is initially justified on the same original circular ratio $\rho=1/2$ as in batch 40. The extra positive sum used in (15) converges because $\kappa/s<1$, while the forward trace in (10) converges because $t<1$. Thus (15) does not assume analytic convergence of the infinite sum over sector size $m$.

## Trigonometric pressure certificate

For a real source sequence $v=(v_k)$, define the pressure functional on circle probability measures by

$$
\mathcal E_v(\mu)=\sum_{k\ge1}\frac{v_k-1}{k}|u_k|^2,
\qquad u_k=\int e^{ik\theta}\,d\mu(\theta).
\tag{16}
$$

Negative infinite values are allowed. It is enough below to apply the functional to Poisson-smoothed measures, for which the sums converge.

The following elementary certificate incorporates many negative Fourier modes at once. Suppose $v_k\le1$ for $k>K$, and choose real numbers $h_1,\ldots,h_K$ satisfying

$$
h_k\ge\frac{v_k-1}{k},\qquad
H(\theta):=\sum_{k=1}^K h_k\cos(k\theta)\le C
\quad\text{for every real }\theta.
\tag{17}
$$

Then

$$
\mathcal E_v(\mu)
\le\sum_{k=1}^K h_k|u_k|^2
=\iint H(\theta-\phi)\,d\mu(\theta)d\mu(\phi)
\le C.
\tag{18}
$$

This is an upper bound for all probability measures, not an optimization over a selected family of trial densities.

Take

$$
t=\frac{81}{100},\qquad K=80.
\tag{19}
$$

The fixed rational coefficient arrays in [the polynomial data](global-fredholm-forward-projection-41-polynomial.json), each with denominator $10^9$, certify uniformly on $\mathcal U$ that

$$
\boxed{
\mathcal E_{c(x;t)}(\mu)\le\frac1{20},\qquad
\mathcal E_{g(x;t)}(\mu)\le\frac{279}{200}.
}
\tag{20}
$$

The author certificate checks every coefficient inequality in (17) with exact rational arithmetic and directed square-root bounds. It checks the whole-circle polynomial inequality with 128-bit Arb intervals. On $[0,\pi]$ it evaluates all $8193$ endpoints of $8192$ equal intervals, and adds the interpolation error

$$
\frac{\pi^2}{8\cdot8192^2}\sum_{k=1}^{80}k^2|h_k|.
\tag{21}
$$

The second derivative of $H$ is bounded by the sum in (21), so linear interpolation proves a bound on every interval. Evenness and periodicity cover the entire circle. The resulting rigorous upper bounds are below $0.045849$ and $1.392106$, respectively, leaving margins below the two rational constants in (20). The initial linear program only proposed rational coefficients; no correctness claim depends on floating-point optimization or on sampling alone.

Every omitted source mode is included analytically. Put $r_\pm=99/350\pm10^{-6}$ and $s_-=93/100$. For $k\ge81$,

$$
c_k(x;t)\le
\frac2{(1-r_+^{81})^3}
\left[
3\left(\frac{tr_+}{r_-}\right)^k
+\left(\frac{tr_+^3}{s_-r_-}\right)^k
\right].
\tag{22}
$$

Its entire tail sum is below $1.222\times10^{-6}$. The reverse source uses the complete geometric majorant from batch 40 at the new radius $\kappa\le r_+/t$; its entire positive tail sum from mode 81 is below $0.133002$. Each tail sum is below one, hence each omitted mode satisfies the required $v_k<1$.

The same calculation gives

$$
\boxed{
\sum_{k\ge1}c_k(x;t)<11,\qquad
\sum_{k\ge1}(g_k(x;t))_+<\frac{21}{2}.
}
\tag{23}
$$

The neighborhood is handled by exact evaluation at $x_*$ and the complete derivative majorant for $\delta_k$ on $|x|\le2/7$. In particular, this is not a point-only certificate extended by an unquantified continuity argument.

Finally, the certificate verifies

$$
\left|\alpha_3(x_*)\right|t^3>1.
\tag{24}
$$

Thus $t^{-1}$ is strictly smaller than the true unrestricted forward spectral radius. The old scalar operator-norm argument cannot be used at the chosen $t$; the projected trace cost in (12) is essential to this particular estimate.

## Finite-rank pressure and charge gain

The Poisson-smoothed Weyl bound proved in [batch 39](global-fredholm-projected-norm-39.md) states: if $\mathcal E_v\le C$ for all circle measures and $\sum(v_k)_+\le M$, then

$$
Z_m(v)\le\exp\left[Cm^2+(M+3/2)m\right].
\tag{25}
$$

For $m\ge2$, use the smoothing parameter $\tau=1-1/m$. The Weyl prefactor costs at most $e^{3m/2}$, and the difference between the smoothed source and the source itself costs at most $Mm$. Rank one follows directly. Thus (25) is a bound at every finite rank, not an asymptotic variational claim.

Combining (20), (23), and (25) gives

$$
Z_m(c)Z_m(g)
\le\exp\left[\frac{289}{200}m^2+25m\right].
\tag{26}
$$

Here $289/200=1/20+279/200$; the actual available linear coefficient is $49/2<25$. The rational logarithm certificates give

$$
\log s<-\frac{3409}{50000},\qquad
\log\frac{t}{r_+}>\frac{21}{20}.
\tag{27}
$$

For $m\le19N/25$, the exponent in (15), apart from $25m$, is at most

$$
mN\left[
-\frac{21}{20}
+\frac{19}{25}
\left(\frac{289}{200}-\frac{3409}{50000}\right)
\right]
=-\frac{4521}{1250000}mN
<-\frac{mN}{300}.
\tag{28}
$$

This proves (2). For $N\ge15000$, $25m\le mN/600$, which proves (3).

## Complete jet transfer

The unchanged large-circle estimate from [batch 40](global-fredholm-reverse-profile-40.md) is

$$
\sup_{|x|\le1/2}|G_N^{(m)}(x)|
\le2^{128}e^{(25/2)m^2}.
\tag{29}
$$

For $m\le19N/25$, the exponent is at most $361N^2/50$. Using $D=24N^2$, $r/(1/2)=4/7$, and $\log(7/4)>5/9$, Cauchy's remainder estimate gives

$$
\boxed{
\sup_{|x|\le2/7}
|G_N^{(m)}(x)-T_{24N^2}G_N^{(m)}(x)|
\le\frac43\,2^{128}e^{-(917/150)N^2}
\le\frac43\,2^{128}e^{-6N^2}.
}
\tag{30}
$$

This error is uniform on the full disk, although the small-sector estimate (2) is local. Summing (3) over $m>2N/3$ and adding at most $N$ remainders from (30) proves (5).

## Scope and continuation

This result uses two distinct operations: retaining the finite forward Schur projection before taking its norm, and certifying the resulting full pressure functions with a trigonometric majorant. The improved numerical pressure constant alone does not justify the radius in (19), as (24) explicitly shows. Both self factors, both cross kernels, and all physical degrees remain in the starting identity.

The exact determinant-charge projector is still relaxed by Bessel's inequality, and the complex forward and reverse power-sum eigenvalues are replaced by moduli after contraction. Those losses prevent (15) from controlling arbitrary sector size. The complementary [joint-charge note](global-fredholm-joint-charge-projection-41.md) proves that the omitted projection can have a quadratic relative effect when both ranks grow in a different regime, but only for the pure-vector self weight and its specified reverse fugacity. It is not substituted for the full $F_x$ in this theorem.

No uniform estimate on the whole scalar disk, analytic summability of the entire sector expansion, nonvanishing of the full index, or conclusion about the original microcanonical entropy proposition is asserted.

## Author certificate

Run

```sh
uv run --with python-flint python research/n4-sym-index-dressed-entropy/work/global_fredholm_forward_projection_41.py
```

The [script](global_fredholm_forward_projection_41.py) reads the fixed rational polynomial data and checks all new mode, neighborhood, tail, polynomial, logarithmic, and finite-jet inequalities. Its [output](global-fredholm-forward-projection-41.json) records the interval enclosures and exact rate margins. The unchanged large-circle sector theorem is cited from batch 40 rather than recomputed. The new projected trace identity and complete reverse-degree summation are proved above. One narrow internal check covered only the new operator chain (8)–(15) and found no missing projection, degree, determinant, or radius factor. The pressure certificate and the remaining derivation await separate independent review.
