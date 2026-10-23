# Global pairing of the Bethe wall network

Every ordinary pole wall of a reduced Bethe denominator has an exact translated partner in the complete weighted projector. Their signed currents cancel pointwise. This includes the complete family of fifty nome lifts and does not require labeling the moving roots globally. In the present torsion specialization, the relevant one-coordinate projection is a finite map of degree \(3(N-1)\) over the regular spectator locus. Consequently ordinary ramification of that projection creates no additional endpoint current. Exact subdivision also puts every color on one common short-strip cycle: its regular cap incidence is independent of the color, so the complete exponential color family factors into one finite trace per cap.

The cancellation removes paired ordinary edges of the wall network. It does not determine the global multiplicities of its intersection caps or remove exceptional collision currents and continuous-component periods. The construction below keeps those terms as relative boundary data. On the regular common-zero locus, the possible endpoint sectors are precisely the finite-subgroup configurations and, when \(3\mid N\), the three linear families already classified in batch 31. A selected coherent root block is not the complete projector, so the wall cancellation cannot be applied to that block in isolation.

## Weighted physical cube

Use the exact anchored integral from [batch 34](one-nome-physical-incidence-34.md). There are \(r=N-1\) free coordinates, and

\[
f(z)=\mathcal Z(z_1,\ldots,z_r,0),\qquad
f(z-L\omega e_i)=\chi_i(z)f(z),\qquad L=50.
\]

Every \(\chi_i\) is periodic under an integer \(\omega\)-shift of every coordinate. Introduce

\[
T_i z=z-\omega e_i,\qquad
D_i=1-t_i\chi_i,\qquad
K_t=\frac{f(z)\,d^rz}{D_1\cdots D_r}.
\tag{1}
\]

The exact weighted contour is

\[
\mathcal C_t=\prod_{i=1}^r(1-t_iT_i^L)\mathcal C_0,
\qquad
\mathcal I_N=\kappa_N\int_{\mathcal C_t}K_t.
\tag{2}
\]

The notation in (2) means a sum of translated product tori with the displayed coefficients. Initially take \(t\) small and the imaginary contour offsets distinct, so all vertex integrals are regular. Continue the complete expression to \(t_i=1\), retaining contour crossings. Its value is independent of \(t\).

The wall statements use a finite contour homotopy on a compact piece of parameter space. Ordinary crossings are transverse after an arbitrarily small deformation. Excise neighborhoods of multiple intersections, actual polar collisions, and nonisolated components; keep every exposed boundary cap. Indentations on translated faces are translates of the same indentation, and every vertex and color is continued along the same parameter path. These conditions are essential: independently continuing selected summands gives a different wall problem. If the endpoint \(t=1\) is singular, take the limit of the complete identity with its caps, not of individual divergent pieces. No assertion that the caps vanish is included in these assumptions.

An elementary identity is useful for keeping track of an incomplete pairing:

\[
(1-t_iT_i^{L*})K_t
=(1-t_i\chi_i)K_t
=\frac{f(z)\,d^rz}{\prod_{j\ne i}D_j}.
\tag{3}
\]

It is an identity of meromorphic forms on the covering space. In particular, multiplying a higher-order residue by \(\chi_i\) must be done before taking the residue. Replacing \(\chi_i\) by its value at a singular point loses the derivative terms seen in batch 34.

## Global cancellation of an ordinary wall

Let \(\mathcal D_i=\{D_i=0\}\). On its smooth part, away from the other \(\mathcal D_j\), poles of \(f\), and exceptional collision strata, \(K_t\) has a simple logarithmic pole. Its Poincaré residue is an \((r-1)\)-form

\[
R_i=\operatorname{Res}_{\mathcal D_i}K_t.
\tag{4}
\]

The hypersurface \(\mathcal D_i\) is invariant under \(T_i^L\). Residue commutes with this translation, and the multiplier of \(K_t\) restricts to \(\chi_i=t_i^{-1}\) on the hypersurface. Therefore

\[
\boxed{t_iT_i^{L*}R_i=R_i.}
\tag{5}
\]

