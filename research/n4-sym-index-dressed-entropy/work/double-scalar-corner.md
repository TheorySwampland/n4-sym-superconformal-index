# Double scalar corner support

Date: 2026-10-18. The two-scalar pair factor has an exact Young-diagram corner product. A residue history that adds only positive-color descendants from a single anchor grows by addable boxes and has bounded valence. The complete pair factor also has reverse-edge poles, including poles at already occupied contents. Thus the local algebra does not yet justify a Young-diagram expansion for the actual exterior contour. Conditional on such a globally grouped expansion, its forced-angle and radial-source estimates have the same useful deficit scale as the scalar-string estimate. These new deductions await independent review.

This continues the frozen joint pole result in [double-scalar-pole.md](double-scalar-pole.md). No exterior continuation theorem is asserted here.

## Exact corner product

Take generic, multiplicatively independent parameters $t,u$, and put

$$
W(x)=\frac{(1-x)(1-tu x)}{(1-tx)(1-ux)}.
\tag{1}
$$

For a Young diagram $\lambda\subset\mathbb Z_{\ge0}^2$, use contents $\chi_{ij}=t^iu^j$. Let $\operatorname{Add}(\lambda)$ and $\operatorname{Rem}(\lambda)$ denote its addable and removable boxes. Define the one-sided insertion

$$
K_\lambda(w)=\prod_{(i,j)\in\lambda}W(\chi_{ij}/w).
$$

Cancellation along the rows and columns gives

$$
\boxed{
K_\lambda(w)
=(1-w^{-1})
\frac{\prod_{r\in\operatorname{Rem}(\lambda)}(1-tu\chi_r/w)}
{\prod_{a\in\operatorname{Add}(\lambda)}(1-\chi_a/w)}.
}
\tag{2}
$$

For the empty diagram the sole addable content is one, so the right side equals one. A direct coefficient proof uses the finite polynomial identity

$$
\boxed{
(1-t)(1-u)\sum_{(i,j)\in\lambda}t^iu^j
=1-\sum_{a\in\operatorname{Add}(\lambda)}\chi_a
+tu\sum_{r\in\operatorname{Rem}(\lambda)}\chi_r.
}
\tag{3}
$$

Taking the exponential of the Adams transforms of (3), with coefficient $-w^{-m}/m$, proves (2). This argument is rational algebra and does not assume a contour prescription.

The ordered factor obeys

$$
W(x)=W((tu x)^{-1}).
$$

Therefore the complete interaction of a new variable with the diagram is

$$
\begin{aligned}
P_\lambda(w)
&=\prod_{(i,j)\in\lambda}
W(w/\chi_{ij})W(\chi_{ij}/w)\\
&=K_\lambda(w)K_\lambda(tu w)\\
&=\frac{(1-w^{-1})(1-(tu w)^{-1})
\prod_{r\in\operatorname{Rem}(\lambda)}
(1-tu\chi_r/w)(1-\chi_r/w)}
{\prod_{a\in\operatorname{Add}(\lambda)}
(1-\chi_a/w)(1-\chi_a/(tu w))}.
\end{aligned}
\tag{4}
$$

Genericity means that equal monomials are identified only when their two exponents agree. Coincident-root limits must be taken after the appropriate residue terms have been grouped.

## Positive descendant history

Suppose a single anchored cluster is built successively by taking poles only from the first factor $K_\lambda(w)$ in (4), so that a new box is a positive $t$ or $u$ descendant of existing boxes. Starting from one anchor, equation (2) proves by induction that every surviving cluster is a Young diagram. The next residue occurs at an addable content $\chi_a$. The second factor $K_\lambda(tu w)$ is regular and nonzero there at generic parameters: addable boxes form an antichain, so an addable content cannot equal another addable content divided by $tu$.

This includes a fork and a completed rectangle. It excludes a two-edge mixed chain with its southwest corner missing, as computed explicitly in double-scalar-pole.md. No vanishing theorem for all branching is available or needed for this restricted history.

