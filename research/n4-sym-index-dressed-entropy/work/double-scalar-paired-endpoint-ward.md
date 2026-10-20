# Double scalar paired endpoint Ward identity

Date: 2026-10-20. The complete translated annular current has an exact paired-endpoint identity after integration over identical remaining root arcs. For two original roots, its complete endpoint fibers also agree on the actual common real trace. These identities apply to the physical ratio-dependent source. The full deficit-three radial crossing includes distinct multiple-anchor captures: for two roots it has both a single-anchor term and a double-anchor term. Its complete endpoint pairing retains both. These identities do not identify the endpoint fibers with every side current of a fixed-trace contour transport. In particular, the common-scale Ward vector is normal to the fixed real trace. The deductions below await independent review.

The endpoint slice is derived in [double-scalar-deficit-three-endpoint-fiber.md](double-scalar-deficit-three-endpoint-fiber.md). The physical root chart and its coarea factor are those of [double-scalar-common-mean.md](double-scalar-common-mean.md). No new full-alphabet cutoff is introduced here.

## Complete stage

Write $Q$, $c_{\mathrm{sc}}$, and $R_s$ as in the endpoint-fiber note. Let $r$ original roots be $V=(v_1,\ldots,v_r)$, let $D$ auxiliary variables be $X$, and put

$$
Q_r(V)=\prod_{i<j}Q(v_i/v_j),
\qquad d\mu(z)=\frac{dz}{2\pi iz}.
\tag{1}
$$

Let $b_h,c_{1,h},\ldots,c_{D,h}$ be full positively oriented concentric circles obtained by multiplying their initial radii by $e^h$. Set $A_{j,h}=c_{j,h}-b_h$. The complete stage density is

$$
H_h(V)=\frac{c_{\mathrm{sc}}^{r+D}}{D!}\,Q_r(V)
\int_{P_D(A_{1,h},\ldots,A_{D,h})}
Q_D(X)\prod_{i,a}Q(x_a/v_i)
F(V,X)\,d\mu(X).
\tag{2}
$$

Here $F$ is symmetric and holomorphic on the required source domain, and

$$
F(\lambda V,\lambda X)=F(V,X)
\tag{3}
$$

whenever both configurations belong to that domain. The physical $F=e^{R_N}$ has (3). A holomorphic symmetric ratio-dependent insertion may be included under the same assumption.

Fix a pole-free radial stage $h$, with the usual inherited indentations if needed. On a sufficiently thin neighborhood of any allowed unit-root product, (2) is holomorphic in $V$. The width may shrink with the scalar radial regulator; no uniform width is asserted. The full circular auxiliary current is unchanged by common angular rotation. In (2), rotating every auxiliary integration variable together with every root gives

$$
H_h(e^{i\theta}V)=H_h(V),
\qquad
\boxed{\ \sum_{i=1}^r v_i\partial_{v_i}H_h(V)=0.\ }
\tag{4}
$$

The first identity uses closed full circles, and the second follows by holomorphic differentiation. Also, $H_h$ is symmetric in its original roots. Both facts hold for the one-sided stages adjacent to a simultaneous radial crossing and hence for their full difference. The symmetry need not hold for a term in which one root has already been selected as the residue anchor.

## Product-arc endpoint

Let $C$ be one oriented root arc, from $a$ to $b$, and suppose (4) is holomorphic on a neighborhood of $C^r$. Integrating (4) and using $d\mu(v)=dv/(2\pi iv)$ gives

$$
\begin{aligned}
0
&=\sum_{i=1}^r\int_{C^r}v_i\partial_{v_i}H_h(V)\,d\mu(V)\\
&=\frac r{2\pi i}
\int_{C^{r-1}}
\bigl[H_h(b,U)-H_h(a,U)\bigr]\,d\mu(U).
\end{aligned}
\tag{5}
$$

The last equality uses root symmetry and identical arcs. Thus a complete fixed-endpoint fiber can be nonzero and depend on the remaining roots, while its two oriented endpoint values cancel after the product-arc integral:

$$
\boxed{
\int_{C^{r-1}}H_h(b,U)\,d\mu(U)
=\int_{C^{r-1}}H_h(a,U)\,d\mu(U).
}
\tag{6}
$$

This is an exact identity for the completed physical density, rather than an estimate of one Young-diagram activity. It applies to the full stage jump as well. It does not replace a common-trace integral by a product-arc integral.

## Two-root real trace

For $r=2$, use the actual chart

$$
v_1=e^{2\pi i(c+\xi)},\qquad
v_2=e^{2\pi i(c-\xi)},\qquad
c\in\mathbb R/\mathbb Z,\quad -L\le\xi\le L.
\tag{7}
$$

Equation (4) removes $c$ after the auxiliary integration. Root exchange gives

$$
h_h(\xi):=H_h(e^{2\pi i\xi},e^{-2\pi i\xi})
=h_h(-\xi).
\tag{8}
$$

Consequently the two oriented endpoint values of this complete scalar fiber agree:

$$
\boxed{
h_h(L)-h_h(-L)=0.
}
\tag{9}
$$

The common-chart measure is $\sqrt2\,dc\,dH_1(\xi,-\xi)=2\,dc\,d\xi$. Its factor $2$ cancels the original-root Weyl factor $2!$. Both endpoints inherit the same normalization. Working directly with (7) avoids an artificial ambiguity about delta functions placed on the corner of the product square.

Unlike (6), (9) uses the actual real trace. It remains a statement about the completed endpoint fiber. It is not a claim that its value is zero, or that an individual anchored current is even in $\xi$.

## Complete deficit-three crossing

For $D=3$, differentiation with respect to the common inner contour gives

