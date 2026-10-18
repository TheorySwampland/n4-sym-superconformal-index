# Auxiliary contour stopping

Date: 2026-10-18. The canonical fixed-deficit current has an exact finite representation by ordinary auxiliary product tori, independent of individual root labels. Deforming only those $D$ auxiliary variables gives a conditional finite contour identity in which at most $D$ original roots are marked. All original roots retain their original contour, and the untouched signed core has rank at least $N-2D$. Continuing branches retain their auxiliary contour integrals. Residue branches retain their inherited residue operators and boundary cycles; they need not form positive Young diagrams. This is exact algebra and bookkeeping conditional on admissible target homotopies. The construction of uniform broad contours and their action estimates remains separate. The new deduction awaits independent review.

## A collective product chain

Use the notation of [double-scalar-outward-current.md](double-scalar-outward-current.md): $r=N-D$ frozen roots $V$, $D$ auxiliary variables $X$, the full pair kernel $Q$, and

$$
\mathscr Q_r(V)=\prod_{i<j}Q(v_i/v_j),\qquad
K_{D\mid r}(X;V)
=\prod_{a<b}Q(x_a/x_b)\prod_{a,j}Q(x_a/v_j).
$$

The canonical current is

$$
a_D^{(r)}[F](V)
=\frac1{D!}\int_{\Gamma^{\rm att}_{D\mid r}}
K_{D\mid r}(X;V)F(V\cup X)\,d\mu(X),
\qquad
\mathcal G_{N,r}=c^N\mathscr Q_r\,a_D^{(r)}[F].
\tag{1}
$$

Initially take $|t|,|u|>1$, roots in the thin common annulus of the outward-current theorem, and fixed radii

$$
\frac{v_{\max}}{q_{\min}}<R_-<v_{\min},\qquad
R_0>v_{\max},\qquad R_j>q_{\max}R_{j-1}\quad(1\le j\le D).
\tag{2}
$$

The symmetric source is jointly holomorphic on the required product annulus, with strict boundary margins. Put $C_-=\{|x|=R_-\}$ and $C_j=\{|x|=R_j\}$, all positively oriented.

Define a labeled finite product chain recursively by $L_0=1$ and

$$
\boxed{
L_n=(-1)^n C_-^{[n]}
-\sum_{S\subsetneq[n]}(-1)^{n+|S|}
L_{|S|}(X_S)\times C_n^{[n]\setminus S}.
}
\tag{3}
$$

Superscripts specify the labels integrated on a circle. Every term of $L_n$ is an ordinary $n$-variable product torus with an integer coefficient. No original root has been selected or marked.

The complete deformation identity in the outward-current note, including its root–spectator factors inside the lower-current source, gives

$$
\boxed{
\int_{L_D}K_{D\mid r}(X;V)F(V\cup X)\,d\mu(X)
=D!\,a_D^{(r)}[F](V).
}
\tag{4}
$$

Indeed, multiply that identity by $D!$ and choose the subset of captured auxiliary labels. Its top term has sign $(-1)^D$; solving for it gives (3). The same argument applies recursively to each smaller subset. The remaining spectator variables on $C_n$ introduce no pole in the smaller sweep because $R_n/q_{\max}>R_{n-1}$. Thus every recursive use has the source domain it requires.

For example,

$$
L_1=C_1-C_-,
$$

$$
L_2=C_-\times C_- - C_2\times C_2
+(C_1-C_-)\times C_2+C_2\times(C_1-C_-).
\tag{5}
$$

The uncombined coefficient mass $T_D$ in (3) satisfies

$$
T_0=1,\qquad
T_n=1+\sum_{d<n}\binom ndT_d,
\qquad T_D\le2^D D!.
\tag{6}
$$

One way to obtain the bound is $T_n=2\sum_{k=1}^n k!S(n,k)$ for $n\ge1$: an ordered set partition is encoded by a permutation together with cuts, giving $\sum_k k!S(n,k)\le n!2^{n-1}$. After the original factor $1/D!$, the product-chain coefficient mass is at most $2^D$. This is a coefficient count, not a bound on the contour integrals.

## Conditional auxiliary homotopy

Apply ordinary contour deformations to the product tori in (3), keeping every original root contour fixed. The target may be a broad boundary or a finite union of oriented boundary pieces. The following data are required:

