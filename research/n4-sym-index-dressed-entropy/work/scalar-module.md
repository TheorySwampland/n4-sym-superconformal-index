# Scalar module and recurrence

At fixed three transverse index charges, the exact SU(N) index is rational in the remaining scalar fugacity, with one copy of the half-BPS denominator. A finite-degree numerator and recurrence follow from invariant theory. The bound obtained here becomes \(O(N^3)\) at the target transverse charge scale, so this theorem does not establish the \(O(N^2)\) scalar-dressing plateau.

## Statement

For \(\beta=(a_2,a_3,a_4)\), put \(H=a_2+a_3+a_4\), and define

\[
F_{N,\beta}(x)
=\sum_{k\geq0}c_N(k,a_2,a_3,a_4)x^k,
\qquad D_N(x)=\prod_{r=2}^N(1-x^r).
\]

Then

\[
F_{N,\beta}(x)=\frac{P_{N,\beta}(x)}{D_N(x)},
\qquad P_{N,\beta}(x)\in\mathbb Z[x],
\qquad \deg P_{N,\beta}\leq(N+1)H
\]

whenever \(H\geq0\); a zero numerator is permitted. If \(H<0\), the coefficient series vanishes. When \(H=0\), only \(\beta=0\) can occur, and \(P_{N,0}=1\). There is no extra denominator power.

The result applies to fixed integer transverse charges at every rank, including transverse charges that vary with \(N\). It does not assert that the numerator is positive.

## Covariant lemma

Let \(\mathfrak g=\mathfrak{sl}_N(\mathbb C)\), \(G=SL_N(\mathbb C)\), and

\[
R_N=\mathbb C[\mathfrak g]^G
=\mathbb C[\operatorname{tr}X^2,\ldots,\operatorname{tr}X^N].
\]

If \(V\) is a direct summand of \(\mathfrak g^{\otimes m}\), then

\[
M_V=(\mathbb C[\mathfrak g]\otimes V)^G
\]

is a finite free graded \(R_N\)-module. Its homogeneous basis can be chosen in \(X\)-degrees at most \((N-1)m\). Consequently its Hilbert series has the form

\[
\operatorname{Hilb}_X(M_V)
=\frac{B_V(x)}{D_N(x)},
\quad B_V(x)\in\mathbb Z_{\geq0}[x],
\quad \deg B_V\leq(N-1)m.
\]

The input for freeness is Kostant's separation theorem:

\[
\mathbb C[\mathfrak g]\cong R_N\otimes\mathcal H
\]

