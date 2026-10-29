# Arithmetic phase regulator

Date: 2026-10-28. Thirteenth analytic batch. Status: new exact arithmetic interface and an elliptic flavour-parameter pole anchor, awaiting independent review. The exploration entry and specified input were read in full. This note supplies the regulator arithmetic to the determinant and physical-amplitude leads; it does not claim their full analytic or coefficient conclusion.

The proposed horizontal shift by $1/Q^2$ does remove the distinguished modular wall. A shift by $1/Q$ already achieves that result while retaining torsion level $144Q$. The latter is the preferred family once the separate numerator and basic-amplitude interface is supplied.

## Preferred phase shift

Keep the physical nome and every radius fixed:

\[
L=\log4,\qquad \delta=\frac{2L}{2Q-1},\qquad
\tau=-\frac5{24}+\frac{iQ\delta}{2\pi},\qquad
\alpha_0=-\frac{17}{36}+\frac{i\delta}{4\pi},
\]

where $Q>53$ is prime and $Q\nmid N$. Put

\[
\boxed{\alpha_1=\alpha_0+\frac1Q
=\frac{-68Q+159}{144Q}+\frac{\tau}{2Q}.}
\tag{1}
\]

The numerator $-68Q+159$ is odd, nonzero modulo three, and nonzero modulo $Q$ when $Q>53$. Hence the point $\alpha_1\in E_\tau$ has exact order

\[
T_1=144Q.
\tag{2}
\]

For every standard subgroup $H$ of order $N$, its quotient image has order $d_1$ satisfying

\[
d_1\mid144Q,\qquad Q\mid d_1,\qquad T_1/d_1\le144.
\tag{3}
\]

Indeed the kernel of the cyclic torsion subgroup under $E_\tau\to E_\tau/H$ has order dividing both $N$ and $144Q$. Its $Q$-primary part is trivial. This proves the same torsion-sector count and pole-clearance input as for the original regulator.

Write $\gamma=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\in\mathrm{SL}_2(\mathbb Z)$, $w=c\tau+d$, and $\tau'=\gamma\tau$. The identities $1/w=a-c\tau'$ and $\tau/w=d\tau'-b$ give

\[
\frac{\alpha_1}{w}=A_1+\beta_1\tau',
\]

\[
\boxed{
A_1=-\frac{17a}{36}+\frac{53a-24b}{48Q},\qquad
\beta_1=\frac{17c}{36}+\frac{24d-53c}{48Q}.}
\tag{4}
\]

Define

\[
K_0=24d-5c,\qquad K_1=24d-53c,\qquad J_1=53a-24b.
\]

Then

\[
K_1=K_0-48c,\qquad aK_1+cJ_1=24.
\tag{5}
\]

Let $g\mid N$ be the transformed layer count. An exact integer or half-integer strip wall means $2g\beta_1\in\mathbb Z$. Clearing the denominator in (4), using $Q\nmid g$, proves

\[
2g\beta_1\in\mathbb Z\quad\Longrightarrow\quad Q\mid K_1.
\tag{6}
\]

If $K_0=0$, primitivity gives $(c,d)=\pm(24,5)$. At those two directions $K_1=\mp1152$, which is not divisible by $Q>53$. Thus

\[
\boxed{\text{Every exact wall of the shifted family has }K_0\ne0.}
\tag{7}
\]

The nonzero-direction endpoint phase lemma depends on $\tau,c,d$ and $K_0$, not on the old flavour coefficient. It therefore applies to every shifted exact wall after its unchanged hypothesis $Y\ge1$ is imposed.

At an exact wall, (5) and (6) also show $Q\nmid cJ_1$. The horizontal fraction $A_1$ has a nontrivial $Q$-primary denominator. In the integer-wall chamber the unit factor is $D=e^{2\pi iA_1}$; in the half-wall chamber it is $E=e^{-4\pi iA_1}$. Since $Q\nmid Mg=N$, its full horizontal alias $U$ retains a nontrivial $Q$-part and cannot be $1$ or $-1$. The exact soft equations obey

\[
A=1\ \Longrightarrow\ Q\mid b_1,
\qquad
A=U\ \Longrightarrow\ Q\mid(M-b_1).
\tag{8}
\]

Consequently there are at most $C(N/Q+g)$ exact wall soft characters. All relevant root-of-unity differences have the sufficient lower bound $c/(Qg)$. Every nonzero strip margin has the lower bound $1/(144Q)$. Thus the preferred shift preserves the original arithmetic scale, the sufficient offwall cutoff $576Q\log(N+e)$, and the $144Q$ compact-symbol zero count. The complete wall and offwall determinant arguments are assembled separately by the determinant lead.

