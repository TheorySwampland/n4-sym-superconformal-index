# Global entropy constraint and canonical blindness

This note studies the fully quantified signed coefficient window in the [specified question](../input/81-n4-sym-index-dressed-entropy.md). It gives an unconditional interface reduction and a sharp obstruction to recovering the dressed answer from canonical data. It does not prove or disprove the proposed equality for the exact index.

The input and entry were read in full. The geometric facts used below are established in [geometry.md](geometry.md), [small-charge.md](small-charge.md), and [entropy-bound.md](entropy-bound.md). No positivity of the index, tensor-product embedding between gauge ranks, or exchange of the two prescribed limits is assumed.

## Interface reduction

Let

\[
s_-(\alpha)=\inf_{\epsilon>0}\liminf_{N\to\infty}L_{N,\epsilon}(\alpha),\qquad
s_+(\alpha)=\inf_{\epsilon>0}\limsup_{N\to\infty}L_{N,\epsilon}(\alpha).
\]

Both functions are upper semicontinuous. This statement holds for arbitrary coefficient arrays; the index integral is not needed.

Indeed, if \(\|\alpha'-\alpha\|_\infty<\epsilon/2\), then

\[
W_{N,\epsilon/2}(\alpha')\subset W_{N,\epsilon}(\alpha).
\]

Consequently, for either choice of lower or upper rank limit,

\[
s_\pm(\alpha')\leq\liminf/\limsup_N L_{N,\epsilon}(\alpha).
\]

Taking the upper limit as \(\alpha'\to\alpha\), then the infimum over \(\epsilon\), proves

\[
\boxed{\limsup_{\alpha'\to\alpha}s_\pm(\alpha')\leq s_\pm(\alpha).}
\tag{1}
\]

This direction is useful: it propagates a lower bound from a dense set. If \(G\subset\mathscr D\) is dense, \(g\) is continuous, and \(s_-\geq g\) on \(G\), then \(s_-\geq g\) throughout \(\mathscr D\). Choose \(\alpha_k\in G\) tending to a given point and apply (1).

Since the gravitational entropy \(S=\widehat s_{\rm dress}\) is continuous on \(\mathscr D\), an affirmative proof can therefore be organized as

\[
\boxed{\quad s_+\leq S\text{ everywhere},\qquad s_-\geq S\text{ on a dense subset}.\quad}
\tag{2}
\]

These two assertions imply the complete all-rank window equality, including every interior phase interface. In particular, once lower bounds have been proved throughout all open phases whose union is dense, no separate lower-bound saddle analysis at their interfaces is necessary. The geometry of an interface does not need to be smooth for this argument.

Upper bounds do not propagate from a dense set by the same reasoning. For example, choose an interior lattice-approximable point \(\alpha_0\), \(M>0\), and integer vectors \(a_N/N^2\to\alpha_0\). The polynomial

\[
P_N(z)=1+\lfloor e^{MN^2}\rfloor z^{a_N}
\]

has both local rates equal to \(M\) at \(\alpha_0\) and zero at every other interior point. Its high coefficient lies in every fixed window around \(\alpha_0\) for all sufficiently large ranks. Thus this example preserves the specified order of limits and has an upward spike invisible to dense-set upper bounds. These polynomials are an example about the inference, not the SYM index.

## Canonical erasure of dressing

Write

\[
C=\{\alpha:\alpha_i\geq0,\ \alpha_i+\alpha_4\geq0,\ i=1,2,3\},\qquad
K=\operatorname{int}C^*.
\]

For \(\beta\in K\), define the gravitational canonical pressure

\[
F_S(\beta)=\sup_{\alpha\in C}\{S(\alpha)-\beta\cdot\alpha\}.
\tag{3}
\]

Here \(S\) extends by zero to \(\partial C\). This extension is continuous: a feasible positive-entropy core has every cross pair \(q_i+j_a>0\), whereas a boundary index charge forces one such cross pair to vanish; local compactness of feasible cores then makes every limiting boundary entropy zero. The origin belongs to the closure of the core sheet. The sharp physical-grading bound in [entropy-bound.md](entropy-bound.md) gives

\[
0\leq S(\alpha)\leq C_0 h(\alpha)^{2/3},\qquad
h(\alpha)=2(\alpha_1+\alpha_2+\alpha_3)+3\alpha_4,
\tag{4}
\]

for some finite \(C_0\). Hence (3) is finite for every \(\beta\in K\).

Directly from the definition of dressing,

\[
\boxed{
F_S(\beta)
=\sup_{b\in\overline B}\{s_{\rm BH}(b)-\beta\cdot\pi(b)\}.
}
\tag{5}
\]

For one inequality, write \(\alpha=\pi(b)+c\) with \(c\in C\), so \(\beta\cdot c\geq0\), then take both suprema. For the reverse, \(b\) itself is feasible at \(\pi(b)\). The statement remains true for a boundary dual potential whenever either side is finite. Thus the complete family of canonical pressures erases the dressing maximization, not just the flat derivative at one plateau point.

The result concerns the positive Laplace transform of an entropy profile. It is not an assertion that the signed grand-canonical index has pressure (3).

## An open dressed region invisible to every canonical potential

The preceding erasure can be strengthened to genuine nonuniqueness of a continuous entropy profile. Let

\[
\alpha_0=(5,3,3,0),\qquad
\gamma_0=(4,3,3,0),\qquad
S_0=\frac{\pi\sqrt{15}}2.
\]

The exact geometric plateau in [geometry.md](geometry.md) gives

\[
S(a,3,3,0)=S_0\quad(a\geq4),
\]

with unique maximizing core

\[
b_*=(7/4,3/4,3/4,9/4,9/4),\qquad \pi(b_*)=\gamma_0.
\tag{6}
\]

Let \(G\) be the finite symmetry group generated by the three electric-charge permutations and spin interchange. The latter induces

\[
T(u_1,u_2,u_3,v)=(u_1+v,u_2+v,u_3+v,-v).
\tag{7}
\]

The orbits \(G\alpha_0\) and \(G\gamma_0\) are disjoint. There exists a relatively compact, \(G\)-invariant open neighborhood \(V\) of \(G\alpha_0\) such that every entropy-maximizing core at any \(\alpha\in V\) has projection outside \(\overline V\). To prove this, use local compactness of feasible cores and uniqueness at each point of \(G\alpha_0\): otherwise a sequence of maximizers approaching one of those points would have a convergent subsequence whose limit contradicts (6). Shrink the finitely many neighborhoods to separate the two finite orbits.

Choose a continuous \(G\)-invariant bump \(0\leq\phi\leq1\), supported inside \(V\), with \(\phi(\alpha_0)=1\), and fix \(0<\eta<1\). Define

\[
\widetilde S(\alpha)=(1-\eta\phi(\alpha))S(\alpha).
\tag{8}
\]

This is continuous and obeys the same support, symmetry, nonnegativity, boundary behavior, small-charge asymptotic, and large-charge bound as \(S\). It agrees with \(S\) outside an open dressed region, but

\[
\widetilde S(\alpha_0)=(1-\eta)S_0<S_0.
\]

Nevertheless,

\[
\boxed{F_{\widetilde S}(\beta)=F_S(\beta)\quad\text{for every }\beta\in K.}
\tag{9}
\]

For a point \(\alpha\in V\), take a maximizing core and put \(\gamma=\pi(b)\). Then \(\gamma\notin\overline V\), \(\alpha-\gamma\in C\), and

\[
S(\gamma)=S(\alpha)=s_{\rm BH}(b).
\]

The equality follows because the core is feasible at \(\gamma\), while adding a vector in \(C\) can only increase the dressing maximum. Therefore

\[
\widetilde S(\gamma)-\beta\cdot\gamma
=S(\alpha)-\beta\cdot\alpha+\beta\cdot(\alpha-\gamma)
\geq S(\alpha)-\beta\cdot\alpha.
\]

Every candidate removed or reduced inside \(V\) is dominated by an unchanged point outside \(V\). This proves the nontrivial inequality in (9); the other follows from \(\widetilde S\leq S\).

Thus even exact knowledge of all convergent positive-radius canonical pressures, all exact symmetries, and the entropy throughout the complement of one open dressed region does not determine the entropy inside that region. The missing information is local microcanonical information, rather than another canonical branch selection.

## Integer holomorphic realization

The ambiguity in (9) is realizable by honest integer coefficient arrays with all-rank window limits. It is not merely a formal ambiguity of Legendre transforms.

Let \(s\) be either \(S\) or \(\widetilde S\), set \(n=N^2\), and define on \(C\cap\mathbb Z^4\)

\[
d_N^{(s)}(a)=\left\lfloor\exp\{n s(a/n)\}\right\rfloor,
\tag{10}
\]

with zero coefficients outside \(C\). The associated series converges absolutely on every fugacity torus with \(\beta\in K\). Indeed \(\beta\cdot a\geq\kappa_\beta h(a)\), and (4) bounds the logarithm of (10) by \(C_0n^{1/3}h(a)^{2/3}\). The number of cone lattice points of physical grading at most \(j\) is \(O((j+1)^4)\), so exponential damping dominates the tail. The series is holomorphic in the same chamber as the index, with the same charge support and vacuum coefficient one.

At every \(\alpha\in\mathscr D\), continuity and lattice approximation give

\[
\lim_{\epsilon\downarrow0}\liminf_N\frac1n
\log\left(1+\sum_{W_{N,\epsilon}(\alpha)}|d_N^{(s)}(a)|\right)
=\lim_{\epsilon\downarrow0}\limsup_N\frac1n
\log\left(1+\sum_{W_{N,\epsilon}(\alpha)}|d_N^{(s)}(a)|\right)
=s(\alpha).
\tag{11}
\]

The proof is the usual local maximum bound, whose polynomial lattice factor is negligible, together with \(\log\lfloor e^x\rfloor=x+O(1)\) for \(x\geq0\). There is no selection of a rank subsequence.

For every finite \(p\geq1\), a compact-region Laplace argument plus the same uniform exponential tail estimate gives

\[
\lim_{N\to\infty}\frac1{pn}
\log\sum_a|d_N^{(s)}(a)|^p e^{-p\beta\cdot a}
=\sup_{\alpha\in C}\{s(\alpha)-\beta\cdot\alpha\}.
\tag{12}
\]

For \(p=2\), this is precisely the canonical squared-coefficient norm used in [envelope.md](envelope.md). For the positive arrays (10), the torus maximum of the generating series is its positive-real value, so its scaled maximum-modulus pressure also equals the \(p=1\) limit. The two families therefore share every pressure in (12), although they disagree by a fixed positive amount at \(\alpha_0\).

One may additionally prescribe any fixed-charge integer array \(k(a)\), compatible with the desired symmetry and vacuum, to both families. Choose integers \(m_N\to\infty\), with \(m_N\leq N\), slowly enough that

\[
\max_{h(a)\leq m_N}\log(1+|k(a)|)\leq N.
\]

Replace (10) by \(k(a)\) whenever \(h(a)\leq m_N\). This affects a subextensive charge region and contributes at most \(e^{o(n)}\) to every canonical norm. Thus (11) and (12) are unchanged, while each fixed charge eventually agrees with the prescribed array. If the prescribed data have signs, all within-coefficient signs are retained; subsequent canonical norms take absolute values only after the coefficients have been fixed. The construction can therefore match any already established stabilized finite-charge data without resolving the intensive-charge ambiguity.

These auxiliary families are not claimed to be gauge-theory indices. Their role is to prove that holomorphy, integrality, support, symmetry, fixed-charge stabilization, exact canonical pressures, and agreement away from an open dressed region do not by themselves imply the target. Any successful global propagation theorem must use a genuinely additional property of the exact gauge integral.

## Consequence

The new positive reduction is (2): a global upper bound plus dense lower bounds proves the universal statement, with no independent interface lower-bound calculation. The new obstruction is (9)–(12): complete convergent canonical information cannot fill an open dressed gap, even under the elementary structural constraints satisfied by the index. Neither result supplies the missing global upper bound or a lower bound in a genuinely dressed open region. The original proposition remains unresolved by this route.

A related result in [global-geometry-30.md](global-geometry-30.md) computes the full canonical concave envelope on the diagonal ray. It exceeds the comparison entropy at every \((a,a,a,0)\) with \(0<a<(3+\sqrt{33})/18\), even when all anisotropic potentials are allowed, and the strict gap persists on open neighborhoods. That note also proves that the complete integral linear automorphism group of the charge cone is precisely the already respected \(S_3\times S_2\).

One potentially decisive additional property would be monotonicity of the exact lower rate under dressing, \(s_-(\alpha+c)\geq s_-(\alpha)\) for \(c\in C\). Together with core lower bounds \(s_-(\pi b)\geq s_{\rm BH}(b)\), this would extend the lower bound to the full dressed domain by the defining supremum. The synthetic ambiguity (8) deliberately need not obey that monotonicity, so it identifies a possible missing input rather than excluding it. No such exact signed-index monotonicity is proved here: multiplying cohomology classes or embedding smaller gauge groups does not by itself preserve a signed Euler characteristic after cancellations.
