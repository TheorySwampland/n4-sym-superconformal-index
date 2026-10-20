# Merged source jet normalization

Date: 2026-10-20. A stopped component can be parameterized by displacements of its original physical slots, with no growing coordinate norm along a merger tree. In these coordinates a normalized source jet of total order \(J=O(D^2)\) costs a fixed-width Cauchy factor \(C_\beta^J\), and the number of different jets costs only \(\exp[O(D\log(D+1))]\). Keeping the normal variables until after the signed core estimate preserves the original \(O(D)\) auxiliary-field allowance. Neither the number of light factors nor the auxiliary-field coefficient needs to be replaced by \(J\) or \(ND\).

This note is an algebraic and source-norm transfer statement. It keeps the actual clipped current, its full original pair kernel, the original rank-\(N\) source, and the actual filter. It does not supply a norm for the remaining affine return kernel. The completed homotopy and Fourier prescriptions are inputs and are not changed here. The local normalized residue estimate below is independent of a factorization of the physical source.

The fixed-width source input is [mixed signed core source](double-scalar-mixed-core-source.md), with its retained-field implementation in [boundary row source](double-scalar-boundary-row-source.md). The exact passage from the clipped current to its ambient source dual is [clipped current source transfer](double-scalar-clipped-source-transfer.md). The accepted finite capture count is [source-retaining residue capacity](double-scalar-source-retaining-residue-capacity.md); that count is not reproved. In particular, a linear capture count does not imply a linear source-jet order.

## Original slot coordinate

Let \(q\le cD\) be the number of marked physical slots in one stopped term. These include all relevant original roots as well as auxiliary physical slots. For every merged component \(C\), choose one of its original labels \(a_C\) as representative. At its captured locus write

\[
x_a=\gamma_a y_C,\qquad a\in C,\qquad
\gamma_{a_C}=1.
\tag{1}
\]

The contents \(\gamma_a\) are the actual inherited scalar contents. Introduce independent normal displacements for the nonrepresentative original labels:

\[
x_{a_C}=y_C,\qquad
x_a=\gamma_a y_C e^{\nu_a},\qquad a\ne a_C.
\tag{2}
\]

If the representative is also varied, use \(y_C=y_C^0e^{\sigma_C}\). Then

\[
\delta\log x_a=\sigma_C+\nu_a,\qquad
\delta\log x_{a_C}=\sigma_C.
\tag{3}
\]

Every row of this linear coordinate map has coefficient sum at most two, independently of component size and tree depth. Its logarithmic Jacobian is \(1\), up to an orientation permutation. By contrast, solving for every slot as a sum of independent edge-normal displacements can produce a path of length \(O(D)\). Shrinking each of those edge disks by that path length is unnecessary for the source.

On a fixed component, a pole edge between original labels becomes

\[
\log x_a-\log x_b-\log s
=\nu_a-\nu_b+
\log\gamma_a-\log\gamma_b-\log s,
\qquad s\in\{t,u,t^{-1},u^{-1}\},
\tag{4}
\]

with \(\nu_{a_C}=0\). Every original pair factor, including its numerator zeros, is kept in these variables. Equation (4) is a change of coordinates, not a replacement by a tree kernel. Edges not used in the chosen merger may have nonzero affine return offsets. Those offsets remain part of the full kernel.

Let the actual physical source have a logarithmic ratio-annulus reserve of width \(c\beta\). Choosing

\[
|\sigma_C|<\rho,\qquad |\nu_a|<\rho,\qquad
0<\rho<c'\beta
\tag{5}
\]

