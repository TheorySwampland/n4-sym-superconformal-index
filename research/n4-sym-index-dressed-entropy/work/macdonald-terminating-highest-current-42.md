# Complete highest current on the terminating slice

Date: 2026-10-25. Batch 42, starting from baseline \(\texttt{7e217b7}\). This note proves the complete highest normal current, with arbitrary finite insertions, on the terminating slice \(u=p^{a+1}\). The proof retains the constant-term expansion from the defining chamber and controls every connected contact through a finite directed-flow denominator. It upgrades the paired-alphabet integrand identity in the [preceding slice note](macdonald-terminating-source-slice-41.md) to a statement about the full meromorphically continued current.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. This is an analytic argument; no numerical computation is used. The highest-current theorem is proved below and remains subject to independent review. Its conclusion is restricted to this scalar slice and to the highest normal coefficient.

## Statement

Fix an integer \(a\geq 0\), \(0<|p|<1\), and

\[
u=p^{a+1},\qquad t=-p^{-a}s,\qquad h=1-s^2,
\qquad A=a(a+1).
\tag{1}
\]

The branch near the wall has \(s\to 1\). Set

\[
K_{a,s}(r)=\prod_{k=0}^{a}\frac{1-p^kr}{1+sp^{-k}r},
\qquad
c_a(s)=\frac{(p;p)_a}{\prod_{k=0}^{a}(1+sp^{-k})}.
\tag{2}
\]

For a symmetric Laurent polynomial \(F(Z_1,\ldots,Z_N)\), define

\[
\mathcal I_{N,a}[F](s)
=\frac{c_a(s)^N}{N!}\operatorname{CT}_{\mathrm{phys}}
F(Z)\prod_{i\ne j}K_{a,s}(Z_i/Z_j).
\tag{3}
\]

Here \(\operatorname{CT}_{\mathrm{phys}}\) is the analytic continuation of the expansion initially defined by \(|s|<|p|^a\). It is not a newly chosen contour or expansion at \(s=1\).

Write \(m=\lfloor N/2\rfloor\). Then (3) has pole order at most \(m\) at \(h=0\). Its highest coefficient is

\[
\boxed{
\lim_{s\to1}h^m\mathcal I_{2m,a}[F](s)
=\frac{p^{2Am^2}}{2^m m!}
\operatorname{CT}_{y_1,\ldots,y_m}
F(y_1,-y_1,\ldots,y_m,-y_m)
}
\tag{4}
\]

and

\[
\boxed{
\lim_{s\to1}h^m\mathcal I_{2m+1,a}[F](s)
=\frac{c_a(1)p^{2Am(m+1)}}{2^m m!}
\operatorname{CT}_{y_1,\ldots,y_m,w}
F(y_1,-y_1,\ldots,y_m,-y_m,w).
}
\tag{5}
\]

For an insertion that is not symmetric, replace \(F\) on the right by its Weyl symmetrization. The left already equals its value on that symmetrization. For a finite Laurent polynomial whose coefficients are holomorphic in \(s\) near one, replace \(F\) on the right by \(F|_{s=1}\). These statements also hold coefficientwise for a formal source whose coefficient at every source degree is such a finite Laurent polynomial.

In particular, the complete highest current is supported on the antipodal paired alphabet, with one free singleton in odd rank, and has no derivative transverse to that alphabet. This includes all contact contributions present in the defining-chamber continuation.

## Directed-flow denominator

The algebraic fact that controls the continuation is as follows. Let \(G\) be a finite directed multigraph, allowing loops, with edge weights \(q_e\). For a fixed integral divergence vector \(b\), consider

\[
H_b(q)=\sum_{\substack{n\in\mathbb N^{E(G)}\\ Bn=b}}q^n,
\qquad q^n=\prod_e q_e^{n_e},
\tag{6}
\]

where \(B\) is the incidence matrix. Let \(\mathcal C(G)\) be the finite set of simple directed cycles, with a loop counted as a cycle of length one. For \(C\in\mathcal C(G)\), write \(c_C\) for its edge-incidence vector and \(q^C=q^{c_C}\). Then

\[
H_b(q)=\frac{P_b(q)}{\prod_{C\in\mathcal C(G)}(1-q^C)}
\tag{7}
\]

for a polynomial numerator \(P_b\). Cancellation is allowed; the assertion is a denominator bound, with each simple cycle occurring only once in the displayed denominator.

For completeness, let \(S_b=\{n\in\mathbb N^E:Bn=b\}\). Its componentwise minimal elements form a finite set by Dickson's lemma. Every \(n\in S_b\) dominates one of these minimal elements \(d\), and \(n-d\) is a nonnegative circulation. Removing a directed cycle repeatedly decomposes every nonnegative integral circulation into simple directed cycles.