* A finite homotopy for each auxiliary coordinate, with every continuing boundary piece retained.
* Source holomorphy throughout the swept domains, and a joint prescription for avoiding boundary poles.
* At generic parameters, isolated auxiliary pole crossings, resolved into ordinary residue tubes. Degenerate crossings are retained as the corresponding grouped limits of these tubes.
* Rules equivariant under permutations of the original roots. The starting chain (3) already has this property.

These are geometric hypotheses on an actual homotopy, not consequences of the residue formulas. Work first on a parameter neighborhood where the necessary contours and indentations can be fixed.

Choose an order on the $D$ original auxiliary labels and process each surviving label at most once. A single step has the exact form

$$
\mathcal I_h
=\mathcal I_{h,\mathrm{broad}}
+\sum_\alpha \varepsilon_{h,\alpha}\mathcal I_{h,\alpha},
\tag{7}
$$

with signs supplied by that actual contour deformation. The continuing child keeps the chosen variable integrated on its new boundary. A residue child eliminates one auxiliary component coordinate and retains the corresponding residue operator, or equivalently its Leray tube. Any previously processed auxiliary variable stays integrated on its inherited boundary; it is not made a frozen root.

Iterating (7) gives a finite tree identity. It may also be cut after any prescribed number of coordinate-processing events: retain every first-hit frontier integral and every earlier terminal leaf. Both a continuing boundary branch and a residue branch consume one such event. Unprocessed auxiliaries on a frontier remain integrated on their inherited initial or intermediate cycles. No omitted remainder is inferred from event counting.

## Closed history class

The algebraically closed class is a class of labeled residue histories, rather than a restricted Young sum. At generic scalar and root parameters, an auxiliary pole has the form

$$
x=q^{\pm1}y\quad\text{or}\quad x=q^{\pm1}v_j,
\qquad q\in\{t,u\},
\tag{8}
$$

before previously imposed relations are substituted. A chronological correction either joins two auxiliary components or attaches an auxiliary component to one original root. Each operation removes one free auxiliary component coordinate. A component cannot attach to two distinct original roots at generic parameters; that would impose an additional relation on the roots themselves.

Record the original scalar edges, their orientations, the eliminated auxiliary labels, and all inherited integration cycles. A surviving coordinate is then multiplied by a Laurent scalar content along a path of at most $D$ edges. The exponents obey $|a|+|b|\le D$. Repeated contents and higher poles are allowed. Their residue operators, including any derivatives of the full source, are kept intact. A residue-tube representation avoids assigning values to separate singular factors.

Let $d_h$ be the number of eliminated auxiliary degrees of freedom, $f_h=D-d_h$ the number still integrated, and $M_h$ the exact set of original roots incident to the history. Then

$$
\boxed{|M_h|\le d_h=D-f_h\le D.}
\tag{9}
$$

Every root mark requires an attachment consuming an auxiliary degree of freedom. Auxiliary–auxiliary attachments consume degrees of freedom without creating a root mark. This proves (9), independently of the signs of the scalar edges.

In particular, an inverse capture $x=v_j/q$ leaves $v_j$ integrated on its original root contour and puts $x$ on the inherited inverse translate. It does not create a new southwest core root. The marked roots are never subsequently moved by this construction.

Fixed mark restrictions can remove members of the Boolean cancellation families in [double-scalar-positive-merger.md](double-scalar-positive-merger.md). Consequently that complete-current merger theorem is not applied to an individual history here. The original kernel, complete source, and inherited residue operator supply closure without a new Young-support assertion.

## Signed core and exact factorial

Let $C$ be the unchanged common root cycle, and define

$$
J_{n,C}[H]
=\frac{c^n}{n!}\oint_{C^n}
\mathscr Q_n(U)H(U)\,d\mu(U).
\tag{10}
$$

The fixed-deficit contribution is initially

$$
\mathcal I_{N,D}
=\frac{c^N}{r!D!}
\oint_{C^r}\mathscr Q_r(V)
\int_{L_D}K_{D\mid r}(X;V)F(V\cup X)\,d\mu(X)\,d\mu(V).
\tag{11}
$$

Keep all auxiliary labels when expanding (7). Group histories by their exact marked-root set $M$, of size $m$. Root permutation symmetry gives

