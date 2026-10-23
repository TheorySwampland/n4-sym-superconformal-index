# Reduced regular family and its normal residue pairing

Date: 2026-10-23. The complete regular Bethe scheme at the torsion point is reduced: it consists of simple Hong–Liu points and, when $N=3K$, three disjoint smooth open subsets of $\mathbb P^{2K-1}$. Each continuous component has Bethe Jacobian rank exactly $K$. Its normal Hessian is an explicit perfect residue pairing on the quotient elliptic curve, and its determinant is a nonzero constant divided by the elliptic resultant of the two occupied theta components. These statements remove hidden normal multiplicities and identify the normal determinant's boundary divisor. They do not evaluate a continuous period or determine the physical contour incidence. The entry was reread in full. The new analytic derivation awaits separate review.

## Regular scheme

Keep the reduced torsion operators from [the classification](one-nome-hesse-classification-31.md):

$$
E=\mathbb C/(\mathbb Z+\omega\mathbb Z),\qquad a=\frac13,
\qquad
B_i=\prod_{r=1}^N S(u_i-u_r),
$$
$$
S(z)=-\left[\frac{\theta_0(z+a;\omega)}{\theta_0(z-a;\omega)}\right]^3,
\qquad
\chi_i=\frac{B_i}{(-1)^{N-1}},\qquad \chi_i=1.
\tag{1}
$$

Regularity means distinct $u_i$ and no difference equal to $a$ or $-a$ on $E$. Fix the Abel sum and write

$$
Q(z)=\prod_i\theta_0(z-u_i;\omega).
$$

The fixed-sum symmetric holonomy space is the complete linear system $\mathbb P H^0(E,L)$ for a degree-$N$ line bundle $L$. Away from repeated roots, its local root coordinates and its section coefficients are equivalent analytic coordinates, modulo the finite free relabeling action.

Suppose $N=3K$. Translation $A:Q(z)\mapsto Q(z+a)$ preserves $L$ and has eigenvalues $1,\zeta,\zeta^2$, where $\zeta=e^{2\pi i/3}$. Put

$$
V_j=\ker(A-\zeta^j),\qquad \dim V_j=K,
\qquad Q=Q_0+Q_1+Q_2,\quad Q_j\in V_j.
\tag{2}
$$

Consider the component $Q_0=0$ and its regular open subset. The other two components are nonzero, and at every zero $u_i$ of $Q$,

$$
Q_1(u_i)=-Q_2(u_i)\ne0.
\tag{3}
$$

Indeed, a common zero of $Q_1,Q_2$ would generate an entire $a$-orbit of zeros of $Q$, violating regularity.

There is an exact local equation, not merely its linearization. Since $Q(u_i)=0$,

$$
\boxed{
1-\chi_i
=1+\frac{(AQ)(u_i)^3}{(A^2Q)(u_i)^3}
=\frac{27Q_0(u_i)Q_1(u_i)Q_2(u_i)}{(A^2Q)(u_i)^3}.
}
\tag{4}
$$

Choose a basis $R_1,\ldots,R_K$ of $V_0$ and normal coordinates $t_b$ so that $Q_0=\sum_b t_bR_b$. The denominators and the last two numerator factors in (4) are units in a neighborhood of a regular family point. Consequently

$$
1-\chi_i=\sum_{b=1}^K M_{ib}(Q)t_b
\tag{5}
$$

with holomorphic coefficients. The matrix $M$ has rank $K$ at the family point. To prove this, if $R\in V_0$ vanishes at all $N$ roots of $Q$, then $R/Q$ is a global holomorphic function on $E$, so $R=cQ$. But $R\in V_0$ and $Q\in V_1\oplus V_2$ force $c=0$. Thus evaluation on these roots is injective on $V_0$.

Select a nonzero $K\times K$ minor of $M$. It stays invertible locally, so (5) and its local left inverse give equality of analytic ideals:

$$
\boxed{(1-\chi_1,\ldots,1-\chi_N)=(t_1,\ldots,t_K).}
\tag{6}
$$

The product relation $\prod_i\chi_i=1$ implies that the left side agrees locally with the ideal of any independent reduced Bethe system. Hence (6) proves scheme-theoretic reducedness, not just equality of solution sets. The tangent kernel has dimension $2K-1$ after the Abel constraint, and the Jacobian has rank $K$.

The same argument applies cyclically to the other missing component. Two such families cannot intersect on the regular locus: two zero components would make $Q$ a pure translation eigensection, whose divisor contains full $a$-orbits. Regular Hong–Liu divisors are disjoint from these families, and [the rigidity theorem](one-nome-hesse-rigidity-35.md) makes every such point simple. Thus

$$
\boxed{
\begin{array}{ll}
3\nmid N:&\text{the regular scheme consists of simple Hong--Liu points};\\[2pt]
N=3K:&\text{it is the disjoint union of those simple points and three}\
&\text{smooth reduced regular opens of }\mathbb P^{2K-1}.
\end{array}}
\tag{7}
$$

No nilpotent thickening or embedded component remains on this regular locus.

## Normal Hessian in theta coordinates

