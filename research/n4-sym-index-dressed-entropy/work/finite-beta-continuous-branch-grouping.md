# Grouping the physical continuous Bethe branch

Date: 2026-10-20. This note gives an exact grouping mechanism for the physical rank-three continuous Bethe branch of [the current-closure note](finite-beta-bethe-current-closure.md).

The complete three-pair elliptic-gamma weight, restricted to the degree-three fiber branch, is exactly \(C(\lambda+1)^2/\lambda\), with \(C\ne0\). An involution preserving the one-period polyannulus relates the entire twisted meromorphic form at \(\boldsymbol\kappa\) to the form at \(\boldsymbol\kappa^{-1}\). Consequently, every complete inversion-paired group of regular roots selected from this branch has a finite limit along a generic one-parameter logarithmic twist, provided the pair has equal contour incidence. The two physical common-zero points responsible for the explicit pole in equation (23c) of the current-closure note cancel identically as a pair along that note's special twist.

These are grouped identities for the actual physical source. They do not determine the incidence of every component in the original gauge current, prove a joint two-parameter twist limit, or discard proper-face currents. The new deductions below await independent review.

## Exact annulus involution

Keep the physical kernel and multiplier

$$
W(x)=
\frac{\Gamma(tx)\Gamma(t/x)\Gamma(vx)^2\Gamma(v/x)^2}
{\Gamma(x)\Gamma(1/x)},
\qquad
W(px)=\mathcal R(x)W(x),
$$
$$
\mathcal R(px)=\mathcal R(x),\qquad
\mathcal R(x^{-1})=\mathcal R(x)^{-1},\qquad
W(x^{-1})=W(x).
\tag{1}
$$

Here \(tv^2=p^2\), and every gamma and theta nome is the original physical \(p\). In rank \(N\), fix \(z_N=1\), put \(d=N-1\), and use the same quantities as in the current-closure note:

$$
\mathcal W(\mathbf z)=\prod_{i<j}W(z_i/z_j),
\qquad
A_i=\prod_{j\ne i}\mathcal R(z_i/z_j),
$$
$$
\Psi_{\boldsymbol\kappa}
=\frac{\mathcal W(\mathbf z)}
{\prod_{i=1}^d(1-\kappa_iA_i)}
\prod_{i=1}^d\frac{dz_i}{2\pi i z_i}.
\tag{2}
$$

Define the holomorphic involution

$$
J(\mathbf z)=\left(\frac p{z_1},\ldots,\frac p{z_d}\right).
\tag{3}
$$

It preserves the open polyannulus \(|p|<|z_i|<1\). Internal pair factors are inverted, while each pair with the fixed vertex is inverted and shifted once. Therefore

$$
\mathcal W(J\mathbf z)
=\frac{\mathcal W(\mathbf z)}{\prod_{i=1}^d A_i(\mathbf z)},
\qquad
A_i(J\mathbf z)=A_i(\mathbf z)^{-1}.
\tag{4}
$$

The pullback logarithmic volume contributes \((-1)^d\). Rewriting the inverted denominators contributes the same sign, so the exact identity is

$$
\boxed{
J^*\Psi_{\boldsymbol\kappa}
=\left(\prod_{i=1}^d\kappa_i\right)^{-1}
\Psi_{\boldsymbol\kappa^{-1}}.
}
\tag{5}
$$

It is an identity of meromorphic forms, not merely an equality at ordinary Bethe roots. In particular, it remains valid after the physical denominators are cleared as in equation (17) of the current-closure note.

Let \(\mathcal C_{[d]}\) be that note's full product of annular boundaries. The map \(J\) exchanges each corner torus with its complementary corner. The orientation sign \((-1)^d\) and the complementary-corner coefficient cancel:

$$
J_*\mathcal C_{[d]}=\mathcal C_{[d]}.
\tag{6}
$$

Whenever the corner integrals are nonsingular, and thereafter under a common equivariant continuation, (5) gives

$$
J_{[d]}(\boldsymbol\kappa)
=\left(\prod_i\kappa_i\right)^{-1}
J_{[d]}(\boldsymbol\kappa^{-1}).
\tag{7}
$$

For a logarithmic twist \(\kappa_i=e^{\epsilon\eta_i}\), the centered expression

