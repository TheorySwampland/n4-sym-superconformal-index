# Endpoint divided difference

Date: 2026-10-20. A clipped one-dimensional Cauchy packet has an exact decomposition into a uniformly bounded functional on a fixed physical source boundary and an explicit endpoint evaluation functional. This identity holds at finite regulator and through scalar-pole coalescence. It includes every endpoint jet, with its actual Taylor normalization.

For two genuinely adjoining sector pieces, the singular endpoint term is the logarithm times the difference of their complete analytic endpoint germs. Matching those germs gives an exact fixed-boundary representation of the complete paired current. For a packet of \(m\) poles, matching only the first \(m\) endpoint Taylor coefficients is sufficient for a uniform packet norm; it is also necessary when a nonzero unmatched coefficient is present. Equality of endpoint values alone therefore does not control the first coalescing-pole derivative.

These are structural statements for the displayed complete relative current. They do not identify two physical faces which have not already been paired, add a missing sector, or supply an unproved endpoint subtraction. In particular, a contour completion which is exactly equal to a one-sided clipped integral retains that integral's endpoint logarithm.

The inherited clipping issue is described in [clipped current source transfer](double-scalar-clipped-source-transfer.md). The source norm and its normalization are accepted from [merged source jet normalization](double-scalar-merged-source-jet-normalization.md); no central jet estimate is reproved here. The actual simple endpoint completion is [damped endpoint completion](double-scalar-damped-endpoint-completion.md), and the full-axis paired scalar coefficient is [axis contraction at a compact endpoint](double-scalar-axis-endpoint-contraction.md).

## Finite one-sided identity

Fix \(L>0\), and suppose \(f\) is holomorphic on a neighborhood of \(|w|\le4L\), with

\[
\|f\|_{4L}\le H.
\tag{1}
\]

The local physical scale can be chosen as \(4L=c\beta\). Put

\[
C(z;f)=\int_0^L\frac{f(x)}{x+z}\,dx,
\qquad
|z|\le L/4,\quad \operatorname{Im}z>0.
\tag{2}
\]

The upper-half-plane condition fixes a concrete finite-regulator branch. Reflection gives the opposite prescription. Every identity below initially concerns this same prescription.

Set

\[
\Lambda_+(z)=\log(L+z)-\log z.
\tag{3}
\]

Subtracting the actual value at the pole gives the exact identity

\[
\boxed{\quad
C(z;f)=f(-z)\Lambda_+(z)+R(z;f),
\qquad
R(z;f)=\int_0^L
\frac{f(x)-f(-z)}{x+z}\,dx.
\quad}
\tag{4}
\]

The quotient in \(R\) is its holomorphic divided-difference extension at \(x=-z\). Thus \(R\) is holomorphic in a fixed disk about \(z=0\), although the two terms in (2) and (3) separately have an endpoint branch.

There is an exact representation on the fixed physical source circle

\[
\Gamma=\{|w|=2L\},
\qquad
B_+(w)=\int_0^L\frac{dx}{w-x}
=\log\frac{w}{w-L},
\tag{5}
\]

where \(B_+\) is defined by its integral and tends to zero at infinity:

\[
\boxed{\quad
R(z;f)=
\frac1{2\pi i}\oint_\Gamma
\frac{f(w)B_+(w)}{w+z}\,dw.
\quad}
\tag{6}
\]

Indeed, the Cauchy formula gives

\[
\frac{f(x)-f(-z)}{x+z}
=\frac1{2\pi i}\oint_\Gamma
\frac{f(w)}{(w-x)(w+z)}\,dw.
\tag{7}
\]

All contours in (6)–(7) have fixed clearance. Neither is claimed to replace the original interval as an integration chain for its meromorphic density. Formula (6) represents the regularized functional appearing in the exact identity (4).

## Complete pole packet

For nodes \(z_0,\ldots,z_{m-1}\), use the ordinary divided difference
\([z_0,\ldots,z_{m-1}]\), including its normalized confluent value
\(\partial_z^{m-1}/(m-1)!\). For fixed \(f\), define the finite-regulator paired packet

\[
\mathcal P_{\boldsymbol z}(f)
=[z_0,\ldots,z_{m-1}]\,C(z;f).
\tag{8}
\]

For distinct nodes,

\[
\mathcal P_{\boldsymbol z}(f)
=(-1)^{m-1}
\int_0^L
\frac{f(x)}{\prod_{a=0}^{m-1}(x+z_a)}\,dx.
\tag{9}
\]

The same formula holds at node coincidences. In particular, \(m=2\) is the complete difference of the two simple-pole terms, including their opposing scalar-gap coefficients; it is not an estimate of either term separately.

Applying the divided difference to (4) and using (6) gives

\[
\boxed{
\begin{aligned}
\mathcal P_{\boldsymbol z}(f)
={}&[z_0,\ldots,z_{m-1}]
\{f(-z)\Lambda_+(z)\}\\
&+\frac{(-1)^{m-1}}{2\pi i}
\oint_\Gamma
\frac{f(w)B_+(w)}
{\prod_{a=0}^{m-1}(w+z_a)}\,dw.
\end{aligned}}
\tag{10}
\]

