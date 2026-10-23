# A finite period-four critical cell at half density

Date: 2026-10-23. The frozen half-density microscopic force has a regular finite period-four solution, although its period-two alternating ansatz has no finite solution at physical coupling. The exact cell has two sites of each binary lift, a trace-zero logarithmic representative, and strictly positive microscopic divisor clearance. Its cyclic color order differs from the alternating period-two word. This is a local leading-force solution, not a full-source finite-rank stationary construction or a physical-cycle result. The new deduction awaits separate independent review.

## Frozen cell equation

Let a microscopic cell contain \(l=n+k\) sites \(q_1,\ldots,q_l\), repeated by translation through \(l\mathbb Z\). Assign \(n\) sites to color \(A\) and \(k\) to color \(B\), with frozen physical lifts

$$
s_A=\frac{k}{l},\qquad s_B=-\frac nl.
\tag{1}
$$

Thus the total frozen lift is zero. The leading coincidence-pole force, summed by symmetric principal value over the repeated cell, is

$$
\mathcal F_i(q)
=\frac{2\pi}{l}\sum_{j\ne i}
\cot\frac{\pi(q_i-q_j)}l+2\pi i s_i.
\tag{2}
$$

Indeed, the symmetric sum of \(2/(d-lm)\), \(m\in\mathbb Z\), is \((2\pi/l)\cot(\pi d/l)\); images of the same site cancel in pairs. Equation (2) keeps the physical Gaussian source at its actual coupling. It is the frozen local system; the complete finite-rank problem also contains slow variation and the full modular source from [the affine pair identity](finite-beta-affine-pair-normal-form.md).

Put

$$
w_i=e^{2\pi i q_i/l},\qquad
A(z)=\prod_{i\in A}(z-w_i),\qquad
B(z)=\prod_{i\in B}(z-w_i),\qquad P=AB.
\tag{3}
$$

Assume initially that all roots are nonzero and simple and that \(A,B\) have no common root. The elementary identity