## Proposed smaller shift

For the requested candidate, put

\[
\boxed{\alpha_2=\alpha_0+\frac1{Q^2}
=\frac{-68Q^2+15Q+144}{144Q^2}+\frac{\tau}{2Q}.}
\tag{9}
\]

Its exact original torsion order is $T_2=144Q^2$: the first numerator is odd, nonzero modulo three, and congruent to $144$ modulo $Q$. Its quotient image has order divisible by $Q^2$, so again there are at most $T_2/d_2\le144$ translated sectors. Its modular coefficients are exactly

\[
\boxed{
A_2=-\frac{17a}{36}+\frac{5a-24b}{48Q}+\frac a{Q^2},\qquad
\beta_2=\frac{17c}{36}+\frac{24d-5c}{48Q}-\frac c{Q^2}.}
\tag{10}
\]

Clearing $2g\beta_2\in\mathbb Z$ first modulo $Q$ and then modulo $Q^2$ gives

\[
c=Qk,\qquad d\equiv2k\pmod Q.
\tag{11}
\]

Primitivity then gives $Q\nmid k$, so $v_Q(c)=1$ and

\[
K_0\equiv48k\not\equiv0\pmod Q.
\tag{12}
\]

This eliminates the distinguished direction more strongly than merely showing $K_0\ne0$. Writing $d=2k+Q\ell$, one obtains

\[
\beta_2=\frac{(68Q-15)k+72\ell}{144}.
\]

Since $68Q-15$ is coprime to $72$, the exact condition is

\[
\boxed{\eta=0\quad\Longleftrightarrow\quad
c=Qk,\ d=2k+Q\ell,\ 72\mid gk,}
\tag{13}
\]

subject to primitivity, equivalently $Q\nmid k$ and $\gcd(k,\ell)=1$. If $gk=72t$, the wall is integer when $t+g\ell$ is even and half-integer when it is odd.

Modulo $Q$, the numerator of $A_2$ is $144a$. Because $ad-bc=1$ and $Q\mid c$, one has $Q\nmid a$. Thus the horizontal unit factor has exact $Q^2$-primary order. Equations (8) strengthen to divisibility by $Q^2$, and the exact soft count is at most $C(N/Q^2+g)$. Root differences have the sufficient lower bound $c/(Q^2g)$. Nonzero strip margins are at least $1/(144Q^2)$, giving sufficient cutoff $576Q^2\log(N+e)$.

The $Q^2$ candidate therefore works arithmetically. It has no advantage over (1) for this particular wall-removal objective, because it enlarges the compact-symbol zero count and the transition cutoff.

The same calculation applies to $\alpha_0+j/Q^2$ whenever $Q\nmid j$: replace $d=2k+Q\ell$ by $d=2jk+Q\ell$. The reduced value of $\beta_2$ and the divisibility $72\mid gk$ remain unchanged, while $K_0\equiv48jk\ne0\pmod Q$.

## Pole clearance

Let $L_H=\omega(\mathbb Z+\sigma\mathbb Z)$ be a reduced quotient lattice of height $Y=\operatorname{Im}\sigma$. The original base torus remains in a fixed compact set, so $|\omega|\asymp(NY)^{-1/2}$ and the shortest nonzero quotient vector has length $|\omega|$.

For either $i=1,2$, neither $\alpha_i$ nor $2\alpha_i$ is in $L_H$. Multiplication by $T_i$ takes each into $L_H$. Therefore

\[
\boxed{\operatorname{dist}(\alpha_i,L_H),\quad
\operatorname{dist}(2\alpha_i,L_H)
\ge\frac{c}{T_i\sqrt{NY}}.}
\tag{14}
\]

For fixed compact quotient shape this becomes $c_K/(T_i\sqrt N)$. It bounds every shifted theta argument at an actual standard configuration, with the vector difference controlled separately by the quotient systole. It supplies the local analytic neighbourhood needed to preserve previously bounded hard eigenvalues under an additional sufficiently small flavour perturbation.

## Elliptic flavour anchor

There is a useful uniform anchor for the remaining soft functions. Fix $\tau,H$ and an actual nontrivial character $\chi$, and regard the complete eigenvalue as a function of the additive flavour $\alpha$:

