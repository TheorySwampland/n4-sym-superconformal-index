# Hesse rigidity and the regular Bethe Jacobian

Date: 2026-10-23. Every regular Hong–Liu configuration in the one-nome torsion problem has a nonzero reduced Bethe Jacobian, at every rank and every allowed modulus. The proof extends the Hesse divisor argument to first-order deformations. The resulting map is an étale cover of a smooth cubic; its existence prevents the target cubic from deforming, and the fixed center removes the remaining translation. Thus there is no additional degenerate regular Hong–Liu sector. Continuous theta-section families and excluded pole or collision strata remain outside this statement. The entry was read in full. This new derivation awaits separate review.

## Statement and coordinate

Use the notation of [the Hesse classification](one-nome-hesse-classification-31.md):

$$
E=\mathbb C/(\mathbb Z+\omega\mathbb Z),\qquad
a=\frac13,\qquad \Im\omega>0,
$$
$$
S(z)=-\left[\frac{\theta_0(z+a;\omega)}{\theta_0(z-a;\omega)}\right]^3,
\qquad B_i(u)=\prod_{j=1}^NS(u_i-u_j),
\qquad B_i(u)=(-1)^{N-1}.
\tag{1}
$$

Here regular means that the points are distinct and that no difference is congruent to $a$ or $-a$. Let their unordered divisor be a coset $u_0+H$ of an order-$N$ subgroup $H\subset E$, and fix its Abel sum. Then

$$
\boxed{
\ker d\bigl(\log B_1,\ldots,\log B_N\bigr)
=\mathbb C(1,\ldots,1).
}
\tag{2}
$$

Equivalently, after imposing $\sum_i\delta u_i=0$, the derivative of any independent reduced Bethe system has zero kernel. In particular the usual $(N-1)\times(N-1)$ reduced Jacobian is nonzero. The rank-one case is interpreted with the empty reduced determinant equal to one.

There is no extra common-multiplier tangent hidden by choosing the equations in (1). Indeed $S(z)S(-z)=1$ and $S(0)=1$, so $\prod_i B_i=1$ identically. A tangent annihilating all $d\log(B_i/B_N)$ therefore has equal $d\log B_i$, whose sum is zero; all are zero in characteristic zero.

Write the fixed-center theta section as

$$
Q(z)=\prod_i\theta_0(z-u_i;\omega),\qquad
\sum_i u_i=0,
$$

with the same harmless fixed center gauge as in the classification. On
$\widetilde E=\mathbb C/(\mathbb Z+3\omega\mathbb Z)$ it is a section of a fixed degree-$3N$ line bundle $L$. Translation $A:Q(z)\mapsto Q(z+a)$ satisfies $A^3=1$. For $\zeta=e^{2\pi i/3}$ put

$$
Q_j=\frac13\sum_{k=0}^2\zeta^{-jk}A^kQ,
\qquad AQ_j=\zeta^jQ_j,
\qquad Q=Q_0+Q_1+Q_2.
\tag{3}
$$

Every regular Hong–Liu section has all three components nonzero. For $3\nmid N$ this follows from the deck transformation cycling the components. For $3\mid N$, the [disjoint-sector argument](one-nome-fusion-normal-closure-33.md) gives a theta lift of an element of $H$ that acts on $Q$ by a nonzero scalar and cyclically permutes its three $A$-components. One missing component would then force all three to vanish. That argument uses only subgroup regularity and the theta-group commutator; it does not assume a nonzero Jacobian.

## Divisor saturation over dual numbers

Let $R=\mathbb C[\epsilon]/(\epsilon^2)$. Suppose a tangent vector $v_i$, with $\sum_i v_i=0$, annihilates the reduced Bethe equations. Set

$$
u_i(\epsilon)=u_i+\epsilon v_i,
\qquad Q_\epsilon(z)=\prod_i\theta_0(z-u_i(\epsilon);\omega).
\tag{4}
$$

This is a section of $L_R=L\otimes R$, since the sum of the roots remains fixed. Let $Q_{j,\epsilon}$ be its components (3). The root equations hold modulo $\epsilon^2$ and give

$$
Q_\epsilon(u_i(\epsilon)+a)^3+
Q_\epsilon(u_i(\epsilon)-a)^3=0.
\tag{5}
$$

They also hold at the three lifted roots on $\widetilde E$. The Fourier identity

