# Cycle-profile Ward budget and balanced-tail window

The mixed-current reduction can be charged globally to the original primitive letters. Its analytic budget is
$\exp[50\sum_m m^2\gamma_m+C_*b\log((b+2)/\varepsilon)]$, rather than a quadratic-in-$b$ logarithmic budget. The contour hierarchy remains in place; the improvement comes from counting each irreversible conversion once, estimating scalar exchanges near one, and using joint coefficient norms throughout. This gives an energy-weighted character estimate for every tail of size $b\leq d^\alpha$, $\alpha<1/4$. When the principal-hook square sum is bounded by the physical shape penalty, the estimate has the required exponential shape form. Bounded-aspect tails also satisfy the stronger bound with base one for every $\alpha<1/5$. These are new derivations awaiting independent review.

## Statement

For a tail $\tau\vdash b$, write

$$
h_i=\tau_i+\tau_i'-2i+1,\qquad
H_2(\tau)=\sum_{i=1}^{\operatorname{Durfee}(\tau)}h_i^2,
\qquad
\kappa_*(\tau)=\sum_i i h_i.
$$

Fix strict target radii $\rho,Q,U<1$ and $\alpha<1/4$. There is a prefactor $A_\alpha(\rho,Q,U)$, independent of $d,b,\tau$, such that

$$
\boxed{
\|X_{(d-b,\tau)}\|_{\rho,Q,U}
\leq A_\alpha(\rho,Q,U)\,
p(d)f^{(d-b,\tau)}e^{50H_2(\tau)}
\qquad(b\leq d^\alpha).
}
\tag{1}
$$

The first-row case $b=0$ uses its established scalar bound. In particular, on any fixed shape class satisfying $H_2(\tau)\leq K\kappa_*(\tau)$, (1) proves the physical character form with

$$
\boxed{B=e^{50K},\qquad \alpha<1/4.}
\tag{2}
$$

This base is independent of the closing tangential radii. The prefactor and the onset of the estimate may depend on them.

A stronger conclusion holds in a bounded-aspect class. Suppose $A\geq1$ is fixed and, with $r=\operatorname{Durfee}(\tau)$,

$$
\tau_1,\ell(\tau)\leq Ar.
\tag{3}
$$

Then, for every $\alpha<1/5$,

$$
\boxed{
\|X_{(d-b,\tau)}\|_{\rho,Q,U}
\leq A_{\alpha,A}(\rho,Q,U)\,
p(d)f^{(d-b,\tau)}
\qquad(b\leq d^\alpha).
}
\tag{4}
$$

For $\alpha<1/4$, the same aspect class satisfies (2) with $K=12A^2$, hence the explicit base $B=e^{600A^2}$. These statements cover an intermediate balanced-tail sector beyond the all-shape window in [ward-growing-tail-character.md](ward-growing-tail-character.md). They do not control arbitrary thin tails in that larger window.

## Profile and norm

Choose auxiliary strict parameter radii as in [ward-fixed-mark.md](ward-fixed-mark.md), with $Q_*,U_*\geq1/2$ and quadratic-irrational logarithmic ratio. Constants $C_*,c_*>0$ depend on that fixed choice. Let

$$
|h|=e^{-\varepsilon},\qquad 0<\varepsilon\leq1,\qquad
b=\sum_m m\gamma_m,\quad
k=\sum_m\gamma_m,\quad
S_2(\gamma)=\sum_m m^2\gamma_m.
$$

Use the fixed mixed-current algebra of [ward-fixed-multimode-degree.md](ward-fixed-multimode-degree.md). Give a primitive mode $m$ its box weight $m$ and each analytic one-cell current weight one.

All analytic symbols are measured in one joint absolute coefficient norm. Live current variables have nonnegative powers. Frozen Cartan contour variables may have Laurent powers, weighted by their assigned radii. Multiplication is submultiplicative in this norm. Substitution of a contracted pair by a new contour variable is norm nonincreasing when the new radius is no larger than the two old radii. The explicit primitive divided difference has the norm bound from [ward-mode-contraction.md](ward-mode-contraction.md); its degree-one factor cancels its inverse-radius loss.

