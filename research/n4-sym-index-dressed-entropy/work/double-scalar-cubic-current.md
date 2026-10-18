# Cubic scalar current

Date: 2026-10-18. Two exact algebraic reductions are available for the complete scalar-current problem: the original pair kernel becomes one Cauchy determinant at the exact cubic point, and every nontrivial pure cyclotomic activity pole at deficit $D$ is cleared by a product of $2D-1$ elementary factors in each scalar. Neither reduction yet gives the required norm of the detuned, grouped current coupled to a signed core. The deductions below await independent review.

## Exact determinant

Use

$$
Q_{t,u}(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)},
\qquad c(t,u)=\frac{1-tu}{(1-t)(1-u)}.
$$

For an alphabet $X=(x_1,\ldots,x_s)$, set

$$
C_a(X)_{ij}=\frac1{1-a x_i/x_j},\qquad M=\binom s2.
$$

The multiplicative Cauchy identity gives

$$
\det C_a(X)
=\frac{a^M}{(1-a)^s}
\prod_{i<j}\frac{(1-x_i/x_j)(1-x_j/x_i)}
{(1-a x_i/x_j)(1-a x_j/x_i)}.
\tag{1}
$$

Consequently, as a rational identity,

$$
\boxed{
c(t,u)^s\prod_{i<j}Q_{t,u}(x_i/x_j)
=\frac{\det C_t(X)\det C_u(X)}{\det C_{tu}(X)}.
}
\tag{2}
$$

Apparent singularities created by the determinant quotient must be interpreted using this identity. In particular, it does not authorize discarding either numerator determinant at a mixed-node collision.

Let $\omega$ be a primitive cube root of unity. At $t=u=\omega$,

$$
Q_{\omega,\omega}(z)
=\omega\frac{(1-z)(1-z^{-1})}
{(1-\omega z)(1-\omega/z)}
=\frac{(1-z)^3}{1-z^3},
$$

and hence

$$
\boxed{
\prod_{i<j}Q_{\omega,\omega}(x_i/x_j)
=(1-\omega)^s\det C_\omega(X).
}
\tag{3}
$$

Thus the exact cubic wheel of pair factors has a determinant expansion with $s$ denominator factors per permutation, instead of a quadratic number. This is an identity of the original meromorphic kernel. Its integration is valid on any fixed cycle on which the stated kernels and source are holomorphic with the required clearance. A canonical attached current may itself have pure cyclotomic poles; (3) does not justify specializing that singular current at $t=u=\omega$ or taking its absolute norm there.

For detuned scalars $t=\omega e^{\eta+\delta}$ and $u=\omega e^{\eta-\delta}$, (2) remains exact, but the quotient has not been reduced to a comparably bounded sum of $O(s)$-factor terms. The numerator zero at the mixed node remains part of the original kernel and of the two raw determinants; replacing it by a new residue changes the current.

## Elementary scalar clearing