$$
\frac{\partial}{\partial b}P_3(c_1-b,c_2-b,c_3-b)
=-3P_2(c_1-b,c_2-b).
\tag{10}
$$

When the original roots lie on the unit circle, the inner circle crosses the forward pole $x=sv_j$ for every original-root anchor $j$ at the same radial stage. Let $\rho_j$ be its small positive residue circle and put $\rho=\sum_j\rho_j$. Take a sufficiently short radial step that it crosses no other scalar wall and no auxiliary-pair wall. The contour change is $A_j^+=A_j^--\rho$. The finite translation identity, before any residue evaluation, is

$$
\boxed{
\frac{P_3(A^- -\rho)-P_3(A^-)}{3!}
=-\frac{\rho P_2(A_1^-,A_2^-)}{2!}
+\frac{\rho^2P_1(A_1^-)}{2!}
-\frac{\rho^3}{3!}.
}
\tag{11}
$$

The double diagonal zero removes repeated occupancy of the same anchor. It does not remove captures at distinct anchors. For a nonempty subset $J\subseteq\{1,\ldots,r\}$ of size $k\le3$, define

$$
\begin{aligned}
M_{J,s}(V)
={}&\frac{c_{\mathrm{sc}}^{r+3}R_s^k}{(3-k)!}
Q_r(V)
\prod_{j\in J}\prod_{i\ne j}Q(sv_j/v_i)
\prod_{\substack{j<\ell\\j,\ell\in J}}Q(v_j/v_\ell)\\
&\times\int_{P_{3-k}(A_1^-,\ldots,A_{3-k}^-)}
Q_{3-k}(Y)\prod_{a=1}^{3-k}
\left[\prod_{i=1}^rQ(y_a/v_i)\prod_{j\in J}Q(y_a/(sv_j))\right]\\
&\hspace{35mm}\times F(V,sV_J,Y)\,d\mu(Y),
\end{aligned}
\tag{12}
$$

with the usual empty-current convention for $k=3$. All remaining contour levels use the pre-crossing prescription. The $k!$ orderings of distinct captured labels cancel the factor $1/k!$ in (11). Hence the exact complete jump is

$$
\boxed{
\Delta_sH(V)=
\sum_{k=1}^{\min(3,r)}(-1)^k
\sum_{|J|=k}M_{J,s}(V).
}
\tag{13}
$$

For $r=1$, this is the single $-P_2/2!$ slice of the endpoint-fiber note. For $r=2$, it reads

$$
\Delta_sH(V)=-M_{\{1\},s}(V)-M_{\{2\},s}(V)+M_{\{1,2\},s}(V).
\tag{14}
$$

In particular, the single-anchor sum alone is generally incomplete. An equivalent sum of single-anchor slices requires ordered telescoping, with the remaining $P_2$ contours updated after each preceding anchor crossing.

Every root, seed, auxiliary, and source factor is retained in (12). The full subset sum (13) is symmetric and satisfies (4), although a selected $M_{J,s}$ is only covariant under a root permutation. For two roots, write $a=e^{-2\pi iL}$ and $b=e^{2\pi iL}$. Covariance gives

$$
M_{\{1\},s}(b,a)=M_{\{2\},s}(a,b),
\qquad
M_{\{1,2\},s}(b,a)=M_{\{1,2\},s}(a,b).
\tag{15}
$$

Thus the complete first-crossing endpoint fiber cancels on the actual trace:

$$
\boxed{
\Delta_sH(b,a)-\Delta_sH(a,b)=0.
}
\tag{16}
$$

One selected $-P_2/2!$ endpoint slice need not cancel its own partner. Equation (16) instead pairs the complete simultaneous crossing, with the anchors exchanged and the double-anchor child included. At nongeneric color confluence the identities refer to the combined one-sided current continued from generic scalars, and do not license separate estimates of singular color terms.

## Transport limit

There are two different vector fields on the two-root chart. The common-scale Ward field is $v_1\partial_{v_1}+v_2\partial_{v_2}$; it changes the mean and is normal to the fixed angular trace. The tangent derivative along (7) is $2\pi i(v_1\partial_{v_1}-v_2\partial_{v_2})$. Equation (9) therefore does not turn a common radial transport into a tangential integration by parts on the real trace.

More explicitly, freeze the auxiliary variables and write the complete integrand in additive angular coordinates as $G(y_1,y_2;Y)$. Its total ratio invariance gives $(\partial_{y_1}+\partial_{y_2}+D_Y)G=0$, where $D_Y$ differentiates the common auxiliary angle. On the fixed trace interval,

$$
T_Y(c)=\int_{-L}^L G(c+\xi,c-\xi;Y)\,d\xi,
\qquad
\partial_cT_Y(c)=-D_YT_Y(c).
\tag{17}
$$

The tangent derivative integrates to zero by root exchange, but (17) need not vanish before the full auxiliary completion. Thus endpoint equality alone does not supply the normal mean transport identity. This fixed-domain statement requires no convention for a delta-function derivative on the sharp trace-section corners.

In a fixed-endpoint root transport, other roots may already lie on intermediate radial connectors when an endpoint fiber is encountered. Such a configuration need not be either $(b,a)$ or $(a,b)$, and the auxiliary chain on that face need not be the full circular current in (2). Equations (6) and (16) do not remove these extra relative side chains. Their cancellation requires an identity for the complete transport, or a contour construction that carries the closed mean coordinate and preserves the original trace throughout.

For $r>2$, (6) still holds on an identical product of arcs, but the plus and minus facets of $\sum_i\xi_i=0$ have different remaining affine traces. Root symmetry alone does not identify those two facets. No all-rank common-trace endpoint cancellation, sparse-cover extension, or uniform signed-core norm follows from the Ward identity proved here.