Each distinct-content cluster has a square-grid graph with maximum degree four. A spanning tree of that graph also has maximum degree four. Repeated residue orders representing the same diagram still need their correct multiplicities; the support statement alone does not evaluate those multiplicities.

## Reverse pole and repeated content

The second factor in (4) has candidate poles

$$
w=\frac{\chi_a}{tu},\qquad a\in\operatorname{Add}(\lambda).
\tag{5}
$$

These are reverse-edge poles. They cannot be dismissed merely because both $|t|,|u|>1$. For a row of length $L$, its end addable content $t^L$ gives $w=t^{L-1}/u$, which can lie outside the anchor circle. An actual exterior contour deformation must decide whether such poles are crossed and how their contributions combine.

Reverse poles can even repeat an occupied content. Take $\lambda=(3,2)$, with contents

$$
1,t,t^2,u,tu.
$$

Its addable contents are $t^3,t^2u,u^2$, and its removable contents are $t^2,tu$. Formula (2) becomes

$$
K_\lambda(w)
=\frac{(1-w^{-1})(1-t^3u/w)(1-t^2u^2/w)}
{(1-t^3/w)(1-t^2u/w)(1-u^2/w)}.
\tag{6}
$$

The addable content $t^2u$ in $K_\lambda(tu w)$ gives a pole at $w=t$, already present in the cluster. Direct cancellation gives the nonzero generic residue factor

$$
\boxed{
\left[(1-t/w)P_\lambda(w)\right]_{w=t}
=-\frac{(t-1)(u-1)(tu^2-1)(t^2u-1)^2}
{(t+1)(t-u)(t-u^2)(t^2-u)(tu-1)}.
}
\tag{7}
$$

Thus the pair algebra alone neither excludes repeated contents nor bounds the valence of a graph on labeled eigenvalues. Equation (7) also has an explicit parameter-collision factor $(t-u)^{-1}$. An individual raw residue does not have a regular $t=u$ limit, although the fixed-remaining-charge full index has only the separate scalar-root divisors proved in double-scalar-pole.md. Grouping is therefore necessary before approaching the symmetric phase.

