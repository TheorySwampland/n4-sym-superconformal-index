# Supercharge homotopy and the long-sector seed

A positive supercharge gap controls a state-space homotopy, but it does not turn protected chiral-ring norms into a bound for the full local cubic. The obstruction can be written directly in the actual radial superconformal algebra: between long superconformal primaries, the homotopy reproduces the same unknown three-point coefficient through normalized superdescendants. A concrete SYM double-trace channel realizes the resonant positive-supercharge-energy block at leading large rank.

This is a precise failure of the proposed algebraic inference, not a counterexample to an all-state energy bound for $O_3$. No generic finite-dimensional countermodel is used.

## The positive operator and its homotopy

Choose an $\mathcal N=1$ subalgebra and a nilpotent Poincaré supercharge $q$ annihilating the charged chiral primary $\mathcal C_3$. Its radial adjoint is a special supercharge. Normalize

\[
H_q=\{q,q^\dagger\}\geq0,
\qquad \Pi=\mathbf1_{\{0\}}(H_q).
\tag{1}
\]

For a standard spin component, $H_q$ is the combination $D-\tfrac32r-2\bar J_3$, with normalization absorbed into $q$. It commutes with $D$. The kernel of one such charge can contain more states than the one-polarization half-BPS ring. To give the proposed route its strongest premise, suppose even the entire compressed map $\Pi T\Pi$ were known; the obstruction below would remain.

Grant a positive complement gap

\[
H_q\geq\delta(1-\Pi),\qquad\delta>0,
\]

and define

\[
G=H_q^{-1}(1-\Pi),
\qquad h=q^\dagger G.
\]

The standard Hodge identities give

\[
\{q,h\}=1-\Pi,
\qquad\|h\|\leq\delta^{-1/2}.
\tag{2}
\]

The norm bound follows from $h^\dagger h=Gqq^\dagger G\leq G$. All field identities below can be read as quadratic-form identities between finite conformal-energy projections on a common field domain. They do not assume the desired uniform point-field norm in advance.

For an even $q$-closed operator or field form, $[q,T]=0$, one obtains the exact operator homotopy

\[
\boxed{
T-\Pi T\Pi=\{q,\,hT+\Pi Th\}.
}
\tag{3}
\]

Indeed, $\{q,hT\}=(1-\Pi)T$, while $\{q,\Pi Th\}=\Pi T(1-\Pi)$. Equation (3) shows that the omitted map is cohomologically exact. It does not bound its physical norm by the cohomology map: its primitive still contains $T$.

Between energy projections, using $\|qP_E\|\lesssim\sqrt{E+1}$ and (2) gives factors of order $\sqrt{E/\delta}$ multiplying norms of $T$ in shifted energy blocks. There is no independently bounded remainder. The homotopy is not an induction that lowers every occurrence of the unknown map.

## The exact loop between long primaries

Let $|A\rangle$ and $|B\rangle$ be normalized superconformal primary states in long multiplets. They obey

\[
q^\dagger|A\rangle=q^\dagger|B\rangle=0,
\qquad
H_q|A\rangle=h_A|A\rangle,
\qquad
H_q|B\rangle=h_B|B\rangle,
\qquad h_A,h_B>0.
\]

Their nonnull normalized descendants are

\[
|A_q\rangle=\frac{q|A\rangle}{\sqrt{h_A}},
\qquad
|B_q\rangle=\frac{q|B\rangle}{\sqrt{h_B}}.
\]

For $a_{BA}=\langle B|T|A\rangle$, $q$ closure gives

\[
\begin{aligned}
\langle qB|T|qA\rangle
&=\langle B|q^\dagger qT|A\rangle\\
&=h_B\langle B|T|A\rangle,
\end{aligned}
\]

where the term with $qq^\dagger$ vanishes on the bra. Therefore

\[
\boxed{
\langle B_q|T|A_q\rangle
=\sqrt{\frac{h_B}{h_A}}\,a_{BA}.
}
\tag{4}
\]

Applying the homotopy to the primary matrix element gives

\[
a_{BA}=h_B^{-1}\langle qB|T|qA\rangle=a_{BA}.
\tag{5}
\]

