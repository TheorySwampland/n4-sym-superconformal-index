# Balanced Pieri parameter regularity

Date: 2026-10-23. A finite-flat model for the parameter ring of a current Pieri path has a regular bath-balancing sequence at every nonresonant loop twist. The proof reduces the zero set to finitely many linear systems on alternating paths and cycles. This commutative-algebra statement is complete. The companion [equivariant Pieri argument](ward-native-equivariant-pieri-32.md) supplies the parameter-module identification needed for its application to the full one-flavor source; a character identity alone would not supply that identification. No shifted quantum-plane complete-intersection assumption is used.

## Parameter ring

Fix $N\ge1$. For a partition $\alpha$ of length at most $N$, set

$$
d_j(\alpha)=\alpha_j-\alpha_{j+1}\quad(1\le j\le N),
\qquad \alpha_{N+1}=0.
$$

Let

$$
A_\alpha=\mathbb C[e_{j,s}:1\le j\le N,\ 1\le s\le d_j(\alpha)],
\qquad \deg e_{j,s}=s,
\tag{1}
$$

and associate to color $j$ the monic polynomial

$$
P_j^\alpha(T)=T^{d_j(\alpha)}-e_{j,1}T^{d_j(\alpha)-1}+\cdots+(-1)^{d_j(\alpha)}e_{j,d_j(\alpha)}.
\tag{2}
$$

The roots of $P_j^\alpha$ are regarded as evaluation coordinates of columns of height $j$. In particular $\dim A_\alpha=\alpha_1$. Color $N$ is retained; it records the determinant parameter.

Suppose $\beta=\alpha+\mathbf1_i$ is a legal one-box addition. Define

$$
B_{\alpha\beta}=A_\beta[z]/\bigl(P_i^\beta(z)\bigr),\qquad \deg z=1.
\tag{3}
$$

This is finite free over $A_\beta$ of rank $d_i(\beta)=d_i(\alpha)+1$. Its homogeneous basis can be taken to be $1,z,\ldots,z^{d_i(\alpha)}$. The old parameter algebra $A_\alpha$ acts by

$$
P_i^\alpha(T)=\frac{P_i^\beta(T)}{T-z},\qquad
P_{i-1}^\alpha(T)=(T-z)P_{i-1}^\beta(T)\quad(i>1),
\tag{4}
$$

with all other color polynomials unchanged. The monic division in (4) is exact because $P_i^\beta(z)=0$. For $i=1$, there is no second equation: the operation creates a column of height one. For $i>1$, the operation raises one existing column from height $i-1$ to height $i$, retaining its evaluation coordinate.

For a legal path

$$
\pi:\quad\lambda=\alpha^{(0)}\nearrow\alpha^{(1)}\nearrow\cdots\nearrow\alpha^{(r)}=\mu,
$$

put

$$
B_\pi=
B_{\alpha^{(0)}\alpha^{(1)}}\otimes_{A_{\alpha^{(1)}}}
\cdots\otimes_{A_{\alpha^{(r-1)}}}
B_{\alpha^{(r-1)}\alpha^{(r)}}.
\tag{5}
$$

Repeated use of the freeness in (3) shows that $B_\pi$ is finite free over $A_\mu$. It also carries the old parameter map $A_\lambda\to B_\pi$. Set-theoretically, its points are final colored root lists together with a history specifying which column was created or raised at every step. Every initial column persists as a distinct column in the final list, even when two numerical root coordinates coincide.

## Paired final parameter

Let $\pi,\rho$ be two paths of length $r$ from the same $\lambda$ to the same $\mu$. Choose $a\in\mathbb C^\times$. Introduce a polynomial ring $Q_{\mu,a}$ with one root multiset for every final color $j<N$, and two independent root multisets for final color $N$. Thus

$$
\dim Q_{\mu,a}=\sum_{j<N}d_j(\mu)+2d_N(\mu)=\mu_1+\mu_N.
\tag{6}
$$

There are two maps $A_\mu\rightrightarrows Q_{\mu,a}$. For $j<N$, the left and right elementary symmetric functions satisfy

$$
e^L_{j,s}=a^s e^R_{j,s}.
\tag{7}
$$

For color $N$, their images are the two independent lists. The latter choice is essential for the special-linear positive-current problem: determinant parameters are not paired by a positive central current.

Define

$$
R_{\pi,\rho,a}
=B_\pi\otimes_{A_\mu,L}Q_{\mu,a}\otimes_{A_\mu,R}B_\rho.
\tag{8}
$$

The freeness of $B_\pi$ and $B_\rho$ makes this ring finite free over $Q_{\mu,a}$. In particular it is Cohen–Macaulay and equidimensional of dimension $\mu_1+\mu_N$.

The bath-balancing sequence consists of

$$
f_{j,s}=e^{\lambda,L}_{j,s}-e^{\lambda,R}_{j,s},
\qquad 1\le j\le N,\quad 1\le s\le d_j(\lambda).
\tag{9}
$$

There are $\lambda_1$ such homogeneous elements. The old coefficients in (9) are pulled back through the two path maps in (5), rather than identified with a chosen subset of the final coefficients without recording the path.