The positive-current source lift extends to coefficients in this Banach algebra. To see this, apply the linear scalar lift to each frozen-variable coefficient and sum its absolute norm. The elementary-coordinate decomposition and Cauchy estimate used to construct the lift are unchanged. Thus its analytic reserve and its factor $B_m$ are charged at the creation of that source. Subsequent contractions and substitutions require no new conversion from a many-variable supremum to a coefficient norm.

## Primitive crossing

A Cartan current cannot be moved across a primitive mode by treating that primitive as one one-cell edge. The source identity supplies the required exact operation.

For a Cartan factor $P_z(\lambda)=P_\lambda(1/z)$, its one-cell ratio is

$$
\frac{P_z(\lambda+\square)}{P_z(\lambda)}
=\zeta(\chi_\square/z),
\qquad
\zeta(t)=
\frac{(1-t/q)(1-t/u)(1-qu\,t)}
{(1-t/(qu))(1-qt)(1-ut)}.
\tag{5}
$$

An overall scalar in $P_z$ does not affect conjugation. Hence the source construction applies to $\operatorname{Ad}(P_z^{\pm1})(p_m)$ with cell ratio $\zeta(\cdot/z)^{\pm1}$. The identity branch retains the primitive. A nonidentity branch replaces it by exactly $m$ analytic one-cell currents.

The lowering version follows from the modified Macdonald adjoint:

$$
p_m^*=\kappa_m\partial_{p_m},\qquad
E_f^*=M F_f,\qquad
\kappa_m=(-1)^{m-1}m(1-q^m)(1-u^m),\quad M=(1-q)(1-u).
$$

Taking the adjoint of the source identity for the inverse conjugation gives the lowering source, with scalar factor $M^m/\kappa_m$. On the fixed torus its modulus is at most $C_*4^m$. Reversal of the current order preserves the joint coefficient norm.

Every such replacement is irreversible: no operation in the mixed-current reduction creates a primitive. The same is true when a primitive is consumed by a primitive/one-cell contraction. An identity branch pays no source coefficient cost, even if the retained primitive is encountered at later stages.

For the original pair $p^\gamma\partial^\gamma$, all converted primitives therefore satisfy

$$
\sum_{\mathrm{converted}}m\leq2b,\qquad
\sum_{\mathrm{converted}}m^2\leq2S_2(\gamma).
$$

The universal estimate $B_m\leq C_*e^{25m^2}$ from [ward-source-growth.md](ward-source-growth.md), including the lowering normalization just described, gives

$$
\boxed{
\text{total source coefficient cost}
\leq\exp[50S_2(\gamma)+C_*b].
}
\tag{6}
$$

This includes conversions caused by thermal conjugation and by primitive–Cartan crossings.

## Global history count

Reserve $m$ ordered, labelled cell slots for each original primitive of mode $m$, and one for each original analytic current. There are at most $2b$ slots. A source conversion activates all its primitive's slots. A primitive/one-cell contraction activates $m-1$ of them, with the omitted slot recorded by the local contraction index. Keep the original primitive labels until their deletion; at most $4b$ primitive and cell labels are then available.

Fix a deterministic normal-ordering rule: cross the leftmost adjacent lowering/raising inversion, immediately resolve a newborn Cartan factor as $(1-P)/(1-qu)$, and move its $P$ factor to the outside. Use (5) when that movement crosses a primitive. All noncontracting moves are deterministic. A retained commutator branch contains at least one contraction, because its branch with no contraction cancels.

A history therefore records only the following finite data.

* At most $b$ ordered contraction pairs, each chosen from at most $(4b)^2$ labelled pairs.
* Thermal-stage separators and at most $b$ Cartan split choices.
* For each original primitive, its unique source-conversion opportunity or no conversion. There are at most $b$ thermal stages and $b$ newborn Cartan crossings at which that primitive can convert.
* The internal indices of a primitive contraction. A mode-$m$ contraction has at most $m^2$ such indices, and the sum of the modes of all consumed primitives is at most $2b$.

