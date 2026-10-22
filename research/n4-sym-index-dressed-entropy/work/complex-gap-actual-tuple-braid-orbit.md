# Infinite pure-braid orbit of the actual four-cusp tuple

Date: 2026-10-22. The actual normalized four-cusp monodromy tuple has an explicit infinite orbit under one pure Dehn twist. A pair trace along that orbit is \(2+F_{2k-2}^2\), where \(F_j\) is the Fibonacci sequence. This proves infinite branching, and hence nonalgebraicity, of its associated Painlevé VI solution in the minimal all-nilpotent exponent sector.

The matrices here are the actual normalized tuple used in [the Painlevé contact construction](complex-gap-actual-pvi-contact.md). The argument does not pass through the provisional pre-cover tuple in the earlier parameter test. The matrix orbit proof below is elementary. The resonant Painlevé implication uses a primary source that explicitly includes a nonzero nilpotent residue at infinity. These new deductions await independent review.

## Actual tuple and convention

In the basis \((f_0,f_1)\), write

$$
A=M_0=
\begin{pmatrix}1&\varepsilon\\0&1\end{pmatrix},
\qquad
B=M_1=
\begin{pmatrix}1&0\\\varepsilon&1\end{pmatrix},
\qquad
C=M_m=
\begin{pmatrix}2&-\varepsilon\\\varepsilon&0\end{pmatrix},
\qquad \varepsilon=\pm1.
\tag{1}
$$

These satisfy the exact identities

$$
C=BA^{-1}B^{-1},\qquad CBA=B.
\tag{2}
$$

Accordingly, the fourth peripheral matrix and sphere relation are

$$
M_\infty=B^{-1}
=\begin{pmatrix}1&0\\-\varepsilon&1\end{pmatrix},
\qquad
\boxed{CBA M_\infty=I.}
\tag{3}
$$

The reverse finite-pole product in (3) is part of the convention. In particular, replacing \(CBA\) by \(ABC\) would give trace \(4\) and would not describe this local trace-two tuple.

The infinity stem in (3) differs from the literal stem in the earlier relation \(D_{\rm old}C_{\rm old}B_{\rm old}A_{\rm old}=I\). In the current finite-pole labels, that earlier relation is

$$
M_0M_mM_1M_\infty^{\rm old}=I,
\qquad
M_\infty^{\rm old}=M_m^{-1}.
$$

The cyclic shift of the finite boundary order to \(M_mM_1M_0\) keeps the three finite matrices unchanged and replaces the infinity stem by

$$
\boxed{
M_\infty^{\rm new}
=M_0^{-1}M_\infty^{\rm old}M_0
=M_1^{-1},
\qquad
M_mM_1M_0M_\infty^{\rm new}=I.
}
$$

Thus \(M_\infty\) in (3) and below denotes \(M_\infty^{\rm new}\); it is not the old marked matrix \(A_{\rm old}\). This explicit stem transition leaves the finite pair traces and the following braid calculation unchanged.

All four matrices are nonidentity unipotents with trace \(+2\). Their pair traces are

$$
\operatorname{tr}(AB)=3,\qquad
\operatorname{tr}(AC)=3,\qquad
\operatorname{tr}(BC)=1.
\tag{4}
$$

The representation is irreducible: the unique fixed lines of \(A\) and \(B\) are \(\mathbb C e_1\) and \(\mathbb C e_2\). The two values of \(\varepsilon\) are simultaneously \(SL_2(\mathbb C)\)-conjugate by \(\operatorname{diag}(i,-i)\), and therefore have the same character orbit.

## One pure twist

Fix the Hurwitz generator

$$
\beta:(A,B,C)\longmapsto(B,BAB^{-1},C).
\tag{5}
$$

It preserves the reverse product \(CBA\). Its square is the pure twist

$$
\boxed{
\beta^2:(A,B,C)\longmapsto
(PAP^{-1},PBP^{-1},C),
\qquad P=BA.}
\tag{6}
$$

The product \(P\) is unchanged by this operation, so

$$
\beta^{2k}(A,B,C)
=(P^kAP^{-k},P^kBP^{-k},C),
\qquad k\in\mathbb Z.
\tag{7}
$$

