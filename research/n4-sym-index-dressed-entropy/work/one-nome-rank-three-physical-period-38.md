# Physical rank-three family period and midpoint trace

Date: 2026-10-25. At the actual one-nome parameters, the full rank-three index has an exact one-dimensional representation consisting of a two-sheet continuous-family trace and four explicit midpoint residues. Each sheet has the incidence fixed by the physical one-coordinate annulus. No gamma-pole residue remains in that annulus. The previously exposed regular points at $T=-1$ are intersections of the family with the midpoint divisor; their complete three-pole clusters have equal contour incidence and cancel. Thus these points do not supply an independent endpoint term after the full partial-divisor trace is retained.

This evaluates the tangent cycle prescription, not the remaining one-dimensional gamma integral or a large-rank limit. The formula keeps the physical color trace and does not replace it by the symmetric conic current of batch 37. The entry was reread in full. This new analytic derivation awaits separate review.

## Physical single-coordinate projector

Use the actual specialization

$$
L=50,\qquad \Delta=17\omega+\frac23,\qquad
S(z)=-\left[\frac{\theta_0(z+1/3;\omega)}
{\theta_0(z-1/3;\omega)}\right]^3,
\tag{1}
$$

and the physical pair weight $W$ and prefactor $\kappa_3=\mathcal C^2/3!$ of [the regular trace](one-nome-regular-physical-trace-35.md). In anchor-three coordinates,

$$
f(z_1,z_2)=W(z_1)W(z_2)W(z_1-z_2),
\qquad
\chi_2=S(z_2)S(z_2-z_1),\qquad D_2=1-\chi_2.
\tag{2}
$$

Let $T_2$ shift $z_2$ by $-\omega$, and set

$$
E_2(z_1,z_2)=\sum_{m=0}^{49}f(z_1,z_2-m\omega),
\qquad H_2=\frac{E_2}{D_2}.
\tag{3}
$$

The finite shift identity is exact:

$$
\boxed{(1-T_2^*)H_2=f.}
\tag{4}
$$

It uses $T_2^{50}f=\chi_2f$ and the nome periodicity of $\chi_2$. Therefore only one projector is needed to reduce the physical rank-three integral by one coordinate:

$$
\boxed{
\mathcal I_3
=\kappa_3\int_{C_1\times(C_2-T_2C_2)}
H_2\,dz_1\wedge dz_2.
}
\tag{5}
$$

Here $C_i$ is a positively oriented period-one horizontal loop. Choose small offsets

$$
0<\eta_2<\eta_1<\frac1{10}\operatorname{Im}\omega,
\tag{6}
$$

and choose $\eta_1$ away from the finitely many heights of projection branch values and collision images. The deformation from the original real torus crosses no pole of $f$. If a Bethe root meets an edge, use paired translated indentations. The complete own-coordinate root trace is unchanged by a root crossing the edge because the upper and lower representatives have identical residues. This is the ordinary-wall pairing of [batch 35](one-nome-global-wall-pairing-35.md), applied to the single denominator in (3).

The $z_2$ contour in (5) is the negative boundary of its short annulus. Its root incidences are therefore supplied by the ordinary one-variable residue theorem. There is no choice of a multivariate cap grouping in this step.

## Absence of an extra gamma residue

The absence of additional fiber residues in (5) follows from the actual gamma divisors and the full range $m=0,\ldots,49$; it is not a generic Bethe-formula assumption.

For commensurate nomes $(\omega,50\omega)$, the additive elliptic gamma has poles at

$$
z\equiv-(n+50r)\omega\pmod{\mathbb Z},
\qquad n,r\ge0,
\tag{7}
$$

and zeros at $z\equiv(51+n+50r)\omega$. A pole at $-k\omega$, $k\ge0$, has multiplicity $\lfloor k/50\rfloor+1$; the zero formula is its reflected counterpart.

Fix $z_1$ on $C_1$. The two spectators are $0$ and $z_1$, which are distinct and have no difference $\pm1/3$ modulo $E$. For either spectator $w$, put $d=z_2-w-m\omega$. On the short annulus, a collision lift of $z_2-w$ has nome integer $k\in\{-1,0\}$ by (6). Thus the effective integer $k-m$ lies in $[-50,0]$.

At the vector divisor $d=(k-m)\omega$, neither $\Gamma_e(d)$ nor $\Gamma_e(-d)$ has a zero: their arguments have nome exponents between $-50$ and $50$, whereas a gamma zero starts at $51$. The inverse vector factors therefore have zeros or are finite, and create no pole.

At $d=1/3+(k-m)\omega$, the only possibly singular chiral factor is

$$
\Gamma_e(\Delta+d)^3
=\Gamma_e((17+k-m)\omega)^3.
\tag{8}
$$

Its nome exponent is between $-33$ and $17$. Hence its pole order is at most three. The factor $S(z_2-w)$ has an exact pole of order three at this point. The other spectator factor is finite and nonzero because the two spectators are regular, so $D_2$ has an exact pole of order three. The reciprocal denominator in $H_2$ cancels (8).