Every contraction lowers the balanced weight. Thus a branch has at most $b$ contractions and at most $b$ thermal stages. A terminal cutoff term may be left as a supported two-word insertion, with a factor of two; it does not require another normal-ordering recursion. Since $\log(m^2)\leq2m$, all internal primitive indices contribute only $e^{O(b)}$.

For example, for $b\geq1$, a coarse count is bounded by

$$
2b(b+1)2^{2b+1}(4b)^{2b}(2b+3)^{2b}e^{Cb}.
$$

Consequently

$$
\boxed{N_b\leq\exp[Cb\log(b+2)].}
\tag{7}
$$

The scalar masses $2^{m-1}$ of the primitive contractions, their adjoint factors, and the Cartan splitting denominators are also charged once per consumed primitive or contraction. Their product is $C_*^{O(b)}$. The count does not enumerate vertical Taylor coefficients, deterministic exchanges, or a fresh set of complete histories at every induction depth.

## Exchange and contour

The exchange function is close to one. Its logarithm is

$$
\log\zeta(t)
=-\sum_{n\geq1}
\frac{q^{-n}+u^{-n}+(qu)^n-(qu)^{-n}-q^n-u^n}{n}\,t^n.
$$

For $Q_*,U_*\geq1/2$ and a coefficient-norm radius $v\leq1/8$,

$$
\|\log\zeta\|_v\leq-6\log(1-4v)\leq48v,
\qquad
\boxed{\|\zeta^{\pm1}\|_v\leq e^{48v}.}
\tag{8}
$$

The identity $\zeta(t^{-1})=\zeta(t)^{-1}$ permits the small-ratio presentation for either exchange orientation.

Keep a nested contour system with successive ratio

$$
\sigma=\frac{c_*\varepsilon}{(b+1)^4}.
\tag{9}
$$

Use one level for each contraction and, if needed, one additional reserve level at each irreversible source conversion. There are at most $C b+1$ levels. A new Cartan variable replaces live current variables and is smaller than every older Cartan variable with which it interacts. Thus inherited exchange ratios retain this directed order; no equal-level cycle is introduced by contraction.

The source reserve $16m$ and the sum of at most $m-1$ residual contents enlarge a local ratio by at most $C(b+1)^2$. Hence every exchange is evaluated at a ratio of norm at most

$$
v_b\leq C(b+1)^2\sigma.
$$

There are at most $2b^2$ one-cell/Cartan crossings. Equation (8) gives the total bound

$$
\exp(Cb^2v_b)\leq e^{C\varepsilon},
\tag{10}
$$

after fixing $c_*$. In particular, a fixed constant is not raised to the number of crossings. Primitive crossings have already been charged in (6)–(7).

The smallest contour has inverse radius with logarithm

$$
\log(s_{\min}^{-1})
=O_*\!\left(b\log\frac{b+2}{\varepsilon}\right).
\tag{11}
$$

The high-Durfee corner estimate is $\Theta_\lambda\leq C_*e^{-c_*D(\lambda)}$. For a Cartan variable on radius $s$, its exact corner product yields

$$
\left\|\log\frac{P_\lambda(1/z)}{qu}\right\|
\leq C_*\frac{\Theta_\lambda}{s}
$$

when the corner contents are sufficiently smaller than $s$. Summing over geometrically distinct contour levels costs at most $C_*\Theta_\lambda/s_{\min}$. Thus replacing all final Cartan currents by their scalar limits loses only (11). Positive simultaneous scaling degree still annihilates that scalar replacement, exactly as in the fixed mixed-current proof.

It suffices to impose

$$
2b+1\leq L\leq\varepsilon^{-1},\qquad
L\geq C_*(b+1)\log\frac{b+2}{\varepsilon}.
\tag{12}
$$

All intermediate partitions then have their corners inside the requisite contours, including the cutoff strip. The existing hierarchy of radii has a concrete purpose: a thermal denominator $1-h\zeta(x/z)$ can have a pole at a ratio of order $\varepsilon$. No flattening of those contours is used here.

## Thermal sum and scalar recurrence

