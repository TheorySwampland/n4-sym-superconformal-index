# Mixed endpoint ladder

Date: 2026-10-20. The actual two-orientation raw determinants can contain a directed chain from one compact core endpoint to the other. At a physical return resonance, the prescribed normal gaps on that chain sum to a quantity proportional to the scalar regulator. Consequently no simultaneous bow which keeps every pole on its original normal side can provide a regulator-independent gap. The auxiliary points can all lie in the interior of their phase arcs, the two node lists can be nonconfluent, and the chain has a nonzero coefficient in the full determinants. Thus closing the auxiliary circles and retaining determinant antisymmetry do not alone prove the missing deformation. This is a geometric obstruction to that particular normal-bow method, not a counterexample to a norm of the completed current or to the entropy claim. The deduction awaits independent review.

The physical mixed node lists are those of [double-scalar-mixed-node.md](double-scalar-mixed-node.md). The original mean cycle, radial guards and two-arc sector are those of [double-scalar-sparse-mixed-projector.md](double-scalar-sparse-mixed-projector.md). The improved Fourier estimate in [double-scalar-quadratic-endpoint-tail.md](double-scalar-quadratic-endpoint-tail.md) applies only after the needed deformation has been supplied.

## Physical normal convention

Write

$$
s=i|s|e^{i\theta},\qquad
\Delta_v=d_v-\frac{i\delta_v}{2\pi},\qquad
\epsilon_v=\frac{\delta_v}{2\pi|s|}>0,
\qquad v=t,u.
\tag{1}
$$

For an electric coordinate \(X\), the hyperbolic coordinate is \(a=iX/s\), and its normal is

$$
n(X)=\operatorname{Im}(e^{i\theta}a)
=\frac{\operatorname{Im}X}{|s|}
=-\frac{\log|e^{2\pi iX}|}{2\pi|s|}.
\tag{2}
$$

All added heights below are measured in this scaled normal, not in logarithmic radius. The sign is therefore opposite to a radial height. If the mean circle has logarithmic radius \(h\), while an auxiliary has logarithmic radius \(H+c_a\), put \(\rho_a=H+c_a-h\). Before any additional deformation, the first-layer arguments have the normals

$$
\begin{array}{c|c}
\text{argument}&\text{normal}\\ \hline
\lambda_v+x-a^+&
(\rho_+-\delta_v)/(2\pi|s|)\\
\lambda_v+a^--x&
-(\rho_-+\delta_v)/(2\pi|s|)\\
y=a^+-a^--\lambda_t-\lambda_u&
(\delta_t+\delta_u-c_++c_-)/(2\pi|s|)\\
y+\kappa_v&
-(\delta_v+c_+-c_-)/(2\pi|s|).
\end{array}
\tag{3}
$$

The last two rows are the product and outgoing external arguments. The common mean cancels from them.

On the top mean arc \(h=H\), an inner auxiliary has \(c_b=-\delta_{\min}/2\). Set

$$
\eta_b=\frac{\delta_{\min}}{4\pi|s|}
=\frac{\epsilon_{\min}}2.
\tag{4}
$$

Both raw arguments in (3) are negative at the inner level. If \(H_i,H_a^+,H_b^-\) denote added normal heights, preserving that side with improved clearance imposes

$$
H_a^+>H_i>H_b^-
\tag{5}
$$

at coincident tangential raw sites. For equal inner levels, the product argument is positive and the outgoing arguments are negative, so their improving directions are respectively

$$
H_a^+>H_b^-,
\qquad
H_a^+<H_b^-.
\tag{6}
$$

These inequalities are imposed at different tangential sites. They are not a local contradiction by themselves.

For a terminal outer level \(c_a>\delta_t+\delta_u\), both raw orientations require \(H_i>H_a\). For two unequal terminal levels, their spacing exceeds \(4(\delta_t+\delta_u)\), and all three external arguments in (3) have the same sign. Their improving arrows go from the larger radial level to the smaller radial level. On the bottom mean arc \(h=0\), every terminal auxiliary lies radially above the root circle, and both raw orientations again require \(H_i>H_a\). The two radial mean sides have the separate fixed tangential margin in sparse-mixed-projector (5). The obstruction below is entirely on the top arc, so no assumption about extending a hard angular indicator is used.