This is an equality of forms on the entire ordinary hypersurface, not merely equality at an isolated Bethe root.

To see its contour consequence directly, hold the other variables fixed and consider a simple \(D_i\)-pole in the \(z_i\) fiber. Suppose it crosses the upper loop \(C_i\). Because \(D_i\) is \(\omega\)-periodic, its translated pole crosses the lower loop \(T_i^LC_i\) at exactly the same values of the remaining variables. If the upper jump is \(2\pi i\varepsilon R_i\), the lower jump in the weighted contour is

\[
-t_i\,2\pi i\varepsilon\,T_i^{L*}R_i
=-2\pi i\varepsilon R_i.
\tag{6}
\]

The two jumps cancel pointwise. The equality is unchanged by integrating over any remaining wall parameter, by summing the other vertex contours, or by permuting the branches of the pole covering. Thus every complete ordinary \(D_i\)-wall family has zero net signed edge current in (2).

This argument already includes all fifty lifts. For example, at \(t_i=1\), replacing a representative of a root on \(E=\mathbb C/(\mathbb Z+\omega\mathbb Z)\) by its next nome lift merely permutes its fifty representatives in the strip; the final carry has residue multiplier one by (5). There is no unmatched last color. At nonunit \(t_i\), the carry is exactly compensated by the coefficient \(-t_i\) in (2).

For a wall of \(D_j\) encountered while moving a different coordinate \(z_i\), equation (3) gives instead

\[
\boxed{
\operatorname{Res}_{\mathcal D_j}K_t
-t_iT_i^{L*}\operatorname{Res}_{\mathcal D_j}K_t
=\operatorname{Res}_{\mathcal D_j}
\frac{f(z)\,d^rz}{\prod_{k\ne i}D_k}.
}
\tag{7}
\]

The right side generally does not vanish. It is the exact current transferred to a denominator-omitted face. Organizing an ordinary wall by its own label \(j\) pairs it by (5); changing that organization carries along the intersections and endpoints of the wall. Equation (7) is the transition rule that prevents losing those terms. In particular, the complete cancellation (6) is not a license to erase a selected wall segment before its translated partner and endpoints have been included.

## Finite projection for every regular spectator configuration

The cancellation is global in the parameters because its pole covering is controlled explicitly. Set \(a=1/3\in E\). The torsion pair operator has divisor

\[
S(z)=-\left[\frac{\theta_0(z+a;\omega)}
{\theta_0(z-a;\omega)}\right]^3,
\qquad
\operatorname{div}S=3[-a]-3[a].
\tag{8}
\]

Hold the \(N-1\) spectators of coordinate \(z_i\) fixed, including the anchored particle. Assume they are distinct in \(E\), and that none of their pairwise differences is \(\pm a\). Then

\[
\chi_i(z_i)=(-1)^{N-1}\prod_{j\ne i}S(z_i-z_j)
\]

has zeros of order three at the distinct points \(z_j-a\), and poles of order three at the distinct points \(z_j+a\). A zero could cancel a pole only if \(z_j-z_k=2a=-a\) in \(E\), excluded by regularity. Hence

\[
\boxed{\deg(\chi_i:E\longrightarrow\mathbb P^1)=3(N-1).}
\tag{9}
\]

For every nonzero \(t_i\), the equation \(D_i=0\) has exactly \(3(N-1)\) roots on \(E\), counted with multiplicity. The corresponding hypersurface projects properly and finitely to the regular spectator parameter space. Its fifty-fold strip lift has \(150(N-1)\) roots, again counted with multiplicity.

The only way this coordinate equation can become identically constant is cancellation of its complete divisor. That requires

\[
\{z_j:j\ne i\}+a=\{z_j:j\ne i\}
\quad\text{as multisets on }E.
\tag{10}
\]

Thus the spectator divisor is a union of complete order-three orbits. For a nonempty spectator set, it contains chiral-pole differences \(\pm a\). A vertical whole-elliptic-fiber component is therefore confined to the excluded three-string collision locus; it cannot appear over the regular spectator space.