$$
\exp\!\left(\frac{\epsilon}{2}\sum_i\eta_i\right)
J_{[d]}(e^{\epsilon\boldsymbol\eta})
\tag{8}
$$

is even in \(\epsilon\). This symmetry cancels odd Laurent poles in an invariant grouping. It does not by itself exclude even negative powers in higher rank, and it is not a statement that the proper-face terms in the exact cap identity vanish.

## Degree-three fiber

Now set \(N=3\) and

$$
a=\frac pv,\qquad t=a^2.
\tag{9}
$$

Use additive notation on \(E=\mathbb C^*/p^{\mathbb Z}\), writing \(\alpha\) for the point represented by \(a\). The multiplier has divisor

$$
(\mathcal R)
=2[\alpha]+[-2\alpha]-2[-\alpha]-[2\alpha].
\tag{10}
$$

A generic fiber \(\mathcal R(q)=\lambda\) consists of three points \(q_1,q_2,q_3\) with

$$
q_1+q_2+q_3=0\quad\text{in }E.
\tag{11}
$$

Choose lifts with sum zero. Quotient gauge coordinates are

$$
Q=q_1,\qquad P=q_1+q_2=-q_3.
\tag{12}
$$

Then

$$
A_1=\frac{\mathcal R(q_2)}{\mathcal R(q_3)},\qquad
A_2=\frac{\mathcal R(q_1)}{\mathcal R(q_2)}.
\tag{13}
$$

Thus the ordered fiber triples give the continuous branch \(A_1=A_2=1\). Let \(\mathcal C\) denote its compact normalization. All identities below can first be proved away from ramification, collisions, and the fibers \(\lambda=0,\infty\), and then continued meromorphically on \(\mathcal C\).

A useful algebraic realization is obtained from

$$
y^2=4x^3-g_2x-g_3.
\tag{14}
$$

Let \(L(x)=\mu x+b\) be the tangent line at \(\alpha\), so the functions \(y-L(x)\) and \(y+L(x)\) have zero divisors \(2[\alpha]+[-2\alpha]\) and \(2[-\alpha]+[2\alpha]\). Since \(\mathcal R(0)=-1\),

$$
\boxed{
\mathcal R(q)=-\frac{y(q)-L(x(q))}{y(q)+L(x(q))}.
}
\tag{15}
$$

Writing \(h=(1-\lambda)/(1+\lambda)\), the fiber is the intersection with the line \(y=hL(x)\), and its three \(x\)-coordinates solve

$$
P_h(x)=
4x^3-h^2\mu^2x^2-(g_2+2h^2\mu b)x-(g_3+h^2b^2)=0.
\tag{16}
$$

This makes the degree-three fiber and its group-sum relation explicit. It does not replace the original elliptic-gamma source.

## Exact norm of the full source

On the continuous branch, the raw physical weight is

$$
\mathcal W_{\mathcal C}
=W(P)W(Q)W(P-Q)
=\prod_{i=1}^3W(q_i).
\tag{17}
$$

This product is independent of the choice of zero-sum lifts. An integer period shift of a fiber point multiplies its \(W\)-factor by \(\lambda\) to the corresponding power; the powers sum to zero by the lift constraint. The product is also symmetric in the three fiber points. Hence it descends from the ordered branch to a single-valued meromorphic function of \(\lambda\).

The only possible poles arise from the physical chiral divisor classes

$$
\{\pm\alpha,\pm2\alpha\},
\tag{18}
$$

which lie in the fibers \(\lambda=0,\infty\). At \(\lambda=0\), the fiber is \((\alpha,\alpha,-2\alpha)\). Choose a local logarithmic coordinate so that

$$
\mathcal R(te^u)=\frac{c_t}{u}[1+O(u)],
\qquad
W(te^u)=\frac{K_t}{u}[1+O(u)],
\tag{19}
$$

with \(c_t,K_t\ne0\). The factors \(W(a)\) are finite and nonzero. Inversion gives \(\mathcal R(t^{-1}e^\xi)=-\xi/c_t+O(\xi^2)\). Therefore

$$
\mathcal W_{\mathcal C}(\lambda)
=\frac{C}{\lambda}[1+O(\lambda)],
\qquad
C=\frac{K_tW(a)^2}{c_t}\ne0.
\tag{20}
$$

Simultaneous inversion of all three fiber points gives

$$
\mathcal W_{\mathcal C}(\lambda^{-1})
=\mathcal W_{\mathcal C}(\lambda).
\tag{21}
$$

