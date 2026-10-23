# Exact sign frustration

For every rank \(N\ge2\), no multiplicative phase character of the four-charge lattice makes every nonzero coefficient of the exact SU(\(N\)) index nonnegative. The obstruction uses five explicit negative coefficients and is independent of the black-hole comparison. It excludes a global restoration of coefficient positivity by rational or irrational fugacity rotation; it does not exclude positivity or dominance restricted to a macroscopic charge region.

## Exact derivative tower

Set \(x_2=x_3=0\), write \(t=x_1\) and \(p=y\), and retain the expansion chamber in the question. Because the exact support obeys \(a_2,a_3\ge0\), this substitution extracts the corresponding face without ambiguity. The single-letter function reduces to

\[
f(t,p)=\frac{t-p}{1-p}.
\]

The exact deformed Schur formula recorded in [the facet theorem](coefficient.md#facet-theorem), specialized to its second scalar fugacity zero, gives

\[
\mathcal I_N^U(t,0,0,p)
=\frac{(p;p)_\infty}{(t;t)_N(t^Np;p)_\infty}.
\tag{1}
\]

Here \((z;p)_\infty=\prod_{k\ge0}(1-zp^k)\). The underlying finite-rank identity is [Hatsuda, arXiv:2503.03952v1, equation (24)](https://arxiv.org/html/2503.03952v1#S2.SS2); the present specialization and deductions use the exact formula already established in this unit.

The abelian factor is

\[
\mathcal I_1^U(t,0,0,p)
=\operatorname{PE}\!\left[\frac{t-p}{1-p}\right]
=\frac{(p;p)_\infty}{(t;p)_\infty}.
\]

Consequently the interacting index has the exact identity

\[
\boxed{
\mathcal I_N^{SU}(t,0,0,p)
=\frac{(t;p)_\infty}{(t;t)_N(t^Np;p)_\infty}.}
\tag{2}
\]

For every \(N\ge2\), the last factor has no term linear in \(t\). The numerator and remaining reciprocal factor give

\[
[t]\mathcal I_N^{SU}
=-\frac1{1-p}+1=-\frac p{1-p}.
\]

Permuting the three electric fugacities therefore proves the rank-uniform exact tower

\[
\boxed{c_N(e_i+ke_4)=-1\qquad
i\in\{1,2,3\},\quad k\ge1,\quad N\ge2.}
\tag{3}
\]

This is an identity of signed coefficients after the full gauge integral. In particular, it is not an inference from the existence of candidate derivative operators.

## Phase obstruction

Suppose phases \(\zeta_1,\ldots,\zeta_4\in U(1)\) made every coefficient of

\[
\mathcal I_N(\zeta_1x_1,\zeta_2x_2,\zeta_3x_3,\zeta_4y)
\]

real and nonnegative. Applying (3) at \(i=1\), \(k=1,2\) forces

\[
\zeta_1\zeta_4=-1,
\qquad \zeta_1\zeta_4^2=-1,
\]

and hence \(\zeta_4=1\), \(\zeta_1=-1\). Applying (3) at \(i=2,3\), \(k=1\), then forces \(\zeta_2=\zeta_3=-1\).

The exact \(p\leftrightarrow q\) symmetry sends \(e_1+e_4\) to \(u=(2,1,1,-1)\), so

\[
c_N(u)=-1.
\]

Its phase under the forced rotation is

\[
\zeta^u=\zeta_1^2\zeta_2\zeta_3\zeta_4^{-1}=1,
\]

leaving a negative coefficient. This contradiction proves the assertion for every allowed rank.

Equivalently, let \(v_i=e_i+e_4\) and \(w_1=e_1+2e_4\). The five negative coefficients at \(v_1,v_2,v_3,w_1,u\) obey the lattice relation

\[
u=7v_1+v_2+v_3-5w_1.
\tag{4}
\]

A character taking value \(-1\) on the four vectors on the right would take value \((-1)^{7+1+1-5}=1\) on \(u\), whereas positivity requires \(-1\). Equation (4) is a finite exact certificate of the sign obstruction. It holds even if the phase character is allowed to depend on rank.

## Entropy implication and limit

Together with [exact support aperiodicity](exact-support-lattice-30.md), this distinguishes two potential mechanisms. The exact support is not confined to any proper charge sublattice, and its signs are not the values of a single lattice character times nonnegative weights. Thus neither a global congruence selection rule nor one global fugacity rotation converts the stated problem into a positive coefficient count.

The certificate is at bounded physical grading and does not establish exponential cancellation in any fixed interior \(N^2\)-scale window. The derivative tower itself has coefficient magnitude one and lies on a support face. It therefore supplies neither a counterexample nor a lower bound for the boxed entropy statement. An eventual sign rule on a particular macroscopic region remains possible, as does a method that proves the required envelope without global coefficient positivity.
