# One-nome fusion normal residue and Hesse closure

Date: 2026-10-23. The three-string normal residue has an explicit first-order differential operator. Its only new algebraic denominator is a cubic resultant, and the Hesse identity proves that this resultant never vanishes over a regular Hong–Liu spectator configuration away from existing collision divisors. Over a regular continuous theta-section family it vanishes identically. Thus the normal singularity separates exactly into the two regular sectors already found in batch 31; it does not generate an additional generic center equation over the isolated sector.

The companion [colored-fusion calculation](one-nome-colored-fusion-33.md) controls all $50^3$ internal nome-color choices: 61,250 have zero two-normal-denominator residue, while the remaining 63,750 reduce to three cubic numerators handled below. This is an exact local closure mechanism. It does not identify the physical contour with a sum of all normal cycles, evaluate an entire coherent root block, or establish the signed index pressure.

## Normal equation

Use the parameters and physical pair functions of [the cavity-residue calculation](one-nome-cavity-residue-32.md):

$$
L=50,\qquad \Delta=17\omega+\frac23,\qquad
S(z)=-\left[\frac{\theta_0(z+1/3;\omega)}{\theta_0(z-1/3;\omega)}\right]^3,
\qquad
W(z)=\frac{\Gamma(\Delta+z)^3\Gamma(\Delta-z)^3}{\Gamma(z)\Gamma(-z)}.
\tag{1}
$$

Here $\Gamma(z)=\Gamma_e(z;\omega,50\omega)$. Keep $M=N-3$ spectators $w_j$, and write the three particles as

$$
(z_0,z_1,z_2)=(s,s+\Delta+a,s+2\Delta+a+b),\qquad t=a+b.
\tag{2}
$$

The fixed center $s$ is assumed to avoid a collision with a spectator or its two third-period translates. Define the external factors

$$
e_r(s)=(-1)^{N-1}\prod_{j=1}^{M}S(s+r\Delta-w_j),\qquad r=0,1,2.
\tag{3}
$$

The identity $S(z)S(z+\Delta)S(z+2\Delta)=-1$ gives $e_0e_1e_2=1$. The normalized Bethe operators have exact local forms

$$
\chi_0=-u(a,b)\frac{t^3}{a^3},\qquad
\chi_1=v(a,b)\frac{a^3}{b^3},\qquad
u(0,0)=e_0=:u,\quad v(0,0)=e_1=:v,
\tag{4}
$$

where the functions $u(a,b),v(a,b)$ are analytic units. Consequently

$$
(1-\chi_0)(1-\chi_1)
=\frac{\mathcal D_0\mathcal D_1}{a^3b^3},\qquad
\mathcal D_0=a^3+u(a,b)t^3,\qquad
\mathcal D_1=b^3-v(a,b)a^3.
\tag{5}
$$

For the canonical color sector the physical triangle is $A(a,b)t^3/(a^3b^3)$ with analytic $A$. Dividing by the two Bethe denominators therefore leaves

$$
\frac{A(a,b)t^3}{\mathcal D_0\mathcal D_1}\,da\wedge db.
\tag{6}
$$

The other surviving color sectors replace $t^3$ by $b^3$ or $a^3$ and change the analytic factor $A$. Their exact nome carries must be included in that factor and its first derivatives. Spectator Bethe denominators can also be included in $A$ wherever they are regular; the resulting coefficients extend meromorphically in the spectator variables.

Removing the exact triple from a spectator's Bethe equation multiplies its pair product by $-1$. This cancels the change of rank parity between $N$ and $N-3$. Thus the surviving spectators obey precisely the rank-$M$ reduced equations when the full configuration is restricted to this fusion stratum. No new spectator equation is introduced.

## Complete-intersection residue

Let the leading homogeneous denominators be

$$
D_0=a^3+u(a+b)^3,\qquad D_1=b^3-va^3.
\tag{7}
$$

Their only common zero is the origin exactly when

$$
\boxed{R(u,v)=(1+u+uv)^3-27u^2v\ne0.}
\tag{8}
$$

Indeed, a nonzero common zero has $a\ne0$; setting $x=b/a$ gives $x^3=v$ and $1+u(1+x)^3=0$. The resultant of these two polynomials is (8). The assumptions $u,v\ne0$ also exclude a common direction at $a=0$, $b=0$, or $a+b=0$.

For a homogeneous polynomial $H$ of degree four, the Grothendieck residue with ordered denominator $(D_0,D_1)$ is

$$
\mathcal R_{u,v}[H]
=\operatorname{Res}_{(0,0)}\frac{H(a,b)\,da\wedge db}{D_0D_1}
=\sum_{x^3=v}\frac{H(1,x)}{3x^2[1+u(1+x)^3]}.
\tag{9}
$$

