# Mixed-chamber row current

Date: 2026-10-22. Stopping the exact two-scalar continuation after its first wall gives an actual closed representation on the mixed scalar torus \(|t|>1\), \(|u|<1\). The physical \(tu\) wheel and the full two-scalar regular source remain intact. The inward scalar enters an ordinary Cauchy determinant; its insertion is holomorphic on a center annulus whose width is proportional to \(\log|t|\), independently of the inward scalar gap.

At fixed deficit \(D<H\), this representation has a concrete finite product of annular currents when \(\delta=\log|t|\ge2\varepsilon\), \(\varepsilon=-\log|u|>0\). Its source width is \(O(H\delta)\), and its full pair-kernel clearance is \(c\varepsilon/H\). It supplies closed mixed-chamber transport of the finite prefix without requiring \(H\delta<\varepsilon\).

The Cauchy reference functional itself has only an \(O(N)\) logarithmic norm at \(\varepsilon=c_u/N\). A sharp signed estimate for its coupled row insertion, including a deficit tail, remains necessary for the complete mixed-axis filter. The results below specify that remaining operation; they do not assert a full mixed-axis pressure theorem.

The starting first-wall identity is [double scalar common circle](double-scalar-common-circle.md), equations (18)–(25). The full coefficient interface is [joint polar amplitude](double-scalar-joint-polar-amplitude.md), equation (36). The derivation below keeps the source and normalization of those identities.

## Physical kernel and source

Use

$$
Q_{t,u}(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)},
\qquad
c(t,u)=\frac{1-tu}{(1-t)(1-u)}.
\tag{1}
$$

The independent physical variables are

$$
(t,u,w,p)=(x_1,x_2,x_3,y),\qquad q=tuw/p,
\tag{2}
$$

with the original transverse extraction in \(w,p\). The regular source is the complete two-scalar source

$$
R_N(Z)=\sum_{m\ge1}\frac{g_m}{m}p_m(Z)p_{-m}(Z),
\qquad
g_m=(1-t^m)(1-u^m)
\frac{w^m-p^m-q^m+(pq)^m}
{(1-p^m)(1-q^m)}.
\tag{3}
$$

An allowed collective insertion is included in \(F_N=e^{R_N}B_N\), evaluated on all original \(N\) physical slots. Its \(N\)-normalization is unchanged. Abelian removal is applied once to the resulting \(U(N)\) expression, before transverse extraction.

For comparison, inversion of the second scalar gives the exact identity

$$
\boxed{
\frac{Q_{t,u}(z)}{Q_{t,u^{-1}}(z)}
=u^{-2}
\frac{(1-tu z)(1-tu/z)}
{(1-t/u\,z)(1-t/(uz))}.
}
\tag{4}
$$

The factor \(u^{-2}\) follows from
\((1-uz)(1-u/z)=u^2(1-u^{-1}z)(1-u^{-1}/z)\).
Near the common physical phase, \(t/u\) has phase near zero, whereas the physical \(tu\) wheel has phase near \(-1/3\). The denominator in (4) introduces the central inverse-wheel divisor. Its zeros cancel the corresponding numerator of \(Q_{t,u^{-1}}\) in the full product. The construction below keeps (1) directly, so that cancellation is never assigned to a separate holomorphic source multiplier.

## First-wall row formula

Write

$$
|t|=e^\delta,\qquad |u|=e^{-\varepsilon},
\qquad \delta,\varepsilon>0.
\tag{5}
$$

For a row of length \(a\ge1\), let

$$
\mathcal O_a(v)=\{v,tv,\ldots,t^{a-1}v\},
\qquad
A_a=
(-1)^{a-1}t^{-\binom a2}
\frac{\prod_{j=1}^{a}(1-u t^j)}
{(1-t^a)\prod_{j=0}^{a-1}(1-u t^{-j})}.
\tag{6}
$$

Thus \(A_1=c(t,u)\). For two row centers with ratio \(z\), set

$$
K_{ab}(z)=
\prod_{i=0}^{a-1}\prod_{j=0}^{b-1}
Q_{t,u}(t^{i-j}z).
\tag{7}
$$

All products are canceled before evaluation. For \(a\ge b\), telescoping gives

