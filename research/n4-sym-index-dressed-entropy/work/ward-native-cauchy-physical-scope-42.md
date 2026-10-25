# Physical scope of the complete Cauchy bound

Date: 2026-10-25. Batch 42. The [complete thermal Cauchy estimate](ward-native-fixed-thermal-coherent-radius-42.md) is an unconditional theorem for independent native parameters. Its restored source constant has polynomial growth along the corner gaps if its thermal bath radius is chosen sufficiently small. That thermal radius is the weight of a partition's size, however, and the actual physical baseline fixes it near one. The theorem therefore does not yet supply the pressure estimate required by the entropy argument. This note records the exact substitution and the failed domain test.

## Packet and source scale

The original packet is

\[
\mathcal S_{N,r}(q,h,u)
=\frac1{(h;h)_\infty}\int_{U(N)}X_1^r
\exp\!\left(\sum_{j\ge1}\frac{f_j}{j}X_j\right)dU,
\qquad
f_j=1-\frac{(1-q^j)(1-u^j)}{1-h^j},
\]
\[
X_j=p_j(U)p_j(U^{-1}),\qquad
\mathcal F_{N,r}=\frac{\mathcal S_{N,r}}{(1-h)^{2r}}.
\tag{1}
\]
This is the [complete contracted packet](ward-native-accretive-thermal-packet.md#complete-cauchy-contraction), including its scalar normalization. There is no factorial in the insertion $X_1^r$.

At strict independent radii $(Q,H,U)$, put

\[
a=(1-H)(1-U),\qquad D=(1+H)(1+U),\qquad
\mathcal B=\frac1{(H;H)_\infty(U;U)_\infty}.
\]
For $QD<\tau<a$, the new theorem proves
\[
\|\mathcal F_{N,r}\|_{Q,H,U}
\le A(Q,H,U,\tau)\frac{r!}{(a-\tau)^r},
\]
\[
A=\mathcal B\,\mathcal P(QD/\tau)\,\mathcal Z(\tau),
\qquad
\mathcal P(v)=\prod_{j\ge1}(1-v^j)^{-1},
\quad
\mathcal Z(\tau)=\prod_{j\ge1}
\left(1-\frac{\tau^j}{(1-H^j)(1-U^j)}\right)^{-1}.
\tag{2}
\]
The prefactor is independent of rank and source degree. Restoring the original packet in the joint coefficient norm gives exactly the sufficient bound
\[
\boxed{
\|\mathcal S_{N,r}\|_{Q,H,U}
\le A\,r!K^r,
\qquad K=\frac{(1+H)^2}{a-\tau}.}
\tag{3}
\]
Indeed $\|(1-h)^{2r}\|_H=(1+H)^{2r}$. A pointwise factor $|1-h|^{2r}$ cannot replace this coefficient-norm factor without a separate algebraic cancellation in the actual source before expansion.

For the physical coherent insertion $e^{xp_1+yp_{-1}}$, the paired coefficient is $\mathcal S_{N,r}/(r!)^2$. Thus (3) gives
\[
\sum_{r\ge0}\frac{R^r}{(r!)^2}
\|\mathcal S_{N,r}\|_{Q,H,U}
\le A e^{KR},\qquad R=|xy|.
\tag{4}
\]
For a quadratic insertion $e^{zX_1}$ the denominator is only $r!$, and (3) instead gives $A/(1-K|z|)$ for $K|z|<1$. These normalizations are different and remain explicit.

## Actual baseline substitution

Use physical variables $(t,u,v,w)$ in the positive $v$-grading of the index. Its letter function is
\[
f(t,u,vw,v)
=1-\frac{(1-t)(1-u)(1-vw)}{(1-v)(1-tuw)}.
\tag{5}
\]
The baseline at $v=0$ is therefore
\[
f^0(t,u,w)=1-\frac{(1-t)(1-u)}{1-tuw}.
\tag{6}
\]
This is the exact baseline used in [the cofactor Procesi trace](corner-cofactor-procesi-trace.md#exact-macdonald-trace). Comparison with (1) fixes the native parameters:
\[
\boxed{(q,h,u)_{\mathrm{native}}=(t,tuw,u)_{\mathrm{physical}}.}
\tag{7}
\]
The symmetric alternative exchanges the physical $t$ and $u$ variables. It does not introduce an independent small bath fugacity.

At physical radii $(T,U,W)$, monomial substitution sends native radii to
\[
Q=T,\qquad H=TUW,\qquad U=U.
\tag{8}
\]
In this case the coefficient norm is preserved exactly, rather than merely bounded. If $F=\sum_{a,b,c\ge0}f_{abc}q^ah^bu^c$, then
\[
F(t,tuw,u)=\sum_{a,b,c\ge0}f_{abc}t^{a+b}u^{b+c}w^b.
\]
The exponent map $(a,b,c)\mapsto(a+b,b+c,b)$ is injective, with integer inverse $(A,B,C)\mapsto(A-C,C,B-C)$. Thus distinct native monomials never merge, and
\[
\boxed{\|F(t,tuw,u)\|_{T,U,W}=\|F(q,h,u)\|_{T,TUW,U}.}
\tag{8a}
\]
This gives a valid transfer whenever the native domain holds at (8). It gives no transfer from a smaller, unrelated native bath radius $Q<T$. In particular, passing to these anisotropic physical weights alone cannot create any new coefficient cancellation. A useful signed reorganization would have to occur within the packet before a coefficient majorant is taken.

## Corner domain test

The [fixed-radius positive-pressure criterion](corner-positive-pressure-criterion.md) uses
\[
T=U=e^{-\eta/2},\qquad
W=e^{\eta-c/\theta},\qquad
H=TUW=e^{-c/\theta},\qquad
\eta=\theta^{-\kappa},\quad \kappa>1.
\tag{9}
\]
Here $c>0$ is fixed, and all radii are fixed before the rank limit. The complete Cauchy domain is equivalent to
\[
\rho^2=
\frac{Q(1+H)(1+U)}{(1-H)(1-U)}<1.
\tag{10}
\]
At the actual substitution (8)--(9), its left side is
\[
\boxed{
\rho_{\mathrm{physical}}^2
=\frac{e^{-\eta/2}(1+e^{-c/\theta})(1+e^{-\eta/2})}
{(1-e^{-c/\theta})(1-e^{-\eta/2})}
\sim\frac8c\,\theta^{\kappa+1}\longrightarrow\infty.}
\tag{11}
\]
The symmetric alternative has the same result. Thus the theorem does not cover the actual corner baseline.

For comparison, fix $0<\rho_0<1$ and artificially set
\[
Q_\theta=\rho_0^2a/D,\qquad \tau=a\rho_0.
\]
Then (3) is valid and its raw source scale satisfies
\[
K_\theta
=\frac{(1+H)^2}{a(1-\rho_0)}
\sim\frac8{c(1-\rho_0)}\theta^{\kappa+1}.
\tag{12}
\]
In particular $\log K_\theta=O(\log\theta)$, rather than a term proportional to $\theta$ with the earlier critical constant $\pi^2/c$. This improved scale belongs to the altered bath radius $Q_\theta$, which tends to zero. It is not an estimate at the required physical radius $T\to1$. The distinction in (11) prevents inserting (12) into the corner pressure criterion.

## Bath degree and rank

The exact finite Macdonald expression is
\[
\mathcal S_{N,r}
=W_N\sum_{\ell(\nu)\le N}
q^{|\nu|}D_{N,\nu}(A_N^rM_N^r)_{\nu\nu}.
\tag{13}
\]
Thus $q$ grades the partition size $|\nu|$, not the matrix rank $N$. The cutoff is on the number of rows. Even at fixed rank, the determinant layers $\nu=(k^N)$ have size $Nk$ for every $k\ge0$; there is no bound $|\nu|=O(N)$ with a uniform constant.

Cauchy extraction at the small radius $Q_\theta$ bounds a bath coefficient of degree $m$ with the factor $Q_\theta^{-m}$. This is subquadratic in rank only under an additional restriction such as $m=O(N)$, which (13) does not supply. It costs $e^{O(N^2)}$ at quadratic bath degree and does not sum at the larger physical bath radius $T>Q_\theta$. No rank-fugacity extraction or projection identifying $m$ with $N$ occurs in the proof of (2).

## Physical chamber comparison

The new theorem has a useful independent-parameter domain, including some nonaccretive triples. Under the physical restriction $H=QUW\le QU$, however, its domain lies inside the already known strict accretive chamber.

Indeed $QD<a$ implies
\[
Q(1+U)<1-U,
\qquad Q+U+QU<1.
\]
Writing $s=Q+U$ and $z=QU$, one has $H\le z$ and
\[
Q^2+U^2+H^2+2QUH
\le s^2-2z+3z^2
<(1-z)^2-2z+3z^2
=1-4z+4z^2<1.
\tag{14}
\]
The left side is precisely the strict accretivity test in [the complete native packet estimate](ward-native-accretive-thermal-packet.md#sharp-scope-of-the-absolute-bath). Thus the present proof does not enlarge that physical chamber by monomial substitution alone.

## Remaining signed step

The Cauchy argument sums all endpoints before its dimension estimate and proves (2)--(4) without a cone hypothesis. Its independent-parameter theorem remains valid. To reach the corner, one would additionally need a signed identity or estimate controlling the same packet at the larger physical bath radius. Equation (8a) rules out obtaining new cancellation merely by changing to the monomial coordinates $h=tuw$; a signed regrouping must add information beyond that substitution. Replacing $Q$ by an unrelated auxiliary rank radius is not such an identity. No physical pressure bound, strict source constant at the actual corner, or entropy conclusion is claimed here.