$$
\frac{\binom rm}{r!D!}
=\frac1{(r-m)!\,m!\,D!}.
\tag{12}
$$

For a fixed representative marked set, write its roots as $W$ and the unmarked roots as $U$. The factor $\mathscr Q_{r-m}(U)$ is independent of every auxiliary residue and can be extracted without alteration. Let $\mathcal H_{D,d,m}(U;W)$ denote the remaining labeled history sum, including the product-chain coefficients, contour orientations, all interactions with $W$, the residue operators of total auxiliary codimension $d$, and integration over the $D-d$ surviving auxiliary variables on their actual boundary cycles. Then

$$
\boxed{
\mathcal I_{N,D}
=\sum_{d=0}^{D}\sum_{m=0}^{\min(d,r)}
\frac{c^{D+m}}{m!D!}
\oint_{C^m}
J_{r-m,C}\bigl[\mathcal H_{D,d,m}(\,\cdot\,;W)\bigr]
\,d\mu(W).
}
\tag{13}
$$

The insertion is symmetric in the unmarked variables after the indicated history grouping. Its definition includes every connecting boundary piece. Equation (13) also holds for a finite stopped tree, with the corresponding frontier history sums and their still-unprocessed auxiliary integrals.

If cancellation at a collision couples different $(d,m)$ groups, those groups are summed before the common-contour limit. In that case the displayed $J$ notation records the signed kernel on the regularized inherited cycles; it does not assert that each separate summand has an ordinary holomorphic insertion or an independently defined unindented common-circle integral.

There is no universal replacement of the auxiliary factor $1/D!$ by $1/(D-d)!$. Such a simplification requires the actual auxiliary-label stabilizers of the grouped histories. Formula (13) keeps the safe labeled coefficient. Nor is a root-merger factor $D+1$ inserted: no original root has been removed or converted into a new auxiliary label.

The retained core rank and total number of exceptional physical slots are exactly bounded by

$$
\boxed{
r-m\ge N-2D,
\qquad D+m\le2D.
}
\tag{14}
$$

In a partial cut after $h$ coordinate-processing events, $m\le h$ further gives $r-m\ge N-D-h$. There is no analogue of the unbounded singleton-anchor loss in [double-scalar-stopped-peel.md](double-scalar-stopped-peel.md): only the original $D$ auxiliary labels are ever processed.

## Analytic boundary

Equation (13) retains the signed core kernel and its Weyl normalization. Applying a norm theorem to that core requires holomorphy and an appropriate bound for the complete insertion on the theorem's source domain; algebraic extraction alone does not provide these properties. At marked-root or scalar collisions, retain the complete inherited current and use a joint Cauchy contour where available before taking limits. Separate absolute estimates of singular history terms are not justified by (13).

The initial representation (3) requires the thin common root annulus relative to the smaller positive scalar radial gap in (2). Unit-modulus root circles meet that condition. A Gaussian-rotated core with radial width of order $\beta$ need not meet it. Continuing to that core requires a joint deformation of the full inherited chain, or an analytic continuation proved for the complete expression; the fixed circles in (3) cannot simply be kept unchanged. Likewise, inverse residue graphs can have returning poles on either side of a proposed boundary. Every such crossing and its connecting tube must remain in the joint history sum.

Even in its initial domain, an individual product torus in (3) may place every auxiliary variable close to the core. Its kernel then need not exhibit the forced action loss of the positive Young configurations. The equality of the complete signed chain with the canonical current uses cancellation between its terms. An absolute estimate of the separate product tori before a phase-support localization would lose this information. The source-compatible bounds in [double-scalar-broad-contour.md](double-scalar-broad-contour.md) do not by themselves restore that support cancellation.

For $D\le H$, the core has rank at least $N-2H$. Thus the algebra remains useful for a growing cutoff $H=o(N)$ whenever the source annuli and auxiliary homotopies exist uniformly in that range. The required geometry and its constants have not been established here.

Every unmerged continuing branch remains an actual auxiliary boundary integral. Its suppression would require an action estimate on that boundary, for example an angular separation or a Gaussian endpoint estimate. A radial outward displacement by itself supplies no such estimate. Finally, this finite fixed-$D$ construction does not resum the original sectors with $D\ge H$; their tail is a separate problem.