The scalar pole calculation in [double-scalar-outward-current.md](double-scalar-outward-current.md#scalar-pole-order) gives, away from center-merger divisors and source singularities,

$$
e_k:=\operatorname{poleord}_{\Phi_k(t)}\mathcal G_{N,N-D}
\le\left\lfloor\frac D{k-1}\right\rfloor,
\qquad 2\le k\le D+1,
\tag{4}
$$

and no nontrivial pure $t$ pole of larger order $k$. The same bound holds for $u$; the complete grouped current has no mixed scalar hook divisor. For $D\ge1$, define

$$
B_D(q)=\prod_{m=2}^{2D}(1-q^m),\qquad B_0(q)=1.
\tag{5}
$$

For $k\ge2$, its $\Phi_k$ multiplicity is $\lfloor2D/k\rfloor$. If $n=\lfloor D/(k-1)\rfloor$, then $nk\le2n(k-1)\le2D$, so

$$
\left\lfloor\frac{2D}k\right\rfloor
\ge\left\lfloor\frac D{k-1}\right\rfloor.
\tag{6}
$$

It follows that $B_D(t)B_D(u)\mathcal G_{N,N-D}$ has all nontrivial pure scalar activity poles removed, with the scope of (4). This statement does not remove center-merger divisors or their intersections with scalar divisors. It also makes no assertion about the order-$N-D$ activity pole at $q=1$; that divisor is separated from the cubic parameter region.

The product has the simple coefficient and exterior estimates

$$
\|B_D\|_{\ell^1}\le2^{2D-1},
\qquad
\boxed{
|B_D(q)|^{-1}\le\frac{\epsilon^{-(2D-1)}}{(2D)!}
\quad\text{if }|q|\ge e^\epsilon>1.
}
\tag{7}
$$

Indeed, $|1-q^m|\ge |q|^m-1\ge m\epsilon$ for every factor in (5). In particular, an exterior displacement $\epsilon=N^{-A}$ costs at most $O_A(D\log N)$ in the logarithm when the clearer is removed. There is no angular Diophantine assumption. On $1\le |q|\le e^{c\beta/D}$,

$$
|B_D(q)|\le(1+e^{2c\beta})^{2D-1}=\exp[O(D)]
\tag{8}
$$

for bounded $\beta$. The latter estimate controls multiplication by the clearer on such a scalar neighborhood; it does not estimate the cleared current.

## Grouped operator interface

The exact starting current is the inverse Young convolution (15) of [double-scalar-inner-wall-current.md](double-scalar-inner-wall-current.md#inverse-young-remainder). It keeps the full regular source, every free–captured and root–auxiliary factor, the original auxiliary normalization, and at least $\lceil D/3\rceil$ far physical auxiliary slots. Generic histories involve at most $D$ marked roots. At root merger, different mark sets can form divided differences and must remain grouped.

Already at one auxiliary slot, the complete inverse pole cloud can be enclosed by one contour of physical source width $\beta$. The resulting Cauchy operator is holomorphic through root and color confluence and preserves the original signed-core rank; see the rank-preserving base case of the inner-wall note. This shows why a bound on separate residue coefficients is unnecessarily singular.

For general $D$, the root-first construction below supplies a conditional closed-operator interface with $O(D)$ exceptional physical slots. The outstanding global step is to realize its contour margins throughout the complete auxiliary current and supply its holomorphic signed-core source bound. The operator must preserve the raw determinant zeros when coupled to that core. Its coefficient and norm loss should be at most $\exp[O(D^2)+O(D\log N)]$, or the larger explicitly allowed $\beta$-dependent bound, after removing (5).

The existing finite relative-current construction proves neither this operator norm nor separate signed-core estimates for each marked history. The isolated-star bound in [double-scalar-star-norm.md](double-scalar-star-norm.md) requires the returning cubic divisors to stay clear and does not supply the missing global grouping. Equations (2), (3), and (7) reduce algebraic parts of the problem; the detuned closed-current estimate remains open.

## Root-first cloud operator

This is a conditional exact interface, proved in the original variables before auxiliary residues are evaluated. Let $U\subset\mathbb C^*$ be a central domain satisfying

$$
\kappa\overline U\cap\overline U=\varnothing,
\qquad
\kappa\kappa'\overline U\cap\overline U=\varnothing,
\qquad \kappa,\kappa'\in\{t,u\}.
\tag{9}
$$

The root-root kernel is holomorphic on $U\times U$ and has a double zero on its diagonal. Fix the original auxiliary alphabet $X=(x_1,\ldots,x_D)$ and put

$$
W_X(v)=\prod_{a=1}^D Q(v/x_a),\qquad
P_X=\{\kappa x_a,x_a/\kappa:\kappa=t,u\}\cap U.
\tag{10}
$$

Count the generic pole branches in $P_X$, with multiplicity, and denote their number by $M$. The second separation in (9) prevents one auxiliary slot from supplying both a positive and an inverse pole in $U$. It supplies at most the two color branches of one orientation, so $M\le2D$. An auxiliary slot in $U$ supplies none by the first separation in (9). Thus $M\le2k$ if only $k$ auxiliary slots lie outside the central domain.

Let $C_0,C_1\subset U$ be closed contours, or relative contours with identical oriented endpoints. Assume their difference is homologous in $U\setminus P_X$ to a closed cloud cycle $\Gamma$. Keep every endpoint side piece needed for this homology. Let $F(V;X)$ be symmetric and holomorphic in the $r$ root variables on a neighborhood of the full deformation. Define

$$
I_r(C;F)=\frac{c^r}{r!}\int_{C^r}
\mathscr Q_r(V)\prod_iW_X(v_i)F(V;X)\,d\mu(V),
\qquad
J_{s,C}[H]=\frac{c^s}{s!}\int_{C^s}\mathscr Q_s(U)H(U)\,d\mu(U).
$$

For a retained root alphabet $U_0=(u_1,\ldots,u_{r-n})$, set

$$
\mathcal C_n^X[F](U_0)
=\frac{c^n}{n!}\int_{\Gamma^n}
\mathscr Q_n(W)\prod_{j=1}^nW_X(w_j)
\prod_{j,i}Q(w_j/u_i)
F(U_0\cup W;X)\,d\mu(W).
\tag{11}
$$

Then

$$
\boxed{
I_r(C_0;F)
=\sum_{n=0}^{\min(r,M)}
J_{r-n,C_1}\!\left[
\left(\prod_iW_X(u_i)\right)\mathcal C_n^X[F](U_0)
\right].
}
\tag{12}
$$

To prove the formula, substitute $C_0=C_1+\Gamma$ one root coordinate at a time. There are no root-root poles in the deformation, so symmetry gives the coefficient $1/[n!(r-n)!]$ exactly. Initially the sum runs to $r$. At distinct simple nodes, a nonzero residue can place at most one root at each node, because the diagonal double zero kills repeated occupancy. Therefore every term $n>M$ vanishes. The same truncation persists through confluence by continuing the entire $\Gamma^n$ period. Equivalently, a node of total pole order $p$ cannot support $m>p$ roots: the Vandermonde square has degree $m(m-1)$, whereas the residue has only $m(p-1)$ degrees available. Here $M$ counts pole branches, not distinct limiting points.

For $r=N-D$, the retained rank in (12) is at least $N-3D$, and the original auxiliary slots together with the captured roots number at most $3D$. Confluent mark sets have become one closed operator. They are not replaced by their union, and no source derivative has been discarded. The original far auxiliary slots remain present, so this operation does not erase their phase support.

## Cloud norm and remaining hypothesis

Suppose the cloud cycle in (12) has a representative of width comparable to $\beta$: in local logarithmic charts it is a fixed signed sum of boundaries $\Gamma=\partial\Omega$, of total logarithmic length $L_\Gamma\le CD$, inside the domain (9). For a fixed $h>0$, require every transformed node $\log x_a\pm\log\kappa$ to stay at least $h\beta$ from $\Gamma$, whether the node lies inside or outside. Also require the source to be holomorphic on a neighborhood of the whole cloud product. All nonlocal denominator factors must retain the same positive clearance. These hypotheses may hold on a parameter neighborhood through node and color confluence; no separation between interior nodes is required.

Absorb the cross factors $\prod_{j,i}Q(w_j/u_i)$ and any signed-core operation into a holomorphic, possibly Banach-valued source $G(W)$. The remaining cloud operator obeys

$$
\left\|
\frac{c^n}{n!}\int_{\Gamma^n}
\mathscr Q_n(W)\prod_jW_X(w_j)G(W)\,d\mu(W)
\right\|
\le
\frac{|c|^nL_\Gamma^n}{n!}
\exp\!\left[C(n^2+Dn)\left(1+\log\frac1\beta\right)\right]
\sup_{\overline\Omega^n}\|G\|.
\tag{13}
$$

Indeed, (9) bounds every captured-root pair denominator uniformly. Every root-cloud/auxiliary denominator has at least $ch\beta$ clearance, while all numerators are bounded on the fixed compact domain. There are $O(n^2+Dn)$ such factors. Integrating their bound gives (13), and the same argument applies to a fixed signed sum of cloud boundaries. Scalar parameters are in a compact neighborhood of the nontrivial cubic point, so $c$ is bounded. With $n\le2D$ and $L_\Gamma\le CD$, the prefactor $|c|^nL_\Gamma^n/n!$ costs at most $\exp[CD]$. Summing the allowed $n$ therefore costs

$$
\boxed{\exp\!\left[C D^2\left(1+\log\frac1\beta\right)\right]}
\tag{14}
$$

times the supplied source bound. There is no inverse power of the exterior displacement $N^{-2}$ or of $t-u$ in this conditional geometric norm.

Two hypotheses remain unsupplied for the complete scalar current. First, the auxiliary current must admit this fixed cloud clearance throughout its deformation, with side pieces included whenever transformed nodes meet a cut. Second, the source $G$ must satisfy the needed signed-core bound. The residual factor $\prod_iW_X(u_i)$ in (12) has not disappeared: an ordinary holomorphic insertion theorem requires the retained-core source domain to avoid its pole set with the required margin, or an additional joint-current argument. Thus (12)–(14) establish a conditional operator interface with rank loss $O(D)$ and its cloud norm, rather than the missing global detuned-current estimate.

## Common auxiliary translation

A finite joint-contour identity puts the root-cloud interface at the endpoint of a common auxiliary translation. It keeps all original auxiliary variables until after the transport. The construction is exact on charts with the endpoint clearance stated below; it does not by itself supply the width hypothesis of (13).

Take a central root arc $C_0:a\to b$ and the same central domain as in (9). Let $L_a(s)$ and $L_b(s)$ be the outward radial segments from $a$ to $e^s a$ and from $b$ to $e^s b$. For $0\le s\le H$, define

$$
X_s=e^sX,\qquad
C_s=L_a(s)+e^s C_0-L_b(s),
\qquad
\Gamma_s=C_s-C_0.
\tag{15}
$$

The root arc has fixed endpoints, and $\Gamma_s$ is the positively oriented boundary of its radial strip. Assume the whole strip lies in the central source domain. The moving root pole pool satisfies $P_{X_s}=e^sP_X$. Therefore the main arc $e^sC_0$ avoids the moving nodes whenever $C_0$ avoids the initial nodes. Require in addition that the endpoint connectors avoid all moving nodes throughout the homotopy. A strict angular margin between each transformed node and the two endpoint rays is a sufficient local hypothesis.

Start with the pole-free, unsubdivided pure-annulus current $\mathcal A=P_D(A_1,\ldots,A_D)$ of [double-scalar-annular-current.md](double-scalar-annular-current.md). On an auxiliary chart satisfying the endpoint hypothesis, transport the entire root-and-auxiliary chain using (15). Its auxiliary ratios $x_i/x_j$ are unchanged, so no free-pair scalar divisor is crossed. Root-root poles are absent by (9), and the root-auxiliary poles are avoided by the transported root contour. Keep the full source and full pair kernel on the original $r+D$ variables.

For a closed auxiliary subcurrent on which this transport is defined, Stokes gives the exact equality between the initial chain $(\mathcal A,C_0^r)$ and the terminal chain $(e^H\mathcal A,C_H^r)$. Fixed root endpoint faces have zero pullback of the holomorphic top form, since the differential of that root coordinate is zero there. If an auxiliary chart has a boundary, its homotopy side chain must also be retained. Subdividing the complete current into angular sectors is permissible only with these matching side chains and any inherited joint indentations.

At the endpoint, expand $C_H=C_0+\Gamma_H$. With the notation of (11), the resulting bulk identity is

$$
\begin{aligned}
&\frac{c^D}{D!}\int_{\mathcal A}
\mathscr Q_D(X) I_r(C_0;F)\,d\mu(X)\\
&\quad=
\frac{c^D}{D!}\int_{e^H\mathcal A}\mathscr Q_D(X)
\sum_{n=0}^{\min(r,2D)}
J_{r-n,C_0}\!\left[
\left(\prod_iW_X(u_i)\right)
\mathcal C_{n,\Gamma_H}^X[F](U_0)
\right]d\mu(X).
\end{aligned}
\tag{16}
$$

Equation (16) assumes the closed, endpoint-clear transport just stated. For local charts, append the oriented homotopy side currents before summing. The truncation follows from exactly the root-pole capacity argument for (12). Every terminal captured root is attached directly to a terminal auxiliary node; no union of historical mark sets is taken. The retained rank is at least $N-3D$, and all pair factors on the $D+n\le3D$ exceptional variables remain present. A common positive radial translation preserves the arguments, and therefore the original phase support, of every physical auxiliary slot.

Two qualifications prevent using (16) as the required global norm theorem. First, the complete inner-circle factors of $P_D$ generally contain auxiliary angles for which a moving node meets a fixed root endpoint. The ordinary fixed-endpoint argument does not remove this relative Gauss–Manin monodromy. The corresponding endpoint-collision and chart-side currents must be retained, unless a separate closed-core completion or endpoint estimate has been established.

Second, terminal node displacement is weaker than cloud-boundary clearance. If initial auxiliary logarithmic radii lie in $[a_-,a_+]$, then

$$
H+a_- -\max(\log|t|,\log|u|)\ge g\beta
\tag{17}
$$

puts every terminal central node a distance at least $g\beta$ radially outside the original unit-radius core arc. It does not put $\Gamma_H$ that far from all nodes. The strip encloses nodes which crossed $C_0$ and excludes nodes already outside it. In a single $P_D$ product, an inverse node from the common inner circle can be enclosed while a nearly coincident inverse node from an outer circle is excluded. Their separation is the original contour-level separation, potentially $O(DN^{-2})$. No contour distinguishing that pair has a fixed positive multiple of $\beta$ as its clearance.

Thus neither separate product terms nor separate transport histories satisfy (13) automatically. A recollection of the complete signed $P_D$ family, retaining all pair zeros and endpoint currents, is still needed before a cloud boundary of width comparable to $\beta$ or a corresponding grouped operator norm can be asserted. Formula (16) resolves the finite transport and rank bookkeeping on its stated charts; it does not resolve that recollection.

Equation (16) is a product-root arc identity and does not itself deform an affine trace section or a hard mean or occupancy predicate; applying it after physical mean conditioning requires a holomorphic product-contour or Fourier lift retaining its projector and side faces, or execution before disintegration on a chart with a genuine product-root domain.