Ordinary branch points of the finite map do not create endpoint poles. Choose a small fixed contour in the \(z_i\) fiber enclosing an entire colliding root cluster and no other polar component. The sum of its fiber residues is the integral over this fixed contour and is holomorphic in the spectator parameters. This proves cancellation of apparent singularities caused only by a zero of \(\partial_{z_i}D_i\). It is the same analytic argument at every ramification order, so no numerical root matching is needed.

For simple fibers at \(t_i=1\), the complete own-denominator trace may be written as

\[
\mathcal R_i(\widehat z_i)
=-\sum_{u\in\{\chi_i=1\}\subset E}
\frac{\sum_{m=0}^{L-1}f(u-m\omega,\widehat z_i)}
{\partial_{z_i}\chi_i(u,\widehat z_i)
\prod_{j\ne i}(1-\chi_j(u,\widehat z_i))}.
\tag{11}
\]

At a ramified fiber, (11) means its unique continuation through the fixed-contour residue sum. Its possible poles arise from another Bethe denominator or an actual singularity of the physical numerator and collision geometry, not from root labels or ordinary ramification alone.

## Complete color subdivision and endpoint accounting

Choose \(\lambda_i\) with \(\lambda_i^L=t_i\). The long strip has an exact weighted subdivision:

\[
1-t_iT_i^L
=(1-\lambda_iT_i)
\sum_{m=0}^{L-1}(\lambda_iT_i)^m.
\tag{12}
\]

At the chain level, every internal edge of the fifty adjacent strips appears twice with opposite coefficients. Use the same pole indentations on both copies. Their wall tubes and the boundaries of those tubes then cancel together. This remains an equality of relative chains when tubes around singular strata have been excised; the exposed cap on each excision is retained. It does not require the integrand to descend as an elliptic function.

The finite descent can be recorded without suppressing those caps. For \(A\subset\{1,\ldots,r\}\), put

\[
\mathcal K_A=
\frac{\displaystyle\prod_{j\in A}
\left[\sum_{m=0}^{L-1}(\lambda_jT_j^*)^m\right]f\,d^rz}
{\displaystyle\prod_{j\in A}(1-t_j\chi_j)}.
\tag{13}
\]

Then, for \(i\in A\),

\[
\boxed{(1-\lambda_iT_i^*)\mathcal K_A
=\mathcal K_{A\setminus\{i\}}.}
\tag{14}
\]

The translation operators commute. Consequently the alternating oriented boundary of each square of this cube is zero. At the current level, (14) applies before any residue operation. It therefore retains higher-pole derivatives at an exceptional component, rather than imposing a false simple-pole cancellation there.

Equations (5)–(14) give a global cancellation of the paired ordinary wall edges: paired ordinary faces cancel, internal color edges cancel, and the remaining data include the excision caps and relative cycles that close only after adding such caps. Repeating the bookkeeping through intersections retains their higher-codimension caps. These identities alone do not determine the coefficient of each cap in the transported physical chain. A closed cycle on a positive-dimensional common-zero component is a period, and remains a period; it is not set to zero by the edge pairing.

The terminal sets that must be retained are:

* Intersections of Bethe denominators, including ordinary transverse common zeros.
* Chiral and Weyl collision strata, where numerator poles or zeros can coincide with denominator factors and change the pole order.
* Exceptional components introduced when these intersections or collision strata are resolved, including the three-string first-jet currents of batch 34.
* Positive-dimensional common-zero components and any periods or boundary caps carried by them.

Ordinary finite-projection ramification is not an additional terminal set, by the fixed-contour argument following (10). A coordinate-vertical fiber is already contained in the chiral collision set, by (10). Intermediate partial intersections must still be carried through the remaining projector factors; their periods cannot be discarded before that operation is completed.

## One common cycle for the complete color trace

At the physical value \(t_i=1\), choose \(\lambda_i=1\) in (12). Periodicity of every Bethe denominator gives the exact identity