This is the actual superconformal primary-to-descendant Ward relation. A positive gap removes small denominators but does not remove the independent seed $a_{BA}$. When $h_A=h_B$, the normalized descendant amplitude equals the primary amplitude exactly. Iterating supercharges within a positive-$H_q$ multiplet never turns it into a state in $\ker H_q$.

The same issue appears if one tries to invert a commutator with the positive operator:

\[
[H_q,T]=\{q,[q^\dagger,T]\}.
\tag{6}
\]

Between $H_q$ eigenspaces the denominator is $h_B-h_A$, not $h_A+h_B$ or the gap from zero. A strictly positive gap above the BPS sector does not control equal positive-energy blocks.

## A concrete SYM resonant sector

Let $K$ be the normalized Konishi primary and $\mathcal C_3$ the normalized charged half-BPS cubic. In the strict planar limit at fixed 't Hooft coupling, consider the lowest scalar double-trace primary

\[
L=[K\mathcal C_3]_{0,0}.
\]

Large-rank factorization gives

\[
\Delta_L=\Delta_K+3,
\qquad r_L=r_{\mathcal C_3}=2,
\qquad
C_{L^\dagger\mathcal C_3K}=1
\tag{7}
\]

in unit normalization. The last equality follows directly by contracting the normalized $K$ two-point function with the normalized cubic two-point function in the product state. The general order-one single/single/double-trace coefficient is discussed in [Fitzpatrick et al., Eq. (1.11)](https://arxiv.org/html/1803.10793v2#S1).

Both external primaries are long, and both have

\[
h_L=\Delta_L-\frac32r_L=\Delta_K=h_K>0.
\tag{8}
\]

Thus the chiral cubic acts nontrivially within a positive-$H_q$ sector that the cohomology projection does not see. Equations (4)–(5) return this order-one matrix element through descendants without suppression. At finite rank, mixing and anomalous dimensions require separate treatment; no exact finite-$N$ resonance or uniform planar expansion along $\lambda_N=\sqrt N$ is asserted. The exact Ward loop (4) itself does not depend on taking a planar limit.

At finite rank the corresponding long-primary coefficients are dynamical three-point data. Supersymmetry relates their descendants but does not identify their values with the chiral-ring coefficients. A bound on those seeds, including their multiplicity matrices at increasing energy, would be new input beyond (1)–(3).

## A gap cannot be assumed uniformly in coupling

There is a separate, actual SYM warning about the gap premise. Write the Konishi dimension as $\Delta_K=2+\gamma_K$. Its nonnull interacting chiral descendant $\overline Q^{,2}K$ has

\[
(\Delta,r,\bar J_3)=(3+\gamma_K,2,0),
\qquad H_q=\gamma_K>0.
\tag{9}
\]

It becomes null at the free shortening point. The renormalized descendant and its mixing with protected operators are analyzed in [Eden et al., section 2.1](https://arxiv.org/html/hep-th/0501077#S2.SS1). Since $\gamma_K\to0$ at weak coupling, no positive lower gap uniform over the conformal manifold follows from the superalgebra.

This does not establish gaplessness at any one fixed interacting rank and coupling. Nor does it estimate a gap along the particular growing-coupling sequence in problem 117. The primary loop above shows that even granting such a gap would not close the norm estimate.

## Origin multiplication versus a physical point field

At the flat radial origin, the chiral primary is also annihilated by the special supercharges. Chiral-ring multiplication there has a protected cohomological interpretation. That insertion is not the finite-cylinder-time point operator appearing in the midpoint filter.

For the physical point field, special supersymmetry has position-dependent terms. In a scalar-to-scalar primary matrix element the $H_q$ transfer of the charge-three field is

\[
h_B-h_A=\Delta_B-\Delta_A-3.
\tag{10}
\]

For general angular components one must also include the rotation term in (1). The conformal-energy-transfer-three component is therefore neutral with respect to $H_q$ in scalar blocks at every positive $H_q$, not just in its kernel. Replacing the physical field by origin multiplication would remove precisely the blocks at issue.

The conclusion is limited but definite: a positive supercharge gap and exact closure supply a bounded state homotopy and descendant Ward factors. They do not bound the off-BPS point-field map from its protected compression. The missing quantity remains the matrix of long-primary three-point seeds; the homotopy cannot eliminate it by itself.