This is the complete finite-regulator identity, not only its leading singular term. The first line is the explicit endpoint functional; the second is a fixed-boundary analytic functional.

For \(|z_a|\le L/4\), the circle in (5) has

\[
|B_+(w)|\le\log2,\qquad
|w+z_a|\ge7L/4.
\tag{11}
\]

Consequently the second line of (10) obeys

\[
\boxed{\quad
\left|
[z_0,\ldots,z_{m-1}]R(z;f)
\right|
\le
2L\log2\left(\frac4{7L}\right)^m H
\le C^mL^{1-m}H.
\quad}
\tag{12}
\]

There is no inverse separation between the scalar nodes. The estimate remains valid when some or all nodes coalesce. At \(m=O(D^2)\) and fixed \(L=c\beta\), its logarithm is \(O_\beta(D^2)\), with no \(D^2\log D\) contribution.

## Endpoint jet is explicit

Only the lower-endpoint logarithm is nonanalytic near zero. Define

\[
g(z)=f(-z),\qquad
\widehat C(z;f)
=C(z;f)+g(z)\log(z/L).
\tag{13}
\]

Then the exact identity is

\[
\widehat C(z;f)
=R(z;f)+g(z)\log(1+z/L).
\tag{14}
\]

The right side is holomorphic on a fixed disk. Thus all divided differences of \(\widehat C\) have a fixed-scale Cauchy norm \(C^mL^{1-m}H\).

Equation (13) records the endpoint functional which would have to be present, with that coefficient, to remove the singular germ. It is not authorization to subtract it from an actual physical current. A different choice of the reference logarithm scale changes only an analytic multiple of \(g\).

For the exactly confluent packet, put \(k=m-1\) and
\(g_j(z)=g^{(j)}(z)/j!\). The complete endpoint jet is

\[
\boxed{\quad
\frac1{k!}\partial_z^k
\{g(z)\log(z/L)\}
=
g_k(z)\log(z/L)
+\sum_{j=1}^{k}
\frac{(-1)^{j-1}}{j\,z^j}\,
g_{k-j}(z).
\quad}
\tag{15}
\]

All endpoint evaluations and derivatives in (15) have their exact normalization. In particular, the first coalescing-pole derivative contains both

\[
g'(z)\log(z/L)+\frac{g(z)}z.
\tag{16}
\]

The source derivative term alone is incomplete.

Already \(f=1\) gives

\[
C(z;1)=\log\frac{L+z}{z},\qquad
\partial_zC(z;1)=\frac1{L+z}-\frac1z.
\tag{17}
\]

Thus the one-sided clipped functional has a logarithm, and its first paired scalar derivative has a power singularity. This is a signed finite-regulator calculation. No representation of the same functional can have a regulator-uniform dual norm on bounded holomorphic sources. Including roofs, curtains, and captures in an exact contour identity does not alter this conclusion unless another actual current supplies a cancelling endpoint term.

## Genuine sector gluing

There is an affirmative complete-current result when two actual pieces share the cut. Let

\[
T(z;f_-,f_+)
=\int_{-L}^{0}\frac{f_-(x)}{x+z}\,dx
+\int_0^L\frac{f_+(x)}{x+z}\,dx,
\tag{18}
\]

with both pieces oriented from left to right and using the same upper-half-plane prescription. Assume both amplitudes are holomorphic on the source disk in (1).

Define

\[
B_-(w)=\int_{-L}^{0}\frac{dx}{w-x}
=\log\frac{w+L}{w},
\qquad
R_-(z;f_-)
=\frac1{2\pi i}\oint_\Gamma
\frac{f_-(w)B_-(w)}{w+z}\,dw.
\tag{19}
\]

The left interval has the exact endpoint factor
\(\log z-\log(z-L)\). Set

\[
g_\pm(z)=f_\pm(-z),\qquad
\Delta(z)=g_-(z)-g_+(z).
\tag{20}
\]

Then

\[
\boxed{\quad
T(z;f_-,f_+)=A(z)+\Delta(z)\log(z/L),
\quad}
\tag{21}
\]

where the complete analytic part is

\[
\begin{aligned}
A(z)={}&R_-(z;f_-)+R(z;f_+)\\
&+g_+(z)\log(1+z/L)
-g_-(z)\log(z/L-1).
\end{aligned}
\tag{22}
\]

Here

\[
\log(z/L-1)=i\pi+\log(1-z/L)
\tag{23}
\]

is the analytic branch inherited from \(\operatorname{Im}z>0\). Every term in (22) is holomorphic for \(|z|<L\). On \(|z|\le L/2\), its norm is at most
\(C(\|f_-\|_{4L}+\|f_+\|_{4L})\). A fixed parameter circle \(|\zeta|=L/2\) therefore gives, for \(|z_a|\le L/4\),