Thus there is also at most a simple pole at infinity. Finally, \(\mathcal R(0)=-1\), and the vector contribution gives a zero of order two at the identity:

$$
W(e^u)=O(u^2).
\tag{22}
$$

Taking the product over the fiber yields a zero of order at least two at \(\lambda=-1\). This remains true if that fiber ramifies: the product of the local inverse branches of an order-two zero still has order two in the base parameter.

A meromorphic function on \(\mathbb P^1_\lambda\) with only these two simple poles and this double zero is fixed by (20). Hence

$$
\boxed{
\mathcal W_{\mathcal C}(\lambda)
=C\,\frac{(\lambda+1)^2}{\lambda}
=\frac{4C}{1-h^2}.
}
\tag{23}
$$

Equation (23) retains the full elliptic-gamma kernel. The infinitely many descendant divisors do not supply additional pole locations on the elliptic fiber; lift invariance in (17) is needed before making this compactness argument.

## Selected root and excess residue

Write

$$
d_i=\left.\frac{d}{dq}\log\mathcal R(q)\right|_{q=q_i}.
\tag{24}
$$

Differentiating the fiber sum (11) gives

$$
\frac1{d_1}+\frac1{d_2}+\frac1{d_3}=0.
\tag{25}
$$

This is valid meromorphically. It can also be checked directly from (16):

