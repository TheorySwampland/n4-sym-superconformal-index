# Trace-preserving square period

Date: 2026-10-20. The complete local mixed-pair current has a nonzero closed period around the product-content divisor. Its bulk and single-capture terms cannot cancel that period. The square residue can also be realized as a closed Leray current inside the original complexified real-trace manifold, by allowing the external midpoint to move in the normal tube. This avoids any exchange of a nondecaying continued FI integral with an external contour. At four physical slots the resulting trace current is explicitly nonzero for a generic nonvanishing physical source. This establishes an unavoidable local square current, not a global lower bound or a closed-cycle norm theorem. The deduction awaits independent review.

The exact mixed capture coefficient is from [double-scalar-mixed-square-capture.md](double-scalar-mixed-square-capture.md); the full external wall list is [double-scalar-mixed-external-wall.md](double-scalar-mixed-external-wall.md). An independent realization with actual closed multiplicative core circles is [double-scalar-closed-square-current.md](double-scalar-closed-square-current.md).

## Full local period

Keep the notation
$$
\Lambda=\lambda_t+\lambda_u,\qquad
d=\lambda_u-\lambda_t,\qquad
y=a^+-a^--\Lambda,\qquad
m=\frac{a^++a^-}{2}.
\tag{1}
$$
Thus
$$
a^\pm=m\pm\frac{\Lambda+y}{2},\qquad
A=m+\frac{d+y}{2},\qquad
D=m+\frac{-d+y}{2}.
\tag{2}
$$

Work at generic scalar parameters with $d\ne0$. Choose a small disk $|y|<\eta$ which excludes $y=\pm d$, the two outgoing external sites $-\kappa_t,-\kappa_u$, all nonzero nome layers, and every other divisor of the inherited source. The two intermediate core sites $A,D$ stay a fixed distance from the original core endpoints throughout a small midpoint chart. Let $\mathcal C_+$ be the common endpoint-fixed contour used in the mixed-square calculation.

Write the exact continued local core functional as
$$
\mathcal F_n(y,m)
=\mathcal F_{\mathrm{bulk}}(y,m)
+\mathcal F_A(y,m)+\mathcal F_D(y,m)
+\mathcal F_{\square}(y,m).
\tag{3}
$$
This includes all bulk, single, and double captures. Every remaining physical external factor is included in a prefactor $P(y,m)$ holomorphic on the disk; in particular it includes the outgoing factors $\Psi_b(y+\kappa_t)\Psi_b(y+\kappa_u)$. For generic parameters, $P(0,m)$ is nonzero.

The bulk in (3) vanishes at $y=0$, and both singles are holomorphic there. These facts follow on the common cleared contour: the bulk retains the zero $\Psi_b(y+2\omega)$, and in each single capture its one factor $\Psi_b(-y)$ cancels that zero. Thus only the double capture contributes to the period about the origin.

Define
$$
\begin{aligned}
\mathcal R_b(d)
&=\operatorname*{Res}_{y=0}K_b(y,d)
=\frac{4\pi^2c_b^5\kappa_b^2e^{2\pi id^2}}{v_b(d)},\\
S_0(x;m,d)
&=\kappa_b^2e^{\pi i[(x-m-d/2)^2+(x-m+d/2)^2]}.
\end{aligned}
\tag{4}
$$
Here $c_b=\operatorname{Res}_{z=0}\Psi_b(z)$ and $\kappa_b=-4\pi^2c_b^2$. The complete small-loop period is exactly
$$
\boxed{
\begin{aligned}
\oint_{|y|=\eta}P(y,m)\mathcal F_n(y,m)\,dy
={}&(2\pi i)^3P(0,m)\mathcal R_b(d)\\
&\times\frac1{(n-2)!}
\int_{\mathcal C_+^{n-2}}V_{n-2}(x)
\prod_jS_0(x_j;m,d)\\
&\hspace{22mm}\times
H_n(m+d/2,m-d/2,x;0,m)\,d^{n-2}x .
\end{aligned}
}
\tag{5}
$$

The source $H_n$ is the original source evaluated at the two captured roots, exactly as in the preceding capture identity. The factor $(2\pi i)^3$ consists of the two core captures and the external small loop. The factor $1/(n-2)!$ already includes all ordered choices of the two captured core slots. No extra square multiplicity is inserted.

At fixed FI, (5) retains its original exponential source. Since the complete reflected factor $S_0$ is entire and the inherited $H_n$ has the common deformation neighborhood, the remaining contour in (5) can be returned to the original core contour without a pole crossing. This statement is confined to the local chart with those source hypotheses.

For $n=2$, the remaining integral is empty. Equation (5) then has the nonzero coefficient
$$
(2\pi i)^3P(0,m)\mathcal R_b(d)
H_2(m+d/2,m-d/2;0,m).
\tag{6}
$$
The exact physical regular source is an exponential and is nonzero. The other retained factors are also nonzero at generic parameters away from their displayed divisors. Consequently (6) gives an actual nonzero local period of the displayed four-slot physical block, not merely a possible pole of an isolated scalar coefficient.

## Closed current on the trace manifold

Let the original core have trace $\sum_{i=1}^nx_i=T$ on its real physical line. Use transported induced Hausdorff measure. The following Jacobian calculation is written in unit-speed real coordinates; its common holomorphic transport factors are retained on both sides.

For an ordered pair of captured core labels $1,2$, set
$$
r_1=x_1-A(m,y),\qquad
r_2=x_2-D(m,y),\qquad
S=\sum_{j=3}^nx_j.
\tag{7}
$$
On the complexification of the original trace equation, solve
$$
\boxed{
m=\frac{T-S-y-r_1-r_2}{2}.
}
\tag{8}
$$

