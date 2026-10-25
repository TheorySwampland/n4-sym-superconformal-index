# A bulk Schauder estimate in the relative-strain scale

Date: 2026-10-25. The fixed-stage Euclidean inverse does not, by itself, provide a rank-uniform Newton radius. Even the real uniform cotangent lattice has a bounded Euclidean inverse while its map from bounded force to relative strain grows logarithmically with the rank. A positive Hölder exponent removes this loss in the bulk.

The useful displacement norm separates the cell mean from the optical part. The mean gains one mass derivative under the inverse, whereas the optical displacement gains the factor \(N^{-1}\). Under the complete frozen Bloch hypothesis, this gives a rank-uniform frozen inverse and a localized estimate for the actual varying-cell Jacobian. The cotangent nonlinear remainder is quadratic in the same bulk norm. These statements retain the complex tangent and do not assert Hermitian coercivity.

The estimate is local away from the logarithmic seams. The final section identifies why an ordinary global \(C^{1,\alpha}\) displacement space is not preserved by the coarse inverse, and specifies the seam estimate still needed for a full Newton theorem. The deductions below await separate independent review.

## Why bounded force is insufficient

Consider the uniform real array \(r_j=j/N\) and its normalized cotangent Jacobian, with the translation removed. On the Fourier mode \(e^{2\pi i k j/N}\),

\[
J_N^{\rm cot}e_k
=-4\pi^2 k(1-k/N)e_k,
\qquad 1\le k\le N-1.
\tag{1}
\]

Thus its Euclidean inverse is bounded uniformly in \(N\). Let \(K\le\sqrt N\), and take the bounded force

\[
f_K(x)=\sum_{\substack{1\le m\le K\\m\ {\rm odd}}}
\frac{\sin(2\pi mx)}m.
\tag{2}
\]

The sine sums in (2) are uniformly bounded. This follows by splitting the sum at \(m\asymp1/\operatorname{dist}(x,\mathbb Z/2)\), using \(|\sin(2\pi mx)|\le C m\operatorname{dist}(x,\mathbb Z/2)\) below the split and summation by parts above it. At the grid points, \(f_K\) has zero mean.

For \(u=J_N^{-1}f_K\), the derivative of its trigonometric interpolant at zero is

\[
u'(0)
=-\frac1{2\pi}
\sum_{\substack{1\le m\le K\\m\ {\rm odd}}}
\frac1{m(1-m/N)}.
\tag{3}
\]

