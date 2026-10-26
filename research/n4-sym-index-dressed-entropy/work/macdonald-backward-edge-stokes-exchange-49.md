# Backward-edge residue and exact contour exchange

Date: 2026-10-27. Batch 49, starting from `2c8e695`. Capturing the backward second-layer pole \(Y=ptX/q\) has an exact meromorphic effect on the physical Frobenius current: it cancels the neighboring first-layer denominators at the two ends of that edge. Its coefficient, sign, full remaining bath, and lower-dimensional integration cycle are explicit below. The corresponding forward and backward residue forms differ by a literal \(q\)-difference of the insertion.

This is a concrete contour-exchange identity, including the original filter. It breaks every primitive mixed source circuit that used the captured edge. Other overlapping circuits and all other crossed poles remain in the inherited current; no complete arbitrary-rank source cancellation is inferred from the local exchange alone.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the exact [physical theta/Frobenius representation](macdonald-direct-specialized-source-reduction-47.md) and the [physical winding normal form](macdonald-backward-circuit-winding-48.md). The companion [complete annular-current identity](macdonald-q-annular-current-49.md) supplies the global one-nome-step Stokes sum. No numerical calculation, old check, or subagent activation is used.

## Actual specialized form and orientation

Work at \(u=p^2\), \(z=q/(pt)\), first in the genuine physical chamber and then by continuation. Put

\[
\theta(v)=\theta(v;q),\qquad Q=(q;q)_\infty,
\qquad
K_\alpha(v)=\frac{\theta(\alpha tv)}{\theta(\alpha)\theta(tv)},
\tag{1}
\]

and

\[
H_N(Z)=\prod_{i\ne j}\frac{\theta(pZ_i/Z_j)}{\theta(ptZ_i/Z_j)}.
\tag{2}
\]

An exact permutation summand has gauge function

\[
\Phi_\sigma(Z)=F_N(Z)H_N(Z)
\prod_iK_\alpha(Z_i/Z_{\sigma(i)}).
\tag{3}
\]

The scalar prefactor \(P_N\operatorname{sgn}(\sigma)/N!\) and the physically transported gauge cycle are those of the complete Frobenius formula. They are unchanged throughout the following calculation.

Choose distinct labeled vertices \(X,Y\), and take the actual backward pole

\[
\mathcal B_{YX}:\quad Y=\kappa X,
\qquad \kappa=\frac{pt}{q}.
\tag{4}
\]

Its physical directed weight is \(q/(pt)\) from \(Y\) to \(X\). With

\[
w=\frac{qY}{ptX},
\]

the relevant factor is exactly

\[
\frac{\theta(pX/Y)}{\theta(ptX/Y)}
=\frac{\theta(q/(tw))}{\theta(q/w)}
=\frac{\theta(tw)}{\theta(w)}.
\tag{5}
\]

