# Charged screening and the volume limit

Thermal screening supplies a plausible physical length of order $\beta$ for the charged cubic in [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md), but it does not close the volume step in the [regulated midpoint estimate](regulated-midpoint.md). This note derives a positive lower bound for the relevant **classical supergravity** screening eigenvalue. It does not establish a finite-rank screening bound along $\lambda_N=\sqrt N$, a bound on the corresponding operator residue, or a bound on the exact midpoint.

A separate [dimension-lift calculation](geometric-midpoint.md) now controls the full classical Euclidean kernel, including all Matsubara modes and spatial momenta. Its proof uses more information than the screening eigenvalue alone and still does not supply the exact finite-rank remainder.

## Operator identification

The complex probe $\operatorname{tr}Z^3$ belongs to the scalar half-BPS representation $[0,3,0]=\mathbf{50}$ of $SU(4)_R$. Its Hermitian combination contains charges $+3$ and $-3$ under the rotation for which $Z$ has charge one. It is not an $R$-singlet.

The primary Kaluza–Klein dictionary is explicit: [Oz–Terning, hep-th/9803167v4, Eq. (2.7)](https://arxiv.org/pdf/hep-th/9803167v4) gives the scalar family

\[
M_5^2L^2=k(k-4),\qquad [0,k,0],\qquad k\ge2,
\]

and identifies $k=3$ with the $\mathbf{50}$ and dimension-three scalar chiral primaries. [Lee–Minwalla–Rangamani–Seiberg, hep-th/9806074v3, §§2 and 3.3, Eq. (3.15)](https://arxiv.org/pdf/hep-th/9806074v3) identifies the symmetric traceless scalar composites and gives the corresponding quadratic scalar action. Thus the cubic is dual to a field with $M_5^2L^2=-3$.

[Bak–Karch–Yaffe, 0705.0994, §3 and Table 1](https://arxiv.org/html/0705.0994#S3) explicitly tabulates the $R$-singlet sector. Its values $2.3361\pi T$ for $T_{00}$ and $3.4041\pi T$ for the axion/dilaton channels are not charged-cubic screening masses.

A second potential confusion concerns [Hoyos–Paik–Yaffe, 1108.2053, §2](https://arxiv.org/html/1108.2053#S2). Its field $\chi$, also of mass-squared $-3/L^2$, is dual to a dimension-three fermion bilinear with its completion in $\mathbf{10}\oplus\overline{\mathbf{10}}$. This is a different operator from $\operatorname{tr}Z^3$. At the undeformed $\mathcal N=4$ point its fluctuation equation decouples as a massive scalar equation, as described in §4. Applying that same equation to the $k=3$ chiral-primary KK scalar on the neutral black brane is an inference from the quadratic KK action, not a channel identification made in that screening paper.

## Classical radial problem

Take the neutral planar Euclidean AdS black brane,

\[
ds^2=\frac{L^2}{z^2}\left[f(z)\,d\tau^2+d\mathbf x^2+
\frac{dz^2}{f(z)}\right],\qquad
f(z)=1-(z/z_h)^4,\qquad z_h=(\pi T)^{-1}.
\]

For a static mode proportional to $e^{-\kappa x_3}\phi(u)$, where $u=z/z_h$ and $\widehat\kappa=\kappa/(\pi T)$, the minimally coupled scalar equation with $M_5^2L^2=-3$ becomes

\[
-\frac{d}{du}\left[(1-u^4)u^{-3}\phi'(u)\right]
-3u^{-5}\phi(u)
=\widehat\kappa^2u^{-3}\phi(u).
\tag{1}
\]

This equation follows directly by inserting the metric in $(\nabla^2-M_5^2)\phi=0$. Standard quantization selects the source-free branch $\phi(u)\sim u^3$ at the boundary; the $u$ branch is excluded. At $u=1$, select the regular solution and exclude the logarithmic solution. The regular equation implies

\[
\phi'(1)=\frac{\widehat\kappa^2+3}{4}\phi(1).
\tag{2}
\]

Write $\phi=u^3\psi$ and define

\[
p(u)=u^3(1-u^4),\qquad w(u)=u^3,\qquad q(u)=9u^5.
\]

Equation (1) becomes

\[
\mathcal L\psi:=-(p\psi')'+q\psi
=\widehat\kappa^2w\psi.
\tag{3}
\]

The physical endpoint conditions give finite $\psi$ at both ends, $\psi'(0)=0$, and $\psi'(1)=(\widehat\kappa^2-9)\psi(1)/4$. Boundary terms from integration by parts vanish because $p$ vanishes at both endpoints. The lowest eigenvalue consequently has the variational characterization

\[
\widehat\kappa_0^2
=\inf_{\psi\ne0}
\frac{\displaystyle\int_0^1
\left[u^3(1-u^4)|\psi'|^2+9u^5|\psi|^2\right]du}
{\displaystyle\int_0^1u^3|\psi|^2du},
\tag{4}
\]

on the regular form domain. A constant trial function gives $\widehat\kappa_0^2\le6$.

For a lower bound choose the positive comparison function $v(u)=e^{-9u^2/16}$. Direct differentiation gives

\[
\frac{\mathcal Lv}{wv}
=\frac92+
\frac{u^2(1-u^2)(495-81u^2)}{64}
\ge\frac92.
\tag{5}
\]

The ground-state transform, with $\psi=v\eta$, reads

\[
\int_0^1\left[p|\psi'|^2+q|\psi|^2\right]du
=\int_0^1pv^2|\eta'|^2du
+\int_0^1\frac{\mathcal Lv}{v}|\psi|^2du.
\tag{6}
\]

The boundary term $[p(v'/v)|\psi|^2]_0^1$ vanishes on the regular domain, and the identity extends by form closure. Combining (4)–(6) proves

\[
\boxed{\frac92\le\widehat\kappa_0^2\le6,
\qquad
\frac{3}{\sqrt2}\le\frac{\kappa_0}{\pi T}\le\sqrt6.}
\tag{7}
\]

This is a complete inequality for the stated classical scalar radial problem, conditional on its application to the KK probe. Exploratory numerical shooting of (1), matching the source-free boundary solution to the regular horizon solution, gives $\widehat\kappa_0\simeq2.39628047$. Endpoint cutoffs $10^{-4}$, $10^{-5}$, and $10^{-6}$ gave $2.39628045694$, $2.39628046935$, and $2.39628046947$, respectively. The numerical value is our calculation, not a number quoted from the screening source, and is unnecessary for (7).

## Weak-coupling mass and its scope

[Andersen–Du–Strickland–Tantary, 2111.12160v2, §IV.2, Eqs. (44) and (47)](https://arxiv.org/html/2111.12160#S4.SS2) obtains the leading hard-scale matching parameters

\[
m_E^2=2\lambda T^2,\qquad m_S^2=\lambda T^2.
\tag{8}
\]

Here $m_E$ belongs to the adjoint $A_0$ field and $m_S$ to the six elementary adjoint scalars in the dimensionally reduced theory. They are computed by matching static, soft-momentum two-point functions; they are not the gauge-invariant screening pole of the cubic. Higher-order soft physics is also separate from this hard matching. The regime is $\lambda\ll1$, with a hierarchy between $T$ and $\sqrt\lambda T$.

Substituting $\lambda_N=\sqrt N$ into (8) would predict $m_S/T=N^{1/4}$ outside this regime and is unjustified. In contrast, (7) is a strong-coupling classical prediction of an order-$T$ gauge-invariant screening scale. Neither calculation supplies uniform error estimates for the exact finite-rank sequence.

## Why a thermal mass is not curvature confinement

There is an explicit weak-coupling distinction between a positive local thermal mass and a globally coercive potential. [Yamada–Yaffe, hep-th/0602074, §4.2](https://arxiv.org/html/hep-th/0602074#S4.SS2) computes the full one-loop potential along commuting scalar configurations. In its rescaled eigenvalues it has the form

\[
\overline V
=\frac{\pi^2T^3}{2}\sum_{m,n}
\left[h(\rho^{mn})+
\sum_A\frac{R^{-2}-\mu_A^2}{\lambda T^2}
(\rho_A^m-\rho_A^n)^2\right],
\tag{9}
\]

where $\mu_A$ denotes a chemical potential and $\rho^{mn}$ is the length of the scalar-eigenvalue difference. The same source gives

\[
h(v)=-\frac13+v^2-\frac43v^3+O(v^4),\qquad
h(v)\sim-\frac4{\pi^2}(2v)^{3/2}e^{-\pi v}
\quad(v\to\infty).
\tag{10}
\]

Thus at zero chemical potential and $R\to\infty$, the thermal part has positive quadratic curvature near the origin but saturates at large eigenvalue separation. This is an effective-theory result in its weak-coupling regime, not an assertion about the existence of the conditional plasma state in problem 117.

It also supplies a concrete reason why one cannot replace $\mu=1/R$ by $m_S$ or $\kappa_0$ in the microscopic inequality used in [regulated-midpoint.md](regulated-midpoint.md). The curvature term is an actual positive quadratic term in the Hamiltonian. A thermal self-energy or a spatial transfer eigenvalue is different data. Even the displayed effective potential does not obey a global lower bound $\overline V\ge a_T|\rho|^2-b$ with $a_T>0$ in the flat, zero-chemical-potential limit.

## Missing residue and local control

For a spatial transfer construction, after appropriate transverse projection, the correlator has a positive spectral representation of the form

\[
C_O(r)=\int e^{-\kappa r}\,d\rho_O(\kappa).
\tag{11}
\]

A gap bounds the support of $\rho_O$, not its weight. For example, knowing $\kappa\ge\kappa_*$ gives

\[
C_O(r+\ell)\le e^{-\kappa_*\ell}C_O(r),
\]

but leaves the starting amplitude $C_O(r)$ uncontrolled. In the classical bulk problem, normalized mode functions carry boundary coefficients $\phi_n(u)\sim b_nu^3$; residues depend on these coefficients and the action normalization. The eigenvalue estimate (7) alone bounds neither the $b_n$ nor their spectral sum. In the exact thermal theory the corresponding missing data are matrix elements of the normalized local operator.

The distinction is physical, not just an abstract possibility. [Hoyos–Paik–Yaffe, 1108.2053, §5](https://arxiv.org/html/1108.2053#S5) explains that a small mass deformation lets a lighter channel acquire a nonzero overlap with $T_{00}$. Its asymptotic screening mass then changes from the undeformed singlet value $2.3361\pi T$ to a value approaching $1.3731\pi T$ as the deformation tends to zero. At zero deformation the lighter-channel overlap vanishes by $R$-symmetry. This example is outside our undeformed probe, but directly illustrates why channel and residue information must accompany eigenvalues.

There is a further observable mismatch. Static screening probes the zero-Matsubara sector at large spatial separation. The desired local midpoint involves all Matsubara modes and all spatial momenta. With a common regulator before the separated-point limit,

\[
G(\beta/2,\mathbf0)
=T\sum_{n\in\mathbb Z}(-1)^n
\int\frac{d^3k}{(2\pi)^3}\,
\widetilde G_E(2\pi nT,\mathbf k).
\tag{12}
\]

The location of a pole of $\widetilde G_E(0,\mathbf k)$ cannot bound (12) by itself. In particular, screening supplies neither a nonzero uniform lower bound nor a polynomial upper bound on this midpoint.

A fixed region of size $O(\beta)$ could remove the extensive energy cost only after a quantitative localization theorem controls the replacement of the global Gibbs state by that region, its boundary effects, and the point insertion. Exponential decay with an uncontrolled prefactor does not do this. What remains missing is a bound uniform in $N$, $\lambda_N$, and the continuum limit on the relevant local operator norm or spectral weight, together with uniform localization error. These are not consequences of the classical gap (7).

## Verdict

The charged cubic has a well-defined candidate thermal length at classical supergravity order, with the explicit bound (7). This supports the physical plausibility of localization on a thermal scale. No source or derivation here establishes the needed finite-rank, coupling-uniform screening or residue estimate. Thermal screening therefore does not currently close the volume limit in the midpoint route, and even a midpoint bound would leave the selected off-strip continuation in problem 117 to be controlled separately.
