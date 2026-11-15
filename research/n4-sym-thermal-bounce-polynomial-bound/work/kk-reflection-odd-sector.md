# Reflection-odd response and bounce order

## Result

The exact central reflection removes the reflection-real comparison, but it is not a one-bounce projector. Already the known leading core connection leaves every repeated power of the future-bounce transport factor in the reflection-odd response. A uniform small bound on that factor does, however, give an explicit quantitative separation of its first power from the remainder, including the formal first-order effective insertion.

This distinction concerns the already specified classical connection channel. It supplies no estimate of the full open Wronskian numerator and does not identify a laterally resummed perturbative factor with the exact central comparison.

## Exact reflection and the resonant channel

In the central real boundary convention, [kk-central-ray-connection.md](kk-central-ray-connection.md) gives

\[
G_R[h]=\frac{i\pi^2}{2}m_c+C_{\rm loc},\qquad
G_R[h^\sharp]=\frac{i\pi^2}{2}\overline{m_c}+C_{\rm loc},
\qquad C_{\rm loc}=\frac{\pi^3}{16}(W^2+K^2).
\]

Hence the reflection-odd half-difference is exactly

\[
\mathcal G_{\rm odd}=\operatorname{Re}G_R[h]-C_{\rm loc}.
\tag{1}
\]

The exact central comparison has real $m_c=b/a$ and cancels from (1). This is an antilinear reality projection, not a grading by semiclassical path number.

The resonant transport channel of [kk-boundary-resonance.md](kk-boundary-resonance.md) is

\[
G_R=A_0+C\,q(Z),\qquad
q(Z)=\frac{Z}{1+Z},\qquad
C=\frac{i\pi^3}{4}(\omega^2-k^2).
\tag{2}
\]

At the canonical wall $\omega=e^{i\pi/4}W$, $k=e^{-i\pi/4}K$, its prefactor is real:

\[
C=-\frac{\pi^3}{4}(W^2+K^2).
\tag{3}
\]

Thus this particular channel contributes $C\operatorname{Re}q(Z)$ to (1). The additional term $\operatorname{Re}A_0-C_{\rm loc}$ must still be tracked. Reality of its formal local expansion does not prove that a chosen lateral Borel sum has exactly that reality property. Identifying $A_0$ with the exact central comparison would require an additional connection argument.

## All repeated powers survive

In the leading correlated core problem, in horizon units $\beta=\pi$,

\[
Z=X\mathfrak R_0(\kappa),\qquad
X=e^{i\omega t_b}=e^{-\pi W/\sqrt2},\qquad
\kappa=e^{-i\pi/3}u,
\quad u\geq0.
\tag{4}
\]

The canonical-ray multiplier is real, by its determinant representation or the direct reflection identity. Therefore $Z$ and every power of $Z$ are real. For $|Z|<1$,

\[
C\operatorname{Re}q(Z)
=C\sum_{n\geq1}(-1)^{n-1}Z^n.
\tag{5}
\]

Every term on the right survives the reflection-odd projection. The zero-momentum example is particularly explicit: $\mathfrak R_0(0)=-2$ gives

\[
Cq(-2X)=-2CX-4CX^2-8CX^3-\cdots.
\tag{6}
\]

The second and higher powers are present even though the local reflection-real comparison has canceled exactly.

At finite momentum ratio, the two paired future-bounce action representatives have conjugate gap exponentials at the wall. A representation involving both would also generate their mixed products when inserted into $q(Z)$. Taking a real part retains, for example, a real product of the conjugate pair. This observation is algebraic; it does not assert that the uncomputed full ordered transport is already given by the sum of those two representatives.

An exact formal one-bounce operation is instead extraction of the coefficient of an independent counting parameter $t$ in $q(tZ)$. Reflection supplies no such counting parameter. This is a definition of transseries order, not a new physical deformation of the theory.

## Quantitative isolation inside the rational channel

For any complex $Z$ with $|Z|\leq r<1$,

\[
q(Z)-Z=-\frac{Z^2}{1+Z}.
\]

Consequently the channel's one-bounce error obeys

\[
\boxed{
\left|C\operatorname{Re}q(Z)-C\operatorname{Re}Z\right|
\leq |C|\frac{|Z|^2}{1-|Z|}.
}
\tag{7}
\]

Let $Z=Z_0+\epsilon Z_1+O(\epsilon^2)$ be any analytic or formal parameter variation, holding the state-independent resonant prefactor fixed. Then

\[
\left.\partial_\epsilon q(Z)\right|_0
=\frac{Z_1}{(1+Z_0)^2},
\]

and the difference from its first-bounce variation is

\[
\frac{Z_1}{(1+Z_0)^2}-Z_1
=-\frac{Z_1Z_0(2+Z_0)}{(1+Z_0)^2}.
\]

Thus

\[
\boxed{
\left|C\operatorname{Re}\frac{Z_1}{(1+Z_0)^2}
-C\operatorname{Re}Z_1\right|
\leq |C||Z_1||Z_0|
\frac{2+|Z_0|}{(1-|Z_0|)^2}.
}
\tag{8}
\]

No positivity, guessed cutoff, or algebraic-error-to-exponential inference enters (7)–(8). They require an actual small bound on $Z_0$ and an actual estimate of $Z_1$ in the same connection convention.

## Uniform core consequence

Set $R(u)=\mathfrak R_0(e^{-i\pi/3}u)$ and let $F(u)$ be its formal $\Gamma$ derivative on that ray. The proved core decay theorem gives bounded $R$, and every fixed polynomial moment of $|R|$, $|F|$, $|R|^2$ and $|RF|$ is finite. Let $B_0=\sup_{u\geq0}|R(u)|<\infty$.

For $W$ large enough that $XB_0\leq1/2$, equations (7)–(8) imply

\[
\int_0^\infty u^2
\left|q(XR)-XR\right|du
\leq2X^2\int_0^\infty u^2|R|^2du,
\tag{9}
\]

\[
\boxed{
\int_0^\infty u^2
\left|\frac{XF}{(1+XR)^2}-XF\right|du
\leq10X^2\int_0^\infty u^2|RF|du.
}
\tag{10}
\]

The same statements hold with an additional fixed polynomial weight in $u$. In particular they accommodate the exact resonant factor $W^2+K^2=W^2+u^2W^{2/3}$. A derivative with respect to the effective coefficient $\gamma$, instead of $\Gamma$, adds the known factor $\omega^4$ and changes no exponential order.

Thus repeated powers within this rational core channel are uniformly smaller than its first power by an additional $X=e^{-\pi W/\sqrt2}$, including after the canonical momentum integration. This closes the repetition issue for the known core expression. It does not extend the core approximation to the full radial tail or to $k/\omega=O(1)$.

## Remaining open-response input

For the full reflection-odd Wronskian expression, two separate inputs remain: an exponentially controlled representation of the actual transport factor and its variation, and a compatible identification or bound for $\operatorname{Re}A_0-C_{\rm loc}$. The exact central comparison cancels automatically, but the equality of that comparison to a particular perturbative resummation has not been proved.

A bound on the entire odd response may also contain several exponentially small global sectors. The projection itself supplies neither their ordering nor a lower bound preventing cancellation. The concrete benefit of (7)–(10) is narrower: once the desired $Z_0,Z_1$ bounds and representation are established, nonlinear repetition in the resonant denominator cannot obstruct extracting the leading one-bounce coefficient.
