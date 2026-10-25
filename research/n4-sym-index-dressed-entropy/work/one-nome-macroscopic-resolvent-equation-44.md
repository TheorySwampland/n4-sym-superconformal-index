# Macroscopic loop equation with the complete physical resolvent

Date: 2026-10-25. Batch 44, baseline `3ee47cb`. The full first-mode auxiliary integral has an exact finite-rank loop equation that retains both first-mode probes, every higher interaction, and the connected two-particle current. Its physical-product form remains meaningful outside the Fourier annulus. For an arbitrary compact contour measure, the corresponding complete force satisfies the finite nome relation

$$
\boxed{(1-T_p)(1-T_p^{50})F_{\mathrm{full}}=0,
\qquad (T_pF)(z)=F(pz).}
$$

This relation follows by telescoping the complete paired product, including the chiral factors and their cube-root phases. It is not a finite-mode approximation. The associated resolvent jumps give the vector-crossing residues in terms of the unknown density itself, extending the fixed reference-circle calculation of batch 43.

The result is an exact equation and a conditional macroscopic saddle system. Factorization of the connected current, a solution with the physical contour data, and its incidence remain unproved. The entry was reread in full. No computation or independent review was added.

## Two probes and the actual full bath

Use the physical source

$$
p=e^{-\theta/17-5\pi i/102},\quad q=p^{50},\quad
\xi=ie^{-\theta},\quad\xi^3=pq,\quad\theta=\frac{13}{10},
$$
$$
f_m=1-\frac{(1-\xi^m)^3}{(1-p^m)(1-q^m)}.
\tag{1}
$$

Let $p_m(U)=\operatorname{Tr}U^m$, $p_0=N$, and $p_{-m}=\overline{p_m}$ on the original unitary contour. Keep two independent complex probes:

$$
Q_N(a,b)=\mathbb E_{U(N)}e^{V_N},\qquad
V_N=N(ap_1+bp_{-1})+
\sum_{m\ge2}\frac{f_m}{m}p_mp_{-m}.
\tag{2}
$$

This is entire in $(a,b)$ at fixed rank. Common rotation gives the exact identity

$$
Q_N(a,b)=B_N(N^2ab),
\tag{3}
$$

where $B_N$ is the complete Bessel transform of [batch 42](one-nome-first-mode-bath-reduction-42.md). The physical Laplace cycle integrates $s=N^2ab$. The macroscopic tail therefore probes $a,b=O(1)$, equivalently $s=O(N^2)$, beyond the linear field interval controlled in [batch 43](one-nome-laguerre-bath-tail-43.md). Setting either probe to zero would remove this sector.

Put

$$
W_b(x)=W(x)e^{-f_1(x+x^{-1})},\qquad
A_b=\sum_{m\ge2}\frac{f_m}{m}.
$$

The exact product-contour version of (2) is

$$
Q_N(a,b)=\frac{e^{NA_b}}{N!}
\oint_{\mathbb T^N}\prod_i\frac{dz_i}{2\pi iz_i}
e^{N\sum_i(az_i+b/z_i)}\prod_{i<j}W_b(z_i/z_j).
\tag{4}
$$

The scalar $e^{NA_b}$ accounts for the diagonal terms in the trace form (2). The pair weight in (4) is the single-valued continued gamma product, rather than a continued divergent Fourier series.

## Exact divergence identity

Define the logarithmic pair force

$$
K_b(x)=x\partial_x\log W_b(x),\qquad K_b(x^{-1})=-K_b(x).
$$

For a Laurent test function $v$ holomorphic near the integration circle, integrate the periodic total derivative
$\sum_i z_i\partial_{z_i}[v(z_i)\,\text{integrand}]$ in (4). The resulting identity is

$$
0=\mathbb E\left[e^{V_N}\left\{
\sum_i z_iv'(z_i)
+N\sum_i v(z_i)(az_i-b/z_i)
+\sum_{i<j}(v(z_i)-v(z_j))K_b(z_i/z_j)
\right\}\right].
\tag{5}
$$