$$
Q_\epsilon^3+(AQ_\epsilon)^3+(A^2Q_\epsilon)^3
-3Q_\epsilon(AQ_\epsilon)(A^2Q_\epsilon)
=27Q_{0,\epsilon}Q_{1,\epsilon}Q_{2,\epsilon}
\tag{6}
$$

shows that their product vanishes at each lifted root of $Q_\epsilon$. At the undeformed root, exactly one component is zero and the other two are nonzero. Those latter values are units in $R$. Hence the same unique component vanishes at the deformed root, with no change of assignment.

At the original solution, the divisor saturation in the classification assigns exactly $N$ of the $3N$ lifted roots to each component. Translation by $a$ supplies three distinct zeros for each assignment. Thus $Q_{j,\epsilon}$ vanishes on a degree-$3N$ relative divisor consisting of $3N$ disjoint sections. Its reduction has precisely those simple zeros. Locally, a section whose reduction has a simple zero has a unique first-order zero, by division by its nonzero first derivative. Therefore these are the entire zero divisor of $Q_{j,\epsilon}$, with multiplicity one. The three component divisors remain disjoint.

At a root assigned to $Q_{j,\epsilon}$, the other two components sum to zero because $Q_\epsilon=0$. Their cubes therefore sum to zero. Cubing removes the $A$-eigencharacters, so the same assertion holds at the other two points of that assignment's orbit. Consequently

$$
F_\epsilon:=Q_{0,\epsilon}^3+Q_{1,\epsilon}^3+Q_{2,\epsilon}^3
$$

vanishes on the complete degree-$9N$ divisor of
$P_\epsilon:=Q_{0,\epsilon}Q_{1,\epsilon}Q_{2,\epsilon}$.
This divisibility is scheme-theoretic: near each simple zero, use its first-order local coordinate; elsewhere $P_\epsilon$ is invertible. Their quotient is therefore a global function on the proper connected curve $\widetilde E_R$, hence an element of $R$. Thus

$$
\boxed{
Q_{0,\epsilon}^3+Q_{1,\epsilon}^3+Q_{2,\epsilon}^3
=\lambda_\epsilon Q_{0,\epsilon}Q_{1,\epsilon}Q_{2,\epsilon},
\qquad \lambda_\epsilon=\lambda+\epsilon\dot\lambda.
}
\tag{7}
$$

The components have no common zero, also over $R$, because at every point one of their reductions is nonzero. Equation (7) gives a morphism

$$
\Phi_\epsilon:\widetilde E_R\longrightarrow
C_{\lambda_\epsilon},\qquad
z\longmapsto[Q_{0,\epsilon}(z):Q_{1,\epsilon}(z):Q_{2,\epsilon}(z)],
\tag{8}
$$

where $C_\lambda$ is the Hesse cubic
$X^3+Y^3+Z^3-\lambda XYZ=0$.
Its reduction $\Phi$ is a degree-$N$ étale map between smooth genus-one curves, and $\lambda^3\ne27$, by the classification. In particular the target deformation in (8) remains smooth.

## A fixed étale source forces a trivial target deformation

The needed deformation fact has a direct local proof. Let $f:X\to Y$ be an étale map of degree $N$ between compact smooth complex curves. Suppose $f$ extends from the constant first-order source $X_R$ to a first-order target deformation $Y_\epsilon$. Choose small coordinate sets $U_\alpha\subset Y$ over which the cover splits into $N$ sheets and the target deformation is trivial. Write its transition changes as vector fields $v_{\alpha\beta}\in\Gamma(U_\alpha\cap U_\beta,T_Y)$.

The local first-order changes of the map are sections $s_\alpha$ of $f^*T_Y$. Their matching condition says that $f^*v_{\alpha\beta}$ is the corresponding difference of $s_\alpha,s_\beta$. Sum these sections over the $N$ inverse sheets. This trace is a vector field on $U_\alpha$ and gives

$$
N v_{\alpha\beta}
=\operatorname{Tr}_f(s_\beta)-\operatorname{Tr}_f(s_\alpha).
\tag{9}
$$

Dividing by $N$ makes the target transition cocycle a coboundary. The target deformation is therefore abstractly trivial. Equivalently, pullback on the relevant first-order deformation class is injective because its composition with trace is multiplication by $N$.

