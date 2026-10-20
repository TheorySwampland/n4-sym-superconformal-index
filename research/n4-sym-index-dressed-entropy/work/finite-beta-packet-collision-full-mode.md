# The full Fourier block of the packet collision quotient

Date: 2026-10-20. For both actual horizontal and vertical three-packet families, the squared-difference quotient at \(\lambda=-1\) is a smooth curve for all sufficiently large packet sizes \(k\). Its full nonzero Fourier Jacobian has the exact determinant

$$
\boxed{
\det\overline J_s=-2F_0(1)^2c_{k,s},
\qquad 1\le s<k,
}
\tag{1}
$$

where \(c_{k,s}\) is the coefficient in the already established identity
\(\det M_s(\lambda)=c_{k,s}(\lambda+1)^2/\lambda\). The known nonvanishing of \(c_{k,s}\) in both physical sequences therefore resolves every nonzero quotient mode. No separate invertibility of the even equations is needed.

The original labeled zero set still contains intersecting sign branches and may contain additional strata on which some particle differences vanish. This note does not classify or remove those strata. The [source-weighted Koszul comparison](finite-beta-packet-collision-quotient.md) transfers the complete compatible proper class, including such strata, to the smooth quotient. The conclusion concerns that complete source class, rather than an isolated labeled branch or a restricted scalar density.

Quantitatively, the nonzero quotient blocks have inverse norm at most \(Ck^{22}\) in the horizontal family and \(e^{O(k)}\) in the vertical family. Thus resolving the collision introduces no quadratic exponential growth in an individual normal inverse or any fixed local jet. The complete period and the gluing of its source class remain separate tasks. These new deductions await independent review.

## Actual collision coordinate

Use the actual physical family

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
p=e^{-\beta-i\pi/5},\qquad
\delta=\frac{\beta}{9k^2},\qquad
a=e^{-4\pi i/5-\delta/2},\qquad
t=a^2,\qquad v=p/a.
\tag{2}
$$

Keep the complete functions

$$
W(x)=
\frac{\Gamma(tx;p,p)\Gamma(t/x;p,p)
\Gamma(vx;p,p)^2\Gamma(v/x;p,p)^2}
{\Gamma(x;p,p)\Gamma(1/x;p,p)},
$$
$$
R(x)=\frac{W(px)}{W(x)}
=-x\frac{\theta(tx;p)}{\theta(t/x;p)}
\left[\frac{\theta(vx;p)}{\theta(v/x;p)}\right]^2,
\qquad D(x)=x\partial_x\log R(x).
\tag{3}
$$

Let \(h\) generate the packet subgroup, with

$$
h=e^{2\pi i/k}\quad\hbox{or}\quad h=p^{1/k},
\qquad \omega=e^{2\pi i/k}.
$$

The effective multiplier and Fourier sums are

$$
R_H(x)=\prod_{\ell=0}^{k-1}R(xh^\ell),
\qquad
F_s(x)=\sum_{\ell=0}^{k-1}D(xh^\ell)\omega^{-s\ell}.
\tag{4}
$$

Primes on \(F_s\) denote logarithmic derivatives of their displayed argument. All indices are modulo \(k\).

At the collision choose the first two packet centers equal, with their ratio to the third center equal to \(r\):

$$
R_H(1)=R_H(r)=R_H(r^{-1})=-1.
$$

Put

$$
A=F_0(1),\qquad F_0(r)=-2A.
\tag{5}
$$

The second identity is the derivative of the Abel sum of the complete degree-three fiber. The physical large-\(k\) estimates below give \(A\ne0\). The remaining inverse pair is distinct: nonidentity two-torsion points of this balanced multiplier have value \(+1\), whereas the identity is a simple inverse point over \(-1\). Hence this entire fiber is ordinary.

Use independent pair coordinates

$$
\begin{aligned}
u_{+,j}&=\log q+j\log h+b_j+d_j,\\
u_{-,j}&=\log q+j\log h+b_j-d_j,\\
u_{3,j}&=\log(q/r)+j\log h+c_j.
\end{aligned}
\tag{6}
$$

