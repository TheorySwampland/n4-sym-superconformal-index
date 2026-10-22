# Exclusion of every regular straight soft gap in the right half-plane

Date: 2026-10-22. The full reduced gap equation has no regular even soft solution on \(a[-1,1]\) for any finite \(a\) with \(\operatorname{Re}a>0\) and nonzero prescribed mass. This includes every winding class and the previously omitted lines \(\operatorname{Im}a\in2\mathbb Z+1\).

The new seam argument uses two precise facts: the existing certified covering also excludes both higher characters on the two finite lips of \(m>1\), and the two negative-\(q\) lip markings differ by the already computed full inner twist. It does not infer absence of boundary zeros merely from absence of interior zeros. The conclusion inherits the computer-assisted principal exclusion and awaits independent review with that input.

## Pointwise reduced problem

Let

$$
\Gamma_a=a[-1,1],\qquad \operatorname{Re}a>0,
\tag{1}
$$

and use the full inverse kernel

$$
G(s)=
\frac{s^2-8}{64}\operatorname{csch}^2\frac{\pi s}{2}
-\frac{s}{16\pi}\coth\frac{\pi s}{2}.
\tag{2}
$$

Suppose that an even \(W\) and a finite intercept \(B\) satisfy

$$
\operatorname{FP}\int_{\Gamma_a}G(s-t)W(t)\,dt=-B
\quad(s\in\Gamma_a),
\qquad
\int_{\Gamma_a}W(t)\,dt=M\ne0.
\tag{3}
$$

Assume the regular analytic endpoint class and softness at both endpoints: \(W\) begins at order \(3/2\) or higher in the endpoint coordinate. The physical normalization is \(M=-16/\pi\). The theorem does not require positivity of \(W\), vanishing intercept, or invertibility of a Fredholm operator. It is a pointwise obstruction to any finite regular solution of (3), including a compatible solution at an operator resonance if one existed.

The nonzero poles of (2) cannot meet the integration square: \(a(r-t)=2ij\), \(j\ne0\), is impossible for real \(r,t\in[-1,1]\), because its real part first forces \(r=t\). Thus an odd imaginary part of \(a\) is not a kernel collision.

## Nonzero normalization and necessary connection

The [winding moment construction](complex-gap-winding-connection.md) applies for every \(\operatorname{Re}a>0\). The exponential image

$$
\gamma_a(t)=e^{\pi at}
\tag{4}
$$

is embedded, because its modulus is strictly increasing. It passes through \(1\), avoids \(-1\), and has endpoints

$$
q=e^{-\pi a},\qquad q^{-1},\qquad 0<|q|<1.
\tag{5}
$$

The continuous logarithm on the arc is the actual lifted coordinate \(s=at\).

For the centered moment vector \(x\), that construction gives

