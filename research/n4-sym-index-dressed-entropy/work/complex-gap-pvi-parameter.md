# Painlevé VI parameter test for the modular monodromy tuple

This note classifies a proposed rank-two lift of the [finite-arc moment continuation data](complex-gap-moment-rh.md). The subsequent [soft-gap frame construction](complex-gap-soft-fuchsian.md) gives an explicit four-cusp connection on the soft locus, whose marked matching is [excluded in the regular first strip](complex-gap-central-coercivity.md). A rank-two isomonodromic realization of the full varying-gap family, and the identification of \(B(a)\) with a Painlevé coordinate or tau function, remain missing.

The precise conclusion is that the proposed tuple is outside the Picard–Hitchin Okamoto orbit. The standard quadratic covering leads to the integer-\(\mu\) all-parabolic equation, rather than the Picard equation. A further nonalgebraicity statement is conditional on constructing the required Fuchsian family and its quadratic transformation.

## Candidate parameter

Use

$$
T=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\qquad
S=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$

A compatible ordered sphere tuple is

$$
(M_0,M_t,M_1,M_\infty)=(T,S,-S,T^{-1}),
\qquad M_0M_tM_1M_\infty=I.
$$

Its local traces are \((2,0,0,2)\), and the three pair traces in the convention

$$
(p_{0t},p_{t1},p_{01})
=(\operatorname{tr}M_0M_t,\operatorname{tr}M_tM_1,
\operatorname{tr}M_0M_1)
$$

are \((1,2,-1)\).

Write local residue eigenvalues as \(\pm\theta_j/2\), so \(\operatorname{tr}M_j=2\cos(\pi\theta_j)\). A minimal exponent representative, in the order \((0,1,t,\infty)\), is

$$
\theta=(0,\tfrac12,\tfrac12,0).
$$

The standard Jimbo–Miwa parameter convention is

$$
(\alpha,\beta,\gamma,\delta)
=\left(
\frac{(\theta_\infty-1)^2}{2},
-\frac{\theta_0^2}{2},
\frac{\theta_1^2}{2},
\frac{1-\theta_t^2}{2}
\right).
$$

Thus the minimal representative gives

$$
\boxed{\quad
(\alpha,\beta,\gamma,\delta)
=(\tfrac12,0,\tfrac18,\tfrac38).
\quad}
$$