Equation (5) is unnormalized and remains valid when $Q_N(a,b)=0$. On the original circle the only pair collision is the Haar diagonal. Its zero cancels the apparent logarithmic-derivative pole in the product form. Under an allowed contour deformation, vector zeros have the same cancellation in the original differentiated form; actual chiral poles require the physical contour prescription.

Let $\rho_N=N^{-1}\sum_i\delta_{z_i}$. The kernel

$$
C_v(z,w)=(v(z)-v(w))K_b(z/w)
$$

extends to the diagonal by

$$
C_v(z,z)=2zv'(z).
\tag{6}
$$

Indeed, the Haar force is $(x+1)/(x-1)$, and the remaining pair force is regular and odd at $x=1$. Including the diagonal in the double integral contributes exactly $N^{-1}\int zv'\,d\rho_N$, which cancels the first term of (5). Thus the exact finite-rank equation simplifies to

$$
\boxed{
0=\mathbb E\left[e^{V_N}\left\{
\int v(z)(az-b/z)\,\rho_N(dz)
+\frac12\iint C_v(z,w)\,\rho_N(dz)\rho_N(dw)
\right\}\right].
}
\tag{7}
$$

There is no explicit $1/N$ remainder in (7). Rank dependence remains in the complete one- and two-particle expectations.

On a zero-free probe germ, write $\langle\cdot\rangle=Q_N^{-1}\mathbb E[e^{V_N}\cdot]$, and set

$$
\bar\rho_N=\langle\rho_N\rangle,\qquad
\Xi_N=\langle\rho_N\otimes\rho_N\rangle-
\bar\rho_N\otimes\bar\rho_N.
$$

Then (7) becomes the exact connected-current equation

$$
\boxed{
\int v(z)(az-b/z)\,\bar\rho_N(dz)
+\frac12\iint C_v(z,w)\,\bar\rho_N(dz)\bar\rho_N(dw)
=-\frac12\iint C_v(z,w)\,\Xi_N(dz,dw).
}
\tag{8}
$$

The right side is retained. In the signed macroscopic regime, no available estimate makes it uniformly negligible, especially near zeros of $Q_N$ or near translated support cuts.

## Complete moment hierarchy

For $k\ge1$, taking $v(z)=z^k$ in (5) gives

$$
\begin{aligned}
0={}&N\langle p_k\rangle
+\sum_{j=1}^{k-1}\langle p_jp_{k-j}\rangle
+N\bigl(a\langle p_{k+1}\rangle-b\langle p_{k-1}\rangle\bigr)\\
&+\sum_{m\ge2}f_m
\left(\langle p_{k+m}p_{-m}\rangle
-\langle p_mp_{k-m}\rangle\right).
\end{aligned}
\tag{9}
$$

Multiplication by $Q_N$ gives its everywhere-valid unnormalized form. The negative hierarchy follows by $p_j\leftrightarrow p_{-j}$ and $a\leftrightarrow b$. Every physical bath coefficient appears in (9). The sum converges absolutely on the original contour at each fixed rank.

The Haar part follows from the finite polynomial identity

$$
k p_k+\sum_{i<j}
\frac{(z_i^k-z_j^k)(z_i+z_j)}{z_i-z_j}
=N p_k+\sum_{j=1}^{k-1}p_jp_{k-j}.
$$

Introduce arbitrary single-trace probes $J_j$, $j\ne0$, through $N\sum_jJ_jp_j$, and put $\mathcal F_N=N^{-2}\log Q_N$ on a zero-free germ. Then

$$
\partial_{J_j}\mathcal F_N=\frac{\langle p_j\rangle}{N},\qquad
\frac{\langle p_jp_k\rangle-\langle p_j\rangle\langle p_k\rangle}{N^2}
=\frac1{N^2}\partial_{J_j}\partial_{J_k}\mathcal F_N.
\tag{10}
$$

This writes (9) as an exact nonlinear differential hierarchy with a second-derivative term carrying an explicit $N^{-2}$ factor. That notation does not bound the derivative. At a macroscopic source it may grow with rank, and near a partition-function zero it may diverge. Dropping it merely because of the displayed factor would assume the missing factorization estimate.

## Coupling to the two first-mode directions

The first-mode Hubbard--Stratonovich action on a zero-free branch is

$$
\Phi_N(a,b)=\mathcal F_N(a,b)-\frac{ab}{f_1}.
$$

