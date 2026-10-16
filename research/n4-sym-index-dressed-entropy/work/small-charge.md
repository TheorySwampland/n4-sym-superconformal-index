# Small-charge asymptotic of the geometric comparison

This note proves an asymptotic of the fixed gravitational variational problem in [the input](../input/81-n4-sym-index-dressed-entropy.md). It concerns the prescribed right-hand side only; no index asymptotic is inferred. The reduction to six linear constraints is also recorded in [geometry.md](geometry.md).

## Result

Fix \(v\in\mathscr D\), and define

\[
m_i=\min(v_i,v_i+v_4)>0,\qquad i=1,2,3.
\]

Then, as \(\lambda\downarrow0\),

\[
\widehat s_{\rm dress}(\lambda v)
=2\pi\sqrt{2m_1m_2m_3}\,\lambda^{3/2}+O_v(\lambda^2).\tag{1}
\]

The error bound is uniform when \(v\) stays in a compact subset of \(\mathscr D\). This is an asymptotic within the geometric problem, separate from the large-rank limit in the question.

## Uniform bound on the feasible core

Feasibility of a core \(b=(q_1,q_2,q_3,j_1,j_2)\) at \(\alpha=\lambda v\) is equivalent to

\[
0\leq q_i+j_2\leq\lambda v_i,\qquad
0\leq q_i+j_1\leq\lambda(v_i+v_4),\tag{2}
\]

in addition to membership in \(\overline B\). Put \(M=\max_i\{v_i,v_i+v_4\}\). Pairwise nonnegativity gives \(\max_i q_i\geq0\) and \(\max(j_1,j_2)\geq0\). Equation (2) therefore bounds every \(q_i\) and \(j_k\) above by \(\lambda M\). Pairwise nonnegativity then bounds every coordinate below by \(-\lambda M\). In particular every feasible core satisfies

\[
|b_\ell|\leq\lambda M.\tag{3}
\]

This also gives a direct proof of compactness of the feasible core set at any fixed \(\alpha\in C\).

## Upper bound

Write

\[
S=q_1+q_2+q_3,\quad K=q_1q_2+q_1q_3+q_2q_3,\quad R=q_1q_2q_3,
\quad L=j_1+j_2,\quad H=S+\tfrac12.
\]

At sufficiently small \(\lambda\), (3) implies \(H\geq1/4\). On the closed sheet,

\[
A=K-\tfrac12L\geq0,\qquad P=R+\tfrac12j_1j_2=HA\geq0.
\]

Since \(L\geq0\), it follows that

\[
0\leq L\leq2K\leq6\lambda^2M^2,\qquad
j_1j_2\leq\frac{L^2}{4}=O_v(\lambda^4).
\tag{4}
\]

Furthermore \(j_1j_2=2(P-R)\geq-2R\geq-2\lambda^3M^3\), so

\[
(j_1-j_2)^2=L^2-4j_1j_2=O_v(\lambda^3),\qquad
j_k=O_v(\lambda^{3/2}).\tag{5}
\]

Combining (2) and (5) gives \(q_i\leq\lambda m_i+O_v(\lambda^{3/2})\). If all \(q_i\geq0\), this bounds their product by

\[
R\leq\lambda^3m_1m_2m_3+O_v(\lambda^{7/2}).
\]

If one is negative, the other two are nonnegative by the pairwise inequalities, so \(R\leq0\) and the same upper bound still holds. Two negative electric charges are impossible. Thus, using \(H^{-1}=2+O_v(\lambda)\) and (4),

\[
A=\frac{R+\tfrac12j_1j_2}{H}
\leq2\lambda^3m_1m_2m_3+O_v(\lambda^{7/2}).\tag{6}
\]

The entropy upper bound in (1) follows by taking a square root.

## Matching feasible family

Choose a fixed constant \(C_0>m_1m_2+m_1m_3+m_2m_3\), and set

\[
q_i=\lambda m_i-C_0\lambda^2.
\]

For sufficiently small positive \(\lambda\), all \(q_i\) are positive. With \(S,K,R,H\) defined above, take equal angular momenta

\[
j_1=j_2=j=-H+\sqrt{H^2+2HK-2R}.
\tag{7}
\]

This root solves \(R+\tfrac12j^2=H(K-j)\). Expansion gives

\[
j=K-2R+O_v(\lambda^4)
=\lambda^2(m_1m_2+m_1m_3+m_2m_3)+O_v(\lambda^3)>0.
\]

Hence \(q_i+j\leq\lambda m_i\) for small \(\lambda\), establishing (2). All five core charges are positive, \(H>0\), and

\[
A=\frac{R+\tfrac12j^2}{H}
=2\lambda^3m_1m_2m_3+O_v(\lambda^4)>0.
\]

Thus these are genuine points of \(B\), not merely extraneous solutions of its polynomial equation, and their entropy matches the leading upper bound. This proves (1).

## Nonconcavity and its consequence

The comparison entropy is not a concave function on \(\mathscr D\). For fixed \(v\in\mathscr D\), put \(c=2\pi\sqrt{2m_1m_2m_3}>0\). Equation (1) implies

\[
\frac{\widehat s_{\rm dress}(\lambda v)+\widehat s_{\rm dress}(3\lambda v)}2
-\widehat s_{\rm dress}(2\lambda v)
=c\lambda^{3/2}\left(\frac{1+3^{3/2}}2-2^{3/2}\right)+O_v(\lambda^2)>0
\]

for sufficiently small \(\lambda>0\). All three arguments are in the interior domain.

In particular, computing only a global canonical pressure and taking its Legendre-Fenchel transform cannot reproduce the proposed entropy everywhere: that transform is concave. The exact positive-pressure criterion in [envelope.md](envelope.md) can establish rates at exposed points, but some additional localization or microcanonical input is indispensable for the full proposition. The Gaussian localization in that note retains nonconcave information.

This is a rigorous obstruction to a proof strategy, not a counterexample to the proposed index equality: local coefficient envelopes of general generating functions need not be concave.