The convention and formula are [Vidūnas–Kitaev, equation (1.3)](https://arxiv.org/pdf/math/0511149). Local traces alone do not choose the integer shifts of the exponents or a resonant Levelt normalization; the displayed equation is therefore a candidate with an explicitly stated representative.

## Okamoto orbit obstruction

Picard's equation has \(\theta=(0,0,0,1)\), while Hitchin's has \(\theta=(1/2,1/2,1/2,1/2)\). They are related by Okamoto transformations. The relevant generators consist of finite exponent sign changes, \(\theta_\infty\mapsto2-\theta_\infty\), permutations of

$$
(\theta_0,\theta_1,\theta_t,1-\theta_\infty),
$$

and the central transformation

$$
\theta_j\longmapsto\theta_j-\Theta,
\qquad
\Theta=\frac{\theta_0+\theta_1+\theta_t+\theta_\infty}{2}.
$$

These formulas and the generation of the affine symmetry group are given in [Vidūnas–Kitaev, equation (1.9), Lemma 2.2, and Table 4](https://arxiv.org/pdf/math/0511149).

There is a direct arithmetic obstruction. A tuple with exactly two half-integer entries and two integer entries has integer total sum. The central generator either subtracts an integer, preserving the two fractional entries, or subtracts a half-integer, exchanging the two integer positions with the two half-integer positions. Every other listed generator preserves the number of half-integer positions. Consequently this class is invariant.

Picard starts with four integer entries; its odd total sum makes a central transformation produce four half-integer entries. Starting with four half-integer entries, the central transformation again produces either four integers or four half-integers. No generator can reach a tuple with exactly two half-integer entries.

Hence

$$
\boxed{
(0,\tfrac12,\tfrac12,0)
\text{ is not in the Picard–Hitchin Okamoto orbit,}
}
$$

even after the usual fractional-linear symmetries and allowed changes of exponent representatives. This is an orbit obstruction; it is not a classification of every possible special-function representation of an individual solution.

## Quadratic covering

The Fuchsian quadratic transformation relates

$$
(\tfrac12,a,b,\tfrac12)
\quad\text{and}\quad
(a,a,b,b).
$$

It is a quadratic pullback followed by a matrix gauge, as described in [Vidūnas–Kitaev, equation (1.4)](https://arxiv.org/pdf/math/0511149). Our candidate is also explicitly Okamoto-equivalent to the \(a=b=0\) input: choose

$$
\nu=(0,-\tfrac12,-\tfrac12,0),
\qquad \Theta=-\tfrac12,
$$

and obtain \(\nu-\Theta=(1/2,0,0,1/2)\).

The same exponent conclusion follows directly from the geometric cover of the proposed monodromy tuple. Let the two half-exponent endpoints be \(A,A^{-1}\), with \(A\ne A^{-1}\). The degree-two map

$$
z=\frac{Au^2-A^{-1}}{u^2-1}
$$

ramifies at these two endpoints. The cusp preimages are \(u=\pm A^{-1}\) over zero and \(u=\pm1\) over infinity. The endpoint holonomies become

$$
S^2=(-S)^2=-I.
$$

The deformation parameter also has an exact geometric map. Set \(A=e^{\pi a}\) and \(q=A^{-1}\). Scaling the original coordinate by \(A\) gives four points \((0,1,t,\infty)\) with

$$
t=A^{-2}=e^{-2\pi a}=q^2.
$$

On the cover, the Möbius map

$$
v=\frac{u+1}{u-1}\,\frac{q-1}{q+1}
$$

sends the ordered cusp set \((-1,q,-q,1)\) to \((0,1,\widehat t,\infty)\), where

$$
\boxed{\quad
\widehat t
=\left(\frac{1-q}{1+q}\right)^2
=\left(\frac{1-\sqrt t}{1+\sqrt t}\right)^2
=\tanh^2\frac{\pi a}{2}.
\quad}
$$

Other point labelings produce the usual six cross-ratios. This endpoint-to-cover relation is exact geometry; it does not identify a Painlevé dependent variable with any moment or with \(B\).

The [explicit soft-gap connection](complex-gap-soft-fuchsian.md#endpoint-cover) realizes the same four-cusp geometry directly from the moment curve's orthonormal frame. Its nonzero nilpotent residues verify the local exponent sector on the soft locus. Its global character still has to match the pulled-back modular representation; arbitrary values of its two parameters do not provide that matching.

A scalar twist with monodromy \(-1\) at the two ramification points and \(+1\) at the four cusp preimages removes the two scalar projective singularities. In the regular semisimple half-exponent Fuchsian setting, a meromorphic gauge then removes their integer apparent residues. All four remaining local traces are \(+2\). The minimal exponent representative is

$$
\boxed{\quad
\theta'=(0,0,0,0),
\qquad
(\alpha',\beta',\gamma',\delta')
=(\tfrac12,0,0,\tfrac12).
\quad}
$$

By contrast, Picard has \(\theta_\infty=1\) and \(\alpha=0\). The all-integer even-sum class is itself invariant under the generators above: the central generator subtracts an integer and preserves even total sum, and the other generators also preserve that parity. Thus the output remains outside Picard's orbit.

Equivalently, in Mazzocco's notation

$$
2\alpha=(2\mu-1)^2,\qquad
\beta=\gamma=0,\qquad\delta=\tfrac12,
$$

the output is \(\mu=0\), whereas Picard is \(\mu=1/2\). The distinction is explicit in [Mazzocco, introduction and Section 2](https://arxiv.org/pdf/math/9901054). A nontrivial monodromy calculation cannot replace \(\theta_\infty=0\) by \(1\) merely because both describe parabolic projective conjugacy classes.

## Conditional nonalgebraicity

Suppose a genuine rank-two isomonodromic Fuchsian family with the stated tuple has been constructed, and the standard quadratic pullback and gauge produce the four-cusp family just described. All four cusp monodromies are nonidentity unipotents. The two lifts of the original zero cusp have holonomies conjugate, up to the harmless scalar twist, to

$$
T,\qquad
STS^{-1}=\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
$$

These do not commute. They also have distinct invariant lines.

Mazzocco includes the \(\mu=0\) case explicitly, using a nonzero nilpotent residue at infinity; see equation (1.1). Lemma 12 notes that \(\mu=0\) and \(\mu=1\) give the same Painlevé equation. Lemma 16 identifies the commuting-monodromy rational family, and the final paragraph of Section 8 states that for integer \(\mu\) these are the only algebraic solutions. These hypotheses apply to the proposed nonidentity, noncommuting four-cusp tuple. Accordingly, **if the Fuchsian and quadratic identification is established**, its resulting Painlevé solution is not algebraic. [Mazzocco, equation (1.1), Lemmas 12 and 16, and Section 8](https://arxiv.org/pdf/math/9901054).

This conditional conclusion does not prove that \(B(a)\), the original moment functions, or the signed index coefficients are nonalgebraic. No identification of those quantities with a Painlevé solution has been made here. Nor does it rule out all other useful analytic or special-function representations.