Apply this fact to (8). It follows that the infinitesimal variation of $C_{\lambda_\epsilon}$ is abstractly trivial. This conclusion uses the fixed source and the étale map, not merely constancy of the coarse $j$-invariant. At a cubic with extra automorphisms, a first derivative of $j$ alone would not suffice.

## The Hesse direction is never infinitesimally trivial

We now show directly that abstract triviality forces $\dot\lambda=0$. The point $P_0=[0:1:-1]$ is a flex section throughout the smooth Hesse family, and its tangent cuts out $3P_0$. Thus

$$
\mathcal O_{C_{\lambda_\epsilon}}(1)\simeq\mathcal O(3P_0).
\tag{10}
$$

An abstract trivialization can be adjusted by an infinitesimal translation to preserve $P_0$. It then preserves (10), so the complete degree-three embedding identifies the family with a first-order projective coordinate change of the original cubic. The basic flex and embedding geometry is also recorded in [Artebani–Dolgachev, section 2](https://arxiv.org/abs/math/0611590); the infinitesimal calculation below is explicit.

Put $F=X^3+Y^3+Z^3-\lambda XYZ$. If the variation were projectively trivial, there would be linear forms $\ell_X,\ell_Y,\ell_Z$ and a scalar multiple of $F$ such that $-\dot\lambda XYZ$ is their infinitesimal coordinate variation. Euler's identity absorbs the scalar multiple of $F$ into the diagonal linear forms. Hence

$$
-\dot\lambda XYZ
=\ell_X F_X+\ell_Y F_Y+\ell_Z F_Z.
\tag{11}
$$

Write $\ell_i=\sum_j a_{ij}X_j$. Off-diagonal terms $a_{ij}X_jF_{X_i}$ with $i\ne j$ contain neither $XYZ$ nor a pure cube. The coefficients of $X^3,Y^3,Z^3$ on the right of (11) are therefore $3a_{XX},3a_{YY},3a_{ZZ}$, so all three diagonal coefficients must vanish. But the $XYZ$ coefficient is then $-\lambda(a_{XX}+a_{YY}+a_{ZZ})=0$. Thus

$$
\boxed{\dot\lambda=0.}
\tag{12}
$$

This is the nonvanishing of the Hesse family's Kodaira–Spencer direction, established without differentiating its ramified $j$-map.

## The center removes the remaining translation

With (12), both source and target in (8) are fixed to first order. A first-order deformation of $\Phi$ is a global section of $\Phi^*T_{C_\lambda}$. The tangent bundle of a smooth genus-one curve is trivial, so this space is one-dimensional. Since $\Phi$ is étale, every such section is induced by a unique constant translation vector $v$ on $\widetilde E$. Consequently

$$
\Phi_\epsilon=\Phi\circ T_{\epsilon v}
\quad\text{to first order}.
\tag{13}
$$

The line $X+Y+Z=0$ cuts out the same three distinct flexes on the now fixed cubic. Its pullback is precisely the divisor of $Q_\epsilon$. Equation (13) therefore translates all its $3N$ roots by $-\epsilon v$, and downstairs all $N$ holonomies have velocity $-v$. Their fixed Abel sum gives $Nv=0$ in the tangent space, so $v=0$. Thus all $v_i$ in (4) vanish.

This proves the reduced statement in (2). For an arbitrary tangent, subtract its mean velocity; the Bethe equations depend only on differences, and the resulting fixed-center tangent is zero. Hence the full kernel consists exactly of common translations, as asserted.

## Consequence and remaining global issue

Every regular Hong–Liu root is a simple zero of the anchored reduced Bethe system. Together with the classification and the disjoint-sector argument, this removes a degenerate regular Hong–Liu remainder from a global trace formula. It also replaces rank-dependent Jacobian estimates when only nonvanishing is needed; it supplies no quantitative lower bound on the determinant as rank increases.

The theorem does not turn a local positive orientation into a globally known incidence coefficient. The [regular physical trace](one-nome-regular-physical-trace-35.md) uses this transversality while retaining its undetermined global incidence weights; its [wall pairing](one-nome-global-wall-pairing-35.md) identifies the corresponding current relation. A physical residue trace must also retain the complete nome-shift aggregate, the continuous-family periods, and any excluded pole or collision contributions. No cancellation or pressure for that full signed sum follows from transversality alone.