To obtain (9), use the blow-up chart $b=ax$: the homogeneous form becomes $da/a$ times $H(1,x)\,dx/[p(x)(x^3-v)]$, where $p(x)=1+u(1+x)^3$. The normal residue is the sum at the three roots of $x^3=v$. Equivalently it is the coefficient of $x^2$ in the remainder of $H(1,x)p(x)^{-1}$ modulo $x^3-v$. This also fixes the orientation: at $u=0$, the residue of $a^2b^2$ is one.

Write $M_k=\mathcal R_{u,v}[a^{4-k}b^k]$. Direct polynomial inversion gives

| $k$ | $R M_k$ |
| --- | --- |
| $0$ | $-3u(uv-2u+1)$ |
| $1$ | $3u(2uv-u-1)$ |
| $2$ | $u^2v^2-7u^2v+u^2+2uv+2u+1$ |
| $3$ | $-3uv(uv-2u+1)$ |
| $4$ | $3uv(2uv-u-1)$ |

This table evaluates every surviving cubic numerator after multiplication by a linear jet. In particular, define $L_a^{(P)}=\mathcal R_{u,v}[aP]$ and $L_b^{(P)}=\mathcal R_{u,v}[bP]$. Then

$$
\begin{array}{c|cc}
P&R L_a^{(P)}&R L_b^{(P)}\\ \hline
(a+b)^3&3(uv-2u+1)&-3(2uv-u-1)\\
a^3&-3u(uv-2u+1)&3u(2uv-u-1)\\
b^3&-3uv(uv-2u+1)&3uv(2uv-u-1).
\end{array}
\tag{10}
$$

## Exact first-jet operator

For any of the fixed cubic polynomials $P$ in (10), expand

$$
\begin{aligned}
A(a,b)&=A_0+A_a a+A_b b+O((a,b)^2),\\
u(a,b)&=u+u_a a+u_b b+O((a,b)^2),\\
v(a,b)&=v+v_a a+v_b b+O((a,b)^2).
\end{aligned}
$$

The full nonlinear local denominator (5) has the exact residue

$$
\boxed{\begin{aligned}
\operatorname{Res}_{0}\frac{A(a,b)P(a,b)\,da\wedge db}{\mathcal D_0\mathcal D_1}
={}&A_a L_a^{(P)}+A_b L_b^{(P)}\\
&+A_0\left(
u_a\partial_u L_a^{(P)}+u_b\partial_u L_b^{(P)}
+v_a\partial_v L_a^{(P)}+v_b\partial_v L_b^{(P)}
\right).
\end{aligned}}
\tag{11}
$$

Only these first jets can contribute. Under $(a,b)\mapsto(\rho a,\rho b)$, the cubic numerator, two cubic denominators, and two-dimensional volume form have net degree $-1$. The residue therefore selects precisely the coefficient of $\rho^1$ from the analytic factors. Differentiating the homogeneous residue in $u,v$ accounts for the linear perturbation of the denominator. This proves (11), including the derivatives of the Bethe units; freezing those units would lose terms.

The same scaling proves that an analytic numerator of order at least five has zero residue. This is the reason the degree-six color sectors vanish, independently of their higher Taylor coefficients. The argument requires $R\ne0$, so that the leading complete intersection is isolated and the local residue cycle persists under the scaling deformation.

The surviving cyclic carries do not create an immediate alternating cancellation. Their leading cubic numerators, measured against one unwrapped canonical triangle, are

$$
t^3,\qquad -e_2b^3=-\frac{b^3}{uv},\qquad -\frac{a^3}{u}.
\tag{12}
$$

Modulo the homogeneous ideal $(D_0,D_1)$ all three are the same class, since $b^3=va^3$ and $t^3=-a^3/u$. The distinct analytic first jets in (11), and the actual cycle coefficients, must determine their final combination.

## Hesse control of the center

Let

$$
P(s)=\prod_{j=1}^{M}\theta_0(s-w_j;\omega),\qquad
P_0=P(s),\quad P_+=P(s+1/3),\quad P_-=P(s-1/3).
\tag{13}
$$

The signs in (3) cancel because $M=N-3$. The third-period specialization gives exactly

$$
u=\left(\frac{P_+}{P_-}\right)^3,\qquad
v=\left(\frac{P_0}{P_+}\right)^3,\qquad
e_2=\left(\frac{P_-}{P_0}\right)^3.
\tag{14}
$$

Set

$$
I=P_0^3+P_+^3+P_-^3,\qquad J=P_0P_+P_-.
$$

Then the resultant is

$$
R=\frac{I^3-27J^3}{P_-^9}.
\tag{15}
$$

For an arbitrary spectator divisor, the numerator factors into the nine theta-section equations $P_++\zeta^kP_0+\zeta^\ell P_-=0$, with $k,\ell\in\{0,1,2\}$ and $\zeta^3=1$. On a regular reduced Bethe solution, however, the [Hesse classification](one-nome-hesse-classification-31.md) is much more restrictive.

Write $P=A+B+C$ for the three translation eigensections on the threefold elliptic cover. If the spectator configuration is in the regular Hong–Liu sector, none vanishes identically and

