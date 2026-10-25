# Anchor descent and the rank-three tangent period

Date: 2026-10-25. An exact finite-color identity reduces the sum of the three rank-three anchored Bethe kernels from double family poles to simple poles. Its tangent residue uses only three single-color traces, rather than three complete two-color traces and their first normal derivatives. The identity extends to every rank as an alternating sum of kernels with fewer denominators. It is an identity of the actual physical meromorphic kernels; it does not identify their differently anchored physical cycles.

A second calculation evaluates a genuinely symmetric tangent current on the anchored rank-three genus-two curve. Its global period reduces to three logarithmic classes on a rational quotient. One of these classes comes from six regular partial-intersection points, not from particle collisions. The complete physical family period still requires the contour transport and the accompanying denominator-omitted currents. The entry and input were read in full. The new analytic derivation awaits separate review; no large-rank entropy conclusion follows.

## Exact anchor identity

Use the physical functions of [the regular trace](one-nome-regular-physical-trace-35.md), with $L=50$, and work temporarily with all $N$ particle coordinates. The physical numerator depends only on differences:

$$
f(u)=\prod_{i<j}W(u_i-u_j),\qquad
T_i f(u)=f(u-\omega e_i),\qquad
T_1\cdots T_Nf=f.
\tag{1}
$$

The last equality is simultaneous-translation invariance. The reduced operators are periodic under every $T_j$, and

$$
T_i^Lf=\chi_i f,\qquad D_i=1-\chi_i,\qquad
S_i=\sum_{m=0}^{L-1}T_i^m.
\tag{2}
$$

Consequently $D_i$ commutes with every $T_j$ and $(1-T_i)S_i f=D_i f$. For $B\subset[N]$, set

$$
G_B=\prod_{j\in B}S_jf,\qquad D_B=\prod_{j\in B}D_j,
\qquad G_\varnothing=f,\quad D_\varnothing=1.
\tag{3}
$$

The physical complete color numerator with particle $i$ anchored is $G_{[N]\setminus\{i\}}$. It has exactly $L^{N-1}$ terms with the anchored color fixed to zero. All finite carries are retained in (3).

There is the exact meromorphic identity

$$
\boxed{
\sum_{i=1}^N\frac{G_{[N]\setminus\{i\}}}{D_{[N]\setminus\{i\}}}
=\sum_{\substack{B\subset[N]\\|B|\le N-2}}
(-1)^{N-|B|}\frac{G_B}{D_B}.
}
\tag{4}
$$

For a proof, introduce commuting Laurent variables $x_i$ with $\prod_i x_i=1$. Expanding $\prod_i[1-(1-x_i)]=1$ and dividing by $\prod_i(1-x_i)$ gives

$$
\sum_{i=1}^N\prod_{j\ne i}\frac1{1-x_j}
=\sum_{|B|\le N-2}(-1)^{N-|B|}
\prod_{j\in B}\frac1{1-x_j}.
\tag{5}
$$

Multiply (5) by $\prod_i(1-x_i^L)$, replace $x_i$ by $T_i$, and apply the resulting Laurent-polynomial identity to $f$. Every factor $1-T_i^L$ becomes $D_i$, and every quotient $(1-T_i^L)/(1-T_i)$ becomes $S_i$. Dividing by $\prod_iD_i$ proves (4) away from its polar set, hence everywhere as a meromorphic identity. No inverse difference operator or convergence of an infinite shift sum is assumed.

At rank three, put $G_i=G_{[3]\setminus\{i\}}$ and $E_i=S_if$. Then (4) is particularly short:

$$
\boxed{
\frac{G_1}{D_2D_3}+\frac{G_2}{D_3D_1}
+\frac{G_3}{D_1D_2}
=\frac{E_1}{D_1}+\frac{E_2}{D_2}
+\frac{E_3}{D_3}-f.
}
\tag{6}
$$

The three $E_i$ contain only $3L=150$ evaluations of $f$. The three $G_i$ contain $3L^2=7{,}500$ evaluations. Equation (6) includes the first normal carry information exactly, even though its right side requires no normal derivative of $f$.

## Exact tangent residue