$$
\boxed{
K_{ab}(z)=
\prod_{j=0}^{b-1}
\frac{(1-zt^{-j})(1-u zt^{a-j})}
{(1-zt^{a-j})(1-u zt^{-j})}
\frac{(1-t^{j-a+1}/z)(1-u t^{j+1}/z)}
{(1-t^{j+1}/z)(1-u t^{j-a+1}/z)}.
}
\tag{8}
$$

For \(a<b\), interchange the rows and replace \(z\) by \(z^{-1}\). Every surviving \(u\)-denominator in (8) has a nonpositive power of \(t\). Its modulus parameter is therefore at most \(e^{-\varepsilon}\). The pure \(t\) factors reduce to the usual cross-string expression and have radial gaps at least \(\delta\) on the common center torus.

Consequently there is no additional mixed wall on that torus as \(\varepsilon\downarrow0\). The apparent \(u^{-1}\)-root collisions in an uncanceled box product have been canceled by the physical wheel in (8).

For \(k=N-D\), define the actual first-wall term

$$
\boxed{
\begin{aligned}
\mathcal T_{N,D}^{\,t|u}
={}&\frac1{k!}\oint_{\mathbb T^k}
\sum_{\substack{a_1+\cdots+a_k=N\\a_i\ge1}}
\left(\prod_i A_{a_i}\right)
\left(\prod_{i<j}K_{a_i a_j}(v_i/v_j)\right)\\
&\hspace{25mm}\times
F_N\!\left(\bigcup_i\mathcal O_{a_i}(v_i)\right)
\,d\mu^k(V).
\end{aligned}
}
\tag{9}
$$

The common-circle first-wall theorem proves
\[
I_N^{U,\mathrm{ac}}=\sum_{D=0}^{N-1}\mathcal T_{N,D}^{\,t|u}
\]
on a sufficient initial source domain. This is the analytic continuation from the physical inside/inside index with only the \(t\) wall crossed. It is not a new branch obtained by replacing \(u\) by \(u^{-1}\).

Concretely, first choose an inward gap \(\varepsilon_0>(N+C)\delta\) while keeping \(N\delta\) small enough for the physical source. The ordinary first-wall proof applies there. Then vary \(u\) inside its unit disk to the desired gap \(\varepsilon>0\), with \(t\) fixed. The canceled kernel (8) has no common-center pole along this path, and the retained source (3) stays jointly holomorphic on its own physical annulus. Hence the actual first-wall equality continues along that path. The fixed-deficit terms can subsequently be continued farther in \(t\) using their smaller row displacement.

The maximum row displacement at deficit \(D\) is \(D\delta\). The full source (3), rather than a one-scalar remainder containing an unextracted \(u\)-letter, therefore gives a sufficient source condition

$$
(D+C_0)\delta<c_{\rm src}\beta,
\qquad 0<\varepsilon<c_0\beta,
\tag{10}
$$

with fixed spare margins in the remaining nome decays. Constants can be reduced to cover a neighborhood of the center torus. In particular:

* The complete sum (9) is valid on \(N\delta<c\beta\), for all positive inward gaps in the indicated physical chamber.
* Every fixed prefix \(D<H\) is valid on \((H+C_0)\delta<c\beta\), independently of how small \(\varepsilon\) is.

There is no condition \(H\delta<\varepsilon\) in (10). The remaining nome is still \(q=tuw/p\); its radial displacement \(\delta-\varepsilon\) is included in the physical source margin.

## Exact inward-scalar determinant

Set

$$
Q_u(z)=\frac{(1-z)(1-z^{-1})}{(1-uz)(1-u/z)},
\qquad B_a=(1-u)A_a,
\tag{11}
$$

and form the entire row-length sum before integrating:

$$
\begin{aligned}
\mathcal H_{N,k}(V;t,u)
={}&
\sum_{\substack{a_1+\cdots+a_k=N\\a_i\ge1}}
\left(\prod_i B_{a_i}\right)
\prod_{i<j}\frac{K_{a_i a_j}(v_i/v_j)}{Q_u(v_i/v_j)}\\
&\hspace{18mm}\times
F_N\!\left(\bigcup_i\mathcal O_{a_i}(v_i)\right).
\end{aligned}
\tag{12}
$$