$$
A^3+B^3+C^3=\lambda ABC,\qquad \lambda^3\ne27.
\tag{16}
$$

For completeness, regular Hong–Liu divisors cannot also belong to the vanishing-component family. If $3\nmid M$, this follows from the deck-translation argument in the classification. If $3\mid M$, let $H\subset E[M]$ be the order-$M$ subgroup defining the divisor. The lattice determinant shows that $H$ is isotropic for the standard alternating pairing on $E[M]$; its order then gives $H=H^\perp$. Regularity excludes $1/3\in H$, so there is an $h=(r+s\omega)/M\in H$ with $3\nmid s$. The theta lift $B_hP(z)=e^{2\pi i s z}P(z+h)$ preserves the degree-$M$ section space and acts on $P$ by a nonzero scalar, because it preserves its divisor. For the third-period translation $A_\mathrm{tr}$, one has $A_\mathrm{tr}B_h=\zeta^s B_hA_\mathrm{tr}$. Hence $B_h$ cycles the three translation eigenspaces and relates their components of $P$ by nonzero factors. One vanishing component would force all three to vanish. This proves the required disjointness without an assumption about an isolated Bethe Jacobian.

The finite Fourier identities give

$$
I=3(\lambda+6)ABC,\qquad J=(\lambda-3)ABC,
\qquad \kappa:=\frac IJ=\frac{3(\lambda+6)}{\lambda-3}.
\tag{17}
$$

Therefore

$$
\boxed{
R=(\kappa^3-27)\left(\frac{P_+P_0}{P_-^2}\right)^3,
\qquad
\kappa^3-27=\frac{729(\lambda^3-27)}{(\lambda-3)^4}\ne0.
}
\tag{18}
$$

At a center with $P_0P_+P_-\ne0$, equation (18) proves $R\ne0$. Thus the two normal Bethe equations have no common exceptional direction there. In particular, a branch of regular full-rank Bethe roots cannot approach such an isolated three-string with a regular Hong–Liu spectator limit: any approaching branch would furnish a common nonzero direction of the leading equations. The only possible new singularity of the normal-residue coefficients lies on an already present collision divisor, not at a new generic center equation.

For a regular continuous-family spectator section, one translation component vanishes identically. The same Fourier identities give $I=3J$, so

$$
\boxed{R\equiv0.}
\tag{19}
$$

The isolated normal-residue formula then ceases to apply. This is an actual nonisolated normal direction requiring a period or a further resolution. Such a regular spectator family exists only if $3\mid M$, equivalently $3\mid N$. In particular, the subsequence $N\equiv1\pmod{150}$ eliminates this regular continuous alternative, but still retains centers colliding with spectator divisors and more complicated singular strata.

There is also a direct geometric closure of this continuous alternative. The exact three-string divisor has the section

$$
T_s(z)=\prod_{r=0}^{2}\theta_0(z-s+r/3;\omega)
=\theta_0(3(z-s);3\omega),\qquad T_s(z+1/3)=T_s(z).
\tag{20}
$$

Multiplying a spectator section by $T_s$ preserves its missing translation component. Hence adding an exact three-string to a rank-$M$ linear-family divisor gives a singular member of the corresponding rank-$N$ linear family. Choosing the physical $\Delta$ lifts or imposing the determinant-one center can change a nonzero section gauge or permute the three eigencharacters, but preserves the assertion that one component is absent. The regular open subset is dense in each such projective linear family, so this is its actual closure. The degenerate resultant therefore identifies a boundary of the known continuous sector. Its period is still required; identifying its closure does not assign it zero weight.

The rank-zero spectator case is also degenerate: $P\equiv1$ gives $u=v=1$ and $R=0$. It is outside the positive-rank regular Hong–Liu argument, and no empty-divisor exception is hidden in (18).

## Verification and remaining requirement

The [symbolic certificate](one-nome-fusion-normal-closure-33.py), with [saved output](one-nome-fusion-normal-closure-33.json), verifies the resultant, all five residue weights, the three cubic operators, the Fourier and Hesse identities, and every one of the $50^3$ color-order cases. Run it with `uv run --with sympy python research/n4-sym-index-dressed-entropy/work/one-nome-fusion-normal-closure-33.py` from the repository root. All checks passed. The proof of the scaling and residue-cycle statements is given above; the script does not substitute a numerical check for those arguments.

Together with the [colored-fusion note](one-nome-colored-fusion-33.md), the result replaces an uncontrolled generic three-string center equation by a finite explicit normal operator and a sharp Hesse-sector dichotomy. The residue maps the ordinary spectator weight to a rank-$N-3$ weight with a confluent first-jet insertion. Its value at the exact triple is a finite theta composite, but its weighted normal derivatives can still contain logarithmic gamma derivatives; no reduction of the entire first jet to theta functions is claimed. Subsequent collisions of that composite, nonisolated periods, and the contour coefficients are not evaluated. Consequently this local closure does not yet close the entire residue hierarchy or the signed coherent block at either $\theta=1.3$ or $\theta=2$.