as graded \(G\)-modules, with each finite-dimensional representation occurring in \(\mathcal H\) with finite multiplicity. Taking invariants yields the asserted free module. The underlying result is [Kostant, *Lie group representations on polynomial rings*, 1963](https://doi.org/10.1090/S0002-9904-1963-10980-5).

The degree estimate is elementary once matrix invariant generators are available. Identify the covariant module for \(\mathfrak g^{\otimes m}\) with invariants of \(X,Y_1,\ldots,Y_m\), multilinear in the labeled \(Y_i\). The trace generation theorem gives products of traces of words as a spanning family. This theorem is [Procesi, *The invariant theory of n × n matrices*, Theorem 1.3](https://abrochier.org/m2/Procesi.pdf).

Move every trace involving only \(X\) into \(R_N\). Each remaining cyclic word consists of \(Y\)'s separated by powers of \(X\); there are exactly \(m\) such \(X\) segments across the whole product. Cayley–Hamilton reduces each segment to \(X^r\), \(0\leq r<N\), with coefficients in \(R_N\). The module is therefore generated in degree at most \((N-1)m\). Projecting to a direct summand \(V\) preserves this bound.

For a graded free module, the degrees of a homogeneous basis are the degrees of its quotient by \(R_{N,+}M_V\). A generating set of bounded degree bounds that quotient, proving the numerator estimate. Tracelessness causes no difficulty: invariant functions on the traceless subspace lift equivariantly from full matrices, and pure-\(X\) traces still reduce to the stated generators. The \(SL_N\) and \(GL_N\) conjugation invariant rings agree because scalar conjugation is trivial.

## Application to the index

Write \(x=x_1\), \(u=x_2\), \(v=x_3\), and \(q=xuv/y\). The exact single-letter splitting is

\[
f=x+g,\qquad
g=\frac{(1-x)(u+v-uv-y-q+xuv)}{(1-y)(1-q)}.
\]

Give each monomial transverse degree

\[
h=a_2+a_3+a_4.
\]

The generators \(u,v,y,q\) all have \(h=1\), whereas \(x\) has \(h=0\). Every monomial of \(g\) has positive \(h\), and its intrinsic \(x\)-degree \(d\) obeys \(d\leq h+1\). This can be checked termwise after expanding the two denominator factors: a power of \(q\) adds one to both \(h\) and \(d\), a power of \(y\) adds one only to \(h\), and the numerator satisfies the same bound.

At fixed \(\beta\), the coefficient of

\[
\operatorname{PE}[g\,\chi_{\rm adj}]
\]

is consequently a finite virtual sum of terms \(x^sV\) with

\[
V\subseteq\mathfrak g^{\otimes m},
\qquad m\leq H,
\qquad s\leq H+m.
\]

Positive letter multiplicities produce symmetric powers, and negative multiplicities produce signed exterior powers. Tensor products of these representations are direct summands of the indicated tensor power in characteristic zero. The finiteness follows from the positive transverse grading; although \(q\) carries a negative power of \(y\), fixing \(H\) bounds all such powers.

The remaining \(\operatorname{PE}[x\chi_{\rm adj}]\) is precisely \(\mathbb C[\mathfrak g]\), graded by polynomial degree in \(X\). Haar integration projects onto the \(G\)-invariants. Each virtual summand therefore contributes

\[
\frac{x^s B_V(x)}{D_N(x)}
\]

with sign and multiplicity. Its numerator degree is at most

\[
s+(N-1)m\leq H+Nm\leq(N+1)H.
\]

Summing proves the statement. The argument uses the exact index as a virtual representation-valued generating series; it does not assume positivity, interacting-cohomology freeness, or an injective dressing operation on index coefficients.

## Cancellation at the scalar pole

There is an additional exact constraint:

\[
P_{N,\beta}(1)=\delta_{\beta,0}.
\]

Indeed the finite representation-valued transverse coefficient

\[
A_\beta(x)=[u^{a_2}v^{a_3}y^{a_4}]
\operatorname{PE}[g\,\chi_{\rm adj}]
\]

satisfies \(A_\beta(1)=\delta_{\beta,0}\). Every Adams operation in the plethystic exponent contains \(1-x^m\), so substitution \(x=1\) reduces the complete transverse series to one. Kostant's multiplicity theorem gives \(B_V(1)=\dim V^T\), where \(T\) is a maximal torus; this is a linear functional on the representation ring. Applying it to \(A_\beta(1)\) proves the constraint.

Thus for every nonzero transverse charge, \(1-x\) divides the numerator. This removes at least one order from the pole at \(x=1\); it does not eliminate poles at other roots of unity or control the remaining numerator coefficients. It agrees with the separate leading-residue calculation in [scalar-boundary.md](scalar-boundary.md).

## Cyclotomic constraint

The same module argument for \(\mathfrak{gl}_N\) gives polynomial numerators for

\[
P_N^U(x)=D_N^U(x)\mathcal I_{U(N)}(x),
\qquad D_N^U(x)=\prod_{j=1}^N(1-x^j),
\]

where polynomiality is understood coefficient by coefficient in the transverse fugacities. Put \(P_0^U=1\). The root-of-unity leading coefficient derived in [scalar-boundary.md](scalar-boundary.md) implies, for primitive \(\zeta_d\) and \(r=N\bmod d\),

\[
P_N^U(\zeta_d)=P_r^U(\zeta_d).
\]

To check the normalization, set \(N=kd+r\). The multiples of \(d\) in \(D_N^U\), divided by \((1-x^d)^k\), tend to \(k!\), while the nonmultiples tend to \(d^kD_r^U(\zeta_d)\). These cancel the factor \(1/(k!d^k)\) in the leading residue. Since every fixed-transverse coefficient is a polynomial, this is the exact congruence

\[
P_{N,\beta}^U(x)\equiv P_{N\bmod d,\beta}^U(x)
\pmod{\Phi_d(x)},
\qquad 1\leq d\leq N.
\]

Taking all \(d\mid N\) gives

\[
1-x^N\ \mid\ P_N^U(x)-1
\]

coefficient by coefficient. The interacting numerator satisfies

\[
P_N^{SU}=P_N^U/P_1^U,
\qquad P_1^U=\operatorname{PE}[g].
\]

The transverse constant term of \(P_1^U\) is one, and its inverse has polynomial transverse coefficients, so it is invertible in this formal coefficient ring. Taking all \(d\mid N-1\) reduces the residual rank to one, and yields

\[
\boxed{\quad 1-x^{N-1}\ \mid\ P_N^{SU}(x)-1.\quad}
\]

In particular, for every \(\beta\ne0\), the numerator \(P_{N,\beta}\) contains the factor \(1-x^{N-1}\). For \(N\geq3\), the coefficient series therefore admits the smaller denominator

\[
\prod_{\substack{2\leq j\leq N\\j\ne N-1}}(1-x^j).
\]

For \(N=2\), the cancellation of \(1-x\) instead leaves denominator \(1+x\). These statements depend on the root-residue derivation in the linked record; the direct proof of the \(x=1\) constraint above does not require that additional input.

The residue identities constrain \(P_N^U\) modulo \(\prod_{d=1}^N\Phi_d(x)\), whose degree is \(\sum_{d=1}^N\varphi(d)=O(N^2)\). They leave a possible multiple of that polynomial with the larger degree allowed by the module bound. Thus leading residues alone do not remove the unresolved numerator contribution at the target scale.

## Recurrence and scale

Let \(D_N(x)=\sum_{r=0}^{d_N}d_{N,r}x^r\), where

\[
d_N=\frac{N(N+1)}2-1,\qquad d_{N,0}=1.
\]

With coefficients at negative scalar charge set to zero, the exact recurrence is

\[
\sum_{r=0}^{d_N}d_{N,r}\,
c_N(k-r,\beta)=0
\qquad\text{for }k>(N+1)H.
\]

For each fixed \(N,\beta\), the sequence is eventually quasipolynomial in \(k\), of degree at most \(N-2\) and period dividing \(\operatorname{lcm}(2,\ldots,N)\). The onset and coefficients are not uniform in the simultaneous scaling.

For the geometric line \(\alpha=(a,3,3,0)\), transverse lattice charges are approximately \((3N^2,3N^2,0)\), so \(H\sim6N^2\). The present upper bound places the recurrence onset at \(6N^3+O(N^2)\). It therefore says nothing decisive about the proposed plateau beginning at \(k\sim4N^2\).

The denominator itself contributes only subexponential multiplicities at the target scale:

\[
[x^k]D_N(x)^{-1}\leq p(k)=\exp[O(\sqrt{k})],
\qquad \sum_r|d_{N,r}|\leq2^{N-1}.
\]

Nevertheless its support is nonlocal in the scalar intensive charge: \(D_N\) has degree \(N^2/2+O(N)\), and \(D_N^{-1}\) has unbounded support. Convolution with a signed numerator does not supply a local lower bound or monotonicity for \(|c_N|\). In particular, a half-BPS denominator by itself is insufficient to propagate the proposed entropy along scalar dressing.

## Potential sharpening

The displayed splitting contains an exact factor \(1-x\) in \(g\). Thus the transverse alphabet is organized into virtual pairs differing by one scalar charge. The general covariant bound ignores cancellations between these pairs.

There is evidence that these cancellations can substantially lower the numerator degree in restricted sectors. For example, on the two-scalar face \(v=y=0\), Hatsuda's exact U(N) formula is

\[
J_N(x,u;0)
=\sum_{\ell=0}^N
\frac{u^\ell}{(x;x)_{N-\ell}(u;u)_\ell}.
\]

After multiplication by \((x;x)_N\), each coefficient in \(u\) has degree at most \(N(N+1)/2\), independent of that coefficient's \(u\)-degree. Removing the abelian factor gives, at \(u\)-degree \(b\), an SU(N) numerator bound \(N(N+1)/2+b\). This is \(O(N^2)\) when \(b=O(N^2)\). The formula is [Hatsuda, arXiv:2503.03952v1, equation (35)](https://arxiv.org/html/2503.03952v1#S2.SS2).

The subsequent calculation in [scalar-degree.md](scalar-degree.md) rules out a general bound of the form \(O(N^2)+O(H)\). In fact,

\[
\deg P_{N,(b,b,0)}=(2N+1)b,
\qquad [x^{(2N+1)b}]P_{N,(b,b,0)}=1.
\]

This remains \(\Theta(N^3)\) on the benchmark's transverse scaling. The same record bounds the coefficient mass in a growing strip next to this maximum degree by a subexponential quantity. Thus literal support is too large, but its extreme end carries no \(N^2\) entropy. The relevant remaining problem is the distribution of exponential coefficient mass and its cancellation under the scalar denominator convolution, rather than a general reduction of polynomial degree.