At a thermal stage of positive weight $w$, choose the reserves in (9) so that the adjusted cell ratio differs from one by at most $c_*\varepsilon/(b+1)$. If $s$ primitives convert at that stage, the sum has a majorant of the form

$$
C_*^{s+1}\prod_{\mathrm{converted}}B_m
\sum_{n\geq1}(1+n\varepsilon)^s e^{-wn\varepsilon/2}.
$$

It is at most $\varepsilon^{-1}C_*^{s+1}s!$ times its source product. The converted primitive sets at different stages are disjoint. There are at most $b$ stages and at most $2k$ source conversions, so

$$
\prod_{\mathrm{stages}}s!\leq(2k)!.
$$

The thermal sums therefore add only $O_*(b\log((b+2)/\varepsilon))$ to the logarithmic budget. One-cell analytic thermal factors enter the remaining exponential margin directly. Equations (6)–(11), with the joint-norm operations stated above, prove this same budget for the complete active mixed reduction.

The final scalar oscillator recurrence has an additional exact simplification. Write

$$
D_\gamma=\mathcal M_\gamma-B_\gamma\mathcal T,\qquad
B_\gamma(h)=\gamma!\prod_m\left(\frac{h^m}{1-h^m}\right)^{\gamma_m},
$$

and let $E_\gamma$ denote its direct active error. The recurrence is

$$
D_\gamma
=\frac{h^b}{1-h^b}
\sum_{0<\eta\leq\gamma}
\binom{\gamma}{\eta}^2\eta!\,D_{\gamma-\eta}
+E_\gamma.
\tag{13}
$$

At $H=|h|$, division by $B_\gamma(H)>0$ makes the positive majorant coefficients in (13) sum to one, because $B_\gamma$ satisfies its scalar recurrence exactly. Every descending path has at most $k$ steps. Hence

$$
|D_\gamma(h)|
\leq k\max_{0<\delta\leq\gamma}
\frac{B_\gamma(H)}{B_\delta(H)}
\max_{0<\delta\leq\gamma}|E_\delta(h)|.
$$

If $\varepsilon b\leq1$, then, with $c_m(H)=H^m/(1-H^m)$,

$$
\frac{B_\gamma(H)}{B_\delta(H)}
=\frac{\gamma!}{\delta!}\prod_m c_m(H)^{\gamma_m-\delta_m}
\leq\gamma!\,\varepsilon^{-k}\prod_m m^{-\gamma_m}.
\tag{14}
$$

Here $\max(1,c_m(H))\leq(m\varepsilon)^{-1}$ for $m\varepsilon\leq1$. Thus the recurrence adds $O(k\log((k+2)/\varepsilon))$, rather than a quadratic number of factorial or thermal costs.

## Complete error estimate

Combine the preceding budget with the unchanged small-Durfee closed-word estimate from [ward-variable-tail.md](ward-variable-tail.md). For $b\geq1$, $\varepsilon b\leq1$, and the cutoff condition (12), one obtains

$$
\boxed{
\begin{aligned}
|D_\gamma(h)|
\leq{}&
\exp\left[
50S_2(\gamma)+C_*b\log\frac{b+2}{\varepsilon}
\right]\\
&\times\left\{
\mathcal Z(e^{-\varepsilon})e^{-c_*L}
+
\exp\left[
C_*b(L+b+1)
\log\frac{(b+1)(L+b+2)}{\varepsilon}
\right]
\right\}.
\end{aligned}
}
\tag{15}
$$

The low-Durfee estimate sums complete closed paths of a fixed mixed word, after the scalar decorations have been bounded by the displayed budget. Primitive conversion does not increase its total box weight. Every cutoff boundary lies in a strip enlarged by at most $O(b)$, which is absorbed in (15).

All bounds are uniform in the phases of $h$ and of the chosen auxiliary parameter torus. The cutoff pieces separately need not be holomorphic in the parameter polydisc. As before, parameter Cauchy extraction is applied only to their recombined full trace.

## Character extraction

The nonzero stable coefficient (1) of [ward-thin-profile-obstruction.md](ward-thin-profile-obstruction.md) has its cycle partition weakly majorized by the principal hooks of $\tau$. In particular,