Take the vector space \(M_b\) with one basis vector \(x^n\) for each \(n\in S_b\), inside the polynomial ring in the edge variables. Make it a module over

\[
R=\mathbb C[T_C:C\in\mathcal C(G)],
\qquad
T_Cx^n=x^{n+c_C}.
\tag{8}
\]

The minimal vectors \(x^d\) generate this module. Give \(R\) and \(M_b\) their edge multigrading, with \(\deg T_C=c_C\) and \(\deg x^n=n\). Every graded piece of \(M_b\) has dimension either zero or one, so its Hilbert series is exactly (6). Distinct cycle decompositions of the same flow do not create distinct basis elements. Their relations are automatically imposed in this module; no assumption that the cycle representation is faithful or free is made. The multigraded Hilbert–Serre formula for a finitely generated module over the polynomial ring (8) gives (7). All grading vectors are nonzero and have nonnegative entries, so the formal multigraded series and the ordinary positive total grading are well defined.

A Laurent monomial insertion in a constant term fixes such a divergence \(b\). A finite Laurent polynomial gives a finite sum of (6), hence obeys the same denominator bound. The series initially converges when all edge weights have sufficiently small modulus. Formula (7) gives its rational continuation from that chamber, without contour reassignment.

## Cauchy expansion

Separate the Hall–Littlewood factor as

\[
K_{a,s}(r)=\frac{1-r}{1+sr}\,Q_{a,s}(r),
\qquad
Q_{a,s}(r)=\prod_{k=1}^{a}\frac{1-p^kr}{1+sp^{-k}r},
\tag{9}
\]

and put

\[
V_{a,s}(Z)=\prod_{i\ne j}Q_{a,s}(Z_i/Z_j),
\qquad D_a(s)=c_a(s)(1+s).
\tag{10}
\]

The ordinary Cauchy determinant identity gives

\[
\frac{1}{(1+s)^N}
\prod_{i\ne j}\frac{1-Z_i/Z_j}{1+sZ_i/Z_j}
=(-s)^{-\binom N2}
\det\left[\frac{1}{1+sZ_i/Z_j}\right]_{i,j=1}^{N}.
\tag{11}
\]

Consequently,

\[
\mathcal I_{N,a}[F]
=\frac{D_a(s)^N(-s)^{-\binom N2}}{N!}
\sum_{\sigma\in S_N}\operatorname{sgn}(\sigma)
\operatorname{CT}_{\mathrm{phys}}
\left[
F V_{a,s}\prod_{i=1}^{N}\frac{1}{1+sZ_i/Z_{\sigma(i)}}
\right].
\tag{12}
\]

The identity is first used at nonzero \(s\) in the original chamber. The apparent power of \(s^{-1}\) is harmless near \(s=1\), which is the only point at issue.

For each permutation summand, draw its denominator graph. The edge \(i\to\sigma(i)\) has color zero and weight \(-s\). Every extra denominator in \(V_{a,s}\) is a directed edge with color \(k\in\{1,\ldots,a\}\) and weight \(-sp^{-k}\). The numerator of \(FV_{a,s}\) is a finite Laurent polynomial. A simple cycle of length \(\ell\) and total color \(K\) contributes the possible denominator

\[
1-(-s)^\ell p^{-K}.
\tag{13}
\]

At \(s=1\), a factor (13) can vanish only if \(K=0\) and \(\ell\) is even: for \(K>0\), the second term has modulus \(|p|^{-K}>1\). A zero-color cycle is precisely a cycle of \(\sigma\), since the color-zero graph is a disjoint union of permutation cycles. Thus the pole order of this entire continued constant term is at most the number of even cycles of \(\sigma\).

This proof already includes connected flows involving several permutation cycles and any number of positive-color edges. Such flows introduce no additional resonant simple-cycle denominator. No separate assumption about isolated pair centers or omission of a contact locus is used.

There are at most \(m=\lfloor N/2\rfloor\) even cycles. Equality occurs only when \(\sigma\) is a perfect matching in even rank, or a matching with one fixed point in odd rank. Therefore only those summands can contribute to (4) or (5).

## Pair contraction

It remains to evaluate the leading coefficient of a matching summand without changing the original chamber. For a single pair and every integer \(d\),

\[
(1-s^2)\operatorname{CT}_{r}
\frac{r^d}{(1+sr)(1+s/r)}
=(-s)^{|d|},\qquad |s|<1.
\tag{14}
\]

Thus the limiting pair functional sends \(r^d\) to \((-1)^d\). With a free anchor \(y\), it is precisely the restriction \((Z_i,Z_j)=(y,-y)\), followed by the constant term in \(y\). The product of \(m\) disjoint pairs gives the product of these restrictions. A fixed point contributes the independent factor \((1+s)^{-1}\).