For unequal row lengths, the quotient in (12) has at most a simple center-diagonal pole. The sum is symmetric in the center variables, so the residue of a simple diagonal pole changes sign under the corresponding transposition and vanishes. The remaining diagonal intersections have codimension at least two and are removable. This is the finite row-length symmetrization from the first-wall proof; no individual color term is declared regular at a collision.

Every other denominator has a nonzero \(t\)-exponent. Thus, for example, the center domain

$$
|\log|v_i||<\delta/16
\tag{13}
$$

is available uniformly as \(\varepsilon\downarrow0\), subject to the source margin (10). The \(j=0\) factors \(1-u\) were removed in \(B_a\), and the remaining \(u\)-denominators have \(j\ge1\), hence gaps at least a fixed multiple of \(\delta\). The same argument extends the insertion a small distance across the \(u\) unit circle while keeping \(\delta>0\) fixed.

The exact Cauchy determinant identity is

$$
\det\!\left[\frac1{1-u v_i/v_j}\right]
=u^{\binom k2}(1-u)^{-k}
\prod_{i<j}Q_u(v_i/v_j).
\tag{14}
$$

Consequently (9) is precisely

$$
\boxed{
\mathcal T_{N,N-k}^{\,t|u}
=\frac{u^{-\binom k2}}{k!}
\oint_{\mathbb T^k}
\det\!\left[\frac1{1-u v_i/v_j}\right]
\mathcal H_{N,k}(V;t,u)\,d\mu^k(V).
}
\tag{15}
$$

Neither the power of \(u\), the \(1/k!\), nor the original source may be dropped. At \(D=0\), this insertion is
\[
\mathcal H_{N,N}
=\left(\frac{1-tu}{1-t}\right)^N
\prod_{i<j}
\frac{(1-tu v_i/v_j)(1-tu v_j/v_i)}
{(1-t v_i/v_j)(1-t v_j/v_i)}
F_N(V).
\]
It retains the physical wheel, including at the singleton level.

## Reference norm without a quadratic-rank loss

For \(r=|u|<1\), Cauchy–Binet on the unit torus gives the pointwise inequality

$$
\left|\det\!\left[\frac1{1-u v_i/v_j}\right]\right|
\le
\det\!\left[\frac1{1-r v_i/v_j}\right].
\tag{16}
$$

Indeed, its Fourier expansion is a sum over
\(0\le m_1<\cdots<m_k\), with coefficient \(u^{m_1+\cdots+m_k}\) multiplying
\(\left|\det[v_i^{m_j}]\right|^2\).
Orthogonality and the exact factor in (15) therefore imply

$$
\boxed{
|\mathcal T_{N,N-k}^{\,t|u}|
\le \frac1{(r;r)_k}
\sup_{\mathbb T^k}|\mathcal H_{N,k}|,
\qquad
(r;r)_k=\prod_{j=1}^k(1-r^j).
}
\tag{17}
$$

This bounds the unnormalized reference functional. It divides by no signed partition function.

If \(\varepsilon=c_u/N\), concavity gives
\(1-e^{-c_u j/N}\ge(1-e^{-c_u})j/N\) for \(1\le j\le N\). Hence

$$
\frac1{(e^{-c_u/N};e^{-c_u/N})_k}
\le\frac{[N/(1-e^{-c_u})]^k}{k!}
\le e^{C(c_u)N},
\qquad k\le N.
\tag{18}
$$

At fixed \(\varepsilon>0\), the same reference norm is bounded independently of \(k\) by
\[
\exp\!\left(\frac{\pi^2}{6\varepsilon}\right).
\]
Thus the determinant normalization itself introduces no \(N^2\log N\) cost in either regime. The hard part of a sharp pressure estimate is the physical insertion in (12), not this reference normalization. Taking its arbitrary pointwise norm may lose the compact signed-core cancellation.

## Finite-depth annular representative

Fix an integer \(H\ge2\), assume \(\delta\ge2\varepsilon>0\), and define

$$
\eta_j=\frac{j\varepsilon}{8H},\qquad
\mathsf A_j=C_{j\delta+\eta_j}-C_{j\delta-\eta_j},
\qquad 1\le j\le H-1.
\tag{19}
$$