## Regularity theorem

**Proposition.** Assume

$$
a^\ell\ne1\qquad(1\le\ell\le\lambda_1).
\tag{10}
$$

Then the sequence (9) is regular in $R_{\pi,\rho,a}$, and

$$
\dim R_{\pi,\rho,a}/(f_{j,s})
=\mu_1+\mu_N-\lambda_1.
\tag{11}
$$

**Proof.** Pass to ordered root coordinates for the two final lists. There are $2\mu_1$ labeled final columns, with one coordinate at each vertex. There are finitely many choices of column histories realizing the paths $\pi,\rho$. For any such histories, equality (7) is equivalent, set-theoretically, to choosing a permutation matching the left and right roots of each final color $j<N$ and imposing

$$
x_v^L=a x_w^R
\tag{12}
$$

on each matched pair. There are $\mu_1-\mu_N$ final edges. No final edge is attached to a determinant column.

For the fixed histories, equality of the old polynomials in (9) is equivalent to choosing permutations matching the initial left and right columns of each color and imposing

$$
x_v^L=x_w^R.
\tag{13}
$$

There are exactly $\lambda_1$ bath edges. Every initial column has a unique final descendant, so a vertex belongs to at most one bath edge. Likewise it belongs to at most one final edge.

The resulting bipartite multigraph therefore has only paths, isolated vertices, and alternating cycles. On a path, the equations determine every coordinate from one free coordinate. On a cycle with $\ell$ edges of each type, going once around the cycle gives $x=a^\ell x$. Assumption (10) forces all coordinates on that cycle to be zero. The two-edge cycle is included in this statement. Thus every edge gives an independent linear equation, and the solution space has dimension

$$
2\mu_1-\bigl((\mu_1-\mu_N)+\lambda_1\bigr)
=\mu_1+\mu_N-\lambda_1.
\tag{14}
$$

These finitely many linear spaces cover the zero set of (9) after passing to ordered roots. This passage preserves the required dimension: every ordered root is integral over the corresponding elementary symmetric coefficients, and the incidence variables in (3) are roots of monic polynomials. Each chosen-history map is consequently finite onto its image. Conversely every complex point has an ordering and matching of its root multisets, including repeated roots, and therefore occurs in one of the listed images. The zero set is nonempty, since every coordinate can be set to zero. Hence its dimension is exactly (14).

The ring (8) is Cohen–Macaulay, and (9) has as many generators as its height, namely $\lambda_1$. The complete-intersection height criterion proves that (9) is a regular sequence. Nilpotents in an incidence fiber do not affect the dimension argument or this criterion. $\square$

## Current-algebra application

The precise representation-theoretic input used with this proposition is the following [equivariant Pieri statement](ward-native-equivariant-pieri-32.md):

> The canonical global Weyl filtration of $W(\alpha)\otimes V[z]$ has, at $\beta=\alpha+\mathbf1_i$, the section $W(\beta)\otimes_{A_\beta}B_{\alpha\beta}$ as a module for both the current algebra and the commuting old parameter algebra $A_\alpha$ and external coordinate $z$.

The existence of a global Weyl filtration and its graded multiplicity $[d_i(\alpha)+1]_h$ is weaker than this statement. The companion proof identifies the commuting parameter actions as (4). It first localizes the quotient by the top canonical trace over the old parameter algebra, using disjoint-support cyclicity and Nakayama's lemma. This excludes spurious internal-collision contributions in lower sections. A generic characteristic-polynomial calculation and a graded cyclicity argument then identify the complete incidence module, including its repeated-root fibers.

Iterating this equivariant statement yields the rings (5) as the parameter multiplicity objects for a free source. Filter the positive and negative source sides separately, rescaling the negative source coordinates so that its entire side has the uniform loop twist $a$. The [global Weyl pair lemma](ward-native-pure-current-source-31.md) makes their unbalanced current homology vanish in positive degrees. Their degree-zero groups have a filtration by (8): only equal final partitions survive, because the two total polynomial degrees are equal; the two determinant parameter lists remain independent.

The proposition makes the bath-balancing Koszul complex exact in positive degrees on every associated section. A second filtered argument gives the same statement before taking the associated graded. Since the unbalanced global Weyl modules are free over their two parameter algebras, the bath relations are also regular on the original coefficient module. The double complex formed from its relative current complex and the bath-balancing Koszul complex therefore identifies the balanced current homology with that exact degree-zero quotient.

This proves positive-current concentration for every current-Howe section with every free source under (10), and then for

$$
\operatorname{Sym}^k\!\bigl(\operatorname{End}V[t]\bigr)\otimes E_r,
\qquad
Tt^m\cdot(Xt^n)=(TX-a^mXT)t^{m+n},
$$

using [Feigin–Khoroshkin–Makedonskyi, Theorem 3.2](https://arxiv.org/pdf/1906.03290#page=15). All filtrations used here are finite in each graded component. This is a one-flavor implication. It does not establish concentration of the coupled two-flavor quantum-plane Koszul/current complex, and it does not replace that complex by an underived shifted relation ring.