with a sufficiently small fixed \(c'\) changes every individual logarithm by at most \(2\rho\), and every ratio logarithm by at most \(4\rho\). This uses the original slot coordinates, rather than a sum of widths over the \(D\) mergers. The actual source is still evaluated on all \(N\) physical slots, with repetitions when the captured alphabet has repetitions.

## Clip remains in the current

If the original physical domain of slot \(a\) is \(\mathcal D_a\), the captured component has the inherited representative domain

\[
y_C\in\bigcap_{a\in C}\gamma_a^{-1}\mathcal D_a.
\tag{6}
\]

Every inequality in (6) is retained. The same statement applies to the original angular sector, radial side, endpoint face, and any hard trace condition present in the completed current.

The normal complexification in (2) is used to estimate the holomorphic source germ on the existing current. It does not replace (6) by an uncut representative contour, and it does not differentiate a characteristic function as though it were holomorphic. When the completed construction has a boundary or contact current, that current acts on the same full-alphabet source germ. Its clipping and incidence coefficients belong to the current, not to a newly defined holomorphic source.

Consequently a Banach-valued source estimate may use an \(L^1\) norm over the actual fixed clipped base or over its prescribed face parameterization. The needed input is a common source neighborhood for those actual charts. The coordinate change above adds no \(D\)-dependent loss to that neighborhood. It does not itself prove holomorphy of an integral whose domain is allowed to vary with \(\nu\).

## Finite derivative budget

There is a useful budget before evaluating any high-order residue. Suppose an exceptional meromorphic form in \(r\) normal variables has, before normal elimination, at most \(P\) denominator factors counted with multiplicity. Factors involving the retained signed core have already been kept in the holomorphic core family; the explicit exceptional kernel is still the original marked-slot kernel.

For the rational scalar pair factor

\[
Q(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-t/z)(1-uz)(1-u/z)},
\tag{7}
\]

the original exceptional pair product has

\[
P\le 4\binom q2.
\tag{8}
\]

Additional explicit one-body factors or a fixed number of cleared layers add their actual multiplicities. If their number per original pair is bounded independently of \(N,D\), the result remains \(P=O_\beta(D^2)\).

Consider an iterated local residue branch, without separately estimating its coefficient. At one step a pole of order \(p\) requires \(p-1\) derivatives. Suppose \(j\) of those derivatives land on the holomorphic amplitude and \(k\) land on remaining denominator factors; derivatives landing on analytic numerator factors only improve the following inequality. The remaining denominator degree is at most

\[
P'=P-p+k,
\qquad j+k\le p-1.
\tag{9}
\]

Thus, if \(J_{\rm used}\) records all amplitude derivatives already taken,

\[
P'+J_{\rm used}+j\le P+J_{\rm used}-1.
\tag{10}
\]

After \(r\) normal variables have been eliminated,

\[
\boxed{\quad
J_{\rm source}+P_{\rm remaining}\le P_{\rm initial}-r.
\quad}
\tag{11}
\]

Coalescing remaining factors adds their multiplicities and does not alter this bookkeeping. Equation (11) permits \(J_{\rm source}=O(D^2)\). It does not turn the number of light flavors seen by the retained core into \(O(D^2)\): those normal variables can instead be kept unevaluated until after the core estimate.

At an exactly central fused stratum the same budget follows without choosing a residue order. Write the polar normal form as

\[
\Omega(\nu)=
\frac{P_V(\nu)\,A(\nu)\,
d\nu_1\cdots d\nu_r}
{\prod_e L_e(\nu)^{m_e}},
\qquad
\deg P_V=V,\quad \sum_em_e=E,
\tag{12}
\]

where all \(L_e\) are homogeneous linear forms and \(P_V\) is a homogeneous numerator factor. A dilation of a small closed Leray cycle shows that only the homogeneous Taylor term of \(A\) of degree

\[
J=E-V-r
\tag{13}
\]

can contribute. If \(J<0\), this local residue is zero. Higher-order analytic numerator terms reduce the order required from the physical source. Noncentral affine offsets are not erased by this scaling argument.

## Normalized source coefficient

Let \(\mathcal H(\nu)\) denote the actual holomorphic amplitude with values in a Banach space \(\mathcal B\). For example, \(\mathcal B\) can contain integration in the fixed clipped base variables while retaining the signed core. Assume the original source/core estimate gives