$$
d_i=\frac{P_h'(x_i)}{(h^2-1)L(x_i)},
\tag{26}
$$

and the degree-one numerator \(L\) has vanishing sum \(\sum_iL(x_i)/P_h'(x_i)\) by polynomial interpolation.

On a regular part of \(\mathcal C\), let \(H=A_1-1\) be a transverse coordinate. The first normal coefficient of the second equation is

$$
A_2-1=\phi H+O(H^2),\qquad
\phi=\frac{d_1}{d_3}.
\tag{27}
$$

For \(\kappa_i=e^{\epsilon\eta_i}\), the ordinary roots approaching this branch are selected, to first order, by

$$
\phi=\frac{\eta_2}{\eta_1}.
\tag{28}
$$

The sign of \(H\sim-\epsilon\eta_1\) does not change this selection equation. A generic direction means that (28) has distinct regular solutions on the normalized branch, avoids physical poles and the exceptional points where this transverse chart fails, and has \(d\phi\ne0\) at its selected points. This excludes a finite exceptional set of directions for a nonconstant \(\phi\).

The physical two-form is

$$
\Omega=\mathcal W\,dP\wedge dQ
=\frac{\mathcal W}{d_2+d_3}\,dH\wedge dq_1
\quad\text{on }H=0.
\tag{29}
$$

The one-form governing the leading excess residue is therefore

$$
\omega=\frac{\mathcal W_{\mathcal C}}{d_2+d_3}\,dq_1.
\tag{30}
$$

With the \(dH\wedge dq_1\) orientation in (29), taking the transverse residue gives the leading term

$$
\frac1\epsilon\,
\frac{\omega}{\eta_2-\eta_1\phi}.
\tag{31}
$$

In particular, at every generic selected point the individual ordinary residue is meromorphic in \(\epsilon\) with at most a simple pole. The analytic implicit-function theorem applied to \(H/\epsilon\) and the remaining divided equation gives this assertion without assuming a nonzero limiting two-dimensional Jacobian.

## Pairwise finite limit

The involution on the compact branch is simultaneous inversion,

$$
\iota(q_1,q_2,q_3)=(-q_1,-q_2,-q_3),
\qquad
\lambda\longmapsto\lambda^{-1}.
\tag{32}
$$

Because \(\mathcal R(-q)=\mathcal R(q)^{-1}\), its logarithmic derivative is even:

$$
d_i\circ\iota=d_i.
\tag{33}
$$

Consequently

$$
\phi\circ\iota=\phi,\qquad
\iota^*\omega=-\omega.
\tag{34}
$$

Every generic selected point therefore has an inversion partner selected by the same twist direction, and the leading excess residues cancel. Equivalently, the complete trace satisfies

$$
\boxed{\operatorname{Tr}_\phi\omega=0.}
\tag{35}
$$

This identity holds for every generic direction; it does not require a symmetric choice \(\eta_1=\eta_2\).

There is also an exact finite-twist version using the annulus representative \(J\). Let \(R(\epsilon)\) be the local ordinary residue of one root continued along the logarithmic twist, and let \(R_J(\epsilon)\) be the residue of the partner whose limiting point is its image under \(J\). Equation (5) gives

$$
R_J(\epsilon)
=e^{-\epsilon(\eta_1+\eta_2)}R(-\epsilon).
\tag{36}
$$

If

$$
R(\epsilon)=\frac{r_{-1}}\epsilon+r_0+O(\epsilon),
\tag{37}
$$

then

$$
\boxed{
R(\epsilon)+R_J(\epsilon)
=2r_0+(\eta_1+\eta_2)r_{-1}+O(\epsilon).
}
\tag{38}
$$

Thus each complete pair has a finite limit. Any finite complete group of these pairs has a finite limit as well. If local residues carry contour multiplicities, the argument requires equal multiplicities for the two partners. The involution preserves the full annular corner current, so an equivariant localization of that current respects this pairing; equation (38) is not an independent proof that a chosen transport of the original gauge cycle has already produced that localization.

The centered pair is even in \(\epsilon\). The finite value in (38) can still depend on the logarithmic twist direction, and this argument does not identify it with a path-independent two-variable continuation.

## Exact cancellation of the physical base pair

There is a sharper statement for the actual common zero studied in the current-closure note. Its two annulus representatives are

$$
z_*=(t,a),
\qquad
Jz_*=\left(\frac pt,\frac pa\right)
=\left(\frac pt,v\right).
\tag{39}
$$

Both lie strictly inside the physical one-period polyannulus. The first has the scalar-pole realization used in that note; its image has the corresponding doubled-flavor realization.

Let \(c=c_tc_a\ne0\) and \(p_0=p_0(0,0)\ne0\) be precisely the local units of equations (23a)--(23c) there. For \(\kappa_2=1\), \(\kappa_1\ne1\) near one, its cleared local residue is

$$
R_*(\kappa_1,1)
=\frac{p_0}{2c(1-\kappa_1)}.
\tag{40}
$$

The meromorphic-form identity (5) is valid at the cleared common zeros, and \(J\) preserves the two denominator groups up to nonzero analytic units. Therefore

$$
R_{J*}(\kappa_1,1)
=\kappa_1^{-1}R_*(\kappa_1^{-1},1)
=-\frac{p_0}{2c(1-\kappa_1)}.
\tag{41}
$$

It follows exactly that

$$
\boxed{
R_*(\kappa_1,1)+R_{J*}(\kappa_1,1)=0.
}
\tag{42}
$$

This identifies a concrete physical partner for the previously isolated divergence. The cancellation does not need an unidentified proper-face term if these two base contributions occur with equal incidence. Different assigned incidences would leave a residual multiple of (40), and then the rest of the transported current must still be retained.

The generic-direction argument in (38) and the special common-zero identity (42) are distinct statements: the latter lies on an exceptional twist direction and is established directly from the exact cleared residue.

## Remaining current

The original rank-three index is the cap-completed current

$$
\mathcal I_3
=\frac{\mathcal I_1^2}{3!}
\left[
\kappa_1\kappa_2J_{\{1,2\}}
+\kappa_1(1-\kappa_2)J_{\{1\}}
+\kappa_2(1-\kappa_1)J_{\{2\}}
+(1-\kappa_1)(1-\kappa_2)J_\varnothing
\right].
\tag{43}
$$

Equations (5), (23), (38), and (42) improve the control of its genuinely grouped branch contributions. They do not turn a prescribed partial set of roots into a complete current. What remains is the incidence of all localized components, the treatment of the exceptional twist directions beyond (42), and the proper-face limits needed to identify the result with (43). In larger rank, even Laurent poles and higher-dimensional continuous loci remain outside the rank-three argument.

The localization of continuous Bethe branches is discussed in [Cabo-Bizet--Li, Section 2.4](https://arxiv.org/html/2411.12018). The identities proved here use the physical fiber geometry and annular reflection directly; they do not assume a general prescription for assigning continuous-branch residues from that discussion.

For the complementary local calculation, [the Bethe Gaussian normal-form note](finite-beta-bethe-gaussian-normal-form.md) evaluates the basic noncompact completion. The present note treats an actual critical fiber outside that completion; both retain the unresolved difference from the full physical current.
