# Classification of the quadratic-color critical cell

Date: 2026-10-23. Every regular frozen cell with two sites of one color and \(k\ge2\) sites of the other admits an exact finite Jacobi-matrix classification. There are exactly \(\lfloor k/2\rfloor\) cells modulo common nonzero scaling of their exponential coordinates. All these cells have simple nonzero roots, disjoint color sets, and a force Jacobian whose only kernel is common translation. The two-site color can be placed on the unit circle, and every root of the other color then lies strictly outside that circle.

This supplies regular microscopic cells at the physical source strength for an infinite family of unequal densities. It does not bound the inverse uniformly in \(k\), couple distinct cells, or identify a contributing physical integration cycle. The new deduction awaits separate independent review.

## Frozen equation

Use the frozen cell and exponential coordinates from [the period-four construction](finite-beta-period-four-critical-cell-28.md). A cell of length \(l=n+k\) has \(n\) roots of \(A\), \(k\) roots of \(B\), and source values \(s_A=k/l\), \(s_B=-n/l\). With \(P=AB\), its exact physical-coupling polynomial equation is

$$
E_{n,k}(A,B)
=z(AB)''-(n-1)A'B-(2n+k-1)AB'=0.
\tag{1}
$$

Here a regular cell means that both monic polynomials have simple nonzero roots and no common root. Equation (1) is equivalent to the complete cotangent force system under these hypotheses.

Take \(n=2\). Common scaling of all roots preserves the equation. Since a regular quadratic has nonzero constant term, choose a scale so that

$$
A(z)=z^2+az+1.
\tag{2}
$$

The two possible square-root choices differ by \(z\mapsto-z\). Writing \(B\) monic of degree \(k\), equation (1) becomes

$$
z(z^2+az+1)B''
+\bigl[(1-k)z^2-(k+1)az-(k+3)\bigr]B'
-aB=0.
\tag{3}
$$

No reality assumption on \(a\) is made at this stage.

## Jacobi reduction

Put

$$
C=B'=\sum_{j=0}^{k-1}c_jz^j,\qquad c_{k-1}=k.
\tag{4}
$$

Differentiating (3) gives

$$
z(z^2+az+1)C''
+\bigl[(4-k)z^2+(1-k)az-(k+2)\bigr]C'
-\bigl[2(k-1)z+(k+2)a\bigr]C=0.
\tag{5}
$$

Let \(D\) be the positive diagonal matrix with

$$
d_j=D_{jj}=j(k-j)+k+2,\qquad 0\le j\le k-1.
\tag{6}
$$

Let \(T\) have zero diagonal and off-diagonal entries

$$
\begin{aligned}
T_{j,j-1}&=(j+1)(k-j),&&1\le j\le k-1,\\
T_{j,j+1}&=(j+1)(k+2-j),&&0\le j\le k-2.
\end{aligned}
\tag{7}
$$

Equating coefficients in (5) gives the finite eigenproblem

$$
\boxed{Tc=-aDc.}
\tag{8}
$$

In particular, the coefficient problem has size \(k\), rather than the number of repeated microscopic periods.

An explicit positive diagonal symmetrizer is

$$
H_{jj}=h_j
=\frac{(k+2)(k+1)k}
{(j+1)(k-j)(k+1-j)(k+2-j)}.
\tag{9}
$$

Indeed \(h_jT_{j,j+1}=h_{j+1}T_{j+1,j}\). Consequently \(M=D^{-1}T\) is diagonally similar to the real symmetric Jacobi matrix

$$
\mathcal J=(HD)^{1/2}M(HD)^{-1/2},
\tag{10}
$$

whose zero diagonal and strictly positive off-diagonal entries are

$$
\mathcal J_{j,j+1}
=
\sqrt{
\frac{(j+1)(j+2)(k+2-j)(k-j-1)}
{d_jd_{j+1}}
}.
\tag{11}
$$

Every eigenvalue is real and simple. One elementary proof of simplicity is that the first row determines the second eigenvector component from the first, and every subsequent row determines the next component; an eigenvector with first component zero would vanish identically. Thus each eigenspace is at most one-dimensional, and the real symmetric matrix is diagonalizable. The same recurrence proves that both endpoint components of every eigenvector are nonzero.

Conjugation by \(\operatorname{diag}(1,-1,1,-1,\ldots)\) changes the sign of \(\mathcal J\). Its spectrum is therefore symmetric about zero. There are \(\lfloor k/2\rfloor\) positive-negative pairs and, exactly when \(k\) is odd, one simple zero eigenvalue.