We use the unscaled logarithmic Jacobian $J_{ir}=\partial_{u_r}\log B_i$. A convention inserting $1/(2\pi i)$ rescales the normal determinant by $(2\pi i)^{-K}$. Since $S(z)S(-z)=1$, the derivative $g(z)=(\log S)'(z)$ is even. Thus the off-diagonal entries $J_{ir}=-g(u_i-u_r)$ are symmetric, and the local one-form

$$
\alpha=\sum_i\log\chi_i\,du_i
\tag{8}
$$

on the fixed-center chart is closed, with branches chosen so that all logarithms vanish on the family. Its local primitive is the Bethe potential, and its Hessian vanishes precisely on the family tangent directions.

For the missing-zero component set $P_i=Q_1(u_i)$. At its roots,

$$
(AQ)(u_i)=i\sqrt3\,P_i,
\qquad (A^2Q)(u_i)=-i\sqrt3\,P_i.
$$

For a section variation $\delta Q$, write $R=\pi_0\delta Q\in V_0$. Equation (4) gives the exact first derivative

$$
\delta\log B_i=-3i\sqrt3\,\frac{R(u_i)}{P_i},
\qquad
\delta u_i=-\frac{\delta Q(u_i)}{Q'(u_i)}.
\tag{9}
$$

Choose the normal section variations $\delta Q=R_a$. They satisfy the fixed Abel constraint because they vary a section of the fixed line bundle. The induced normal Hessian is therefore

$$
\boxed{
\mathcal H_{ab}
=3i\sqrt3\sum_{Q(u_i)=0}
\frac{R_a(u_i)R_b(u_i)}{Q'(u_i)Q_1(u_i)}.
}
\tag{10}
$$

This is already a finite formula for the whole component. It is invariant under adding an infinitesimal section gauge $cQ$ to a tangent lift because the tangent directions lie in the kernel of the symmetric Jacobian. Under a common rescaling of $Q$ and the varied section it gives the same holonomy Hessian.

To expose the normal determinant, apply the residue theorem to the elliptic differential

$$
\frac{R_a(z)R_b(z)}{Q(z)Q_1(z)}\,dz.
\tag{11}
$$

The component divisors are disjoint from the divisor of $Q$ at a regular point. Its poles lie at zeros of $Q$ and of $Q_1$. At the latter, $Q=Q_2$. Hence (10) equals minus $3i\sqrt3$ times the complete residue at the divisor of $Q_1$ of
$R_aR_b\,dz/(Q_1Q_2)$.

## Quotient-curve residue pairing

Let

$$
\pi:E\longrightarrow E'=E/\langle a\rangle
=\mathbb C/(\tfrac13\mathbb Z+\omega\mathbb Z).
$$

Choose the holomorphic differential on $E'$ whose pullback is $dz$. The translation linearization descends $L$ to a degree-$K$ bundle $L_0$ on $E'$, and its other eigenspaces descend to

$$
V_j=H^0(E',L_j),\qquad L_j=L_0\otimes\eta_j,
\qquad \eta_1\eta_2\simeq\mathcal O,
\tag{12}
$$

where $\eta_1,\eta_2$ are the two nontrivial flat three-torsion characters of this cover. In particular $L_0^2\simeq L_1L_2$. The differential $R_aR_b\,dz/(Q_1Q_2)$ is translation invariant and descends to $E'$. Each residue downstairs has three identical preimages upstairs. Therefore

$$
\boxed{
\mathcal H_{ab}
=-9i\sqrt3\sum_{v\in\operatorname{div}_{E'}(Q_1)}
\operatorname{Res}_v
\frac{R_aR_b}{Q_1Q_2}\,dz.
}
\tag{13}
$$

If the $K$ zeros $v_1,\ldots,v_K$ of $Q_1$ downstairs are simple, this reads

$$
\boxed{
\mathcal H_{ab}
=-9i\sqrt3\sum_{j=1}^K
\frac{R_a(v_j)R_b(v_j)}{Q_2(v_j)Q_1'(v_j)},
}
\tag{14}
$$

where local frames are understood; the quotient is frame independent. Equation (13), with ordinary higher-order residues, also covers multiple zeros of $Q_1$. A repeated component zero is not by itself a failure of the original regularity condition.

The pairing (13) is perfect whenever $Q_1,Q_2$ have no common zero. Put $D=\operatorname{div}_{E'}(Q_1)$. The restriction sequence has kernel

$$
L_0(-D)=L_0L_1^{-1}\simeq\eta_1^{-1}.
$$

A nontrivial degree-zero line bundle on an elliptic curve has no section: a nonzero section would have a zero-free degree-zero divisor and trivialize it. Its first cohomology also vanishes by Serre duality, because the canonical bundle is trivial. Therefore restriction is an isomorphism

$$
\boxed{H^0(E',L_0)\xrightarrow{\ \sim\ }H^0(D,L_0|_D).}
\tag{15}
$$

The divisor $D$ is a finite complete intersection. Locally, if its equation is $z^e$ times a unit, the residue pairing is a nonzero unit multiple of

$$
(f,g)\longmapsto[z^{e-1}]f(z)g(z)
\quad\text{on }\mathbb C[z]/(z^e),
$$

which is nondegenerate. The factor $Q_2$ is a unit on $D$, and $L_0^2=L_1L_2$ makes this local pairing the globally defined one in (13). Equations (13) and (15) thus supply a second direct proof that the normal Hessian is nondegenerate, including the confluent case.

For simple zeros, let $\mathcal E_{ja}=R_a(v_j)$. Its invertibility follows from (15), and the normal determinant is explicitly

$$
\boxed{
\det\mathcal H
=(-9i\sqrt3)^K
\frac{\det(\mathcal E)^2}
{\displaystyle\prod_{j=1}^KQ_2(v_j)Q_1'(v_j)}.
}
\tag{16}
$$

This determines the normalization once the basis, section frames, and differential have been fixed. It is not a product of independently averaged residues.

## Resultant and boundary divisor

Let $\operatorname{Res}_{E'}(Q_1,Q_2)$ denote the elliptic resultant of the two degree-$K$ sections. Its zero divisor consists of pairs with a common zero; it is bihomogeneous of degree $(K,K)$ and is defined up to a nonzero constant after choosing bases and a trivialization of its one-dimensional resultant line. Then

$$
\boxed{
\det\mathcal H
=\frac{\mathfrak c_{\omega,L,R}}
{\operatorname{Res}_{E'}(Q_1,Q_2)},
\qquad \mathfrak c_{\omega,L,R}\ne0.
}
\tag{17}
$$

Here the constant includes the factor in (16). Formula (16), evaluated at any disjoint simple pair, fixes it; suppressing that constant would be inappropriate in a physically normalized residue.

For clarity, (17) follows from the residue formula without an assumed theta-resultant identity. The matrix (13) is holomorphic in the section coefficients away from a common zero, even when $Q_1$ has a repeated zero: use a small fixed contour around its zero cluster. At a generic common zero, $Q_1$ is simple and only one summand in (14) acquires a pole. That summand has rank one, so the determinant has at most a simple pole; (16) shows that the pole is genuinely simple. For $K\ge2$, the common-zero divisor in $\mathbb P(V_1)\times\mathbb P(V_2)$ is irreducible: its incidence variety over $E'$ has fibers $\mathbb P^{K-2}\times\mathbb P^{K-2}$, and a generic pair on the divisor has one common zero. No other divisor supports a pole.

Furthermore, $\det\mathcal H$ scales by $a^{-K}b^{-K}$ under $Q_1\mapsto aQ_1$, $Q_2\mapsto bQ_2$, directly from (13). Multiplying by the resultant therefore gives a holomorphic degree-zero function on the projective product. The possible remaining subsets have codimension at least two and are removable for this meromorphic function on a smooth space. Compactness makes it a constant; perfectness makes that constant nonzero. For $K=1$, both projective spaces are points and the same statement follows directly from (14), including its two scalar homogeneities.

On the original family $\mathbb P(V_1\oplus V_2)$, the normal bundle is $V_0\otimes\mathcal O(1)$. Accordingly the Hessian determinant is a meromorphic section of $\mathcal O(-2K)$, and the resultant has degree $2K$. This matches (17). A common zero of $Q_1,Q_2$ generates an exact three-string of zeros of $Q$ upstairs, so the resultant divisor is a genuine excluded fusion boundary. Ordinary repeated roots of $Q$ can also leave the regular locus; (13) itself extends across their discriminant as long as the component resultant stays nonzero. That extension does not remove the physical collision divisor from the original integral.

The same formulas hold for a missing component $j$ after cyclically taking the occupied components as $j+1,j+2$ and the normal basis in $V_j$. The relation $L_j^2=L_{j+1}L_{j+2}$ and the constant $-9i\sqrt3$ are preserved with this cyclic order.

## Local current implication

The regular family is a holomorphic Morse–Bott critical manifold for the local potential in (8). Indeed, choose tangent coordinates $z$ and normal coordinates $t$. The potential is constant at $t=0$, its linear normal term vanishes, and its normal quadratic matrix is invertible. Locally its higher terms have the form $t^{\mathsf T}A(z,t)t$ with $A$ holomorphic and invertible. A holomorphic congruence factorization of $A$, followed by the invertible normal coordinate change, gives

$$
\mathcal W=\mathcal W_0+\frac12\sum_{b=1}^K y_b^2.
\tag{18}
$$

Thus the normal equations have ordinary first-order transverse zeros. There are $2K-1$ genuine tangent directions, rather than an unresolved normal multiplicity. The original $N-1$ Bethe denominators are redundant along this component; they cannot be treated as an isolated $(N-1)$-fold residue merely by inserting a nonzero normal determinant. A continuous contribution still requires its tangent period or excess-current prescription and the actual contour incidence.

Equations (6), (13), and (17) give precise normal data for that problem. They neither assign a zero weight to the family nor fix its global cap coefficients. The [physical trace and current framework](one-nome-regular-physical-trace-35.md) must retain those data, the complete nome-shift sum, and the exceptional fusion and collision strata.