To apply (14) to \(V_{a,s}\), first replace all its positive-color edge weights by independent variables \(q_e\) of sufficiently small modulus. The resulting rational insertion is holomorphic on an annulus around the gauge torus; its Fourier coefficients decay exponentially. Equation (14) and dominated convergence then prove

\[
\lim_{s\to1}h^m\operatorname{CT}
\left[
H_q(Z)\prod_{\{i,j\}\in M}
\frac{1}{(1+sZ_i/Z_j)(1+sZ_j/Z_i)}
\right]
=\operatorname{CT}_{y}H_q(Z_M(y)),
\tag{15}
\]

where \(M\) is the matching and \(Z_M(y)\) is its antipodal alphabet. A singleton variable and the factor \(1/2\) are added in odd rank. Here \(H_q\) includes the finite numerator of \(FV_{a,s}\), with \(s=1\) taken in coefficients after the limit.

Both sides of (15) are rational functions of the independent positive-color weights. On the left this follows from (7). After multiplication by \(h^m\), all possible resonant zero-color cycle factors have been removed. At

\[
q_e=-p^{-k_e},\qquad k_e\ge1,
\tag{16}
\]

every remaining denominator from (7) is nonzero by (13). The normalized constant term is therefore jointly regular near \(s=1\) and (16). The identity proved for small \(q_e\) consequently extends there by rational continuation. Specializing \(q_e=-sp^{-k_e}\) commutes with the limit.

For clarity, the right side also has a direct continuation from its small-weight chamber. After pairing, each positive-color edge becomes an anchor edge with a sign in its weight, or an anchor loop. Every anchor cycle contains at least one positive-color edge, so its specialized weight has modulus \(|p|^{-K}>1\). Its continued constant term is regular at (16). This rules out an ambiguity in the order of contraction and positive-color specialization.

Equation (15) therefore applies to the full physical continuation of the matching summand. It is an evaluation functional, with no derivatives of \(F\). All other permutation summands vanish after multiplication by \(h^m\).

## Scalar evaluation

Write \(Q_a=Q_{a,1}\) and \(D_a=D_a(1)\). Direct finite-product cancellation gives

\[
D_a^2Q_a(-1)^2=p^{2A}
\tag{17}
\]

and, as a rational identity in \(r\),

\[
Q_a(r)Q_a(-r)Q_a(r^{-1})Q_a(-r^{-1})=p^{2A}.
\tag{18}
\]

Indeed, for each \(k\ge1\), the factor in (18) equals

\[
\frac{(1-p^{2k}r^2)(1-p^{2k}/r^2)}
{(1-p^{-2k}r^2)(1-p^{-2k}/r^2)}=p^{4k}.
\]

An internal pair has factor \(Q_a(-1)^2\), one pair and one singleton have factor \(p^{2A}\), and two distinct pairs have factor \(p^{4A}\). Therefore, on an even paired alphabet,

\[
D_a^{2m}V_{a,1}(Z_M)=p^{2Am^2},
\tag{19}
\]

while on an odd paired alphabet with a singleton,

\[
\frac{D_a^{2m+1}}{2}V_{a,1}(Z_M,w)
=c_a(1)p^{2Am(m+1)}.
\tag{20}
\]

The factor \(1/2\) in (20) is the fixed-point denominator from (12). These cancellations are rational identities on the contracted alphabet, so apparent center-collision poles are removable in the full product. They also hold inside the continued anchor constant term: subtract the stated constant over the common finite denominator. Its finite Laurent numerator vanishes coefficientwise after specialization, while each monomial's continued flow functional is regular there by the positive-color cycle bound. Thus this step does not infer a continued constant term merely from a pointwise rational cancellation at a singular specialization.

There are \(N!/(2^m m!)\) relevant permutations in either parity. Each has sign \((-1)^m\). Also \(\binom{2m}{2}\equiv\binom{2m+1}{2}\equiv m\pmod2\), so its sign cancels the value of \((-s)^{-\binom N2}\) at the wall. Substituting (19) and (20) into (12), with the contraction (15), proves (4) and (5).

## Scope

The theorem proves an exact all-rank highest-current identity for every original finite insertion, including one of arbitrarily large prescribed degree. It does not first truncate or replace that insertion. It also proves that every symmetric Laurent polynomial vanishing on the relevant paired alphabet is annihilated by the complete highest current.

Coefficientwise insertion of the full transverse source is justified because every fixed source coefficient is a finite Laurent polynomial holomorphic at \(s=1\). A separate convergence or coefficient-norm argument would be needed to turn this coefficientwise statement into a uniform bound in source degree or rank. Lower normal coefficients can contain transverse derivatives and are not determined by (4)–(5). In particular, the actual scalar residue at a pole of order greater than one still requires those lower coefficients. The restriction \(u=p^{a+1}\) also does not control independent coefficients in the transverse scalar direction.