$$
Q(x)=\mathcal C,\qquad Q(x')=M^2,\qquad
\det[x,x',x'']
=-2M^3\frac{z+1}{\sqrt{(z-q)(z-q^{-1})}}.
\tag{6}
$$

The square root is normalized by \(\sqrt{(z-q)(z-q^{-1})}\sim z\) at infinity and has value \(-1\) at zero on the transported cut. If \(\mathcal C=0\), the Gram identity would force

$$
(z+1)^2=(z-q)(z-q^{-1}),
\tag{7}
$$

because \(M\ne0\). This implies \(q=-1\), impossible in (5). Hence

$$
\mathcal C\ne0,\qquad
h=\frac{M^2}{\pi^2\mathcal C}\ne0.
\tag{8}
$$

Consequently the actual soft moment curve supplies the nondegenerate connection

$$
\frac{d\phi}{du}
=
\begin{pmatrix}
0&\dfrac{1+q}{(u-1)(u+q)}\\[5pt]
\dfrac{h(1+q)}{(u-q)(u+1)}&0
\end{pmatrix}\phi.
\tag{9}
$$

The original reflection and logarithmic translation prescribe one of the three marked characters

$$
\chi_0=(2,1,3),\qquad
\chi_1=(3,1,3),\qquad
\chi_2=(3,1,2),
\tag{10}
$$

according to the transported winding class. This necessity comes from the hypothetical existing moment solution; no inverse reconstruction from arbitrary monodromy is assumed.

The condition \(M\ne0\) is essential to this deduction. Zero-mass homogeneous solutions are not ruled out by dividing (6) by \(M\), and no such division is made for them. The physical normalization already supplies the required nonzero mass.

## Higher-character exclusion on the positive modulus cut

For \(m>1\), write

$$
x=\log\frac{m}{m-1}>0.
\tag{11}
$$

The two finite slit germs correspond to \(w=x\pm i\pi\). The following is a boundary consequence of the actual results used in the principal covering.

**Lip lemma.** Neither \(\chi_1\) nor \(\chi_2\) occurs for any \(h\) on either finite lip of \(m>1\).

First consider the actual \(\chi_2\) branch. Let \(d=1/16\).

| Portion of the positive-\(x\) lip | Actual nonvanishing input |
| --- | --- |
| \(x\ge8\), either lip | The [right-tail theorem](complex-gap-effective-right-tail.md) explicitly includes \(|\operatorname{Im}w|=\pi\), with a strictly positive lower bound for \(|u|\). |
| \(d\le x\le8\), either lip | These are finite segments of the [indented contour](complex-gap-indented-count.md), on which analytic continuation and nonvanishing are certified over every full segment. |
| \(0<x\le d\), upper lip | The [upper-infinity estimate](complex-gap-effective-upper-infinity.md) includes the boundary angles of its upper \(t\)-half-disk and gives \(|u|>3/40\). |
| \(0<x\le d\), lower lip | The actual [lower Fredholm germ](complex-gap-logarithmic-fredholm-collar.md) is analytic on the full disk \(|t|\le1/8\), with \(D\ne0\) and \(S\ne0\). Here \(t=1-e^x<0\) and \(|t|<1/15\). |

The last row is an analytic boundary assertion, not merely the open-half-plane statement in the summary of the Fredholm note. Its estimates give

$$
|D(t)-1|<\frac1{200},\qquad
|S(t)|>\frac{55}{72}\kappa^2,\qquad
\left(\frac{D(t)u}{t}\right)^2=S(t),
\quad \kappa=\frac1{4\pi^2}.
\tag{12}
$$

They hold in the full Taylor disk. The lower principal continuation reaches its negative real \(t\)-axis directly, and \(t\ne0\) at every finite lip point considered here. Thus \(u\ne0\) there. No upper-germ identification is used.

At a hypothetical lip target, the same irreducible canonical-extension uniqueness used in the principal problem identifies its local germ with this actual marked branch. The contact criterion therefore remains valid on each ordinary finite lip. The table covers every \(x>0\), including all seams, and proves the \(\chi_2\) statement.

The exact marked reflection conjugates \((m,h)\), exchanges the two lips, and exchanges \(\chi_1,\chi_2\). It proves the remaining statement. Notice that this lemma concerns \(m>1\); the known target sequence on the negative \(m\)-slit is unaffected.

## Transition across the negative endpoint cut

Fix \(q=-r\), \(0<r<1\). Let \(\mathfrak p_+\) and \(\mathfrak p_-\) be the pole markings transported from \(q=r\) along the upper and lower semicircles, respectively. The two paths differ by one clockwise full turn of the central poles. With the established convention

$$
DCBA=I,\qquad P=CB,
$$

the [exact loop-transport formula](complex-gap-sheet-braid.md) gives, up to simultaneous conjugacy,

$$
\mathcal M_-=\mathcal F(\mathcal M_+),\qquad
\mathcal F(A,B,C,D)=(A,PBP^{-1},PCP^{-1},D).
\tag{13}
$$

This is a statement about two markings of the same rational connection at the same negative \(q\). It does not require a family of soft solutions to exist along either parameter path.

On \(y=\operatorname{tr}(BC)=1\), the character action is

$$
\mathcal F(x,1,z)=(8-x-z,1,x),
\tag{14}
$$

and hence

$$
\chi_0\longmapsto\chi_2
\longmapsto\chi_1
\longmapsto\chi_0.
\tag{15}
$$

The modulus map

$$
m=\left(\frac{1-q}{1+q}\right)^2
\tag{16}
$$

sends this negative cut to \(m>1\). Since the real part of \((1-q)/(1+q)\) is positive, the signs of the imaginary parts of \(m\) and \(q\) are opposite. Thus the upper and lower \(q\)-markings are precisely the two finite \(m>1\) lip markings, in the opposite order.

The lip lemma already excludes \(\chi_1,\chi_2\) in either marking. If the connection had \(\chi_0\) in \(\mathfrak p_+\), (13)–(15) would give the excluded \(\chi_2\) in \(\mathfrak p_-\). If it had \(\chi_0\) in \(\mathfrak p_-\), the inverse transformation would give the excluded \(\chi_1\) in \(\mathfrak p_+\). Therefore

$$
\boxed{\text{None of }\chi_0,\chi_1,\chi_2
\text{ occurs at }q\in(-1,0)
\text{ in either continued lip marking}.}
\tag{17}
$$

## Full straight-gap theorem

Away from the negative \(q\)-cut, [central-circle coercivity](complex-gap-central-coercivity.md) excludes \(\chi_0\), and [the principal contact theorem](complex-gap-principal-contact-exclusion.md) excludes \(\chi_1,\chi_2\). Equation (17) supplies the missing cut itself.

Every finite \(a\) with \(\operatorname{Re}a>0\) has \(0<|q|<1\). The winding construction gives one of the three characters (10), repeated after three logarithmic turns. This remains true on an odd imaginary line by taking either continued lip marking: the original straight exponential arc stays embedded and its kernel has no new pole there. All possibilities are excluded.

**Theorem.** Under the regular endpoint and fixed nonzero mass assumptions (1)–(3), no even straight-gap solution is soft at both endpoints for any \(\operatorname{Re}a>0\).

In particular, on every regular mass-normalized Fredholm branch for which the endpoint series is defined,

$$
\boxed{\mathcal S(a)\ne0\qquad
(\operatorname{Re}a>0),}
\tag{18}
$$

including \(\operatorname{Im}a\in2\mathbb Z+1\). No bound on \(\operatorname{Im}a\), no first-sheet restriction, and no assumption \(B=0\) is used.

This is a theorem about the full reduced kernel and its stated soft-gap class. It does not itself establish the boundary-layer limit of a finite-fugacity saddle or determine that saddle's integration cycle.

## Contour class beyond a straight segment

The same pointwise obstruction applies to a regular centrally symmetric gap arc \(\Gamma\) from \(-a\) to \(a\), with \(\operatorname{Re}a>0\), under the following additional marking hypothesis:

* Its exponential image \(\gamma=e^{\pi\Gamma}\) is an embedded arc.
* Relative to the marked set \(\{0,\infty,q,q^{-1}\}\), that arc is ambient-isotopic to the winding spiral (4), with its continuous logarithm and cusp paths transported in the isotopy.

The isotopy hypothesis is about the actual marked arc, not merely its integer winding in the unpunctured annulus. It includes curved deformations of a winding spiral that retain this marked contour class.

Central symmetry makes the restriction of \(s\mapsto-s\) an orientation-reversing involution of the gap interval, with unique fixed point \(s=0\). Exponential injectivity therefore makes inversion \(z\mapsto1/z\) act on \(\gamma\) with unique fixed point \(1\); the other inversion-fixed point \(-1\) lies off the arc. Exponential injectivity also excludes every nonzero kernel pole \(s-t=2ij\) on \(\Gamma\times\Gamma\).

The finite Cauchy moment construction, constant quadratic invariant, soft derivative invariant, and Wronskian argument are local at the cut and its endpoints and use only the cusp expansions elsewhere. They therefore apply to this regular embedded arc. The stated isotopy transports the square-root sign at zero and the modular peripheral marking to those of the winding spiral. Thus it supplies the same connection (9), the same nonzero normalization (8), and one of the already excluded marked characters.

No assertion is made that every centrally symmetric embedded exponential arc satisfies this isotopy hypothesis. Proper arc isotopy relative to all four marked points is finer than a path homotopy in \(\mathbb C^*\) that is allowed to pass a marked endpoint through an interior part of the path. General pure-braid classes can change the monodromy target beyond the three-cycle generated by the specific inner twist. They require their own marked reduction; the infinite orbit in [the actual tuple braid calculation](complex-gap-actual-tuple-braid-orbit.md) illustrates why a generic braid cannot be replaced by logarithmic periodicity.

## Explicit additional braid condition

The [other pair twist](complex-gap-cut-transition.md), fixing the first trace, acts by

$$
\mathcal G(x,y,z)=
\bigl(x,\ (x^2-1)y+xz+8(1-x),\ 8-z-xy\bigr).
\tag{19}
$$

It sends \(\chi_2=(3,1,2)\) to

$$
\boxed{\mathcal G\chi_2=(3,-2,3),}
\tag{20}
$$

which lies outside the three-element inner-twist cycle. This is explicit character-level data for an additional marked problem. It is not a claim that this braid is realized by an admissible symmetric physical gap, or that the resulting connection satisfies the moment problem.

For clarity, write \(R=D_{\rm r}\), \(C_0=D_{\rm c}\), \(S=D_{\rm s}\), reserving \(\mathcal C\) for the moment invariant. The exact trace and determinant identities are

$$
\begin{aligned}
x&=2-4\pi^2hR^2,&
y&=2+4\pi^2hC_0^2,&
z&=6-xy+4\pi^2S^2,\\
h(C_0^2-R^2)&=S(S+2\pi i hC_0R).
\end{aligned}
\tag{21}
$$

Substituting (20) gives the correlated unsquared data

$$
\boxed{
hR^2=-\frac1{4\pi^2},\qquad
C_0=2\varepsilon R,\qquad
S=\frac{3\varepsilon i}{2\pi},
\qquad \varepsilon\in\{1,-1\}.
}
\tag{22}
$$

Indeed the first two traces give the first two equations and \(z=3\) gives \(S^2=-9/(4\pi^2)\); the last identity in (21) fixes the displayed sign correlation. No existence or physical normalization follows from (22).

## Physical moment test for an uncovered arc class

There is a further concrete necessary condition which retains the actual gap potential. It does not require an isotopy to a straight segment. For any regular centrally symmetric gap whose exponential image is embedded, define

$$
\begin{aligned}
I&=\int_\Gamma s\tanh\frac{\pi s}{2}\,W(s)\,ds,\\
J_0&=\int_\Gamma \operatorname{sech}^2\frac{\pi s}{2}\,W(s)\,ds,\\
J_2&=\int_\Gamma s^2\operatorname{sech}^2\frac{\pi s}{2}\,W(s)\,ds,
\qquad b_0=16\pi B.
\end{aligned}
\tag{23}
$$

These are ordinary finite integrals: the unique inversion-fixed point of the exponential arc is \(1\), so the poles over \(z=-1\) do not lie on \(\Gamma\).

The finite Cauchy transforms obey, at this actual off-arc point,

$$
R_0(-1)=R_2(-1)=0,\qquad
R_1(-1)=-I,
\tag{24}
$$

and, with prime meaning \(\pi z\partial_z\),

$$
R_0'(-1)=\frac\pi2J_0,\qquad
R_1'(-1)=0,\qquad
R_2'(-1)=\frac\pi2J_2.
\tag{25}
$$

The constant moment invariant first gives

$$
\boxed{
\mathcal C=(b_0-I)^2,\qquad
\mu_2=4M+\frac{2b_0I-I^2}{M}.
}
\tag{26}
$$

At a soft point the derivative invariant gives a second, independent identity:

$$
\boxed{
J_0\left(
\pi^2J_0-\frac{\pi^2}{4}J_2+\pi(b_0-I)
\right)=M^2.
}
\tag{27}
$$

To verify (27), choose any local logarithm \(s_*\) over \(z=-1\). For
\(x=(R_0,R_1-sR_0+b_0,R_2-2sR_1+s^2R_0-2b_0s-4R_0)\),
equations (24)–(25) give

$$
Q(x')
=4R_0'^2-R_0'R_2'+2(b_0-I)R_0'.
\tag{28}
$$

All \(s_*\)-dependent terms cancel. Substitution of (25) and the soft identity \(Q(x')=M^2\) proves (27).

In particular, the physical normalization forces

$$
\boxed{J_0\ne0,\qquad M=-16/\pi.}
\tag{29}
$$

For that normalization the second equation of (26) reads explicitly

$$
\mu_2=-\frac{64}{\pi}-2\pi^2BI+\frac{\pi}{16}I^2.
\tag{30}
$$

If an additional marked connection such as (22) is realized by a soft moment curve with the canonical normalization (8), it must also satisfy

$$
(b_0-I)^2=-4M^2R^2,
\tag{31}
$$

together with (23), (27), and the full integral equation. Equations (27)–(31) are necessary conditions on the actual potential and intercept. They expose the normalization information absent from an abstract braid character, without asserting that these finitely many moments suffice to reconstruct a solution.