\[
\sup_{|\nu_a|<\rho}
\|\mathcal H(\nu)\|_{\mathcal B}\le \mathcal M_{N,D}.
\tag{14}
\]

For \(\alpha\in\mathbb N^r\), define the normalized jet

\[
J_\alpha\mathcal H
=\frac{\partial^\alpha\mathcal H(0)}{\alpha!}
=[\nu^\alpha]\mathcal H(\nu).
\tag{15}
\]

The product Cauchy formula gives

\[
\boxed{\quad
\|J_\alpha\mathcal H\|_{\mathcal B}
\le \rho^{-|\alpha|}\mathcal M_{N,D}.
\quad}
\tag{16}
\]

There is no factor \(r^{|\alpha|}\). A simultaneous displacement of any specified collection of physical slots can likewise be estimated on one diagonal disk inside (5); expanding its directional derivative into \(r^{|\alpha|}\) terms is not required.

If a normal functional has been written in the exact Taylor normalization as

\[
\mathcal T(\mathcal H)=
\sum_{|\alpha|\le J}c_\alpha J_\alpha\mathcal H,
\tag{17}
\]

then its source pairing obeys

\[
\|\mathcal T(\mathcal H)\|_{\mathcal B}
\le \mathcal M_{N,D}
\sum_{|\alpha|\le J}|c_\alpha|\rho^{-|\alpha|}.
\tag{18}
\]

This is the precise kernel interface. The coefficients \(c_\alpha\), including their signs, numerator cancellations, and any clipping coefficients, must be obtained from the full current. Equation (16) alone does not bound them.

Even when coefficients are indexed separately, the number of indices is only

\[
\#\{\alpha:|\alpha|\le J\}
=\binom{J+r}{r}
\le
\left(\frac{e(J+r)}r\right)^r.
\tag{19}
\]

For \(r=O(D)\), \(J=O(D^2)\), its logarithm is \(O(D\log(D+1))\). The much larger count \(D^J\) arises from an unnecessary expansion into ordered derivative choices; it is not the number of distinct normalized jets. Formula (19) controls indexing overhead, not the magnitude of the kernel coefficients.

## Exact confluent packet norm

A local packet gives an explicit case where the coefficient norm itself is controlled. Let \(H(z_1,\ldots,z_k)\) be arbitrary jointly holomorphic on a neighborhood of the closed polydisk \(|z_i|\le\rho\). For a pole of order \(m\) with \(0\le k\le m\), define

\[
\mathcal R_{m,k}(H)
=\frac1{k!}
\operatorname*{Res}_{z_1=\cdots=z_k=0}
\Delta_k(z)^2 H(z)
\prod_{i=1}^k\frac{dz_i}{z_i^m}.
\tag{20}
\]

On \(z_i=\rho e^{i\theta_i}\), the power of \(\rho\) in the measure and diagonal factor is \(\rho^{-k(m-k)}\). The remaining monomial has modulus one, while the unitary Vandermonde density satisfies

\[
\frac1{k!}
\int_{\mathbb T^k}|\Delta_k(e^{i\theta})|^2
\prod_i\frac{d\theta_i}{2\pi}=1.
\tag{21}
\]

Therefore

\[
\boxed{\quad
|\mathcal R_{m,k}(H)|
\le
\rho^{-k(m-k)}\|H\|_{\infty,\rho}.
\quad}
\tag{22}
\]

The constant \(1\) is sharp: a suitable sign times
\(\prod_i(z_i/\rho)^{m-k}\) attains equality. Thus the quadratic jet order \(k(m-k)\) does not force a factorial, a \(k^{k(m-k)}\) loss, or a shrinking source disk.

More generally, let

\[
p(z)=\prod_{a=1}^m(z-a_a),
\qquad |a_a|\le\vartheta\rho,\quad 0\le\vartheta<1,
\tag{23}
\]

with multiplicities allowed, and take the complete packet period on the same radius-\(\rho\) circles. Since \(|p(z_i)|\ge\rho^m(1-\vartheta)^m\),

