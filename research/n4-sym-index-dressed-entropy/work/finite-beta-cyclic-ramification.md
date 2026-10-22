# Ramification of every regulated cyclic quotient

Date: 2026-10-22. At the physical balanced regulator, every cyclic subgroup

$$
H_{k,s}=\left\langle e^{2\pi i(\tau+s)/k}\right\rangle,
\qquad s\in\mathbb Z/k\mathbb Z,\qquad N=3k,
$$

has a degree-three quotient multiplier with six simple ramification points and six distinct branch values, for all sufficiently large \(k\), uniformly in \(s\). In particular, no totally ramified fiber appears along an exceptional growing-slope subsequence. The normalized ordered ratio-fiber curve has genus four.

The proof uses the exact torsion order of the regulated flavor, the Tate normal form, and a torsion bound for elliptic curves with complex multiplication. An arithmetic reduction confines a possible failure to an explicit cusp, where elementary theta expansions exclude it. This is a qualitative uniform nondegeneracy theorem. It does **not** give a uniform quantitative lower bound for all critical-value separations, a transverse determinant estimate, or a proper-trace bound. The deduction awaits independent review.

## Physical marked quotient

Keep the physical constants of [the slope-one construction](finite-beta-slope-one-reduced-source.md):

$$
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
\beta=\frac\pi{\sqrt{15}},\qquad
\delta=\frac{\beta}{9k^2},\qquad
\eta=\frac{\tau+s}{k}.
\tag{1}
$$

The quotient lattice is \(\mathbb Z+\eta\mathbb Z\). The actual flavor point is

$$
\alpha=-\frac25+\frac{i\delta}{4\pi}
=-\frac25+\frac{\tau+1/10}{18k^2}
=\frac{\eta}{18k}
+\frac{1-10s-72k^2}{180k^2}.
\tag{2}
$$

Thus the regulator is retained exactly. Write

$$
g=\gcd(k,1-10s),\qquad d=\frac{k}{g}.
\tag{3}
$$

The exact order of \(P=\alpha\) on \(E_\eta\) is

$$
\boxed{\operatorname{ord}(P)=\frac{180k^2}{g}=180kd.}
\tag{4}
$$

Indeed, with common denominator \(180k^2\), its two lattice coordinates have numerators \(10k\) and \(1-10s-72k^2\). The second is odd and is prime to five: modulo five it is \(1-2k^2\), which is never zero. Their common divisor with the denominator is therefore precisely \(g\). In particular, \(P\) has order greater than six, and the four points \(P,-P,2P,-2P\) are distinct.

The original pair multiplier, fused over \(H_{k,s}\), is the normalized function \(R_P\) on this quotient with

$$
(R_P)=2[P]+[-2P]-2[-P]-[2P],\qquad R_P(O)=-1.
\tag{5}
$$

This characterization uses the actual flavor in (2), rather than its zero-regulator limit. It identifies the quotient independently of a modular coordinate choice.

## A fixed algebraic ramification test

For an elliptic curve with a point of order greater than three, the Tate normal form gives unique parameters \(b,c\) and the marked model

$$
E_{b,c}:\quad y^2+(1-c)xy-by=x^3-bx^2,
\qquad P=(0,0).
\tag{6}
$$