Its exact stationary conditions are

$$
\boxed{
a=f_1\frac{\langle p_{-1}\rangle}{N},\qquad
b=f_1\frac{\langle p_1\rangle}{N}.
}
\tag{11}
$$

Equivalently, using (3), a nonzero radial saddle obeys $B_N'(s)/B_N(s)=1/f_1$. Both first-mode directions remain in (11). The equality $a=b$ can be used only after passing to the rotation-invariant product variable $ab$; it is not a reason to discard either direction in the original cycle.

If a macroscopic limit of (8) exists, if its connected current vanishes against the complete kernel, and if a contour-supported density represents that limit, the candidate saddle satisfies

$$
az-b/z+\operatorname{PV}\int K_b(z/w)\,\rho(dw)=0
\quad\text{on its occupied support},
\tag{12}
$$

together with (11), normalization, and the contour's filling data. Equations (11)--(12) are conditional limiting equations derived from exact finite-rank identities. The next step expresses their full kernel without using a Fourier series beyond its annulus.

## Physical product as a resolvent operator

For a compact contour measure $\rho$ of mass one, supported away from zero, define

$$
R(z)=\int\frac{z+w}{z-w}\,\rho(dw),\qquad
R(\infty)=1,\quad R(0)=-1.
\tag{13}
$$

The physical pair product has the factor multiset

| Coefficient $A$ | Multiplicity $c_A$ |
|---|---:|
| $p^n$, $n\ge1$ | $1$ |
| $q^n$, $n\ge1$ | $1$ |
| $\xi^2p^aq^b$, $a,b\ge0$ | $3$ |
| $\xi p^aq^b$, $a,b\ge0$ | $-3$ |

Its paired factor is $(1-Ax)(1-A/x)$, raised to $c_A$. Averaging its logarithmic derivative gives exactly

$$
\int\left[-\frac{Az/w}{1-Az/w}
+\frac{Aw/z}{1-Aw/z}\right]\rho(dw)
=\frac12\bigl[R(Az)+R(z/A)\bigr].
\tag{14}
$$

Consequently the complete pair force is the linear resolvent operator

$$
\boxed{
F_{\mathrm{full}}[R](z)
=R(z)+\frac12\sum_Ac_A\bigl[R(Az)+R(z/A)\bigr].
}
\tag{15}
$$

The terms are paired as displayed. Their constants at zero and infinity cancel, and $\sum_A|c_AA|<\infty$. Hence the sum converges locally uniformly away from the finitely relevant translated support cuts or poles at each nonzero finite $z$. This is the actual continued product kernel, including vector zeros and chiral poles.

For the single-trace bath problem, the force in (12) is

$$
\boxed{
F_{a,b}[R](z)=F_{\mathrm{full}}[R](z)
+(a-f_1\rho_{-1})z-(b-f_1\rho_1)/z.
}
\tag{16}
$$

At a coupled auxiliary saddle, (11) cancels the two elementary terms. Thus the remaining full-source equilibrium equation is $\operatorname{PV}F_{\mathrm{full}}[R]=0$ on the occupied support, with its physical contour prescription. No higher mode has disappeared from that equation.

## Crossing residue for an unknown density

Suppose a support component is oriented counterclockwise and locally has analytic density $\rho(dw)=\sigma(w)dw/(2\pi iw)$. The resolvent boundary values satisfy

$$
R_{\mathrm{out}}(w)-R_{\mathrm{in}}(w)=2\sigma(w).
\tag{17}
$$

Therefore moving $Az$ from the inside to the outside of that component changes its term in (15) by

$$
\boxed{c_A\sigma(Az).}
\tag{18}
$$

The analogous change for $z/A$ is obtained from the same formula. These are the complete vector or chiral crossing residues expressed in the unknown saddle density. The fixed reference-circle result of [batch 43](one-nome-outlier-vector-shell-force-43.md) is recovered by $\sigma(w)=1+g(w+w^{-1})$.

The [common contour transport](one-nome-common-contour-transport-44.md) supplies actual homologous full integration cycles and opposite limiting prescriptions near a nome-aligned arc. It also shows why a vector zero is not a pole barrier for the original integrand. The logarithmic force nevertheless has the jump (18). A force sheet must therefore be specified by the transported support and its boundary prescription; the original product's holomorphy alone does not choose it.

