# Obstruction to a coefficient positivity anchor

Date: 2026-10-28. Status: exact finite-rank consequence of the pinned facet identity; analytic derivation awaiting independent review. This note rules out a global fugacity-phase removal of coefficient signs. It gives neither a finite-density lower bound nor a counterexample to the dressed entropy proposition.

## Exact negative ray

Write

\[
d_+=(0,0,0,1),\qquad d_-=(1,1,1,-1),
\]

and let \(e_i\), \(1\le i\le3\), be the electric coordinate vectors. For every integer rank \(N\ge2\),

\[
\boxed{
c_N(e_i+k d_+)=c_N(e_i+k d_-)=-1,
\qquad k\ge1.
}
\tag{1}
\]

The proof uses the exact deformed-Schur facet identity recorded in [the old coefficient note](../../n4-sym-index-dressed-entropy/work/coefficient.md), read at the input-pinned commit `fa83ee2`. On the specialization \(x_1=t\), \(x_2=x_3=0\), \(p=v\), the physical relation gives \(q=0\) and

\[
f=\frac{t-v}{1-v}.
\]

Only the empty partition survives in that facet identity. Its U(N) version is therefore

\[
J_N(t,0;v)
=\frac{(v;v)_\infty}
{(t;t)_N(t^Nv;v)_\infty},
\qquad
J_1(t,0;v)=\frac{(v;v)_\infty}{(t;v)_\infty}.
\tag{2}
\]

Here \((a;v)_\infty=\prod_{m\ge0}(1-av^m)\). Dividing out the complete abelian factor gives the original SU(N) index exactly:

\[
\begin{aligned}
\mathcal I_N(t,0,0,v)
&=\frac{(t;v)_\infty}
{(t;t)_N(t^Nv;v)_\infty}\\
&=\frac1{\prod_{j=2}^N(1-t^j)}
\prod_{m\ge1}\frac{1-tv^m}{1-t^Nv^m}.
\end{aligned}
\tag{3}
\]

Since \(N\ge2\), every denominator in the last expression has no term linear in \(t\). Consequently

\[
[t]\mathcal I_N(t,0,0,v)
=-\sum_{m\ge1}v^m=-\frac{v}{1-v}.
\tag{4}
\]

Electric permutation symmetry proves the \(d_+\) assertion in (1). The exact \(p\leftrightarrow q\) symmetry acts on the four charges by

\[
(a_1,a_2,a_3,a_4)
\longmapsto
(a_1+a_4,a_2+a_4,a_3+a_4,-a_4).
\tag{5}
\]

It sends \(e_i+k d_+\) to \(e_i+k d_-\), proving the second assertion. No asymptotic limit, isolated rank, or additional U(1) factor is used.

## No global phase removal of signs

**Theorem.** For each \(N\ge2\), no character \(\chi:\mathbb Z^4\to U(1)\) makes

\[
\chi(a)c_N(a)\in\mathbb R_{\ge0}
\quad\text{for every }a\in\mathbb Z^4.
\tag{6}
\]

The same impossibility holds after any invertible integral change of the four charge coordinates. It also allows the character to depend arbitrarily on rank.

To prove this, put

\[
z_i=\chi(e_i),\qquad P=\chi(d_+),\qquad
Q=\chi(d_-)=\frac{z_1z_2z_3}{P}.
\tag{7}
\]

The negative coefficients in (1), for \(k=1,2\) and \(i=1,2,3\), force

\[
z_iP=-1,\qquad z_iP^2=-1.
\]

Division gives \(P=1\) and hence \(z_1=z_2=z_3=-1\). Thus the physical balance relation in (7) gives \(Q=-1\). But the one remaining coefficient \(c_N(e_1+d_-)=-1\) requires

\[
z_1Q=-1,
\]

whereas the already forced phases give \(z_1Q=1\). This contradiction proves the theorem using just seven exact coefficients.

A nonzero overall phase cannot fix the obstruction: the vacuum coefficient is one, so global nonnegativity already forces that phase to be one. Positive changes of fugacity radii do not affect the sign conditions. An integral coordinate change merely relabels the same lattice characters.

## Scope of the obstruction

The theorem excludes a direct conversion of the entire index into a generating function with nonnegative coefficients by choosing fugacity phases. In particular, there is no globally positive coefficient measure obtained by a fixed phase twist to which an ordinary positive-series lower-bound argument can be applied unchanged.

The negative rays lie on support facets. They are not intensive points in the claimed positive-entropy interior, and their magnitudes are one. They therefore have no bearing on the truth of the proposed interior entropy equality by themselves. A phase may still align a restricted window, several phases may still control a window norm, and positivity after the complete coefficient assembly may still be useful.

No actual finite-intensive-charge positive-pressure anchor was obtained here. The obstruction explains why a basic sign-removal shortcut cannot supply one; the complete localized norm or a complete saddle assembly remains necessary for the lower-bound routes under consideration.

## Source

The authoritative problem and source-pinning rule are [the input](../input/81-n4-sym-index-dressed-entropy.md) and [its source record](../input/README.md). Equation (2) is inherited from the pinned old facet identity, which cites the deformed Schur index formula of Hatsuda, arXiv:2503.03952v1, equation (24). Equations (3)–(7) and the seven-coefficient obstruction are derived here. This note performs no numerical calculation, independent review, or modification of the old unit.