## Local return orientation

First take equal electric phases \(d_t=d_u=d<1/3\), and use centered tangential coordinates

$$
p=X^+-d,\qquad m=X^-+d,\qquad u=\xi,
\qquad c=1-3d>0.
\tag{7}
$$

The contact equations and arrows toward increasing added height are

$$
\begin{array}{c|c|c}
\text{contact}&\text{equation}&\text{arrow}\\ \hline
\text{positive raw}&p=u&u\longrightarrow p\\
\text{negative raw}&m=u&m\longrightarrow u\\
\text{product}&p=m&m\longrightarrow p\\
\text{outgoing}&p=m+c&p\longrightarrow m.
\end{array}
\tag{8}
$$

An outgoing return lowers the centered tangential coordinate by \(c\). Away from fixed endpoints, the affine assignment

$$
H_{\mathrm{raw}}(u)=-\kappa u,\qquad
H_+(p)=-\kappa p+a,\qquad
H_-(m)=-\kappa m-a,
\qquad 0<2a<\kappa c
\tag{9}
$$

improves every row of (8). More generally, replacing \(-\kappa u\) by \(h(u)\) requires \(h(p-c)-h(p)>2a\) at an outgoing contact. Thus the obstacle is not an interior directed cycle in this equal-level graph.

The positive return is the actual diagonal physical return. With the diagonal parameter \(1<v<3\),

$$
c=\frac{3-v}{2v},\qquad
\rho_{\mathrm{phys}}=\frac{c}{\sqrt{v+1}},
\qquad
\frac{c}{\rho_{\mathrm{phys}}}\in(\sqrt2,2).
\tag{10}
$$

These are the normalizations in [double-scalar-common-mean.md](double-scalar-common-mean.md), equation (8). A sufficiently small phase neighborhood preserving the strict inequality \(d_{\max}<1/3\) also has positive color-dependent returns. The wider condition \(d_v=1/3+O(\beta)\) alone does not imply that sign.

## Endpoint resonance

Let the compact raw interval be \(I=[-L_0,L_0]\). Choose an integer \(k\ge1\) and a scalar phase \(d_t<1/3\) satisfying

$$
c_t=1-3d_t,\qquad 2L_0=k c_t.
\tag{11}
$$

Set \(D=2k\), and put

$$
x_j=L_0-jc_t,\qquad 0\le j\le k.
\tag{12}
$$

Introduce \(k\) positive and \(k\) negative auxiliaries on the terminal inner circle, with tangential representatives relative to the middle of the top mean arc

$$
A_j=x_j+d_t,\quad 0\le j\le k-1,
\qquad
M_j=x_j-d_t,\quad 1\le j\le k.
\tag{13}
$$

If the auxiliary halfwidth satisfies \(L_X>L_0\), and the reference phase is \(d_*=d_t\), every auxiliary point is strictly inside its permitted phase arc. The sparse mixed sector allows this choice: one then takes \(W>L_X+L_0+|d_u-d_t|\) and keeps \(W+L_X<L_1\). Only \(x_0=L_0\) and \(x_k=-L_0\) are raw interval endpoints.

For each \(j=0,\ldots,k-1\), the three tangential first-layer arguments

$$
\Delta_t+x_j-A_j,\qquad
\Delta_t+A_j-M_{j+1}-1,\qquad
\Delta_t+M_{j+1}-x_{j+1}
\tag{14}
$$

vanish in their real parts. They are respectively a \(B\)-positive raw pole, the genuine outgoing \(t\) external pole, and a \(C\)-negative raw pole. Their increasing-height chain is

$$
x_0\longrightarrow A_0\longrightarrow M_1
\longrightarrow x_1\longrightarrow A_1
\longrightarrow\cdots\longrightarrow M_k
\longrightarrow x_k.
\tag{15}
$$