The fourth matrix in (3) remains fixed. These formulas use the same reverse-product and Hurwitz convention as [Lisovyy–Tykhyy, Section 1, equations (3)–(9)](https://arxiv.org/pdf/0809.4873#page=3). Their pure braid group modulo its central full twist is the fundamental group of the four-point parameter sphere. Thus (6) is a genuine continuation operation on the labeled character. Fixing \(0\) and \(1\) while moving \(m\) gives the same action modulo simultaneous conjugacy: the class of the \(0,1\) pair twist can be expressed as a word in the two loops moving \(m\) around \(0\) and \(1\).

For the actual matrices,

$$
P=\begin{pmatrix}1&\varepsilon\\\varepsilon&2\end{pmatrix},
\qquad
P^k=
\begin{pmatrix}
F_{2k-1}&\varepsilon F_{2k}\\
\varepsilon F_{2k}&F_{2k+1}
\end{pmatrix},
\qquad k\ge1,
\tag{8}
$$

where \(F_0=0\), \(F_1=1\), \(F_{j+1}=F_j+F_{j-1}\). Formula (8) follows directly by multiplying by \(P\) and using the Fibonacci recurrence.

For completeness, write a power of \(P\) as

$$
P^k=\begin{pmatrix}a&\varepsilon b\\\varepsilon b&d\end{pmatrix},
\qquad ad-b^2=1.
$$

Direct conjugation gives

$$
P^kAP^{-k}
=I+
\begin{pmatrix}
-ab&\varepsilon a^2\\
-\varepsilon b^2&ab
\end{pmatrix}.
\tag{9}
$$

Multiplying by \(C\) and taking the trace yields

$$
\operatorname{tr}(CP^kAP^{-k})
=2+(a-b)^2.
\tag{10}
$$

Since \(F_{2k-1}-F_{2k}=-F_{2k-2}\), equations (8)–(10) prove

$$
\boxed{
\operatorname{tr}(CP^kAP^{-k})
=2+F_{2k-2}^{\,2},
\qquad k\ge1.}
\tag{11}
$$

The values begin

$$
2,\quad3,\quad11,\quad66,\quad\ldots
\tag{12}
$$

and diverge. A pair trace is invariant under simultaneous conjugation, so the pure-braid orbit contains infinitely many distinct characters.

The period-three central twist computed for the original target is one subgroup orbit. Equation (11) computes a different pure twist, whose separating product has trace \(3\), and determines the infinitude of the full orbit without a classification of that orbit.

## Resonant Painlevé implication

The minimal residue exponents are

$$
(\theta_0,\theta_1,\theta_m,\theta_\infty)=(0,0,0,0),
\tag{13}
$$

with nonzero nilpotent residues rather than zero residues. The associated equation has

$$
(\alpha,\beta,\gamma,\delta)
=\left(\frac12,0,0,\frac12\right).
\tag{14}
$$

The actual Schlesinger-to-Painlevé identification is given in [the contact construction](complex-gap-actual-pvi-contact.md). Local trace signs alone would not identify its dependent coordinate.

Mazzocco's parameter is \(\mu_{\rm PVI}=0\). Her equation (1.1) explicitly includes a nonzero nilpotent \(A_\infty\) in this case, so resonance does not put the present connection outside that formulation. [Mazzocco, equation (1.1)](https://arxiv.org/pdf/math/9901054#page=3).

To check the finite-orbit criterion precisely, her coordinates satisfy

$$
\operatorname{tr}(AB)=2-x_1^2,\qquad
\operatorname{tr}(CB)=2-x_2^2,\qquad
\operatorname{tr}(AC)=2-x_3^2.
\tag{15}
$$

The actual tuple has the admissible representative

$$
(x_1,x_2,x_3)=(i,1,i),
\qquad
x_1^2+x_2^2+x_3^2-x_1x_2x_3=0.
\tag{16}
$$

For example a determinant-one diagonal gauge with square of its first entry equal to \(-i\varepsilon\) puts (1) into the canonical matrices of her Lemma 15 with exactly these coordinates.

Mazzocco's Lemma 17 identifies finite branching with a finite braid orbit for admissible triples outside the exceptional Chazy class \([2,2,2]\). The latter has scalar infinity monodromy \(-I\); here \(M_\infty=B^{-1}\) is nonidentity unipotent. Consequently (11) proves infinite branching of the associated solution, which is therefore not algebraic. [Mazzocco, Lemma 17 and its preceding Theorem 9](https://arxiv.org/pdf/math/9901054#page=31).

There is also a short classification check: her Lemma 18 requires each finite-orbit coordinate to be a real number of the form \(-2\cos(\pi r)\), \(r\in\mathbb Q\). The coordinate \(x_1=i\) fails this requirement. The integer-\(\mu_{\rm PVI}\) algebraic family described in Lemma 16 has commuting monodromy, whereas \(A\) and \(B\) do not commute. [Mazzocco, Lemmas 16–18 and Section 7.1](https://arxiv.org/pdf/math/9901054#page=30).

The direct pure-orbit calculation supplies the obstruction independently of that classification check. The specialized Mazzocco formulation also avoids importing a diagonal-at-infinity assumption with \(\theta_\infty\ne0\) from a nonresonant presentation.

## Scope

The result applies to the Painlevé VI isomonodromic solution realizing the actual tuple (1)–(3) in the nilpotent chart. It excludes an algebraic Painlevé solution and the commuting rational family. It does not identify another classical special-function formula.

Infinite branching does not determine the number or location of diagonal contacts \(y(m)=m\). It also does not identify the original outer intercept or mass-normalized moments with the Painlevé dependent variable. Those questions require their separate geometric and normalization bridges.