Since \(\theta'(1;q)=-Q^2\) and \(dY/Y=dw/w\) with the other coordinates fixed,

\[
\boxed{
\operatorname{Res}_{Y=\kappa X}
\frac{\theta(pX/Y)}{\theta(ptX/Y)}\frac{dY}{Y}
=-\frac{\theta(t)}{Q^2}.
}
\tag{6}
\]

This is the ordinary positively oriented complex residue. A contour crossing multiplies it by its actual signed incidence; that incidence is not replaced by an absolute value.

## Exact cancellation of the neighboring denominators

Suppose the permutation has the neighboring first-layer edges

\[
X\longrightarrow X',\qquad Y'\longrightarrow Y,
\tag{7}
\]

with \(X',Y'\notin\{X,Y\}\). The two edges are distinct, though \(X'=Y'\) is allowed. Their denominators are \(\theta(tX/X')\) and \(\theta(tY'/Y)\). On (4), the full second-layer numerator contains the exact factors

\[
\boxed{
\left.\theta(pX'/Y)\right|_{\mathcal B_{YX}}
=\theta\!\left(\frac{qX'}{tX}\right)
=\theta(tX/X'),
}
\tag{8}
\]

and

\[
\boxed{
\left.\theta(pX/Y')\right|_{\mathcal B_{YX}}
=\left.\theta\!\left(\frac{qY}{tY'}\right)\right|_{\mathcal B_{YX}}
=\left.\theta(tY'/Y)\right|_{\mathcal B_{YX}}.
}
\tag{9}
\]

Both use \(\theta(q/v;q)=\theta(v;q)\). They hold identically in the remaining coordinates, not merely at an isolated intersection or to leading order. Thus the captured backward residue removes every theta translate of these two first-layer denominators while retaining their Kronecker numerators.

Define the full remaining bath by the exact factorization

\[
\Phi_\sigma
=\frac{\theta(pX/Y)}{\theta(ptX/Y)}
\theta(pX'/Y)\theta(pX/Y')
K_\alpha(X/X')K_\alpha(Y'/Y)
\widehat\Phi_\sigma.
\tag{10}
\]

No other factor is removed from \(\widehat\Phi_\sigma\): it retains the literal insertion, all other permutation edges, all other second-layer factors, and their possible poles. Equations (6)–(10) give

\[
\boxed{
\begin{aligned}
\operatorname{Res}_{Y=\kappa X}
\Phi_\sigma\frac{dY}{Y}
={}&-\frac{\theta(t)}{Q^2}
\left.
\frac{\theta(\alpha tX/X')\theta(\alpha tY'/Y)}
{\theta(\alpha)^2}
\widehat\Phi_\sigma
\right|_{Y=\kappa X}.
\end{aligned}
}
\tag{11}
\]

This is an identity of meromorphic residue forms on the entire generic divisor (4). It consequently retains later residues and their derivatives on intersections, provided they are taken on the full right side. It does not replace that side by the product of separate factor residues.

If only one nontrivial neighboring edge in (7) is present, the same formula cancels that one denominator and retains one Kronecker numerator. A fixed-point entry, or the edge \(X\to Y\) itself, is a generic scalar unit at (4), rather than a critical adjacent edge of the stated form; it is kept in the bath. No absent diagonal factor of \(H_N\) is introduced to manufacture a cancellation.

In a primitive mixed circuit from the winding theorem, positive lengths of both forward paths give exactly the two neighboring edges (7). A zero-length path leaves at least the neighbor on the other path. Hence capture of the backward edge breaks every primitive mixed circuit that used it. This conclusion concerns that circuit and the exact residue form; other circuits in the full bath can survive.

## Stokes exchange with the inherited chain

Fix an isolated crossing segment of the actual continuation. Let \(\mathcal C_-\) and \(\mathcal C_+\) be its two gauge-cycle representatives, and let \(\gamma_{YX}\) be the induced cycle on (4). Orient its Leray tube by a positive small circle in \(w-1\). If the chain relation is

\[
\mathcal C_+-\mathcal C_-
=\varepsilon_{YX}\,T_{\mathcal B_{YX}}\gamma_{YX},
\qquad \varepsilon_{YX}\in\mathbb Z,
\tag{12}
\]

normalized integration gives the exact exchange

\[
\boxed{
\int_{\mathcal C_+}\Phi_\sigma
-\int_{\mathcal C_-}\Phi_\sigma
=\varepsilon_{YX}
\int_{\gamma_{YX}}
\operatorname{Res}_{Y=\kappa X}
\Phi_\sigma\frac{dY}{Y},
}
\tag{13}
\]

with the remaining normalized logarithmic measures understood. Inserting (11) identifies the captured term as a lower-dimensional chain current whose neighboring first-layer denominators have been cut. Its coefficient is \(-\varepsilon_{YX}\theta(t)/Q^2\), multiplied by the unchanged global permutation prefactor.

If other divisors are crossed in the same deformation, (12) and (13) contain the corresponding sum of signed tubes and residue currents. They cannot be omitted. If the induced chain meets further divisors, its subsequent boundary and residue terms are computed using the entire right side of (11). This retains confluent flags and overlapping contacts rather than assigning a fresh torus to the lower-dimensional form.

For a full fundamental annulus, the [companion identity](macdonald-q-annular-current-49.md) keeps all four physical pole families and every spectator label in the same Stokes sum. Its defining-chamber equality is then continued as an identity of the physical current, and source residue may be applied to the complete identity. The backward term evaluated here is one explicit member of that sum.

Equations (11) and (13) are the promised local-to-relative exchange: the captured backward residue is explicitly paired with the boundary of the original continuation chain. They do not assert that an arbitrary complete physical forest may be reordered into backward-first or forward-first flags without the remaining boundary currents.

## Complete paired-kernel counterterm

The same captured term can be written without a permutation expansion. Let

\[
W(v)=
\frac{\theta(v)\theta(pv)\theta(v^{-1})\theta(p/v)}
{\theta(tv)\theta(ptv)\theta(t/v)\theta(pt/v)}.
\tag{14}
\]

This is the complete unordered-pair factor and satisfies
\(W(v^{-1})=W(v)\), \(W(qv)=W(v)\).
The latter identity retains both root orientations. Direct substitution in the ordinary residue gives

\[
\boxed{
a_{\mathcal B}(p,t,q)
:=\operatorname{Res}_{Y=\kappa X}
W(Y/X)\frac{dY}{Y}
=-\frac{\theta(t)\theta(pt)^2\theta(p^2t)}
{Q^2t^2\theta(p)\theta(pt^2)\theta(p^2t^2)}.
}
\tag{15}
\]

For example, the factors with argument divided by \(q\) are simplified using \(\theta(v/q)=-v\theta(v)/q\); their monomials leave exactly \(t^{-2}\). Formula (15) is meromorphic in all physical parameters. Its normal poles are retained, not replaced by a generic constant.

Writing the other coordinates as \(Z=(Z_1,\ldots,Z_{N-2})\), the full residue form is

\[
\boxed{
\begin{aligned}
\Omega_{\mathcal B}[F_N]
={}&a_{\mathcal B}\,
F_N(X,ptX/q,Z)\\
&\times\prod_{j=1}^{N-2}W(X/Z_j)W(ptX/Z_j)
\prod_{i<j}W(Z_i/Z_j)
\frac{dX}{X}\prod_j\frac{dZ_j}{Z_j}.
\end{aligned}
}
\tag{16}
\]

The global unitary normalization is \(c^N/N!\), with
\(c=Q^2\theta(p)/[\theta(t)\theta(pt)]\), and the normalized contour measures and actual incidence from (13) are applied once. The integration class in (16) is \(\gamma_{YX}\); (16) is not declared to be a new lower-rank physical torus integral.

In particular, this explicit contour-jump term is not separately identified with the rank-reduction error \(R-\widetilde R\). Such an identification would require assembling the remaining physical boundary terms.

The simplification of the second fused factor uses
\(W(ptX/(qZ_j))=W(ptX/Z_j)\).
Only the bath is \(q\)-periodic. The insertion remains evaluated at the actual backward coordinate \(ptX/q\).

## Explicit insertion difference across one nome step

The forward pole \(Y=ptX\) has the same ordinary coefficient (15), by \(q\)-periodicity of \(W\). Identifying the two pole fibers by the map \(Y\mapsto qY\), their exact residue-form difference is therefore

\[
\boxed{
\Omega_{\mathcal B}[F_N]-\Omega_{\rm forward}[F_N]
=a_{\mathcal B}
\bigl[F_N(X,ptX/q,Z)-F_N(X,ptX,Z)\bigr]
\mathcal W_{m fused}(X,Z),
}
\tag{17}
\]

where \(\mathcal W_{m fused}\) is the entire bath and logarithmic measure in (16). This fiber identity does not identify independently transported cycles. Within a coherent annular Stokes deformation it is its explicit endpoint term; every other pole in that annulus remains in the complete residue sum.

For clarity, let \(Y=ptX\),
\(P_0=X+\sum_jZ_j\), \(Q_0=X^{-1}+\sum_jZ_j^{-1}\).
For the original statistic,

\[
X_1(Y)=P_0Q_0+1+YQ_0+Y^{-1}P_0,
\]

so the backward shift changes it by the exact quantity

\[
\boxed{
X_1(Y/q)-X_1(Y)
=(q^{-1}-1)YQ_0+(q-1)Y^{-1}P_0.
}
\tag{18}
\]

The literal central or diffuse insertion therefore contributes its exact polynomial difference
\(f_N(X_1(Y/q))-f_N(X_1(Y))\) in (17). It is not generally zero, and neither its threshold nor its degree has been changed. Equation (18) does not prove that the complete source-residue sum is nonzero; it identifies the boundary insertion that must participate in any cancellation.

## What this exchange establishes

The result is an exact captured-current relation, not an unsigned estimate: (11) removes the neighboring forward denominators, (13) supplies the inherited contour sign and lower-dimensional chain, and (15)–(18) give a fully explicit paired-kernel boundary form with the original insertion.

After the complete annular residue sum or a longer physical transport is assembled, other attached circuits can remain in the bath of (11) or (16). Reinterpreting that bath as a fresh torus can create inverse-edge channels that are not licensed by (13). The missing global forest identity is still the cancellation or exact assembly of those remaining signed boundary currents.

Full special-unitary division multiplies the entire relation by the physical abelian inverse. It does not remove the finite insertion difference (17), and no abelian value at a single pole replaces the complete source factor. No arbitrary-rank source identity, normal-order improvement, or coefficient-window bound is promoted from this exchange alone.