Let \(H_j,H_j^+,H_{j+1}^-\) be arbitrary added normal heights at the vertices of the \(j\)-th segment. They may depend on the other coordinates; the following pointwise telescoping identity does not require separate one-variable bows. The three signed clearances on the prescribed negative side of (14) are exactly

$$
\begin{aligned}
g_{j,1}&=H_j^+-H_j+\epsilon_t+\eta_b,\\
g_{j,2}&=H_{j+1}^--H_j^++\epsilon_t,\\
g_{j,3}&=H_{j+1}-H_{j+1}^-+\epsilon_t-\eta_b.
\end{aligned}
\tag{16}
$$

Therefore

$$
\sum_{j=0}^{k-1}\sum_{a=1}^3 g_{j,a}
=H_k-H_0+3k\epsilon_t.
\tag{17}
$$

An endpoint-fixed raw deformation has \(H_k=H_0=0\). A common motion of the mean gives the same height to both endpoints and still has \(H_k-H_0=0\). Thus if every displayed pole is required to have prescribed-side normal clearance at least \(g>0\), then

$$
\boxed{\qquad g\le\epsilon_t
=\frac{\delta_t}{2\pi|s|}.\qquad}
\tag{18}
$$

The terminal inner-circle offset has canceled exactly. In particular, no fixed-width normal bow of the type needed in quadratic-endpoint-tail (14)–(16) exists for this graph uniformly as \(\delta_t\downarrow0\).

The identity underlying (17) is already present in electric coordinates:

$$
\sum_{j=0}^{k-1}
\left[
(\Delta_t+x_j-A_j)
+(\Delta_t+A_j-M_{j+1}-1)
+(\Delta_t+M_{j+1}-x_{j+1})
\right]
=3k\Delta_t+x_0-x_k-k.
\tag{19}
$$

At (11), its real part is zero and its imaginary part is \(-3k\delta_t/(2\pi)\). This also explains why moving the auxiliary arc endpoints, or using the full closed auxiliary circles, does not remove (18): only the two raw endpoints enter the sum.

The resonant temperatures accumulate at zero on the actual diagonal family. Given fixed \(L_0\), take \(c_t=2L_0/k\) and

$$
v=\frac3{1+2c_t}.
\tag{20}
$$

For large \(k\), this lies in \(1<v<3\), and (10) gives \(\rho_{\mathrm{phys}}\to0\). At each such fixed temperature, \(k\) and \(D=2k\) are fixed while \(N\) can be arbitrarily large, so the construction is compatible with \(D\le\kappa N\) and \(m=N-3D+\ell>0\). It is not an argument that every temperature or every choice of compact endpoint is resonant.

## Actual determinant incidence

The graph (15) is realizable within the two physical raw determinants. Take their selected raw rows as

$$
\begin{aligned}
B:\;&x_0,\ldots,x_{k-1},y_1,\ldots,y_k,\\
C:\;&x_1,\ldots,x_k,z_0,\ldots,z_{k-1},
\end{aligned}
\tag{21}
$$

where the \(2k\) fresh rows are distinct and generic. Pair the \(B\)-positive columns with \(x_0,\ldots,x_{k-1}\), and pair the \(C\)-negative columns with \(x_1,\ldots,x_k\). Pair the unused \(B\)-negative and \(C\)-positive columns with their fresh rows. The row overlap has size

$$
\ell=k-1,\qquad
\#\{\text{raw rows}\}=2D-\ell=3k+1.
\tag{22}
$$

Thus this is an allowed overlap term, not an arbitrary graph appended to the kernel.

Unequal electric phases remove node confluence from the construction. Put \(e=d_u-d_t\), choose \(e\ne0\) sufficiently small, and avoid the finite set of multiples of \(c_t\) that occur in the lists below. The tangential node lists are

$$
\begin{array}{c|c}
B^+&x_j,\quad 0\le j\le k-1\\
B^-&x_j+e,\quad 1\le j\le k\\
C^+&x_j-e,\quad 0\le j\le k-1\\
C^-&x_j,\quad 1\le j\le k.
\end{array}
\tag{23}
$$