$$
\sum_{j\ne i}\cot\frac{\pi(q_i-q_j)}l
=i\left[w_i\frac{P''(w_i)}{P'(w_i)}-(l-1)\right]
\tag{4}
$$

turns \(\mathcal F_i=0\) into

$$
w_i\frac{P''(w_i)}{P'(w_i)}
=
\begin{cases}
n-1,&i\in A,\\
l+n-1,&i\in B.
\end{cases}
\tag{5}
$$

Consequently the complete cell system is equivalent to the polynomial identity

$$
\boxed{
z(AB)''
-(n-1)A'B
-(l+n-1)AB'=0.
}
\tag{6}
$$

To see the converse and not only necessity at roots, the left side of (6) vanishes at every root by (5). Its degree is at most \(l-1\), and its leading coefficient vanishes:

$$
l(l-1)-(n-1)n-(l+n-1)k=0.
$$

It therefore has degree at most \(l-2\) and must vanish identically. Conversely, evaluating (6) at each simple root gives (5). No reality or unit-circle restriction on \(w_i\) is imposed by the complex stationary equation.

## Exact period-four solution

For \(n=k=2\), \(l=4\), take

$$
A_0(z)=z^2-2z+10,\qquad
B_0(z)=z^2+10z+250.
\tag{7}
$$

Their roots are

$$
A:\quad 1\pm3i,\qquad
B:\quad -5\pm15i.
\tag{8}
$$

Direct expansion gives

$$
z(A_0B_0)''-A_0'B_0-5A_0B_0'=0.
\tag{9}
$$

Both discriminants and the resultant are nonzero:

$$
\operatorname{disc}A_0=-36,\qquad
\operatorname{disc}B_0=-900,\qquad
\operatorname{Res}(A_0,B_0)=64800.
\tag{10}
$$

Thus all four roots are simple, nonzero, and disjoint, as required in deriving (6). The root ratios at the two colors give the exact cotangent sums

$$
\sum_{j\ne i}\cot\frac{\pi(q_i-q_j)}4
=
\begin{cases}
-2i,&i\in A,\\
2i,&i\in B.
\end{cases}
\tag{11}
$$

Multiplying by \(2\pi/4\) and adding the source \(2\pi i s_i=\pm\pi i\) verifies (2) directly.

There is a common nonzero scale freedom, corresponding to translation of every \(q_i\). An equivalent monic polynomial family is

$$
A_t(z)=z^2-\frac t5z+\frac{t^2}{10},\qquad
B_t(z)=z^2+tz+\frac{5t^2}{2},\qquad t\ne0.
\tag{12}
$$

This family disproves the proposed algebraic classification that every monic solution of (6) must have \(A=z^n\), \(B=z^k-c\). In particular, failure of a two-site ansatz cannot establish nonexistence of every finite rational cell.

## Centered logarithmic representative

Scale all roots in (8) by \(1/\sqrt{50}\). The two \(A\) roots then have modulus \(1/\sqrt5\), and the two \(B\) roots have modulus \(\sqrt5\). Define

$$
a=\frac2\pi\arctan3,\qquad
h=\frac{\log5}{\pi}.
\tag{13}
$$

The logarithms may be chosen as

$$
\boxed{
q_{A,\pm}=\pm a+ih,\qquad
q_{B,\pm}=\pm(2-a)-ih.
}
\tag{14}
$$

These four coordinates sum to zero exactly, and exponentiating them according to (3) recovers the scaled roots. In the interval \((-2,2)\), their real parts have order

$$
-(2-a)\ [B],\quad -a\ [A],\quad
a\ [A],\quad 2-a\ [B].
\tag{15}
$$

Thus the cyclic color word is \(BAAB\), equivalently \(AABB\) or \(ABBA\) after a cyclic shift; it is not \(ABAB\). The sign of the imaginary coordinate follows the physical lift sign: color \(A\) lies above the real axis and color \(B\) below it. These facts identify the actual branch of the displayed cell, without asserting a continuation from an alternating cell.

The coordinate values obey

$$
a=0.795167\ldots,\qquad h=0.512299\ldots.
\tag{16}
$$

All pole separations, including repeated-cell images, are bounded below by the explicit positive number

$$
\begin{aligned}
d_*
&=\min_{\substack{i,j,m\\(i,m)\ne(j,0)}}
|q_i-q_j-4m|\\
&=\min\left\{
4,\ 2a,\ 4-2a,\
\sqrt{(2-2a)^2+4h^2},\
\sqrt{4+4h^2}
\right\}>1.
\end{aligned}
\tag{17}
$$

The elementary enumeration in (17) separates equal-color differences from the two cross-color differences modulo four. The [companion calculation](finite-beta-period-four-critical-cell-28.py), with its [saved data](finite-beta-period-four-critical-cell-28.json), encloses every displayed quantity and verifies the last bound. In particular, independent perturbations of each coordinate by less than \(d_*/4\) retain a common pole-free cell neighborhood. This statement concerns the microscopic repeated-cell divisor; slow finite-rank errors still have to be controlled after rescaling.

Relative to the uniformly spaced real points \((-3/2,-1/2,1/2,3/2)\), with the color order in (15), the real displacements have magnitude

$$
a-\frac12=0.295167\ldots<\frac12.
\tag{18}
$$

The imaginary displacement has magnitude \(h\). Hence this is a bounded microscopic deformation of a balanced period-four binary word. At half density the lift increments \((-1/2,+1/2,+1/2,-1/2)\) have cyclic partial sums \((0,-1/2,0,+1/2,0)\), of oscillation one. The word is compatible with bounded discrepancy, although it differs from the frozen nearest-rounding word of period two.

## Explicit coupling continuation

Replace the source in (2) by \(2\pi i\lambda s_i\), with \(0\le\lambda\le1\). The two-color period-four polynomial equation becomes

$$
z(AB)''-(3-2\lambda)A'B-(3+2\lambda)AB'=0.
\tag{H1}
$$

There is an explicit regular branch

$$
\begin{gathered}
A_\lambda(z)=z^2-2z+b_\lambda,\qquad
B_\lambda(z)=z^2-2r_\lambda z+r_\lambda^2b_\lambda,\\
r_\lambda=\frac{2\lambda+3}{2\lambda-3}<0,\qquad
b_\lambda=\frac{2(9-4\lambda^2)}{9-8\lambda^2}>0.
\end{gathered}
\tag{H2}
$$

Direct substitution verifies (H1). The roots of \(A_\lambda\) are

$$
1\pm i\frac3{\sqrt{9-8\lambda^2}},
\tag{H3}
$$

and the roots of \(B_\lambda\) are \(r_\lambda\) times these roots. All denominators in (H2)–(H3) stay nonzero on the closed interval. Each quadratic has simple nonzero roots. More generally, for \(A=z^2+az+b\) and \(B=z^2+ra z+r^2b\),

$$
\operatorname{Res}(A,B)
=b(1-r)^2\bigl[b(1+r)^2-ra^2\bigr].
\tag{H4}
$$

Every factor on the right is positive for the present real parameters \(a=-2\), \(b>0\), \(r<0\). Thus no cross-color collision occurs anywhere on this branch.

Let \(R_\lambda=-r_\lambda=(3+2\lambda)/(3-2\lambda)\). Scaling by \(1/\sqrt{R_\lambda b_\lambda}\) and selecting centered logarithms gives

$$
\begin{gathered}
a_\lambda=\frac2\pi\arctan\frac3{\sqrt{9-8\lambda^2}},
\qquad h_\lambda=\frac{\log R_\lambda}{\pi},\\
q_{A,\pm}(\lambda)=\pm a_\lambda+ih_\lambda,\qquad
q_{B,\pm}(\lambda)=\pm(2-a_\lambda)-ih_\lambda.
\end{gathered}
\tag{H5}
$$

At \(\lambda=0\), these are the uniformly spaced real coordinates \((-3/2,-1/2,1/2,3/2)\), with color word \(BAAB\). At \(\lambda=1\), they give exactly (14). Hence the period-four solution is reached by a finite explicit coupling path from a uniform four-site grid with consecutive color pairs.

The alternating assignment follows a different algebraic branch. Setting \(A=z^2+b\), \(B=z^2+d\) in (H1) gives

$$
\frac bd=\frac{\lambda-1}{\lambda+1}
\tag{H6}
$$

when \(d\ne0\). At \(\lambda=0\), its root set is also a uniform four-gon, but the two colors occupy opposite pairs. At \(\lambda=1\), the \(A\) roots collapse at zero unless the scale escapes; centered logarithms therefore cannot remain finite on that alternating branch. The regular branch (H2) does not establish a continuation from the alternating assignment. It exhibits a different microscopic color arrangement at the same density.

## Cell Jacobian

Let \(J\) be the derivative of the frozen force (2) in the \(q\) coordinates. Its constant mode vanishes by common translation. In the root order

$$
(w_1,w_2,w_3,w_4)
=(1+3i,\ 1-3i,\ -5+15i,\ -5-15i),
$$

common scaling does not change the derivative. Put \(D=J/\pi^2\). The cotangent derivative and the exponential relation give

$$
D_{ij}=-d_{ij}\quad(i\ne j),\qquad
D_{ii}=\sum_{j\ne i}d_{ij},\qquad
d_{ij}=\frac12\frac{w_iw_j}{(w_i-w_j)^2}.
\tag{19}
$$

Thus

$$
D=
\begin{pmatrix}
-\frac18-\frac i9&\frac5{36}&-\frac1{12}+\frac i9&\frac5{72}\\
\frac5{36}&-\frac18+\frac i9&\frac5{72}&-\frac1{12}-\frac i9\\
-\frac1{12}+\frac i9&\frac5{72}&-\frac18-\frac i9&\frac5{36}\\
\frac5{72}&-\frac1{12}-\frac i9&\frac5{36}&-\frac18+\frac i9
\end{pmatrix}.
\tag{20}
$$

Its eigenvalues are

$$
0,\qquad -\frac5{12},\qquad
-\frac1{24}\pm\frac{i\sqrt{231}}{72}.
\tag{21}
$$

The trace-zero restriction is therefore nonsingular, with determinant

$$
\det(D|_{\sum_iq_i=0})=-\frac{25}{1296}.
\tag{22}
$$

Since \(D\) is not normal, the absolute eigenvalues alone are not a bound on its inverse. Direct calculation of \(D^*D\) supplies the nonzero squared singular values

$$
\frac{25}{144},\qquad
\frac{145-5\sqrt{265}}{2592},\qquad
\frac{145+5\sqrt{265}}{2592}.
\tag{23}
$$

The constant vector is the common left and right null vector, so these are precisely the singular values on the orthogonal trace-zero section. In particular,

$$
\left\|(J|_{\sum q_i=0})^{-1}\right\|_2
=\frac1{\pi^2}
\sqrt{\frac{2592}{145-5\sqrt{265}}}<0.65.
\tag{24}
$$

The same explicit roots give the complete sine denominator check

$$
\left|\sin\frac{\pi(q_i-q_j)}4\right|^2
=\frac{|w_i-w_j|^2}{4|w_iw_j|}
\in\left\{\frac9{10},\frac95\right\}.
\tag{25}
$$

These identities are checked symbolically in the companion calculation, without a Newton search. The holomorphic implicit-function theorem consequently gives a unique nearby centered cell under every sufficiently small analytic perturbation of this finite cell system that retains zero total force. This is a fixed-dimensional local continuation statement. It does not control interactions between growing numbers of cells or justify replacing the actual full-source force by independently perturbed copies of (2).

The real slice is not a descending quadratic slice: the nonconstant eigenvalues of \(\operatorname{Re}D\) are

$$
-\frac5{12},\qquad -\frac19,\qquad \frac1{36}.
\tag{26}
$$

Its positive direction must be retained in any contour analysis. Nonsingularity of the complex cell does not identify its Gaussian contour with the original gauge cycle.

The entire explicit coupling path is also nonsingular after removing translation. Set \(t=\lambda^2\) and \(D_\lambda=J_\lambda/\pi^2\). Substituting the roots (H3) and their \(r_\lambda\) multiples into (19) gives the characteristic polynomial

$$
\det(\mu I-D_\lambda)
=\mu\left(\mu-\frac{4t-9}{12}\right)
\left[
\mu^2-\frac{20t-21}{12}\mu
+\frac{(4t-9)(8t-9)}{108}
\right].
\tag{C1}
$$

Thus

$$
\det(J_\lambda|_{\sum q_i=0})
=\frac{\pi^6(9-4t)^2(8t-9)}{1296}\ne0
\qquad(0\le\lambda\le1).
\tag{C2}
$$

No choice of the two possibly complex quadratic roots in (C1) is needed for this conclusion. The pair denominator formula along the path is

$$
\left|\sin\frac{\pi(q_i(\lambda)-q_j(\lambda))}4\right|^2
\in\left\{
\frac9{2(9-4t)},\frac9{9-4t}
\right\}.
\tag{C3}
$$

Every row has two off-diagonal entries of modulus \((9-4t)/36\) and one of modulus \((9-4t)/72\) in \(D_\lambda\). Its diagonal has modulus at most the sum of these three moduli. Consequently

$$
\|J_\lambda\|_\infty
\le\frac{5\pi^2(9-4t)}{36}.
\tag{C4}
$$

The matrix is symmetric, so its maximum column-sum norm equals its maximum row-sum norm, and \(\|J_\lambda\|_2\le\|J_\lambda\|_\infty\). The product of the three nonzero singular values on the trace-zero section is the absolute value of (C2). Dividing that product by the square of (C4) proves

$$
\boxed{
\sigma_{\min}(J_\lambda|_{\sum q_i=0})
\ge\frac{\pi^2(9-8t)}{25}\ge\frac{\pi^2}{25},
\qquad
\|(J_\lambda|_{\sum q_i=0})^{-1}\|_2
\le\frac{25}{\pi^2}.
}
\tag{C5}
$$

This is a uniform fixed-cell inverse for the full coupling interval. The derivation uses the explicit continued cell, not an inverse bound at the initial uniform grid. It provides local stability of this four-site branch under sufficiently small finite-cell perturbations; all-rank gluing remains separate.

## Comparison with the alternating ansatz

For \(n=k=1\), \(l=2\), the color-\(A\) equation in (2) requires

$$
\cot\frac{\pi(q_A-q_B)}2=-i.
\tag{27}
$$

No finite nonsingular complex argument has cotangent equal to \(-i\): writing \(\cot z=i(e^{2iz}+1)/(e^{2iz}-1)\) would force the nonzero exponential \(e^{2iz}\) to vanish. The period-two branch must therefore escape or degenerate if it approaches this coupling while retaining its ansatz.

Equations (7)–(18) show why that conclusion must remain specific to period two. At the same half density and physical source strength, a period-four binary pattern has a finite, regular, centered solution with positive pole clearance. It opens a possible cell construction with a changed color pattern. It does not supply the interpolation between cells of different frozen density, estimates of their interfaces, a full-rank inverse, or a contribution to the original signed gauge cycle.