Common translation is removed after forming Fourier modes. Let \(\ell_{a,j}=\log A_{a,j}\) be the local Bethe logarithms vanishing at the collision, and set

$$
H_j=\frac{\ell_{+,j}+\ell_{-,j}}2,\qquad
G_j=\frac{\ell_{+,j}-\ell_{-,j}}2,\qquad
T_j=\ell_{3,j}.
\tag{7}
$$

The \(k\) independent pair swaps imply, for the complete physical functions,

$$
G_j=d_jL_j(b,c,x),\qquad
H_j=H_j(b,c,x),\qquad T_j=T_j(b,c,x),
\qquad x_j=d_j^2.
\tag{8}
$$

These are holomorphic identities, not leading-order replacements. The quotient Bethe map is

$$
\overline{\mathcal B}=(H,T,L)
$$

on the variables \((b,c,x)\), with translation and the single target relation removed.

## Complete collision block

At the collision \(b=c=x=0\), the simultaneous packet translation diagonalizes the quotient differential. Write

$$
B_s=F_s(1),\quad C_s=F_s(r),\quad
B_s'=F_s'(1),\quad C_s'=F_s'(r),
$$

and similarly for second derivatives. In the source order \((b_s,c_s^{\rm coord},x_s)\) and target order \((H_s,T_s,L_s)\), the full three-by-three block is

$$
\boxed{
\overline J_s=
\begin{pmatrix}
-2B_s&
-C_s&
B_s'+\frac12C_0'\\[2pt]
-2C_{-s}&
-3A-B_s&
-C_{-s}'\\[2pt]
-2B_s'+C_0'&
-C_s'&
B_s''+\frac13B_0''+\frac16C_0''
\end{pmatrix}.
}
\tag{9}
$$

The coordinate label \(c_s^{\rm coord}\) in this paragraph is unrelated to the determinant coefficient \(c_{k,s}\).

For example, averaging a pair interaction gives

$$
\frac12\sum_{\epsilon,\eta=\pm1}
\log R\!\left(ye^{\epsilon d_j-\eta d_\ell}\right)
 =
2\log R(y)+D'(y)(x_j+x_\ell)+O(x^2).
$$

Its odd part divided by \(d_j\) has quadratic term

$$
D''(y)\left(\frac{x_j}{3}+x_\ell\right).
$$