Here \(C_h\) is the positive full circle of logarithmic radius \(h\). The annular signs in (19) are its complete boundary orientation. For \(r=N-D\), use the full density

$$
\Omega_D(X;V)=
\prod_{i<j}Q(v_i/v_j)
\prod_{a<b}Q(x_a/x_b)
\prod_{a,i}Q(x_a/v_i)
F_N(V,X)\,d\mu(X),
\tag{20}
$$

with the original \(r\) unit-circle centers \(V\). For every \(D<H\),

$$
\boxed{
\mathcal T_{N,D}^{\,t|u}
=\frac{c(t,u)^N}{r!}
\oint_{\mathbb T^r}
\sum_{\substack{r\ge n_1\ge\cdots\ge n_{H-1}\ge0\\
\sum_j n_j=D}}
\left\langle
\prod_{j=1}^{H-1}\frac{\mathsf A_j^{\,n_j}}{n_j!},
\Omega_D(\,\cdot\,;V)
\right\rangle d\mu^r(V).
}
\tag{21}
$$

This is a representation of the actual fixed-deficit first-wall term (9), with no source replacement.

To prove it, evaluate the annuli successively from depth one upward, keeping all higher-depth variables on their complete boundaries. At depth \(j\), the only enclosed poles are \(t\) times the occupied depth-\((j-1)\) nodes. Their radial interval is strictly inside the \(j\)-th filling because \(\eta_j>\eta_{j-1}\). Inverse \(t\)-images of a depth-\((j+1)\) boundary have levels \(j\delta\pm\eta_{j+1}\), outside the narrower \(j\)-th filling.

The \(u\) and \(u^{-1}\) images shift radial height by \(\mp\varepsilon\). Since every \(\eta_j<\varepsilon/8\) and \(\delta\ge2\varepsilon\), none of these images enters any depth filling, whether its provider is on the same depth, an adjacent depth, or a more distant depth. In particular the exterior inverse-root nodes \(u^{-1}V\) are below the first annulus.

Every parent has one possible \(t\)-child. Repeated occupancy of that child vanishes by the double vector zero. Thus the occupied nodes form disjoint pure \(t\)-rows, and their depth counts satisfy exactly the inequalities in (21). Ordered child assignments cancel the displayed \(n_j!\) at each level. The remaining \(1/r!\) is the same unordered row-center normalization as in (9). Successive logarithmic residues reproduce the activities \(A_a/c^a\); multiplying by the original \(c^N\) gives (6). All signs are already in those actual residues and in (19).

The proof starts at generic nodes and extends through confluence by the fixed annular periods. No selected simple-residue formula is used as the definition at a collision.

## Guard and source width

On every circle product in (21), all four scalar denominators of the full \(Q\) satisfy

$$
\boxed{
|1-tz_a/z_b|,\ |1-tz_b/z_a|,\
|1-uz_a/z_b|,\ |1-uz_b/z_a|
\ge c\,\frac{\varepsilon}{H}.
}
\tag{22}
$$

For neighboring depth roofs the closest \(t\)-gap is
\(\eta_{j+1}-\eta_j=\varepsilon/(8H)\).
Other distinct depths have larger gaps. Within one depth the radial span is less than \(\varepsilon/4\), so neither the \(\varepsilon\) nor the \(\delta\) scalar shift is met. Original-root/first-depth \(t\)-clearance is \(\eta_1\); its \(u^{-1}\)-clearance follows from \(\delta\ge2\varepsilon\). These arguments use only moduli and hold for every scalar phase.

The physical radial span, including the original roots, is less than \(H\delta\). Thus the full source (3) has an open neighborhood of the complete current whenever (10) holds. There is a fixed number of circle colors for fixed \(H\). Expanding the annular powers costs at most \(2^D\) before their original factorials, and the profile sum is finite.

For \(K\) explicit raw coordinates, (22) gives the concrete kernel allowance

$$
|\mathscr K_{\rm raw}|
\le \mathfrak B_{N,K}
\left(\frac{CH}{\varepsilon}\right)^{C K^2},
\tag{23}
$$