## Finite nome equation for the complete force

Put $\zeta=e^{2\pi i/3}$, so $\xi=\zeta^2p^{17}$, and write

$$
R_h^{(c)}(z)=R(\zeta^cp^hz),\qquad T=T_p.
$$

Introduce the absolutely convergent paired sums

$$
A=\sum_{n\ge1}(R_n^{(0)}+R_{-n}^{(0)}),\qquad
B=\sum_{n\ge1}(R_{50n}^{(0)}+R_{-50n}^{(0)}),
$$
$$
C_h^{(c)}=\sum_{a,b\ge0}
\left[R_{h+a+50b}^{(c)}+R_{-h-a-50b}^{(-c)}\right].
\tag{19}
$$

Equation (15) is

$$
F_{\mathrm{full}}=R+\frac12\left[A+B+3C_{34}^{(1)}-3C_{17}^{(2)}\right].
\tag{20}
$$

Let $D=(1-T)(1-T^{50})$. Telescoping the paired sums, with $R(0)=-1$ and $R(\infty)=1$, gives

$$
DA=-DR,\qquad DB=-DR,
$$
$$
\boxed{DC_h^{(c)}=R_h^{(c)}+R_{51-h}^{(-c)}.}
\tag{21}
$$

For example, $(1-T)A=R_1-R_0+2$, after which $1-T^{50}$ removes the constant. In $C_h^{(c)}$, first telescope the $a$ sum and then the $b$ sum. The two boundary values at zero and infinity cancel, leaving precisely the two terms in (21). These operations are legitimate on compact sets away from the translated cuts because the paired tails converge geometrically.

The vector part of (20) is annihilated by $D$. The two chiral contributions are also identical after applying $D$:

$$
DC_{34}^{(1)}=R_{34}^{(1)}+R_{17}^{(2)}
=DC_{17}^{(2)}.
$$

Their coefficients are opposite. Therefore

$$
\boxed{
F_{\mathrm{full}}(z)-F_{\mathrm{full}}(pz)
-F_{\mathrm{full}}(p^{50}z)+F_{\mathrm{full}}(p^{51}z)=0.
}
\tag{22}
$$

This is an identity of the complete resolvent force, not a small-source expansion. Equivalently, $F_{\mathrm{full}}(z)-F_{\mathrm{full}}(p^{50}z)$ is $p$-periodic wherever the prescribed branches are compared consistently. Along an integer nome orbit, the force obeys the recurrence involving offsets $0,1,50,51$; the translated support cuts still carry the density jumps (17)--(18).

For the bath with independent probes, (16) makes the remaining first-mode driving term explicit:

$$
\begin{aligned}
DF_{a,b}(z)={}&(a-f_1\rho_{-1})(1-p)(1-q)z\\
&-(b-f_1\rho_1)(1-p^{-1})(1-q^{-1})z^{-1}.
\end{aligned}
\tag{23}
$$

Thus the two first-mode stationarity conditions are exactly the condition that this elementary inhomogeneous term vanish. The full bath survives through the resolvent relation, its singularity locations, and its jump data.

## What is still required

The finite-rank equation (7), its connected version (8), and the force identities (15), (18), and (22) are exact. They provide a macroscopic equation with the complete kernel and explicit crossing data. They do not determine the support, the connected-current limit, or the coefficients with which critical configurations enter the actual auxiliary cycle.

The [conformal-center cycle](one-nome-conformal-center-cycle-44.md) gives a separate full-dimensional construction that rotates the two first directions locally while retaining its transition and outer region. The [radial heat and zero flow](one-nome-radial-heat-zero-flow-44.md) gives an exact alternative diagnostic for the missing macroscopic response. These statements supply complementary constraints on the same observable, rather than permission to choose a favorable solution of (12).

A pressure conclusion still needs either a signed bound for the retained macroscopic tail, or a solution of this full contour problem together with its incidence and fluctuation control. The general stable-bath theorem rules out recovering that missing information from any fixed-field inverse-rank correction alone. No such pressure conclusion is asserted here.