The matched interaction contributes \(2D(1)+\frac43D''(1)x_j+\cdots\); combining it with the other members of the same two packets gives the last entry of (9). The third packet contributes \(C_0'/2\) to the first row and \(C_0''/6\) to the last entry. Finally,

$$
F_s(x^{-1})=F_{-s}(x),\qquad
F_s'(x^{-1})=-F_{-s}'(x)
$$

fixes the second-row signs. Thus (9) involves the actual theta function through its first three logarithmic derivatives.

The even upper-left block is

$$
K_s=
\begin{pmatrix}
-2B_s&-C_s\\
-2C_{-s}&-3A-B_s
\end{pmatrix}.
\tag{10}
$$

It need not be inverted. A degeneracy of (10), if present, does not obstruct elimination using the complete block (9).

## Exact determinant transformation

Follow the actual inherited packet branch with uniform pair differences \(d_j=d\). The remaining centers are even holomorphic functions of \(d\), because exchanging the first two packets sends \(d\) to \(-d\). The packet parameter satisfies

$$
\lambda(d)=R_H(e^{2d}),\qquad
\lambda(d)+1=-2Ad+O(d^2).
\tag{11}
$$

For \(d\ne0\), first change the original particle coordinates to \((b,d,c)\), and the original Bethe targets to \((H,G,T)\). These are inverse linear changes: their determinants are \(-2\) and \(-1/2\) in each mode. Consequently the old full block \(M_s\) has unchanged determinant in this basis.

Next replace the odd target by \(L=G/d\), and the odd source coordinate by \(x=d^2\). On the Bethe branch, \(G=L=0\), so differentiation gives an odd row factor \(1/d\) and an odd column factor \(1/(2d)\), without an additional term. Therefore, exactly along the punctured branch,

$$
\boxed{
\det\overline J_s(d)
=\frac{\det M_s(d)}{2d^2}.
}
\tag{12}
$$

The quotient map in (8) is holomorphic in all the independent squares, including at zero. Thus (12) has a well-defined limit. The [exact determinant factorization](finite-beta-packet-determinant-factorization.md) and (11) give

$$
\begin{aligned}
\det\overline J_s(0)
&=
\lim_{d\to0}
\frac{c_{k,s}}{2d^2}
\frac{(\lambda(d)+1)^2}{\lambda(d)}\\
&=-2A^2c_{k,s},
\end{aligned}
\tag{13}
$$

proving (1). In particular, the determinant of the full quotient block is known even when (10) is singular.

Equation (12) is used on the branch only. Off the branch, differentiating \(G/d\) also produces \(-L\,dd/d\). Hence an off-curve first jet must retain the corresponding odd diagonal correction before applying the row and column factors. The source-gluing calculation must include this term; neither (12) nor a restriction of \(\mathcal W/\Delta\) alone computes it.

## Zero mode and smooth quotient

At \(s=0\), \(B_0=A\), \(C_0=-2A\), and \(B_0'=0\). There is the translation vector \((1,1,0)\). The actual ordinary degree-three branch, invariant under \(d\mapsto-d\), supplies a second kernel direction after the square substitution. Equivalently, its second-order relation is

$$
\frac43B_0''+\frac16C_0''
=-\frac{(C_0')^2}{4A}.
\tag{14}
$$

Substitution in (9) shows directly that

$$
\operatorname{rank}\overline J_0=1\qquad(A\ne0).
\tag{15}
$$

For completeness, the existence used in (14) is local and actual. The complete ordered fiber is unramified over \(-1\); its identity ratio has derivative \(A\ne0\). It therefore gives a holomorphic branch parametrized by \(d\). With the third center fixed as a gauge, the other center mean is even in \(d\), so it is holomorphic in \(x=d^2\). The even packet equation has nonzero derivative \(-2A\) with respect to that mean. Its implicit curve is the supplied branch; the remaining quotient equation vanishes identically on it. This also proves (15) without differentiating (14).

All sufficiently large horizontal coefficients \(c_{k,s}\) are nonzero by [the horizontal determinant bound](finite-beta-horizontal-determinant-bound.md). All sufficiently large vertical coefficients are nonzero by [the vertical uniform spectrum](finite-beta-vertical-packet-uniform-jet.md). The estimates for \(A\) in the next section show it is nonzero in both sequences.

It follows from (13) that every one of the \(k-1\) nonzero quotient blocks is invertible. The packet translation has fixed locus

$$
b_j=B,\qquad c_j=C,\qquad x_j=x.
\tag{16}
$$

After translation is removed this is a two-dimensional surface. Equivariance makes every nonzero target mode vanish identically on this surface, including off the Bethe curve. The holomorphic implicit function theorem and (13) therefore imply that the complete solution of all nonzero quotient equations is exactly (16) near the collision. No displacement in a nonzero mode is needed.

On that surface, (15) supplies one regular remaining equation and one holomorphic redundancy. Hence the quotient ideal is the ideal of a smooth curve of codimension \(3k-2\) in the \(3k-1\)-dimensional translation quotient:

$$
\boxed{
\mathcal I_{\overline C}
=
(\text{\(3(k-1)\) nonzero quotient coordinates},
\ \text{one zero-mode normal coordinate}).
}
\tag{17}
$$

In particular, after eliminating the appropriate full normal equations, the common squares satisfy \(x_j=x\). The proof does not require that the even equations can be eliminated before the square differences.

## Horizontal quantitative bound

To avoid conflicting with \(A=F_0(1)\), denote the effective flavor and nome by

$$
\mathfrak a=a^k,\qquad P=p^k,\qquad
\gamma=\beta/18.
$$

Theta multiplication gives

$$
A=k\left[
\frac{1+4\mathfrak a+\mathfrak a^2}{1-\mathfrak a^2}
O(P)\right].
\tag{18}
$$

The remainder in (18) is additive: after the rational \(1-z\) theta factor has been separated, its logarithmic-derivative tail is \(O(P)\) uniformly for \(\mathfrak a\) in these five physical neighborhoods. Consequently,

$$
|A|\asymp
\begin{cases}
k,&5\nmid k,\\
k^2,&5\mid k.
\end{cases}
\tag{19}
$$

For the first line, \(1+4\mathfrak a+\mathfrak a^2\) has roots \(-2\pm\sqrt3\), neither on the unit circle. For the second, \(\mathfrak a=e^{-\gamma/k}\).

We also need distances from the actual sampled points to the poles of \(D\). Put \(X=r^k\). The rational small-\(P\) multiplier is

$$
R_{0,\mathfrak a}(X)
=-\frac{(1-\mathfrak a^2X)(X-\mathfrak a)^2}
{(X-\mathfrak a^2)(1-\mathfrak aX)^2}.
\tag{20}
$$

After its identity root is removed, the equation \(R_{0,\mathfrak a}(X)=-1\) is

$$
X^2-\mathcal C(\mathfrak a)X+1=0,\qquad
\mathcal C(\mathfrak a)=
\frac12(\mathfrak a+\mathfrak a^{-1})^2
+(\mathfrak a+\mathfrak a^{-1})-2.
\tag{21}
$$

For the four nontrivial fifth-root limits of \(\mathfrak a\), the two roots of (21) are simple, nonzero, and separated from \(\mathfrak a^{\pm1},\mathfrak a^{\pm2}\). These are zeros or poles of the degree-three rational multiplier, so none can have value \(-1\); the discriminant in (21) is nonzero at those four phases.

When \(5\mid k\), write \(\varepsilon=\gamma/k\). Then

$$
\log X=\pm\sqrt3\,\varepsilon+O(\varepsilon^3).
\tag{22}
$$

Their logarithmic distances from \(\mathfrak a^{\pm1},\mathfrak a^{\pm2}\), whose logarithms are \(\pm\varepsilon,\pm2\varepsilon\), are bounded below by \(c/k\). The full theta product differs from (20), after clearing its explicit rational factors, by an exponentially small \(P\) term with at most polynomial factors in \(k\). Rouché's theorem on polynomially separated disks about the roots of (21) transfers these separations to the actual roots. This argument only needs a fixed power of \(k\) multiplying \(|P|\); it is negligible compared with the gaps in (22).

Taking \(k\)-th roots now gives

$$
\operatorname{dist}(rh^\ell,\{\text{chiral poles of }D\})
\ge ck^{-2}.
\tag{23}
$$

The internal samples \(h^\ell\) have the same lower bound, directly from
\(|a|=e^{-\gamma/k^2}\). Nonzero original elliptic-period translates remain a fixed radial distance away from this annulus. Since \(D\) has simple chiral poles, for each fixed \(j\),

$$
\sup_{\ell}
\bigl(|D^{(j)}(h^\ell)|+|D^{(j)}(rh^\ell)|\bigr)
\le C_jk^{2j+2}.
\tag{24}
$$

For \(j\le2\), the finite sums in (9) are therefore bounded by \(Ck^7\). The previously proved coefficient bound
\(|c_{k,s}|\ge ck^{-10}\), together with (19), gives

$$
|\det\overline J_s|\ge ck^{-8}.
$$

A two-by-two adjugate bound proves the sufficient explicit estimate

$$
\boxed{
\|\overline J_s\|\le Ck^7,\qquad
\|\overline J_s^{-1}\|\le Ck^{22},
\quad 1\le s<k.
}
\tag{25}
$$

The constants are uniform over the five rank classes. The powers are deliberately coarse. The zero-mode normal equation can be chosen with derivative of magnitude at least \(ck\).

## Vertical quantitative bound

Use the fixed logarithms

$$
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\quad
Q=e^{-2\pi i/\tau},\quad
\varepsilon_k=
\exp\!\left(\frac{\delta k}{2\tau}\right)Q^{k/10}.
\tag{26}
$$

The exact positive-circle Fourier mean and its aliases give

$$
A=\frac{k}{\tau}\,[1+O(\varepsilon_k^2)].
\tag{27}
$$

The other inverse points over \(-1\) can be represented as

$$
r=-p^{c/k},\qquad
c=\frac14+O(\varepsilon_k)
$$

or its inverse representative. This follows by solving the full negative-circle expansion \(R_H(-p^{c/k})=e^{-4\pi ic}[1+O(\varepsilon_k)]\), whose derivative at \(c=1/4\) is nonzero. Thus all samples in (9) stay in fixed neighborhoods of the original positive and negative period circles. Those circles stay a fixed positive distance from the physical chiral divisors. Every fixed derivative of \(D\) is uniformly bounded there, and

$$
\|\overline J_s\|\le Ck.
\tag{28}
$$

The complex asymptotic of the actual coefficient from the [uniform vertical calculation](finite-beta-vertical-packet-uniform-jet.md) gives

$$
|c_{k,s}|\asymp k^3|\varepsilon_k|^2
\qquad(1\le s<k),
$$

with constants uniform over all modes, including the endpoints. Combining this with (13), (27), and the adjugate estimate gives

$$
\boxed{
|\det\overline J_s|\asymp k^5|\varepsilon_k|^2,\qquad
\|\overline J_s^{-1}\|
\le Ck^{-3}|\varepsilon_k|^{-2}=e^{O(k)}.
}
\tag{29}
$$

The zero-mode normal derivative again has magnitude comparable to \(k\). The Fourier transform on the packet labels can be chosen unitary, so assembling the blocks adds no exponential condition factor. Bounds for any fixed additional jet follow from (24), or the fixed vertical pole separation, followed by finitely many uses of the implicit-function derivative formula. A product of all normal determinants is a different quantity and is not asserted to have zero quadratic rate.

## Full physical source and proper group

There are exactly \(k\) matched vector collisions in this chart. The other pair factors are finite and nonzero, by the separations used above. The complete gamma source therefore has the exact form

$$
\Omega_G=
\left(\prod_{j=0}^{k-1}d_j^2\right)
\mathcal U(b,c,d^2)\,db\,dc\,dd,
\qquad \mathcal U(0)\ne0.
\tag{30}
$$

All gamma factors, coordinate determinants, and the units changing the Bethe logarithms to the original equations belong to \(\mathcal U\). The source character and its descended higher components must be transported with it.

The [Koszul quotient construction](finite-beta-packet-collision-quotient.md) applies directly to (8), (30). Dividing the odd equations by the differences uses the holomorphic chain map

$$
e_I\longmapsto
\left(\prod_{i\notin I}a_i\right)e_I,
\qquad
a_i=1\text{ on an even target},\quad
a_i=d_j\text{ on odd target }j.
\tag{31}
$$

Its degree-zero factor is \(\prod_jd_j\), and its highest negative-degree factor is one. The finite square map has degree \(2^k\); this cancels the \(2^{-k}\) differential factor from
\(\prod_jd_j\,dd_j=2^{-k}\prod_jdx_j\). Consequently the complete proper source class transfers to the quotient \(\overline{\mathcal B}\) with holomorphic numerator \(\mathcal U\), with no extra power of two.

By (17), the quotient Koszul complex has the local form of \(3k-2\) regular equations and one redundant equation. Its two remaining homology sheaves are line bundles on the smooth curve; neither contains a point-supported torsion summand. This is the full local geometric input needed for source gluing through the collision.

The inverse image of the quotient curve under the square map contains the \(2^{k-1}\) actual sign-pattern branches

$$
d_j=\sigma_j d_0,\qquad \sigma_j\in\{\pm1\},
$$

with their common packet centers holomorphic in \(d_0^2\). The independent pair swaps permute these branches. They meet at the collision. The original equations \(d_jL_j=0\) can also have embedded structure or additional strata on coordinate hyperplanes; invertibility of the full quotient block alone does not classify those. Equation (31) is defined across all such strata and compares the complete compatible proper class, so they are retained in the source-weighted transfer rather than omitted by a support assertion.

Accordingly, no independent punctual term is appended to the smooth quotient description of that transferred class. A numerical trace still requires the complete proper group or a specified relative boundary. The normal source jet must be computed in the quotient with its actual off-curve odd correction, and then glued to the ordinary and polar charts with the physical source character.
