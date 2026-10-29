# Perturbed deep-cusp wall

Date: 2026-10-28. Thirteenth analytic batch. Status: a uniform complete determinant theorem for both exact-wall types at two proposed perturbed parameter pairs, awaiting independent review. The primary shift is $Q^{-1}$; the finer $Q^{-2}$ shift is retained as a stronger wall-bound fallback. The exploration entry and [twelfth continuation](../output/twelfth-continuation.md) were reread in full. The twelfth batch's exact integer-wall and half-wall formulas and its polynomial phase-separation theorem are inputs; their unchanged proofs are not rerun. No parameter scan is used.

Replacing $\alpha$ by $\alpha+Q^{-1}$ at fixed $\tau$ removes the distinguished exact-wall direction while retaining the deep-height threshold $576Q\log(N+e)$. It gives the uniform wall anchor $O(N^2/Q+N\log N)$, with every actual character retained. The same removal occurs for the finer shift $Q^{-2}$; its full $Q^2$ torsion component and stronger wall geometry improve the radial loss to $O(N^2/(Q^4g^2)+N/(Q^2g))$, at the higher threshold $576Q^2\log(N+e)$.

The determinant results concern the two precisely specified parameter pairs. Transfer to the original supporting-point residue comparison uses [the regulator theorem's](../work/soft-regulator-pressure.md) physical realization and full numerator estimates; that check is not reproved here. The [parent cusp theorem](../work/perturbed-cusp-pressure.md) combines the inputs. No original-index or coefficient-window conclusion is inferred.

## Primary shift and wall anchor

Let $L=\log4$, $\log^2N\le Q\le2\log^2N$, $Q>53$ prime, $Q\nmid N$, and retain

\[
\delta=\frac{2L}{2Q-1},\qquad
\tau=-\frac5{24}+iy,\quad y=\frac{Q\delta}{2\pi},\qquad
\alpha_0=-\frac{17}{36}+\frac{i\delta}{4\pi}.
\]

The primary parameter is

\[
\boxed{\alpha^{(1)}=\alpha_0+\frac1Q.}
\tag{M1}
\]

For $\gamma=\left(\begin{smallmatrix}a&b_0\\c&d\end{smallmatrix}\right)$, write $w=c\tau+d$, $R=|w|^2$, and transform the subgroup to $(M,g,r')$, where $Mg=N$. As usual,

\[
Y=\frac{Ny}{g^2R}=\frac{MP'}{2\pi g},\qquad
P'=\frac{2\pi y}{R},\qquad
\Lambda'_{\chi'}=w\Lambda_\chi.
\]

The new flavor decomposition is exactly

\[
\frac{\alpha^{(1)}}{w}=A'_1+\beta_1\tau',
\qquad
A'_1=-\frac{17a}{36}+\frac{J_1}{48Q},\qquad
\beta_1=\frac{17c}{36}+\frac{K_1}{48Q},
\]
\[
\boxed{J_1=53a-24b_0,\qquad K_1=24d-53c,
\qquad aK_1+cJ_1=24.}
\tag{M2}
\]

An exact wall $2g\beta_1\in\mathbb Z$ forces $Q\mid K_1$. Primitivity and $Q>5$ imply $Q\nmid c$, and the identity in (M2) gives $Q\nmid J_1$. The original nome-direction parameter satisfies

\[
\boxed{K_0=24d-5c=K_1+48c\not\equiv0\pmod Q.}
\tag{M3}
\]

Thus every exact wall has $K_0\ne0$, precisely the hypothesis of the unchanged polynomial phase theorem. The old distinguished direction cannot remain an exact wall; no prime-exclusion rule is needed to remove it.

At an integer wall the unit factor is $D=e^{2\pi iA'_1}$, and at a half-integer wall it is $E=e^{-4\pi iA'_1}$. Since $144Q A'_1\equiv3J_1\not\equiv0\pmod Q$, each unit factor retains a full $Q$ component. After multiplication by character phases, all roots have order dividing $144Qg$, and $U\ne1$ (also $U\ne-1$ on the integer wall). The two soft equations therefore force $Q\mid b_1$ or $Q\mid(M-b_1)$, giving at most $C(N/Q+g)$ soft characters, including every vertical one.

These verify every changed parameter input of the twelfth integer-wall and half-wall formulas. Their exact first surviving aliases have total radial cost

\[
C\left(\frac NQ+g\right)\frac{MP'}g
\le C\left(\frac{N^2}{Qg^2}+\frac Ng\right),
\tag{M4}
\]

because $P'\le C$. Every remaining soft factor costs $O(\log(NQ))$. The complete hard endpoint in either wall depends on the same phase $z=(p')^{b_1/g}\zeta_\nu$ as before. The nome $\tau$ is unchanged, and (M3) permits the twelfth Waldschmidt phase bound at every such endpoint. Hard interior, vertical, and endpoint characters consequently cost $O(N\log(NQ))$ in total. All opposite-end errors are absorbed under $Y\ge576Q\log(N+e)$.

Thus the primary complete wall theorem is

\[
\boxed{
\begin{gathered}
Y\ge576Q\log(N+e),\qquad2g\beta_1\in\mathbb Z\\[2pt]
\Longrightarrow\quad
\log|\mathscr D_H(\tau,\alpha^{(1)})|
\ge\frac{N-1}{2}\log\left(\frac{NY}{y}\right)
-C\left(\frac{N^2}{Qg^2}+N\log(NQ+e)\right).
\end{gathered}}
\tag{M5}
\]

Here $\mathscr D_H=\prod_{\chi\ne1}\Lambda_\chi$ is the actual complete product. The exact modular factor is included through $M/\sqrt R=\sqrt{NY/y}$. This is uniform over all growing cusp data and transformed shears satisfying the stated height and wall conditions, for every admissible prime. In particular one may use the primary wall anchor

\[
\boxed{\mathcal A_N^{(1)}=C\left(\frac{N^2}{Q}+N\log N\right)=o(N^2).}
\tag{M6}
\]

Equations (M2)–(M4) are the new parameter-interface proof; the already completed wall algebra is not replaced by a qualitative nonvanishing argument.

## Finer shift and complete determinant

Let $L=\log4$, choose a prime

\[
\log^2N\le Q\le2\log^2N,\qquad Q>5,\qquad Q\nmid N,
\]

and retain

\[
\delta=\frac{2L}{2Q-1},\qquad
\tau=-\frac5{24}+iy,\qquad y=\frac{Q\delta}{2\pi}.
\]

The finer candidate flavor parameter is

\[
\boxed{
\widetilde\alpha=\alpha^{(2)}=-\frac{17}{36}+\frac{i\delta}{4\pi}+\frac1{Q^2}.}
\tag{1}
\]

Use the full balanced theta kernel evaluated at $(\tau,\widetilde\alpha)$, and let

\[
\mathscr D_H=\prod_{\chi\ne1}\Lambda_\chi,
\qquad
\mathcal B_H=(-1)^{N-1}\frac{\mathcal Z_H}{\mathscr D_H},
\qquad H_N=(-1)^{N-1}N\mathscr D_H.
\tag{2}
\]

These are the actual raw character eigenvalues and the inherited complete grouped-residue normalization. All center, Weyl, and original $SU(N)$ factors remain in their original places.

For a quotient-cusp representative, write

\[
\gamma=\begin{pmatrix}a&b_0\\c&d\end{pmatrix}\in\mathrm{SL}_2(\mathbb Z),\quad
w=c\tau+d,\quad R=|w|^2,\quad\tau'=\gamma\tau.
\]

The transformed subgroup is $(M,g,r')$, with $Mg=N$, $0\le r'<g$, and its quotient height is

\[
Y=\frac{Ny}{g^2R}=\frac{MP'}{2\pi g},\qquad
P'=-\log|e^{2\pi i\tau'}|=\frac{2\pi y}{R}.
\tag{3}
\]

The character map is a bijection, including the shear carry, and the exact modular conversion is

\[
\Lambda'_{\chi'}=w\Lambda_\chi,\qquad
\mathscr D_{H'}=w^{N-1}\mathscr D_H.
\tag{4}
\]

The theorem proved below is

\[
\boxed{
\begin{gathered}
Y\ge576Q^2\log(N+e),\qquad
2g\widetilde\beta\in\mathbb Z\\[2pt]
\Longrightarrow\quad
\log|\mathscr D_H|
\ge\frac{N-1}{2}\log\left(\frac{NY}{y}\right)
-C\left(\frac{N^2}{Q^4g^2}+N\log(NQ+e)\right).
\end{gathered}}
\tag{5}
\]

Here $\widetilde\beta$ is the transformed vertical flavor coefficient in (6) below. The constant is absolute and effective. Both integer and half-integer walls, every vertical and horizontal character, both endpoints, all transformed shears, and all admissible integer ranks are included. No additional prime exclusion is required.

## New wall arithmetic

Put

\[
J=5a-24b_0,\qquad K=24d-5c,
\qquad aK+cJ=24.
\]

The transformed candidate has the exact rational decomposition

\[
\frac{\widetilde\alpha}{c\tau+d}
=\widetilde A'+\widetilde\beta\tau',
\]
\[
\boxed{
\widetilde A'=-\frac{17a}{36}+\frac{J}{48Q}+\frac a{Q^2},
\qquad
\widetilde\beta=\frac{17c}{36}+\frac K{48Q}-\frac c{Q^2}.}
\tag{6}
\]

Since $g\mid N$, one has $Q\nmid g$. The exact-wall condition $2g\widetilde\beta\in\mathbb Z$ implies

\[
72Q^2\mid g(68cQ^2+3KQ-144c).
\tag{7}
\]

Reducing (7) first modulo $Q$ and then modulo $Q^2$ gives

\[
\boxed{c=Qk,\qquad d\equiv2k\pmod Q.}
\tag{8}
\]

Primitivity of $(c,d)$ now implies $Q\nmid k,d$, and $ad-b_0c=1$ implies $Q\nmid a$. In particular

\[
\boxed{K\equiv48k\not\equiv0\pmod Q.}
\tag{9}
\]

Thus the distinguished direction $K=0$ cannot be an exact wall of this candidate. This conclusion applies to both wall types and does not require a genericity assumption.

The horizontal coefficient in (6) has numerator

\[
144Q^2\widetilde A'=-68aQ^2+3JQ+144a
\equiv144a\not\equiv0\pmod Q.
\tag{10}
\]

Therefore $e^{2\pi i\widetilde A'}$ has a full $Q^2$ primary component. Its square or inverse square also has that component because $Q>5$. Adding the character phases of order dividing $g$ cannot remove it, since $Q\nmid g$.

## Stronger wall geometry

The physical $y$ is bounded above and away from zero. Equations (8)–(9) imply $k\ne0$, and hence

\[
\boxed{R=|c\tau+d|^2\ge c^2y^2\ge c_0Q^2,
\qquad P'\le\frac C{Q^2}.}
\tag{11}
\]

The deep-cusp hypothesis also gives

\[
\frac{P'}g=\frac{2\pi Yg}{N}\ge\frac cN,
\qquad
g^2\le\frac{CN}{Q^4\log(N+e)}.
\tag{12}
\]

The weaker bounds $P'\le C$, $g\le C\sqrt N$, and $(P'/g)\ge c/N$ therefore remain available for every polynomial prefactor in the inherited alias estimates. The stronger upper bound in (11) is retained in the radial product rather than discarded.

## Unit factor and sparse soft set

At an integer wall $g\widetilde\beta=B\in\mathbb Z$, take the adjacent chamber with $\sigma=1$ and use

\[
D=e^{2\pi i\widetilde A'},\qquad |D|=1,\qquad
E=(p')^{1/g}/D^2,\qquad
j=-B,\quad k_*=2B+1.
\tag{13}
\]

At a half-integer wall $g\widetilde\beta=B+1/2$, take the adjacent chamber with $\sigma=1$ and use

\[
E=e^{-4\pi i\widetilde A'},\qquad |E|=1,\qquad
|D|=e^{-P'/(2g)},\qquad
j=-B,\quad k_*=2B+1.
\tag{14}
\]

In both cases $D^2E=(p')^{1/g}$ and $2j+k_*=1$. Use the corresponding unit factor to define its harmonic $A$ and full horizontal alias $U$:

\[
\begin{array}{c|c|c}
&A&U\\ \hline
\text{integer wall}&D^{b_1}\zeta_\nu^j&D^M\zeta_{-r'}^j\\
\text{half-integer wall}&E^{b_1}\zeta_\nu^{k_*}&E^M\zeta_{-r'}^{k_*}
\end{array}
\qquad \zeta_\nu=e^{-2\pi i\nu/g}.
\tag{15}
\]

Every root in (15) has order dividing $144Q^2g$. By (10), $U$ retains its full $Q^2$ component because $Q\nmid M,g$. Thus $U\ne1,-1$, and every relevant nonzero root difference has modulus at least $c/(Q^2g)$.

The two bulk soft equations now obey

\[
\boxed{
A=1\ \Longrightarrow\ Q^2\mid b_1,
\qquad
A=U\ \Longrightarrow\ Q^2\mid(M-b_1).}
\tag{16}
\]

There are at most $C(N/Q^2+g)$ soft modes, including every vertical soft character. The two sets are disjoint. All other characters are hard; no zero limiting factor is silently deleted.

## Integer wall with the new root gap

The complete integer-wall sum is exactly equation (19g) of the [twelfth cusp theorem](../work/growing-cusp-determinant.md), with the parameters (13), (15). Its rational remainder is

\[
\mathcal R(Z,V)=\frac{ZC(V)}{1-Z},\qquad
C(V)=-\frac{(V-1)^3(V+1)}{V^2}.
\tag{17}
\]

For $A=1$, the exact surviving sum is the factored expression (19h) there. The inequality $|C(U^h)|\le h^3|C(U)|$ and the first-denominator cancellation give the same uniform relative tail $O(e^{-2\pi Y})$. The only arithmetic substitution is

\[
|C(U)|\ge\frac c{(Q^2g)^4}.
\]

Using (12) and the vertical root bound for the other first factor, the actual soft eigenvalue therefore satisfies

\[
\boxed{
|\Lambda'_{b_1,\nu}|
\ge\frac{cM}{N^2(Q^2g)^4}
\exp\left[-\frac{P'(M-b_1)}g\right]
\quad(A=1).}
\tag{18}
\]

Character inversion gives the $A=U$ bound with radial exponent $P'b_1/g$. Both estimates include the vertical characters through the complete winding identity.

The hard bulk factor is

\[
\frac{(A-1)^2(A-U)^2}{A^2(1-U^2)},
\]

whose nonzero root factors now cost only another fixed power of $Q$. Every hard interior character remains polynomially separated. At an endpoint the complete first remainder gives

\[
\frac{(A-1)^2}{A^2}
\frac{(A-U)^2-z(1-AU)^2}
{(1-U^2)(1-z)},\qquad
z=(p')^{b_1/g}\zeta_\nu.
\tag{19}
\]

For unit $A,U$, the squared ratio of the two numerator coefficients is nonnegative real. The phase bound in the next section therefore controls this actual cancellation; separate absolute-value estimates are not substituted for it.

## Half-integer wall with the new root gap

The complete [half-wall calculation](growing-cusp-halfwall.md) applies to the parameters (14), (15). Its remainder is

\[
\mathcal R(V,W)=\frac{V(1-W)[2-V(1+W)]}{1-WV^2}.
\tag{20}
\]

For $A=1$, the two-region first-alias proof is unchanged: when $|V|\ge|v_0|^{1/2}$, the exact symmetric monomial factor retains $(V-1)^2$; when $|V|<|v_0|^{1/2}$, the full first opposite-end rational term dominates. Here $|v_0|=e^{-\pi Y}$. Replacing the unit-root gap by $c/(Q^2g)$ gives

\[
\boxed{
|\Lambda'_{b_1,\nu}|\ge
\frac{cM}{Q^2gN^2}
\exp\left[-\frac{P'(M-b_1)}{2g}\right]
\quad(A=1).}
\tag{21}
\]

The relative error is still $O(Ne^{-\pi Y/2})$. Character inversion gives the $A=U$ estimate with exponent $P'b_1/(2g)$. The vertical soft factor remains nonzero by $2j+k_*=1$.

The hard endpoint is the same exact rational expression

\[
\frac{(1-A)[(1-V)^2-(U/A)(1-AV)^2]}
{(1-U)(1-AV^2)}.
\tag{22}
\]

Its inner numerator has lower bound

\[
2|1-A||V|\left|\sin\frac{\arg(AV^2)}2\right|.
\]

The identity $D^2E=(p')^{1/g}$ still gives

\[
AV^2=(p')^{b_1/g}\zeta_\nu=z.
\tag{23}
\]

Thus the half-wall uses exactly the same endpoint phase as the integer wall, independently of the flavor perturbation.

## Unchanged arithmetic phase theorem now covers every wall

The [twelfth polynomial phase theorem](growing-cusp-phase.md) is a theorem about $\tau$, the modular direction, the subgroup, and

\[
z=(p')^{b_1/g}\zeta_\nu,
\]

not about the horizontal flavor coefficient. At fixed $\tau$ it supplies effective absolute constants such that, for $1\le b_1<M$ and $K\ne0$,

\[
\boxed{
\left|1-\frac z{|z|}\right|\ge C_1(NQ+e)^{-C_2}.}
\tag{24}
\]

Its height reduction and algebraic-coefficient linear-logarithm estimate are unchanged by (1). Equation (9) now verifies $K\ne0$ for **every** candidate exact wall. At a vertical endpoint, $b_1=0$, $\nu\ne0$, the elementary bound $|1-\zeta_\nu|\ge c/g$ replaces (24).

Equations (19), (22)–(24), together with the root gap $c/(Q^2g)$, therefore give polynomial lower bounds for every hard endpoint. Every hard interior has the direct bulk lower bound. The endpoint windows have $b_1P'/g=O(\log(NQ))$ or their reflected counterparts, so their retained radial factors are themselves bounded below by fixed inverse powers of $NQ$.

All omitted opposite-end and higher-alias errors are a fixed polynomial in $N,Q$ times $e^{-cY}$. The stronger deep-height hypothesis in (5) makes these smaller than every fixed inverse power of $N$ for all sufficiently large ranks. Hence all hard characters together cost $O(N\log(NQ+e))$ beyond their explicit factor $M$.

## Complete enhanced product

By (16), (18), and (21), the entire soft radial cost is at most

\[
C\left(\frac N{Q^2}+g\right)\frac{MP'}g.
\]

If one only uses $P'\le C$, this already gives the robust bound

\[
C\left(\frac{N^2}{Q^2g^2}+\frac Ng\right).
\tag{25}
\]

Retaining the new exact-wall geometry (11) yields the stronger uniform estimate

\[
\boxed{
C\left(\frac N{Q^2}+g\right)\frac{MP'}g
\le C\left(\frac{N^2}{Q^4g^2}+\frac N{Q^2g}\right).}
\tag{26}
\]

Every other soft factor in (18), (21) contributes only $O(\log(NQ))$ per mode. Combining all hard and soft characters gives

\[
\log|\mathscr D_{H'}|
\ge(N-1)\log M
-C\left(\frac{N^2}{Q^4g^2}+N\log(NQ+e)\right).
\tag{27}
\]

Finally divide by the exact modular weight in (4). The identity

\[
\frac M{\sqrt R}=\sqrt{\frac{NY}{y}}
\]

turns (27) into (5), without dropping a center or determinant factor. Since $Q\asymp\log^2N$, the inverse logarithmic cost is uniformly $o(N^2)$ throughout the entire candidate deep exact-wall family.

Thus the finer shift supplies the fallback wall anchor $\mathcal A_N^{(2)}=C[N^2/Q^4+N\log N]$ at the height threshold $576Q^2\log(N+e)$. The primary shift (M1) instead retains the lower height threshold and the anchor (M6). Both remove the old distinguished-wall exception without an extra prime selection.

These determinant statements neither certify the companion numerator statement nor control the compact/transition soft spectrum, nonstandard component, original-cycle incidence, or four-charge coefficient extraction. Transfer to complete physical residue pressure uses the companion candidate check.