The construction and its marked-point interpretation are recalled in [Parson, *Moduli of elliptic curves*, Section 1](https://math.stanford.edu/~conrad/vigregroup/vigre03/moduli.pdf). Here \(b\ne0\), and \(c=0\) would make \(P\) a point of order four, so it is excluded by (4).

The two tangent lines at \(P\) and \(-P\) give the actual multiplier

$$
\boxed{R_P(x,y)=-\frac{y}{y+(1-c)x-b}.}
\tag{7}
$$

The zero line meets the cubic at \(2[P]+[-2P]\), and the pole line at \(2[-P]+[2P]\). Their ratio tends to minus one at \(O\). These facts prove (7) from (5).

For \(\lambda\ne-1\), put

$$
t=\frac{\lambda}{(1+\lambda)^2}.
$$

Eliminating \(y\) from \(R_P=\lambda\) gives the monic cubic

$$
F(x,t)=x^3-bx^2+t\bigl((1-c)x-b\bigr)^2.
\tag{8}
$$

Direct expansion gives

$$
\operatorname{disc}_x F=b^3t\,Q_{b,c}(t),
$$
$$
\boxed{
Q_{b,c}(t)=4c(c-1)^3t^2
+b(1-20c-8c^2)t+4b^2,
\qquad
\operatorname{disc}_t Q_{b,c}=b^2(8c+1)^3.
}
\tag{9}
$$

The elliptic discriminant satisfies

$$
\Delta(b,c)=4b^3Q_{b,c}(1/4)\ne0.
\tag{10}
$$

If \(c\notin\{1,-1/8\}\), the two roots of \(Q\) are distinct and nonzero. Neither is \(1/4\), by (10). Each lifts under \(t=\lambda/(1+\lambda)^2\) to two distinct reciprocal values, and the two lifted pairs do not meet. They are different from \(0,\infty,-1\). At each such value the fiber cubic has exactly one double root: a triple root would make the corresponding discriminant zero multiple. Together with the double zero at \(P\) and double pole at \(-P\), these account for all six units of elliptic ramification. All points and values are simple and distinct.

The only remaining possibilities are therefore

$$
\boxed{c=1\quad\hbox{or}\quad c=-1/8.}
\tag{11}
$$

For \(c=1\), the fiber \(\lambda=-1\) is totally ramified at \(O\): (7) gives \(R_P+1=-b/(y-b)\), which vanishes to order three there. For \(c=-1/8\), the quadratic in (9) has a repeated root, producing the other possible total-ramification pattern. No genericity assertion has been used to remove (11).

## Arithmetic restriction on a failure

The original modulus satisfies

$$
75\tau^2+15\tau+2=0.
$$

Consequently \(\eta\) is a complex-multiplication modulus. Dividing

$$
75k^2\eta^2+(15-150s)k\eta+75s^2-15s+2=0
\tag{12}
$$

by its integer content gives a primitive quadratic equation of discriminant \(D<0\), with

$$
|D|\le375k^2.
\tag{13}
$$

The degree of \(j(E_\eta)\) is the class number \(h(D)\). The unconditional bound \(h(D)=O(\sqrt{|D|}\log(|D|+2))\), recalled in [Belding–Bröker–Enge–Lauter, Lemma 1](https://arxiv.org/pdf/0802.0979), yields

$$
[\mathbb Q(j(E_\eta)):\mathbb Q]\le Ck\log(k+2).
\tag{14}
$$

Suppose (11) occurs. For either of these fixed rational values of \(c\), the function \(b\mapsto j(E_{b,c})\) is a nonconstant rational function of degree at most six. For example, writing \(a_1=1-c\),

$$
c_4=\bigl(a_1^2-4b\bigr)^2+24a_1b,
\qquad j=c_4^3/\Delta(b,c),
\tag{15}
$$

so the numerator has degree at most six in \(b\). Therefore \(b\) is algebraic, and the marked curve (6) is defined over \(F=\mathbb Q(b)\), with

$$
[F:\mathbb Q]\le6h(D)\le Ck\log(k+2).
\tag{16}
$$

Its point \((0,0)\) is \(F\)-rational and still has the exact order (4). The curve has complex multiplication because it is isomorphic over \(\mathbb C\) to \(E_\eta\).

By [Clark–Pollack, Theorem 1](https://www.pollack-math.net/truthaboutCM.pdf), the torsion subgroup of any CM elliptic curve over a number field of degree \(n\) has size at most \(Cn\log\log n\), with an absolute effective constant for \(n\ge3\). Enlarging constants handles the two smaller degrees. Applying it to (16) and then (4) shows that a failure must satisfy

$$
180kd\le Ck\log(k+2)\log\log(k+3),
$$
$$
\boxed{d\le C_0\log(k+2)\log\log(k+3).}
\tag{17}
$$

The numerical value of \(C_0\) is not needed. It is uniform in the slope. The next step rules out the entire range (17), including slopes growing proportionally to \(k\).

## The forced cusp and its actual flavor

Set

$$
\ell=\frac{10s-1}{g}.
$$

Then \(\gcd(d,\ell)=1\). Both \(g\) and \(\ell\) are prime to ten, because \(10s-1\) is. Thus \((10d,-\ell)\) is a primitive integer pair. Choose integers \(a_0,b_0\) such that

$$
a_0(-\ell)-b_0(10d)=1,
$$

and apply the corresponding modular coordinate change

$$
\eta'=\frac{a_0\eta+b_0}{10d\eta-\ell},\qquad
\omega=10d\eta-\ell
=\frac{10\tau+1}{g}
=\frac{i\sqrt{5/3}}{g}.
\tag{18}
$$

Its height is exactly

$$
\boxed{\operatorname{Im}\eta'
=\frac{3k}{10\sqrt{15}\,d^2}.}
\tag{19}
$$

On the range (17), this tends to infinity uniformly. Integer translation of \(\eta'\) may be used to put its real part in a fixed interval without affecting the argument.

The flavor transformation is equally explicit. Since
\(1/\omega=a_0-10d\eta'\), (2) gives, modulo the new lattice,

$$
\frac{\alpha}{\omega}
\equiv-\frac{2a_0}{5}+\frac{1}{180kd}.
\tag{20}
$$

The omitted term is the integral period \(4d\eta'\). Moreover \(a_0\) is prime to five, by the determinant equation in (18). In multiplicative coordinates, therefore,

$$
\boxed{
P'=e^{2\pi i\eta'},\qquad
A'=e^{-4\pi ia_0/5}\,e^{2\pi i/(180kd)},
\qquad |P'|=\exp\!\left[-\frac{3\pi k}{5\sqrt{15}\,d^2}\right].
}
\tag{21}
$$

There are only four limiting values of \(A'\), all primitive fifth roots of unity. The physical regulator remains the displayed small phase in (21); it has not been dropped in passing to this cusp.

## Uniform cusp exclusion

By (5), the transformed multiplier is exactly

$$
R_{P',A'}(X)=
\frac{\theta(A'^2X;P')\theta(X/A';P')^2}
{\theta(X/A'^2;P')\theta(A'X;P')^2}.
\tag{22}
$$

The [horizontal whole-curve calculation](finite-beta-horizontal-whole-curve-jet-bound.md), equations (8)–(23), supplies theta identities for arbitrary small complex nome and flavor near any primitive fifth root. Only those identities and their uniform small-nome estimates are needed here; the original horizontal rank parametrization is not required.

For completeness, the limiting rational map is

$$
R_{0,A}(X)=-\frac{(1-A^2X)(X-A)^2}{(X-A^2)(1-AX)^2}.
\tag{23}
$$

Its two ordinary critical points solve

$$
AX^2+(A+1)^2X+A=0,
$$

whose discriminant is \((A^2+1)(A^2+4A+1)\). Its two ordinary branch values solve

$$
4A(A^2+A+1)^3(\lambda-1)^2
-(A-1)^6(A+1)^2\lambda=0.
\tag{24}
$$

At every primitive fifth root, these values are distinct and separated from \(0,\infty,1,-1\). The displayed discriminant and every relevant coefficient are nonzero there. They remain so on a common neighborhood of the four flavor limits.

The other two ordinary critical points lie in the shrinking neck. With

$$
L_1(A)=\frac{(A-1)^3(A+1)}{A^2},
$$

the theta expansion on \(X=\sqrt{P'}Y\) gives

$$
R_{P',A}(\sqrt{P'}Y)
=1-L_1(A)\sqrt{P'}(Y-Y^{-1})+O(P'),
$$
$$
X\partial_X\log R_{P',A}(\sqrt{P'}Y)
=-L_1(A)\sqrt{P'}(Y+Y^{-1})+O(P').
\tag{25}
$$

The error and its fixed-order derivatives are uniform near the four limiting flavors and near \(Y=\pm i\). Since \(L_1\) stays bounded away from zero, these yield two simple critical points and the distinct values

$$
\lambda_{\mathrm n,\pm}
=1\mp2iL_1(A)\sqrt{P'}+O(P').
\tag{26}
$$

The two ordinary values from (24) remain separated from this neck pair, and from zero and infinity. The double zero and double pole supply the remaining two simple ramification points. They exhaust Riemann–Hurwitz. Thus the actual map (22) has six simple ramification points and six distinct values whenever \(|P'|\) is sufficiently small and \(A\) is sufficiently close to one of those four roots.

Equations (17), (19), and (21) put every possible arithmetic failure in precisely this common neighborhood for all sufficiently large \(k\). This contradicts (11), proving the assertion uniformly over all slopes.

## Consequence and scope

Projection of the normalized ordered ratio-fiber curve to one ratio is a double cover of \(E_\eta\). Its six branch points are the distinct simple companions of the six ramification points of \(R_P\). Hence

$$
2g(\mathcal C)-2=6,\qquad\boxed{g(\mathcal C)=4.}
\tag{27}
$$

This statement concerns the ordered ratio curve, before any further determinant-one center covering or orbit multiplicity is attached.

At zero regulator, nondegeneracy has a shorter proof for every \(k,s\). The flavor has order five, so \(b=c\) in (6), and

$$
j(E_{b,b})=
\frac{(b^4-12b^3+14b^2+12b+1)^3}
{b^5(b^2-11b-1)}.
$$

The two bad values give

$$
j(E_{1,1})=-\frac{4096}{11},\qquad
j(E_{-1/8,-1/8})=\frac{46969655}{32768}.
\tag{28}
$$

Both are rational nonintegers, while a CM \(j\)-invariant is an algebraic integer. This proves the zero-regulator assertion directly. It does not justify perturbing to the physical regulator uniformly: the distance to a bad marked modulus might shrink with the rank. The exact torsion argument (2)–(26) is what supplies that regulated conclusion.

The theorem removes the possibility of a hidden triple ramification in the general cyclic quotient. It does not quantify separation outside the forced cusp, and it does not bound inverse transverse Fourier blocks or the source jets of the complete physical class. Those estimates, together with the signed proper pairing, are still needed to turn general cyclic-family geometry into an upper bound for their contributions.