when all additional polynomial factors are retained in their supplied coefficient bound \(\mathfrak B_{N,K}\). Equation (23) is used after a signed-core operation has exposed only those \(K\) coordinates. Applying it instead to all \(N\) physical slots gives a quadratic-rank logarithmic allowance and is not a sharp central pressure estimate.

The original row centers remain the marked real variables. Common rotation factors out of the ratio-dependent \(U(N)\) integrand before the single abelian division. In a local center chart the original real trace is the trace of those \(r\) free centers; annular auxiliaries receive no Fourier marks. A later compact-core calculation must retain this coarea and its original real Fourier operation. No complex auxiliary height is inserted into that trace.

## Actual mixed-axis transport and remaining estimate

Let \(\Phi_t,\Phi_u\) be the original compact coefficient-filter kernels, with the physical \(w,p\) extraction retained. For a fixed \(D<H\), the row formula (9) is holomorphic throughout the mixed chamber allowed by (10): its canceled center kernel has no torus pole, \(|u|<1\), and the full source is normally convergent. Therefore its closed product-filter pairing can be transported from

$$
\delta_N=c_t/N,\qquad \varepsilon_N=c_u/N
\tag{24}
$$

to any fixed
\[
\delta_*>\!0,\qquad
\varepsilon_*=\lambda\delta_*>0,\qquad
0<\lambda\le\tfrac12,\qquad
(H+C_0)\delta_*<c_{\rm src}\beta.
\]
The path stays on the \(t\)-outer, \(u\)-inner side. This is a deformation of a closed term of the actual continued index, so it belongs to the mixed outer/inner interface in joint-polar-amplitude (36). It is not a deformation of an angularly restricted representative.

The desired sharp finite-prefix estimate is

$$
\log\sum_{D<H}|\mathcal T_{N,D}^{\,t|u,SU}|
\le (N^2-1)P(-\delta_*,\varepsilon_*,b_\perp)
+B_{\beta,H,\delta_*,\varepsilon_*}N,
\tag{25}
$$

including the original transverse pairing or its Cauchy allowance. A fixed finite-color compact-core theorem can be applied to the circle colors in (21), but it must estimate the actual coupled source and its marked trace. Holomorphy of (12) and the reference norm (17) alone do not prove (25).

If (25) is established, the original charge slopes cancel against the filter and leave

$$
-A_t\delta_*+A_u\varepsilon_*
+C_\beta(\delta_*+\varepsilon_*)^2.
\tag{26}
$$

For every \(A_t,A_u>0\), choose
\(\lambda<\min(1/2,A_t/(2A_u))\), then \(\delta_*\) sufficiently small. This is a strictly negative quadratic-rank filtered exponent. The mirror axis has its own independent choice of \(\lambda\); no opposite source-width inequality is imposed by the exact current.

For the entire mixed-axis integral, a sufficient remaining tail estimate on (24) is

$$
\boxed{
\log\sum_{D\ge H}|\mathcal T_{N,D}^{\,t|u,SU}|
\le (N^2-1)P(-c_t/N,c_u/N,b_\perp)
+B_\beta(c_t,c_u)N-\gamma_\beta NH.
}
\tag{27}
$$

The full formula is source-admissible there when \(c_t<c\beta\), independently of \(c_u>0\). Equation (18) shows that its inward Cauchy reference costs only \(O(N)\). What (27) still requires is a deficit-sensitive signed norm for the physical row insertion \(\mathcal H_{N,k}\), or an equivalent bound for its complete annular current. Individual row multipliers and arbitrary source suprema do not supply that norm.

After filtering, (27) has linear exponent
\[
B_\beta(c_t,c_u)-\gamma_\beta H-A_t c_t+A_u c_u.
\]
Choosing \(c_u/c_t\) small and then \(H\) large would put it below the selected joint signal's \(4dP_0N+O(1)\) loss. The finite prefix could then use (25)–(26) at fixed radii. This is the concrete mixed-axis reduction furnished by the current, with both analytic estimates displayed rather than assumed.

The established results are the physical mixed continuation (9), the inward-gap-independent center annulus and exact determinant (12)–(15), the linear-rank reference norm (18), the guarded finite-depth current (21)–(23), and its closed mixed-axis transport. The sharp row/core estimate (25) and the all-deficit signed envelope (27) remain open in this note.