At $d=-1/3+(k-m)\omega$, the potentially singular chiral argument instead has nome exponent $17-k+m\ge17$. It can be a zero, but cannot be a pole. Here the corresponding $S$ factor vanishes, and $D_2$ tends to one.

These exhaust the physical gamma pole and zero loci in the fiber. Both pair interactions obey the same bounds, and their collision divisors are disjoint for the regular spectator configuration. Consequently

$$
\boxed{
\text{The only poles of }H_2\text{ in the short }z_2\text{ annulus are zeros of }D_2.
}
\tag{9}
$$

The assertion is about the complete physical single-color numerator (3). A partial color range or a different nome lift need not satisfy the same elementary bounds.

## Global family and midpoint divisor

For fixed regular $z_1$, the elliptic map

$$
z_2\longmapsto\chi_2(z_1,z_2)
$$

has degree six. Its poles are of order three at $z_2=1/3$ and $z_2=z_1+1/3$, and its zeros are their two opposite translates. None cancel for the regular spectator configuration.

Four roots of $D_2=0$ are known exactly:

$$
M_2=\{(z_1,z_2):2z_2=z_1\text{ on }E\}.
\tag{10}
$$

Indeed, on this divisor $S(z_2-z_1)=S(-z_2)=S(z_2)^{-1}$. The doubling map has degree four, so (10) supplies four fiber roots. The [normalized continuous family](one-nome-rank-three-family-curve-37.md) has degree two over $z_1$ and lies in $D_2=0$. These two components are generically distinct, and their fiber degrees exhaust six. Thus, away from the existing collision divisor,

$$
\boxed{\operatorname{div}_0(D_2)=F+M_2.}
\tag{11}
$$

Both components are reduced generically. The midpoint component is the elliptic curve parameterized by $w\mapsto(2w,w)$; the family component is the anchored genus-two curve. At a collision of the two components, (11) is interpreted as a divisor identity with their separate branches retained.

## Full physical one-dimensional formula

Define the unscaled logarithmic derivative and its conventional normalization by

$$
g(z)=\partial_z\log S(z),\qquad h(z)=\frac{g(z)}{2\pi i}.
\tag{12}
$$

The function $g$ is even because $S(z)S(-z)=1$. At a simple fiber root,

$$
\partial_{z_2}D_2
=-\bigl[g(z_2)+g(z_2-z_1)\bigr].
\tag{13}
$$

Apply the residue theorem to the actual annulus in (5), use (9), and split its six roots by (11). The result is the exact full-index formula

$$
\boxed{
\begin{aligned}
\mathcal I_3
={}&\kappa_3\int_{C_1}\bigl[\mathcal B_F(z)+\mathcal B_M(z)\bigr],dz,\\
\mathcal B_F(z)
={}&\sum_{p\in F:\,z_1(p)=z}
\frac{E_2(z,z_2(p))}
{h(z_2(p))+h(z_2(p)-z)},\\
\mathcal B_M(z)
={}&\sum_{w\in E:\,2w=z}
\frac{E_2(z,w)}{2h(w)}.
\end{aligned}
}
\tag{14}
$$

There are two terms in the family sum and four in the midpoint sum. Every displayed root has its physical annulus incidence, equal to one. The sign from the negative annulus is canceled by the minus sign in (13), which fixes the positive normalization in (14).

Choose each root representative in the same short strip. Changing it by $\omega$ leaves $E_2$ unchanged at $D_2=0$, by (4), so the residue values in (14) are independent of that choice. The $z_1$ lift is the actual loop $C_1$; no nome-periodicity of either separate trace in $z_1$ is assumed.

At an ordinary ramified fiber, a sum in (14) is defined by its complete fixed-circle residue, rather than by dividing separately by a zero derivative. At a family-midpoint intersection, only the combined trace is regular; splitting it first can introduce opposite apparent poles. The fixed loop $C_1$ may be chosen to avoid all such values, so (14) gives two definite contour integrals with the same physical prescription. The complete trace also continues through those values by the argument below.

Equation (14) is a complete finite-rank reduction of the original physical integral. It does not yet evaluate its one-dimensional integrals, nor identify the separate family or midpoint integral with an isolated-root-only formula.

## Actual tangent cycle and seam cancellation

The [anchor-face transport](one-nome-anchor-face-transfer-38.md) provides a second derivation of the family term in (14), directly from the original two-projector kernel. Its physical face cycle is

$$
\Gamma_1=z_1^{-1}(C_1)\subset F.
\tag{15}
$$

Every preimage appears once. The compact homology class is nonzero and satisfies

$$
\int_{\Gamma_1}dz_1=2,\qquad
\int_{\Gamma_1}dz_2=1.
\tag{16}
$$

Let $\eta_3$ be the normal residue of the complete two-color anchor-three kernel. The upper-minus-lower $z_1$ face produces the actual carried residue

$$
\beta_2=(1-T_1^*)\eta_3
=\operatorname{Res}_F\left(H_2\,dz_1\wedge dz_2\right).
\tag{17}
$$

Its other seam is exactly closed:

$$
(1-T_2^*)\beta_2
=\operatorname{Res}_F\left(f\,dz_1\wedge dz_2\right)=0
\tag{18}
$$