The spectrum is strictly inside \((-2,2)\). The interior row sum of \(M\) is

$$
\frac{T_{j,j-1}+T_{j,j+1}}{d_j}
=2-\frac2{d_j}<2.
\tag{12}
$$

The first row sum is one, and the last is \(k/(2k+1)<1\). The maximum-row-sum norm therefore bounds the spectral radius strictly below two. In particular, every candidate \(a\) in (8) is real with \(|a|<2\).

## Reconstruction and regularity

Choose any nonzero eigenvalue \(-a\) of \(M\), and normalize its real eigenvector so that \(c_{k-1}=k\). Define

$$
\boxed{
B(z)=-\frac{(k+3)c_0}{a}
+\sum_{j=0}^{k-1}\frac{c_j}{j+1}z^{j+1}.
}
\tag{13}
$$

Equation (5) makes the derivative of the left side of (3) identically zero. At \(z=0\), its value is

$$
-(k+3)c_0-aB(0)=0
\tag{14}
$$

by (13). Thus (3), and hence the entire frozen cell system, holds exactly.

The resulting cell is regular:

* The roots of \(A\) are distinct and nonzero because \(|a|<2\); as \(a\) is real and their product is one, both lie on the unit circle.
* The endpoint coefficient \(c_0\) is nonzero. Hence \(B(0)\ne0\).
* A root \(r\) of \(A\) cannot also be a root of \(B\). If \(B\) vanished to positive order \(m\) there, the lowest-order term of (3) would have coefficient \(rA'(r)m(m+1)\), which is nonzero.
* Away from zero and the roots of \(A\), the leading coefficient of the second-order equation (3) is nonzero. A repeated root of \(B\) at such a point would give \(B=B'=0\), and uniqueness of the regular local linear differential equation would force \(B\) to vanish identically. Thus every root of \(B\) is simple.

There is also a strict radial separation between the colors. At any root \(w_i\) of \(B\), equation (1) implies

$$
\sum_{j\ne i}\frac{w_i+w_j}{w_i-w_j}=2.
\tag{15}
$$

Choose a \(B\) root of minimal modulus. If its modulus were at most one, every other root of \(B\), and both unit-modulus roots of \(A\), would have modulus at least as large. But

$$
\operatorname{Re}\frac{w+v}{w-v}
=\frac{|w|^2-|v|^2}{|w-v|^2}
\tag{16}
$$

would make every real part on the left side of (15) nonpositive. This contradicts (15). Therefore

$$
\boxed{|w|>1\quad\hbox{for every root of }B.}
\tag{17}
$$

Every fixed cell has positive root and divisor clearance. This proof supplies no lower bound for that clearance uniform over increasing \(k\).

## Completeness and count

Conversely, normalize any regular \((2,k)\) cell as in (2). Differentiation necessarily gives (8), with \(C=B'\) and \(c_{k-1}=k\). The eigenvalue cannot be zero: if \(a=0\), equation (14) would force \(c_0=0\), contradicting the endpoint property of the irreducible Jacobi eigenvector.

Each remaining eigenvalue determines a unique normalized \(C\), and (14) fixes the unique constant term of \(B\). Hence every regular cell has been reconstructed by (13). The two eigenvalues \(\pm a\) give cells related by the residual scale \(z\mapsto-z\). No other nonzero common scale preserves the normalization \(A(0)=1\).

It follows that there are exactly

$$
\boxed{\lfloor k/2\rfloor}
\tag{18}
$$

regular \((2,k)\) cells modulo common nonzero root scaling. The argument also shows why the zero eigenvalue for odd \(k\) does not give an additional regular cell.

## Force nondegeneracy

The classification is transverse, rather than merely a set-theoretic list. Work in the coefficient chart \(A=z^2+az+1\), with \(B\) monic. An infinitesimal variation of the differentiated equation satisfies

$$
(T+aD)\dot c+\dot a\,Dc=0,\qquad
\dot c_{k-1}=0.
\tag{19}
$$

Since \(HT\) is symmetric, multiplying by \(c^{\mathsf T}H\) and using (8) gives

$$
\dot a\,c^{\mathsf T}HDc=0.
\tag{20}
$$

The eigenvector \(c\) is real and nonzero and \(HD\) is positive diagonal, so the scalar in (20) is strictly positive. Thus \(\dot a=0\). Simplicity of the eigenvalue then makes \(\dot c\) proportional to \(c\), and its fixed leading component forces \(\dot c=0\). Finally, varying (14) gives \(a\dot B(0)=0\), so \(\dot B(0)=0\).

There are \(k+1\) coefficient variables and \(k+1\) coefficients in (3). Their linearized map is therefore invertible. This coefficient gauge is transverse to common scaling because \(A(0)\ne0\).

To transfer the result to the force, let \(\mathcal F_i\) denote the cotangent force. At a stationary configuration,

$$
E_{2,k}(A,B)(w_i)
=P'(w_i)\frac{l}{2\pi i}\mathcal F_i.
\tag{21}
$$

All \(P'(w_i)\) are nonzero. The polynomial \(E_{2,k}\) has degree at most \(l-2\), and its evaluation at the \(l\) roots is an isomorphism onto the weighted zero-sum evaluation subspace. At the solution \(E_{2,k}\equiv0\), its variation has no extra moving-node term. Simple-root coordinates are also locally equivalent to polynomial coefficients. Hence the only kernel of the full frozen force Jacobian is common scaling of the \(w_i\), equivalently common translation of the \(q_i\).

The force Jacobian is symmetric and has zero row sum. Its restriction to the trace-zero section is consequently invertible. Thus every classified cell has a local holomorphic continuation under sufficiently small analytic finite-cell perturbations preserving total force zero. No quantitative inverse bound uniform in \(k\) follows from the preceding simplicity argument.

## Exact sample

For \(k=4\), the nonzero spectral condition is

$$
45a^4-84a^2+16=0,\qquad
a^2=\frac{14\pm2\sqrt{29}}{15}.
\tag{22}
$$

The two choices of \(a^2\) give the two scale-inequivalent regular cells. For either sign of \(a\) satisfying (22),

$$
\begin{aligned}
A(z)&=z^2+az+1,\\
B(z)&=z^4-3az^3
+\frac{15a^2-8}{2}z^2
+\frac{-45a^3+54a}{2}z
+\frac{315a^2-378}{2}.
\end{aligned}
\tag{23}
$$

Substitution of (22) in (3) verifies this construction exactly. The [companion symbolic program](finite-beta-quadratic-color-cell-classification-29.py) verifies the general coefficient and symmetrizer identities and this six-site sample; [its data](finite-beta-quadratic-color-cell-classification-29.json) retain the calculation. It performs no stationary search.

## Minimal multiplicity

The preceding construction uses the smallest possible positive multiplicity of one color. There is no regular \((1,k)\) cell for any \(k\ge1\). Indeed, normalize its one nonzero \(A\) root so that \(A=z-1\). Equation (1), with \(C=B'\), reduces to

$$
z(z-1)C'+\bigl[(1-k)z+(k+1)\bigr]C=0.
\tag{M1}
$$

Every nonzero local solution is

$$
C(z)=c\,\frac{z^{k+1}}{(z-1)^2},
\tag{M2}
$$

which cannot be a polynomial. Since a monic \(B\) of positive degree has nonzero polynomial derivative, this is impossible.

In particular, none of the classified \((2,k)\) cells is a proper repetition that preserves its color assignment. Any such repetition would have multiplicity two and reduce to a forbidden \((1,k/2)\) cell. This remains true when the density fraction itself has a smaller denominator.

## Reciprocal symmetry and repetition

Replacing every \(w_i\) by \(1/w_i\) changes the sign of each summand in the rational force identity. Swapping the two colors at the same time changes \(s_i\) to \(-s_i\). This carries every regular \((n,k)\) cell to a regular \((k,n)\) cell. In polynomial form, with monic normalization,

$$
\widetilde A(z)=\frac{z^kB(1/z)}{B(0)},\qquad
\widetilde B(z)=\frac{z^nA(1/z)}{A(0)}.
\tag{24}
$$

The theorem therefore also classifies regular \((k,2)\) cells and supplies the complementary frozen density.

There is a separate exact repetition identity. For any positive integer \(d\), put \(A_d(z)=A(z^d)\), \(B_d(z)=B(z^d)\). Direct differentiation gives

$$
E_{dn,dk}(A_d,B_d)(z)
=d^2z^{d-1}E_{n,k}(A,B)(z^d).
\tag{25}
$$

Nonzero simple disjoint roots remain so after taking all \(d\)-th roots. In logarithmic coordinates this is the original cell repeated \(d\) times. It preserves the density and does not furnish a new primitive pattern or a new inverse estimate for the repeated system.

The classification supplies a concrete family at densities \(k/(k+2)\), and reciprocal cells at \(2/(k+2)\), together with their repetitions. It leaves generic two-color multiplicities, interactions between different local densities, and the full physical cycle unresolved.