Equations (2), (7), and (8) define local holomorphic coordinates $(r_1,r_2,y,x_3,\ldots,x_n)$ on the same trace manifold. In particular,
$$
\begin{aligned}
x_1&=\frac{T-S+r_1-r_2+d}{2},\\
x_2&=\frac{T-S-r_1+r_2-d}{2},\\
a^+&=\frac{T-S-r_1-r_2+\Lambda}{2},\\
a^-&=\frac{T-S-r_1-r_2-\Lambda}{2}-y.
\end{aligned}
\tag{9}
$$
The sum $x_1+x_2+S=T$ is exact everywhere on this tube, including at positive scalar regulators. No complex value is substituted for $T$.

Take positively oriented normal circles with
$$
|r_1|,|r_2|\ll |y|=\eta
$$
and radii small compared with $|d|$ and the endpoint margins. They surround the poles $r_1=r_2=0$ while excluding their opposing partners $r_1=-y,r_2=-y$. This product of three normal circles is a closed Leray current inside the original trace manifold. The tube moves the external midpoint as prescribed by (8); keeping the midpoint fixed during this construction would be a different, generally non-trace-preserving cycle.

The trace-coordinate volume has the exact Jacobian
$$
dH_{n-1}(x)\,da^+\,da^-
=\frac{\sqrt n}{2}\,
dr_1\,dr_2\,dy\,dx_3\cdots dx_n
\tag{10}
$$
up to the fixed common orientation convention. For example, solving the trace for $x_2$ gives $dH_{n-1}=\sqrt n\,dx_1dx_3\cdots dx_n$, and the determinant of $(x_1,a^+,a^-)$ with respect to $(r_1,r_2,y)$ is $1/2$.

After taking the three residues, $m=(T-S)/2$. Thus the current has coefficient $\sqrt n/2$ and the inherited rank-$(n-2)$ source evaluated at that midpoint. Equivalently, before eliminating the midpoint its real coarea representation is
$$
\sqrt n\,
\delta\!\left(S+2m-T\right)\,
dm\,dx_3\cdots dx_n.
\tag{11}
$$
Integrating $m$ gives (10)'s factor $\sqrt n/2$. If instead the midpoint remains external and $n>2$, the usual real affine section $S=T-2m$ and its factor $\sqrt{n/(n-2)}$ follow. At no point is a new independent lower-rank source constructed.

For $n=2$, (11) reduces to $\sqrt2\,\delta(2m-T)\,dm$. The traced four-slot square period is therefore
$$
\boxed{
\frac{\sqrt2}{2}(2\pi i)^3
P(0,T/2)\mathcal R_b(d)\,
H_2(T/2+d/2,T/2-d/2;0,T/2).
}
\tag{12}
$$
It is nonzero under the same generic conditions as (6). At $T=0$, the captured core roots are $d/2,-d/2$ and lie in the central real chart at zero regulator. The external roots are $\Lambda/2,-\Lambda/2$. Reanchoring at the latter gives the full alphabet
$$
\{1,t,u,tu\},
\tag{13}
$$
with the original common scale retained. At unequal positive regulators, the captured coordinates may be complex, but their sum is still exactly $T$ in (9); the current remains on the original complexified trace manifold.

This is a local residue-current statement. It does not identify the entire real trace integration chain with the displayed Leray torus. It proves what current must be retained when a homotopy has the corresponding local intersection number. Because (8)–(10) work directly on the trace manifold, no unproved interchange between external residue integration and a continued Fourier integral is needed.

If a different decomposition constrains the trace of all $n+2$ physical slots, rather than the core trace used above, the same normal coordinates give an equally closed tube. In that convention the exact constraint is $\sum_i x_i+a^++a^-=T_{\mathrm{tot}}$, so one instead sets
$$
m=\frac{T_{\mathrm{tot}}-S-y-r_1-r_2}{4}.
\tag{14}
$$
The induced full-trace volume is $\sqrt{n+2}/4$ times $dr_1dr_2dy\,dx_3\cdots dx_n$, up to the common orientation. Indeed, eliminate $a^-$ from the trace equation; the determinant of $(x_1,x_2,a^+)$ with respect to $(r_1,r_2,y)$ is $1/4$. The residue evaluates $m=(T_{\mathrm{tot}}-S)/4$. In particular, at $n=2$ the factor is $1/2$. This is a separate trace convention, not an alteration of (8)–(12); either construction preserves its specified real trace exactly.

## Outgoing merger and cancellation

The disk used in (5) excludes the four neighboring sites $y=\pm d,-\kappa_t,-\kappa_u$. The outgoing external merger tubes at $-\kappa_t,-\kappa_u$ are therefore absent from this local deformation. Their residues cannot change the period (5) without an additional homotopy crossing those sites or an explicit oppositely oriented square current. Merely retaining their analytic prefactors near the origin does not cancel (5).

Thus summing the complete bulk, single, and double core capture already settles the local cancellation question: the product divisor is not removable as a holomorphic integrated external source on this branch. The exact closed period detects the surviving square current. At color confluence one must enlarge the grouping to include the neighboring composite divisors, as in the three-factor coefficient; equation (5) deliberately isolates a generic distinct-color product wall and makes no uniform small-disk claim as $d\to0$.

A global physical external cycle can have zero local winding or can bring other histories to the same square current with compensating orientation. Neither possibility is ruled out by this local period. Such a cancellation requires an actual equality of the complete currents, including their endpoints, source evaluations, and intersection numbers. The formulas above supply the explicit square term that such an equality must account for; they do not prove a nonzero contribution to the final whole index or resolve its large-rank entropy.