A positive-anchor residue prescription of the kind used for framed instanton integrals selects the first class of poles and produces Young diagrams. That observation is a guide, not an identification of the present contour: the original index has free gauge centers, and the desired simultaneous exterior contour has not been shown to implement that prescription. The [primary contour analysis of Gorsky, Le Floch, Milekhin and Sopenko, Appendix A](https://arxiv.org/abs/1702.03330), illustrates why specifying the pole order and admissible directions is part of such a statement. No theorem from that different integral is being applied here.

Their Appendix A.1, equations (100)–(104), gives a useful regulator template: shifts associated with the target vertex resolve higher-order poles, while the unchanged Vandermonde kills two edges with the same target and color. The JK cone provides a rooted orientation; subsequent grouping and removal of the shifts yield the corner prescription. Adapting that construction here would require proving that the original torus deformation has the same orientation and no omitted reverse-pole contribution. A regulator that only bounds one directional degree of an arbitrary oriented forest is insufficient.

## Conditional forced-angle bound

Assume that a globally grouped continuation can be expressed by clusters whose labeled support graph has maximum degree $\Delta$, with every cluster connected by scalar edges. At the common scalar phase $t=u=\zeta$, let

$$
\vartheta=\operatorname{dist}(\arg\zeta,2\pi\mathbb Z)>0.
$$

Every edge joins angles a circular distance $\vartheta$ apart. For any candidate core center $c$, put $d_v=d_{\mathbb T}(\arg v,c)$. The triangle inequality and $a^2+b^2\ge(a+b)^2/2$ give

$$
d_v^2+d_w^2\ge\vartheta^2/2
$$

on every edge. Take a spanning forest with $n$ vertices and $k$ components. Summing and using the degree bound yields

$$
\boxed{
\sum_v d_v^2\ge\frac{\vartheta^2}{2\Delta}(n-k).
}
\tag{8}
$$

For Young-diagram clusters, $\Delta=4$, so the constant is $\vartheta^2/8$. This bound still holds when distinct boxes have coincident angles at the root: its graph is a graph of labeled boxes. A fixed small perturbation of the two scalar phases only weakens the constant.

Equation (8) gives the needed linear forced-action scale in the deficit $D=n-k$. It is conditional on the grouped support and multiplicities. The repeated-content raw pole (7) is why that condition cannot be omitted.

## Conditional radial-source bound

The regular source for the two-scalar splitting is

$$
R_N(t,u;V)
=\sum_{m\ge1}\frac{a_m(t,u)}m
(1-t^m)(1-u^m)p_m(V)p_{-m}(V),
$$

$$
a_m=1-\frac{1-w^m}{(1-p^m)(1-(tuw/p)^m)}.
\tag{9}
$$

On a fixed strict remaining-fugacity chamber, $a_m$ decays geometrically. Suppose the residue configuration consists of Young-diagram clusters

$$
V(t,u)=\bigcup_\alpha
\{v_\alpha t^i u^j:(i,j)\in\lambda_\alpha\},
\quad |v_\alpha|=1,\quad\sum_\alpha|\lambda_\alpha|=N.
$$

Compare $t=t_0e^{c_1/N}$ and $u=u_0e^{c_2/N}$ to $|t_0|=|u_0|=1$, first with $c_1,c_2>0$ and $c=c_1+c_2$ sufficiently small. The zero-shift cases follow by continuity. Then

$$
\boxed{
|R_N(t,u;V(t,u))-R_N(t_0,u_0;V(t_0,u_0))|
\le C_{\rm chamber}\,cN,
}
\tag{10}
$$

uniformly in all cluster sizes and shapes.

Here are the estimates retaining the cancellation. The sum of the total exponents of the addable contents and the shifted removable contents $tu\chi_r$ is at most $4|\lambda|$. One proof lists the corner rows: their row lengths sum to at most $|\lambda|$, and their distinct heights can be assigned to distinct column heights, whose sum is also $|\lambda|$. Apply this to both corner sets. Thus (3), at the $m$th powers, gives

$$
\begin{aligned}
C_+&=(1-t^m)(1-u^m)p_m(V),\\
C_-&=(1-t^{-m})(1-u^{-m})p_{-m}(V),\\
|\Delta C_\pm|&\le Ccm e^{2cm}.
\tag{11}
\end{aligned}
$$

Also $|p_{-m}(V(t,u))|\le N$, and both power sums have modulus at most $N$ on the real configuration. Put $M_0=(1-t_0^m)(1-u_0^m)$ and $D_-=(1-t^{-m})(1-u^{-m})$. The one-variable radial identity used in scalar-chain-continuation.md, applied twice, gives

$$
\frac{|M_0|}{|D_-|}\le e^{cm/(2N)},\qquad
|\Delta D_-|\le Ccm/N.
\tag{12}
$$

Write $\Delta p_{-m}=(\Delta C_--\Delta D_-\,p_{-m}(V_0))/D_-$. Then expand the change of $(1-t^m)(1-u^m)p_mp_{-m}$ using $C_+$ and this identity. Equations (11)–(12) bound it by $CcmNe^{3cm}$, with no scalar-root divisor. The parameter change of $a_m$ is at most $Ccm\rho^m/N$ for a fixed $\rho<1$. Its contribution has the same scale after summing (9). Taking $c$ below the remaining exponential margin proves (10).

As in the scalar-string argument, (10) is a pointwise source statement; it cannot be pulled through a signed compact-core integral. A full pressure argument must retain the induced double-trace and one-body sources in the exact continued integral.

## Remaining algebraic step

The positive descendant sector has the desired local structure, and equations (8) and (10) show what that structure would buy. The required next result is an exact expansion of the actual simultaneous exterior continuation into grouped cluster-center integrals, with a specified treatment of the reverse poles (5), repeated contents (7), and $t=u$ coalescence. Its weights must retain the original Weyl normalization and admit a deficit count. Until such an identity is constructed, the Young-diagram support and bounded-valence coercivity remain conditional tools rather than properties of the complete continuation.
