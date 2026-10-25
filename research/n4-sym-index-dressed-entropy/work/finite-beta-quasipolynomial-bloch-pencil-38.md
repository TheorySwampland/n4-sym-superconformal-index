# A coefficient pencil for every two-color Bloch matrix

Date: 2026-10-25. The exact Bloch matrix of any regular two-color frozen cell is similar to the coefficient linearization of its cell equation along quasipolynomial variations \(\delta A=z^\theta a\), \(\delta B=z^\theta b\). There is no additional color-diagonal correction. This gives an \(l\)-dimensional polynomial coefficient pencil, its determinant quotient, and a universal acoustic eigenvalue slope \(-4\pi^2/l\).

The characteristic polynomial is invariant under \(\theta\mapsto1-\theta\), so it is a polynomial in \(s=\theta(1-\theta)\). If the ordinary frozen cell has only its translation kernel, its Bloch determinant is \(sP(s)\) with \(P(0)\ne0\). These identities apply to every color fraction and every regular complex cell branch. They do not prove nonvanishing of \(P\) throughout the physical frequency interval or a global variable-cell inverse. The deduction awaits separate independent review.

The cell equation and continuation are from [the varying-coupling theorem](finite-beta-varying-coupling-cell-continuation-35.md). The Bloch summation is the general-period version of [the repeated grouped-cell calculation](finite-beta-grouped-cell-bloch-29.md). All identities below are finite-dimensional and exact.

## Cell and normalized Bloch matrix

Let \(A,B\) be monic polynomials of degrees \(n,k\ge1\), let \(l=n+k\), and set \(P=AB\). Suppose all roots \(w_1,\ldots,w_l\) are nonzero and distinct and

\[
E_\lambda(A,B)
=zP''-(l-1)P'
+\lambda(kA'B-nAB')=0.
\tag{1}
\]

Let \(q_i\) be chosen logarithms with \(w_i=e^{2\pi iq_i/l}\). Define \(h_i=k\) at an \(A\)-root and \(h_i=-n\) at a \(B\)-root. Evaluating (1) at a root gives