Each list \(B\) and \(C\) is then internally nonconfluent. The choice can be made inside the allowed \(O(\beta)\) electric-phase neighborhood, while keeping \(d_u<1/3\). The ladder still uses only the \(t\)-colored arguments (14).

Taking the selected raw pole coefficients in the full determinants leaves, up to nonzero exponential Jacobians and signs, the two ordinary Cauchy minors

$$
\det_{1\le i,j\le k}\frac1{Y_i-B_j^-}
\;\det_{0\le i,j\le k-1}\frac1{Z_i-C_j^+}.
\tag{24}
$$

Here \(Y_i,Z_i\) are the corresponding multiplicative raw marks. Both minors are nonzero for generic fresh rows because their row and node Vandermondes are nonzero and their denominators are clear. The internal \(x_j\) carries one pole from each determinant; antisymmetry within either determinant does not cancel their product.

The complete rational scalar kernel gives the same local check. At zero regulator the ladder phases form a pure \(t\)-axis string

$$
v_0,tv_0,t^2v_0,\ldots,t^{3k}v_0,
\tag{25}
$$

with the original raw roots at every third vertex. The adjacent \(t\)-pole coefficients are nonzero at generic \(u\ne t\). For \(L_0<1/12\), no \(t^h=1\) occurs for \(1\le h\le3k\): for \(h\equiv0\pmod3\), its phase displacement from an integer is nonzero and at most \(2L_0\); for the other two classes it stays away from an integer. Choosing \(u\) outside a further finite exceptional set makes every nonadjacent \(Q(t^h)\) finite and nonzero. The original regular source \(e^{R_N}\) is nonzero. This establishes a nonzero local polar coefficient for the unfiltered source. It does not assert nonvanishing for every holomorphic insertion.

The all-inner contour component is also present. The Abel–Goncharov recurrence in [double-scalar-annular-current.md](double-scalar-annular-current.md) gives

$$
P_D(x,\ldots,x)=x^D.
\tag{26}
$$

Consequently the coefficient of \(C_b^D\) in \(P_D(C_{R_1}-C_b,\ldots,C_{R_D}-C_b)\) is \((-1)^D\), which is \(+1\) for \(D=2k\). Its inherited normalized coefficient is \(1/(2k)!\), not zero. A zero of an isolated annular polynomial coefficient therefore does not exclude the ladder.

Finally, the original real trace does not exclude this contact geometry:

$$
\sum_{j=0}^k x_j=0.
\tag{27}
$$

The fresh raw rows and retained core can be chosen generically on the remaining real trace section. The Fourier product representation permits the same raw coordinates before reconstruction. No complex auxiliary mark has been substituted into that trace.

## Scope of the obstruction

Equation (18) rules out a simultaneous deformation that improves all the indicated denominators on their original normal sides. It also rules out any argument that obtains that property merely by using closed auxiliary circles, avoiding equal-color node collisions, or allowing a common mean displacement.

It does not rule out tangential detours that leave those normal half-planes, grouped residues, or a different current representation. Such a construction must retain its capture and endpoint terms. In particular, the internal two-sided \(t\)-pinches correspond to composite \(t^2\) captures. Splitting the colors avoids the \(tu\) node coincidence; it does not erase those genuine continued-core strata. The three-divisor square coefficient in [double-scalar-mixed-square-capture.md](double-scalar-mixed-square-capture.md) explicitly retains the \(t^2\) and \(u^2\) divisors as well as \(tu\).

Nor does a nonzero polar coefficient prove divergence after all variables are integrated. Endpoint integration can soften a local pinch, and the full \(P_D\) current can cancel periods between components. The calculation supplies no lower bound for that completed current. Its consequence is narrower and useful: a proof based on a uniformly separated prescribed-side raw graph needs either a nonresonance condition with a quantitative margin, an endpoint construction that changes this representation, or an explicit treatment of the resulting captured current.