Consider a regular rank-three family branch. Choose a local normal coordinate $q$ and a tangent coordinate $t$, and factor the three denominators using [the reduced family normal form](one-nome-regular-family-normal-form-36.md):

$$
D_i=q\,a_i(q,t),\qquad a_i(t)=a_i(0,t).
\tag{7}
$$

At least one $a_i$ is nonzero at every regular point, but an individual $a_i$ can vanish. First work away from those additional zero divisors. Let

$$
z_1=u_1-u_3,\qquad z_2=u_2-u_3,\qquad
dz_1\wedge dz_2=J(q,t)\,dq\wedge dt.
\tag{8}
$$

The cyclic anchored coordinate pairs $(u_2-u_1,u_3-u_1)$ and $(u_3-u_2,u_1-u_2)$ give the same two-form as (8). Thus (6) may be multiplied by this common form without inserting an anchor-dependent sign.

The individual anchored tangent residue is

$$
\eta_i=
\left.\partial_q\left[
\frac{G_i(q,t)J(q,t)}{a_j(q,t)a_k(q,t)}
\right]\right|_{q=0}dt,
\qquad \{i,j,k\}=\{1,2,3\}.
\tag{9}
$$

This is the coefficient of $dq/q$ in a double-pole kernel. In particular, replacing it by the leading value of its numerator gives the wrong current.

Taking the normal residue of the exact identity (6) instead gives

$$
\boxed{
\eta_1+\eta_2+\eta_3
=J(0,t)\left[
\frac{E_1|_F}{a_1(t)}+
\frac{E_2|_F}{a_2(t)}+
\frac{E_3|_F}{a_3(t)}
\right]dt.
}
\tag{10}
$$

Here $F$ denotes the family. The sum of all gamma first derivatives, root second derivatives, and carry derivatives in (9) has canceled. Formula (10) is valid by meromorphic continuation at points where one $a_i$ vanishes; it retains the resulting poles rather than deleting them.

A coordinate change that changes the off-family retraction can change an individual representative in (9) by an exact tangent differential. For example, if $q$ is unchanged and $t'=t+c(t)q$, the coefficient of $dq/q$ changes by $-d(cA_0)$, where $A_0(t)dq\wedge dt/q^2$ is the leading term. Closed periods are unchanged. Equation (10), whose right side comes from a simple-pole form, has the ordinary intrinsic Poincaré-residue interpretation.

## Hesse evaluation

The [family-curve calculation](one-nome-rank-three-family-curve-37.md) constructs the theta embedding

$$
E:\quad X^3+Y^3+Z^3=\lambda XYZ,
\qquad \lambda\ne0,\quad\lambda^3\ne27.
\tag{11}
$$

Use the section pencil and its normal deformation

$$
Q=qR_0+R_1-tR_2,
\qquad [X:Y:Z]=[R_0:R_1:R_2].
\tag{12}
$$

On the family $q=0$, the three particle points have $Y/Z=t$ and their $x_i=X/Z$ satisfy

$$
P(x)=x^3-\lambda tx+(t^3+1)=0.
\tag{13}
$$

Let $c\ne0$ fix the normalization of the elliptic differential by

$$
du=c\,\frac{dt}{3x^2-\lambda t}.
\tag{14}
$$

The same $c$ is used at all three roots. Differentiating the line equation in (12) gives