\[
\boxed{\quad
\left|[z_0,\ldots,z_{m-1}]A\right|
\le
C^mL^{1-m}
\bigl(\|f_-\|_{4L}+\|f_+\|_{4L}\bigr).
\quad}
\tag{24}
\]

Equations (19), (22), and the parameter Cauchy formula give an explicit fixed-boundary representation of this functional.

If the complete analytic germs agree, \(f_-=f_+\) near the cut, then \(\Delta=0\). In that case (21) is itself the desired representation of the complete paired sector current, with no endpoint subtraction added. All scalar divided differences obey (24).

This cancellation uses an actual oriented sum of two adjoining pieces with the same germ and prescription. Endpoint equality obtained only after a different integration, or a symmetry which does not identify these relative faces, does not establish the hypothesis. Continuation to the opposite pole prescription must likewise keep its actual residue jump; it is not implicit in (23).

## Exact matching order

Suppose \(\Delta\) is not identically zero and has vanishing order \(v\) at zero:

\[
\Delta(z)=a_vz^v+O(z^{v+1}),\qquad a_v\ne0.
\tag{25}
\]

For the \(k\)-th normalized confluent scalar derivative, the singular part of (21) is the derivative of \(\Delta(z)\log(z/L)\). Therefore:

* If \(k<v\), it is bounded as \(z\to0\) in the prescribed half-plane.
* If \(k=v\), it has a nonzero logarithmic leading term.
* If \(k>v\), it has a nonzero leading power proportional to \(z^{v-k}\).

For the last case the coefficient contributed by \(a_vz^v\) is

\[
a_v\,\frac{(-1)^{k-v-1}v!(k-v-1)!}{k!}\,
z^{v-k}.
\tag{26}
\]

The analytic part (22) cannot cancel these terms.

There is also a uniform sufficient bound. If \(\Delta\) vanishes to order at least \(m\), its bounded analytic norm and the factor \(z^m\) imply that the derivative of order \(m-1\) of
\(\Delta(z)\log(z/L)\), divided by \((m-1)!\), is bounded by
\(C^mL^{1-m}(\|f_-\|+\|f_+\|)\). One can see this by applying Cauchy on a circle of radius \(|z|/2\): the leftover factor
\(|z|\,[1+\log(L/|z|)]/L\) is bounded. The divided-difference integral over the convex hull of the nodes gives the same estimate for distinct nodes in the prescribed half-disk.

Consequently the complete \(m\)-pole sector packet has a uniform bound of the form (24) precisely when its nonanalytic endpoint defect vanishes through order \(m-1\), apart from the case where another explicitly retained endpoint current cancels that defect. For fixed amplitudes this condition is

\[
f_-^{(j)}(0)=f_+^{(j)}(0),
\qquad 0\le j<m.
\tag{27}
\]

For example, \(f_-(x)-f_+(x)=x\) gives
\(\Delta(z)=-z\). The base paired current is bounded, but its first scalar divided difference has a logarithmic divergence. This supplies a concrete obstruction to replacing full-germ matching by equality of endpoint values.

## Coupled physical family

The same decomposition applies when the inherited amplitude is a jointly holomorphic family \(F(z,x)\), including all remaining physical variables as parameters. In (4), replace \(f(-z)\) by

\[
g(z)=F(z,-z),
\tag{28}
\]

and in (6) replace \(f(w)\) by \(F(z,w)\). If this family has a common bound on
\(|z|\le L\), \(|w|\le4L\), then the fixed parameter Cauchy formula gives the same \(C^mL^{1-m}\) norm for its analytic remainder. The endpoint jet in (15) now differentiates the complete diagonal germ (28), including the actual source, regular kernel, and any moving physical arguments.

For two sectors, the defect is correspondingly

\[
\Delta(z)=F_-(z,-z)-F_+(z,-z).
\tag{29}
\]

All physical slots and the original filter remain in these amplitudes. An additional singular pair factor is not silently placed in \(F\): it must stay in the explicit pole packet or in the remaining current.

This family formulation covers a low-rank coalescing-color pair once its complete two-color coefficient has actually been put in divided-difference form. It does not supply a uniform parameter disk for an arbitrary long scalar-content chain; that disk must come from the original physical-coordinate source input. Nor does it identify the two endpoint amplitudes in (29) without a physical current identity.

## Consequence

The exact analytic boundary contribution is explicit and has the required \(C^mL^{1-m}\) norm. The remaining object is also explicit: the divided difference of the complete endpoint germ times its logarithm. A true sector gluing cancels that germ, while an actual endpoint counterterm can cancel it with the coefficient shown in (13)–(16). Without either mechanism, the finite-regulator examples (17) and (25) obstruct a regulator-uniform dual norm.

Thus the low-rank relative problem reduces to a checkable coefficient identity on the actual endpoint faces. Central residue normalization and source analyticity alone do not provide that identity.