It has magnitude comparable to \(\log K\). The adjacent-gap strain \(N|u(1/N)-u(0)|\) differs from \(|u'(0)|\) by a bounded quantity when \(K\le\sqrt N\). Consequently

\[
\boxed{
\|J_N^{-1}\|_{\ell^\infty\to{\rm strain}}
\ge c\log N-C
}
\tag{4}
\]

along this elementary uniform-lattice family. The strain denominator here is exactly \(1/N\). Thus neither a bounded \(\ell^2\) inverse nor a small maximum force alone supplies the desired nonlinear norm. The obstruction is the Hilbert-transform limit of the derivative of the acoustic inverse.

## Two-scale bulk norm

Fix a stage, a compact bulk patch, and its cell period \(l\). Write a vector on complete cells as

\[
u_{c,s}=A_c+\frac1N B_{c,s},
\qquad
A_c=\frac1l\sum_su_{c,s},
\qquad
\sum_sB_{c,s}=0.
\tag{5}
\]

The cell-center spacing in mass coordinates is \(l/N\). Let \(P\) be the cell-mean projection and \(Q=I-P\), so \(A=Pu\) and \(B=NQu\).

Choose \(0<\alpha<1\). Use the discrete periodic Hölder norm \(C_N^\alpha\) on the cell centers. It may equivalently be defined by a smooth discrete dyadic Fourier partition,

\[
\|v\|_{C_N^\alpha}
\asymp
\|v\|_\infty+
\sup_{j\ge0}2^{j\alpha}\|\Delta_jv\|_\infty.
\tag{6}
\]

The top dyadic block includes the grid cutoff. This definition avoids any use of a trigonometric interpolation operator on arbitrary bounded samples. The equivalence with the grid difference quotient for \(0<\alpha<1\) follows from the usual low/high frequency split and the finite-difference estimate for each smooth dyadic block; its constants are independent of the grid length.

Let \(D_N\) denote the cell-coordinate Fourier derivative. Define

\[
\boxed{
\|u\|_{X_N^\alpha}
=\|A\|_{C_N^\alpha}
+\|D_NA\|_{C_N^\alpha}
+\|B\|_{C_N^\alpha},
\qquad
\|f\|_{Y_N^\alpha}=\|f\|_{C_N^\alpha(\mathbb C^l)}.
}
\tag{7}
\]

All finite-dimensional cell norms are equivalent at the selected stage. The physical microscopic amplitude is \(B/N\); it is not measured as an order-one displacement.

On a compact bulk patch the tangent is bounded away from zero and the selected cell has uniform translated pair clearance. Therefore

\[
\boxed{
\|u\|_{{\rm strain};\,\rm bulk}
\le C_{M,\rm patch}\|u\|_{X_N^\alpha}.
}
\tag{8}
\]

For different cells, the mean difference is bounded by \(\|D_NA\|_\infty\) times their mass separation. The optical difference is at most \(2\|B\|_\infty/N\). The cell clearance handles bounded label separations, and the coarse chord handles larger separations. This proves (8), including complex nearest-image gaps.

## Frozen inverse without a rank loss

Freeze one regular cell and its actual complex tangent \(a\). For a repeated reference ring with \(N=lK\), the physical Bloch symbol is

\[
\mathcal J_N(\theta)=\frac N{a^2}J^{\rm fr}(\theta),
\qquad \theta=m/K.
\tag{9}
\]

Assume the complete symbol is invertible for \(0<\theta<1\), and the zero-frequency cell has exactly its translation kernel. These are the [frozen hypotheses used in bulk compactness](finite-beta-variable-cell-compactness-39.md). The coefficient pencil gives the nonzero acoustic slope. In the cell-label basis, the inverse has the expansions

\[
\begin{aligned}
[J^{\rm fr}(\theta)]^{-1}
&=-\frac{l}{4\pi^2\theta}P+R_+(\theta),
&&\theta\downarrow0,\\
[J^{\rm fr}(1-\theta)]^{-1}
&=-\frac{l}{4\pi^2\theta}P+R_-(\theta),
&&\theta\downarrow0,
\end{aligned}
\tag{10}
\]

after the standard periodic Bloch gauge is used. The matrices \(R_\pm\) and their fixed finite number of one-sided derivatives are bounded. Complex symmetry identifies the residue with the cell-mean projection: the right and left translation vectors are both \(\mathbf1\). No positivity is needed.

For the displacement in (5), the multipliers taking \(f\) to \(D_NA\) and to \(B\) are respectively

\[
M_A(\theta)
=\frac{2\pi i a^2\theta}{l}
P[J^{\rm fr}(\theta)]^{-1},
\qquad
M_B(\theta)
=a^2Q[J^{\rm fr}(\theta)]^{-1},
\tag{11}
\]

with the signed representative of \(\theta\) in the first formula. The pole in \(M_A\) is canceled by the derivative; the pole in \(M_B\) is killed by \(QP=0\). Both multipliers are smooth away from the acoustic point, have finite one-sided limits there, and obey

\[
\sup_{\theta\ne0}
\bigl(\|M(\theta)\|
+|\theta|\|M'(\theta)\|
+|\theta|^2\|M''(\theta)\|\bigr)<\infty.
\tag{12}
\]

The same statement holds in the other acoustic chart. Its constant retains the actual Bloch margin and cell conditioning.

Here is an elementary uniform multiplier bound. On a dyadic block \(|m|\asymp2^j\), the localized symbol has size \(O(1)\) and second discrete difference \(O(2^{-2j})\). Its convolution kernel \(k_j(h)\) satisfies

\[
|k_j(h)|
\le C\min\left\{\frac{2^j}K,
\frac{K}{2^j(1+|h|)^2}\right\},
\qquad \sum_h|k_j(h)|\le C.
\tag{13}
\]

The first estimate is the direct Fourier sum; the second follows from two summations by parts. Split the kernel sum at \(|h|\asymp K/2^j\) to obtain the last bound. Since the multiplier commutes with the dyadic blocks, (13) proves its boundedness on (6), uniformly in \(K\).

At zero frequency the mean forcing must vanish, and the optical forcing is inverted by the finite matrix \(J^{\rm fr}(0)|_{\operatorname{ran}Q}\). The mean displacement is fixed to zero. A discrete Poincaré estimate then bounds \(A\) by \(D_NA\). Consequently

\[
\boxed{
\|\mathcal J_N^{-1}f\|_{X_N^\alpha}
\le C_{M,\alpha}\|f\|_{Y_N^\alpha},
}
\tag{14}
\]

with a constant independent of rank. This proves the frozen relative-strain inverse in a concrete norm. It also identifies exactly where the bounded-force counterexample is excluded: the norms of (2) in \(C_N^\alpha\) grow with \(K\).

## Localization for the actual varying cell

Let \(\chi\) be supported on a compact union of open stage intervals and constant across the labels of each complete cell. Let \(\chi_1=1\) on a slightly larger neighborhood of its support. Use the original partially exact array, or the [cell-parameter detour array](finite-beta-cell-parameter-detour-39.md) on the exact coarse geometry. At sufficiently large rank all joins, remainders, and exact seam blocks lie outside this compact support.

The frozen estimate gives the following actual bulk estimate:

\[
\boxed{
\|\chi u\|_{X_N^\alpha}
\le C_{M,\chi,\alpha}
\left(
\|\chi_1 J_Nu\|_{Y_N^\alpha}
+\|u\|_{\ell^2_N}
\right),
\qquad
\|u\|_{\ell^2_N}^2=\frac1N\sum_i|u_i|^2.
}
\tag{15}
\]

Here are the kernel estimates needed for this localization. They also explain the distinction from an absolute-row-sum argument. On a compact patch, write its smooth model coordinates as

\[
r_{c,s}=\Phi(x_c)+\frac{a(x_c)}Nq_s(x_c),
\qquad x_c=lc/N.
\tag{16}
\]

The harmless \(O_M(N^{-2})\) placement corrections have the same compact-interior smooth bounds. The cotangent edge matrix between cells at offset \(h\) has size \(C_MN/(1+h^2)\), first \(h\)-difference bounded by \(C_MN/(1+|h|^3)\), and second difference bounded by \(C_MN/(1+|h|^4)\). Cell-coordinate differences gain the factor \(N^{-1}\) on a fixed compact patch. These follow by differentiating the nonvanishing denominator in (16), using cell clearance for bounded \(h\) and the coarse chord for larger \(h\).

For the acoustic component, extract the leading even tail

\[
-\frac{2N}{a(x_c)^2l h^2}P
\tag{17}
\]

before estimating the remaining cell matrix. Multiplication by \(A_c-A_{c-h}\) converts its odd first-moment part into a Hilbert kernel. The optical component is already controlled by the absolutely summable inverse-square tail because its physical amplitude is \(B/N\). The fixed-cell offset correction to (17) has one additional inverse power of \(|h|\), and is bounded by the same dyadic argument as (13).

If the patch has mass diameter \(\delta\), freezing \(a,q\) at its center therefore gives

\[
\|(J_N-J_N^0)u\|_{Y_N^\alpha}
\le \omega_{M,\alpha}(\delta)\|u\|_{X_N^\alpha}
+C_{M,\delta,\alpha}\|u\|_{\ell^2_N},
\qquad
\omega_{M,\alpha}(\delta)\longrightarrow0,
\tag{18}
\]

for vectors supported in the smaller patch, with the separated interactions included in the last term. For example, a smooth coefficient varying on scale one has \(C^\alpha\) variation \(O(\delta^{1-\alpha})\) after its value at the patch center is removed. Curvature terms gain one factor \(|h|/N\); on the local patch their leading acoustic contribution is bounded by this same small modulus. The dyadic estimates for the remaining kernels are uniform in the rank. The smooth Gaussian and complete modular source are separated lower-order kernels here.

The commutator has the lower-order bound

\[
\|[J_N,\chi]u\|_{Y_N^\alpha}
\le C_{M,\chi,\alpha}
\left(\|Pu\|_{C_N^\alpha}
+\|Qu\|_{C_N^\alpha}\right)
+C_{M,\chi,\alpha}\|u\|_{\ell^2_N}.
\tag{19}
\]

Indeed, the cutoff difference contributes \(h/N\). After extraction of (17), the leading term is an odd \(1/h\) convolution; the remaining kernels are absolutely summable or separated. Equation (13) gives its Hölder bound. Bounding this leading term by absolute row sums would incorrectly introduce \(\log N\).

Apply (14) to each cut-off vector, absorb (18) by choosing the patch after its frozen margin, and use (19). The optical lower-order term is \(N^{-1}\|B\|_{C_N^\alpha}\). For the acoustic term use the uniform dyadic interpolation estimate

\[
\|A\|_{C_N^\alpha}
\le\epsilon\|D_NA\|_{C_N^\alpha}
+C_{\epsilon,\alpha}\|A\|_{\ell^2_N}.
\tag{20}
\]

A finite nested cutoff cover proves (15). The reference ring can be completed by fewer than \(l\) labels outside the patch, as in the compactness argument; that change affects only separated terms. Thus no divisibility subsequence is required.

If the actual trace-zero Euclidean inverse is bounded by \(B_M\), substitute \(u=J_N^{-1}f\) in (15). Since normalization does not change the Euclidean operator norm,

\[
\boxed{
\|\chi J_N^{-1}f\|_{X_N^\alpha}
\le C_{M,\chi,\alpha}
\left(
\|\chi_1f\|_{Y_N^\alpha}
+B_M\|f\|_{\ell^2_N}
\right).
}
\tag{21}
\]

This is a quantitative bulk consequence of the batch-39 inverse. It does not replace \(B_M\) by a stage-independent constant and does not require a factor such as \(B_M/M\) to be made small by increasing the rank.

## Uniform Hölder bound for the base force

The affine term in the nonlinear estimate below needs more than a maximum bound on the base force. For each compact bulk cutoff, the actual base cotangent force satisfies

\[
\boxed{
\|\chi f_N^{\rm cot}(r)\|_{Y_N^\alpha}
\le C_{M,\chi,\alpha},
}
\tag{21a}
\]

uniformly in rank. In fact it has a cell-vector \(C^1\) interpolant with a uniform bound on a slightly smaller compact patch. This follows from the smooth model (16), rather than from a bound on the total force alone.

Here is a direct near/far proof. Choose a smooth even cutoff in the cell-center mass separation, supported within a fixed small bulk neighborhood. In the near part, write the source cell relative to the target as \(c-h\). With \(x=x_c\), the scaled nearest-image denominator is

\[
D_{s,t}(x,h)
=N[\Phi(x)-\Phi(x-lh/N)]
+a(x)q_s(x)-a(x-lh/N)q_t(x-lh/N).
\tag{21b}
\]

The near rational force is twice the sum of \(D_{s,t}^{-1}\), with the self term omitted. For bounded \(h\), translated cell clearance and the compact smooth bounds give uniform bounds on the denominators and their \(x\)-derivatives. For larger \(|h|\) within the cutoff support, Taylor expansion gives

\[
D_{s,t}(x,h)
=a(x)lh+a(x)[q_s(x)-q_t(x)]
+O_M\!\left(\frac{h^2+|h|}{N}\right),
\tag{21c}
\]

and the same remainder estimate after one \(x\)-derivative. Shrink the fixed cutoff neighborhood so the leading chord stays uniformly protected. Subtracting \(1/[a(x)lh]\) from the reciprocal then gives, with its first \(x\)-derivative, the bound \(C_M(h^{-2}+N^{-1})\). The leading terms at \(h\) and \(-h\) cancel exactly. Hence

\[
\left|
\sum_t\left[D_{s,t}(x,h)^{-1}+D_{s,t}(x,-h)^{-1}\right]
\right|
+
\left|
\partial_x\sum_t\left[D_{s,t}(x,h)^{-1}+D_{s,t}(x,-h)^{-1}\right]
\right|
\le C_M\left(h^{-2}+N^{-1}\right).
\tag{21d}
\]

The sum of (21d) over \(1\le h\le c_MN\) is bounded independently of \(N\). The fixed-cell part can also be read from the frozen identity
\(f_{p,s}^{\rm fr,cot}=-2\pi i\widetilde\lambda_p c_{p,s}/a\): the selected cell path and tangent make it a bounded smooth cell-vector function. Equation (21d) controls the varying-cell correction without taking absolute values of the uncanceled \(1/h\) tail.

Replacing the nearest rational kernel by the physical cotangent adds an analytic kernel with bounded derivatives on this compact patch. The complementary far sum has a fixed positive translated chord separation. It is a normalized sum of smooth functions of the target point, so its value and first target derivative are bounded independently of the number or detailed placement of the sources. The cutoff derivative is supported in the same separated region. Integer remainders and the exact seam correction occur only in this far sum. This proves the asserted cell-vector \(C^1\) bound and hence (21a). The optional analytic pullback placement has the same compact derivative bounds and does not change the argument.

The Gaussian and complete smooth-source forces likewise have bounded cell-vector \(C^1\) norms: their normally convergent first derivatives are bounded on the protected tube, the target position has bounded compact derivative, and the normalized source mass is one. Thus the full original source is retained. No implication from an \(L^\infty\) force estimate to a Hölder estimate is used.

## Quadratic bulk remainder

Let \(h\) be supported on a compact bulk patch and have small \(X_N^\alpha\) norm. Its gap strain is small by (8). Write

\[
Q_N(h)=f_N(r+h)-f_N(r)-J_Nh.
\]

On a slightly larger compact bulk patch,

\[
\boxed{
\|Q_N(h)\|_{Y_N^\alpha}
\le C_{M,\chi,\alpha}\|h\|_{X_N^\alpha}^2,
}
\tag{22}
\]

and the corresponding difference estimate is

\[
\|Q_N(h)-Q_N(k)\|_{Y_N^\alpha}
\le C_{M,\chi,\alpha}
(\|h\|_{X_N^\alpha}+\|k\|_{X_N^\alpha})
\|h-k\|_{X_N^\alpha}.
\tag{23}
\]

The estimate is uniform in the rank. Its singular algebra can be checked directly from each rational image:

\[
\frac1{d+e}-\frac1d+\frac e{d^2}
=\frac{e^2}{d^2(d+e)}.
\tag{24}
\]

For the optical displacement, \(e=O(\|B\|/N)\); the resulting inverse-cube cell tail is absolutely summable. Its Hölder estimate follows from the algebra property of \(C^\alpha\) and the same cell-coordinate difference bounds as above. Mixed acoustic-optical terms have an inverse-square tail and obey the same estimate.

The pure acoustic part must be paired across positive and negative cell offsets. Its apparent \(1/h\) tail is odd. Subtract the local affine displacement before using absolute values. The leading affine contribution is a scalar \(C_N^\alpha\) coefficient, quadratic in the local strain, times the base cotangent force. Equation (21a) and the Hölder algebra estimate control this product in \(Y_N^\alpha\); a maximum bound alone would not suffice. The remainder uses

\[
|A(x)-A(x-t)-tA'(x)|
\le C\|A'\|_{C^\alpha}|t|^{1+\alpha}.
\tag{25}
\]

Its paired near sum is bounded by \(\sum_{1\le|h|\le N}|h|^{\alpha-1}N^{-\alpha}\), uniformly in \(N\). For a Hölder difference at mass separation \(s\), split the cell offsets at \(|h|\asymp Ns\). The near sum is \(O(s^\alpha)\). In the far sum differentiate the acoustic divided difference; its derivative is bounded by \(C|h/N|^{\alpha-1}\), so that part is \(O(s\int_s^1t^{\alpha-2}dt)=O(s^\alpha)\). The cell-offset corrections retain an additional inverse power and are absolutely summable. This proves (22); polarizing (24) gives (23).

The complete source has normally convergent derivatives on the protected tube and gives an ordinary quadratic \(C^\alpha\) bound. The Gaussian part is exactly linear. Thus no modular mode is discarded in (22).

Equations (21)–(23) provide the bulk ingredients of a Newton contraction. The necessary forcing smallness depends on the fixed-stage inverse and Hölder constants, rather than on a power of \(N\). A compactly supported cell-detour mismatch is smooth in this force norm. Its amplitude in \(Y_N^\alpha\), not only its maximum, must be small enough for that contraction. For example, a regular detour bump \(\Delta_\varepsilon(t)=\varepsilon b((t-t_0)/\varepsilon)\) has \(C^\alpha\) norm \(O(\varepsilon^{1-\alpha})\), so its Hölder force can tend to zero even though its \(C^1\) norm does not. This observation does not control the inverse constant as the detour shrinks; the Bloch margin may deteriorate at the same time.

## The seam space still needed

An ordinary global physical \(C^{1,\alpha}\) displacement norm is not invariant under the coarse inverse. Already in the bare exact-contour model,

\[
\rho(z)=1+a_\rho\sum_jL_j(z),
\qquad
q=q_0[U]+r,
\qquad r\in C^{1,\alpha},
\]

the finite-part condition only gives, near a seam,

\[
q(z)-U_j\rho(z)=D_j(z-z_j)+o(|z-z_j|),
\qquad
u(z)-U_j
=\frac{D_j(z-z_j)+o(|z-z_j|)}{\rho(z)}.
\tag{26}
\]

For \(D_j\ne0\), the physical derivative of \(u\) has a \(1/\log|z-z_j|\) modulus. It is bounded but not \(\alpha\)-Hölder for any positive \(\alpha\). This behavior is compatible with the exact weak Green theorem and cannot be excluded by imposing an extra smoothness assumption on its kernel or inverse.

The natural global candidate therefore combines the local bulk norm (7) with the [forced coarse inverse's logarithmic flux remainder](finite-beta-coarse-forced-flux-inverse-40.md) and the optical envelope

\[
\sup_{i\ {\rm near\ a\ seam}}
N|a_i|^{-2}|(Qu)_i|<\infty.
\tag{27}
\]

The acoustic seam jet includes \((z-z_j)/\rho(z)\), rather than demanding ordinary physical \(C^{1,\alpha}\) regularity. The [relative-strain seam estimate](finite-beta-optical-corrector-strain-38.md) already treats the optical envelope in (27), and the [endpoint refinement and seam retraction](finite-beta-endpoint-refinement-seam-retraction-40.md) extends its sufficient geometric class to physical Whitney \(C^{1,\alpha}\) acoustic fields. Extending that theorem to the inverse's general acoustic logarithmic jets still needs paired endpoint kernel estimates. An absolute inverse-cube estimate loses the necessary cancellation and may produce a spurious \(\log\log N\).

Accordingly, the results proved here are the obstruction (4), the frozen inverse (14), the actual localized inverse estimate (21), and the quadratic bulk bounds (22)–(23). The subsequent [mixed Dini space](finite-beta-seam-dini-forcing-space-40.md) and [continuum paired estimate](finite-beta-continuum-logarithmic-quadratic-40.md) provide an inverse-closed straightened continuum seam graph space. A full discrete Newton theorem still needs its uniform actual-array counterpart, together with control of the actual residual in that force norm. The fixed-stage Euclidean inverse and small maximum residual do not alone imply those requirements.