\[
\frac{w_iP''(w_i)}{P'(w_i)}=l-1-\lambda h_i.
\tag{2}
\]

Use the microscopic rational lattice with sites \(q_i+la\), \(a\in\mathbb Z\), and force derivative

\[
(Ju)_{i,a}
=-2\sum_{(j,b)\ne(i,a)}
\frac{u_{i,a}-u_{j,b}}{(q_i-q_j+l(a-b))^2}.
\tag{3}
\]

For real \(0<\theta<1\), put \(u_{i,a}=e^{2\pi i\theta a}v_i\). Its physical frozen symbol has the exact form

\[
\boxed{
J(\theta)=\pi^2E_\theta M(\theta)E_\theta^{-1},
\qquad
E_\theta=\operatorname{diag}(w_i^\theta),
}
\tag{4}
\]

with the logarithms inherited from the \(q_i\). The normalized matrix \(M\), which does not include \(\pi^2\), is

\[
M(\theta)=M_0+\theta C-\frac4{l^2}\theta(1-\theta)I,
\tag{5}
\]

where

\[
(M_0)_{ij}=-\frac{8w_iw_j}{l^2(w_i-w_j)^2},
\qquad
C_{ij}=\frac{8w_j}{l^2(w_i-w_j)}
\quad(i\ne j),
\qquad
C_{ii}=0,
\qquad
(M_0)_{ii}=-\sum_{j\ne i}(M_0)_{ij}.
\tag{6}
\]

These formulas follow by differentiating the paired Bloch partial-fraction sum. Same-label image terms give the diagonal term in (5). The gauge \(E_\theta\) can be nonunitary and is retained in (4). Polynomial formulas in \(\theta\) below refer to the gauged normalized matrix \(M\), not to individual entries of \(J(\theta)\).

## Quasipolynomial coefficient variation

Take arbitrary polynomials \(a,b\) with \(\deg a<n\), \(\deg b<k\), and put

\[
Q=aB+Ab.
\tag{7}
\]

On a chosen local logarithmic branch, vary

\[
A_\varepsilon=A+\varepsilon z^\theta a,
\qquad
B_\varepsilon=B+\varepsilon z^\theta b.
\tag{8}
\]

The coefficient of \(\varepsilon\) in \(z^{1-\theta}E_\lambda(A_\varepsilon,B_\varepsilon)\) is the ordinary polynomial

\[
\boxed{
\begin{aligned}
\mathscr H_\theta(a,b)={}&
z^2Q''+(2\theta-l+1)zQ'
+\theta(\theta-l)Q\\
&+\lambda\bigl[
kz(a'B+A'b)-nz(aB'+Ab')
+\theta(kaB-nAb)\bigr].
\end{aligned}
}
\tag{9}
\]

Its degree is at most \(l-1\). Thus (9) defines a square \(l\)-dimensional coefficient map from \((a,b)\) to a polynomial of degree below \(l\). Let

\[
\mathscr K(a,b)=aB+Ab
\tag{10}
\]

be the multiplication map on the same coefficient spaces. It is invertible: if \(aB+Ab=0\), coprimality forces \(A\mid a\) and \(B\mid b\), hence \(a=b=0\). Equivalently, its matrix is a Sylvester multiplication matrix with nonzero resultant determinant, up to the sign fixed by coefficient ordering.

Write \(H_\theta,K\) for the matrices of (9) and (10), using one fixed domain basis for \((a,b)\) and one fixed monomial basis for the polynomial output. The leading \(\theta^2\) coefficient of \(H_\theta\) is exactly \(K\).

## Exact conjugacy

Let \(V\) be the evaluation map from polynomials of degree below \(l\) to their values at \(w_i\), and define

\[
\Delta=\operatorname{diag}(w_iP'(w_i)),
\qquad
R=\Delta^{-1}V,
\qquad
c=\frac{2\pi i}{l}.
\tag{11}
\]

Both \(V\) and \(\Delta\) are invertible. The structural identity is

\[
\boxed{
M(\theta)=\frac4{l^2}\,
R H_\theta K^{-1}R^{-1}.
}
\tag{12}
\]

In particular, the normalized Bloch eigenvalues are \(4/l^2\) times the generalized eigenvalues of the coefficient pair \((H_\theta,K)\). The physical frozen symbol (4) has the corresponding factor \(4\pi^2/l^2\).

Whenever \(H_\theta\) is invertible, the corresponding inverse identity is

\[
J(\theta)^{-1}
=\frac{l^2}{4\pi^2}
E_\theta R K H_\theta^{-1}R^{-1}E_\theta^{-1}.
\]

It exposes the coefficient inverse and both changes of basis needed for a norm estimate.

To prove (12), associate a root displacement \(u\) to a coefficient vector \((a,b)\) by

\[
Q(w_i)=-c\,w_iP'(w_i)u_i,
\qquad
u=-c^{-1}RK(a,b).
\tag{13}
\]

At an \(A\)-root, this is \(a(w_i)=-c w_iA'(w_i)u_i\); the analogous identity holds at a \(B\)-root. The quasipolynomial variation (8) gives logarithmic root displacement \(w_i^\theta u_i\). On the logarithmic cover, translation by one microscopic period multiplies it by \(e^{2\pi i\theta}\), precisely the Bloch character.

At \(\theta=0\), differentiating the ordinary root-force equation gives

\[
\pi^2M_0u=c\,RH_0(a,b).
\tag{14}
\]

For the change with \(\theta\), Lagrange interpolation of (13) gives

\[
Q(z)=-cP(z)\sum_j\frac{w_ju_j}{z-w_j},
\qquad
\frac{Q'(w_i)}{P'(w_i)}
=-c\left[
\frac{w_iu_iP''(w_i)}{2P'(w_i)}
+\sum_{j\ne i}\frac{w_ju_j}{w_i-w_j}
\right].
\tag{15}
\]

From (9), evaluated at a root,

\[
\frac{(H_\theta-H_0)(a,b)(w_i)}{w_iP'(w_i)}
=2\theta\frac{Q'(w_i)}{P'(w_i)}
+\theta(\theta-l+\lambda h_i)
\frac{Q(w_i)}{w_iP'(w_i)}.
\tag{16}
\]

Substitute (2), (13), and (15). The apparent color-dependent diagonal cancels exactly, leaving

\[
\frac{(H_\theta-H_0)(a,b)(w_i)}{w_iP'(w_i)}
=-c\left[
2\theta\sum_{j\ne i}\frac{w_ju_j}{w_i-w_j}
+\theta(\theta-1)u_i\right].
\tag{17}
\]

After multiplication by \(c\), the right side is exactly
\(\pi^2[\theta C-4\theta(1-\theta)I/l^2]u\), by \(-c^2=4\pi^2/l^2\). Combining this with (14) yields
\(\pi^2M(\theta)u=cRH_\theta(a,b)\). Eliminating \((a,b)\) with (13) proves (12).

This proof establishes the linear Bloch identity directly. It does not assert that a nonlinear quasipolynomial deformation satisfying (1) automatically describes a globally defined nonlinear infinite-lattice equilibrium.

## Determinant and reflection symmetry

The determinant quotient follows immediately:

\[
\boxed{
\det M(\theta)
=\left(\frac4{l^2}\right)^l
\frac{\det H_\theta}{\det K},
}
\tag{18}
\]

and, for a spectral parameter \(x\),

\[
\boxed{
\det(xI-M(\theta))
=\left(\frac4{l^2}\right)^l
\frac{\det\bigl[(l^2x/4)K-H_\theta\bigr]}{\det K}.
}
\tag{19}
\]

These quotients are independent of the common basis conventions used to define numerator and denominator. The physical determinant has the additional factor \(\pi^{2l}\) when \(x=0\); its eigenvalues are obtained by multiplying the normalized eigenvalues by \(\pi^2\).

Let \(W=\operatorname{diag}(w_i)\). The explicit entries (5)–(6) give

\[
\boxed{
M(1-\theta)=W^{-1}M(\theta)^TW.
}
\tag{20}
\]

For example, the off-diagonal equality reduces to
\(-w_iw_j/(w_i-w_j)^2+(1-\theta)w_j/(w_i-w_j)
=-w_j^2/(w_i-w_j)^2-\theta w_j/(w_i-w_j)\).
The diagonal depends only on \(\theta(1-\theta)\). Thus the entire characteristic polynomial is invariant under \(\theta\mapsto1-\theta\). A polynomial with this invariance is a polynomial in

\[
s=\theta(1-\theta).
\tag{21}
\]

Consequently (19) can be organized in \(s\) instead of \(\theta\); its degree in \(s\) is at most \(l\). Since translation gives \(\det M(0)=0\), reflection also gives \(\det M(1)=0\), and

\[
\det M(\theta)=sP_{A,B,\lambda}(s)
\tag{22}
\]

for a polynomial of degree at most \(l-1\). The polynomial coefficients retain the actual cell branch through \(A,B\).

## Translation and universal acoustic slope

Suppose the zero-frequency cell is nondegenerate after fixing its common translation, as in the continuation theorem. Then \(M_0\) has rank \(l-1\). It is complex symmetric with left and right kernel generated by \(\mathbf1\). Since \(\mathbf1^T\mathbf1=l\ne0\), the zero eigenvalue is algebraically simple: a generalized vector satisfying \(M_0v=\mathbf1\) would contradict multiplication by \(\mathbf1^T\).

The corresponding analytic eigenvalue \(\mu(\theta)\) of the normalized matrix therefore satisfies

\[
\mu'(0)=\frac1l\mathbf1^TM'(0)\mathbf1.
\tag{23}
\]

Each unordered pair obeys

\[
\frac{w_j}{w_i-w_j}+\frac{w_i}{w_j-w_i}=-1,
\]

so

\[
\mathbf1^TC\mathbf1=-\frac{4(l-1)}l,
\qquad
\mathbf1^TM'(0)\mathbf1=-4.
\]

It follows that

\[
\boxed{
\mu(\theta)=-\frac4l\theta+O(\theta^2),
\qquad
\lambda_{\rm acoustic}(J(\theta))
=-\frac{4\pi^2}{l}\theta+O(\theta^2).
}
\tag{24}
\]

The coefficient is independent of the coupling, color fraction, cell word, and root geometry. For a four-site cell it is \(-\pi^2\). Reflection (20) gives the same negative leading coefficient in \(1-\theta\) at the other endpoint. In particular the factor \(s\) in (22) is simple at zero and \(P_{A,B,\lambda}(0)\ne0\).

The coefficient-space translation vector at \(\theta=0\) is explicit:

\[
(a,b)=(nA-zA',\ kB-zB'),
\qquad
Q=lP-zP'.
\tag{25}
\]

It corresponds, by (13), to a nonzero common logarithmic translation and is killed by \(H_0\). At \(\theta=1\), \((a,b)=(A',B')\) gives the same physical translation after the Bloch gauge and is killed by \(H_1\). Thus the endpoint neutral mode is retained by the coefficient pencil rather than removed by an implicit gauge choice.

As a normalization check, at zero coupling \(P=z^l+\text{constant}\) and the operator on \(Q=z^j\), \(0\le j<l\), reduces exactly to

\[
H_\theta K^{-1}z^j
=(j+\theta)(j+\theta-l)z^j.
\tag{26}
\]

After multiplying by \(4\pi^2/l^2\), these are the uniform-lattice Bloch eigenvalues. No numerical check is needed for this identity.

## Consequence and limitation

Equations (9), (12), and (19) replace the root-denominator Bloch determinant by a polynomial coefficient pencil for every rational color fraction. Equation (22) removes the universal acoustic factor, leaving a degree-at-most-\(l-1\) polynomial in the physical frequency variable \(0<s\le1/4\). This supplies a finite algebraic object for the all-fraction spectral question and explains the universal acoustic coefficient seen in explicit small cells.

The identities alone do not locate the remaining zeros of \(P_{A,B,\lambda}\). Regularity at \(\theta=0\) does not exclude a nonzero-frequency Bloch zero. Likewise, similarity through \(R\) and \(E_\theta\) does not provide a uniform norm estimate when the cell or its conditioning varies; those changes of basis must be controlled on the actual branch. No all-disk stability theorem for arbitrary fractions, bounded nonperiodic complementary inverse, nonlinear global critical point, or entropy asymptotic is claimed.