\[
\boxed{
\mathcal I_N=\kappa_N\int_{\mathcal C_\omega}
\frac{\displaystyle\sum_{m\in\{0,\ldots,L-1\}^r}f(z-m\omega)}
{\prod_{i=1}^r(1-\chi_i(z))}\,d^rz,
\qquad
\mathcal C_\omega=\prod_{i=1}^r(1-T_i)\mathcal C_0.
}
\tag{14a}
\]

There is one short-strip cycle and one regular polar divisor for every term of this finite sum. The additional gamma poles of every numerator \(f(z-m\omega)\) are contained in the same deleted set

\[
\mathcal B=\bigcup_{i<j}
\{z_i-z_j\equiv0,\ a,\ -a\pmod{\mathbb Z+\omega\mathbb Z}\}.
\tag{14b}
\]

Indeed, gamma pole and zero positions differ by integral \(\omega\)-shifts, and \(\Delta\equiv-a\) on \(E\). Nome colors change pole orders and lifts, but not this containing set. The anchor is included among the particles in (14b).

Choose a single excision of \(\mathcal B\) and the continuous or otherwise singular Bethe locus, and one relative-homology decomposition of the common \(\mathcal C_\omega\). If its regular isolated caps are \(\Gamma_\alpha\), write their integer incidences as \(\mu_\alpha\), retaining the residual chain. These coefficients depend on that geometric cycle decomposition, not on which numerator is integrated over it. Consequently

\[
\boxed{
\mathcal I_{N,\mathrm{reg}}
=\kappa_N\sum_\alpha\mu_\alpha
\sum_{m\in\{0,\ldots,L-1\}^r}
\operatorname{Cap}_\alpha
\frac{f(z-m\omega)\,d^rz}{\prod_i(1-\chi_i(z))}.
}
\tag{14c}
\]

Here \(\operatorname{Cap}_\alpha\) includes the normalization in the next section. The residual chain is common as well, and its integrand is the full color sum in (14a). A color whose numerator vanishes at a cap has zero residue there; it does not require a different incidence coefficient.

This proves an exact full-color factorization at every rank. The exponentially many color terms have one incidence \(\mu_\alpha\) per regular short-strip cap, rather than unrelated incidences for each color. For subgroup roots, one may retain \(\mu_{H,\mathrm{label}}\), or their average over labelings after the symmetric residue value is factored out. The finite incidence vector is still unknown; this theorem does not set it to one.

Equation (14c) is a reorganization using a common short-strip cycle and a common residual chain. It does not claim that separately continued long-strip cap coefficients were equal before this reorganization. Using a separate homotopy or deleting a different collision boundary for each color would invalidate the conclusion. The common choice is available here because the sum is finite and (14b) contains all its extra polar divisors.

## Regular cap normalization and incidence

At a transverse regular common zero, choose the positively oriented complete-intersection residue tube. With the negative strip-boundary convention, its normalization gives a factor \((-2\pi i)^r\); the denominator Jacobian gives

\[
\det\frac{\partial(D_1,\ldots,D_r)}
{\partial(z_1,\ldots,z_r)}
=(-1)^r\det\frac{\partial(\chi_1,\ldots,\chi_r)}
{\partial(z_1,\ldots,z_r)}
\quad(t=1).
\tag{15}
\]

The two signs cancel. This proves a \(+1\) normalization for one chosen local cap, not that the transported physical cycle contains that cap once. In the common-cycle representation (14a), its actual multiplicity is \(\mu_\alpha\in\mathbb Z\), and its contribution is \(\mu_\alpha\) times the complete normalized color trace. The color independence follows from (14a)–(14c), not from this sign calculation.