on the regular family. Thus the second-coordinate seam and its regular corners cancel after the first carry. The selected physical family tube is

$$
\boxed{\mathcal I_{3,F}=2\pi i\,\kappa_3\int_{\Gamma_1}\beta_2
=\kappa_3\int_{C_1}\mathcal B_F(z)\,dz.}
\tag{19}
$$

This is the concrete tangent-cycle prescription missing from a reciprocal normal determinant. Its cycle is the physical transfer (15), not a complete projective direction sphere or an arbitrary cycle in the family.

For direct computation in the Hesse coordinates of batch 37,

$$
\beta_2=
\frac{ct\,E_2|_F}{3i\sqrt3\,x_2^2}\,dz_1,
\qquad
\mathcal B_F(z)=\frac{2\pi i c}{3i\sqrt3}
\sum_{z_1(p)=z}\frac{t(p)E_2(p)}{x_2(p)^2}.
\tag{20}
$$

All quantities are the actual physical single-color gamma values. The symmetric full-color numerator $G(T)$ is absent from (19)--(20); its first-jet replacement would alter the carried period.

## Complete incidence at the regular partial intersection

The two regular intersections of $F$ and $M_2$ are the points $x_2=0$ over $T=-1$. They are exactly the two ramification points of $z_1:F\to E$. The other four normalized intersections are the string boundary branches, which are already excluded from this regular calculation.

Fix one regular intersection and write $x=z_2-z_2^*$, $y=z_1-z_1^*$ after an analytic reparameterization preserving the fiber variable. The family has a simple projection branch and the midpoint branch is transverse to it. Thus

$$
D_2=U(x,y)\,x\,[y-\kappa x^2+O(x^3,xy,y^2)],
\qquad U(0,0)\ne0,\quad\kappa\ne0.
\tag{21}
$$

The physical numerator is holomorphic here because the particle configuration is regular. Absorb the unit and the coordinate Jacobian into an analytic function $A(x,y)$, with $A_0=A(0,0)$. The local two-form is

$$
\frac{A(x,y)\,dx\wedge dy}
{x[y-\kappa x^2+O(x^3,xy,y^2)]}.
\tag{22}
$$

For small $y\ne0$, it has one midpoint pole and two family poles in the $x$ fiber. Their leading fiber residues are

$$
r_M(y)=\frac{A_0}{y}+O(1),\qquad
r_{F,+}(y)=-\frac{A_0}{2y}+O(y^{-1/2}),\qquad
r_{F,-}(y)=-\frac{A_0}{2y}+O(y^{-1/2}).
\tag{23}
$$

The fractional terms cancel in the complete two-sheet family trace. The apparent simple pole then cancels against the midpoint trace. More strongly, choose a fixed small circle $|x|=\rho$ containing all three poles and no other polar component. On that circle the integrand is holomorphic in $y$, so

$$
r_M(y)+r_{F,+}(y)+r_{F,-}(y)
=\frac1{2\pi i}\int_{|x|=\rho}
\frac{A(x,y)\,dx}
{x[y-\kappa x^2+O(x^3,xy,y^2)]}
\tag{24}
$$

is holomorphic at $y=0$. This proves the complete cancellation including every higher jet and all fifty physical colors.

Here the contour incidence is fixed, not guessed. Choose the physical own-coordinate annulus edges away from this finite set of regular intersection points. For sufficiently small $y$, all three nearby poles lie in the same component of the complement of the two edges. They are all enclosed with incidence one, or all excluded with incidence zero. If a nome representative crosses an edge, its translated partner preserves the same complete trace by the own-coordinate pairing. Thus no transported one-versus-two choice occurs at this ordinary finite-fiber cluster in the physical reduction (14).

Cyclically, the same argument treats all six regular points over $T=-1$. Their combined family-plus-midpoint endpoint residue is zero. This conclusion does not rely on $G(-1)=0$, and does not set the family residue alone to zero: it is canceled by the explicit midpoint branch with the actual matching incidence.

## Relation to the three-anchor correction

The actual chain transport from [the companion note](one-nome-anchor-face-transfer-38.md) is

$$
3\mathcal J
=\langle C_3,K_1+K_2+K_3\rangle
+\left\langle C_0,(T_1^*+T_2^*-2T_3^*)
\frac{E_3\,dz_1\wedge dz_2}{D_3}\right\rangle,
\qquad \mathcal J=\mathcal I_3/\kappa_3.
\tag{25}
$$

Thus the anchor transport supplies an explicit single-denominator current; it does not authorize dropping the color correction in equation (31) of batch 37. Equations (17)--(20) instead follow that carry to the actual degree-two tangent cycle. Equations (21)--(24) then show precisely how its regular partial-intersection poles are completed by the midpoint divisor. The complete rank-three physical period is (14), with every fiber incidence fixed and no extra gamma residue in the physical short strip.

The remaining finite-rank task is to evaluate or control the one-dimensional sum in (14), including its behavior when the spectator loop is moved toward the string boundary. Extending this decomposition to large rank requires a corresponding description of the higher-degree partial divisors; no such classification is inferred from the rank-three result.