\[
\boxed{\quad
\left|
\frac1{k!}
\oint_{|z_i|=\rho}
\Delta_k(z)^2H(z)
\prod_i\frac{dz_i}{2\pi i\,p(z_i)}
\right|
\le
(1-\vartheta)^{-km}
\rho^{-k(m-k)}
\|H\|_{\infty,\rho}.
\quad}
\tag{24}
\]

For \(k,m=O(D)\), the extra constant is \(\exp[O_\vartheta(D^2)]\), uniformly in node collisions. This is a complete-packet estimate. It does not replace a prescribed selected-minus-excluded packet by a circle enclosing both, and it does not claim that every affine mixed kernel has the form (20).

Both (22) and (24) permit the full original \(F_N=e^{R_N}B_N\), a coupled regular core factor, and all other holomorphic variables as parameters inside \(H\). Andréief factorization of \(H\) is not used.

## Original auxiliary field

Decouple the original quadratic source once, before a core or residue expansion. Denote its original auxiliary field by \(\xi\), and let \(X(\xi)\) be the field norm on the fixed physical annulus. At a fixed normal parameter \(\nu\), the \(q=O(D)\) explicitly marked original physical slots cost at most \(CqX\). The retained signed-core estimate has its original light count \(f=O(D)\), hence a field dependence of the form

\[
\|\mathcal H(\nu;\xi)\|_{\mathcal B}
\le
\mathcal A_{N,D}
\exp\!\left[
C(1+F(\xi)^2+G(\xi)^2)+C(f+q)X(\xi)
\right].
\tag{25}
\]

The constants and annulus are common on the normal polydisk. Apply Cauchy to this family before expanding a derivative of its moment determinant or its exponential source:

\[
\|J_\alpha\mathcal H(\,\cdot\,;\xi)\|_{\mathcal B}
\le \rho^{-|\alpha|}\mathcal A_{N,D}
\exp\!\left[
C(1+F(\xi)^2+G(\xi)^2)+CDX(\xi)
\right].
\tag{26}
\]

The coefficient of \(X\) is still \(O(D)\), independently of \(|\alpha|\). The original Gaussian expectation and diagonal scalar are then taken on (26). Its established Gaussian balancing gives the same \(O(D^2\epsilon_\beta)\) field cost as before the jet operation. There is no need to estimate moments of a degree-\(J\) polynomial in \(\xi\).

This argument requires the uniform holomorphic signed-core family in (25), with all its completed current terms; it cannot be applied to an arbitrary uncompleted moment integral across a moving pole. It explains why evaluating residues first and subsequently treating every differentiated pole as a new light flavor is not the appropriate norm transfer.

For the actual filter \(B_N=C_K(Q_N)\), use its collective-coordinate norm on this same full-alphabet tube. The statistic keeps its original denominator \(N^2\). If the source bound for the filter-removal difference is \(\epsilon_K\mathcal M_{N,D}\), every normalized jet in (16) has the same additional factor \(\epsilon_K\). Neither a coefficient norm of \(C_K\) nor a factor \(K^{|\alpha|}\) is introduced.

Explicit Fourier factors and their already prescribed damping or normalized jet factors remain in the completed functional. The source-coordinate argument does not change the Fourier line, discard those factors, or justify a new exchange of integration order.

## Interface

The stopped merged current can therefore be estimated in the following order: retain its original normal variables and all clipping faces; apply the signed-core and original-source bound on the fixed physical-slot tube; and only then apply its normalized Leray functional to that Banach-valued family. A complete confluent packet has the explicit norm (22) or (24). A general remaining kernel needs its own coefficient or grouped-cycle norm as in (18).

The resulting source cost for \(J=O(D^2)\) is \(O_\beta(D^2)\), with at most \(O(D\log(D+1))\) jet-index overhead and the original \(O(D)\) auxiliary-field coefficient. This removes the artificial \(D^J\), factorial, and fresh-smaller-rank-source losses. It leaves the actual affine mixed-kernel norm, rather than the source normalization, as the remaining input.