The standard isolated-root Bethe prescription assigns \(n_\alpha=1\) to the representatives inside its annulus; see [Aharony et al., equation (2.13) and its footnote](https://arxiv.org/html/2402.03977v2). That prescription gives a definite regular-root contribution, but the new wall-pairing argument here does not independently prove the required global cycle-to-cap identity. Its pointwise cancellation of ordinary edge jumps does not fix all relative homology classes left at intersections. The two-radius example in [batch 34](one-nome-physical-incidence-34.md) explains why local residue orientation alone is insufficient.

Accordingly, comparison with the standard prescription must retain both singular and continuous currents and any unproved difference \(\mu_\alpha-1\) in regular-cap incidence. No isolated reciprocal-Jacobian formula is asserted for a continuous component.

The [Hesse classification](one-nome-hesse-classification-31.md) now identifies the regular endpoint geometry at the physical value \(t=1\). In anchored coordinates, a regular finite-subgroup configuration is precisely a subgroup

\[
H\subset E,\qquad |H|=N,\qquad a\notin H,
\tag{16}
\]

with the anchor at zero and the other elements labeled by the free coordinates. There is no remaining coset parameter. At a fixed rank there are finitely many such subgroups. The new [Hesse-rigidity theorem](one-nome-hesse-rigidity-35.md) proves that every regular subgroup root has a nonzero reduced Jacobian at every rank and allowed modulus. Thus there is no additional degenerate regular Hong–Liu endpoint sector; all these isolated caps admit the ordinary reciprocal-Jacobian normalization. That theorem, like the wall pairing, does not determine \(\mu_\alpha\).

If \(3\nmid N\), every regular reduced common zero is of this finite-subgroup type. There is no regular positive-dimensional common-zero component. The possible residual periods are then supported on excluded collision or exceptional strata; the wall analysis does not prove that those periods vanish.

If \(N=3K\), the additional regular common-zero loci are the three linear theta-section families of projective dimension \(2K-1\). Their open regular parts, their collision boundaries, and the periods of the inherited contour remain. Generic three-string fusion into such a family is exactly the nonisolated case in which the normal resultant vanishes, so the simple-pole pairing must not be substituted for its period prescription.

## All-rank charge bookkeeping

The total anchored integral and its projector are valid at every rank. The companion [regular physical trace](one-nome-regular-physical-trace-35.md) combines the standard unit-incidence regular-root prescription with the complete SU covering and the finite-subgroup Jacobian. On a preselected canonical SU root block, let \(g=\gcd(N,L)\). The exact anchored color constraint is

\[
g\sum_{\substack{m_1,\ldots,m_r\in\mathbb Z/L\mathbb Z\\
\sum_i m_i=0\bmod g}}f(z-m\omega)
=\sum_{b=0}^{g-1}\sum_{m_1,\ldots,m_r}
e^{2\pi ib\sum_i m_i/g}f(z-m\omega).
\tag{17}
\]

Each term on the right is one of the twisted color traces in (13), with the common choice \(\lambda_i=e^{2\pi ib/g}\) and \(t_i=1\). Thus the subdivision and current descent retain every charge sector exactly. A rank-changing endpoint does not authorize replacing \(g\) by \(\gcd(N-3,L)\).

For the complete index, changing to the anchored real torus already includes the full central covering. The selected-block constraint (17) should not be imposed a second time on that total integral. Conversely, (3)–(14) cannot be used to erase (17) when discussing only a chosen canonical block.

## Outcome and remaining period

The new cancellation is global and exact for the whole ordinary wall family: upper and lower crossings pair by (5), every internal color edge pairs by (12), and ordinary root ramification contributes no new singular current because the fiber degree is exactly \(3(N-1)\). The common short-strip identity (14a) then factors the complete color family with one incidence per cap. These statements apply to the actual physical projector at every rank.

The actual regular-cap sector is a finite subgroup sum of complete color traces, with the finite incidence vector \(\mu_{H,\mathrm{label}}\) retained. The standard unit-incidence prescription sets this vector to one; the wall identities proved here do not establish that further equality. Hesse rigidity removes a degenerate regular subgroup remainder. Regular continuous components occur only at the ranks and in the three families identified above. Collision and exceptional caps remain at every rank, and a full evaluation must retain their periods and any unresolved regular-cap incidence difference. The cancellation does not evaluate those residual terms or the signed finite-color trace attached to a chosen subgroup. In particular, it does not yet determine the large-rank pressure at either fixed one-nome parameter.