\[
F_\chi(\alpha)=\frac1{2\pi i}\sum_{h\in H}
(1-\chi(h)^{-1})
\left[E_1(h+2\alpha)+2E_1(h-\alpha)
-E_1(h-2\alpha)-2E_1(h+\alpha)\right].
\tag{15}
\]

The theta quasi-period constants cancel under $\alpha\mapsto\alpha+1$ and $\alpha\mapsto\alpha+\tau$. Hence (15) is an elliptic function on the original, fixed compact base torus. Every possible pole belongs to $[2]^{-1}H$, which has $4N$ points. All poles are simple, so its pole degree and zero degree are at most $4N$.

At $\alpha=h_0\in H$, put $z=\chi(h_0)$. Combining all four shifted terms before taking the residue gives

\[
\begin{aligned}
\operatorname{Res}_{\alpha=h_0}F_\chi\,d\alpha
&=\frac1{2\pi i}\left[
\frac{(1-z^2)+(1-z^{-2})}{2}
-2(1-z)-2(1-z^{-1})\right]\\
&=\boxed{-\frac{(z-1)^4}{4\pi i z^2}.}
\end{aligned}
\tag{16}
\]

Because $\chi$ is nontrivial, its image contains a root of unity with $|z-1|\ge\sqrt3$. Thus each function has a genuine pole whose residue has modulus at least $9/(4\pi)$, independently of $N,H,\chi,Q$. This is an anchor for the actual complete eigenvalue, including its winding constants and aliases.

Distinct possible poles belong to the order-$4N$ subgroup $[2]^{-1}H$ and are separated on the base torus by $c/N$. Standard theta-product divisor factorization on that fixed compact torus can therefore normalize each $F_\chi$ with logarithmic cost $O(N\log(N+e))$. In particular, if a point is at least $r$ from every zero, the resulting direct bound has the form

\[
\log|F_\chi(\alpha)|\ge
-CN\left[\log(N+e)+\log^+\frac1r\right].
\tag{17}
\]

For completeness, the normalization in (17) follows by evaluating the theta divisor product at the anchored pole. Every other pole difference has size at least $c/N$; every zero difference is bounded above on the compact torus. This bounds the multiplicative constant below by $\exp[-CN\log(N+e)]$. At the evaluation point, each zero theta factor is bounded below by $cr$, while each pole theta factor is bounded above by a fixed constant. The Abel exponential contributes only $\exp[O(N)]$ after choosing divisor representatives in one bounded fundamental parallelogram. No lower bound on a preselected small value is used.

Equation (17) is efficient for a polylogarithmic collection of retained soft functions. Applying it blindly to all $N-1$ modes would lose the desired quadratic scale; the separate hard-spectrum bound remains necessary.

## Rational selection interface

Suppose a separate hard-spectrum argument permits a real interval $[-\rho,\rho]$ of additional horizontal flavour perturbations, and suppose the retained soft family has altogether at most $D$ zeros on the base torus, counted with multiplicity. Choose a rational $\rho$ below the permitted radius and below $\operatorname{sys}(L_0)/8$. Take $P\ge8D$ equally spaced rational candidates in that interval, and exclude distance $r=\rho/(8D)$ from every soft zero. A zero excludes at most $2r/(2\rho/P)+1$ candidates. Summing gives at most $P/8+D\le P/4$ excluded points. Thus some rational candidate has simultaneous distance at least $r$ from every retained soft zero. If $D=0$, every candidate is available.

This is a deterministic finite-selection statement, conditional on the quantitative permitted radius and the identified soft family. It does not supply the separate deep-determinant stability argument. A selected rational shift keeps the physical nome and all radii unchanged and keeps $\alpha$ on a rational torsion section. It generally increases the exact torsion order substantially.

That increase is unavoidable on an exponentially small interval if one insists on a nonzero perturbation: two distinct torsion points of orders at most $T$ and $T'$ have separation at least $\operatorname{sys}(L_0)/(TT')$. A polylogarithmic torsion bound cannot by itself provide arbitrarily small distinct rational choices. The quantity to preserve under the tiny perturbation is the previously established small number of unresolved modes, by analytic continuity of the hard modes, rather than the original exact torsion order.

The additional phase has no effect on radii or the exact equality $xuv=p^2$ when $x=e^{4\pi i\alpha}$ and $u=v=p/e^{2\pi i\alpha}$. Uniform numerator, basic amplitude, deep determinant, and original coefficient statements remain the responsibility of their separate analytic interfaces.