$$
\chi^{\tau/(1^j)}(\nu_\gamma)\ne0
\quad\Longrightarrow\quad
S_2(\gamma)\leq H_2(\tau).
\tag{16}
$$

Also $\sum_\gamma|c_{\tau,\gamma}|\leq f^\tau e^{2\sqrt b}$. Apply (15) before summing these coefficients, then use (16). Take

$$
\varepsilon=\sqrt{\frac{\pi^2}{6d}},\qquad
L=\left\lceil K_*(b+1)\log(d+2)\right\rceil
\tag{17}
$$

with $K_*$ sufficiently large. For $b\leq d^\alpha$, $\alpha<1/4$, condition (12) holds for all sufficiently large $d$. The high-sector cost other than $50H_2$ is absorbed by $e^{-c_*L}$, including the factor $O(d)$ from partition coefficient extraction. The logarithmic low-sector cost is

$$
50H_2(\tau)+O_*(b^2\log^2(d+2))
=O_*(d^{2\alpha}\log^2(d+2))
=o(\sqrt d),
$$

using $H_2(\tau)\leq b^2$. Its extracted ratio to $p(d)$ consequently tends to zero exponentially in $\sqrt d$.

The scalar trace may be replaced by $R_\infty\mathcal Z$ using the uniform convolution estimate in [ward-variable-tail.md](ward-variable-tail.md). The aggregate replacement error is at most

$$
C_*f^\tau(C_*\sqrt d)^b p(d)e^{-c_*d^{1/4}},
$$

which is $o(f^\tau p(d))$ for $\alpha<1/4$. Thus, for sufficiently large $d$,

$$
\left\|X_{(d-b,\tau)}
-R_\infty\operatorname{Tr}_{\Lambda_d}\mathsf K_{(d-b,\tau)}
\right\|
\leq C_*f^\tau p(d)e^{50H_2(\tau)}.
\tag{18}
$$

The exact scalar character trace has modulus at most $p(d)f^{(d-b,\tau)}$. The hook dimension estimate gives $f^{(d-b,\tau)}\geq f^\tau/2$ throughout this range for large $d$. Increasing the prefactor to cover the finitely many remaining degrees proves (1).

For bounded aspect (3), the principal hooks obey

$$
H_2(\tau)\leq4A^2r^3\leq4A^2b^{3/2},
\qquad
\kappa_*(\tau)\geq\sum_{i=1}^r i[2(r-i)+1]
=\frac{r(r+1)(2r+1)}6\geq\frac{r^3}3.
\tag{19}
$$

Hence $H_2(\tau)\leq12A^2\kappa_*(\tau)$, proving the stated base for $\alpha<1/4$.

For the stronger base-one result, take instead $L=\lceil d^{3/10}\rceil$. If $b\leq d^\alpha$ with $\alpha<1/5$, then

$$
50H_2(\tau)+C_*b\log d=o(d^{3/10}),\qquad
bL\log d=o(\sqrt d).
$$

Equation (15) now gives a decaying active character error even before a shape penalty is allowed. The scalar replacement error also decays, because $\alpha<1/4$. More precisely,

$$
\left\|X_{(d-b,\tau)}
-R_\infty\operatorname{Tr}_{\Lambda_d}\mathsf K_{(d-b,\tau)}
\right\|
\leq f^\tau p(d)e^{-c_*d^{1/4}}
$$

for sufficiently large $d$, with the onset depending on $A,\alpha$ and the radii. The same dimension comparison proves (4).

## Remaining range

The profile estimate removes the artificial quadratic logarithmic cost from repeated counting and exchange bounds. It leaves the actual quadratic source profile and the small-Durfee word estimate. In the energy-weighted argument the latter costs $O_*(b^2\log^2 d)$ after the cutoff is chosen, which explains the present fourth-root range. Thin hooks still have $H_2=b^2$ and $\kappa_*=b$; (1) does not supply a fixed physical base for them. The grouped thin-tail traces and the large-shape sector remain separate routes. No full all-tail character bound or entropy conclusion follows from this note.
