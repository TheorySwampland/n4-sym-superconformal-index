# One-nome fusion center current

Date: 2026-10-23. The center shift of a three-string has a nontrivial first normal jet even though its value on the exact string is one. For a complete two-denominator fusion residue, the Hesse identity cancels this jet exactly on every positive-rank regular Hong–Liu spectator sector. The resulting center current is elliptic with periods $1,50\omega$, color by color. For a selected direction family of the full three-denominator kernel, the correction survives and has the explicit three-entry form (18) below. It involves only the fused theta value and derivatives of the physical Bethe operator; the unresolved logarithmic gamma derivatives of the original first jet drop out of this correction.

These are exact boundary currents, not a pressure estimate. The [physical-incidence calculation](one-nome-physical-incidence-34.md) identifies the anchored physical contour and its local complete-cluster limit, but also retains the pole-crossing currents required to transport that contour. The results here evaluate the center-shift correction of such transported normal cycles. They do not determine the global transport or an individual coherent root block.

## Exact center monodromy

Use the conventions of [the colored-fusion calculation](one-nome-colored-fusion-33.md), with $L=50$, $\Delta=17\omega+2/3$, and

$$
(z_0,z_1,z_2)=(s,s+\Delta+a,s+2\Delta+a+b).
\tag{1}
$$