$$
\partial_tu_i=\frac{c}{P'(x_i)},\qquad
\partial_qu_i=-\frac{cx_i}{P'(x_i)}.
\tag{15}
$$

The standard root identities $\sum_i1/P'(x_i)=\sum_ix_i/P'(x_i)=0$ confirm the fixed Abel sum. With

$$
\delta=(x_1-x_2)(x_1-x_3)(x_2-x_3),
\qquad
\delta^2=4\lambda^3t^3-27(t^3+1)^2,
\tag{16}
$$

the Jacobian in (8) is

$$
\boxed{J(0,t)=\frac{3c^2}{\delta}.}
\tag{17}
$$

Indeed, substituting (15) in the two-by-two determinant gives
$3/[(x_1-x_2)(x_1-x_3)(x_2-x_3)]$ after factoring out $c^2$.

The exact theta normal equation from batch 36 gives

$$
\boxed{a_i(t)=3i\sqrt3\,\frac{x_i}{t}.}
\tag{18}
$$

Combining (10), (17), and (18) yields an explicit physical anchor-sum current:

$$
\boxed{
\eta_1+\eta_2+\eta_3
=\frac{c^2t}{i\sqrt3\,\delta}
\left(\sum_{i=1}^3\frac{E_i|_F}{x_i}\right)dt,
\qquad
E_i|_F=\sum_{m=0}^{L-1}f(u-m\omega e_i)\big|_F.
}
\tag{19}
$$

All quantities on the right are explicit theta or gamma values on the Hesse fiber. No local Jacobian is being substituted for a global incidence number.

## A symmetric current with a global period formula

There is a related current that does descend to the compact anchored curve and whose periods can be reduced completely. Define the symmetric color numerator

$$
\overline G(u)=\frac1L
\sum_{m_1,m_2,m_3=0}^{L-1}
f(u_1-m_1\omega,u_2-m_2\omega,u_3-m_3\omega).
\tag{20}
$$

On the common Bethe family every $\chi_i=1$. Subtracting the anchored color and wrapping all relative colors then proves

$$
\overline G|_F=G_1|_F=G_2|_F=G_3|_F=:G.
\tag{21}
$$

The factor in (20) is $1/L$, because there are $L$ common-color choices. The function $G$ is periodic on the elliptic root configuration and symmetric in all three particles. It therefore descends to a meromorphic function of the unordered anchored family coordinate $T=t^3$. It is rational in $T$: on the compact configuration curve, local lifts have meromorphic gamma numerators, and the finite trace has no possible pole away from the existing collision divisors.

The product relation $\prod_i\chi_i=1$ implies

$$
\sum_{i=1}^3\frac1{D_jD_k}
=\sum_{i=1}^3\frac1{D_i}-1.
\tag{22}
$$

Consequently the symmetric meromorphic form

$$
\Omega_{\mathrm{sym}}
=\overline G\,dz_1\wedge dz_2
\sum_{i=1}^3\frac1{D_jD_k}
\tag{23}
$$

has only a simple pole along a generic family point. Its normal residue depends only on $G$, not on any derivative of $\overline G$:

$$
\eta_{\mathrm{sym}}
=GJ\sum_i\frac1{a_i}\,dt.
\tag{24}
$$

Since $\sum_i1/x_i=\lambda t/(t^3+1)$, equations (17)–(18) evaluate it globally:

$$
\boxed{
\eta_{\mathrm{sym}}
=\frac{c^2\lambda}{3i\sqrt3}\,
G(T)\frac{dT}{(T+1)\delta},
\qquad
\delta^2=4\lambda^3T-27(T+1)^2.
}
\tag{25}
$$

The genus-two curve maps with degree three to the rational conic in (25). The map is the quotient by the alternating particle permutations. Odd permutations act by $\delta\mapsto-\delta$, so (25) is a sign differential. In particular, its compact genus-two periods are controlled by a rational differential on this conic; there is no unaccounted Abelian differential on the compact genus-two curve in this specific current.

At the two Weyl discriminant values, use $\delta$ as local coordinate. The factor $dT/\delta$ is regular, and $G(T)$ is an even Laurent series in $\delta$. Therefore the residue is zero there even if $G$ has a pole. Such poles are of the second kind and have a rational primitive on the conic after the nonzero-residue terms are subtracted.

The possible nonzero residues of (25) lie over $T=0$, $T=\infty$, and $T=-1$. The first two are the two pairs of string branches. The last point is a regular partial intersection: one $x_i$ vanishes and its individual normal coefficient $a_i$ vanishes, while the other two remain nonzero. It gives two points on the conic and six points on the genus-two curve. Unless $G(-1)=0$, its residue is nonzero. At a chosen conic point with $T=-1$ and $\delta=\delta_*$, the residue is explicitly

$$
\boxed{
r_* =\frac{c^2\lambda}{3i\sqrt3\,\delta_*}\,G(-1),
\qquad \delta_*^2=-4\lambda^3.
}
\tag{26}
$$

No nonvanishing of $G(-1)$ is asserted without evaluating that trace.

Here is a finite logarithmic presentation of every closed period of (25). Choose $d^2=-27$ and rationalize the conic by

$$
v=\frac{\delta-d}{T},\qquad
v_0=\frac{d^2+2\lambda^3}{d}.
\tag{27}
$$

The two points over $T=0$ have $v=v_0,\infty$; the two points over $T=\infty$ have $v=d,-d$. Let $v_+,v_-$ be the two values over $T=-1$, ordered consistently with the sign of $\delta$. Put

$$
h_0=v-v_0,\qquad
h_\infty=\frac{v-d}{v+d},\qquad
h_*=\frac{v-v_+}{v-v_-}.
\tag{28}
$$

Let $r_0,r_\infty,r_*$ be the residues of the conic differential (25) at the zero of $h_0,h_\infty,h_*$, respectively. Odd permutation changes the sign of the differential, so each companion pole has the opposite residue. Subtracting the three logarithmic derivatives leaves a rational differential with zero residue everywhere on $\mathbb P^1_v$. Its partial fractions have a rational primitive. Thus

$$
\boxed{
\eta_{\mathrm{sym}}
=r_0\,d\log h_0+r_\infty\,d\log h_\infty
+r_*\,d\log h_*+dR(v)
}
\tag{29}
$$

for a rational function $R$, pulled back to the genus-two curve. In particular, for any closed lifted curve $\gamma$ avoiding these poles,

$$
\boxed{
\int_\gamma\eta_{\mathrm{sym}}
=2\pi i\left[
r_0\,\operatorname{wind}_\gamma h_0
+r_\infty\,\operatorname{wind}_\gamma h_\infty
+r_*\,\operatorname{wind}_\gamma h_*
\right].
}
\tag{30}
$$

The degree-three map is fully ramified at the string branches, so a small loop around such a branch has winding $\pm3$ for the corresponding $h$. It is unramified at $T=-1$, so those local windings are $\pm1$. Formula (30) includes these multiplicities automatically. It is a complete tangent-period reduction for (23), with the three scalar residues still determined by the exact finite color trace.

## Physical carry and cycle limitation

The symmetric form (23) is not the sum of the three physical kernels in (6): $G_i$ and $\overline G$ agree on the family but have different normal first jets. Equations (10) and (24) give their exact difference without taking those jets individually:

$$
\boxed{
\eta_1+\eta_2+\eta_3-\eta_{\mathrm{sym}}
=J\sum_i\frac{E_i|_F-G}{a_i}\,dt.
}
\tag{31}
$$

This is the retained anchor/color correction. Unlike $G$, the single-color traces $E_i|_F$ are not individually periodic under shifts of a different particle. Thus (31) cannot be discarded or treated as a scalar rational differential of $T$ without an additional cancellation.

For one fixed physical anchor, the exact carry is also explicit. With anchor $3$, let $G_3=S_1S_2f$ and $K_3=G_3dz_1\wedge dz_2/(D_1D_2)$. Then

$$
(1-T_1)K_3=\frac{E_2\,dz_1\wedge dz_2}{D_2},
\qquad
(1-T_2)K_3=\frac{E_1\,dz_1\wedge dz_2}{D_1}.
\tag{32}
$$

Taking normal residues shows that crossing a short-strip edge changes the tangent representative by the corresponding explicit simple-denominator current. Equation (32) is applied to the full meromorphic kernel before taking the residue; replacing $\chi_i$ by one too early would erase it.

Finally, each physical anchor has its own common short-strip cycle, generated by the shifts of the other two particles. The three cycles are related by a change of anchored coordinates, but they are not the same two-chain in a fixed universal-cover chart. Adding their kernels as in (6) does not by itself permit replacing three distinct integrals by one integral of that sum. The required transport carries the terms in (32), their partial intersections at $T=-1$, and their collision endpoints. Consequently neither (10) nor (30) assigns the physical family incidence or proves that the physical genus-two handle sector vanishes.

The new result is an explicit all-rank anchor descent identity, a derivative-free rank-three physical anchor-sum current, and a closed global period formula for the symmetric current with its previously hidden regular partial-intersection class retained. The next concrete step is to apply (32) to the actual three anchor-cycle transports and determine whether their correction cancels (31) or supplies an additional period.