There are $M=N-3$ spectators. The physical finite-shift relation is $f(z_i-L\omega)=\chi_i f(z)$, with every $\chi_j$ invariant under integer $\omega$ shifts of every particle. This is the specialization of [Aharony et al., equations (2.8)–(2.9)](https://arxiv.org/html/2402.03977v2). It holds for each physical nome-color summand and hence for any finite color sum with fixed coefficients.

Let $K$ be the physical weight divided by any fixed set of Bethe factors $1-\chi_i$ that contains the relevant string factors. Simultaneously shifting the three particles by $-L\omega$ changes the center $s$ and gives the exact identity

$$
K(s-L\omega,a,b)=\Phi(s,a,b)K(s,a,b),\qquad
\Phi=\chi_0\chi_1\chi_2.
\tag{2}
$$

At the exact string, $\Phi(s,0,0)=1$, by the order-three pair identity. To evaluate its first jet, put

$$
e_r(s)=(-1)^{N-1}\prod_{j=1}^{M}S(s+r\Delta-w_j),\qquad
V_r=\partial_s\log e_r,\qquad e_0e_1e_2=1.
\tag{3}
$$

The internal pair contributions cancel in the product of the three monodromies. The external factors give

$$
\boxed{\Phi=1+aV_1+(a+b)V_2+O((a,b)^2).}
\tag{4}
$$

Set $u=e_0$, $v=e_1$, and

$$
U=\partial_s\log u,\qquad V=\partial_s\log v.
$$

Then $V_1=V$, $V_2=-U-V$, so (4) becomes

$$
\Phi=1-Ua-(U+V)b+O((a,b)^2).
\tag{5}
$$

Every quantity in (2)–(5) is unchanged by spectator nome colors. No large-rank approximation is involved.

## Hesse cancellation for a complete normal residue

For the two selected string denominators, the local kernel is

$$
\frac{F(s,a,b)P(a,b)}{\mathcal D_0\mathcal D_1}\,da\wedge db,
\quad
\mathcal D_0=a^3+u(a,b)(a+b)^3,
\quad
\mathcal D_1=b^3-v(a,b)a^3,
\tag{6}
$$

where $P$ is $(a+b)^3$, $a^3$, or $b^3$. The remaining color sectors have zero residue by the exact degree argument of batch 33. Let $J_P(s)$ denote the complete local Grothendieck residue of (6), and $F_0(s)=F(s,0,0)$.

The denominator units and their jets are periodic under $s\mapsto s-L\omega$. Equation (5) changes only the numerator's first jet. Thus the already established first-jet residue formula gives

$$
J_P(s-L\omega)-J_P(s)
=-F_0\bigl[U L_{P,a}+(U+V)L_{P,b}\bigr],
\tag{7}
$$

where $L_{P,a},L_{P,b}$ are the rational coefficients in [the normal-closure table](one-nome-fusion-normal-closure-33.md).

Write

$$
\begin{aligned}
R&=(1+u+uv)^3-27u^2v,\\
A&=u+uv-2,\qquad B=2uv-u-1,\qquad C=uv-2u+1.
\end{aligned}
\tag{8}
$$

For $P=(a+b)^3$, $L_{P,a}=3C/R$ and $L_{P,b}=-3B/R$. Consequently

$$
\boxed{J_{(a+b)^3}(s-L\omega)-J_{(a+b)^3}(s)
=\frac{3F_0}{R}(AU+BV).}
\tag{9}
$$

The corresponding corrections for $P=a^3,b^3$ are respectively $-u$ and $-uv$ times (9), with their own $F_0$.

For regular HL spectators, batch 33 proved that

$$
\kappa=\frac{1+u+uv}{(u^2v)^{1/3}}
=\frac{3(\lambda+6)}{\lambda-3}
\tag{10}
$$

is independent of $s$, using compatible theta cube roots. Differentiating the cubed identity, or locally the logarithm, gives the exact tangent relation

$$
\boxed{AU+BV=0.}
\tag{11}
$$

This also holds at a zero of $1+u+uv$ by continuation; division by that quantity is not required. Since $R\ne0$ away from the established collision divisors, equations (7)–(11) prove

$$
\boxed{J_P(s-L\omega)=J_P(s),\qquad J_P(s+1)=J_P(s).}
\tag{12}
$$

The result holds for each color separately, for every fixed allowed color subset, and after imposing the physical color charge constraint. It is stronger than the zeroth-order statement $\Phi=1$: the first-jet correction vanishes after the complete normal residue. It does not assert that the raw kernel or each selected projective direction is periodic.

Thus a complete two-denominator fusion current is a meromorphic elliptic one-form in the center. Its integral over the complete boundary of a center strip of height $L\omega$ is zero, and the sum of its center residues is zero. Its possible center poles lie on the existing collision divisors or on additional spectator singularities already excluded from the generic calculation. This gives an exact center balance for this normal cycle. It does not identify a transported physical cycle with that complete cycle.

For regular continuous spectators, $R\equiv0$ and the isolated normal-residue construction is unavailable. The geometric embedding of that degeneration into the closure of the rank-$N$ linear family remains valid, but no period on that family is assigned by (12). The rank-zero spectator exception is also unchanged.

## Current of a selected direction family

Now retain all three string Bethe denominators and use $a=\rho x$, $b=\rho$. Define the projective direction polynomials

$$
d_0=x^3+u(x+1)^3,\qquad
d_1=1-vx^3,\qquad
d_2=(x+1)^3+(uv)^{-1},\qquad D=d_0d_1d_2.
\tag{13}
$$

For the three contributing color sectors, the leading kernel, including its normal differential, is

$$
F_0(s)\rho^{-2}\frac{H_P(x)}{D(x)}\,dx\wedge d\rho,
\qquad
H_{(a+b)^3}=(x+1)^6,\quad
H_{b^3}=(x+1)^3,\quad
H_{a^3}=x^3(x+1)^3.
\tag{14}
$$

Equations (4)–(5) give the exact change of its exceptional-divisor one-form:

$$
\boxed{\Delta\operatorname{Res}_{\rho=0}K
=-F_0\frac{H_P(x)}{D(x)}\bigl[(x+1)U+V\bigr]dx.}
\tag{15}
$$

This is the additional current for any transported direction subcycle. For a simple root $x_*$ of $d_i$, its coefficient is obtained explicitly by dividing the numerator of (15) by $d_i'(x_*)\prod_{j\ne i}d_j(x_*)$. Arbitrary integer incidence numbers can therefore be retained without replacing the cycle by the complete sphere.

On the HL branch, introduce the local tangent speed $h$ by

$$
U=hB,\qquad V=-hA.
\tag{16}
$$

It is well-defined locally: $A=B=0$ implies $u=v=1$ and $R=0$, excluded here. The bracket in (15) is $h(Bx+C)$.

Let $\Gamma_i$ encircle all three roots of $d_i$ and no roots of the other two direction polynomials. For generic parameters these are nine distinct finite directions. Summing (15) over one such family gives

$$
\Delta J_{P,i}=F_0h\,T_{P,i}.
\tag{17}
$$

The exact coefficients are

$$
\boxed{
(T_{(a+b)^3,0},T_{(a+b)^3,1},T_{(a+b)^3,2})
=\frac{9u}{R}\bigl(v(u-1),\ v-1,\ -(uv-1)\bigr),
}
\tag{18}
$$

$$
T_{b^3,i}=-uv\,T_{(a+b)^3,i},\qquad
T_{a^3,i}=-u\,T_{(a+b)^3,i}.
\tag{19}
$$

These expressions are generally nonzero. Their sum over $i=0,1,2$ is exactly zero. Thus the full-sphere cancellation and the surviving partial-cycle correction are both explicit. If a direction moves to infinity, the formulas continue as sums over the corresponding projective family, including that point; it cannot be discarded.

One algebraic derivation of (18) is to compute the coefficient of $x^2$ in

$$
\left[-H_P(x)(Bx+C)\left(\prod_{j\ne i}d_j(x)\right)^{-1}\right]\bmod d_i(x)
$$

and divide by the leading coefficient of $d_i$. This gives the sum of the three simple residues without selecting a numerical cube-root branch.

## Complete color and charge sum

Keep the actual allowed color set and any fixed charge-projector coefficients. Denote the sums of the zeroth analytic factors over the three surviving order sectors by $F_A,F_B,F_C$, corresponding to $(a+b)^3,b^3,a^3$. Then define

$$
F_{\rm eff}=F_A-uvF_B-uF_C.
\tag{20}
$$

The full family correction is simply

$$
\Delta J_i=hF_{\rm eff}\,T_{(a+b)^3,i}.
\tag{21}
$$

All 50 colors of each internal particle have been retained before the exact degree-six vanishing and sector grouping. If the original SU trace is used, its condition $\sum m_i=0\pmod{50}$ must be retained in these sums. If an isolated root block is put in anchored clock form, the $g=\gcd(N,50)$ charge-sector rule from [the coherent clock trace](one-nome-coherent-clock-trace-32.md) must be retained. In particular, this rule cannot be silently replaced by the one at rank $N-3$. The anchored *total-index integral* itself is valid for every rank, as proved in the companion physical-incidence note.

The coefficients $F_A,F_B,F_C$ are zeroth fused values, so they are finite theta expressions after the gamma fusion identity and finite nome shifts. The correction (21) consequently contains no unknown logarithmic gamma first jet. It is an explicit finite current that must accompany a center-strip comparison whenever the physical transport selects an incomplete direction cycle.

There is additional discrete transport data. Under $s\mapsto s+L\omega$, the theta cube roots $P_+/P_-$ and $P_0/P_+$ each acquire the factor $\zeta^{ML}$, where $\zeta^3=1$. Hence individual directions can be permuted within a family when $3\nmid M$. The family sum (18) is invariant under this permutation; an individually labeled-direction calculation must retain it.

## Verification and scope

The [exact symbolic certificate](one-nome-fusion-center-current-34.py), with [saved output](one-nome-fusion-center-current-34.json), verifies the Hesse tangent cancellation, all nine entries of the three color-sector current table, and their total cancellation. It was run with `uv run --with sympy python research/n4-sym-index-dressed-entropy/work/one-nome-fusion-center-current-34.py`; all checks passed.

The new control is twofold: a complete normal fusion residue has an exactly vanishing center anomaly on the regular HL branch, and every incomplete direction-family correction is the explicit theta current (21). The remaining task is the global wall transport described in [one-nome-physical-incidence-34.md](one-nome-physical-incidence-34.md), together with continuous-family periods and further collision strata. No equality between that transport and a complete normal cycle, no signed rank recurrence, and no full clock-block pressure are asserted.
