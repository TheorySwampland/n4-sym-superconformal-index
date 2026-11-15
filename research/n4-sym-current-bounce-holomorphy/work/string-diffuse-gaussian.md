# A diffuse gravitino and its ultraviolet Schur determinant

Two different estimates must be distinguished for the intrinsic smooth frame \(F_\chi\) of [the collar-observability note](string-collar-obstruction.md). Its collective profile bounds do not make the most direct positive bulk-whitening norm finite: that norm has a linear ultraviolet divergence already in the first odd coefficient. However, integrating the bosonic field before taking a norm exposes a Grassmann commutator that removes one order from the chiral perturbation.

This note first proves both statements in an explicit flat periodic model. It then extends the high-mode Schur determinant estimate to uniformly controlled compact caps, with its heat finite-trace prescription kept explicit. The result is an exponential bound for the relative chiral internal matter Gaussian with overlapping profiles. It is not yet a bound on the full punctured-surface RNS functional or its weighted external state. Low spin modes are handled separately by unnormalized Pfaffian minors.

## Positive bulk whitening fails

On \(\mathbb T^2=(\mathbb R/2\pi\mathbb Z)^2\), let

\[
\Delta=-\partial_1^2-\partial_2^2,\qquad
|D_{\rm spin}|=\sqrt\Delta,\qquad
\partial_+=-i(\partial_1+i\partial_2),
\tag{1}
\]

and omit zero modes. Let \(P_\Lambda\) select \(0<|k|\le\Lambda\). A natural positive whitening of the matter coupling \(\int f\,\psi\,\partial X\) uses

\[
A_{f,\Lambda}
=P_\Lambda|D_{\rm spin}|^{-1/2}
M_f\partial_+\Delta^{-1/2}P_\Lambda.
\tag{2}
\]

The derivative scalar covariance is harmless:

\[
\partial_+\Delta^{-1}\partial_+^\dagger=1-P_0.
\tag{3}
\]

Nevertheless, writing \(\widehat f(q)=(2\pi)^{-2}\int f(x)e^{-iqx}d^2x\), the Fourier matrix of (2) is

\[
(A_{f,\Lambda})_{\ell k}
=|\ell|^{-1/2}\widehat f(\ell-k)
\frac{k_1+ik_2}{|k|}.
\tag{4}
\]

Consequently

\[
\|A_{f,\Lambda}\|_{\rm HS}^2
=\sum_q|\widehat f(q)|^2
\sum_{\substack{0<|\ell|\le\Lambda\\
0<|\ell-q|\le\Lambda}}\frac1{|\ell|}.
\tag{5}
\]

For fixed \(q\), the inner sum divided by \(\Lambda\) tends to \(2\pi\). A uniform bound \(C\Lambda\) permits dominated convergence. Parseval proves

\[
\boxed{
\lim_{\Lambda\to\infty}
\Lambda^{-1}\|A_{f,\Lambda}\|_{\rm HS}^2
=\frac1{2\pi}\int_{\mathbb T^2}|f(x)|^2\,d^2x.}
\tag{6}
\]

For constant \(f\), the sum is \(2\pi|f|^2\Lambda+O(\log\Lambda)\). Smooth compactly supported profiles on a coordinate patch obey the same leading formula after periodic extension. A fixed spin-lattice shift or removal of finitely many low modes does not change its leading term.

The positive boson-fermion source vector

\[
\sum_{\ell,k}(A_{f,\Lambda})_{\ell k}
\psi_\ell^\dagger a_k^\dagger|0\rangle
\tag{7}
\]

has squared norm exactly (5). Thus no cutoff-independent positive estimate follows from (3) and a uniform smooth-profile norm. A fixed rescaling of the odd parameter does not repair the limit. Adding a multiplier \((1+\Delta)^{-s/2}\) would make the constant-profile sum converge precisely for \(s>1/2\); at \(s=1/2\) it still diverges logarithmically. Such smoothing must be supplied by an actual propagation or boundary map if this particular norm is used.

This is an obstruction to a positive **bulk auxiliary representation**. It is not a divergence of the renormalized RNS amplitude or of the already proved disjoint-profile external functional. The matter and ghost pieces of the linear current occupy different positive auxiliary sectors, so vanishing total central charge cannot cancel the positive norm in (6). Signed Wick contractions and their prescribed contact terms must be used before imposing a bound of this kind.

## Integrating the scalar field first

Now retain one chiral matter sector, including its actual Grassmann signs. Write

\[
\vartheta(x)=\sum_{\alpha=1}^{R}\eta^\alpha f_\alpha(x).
\tag{8}
\]

The bosonic Gaussian integral replaces the two linear \(\vartheta\psi\partial X\) couplings by a quadratic fermion kernel of the form

\[
C_\vartheta=M_\vartheta E M_\vartheta,
\qquad
E(k)=\frac{k_1+ik_2}{k_1-ik_2}\quad(k\ne0),
\qquad E(0)=0.
\tag{9}
\]

Fixed numerical constants depend on the component convention and can be included in \(E\). The operator \(E\) is the chiral derivative covariance, a bounded order-zero Fourier multiplier. The exact component action and the necessity of retaining the mixed seagull in the nonchiral theory are given in [D'Hoker–Phong, sections 2.1 and 3.2](https://arxiv.org/html/hep-th/0110283).

Pointwise \(\vartheta(x)^2=0\), even when the profiles overlap. Thus

\[
\boxed{
C_\vartheta=M_\vartheta[E,M_\vartheta].}
\tag{10}
\]

This is stronger than counting the order of the two multiplications separately. The commutator has order minus one. With the zero mode of the chiral spin operator \(D\) omitted, choose the convention \(D(k)=k_1-ik_2\). The relative Schur perturbation

\[
B_\vartheta=D^{-1}C_\vartheta
\tag{11}
\]

has order minus two. The unnormalized fermionic Gaussian uses the Pfaffian of \(D+C_\vartheta\); its relative high-mode factor is the square root of the regularized determinant of \(1+B_\vartheta\).

Equation (10) does not justify deleting any finite trace term. In particular, order minus two is the trace-class threshold in two dimensions. Its linear trace requires the same ultraviolet prescription as the original chiral Wick functional.

## An exterior-algebra operator norm

Represent the odd variables in (8) by exterior creation operators on

\[
\mathcal E_R=\bigwedge\mathbb C^R.
\]

They preserve the Grassmann algebra and satisfy

\[
\left\|\sum_\alpha v_\alpha\eta^\alpha\right\|_{\mathrm{op}}
=\left(\sum_\alpha|v_\alpha|^2\right)^{1/2}.
\tag{12}
\]

Assume, for a fixed sufficiently large spatial derivative order \(s\), the collective bounds

\[
\sup_x\sum_\alpha|\partial^\nu f_\alpha(x)|^2
\le C_s^2,\qquad |\nu|\le s.
\tag{13}
\]

Such fixed-order bounds are the relevant profile data of the intrinsic core-cutoff frame; no sum of separate supremum estimates is substituted. Equations (12)–(13) imply dimension-independent bounds on the operator-valued function \(\vartheta\) and its derivatives. Replacing \(\eta\) by \(\epsilon\eta\), for one fixed \(\epsilon>0\), multiplies these bounds by \(\epsilon\).

In (14)–(24), use \(\vartheta\) for the field with this fixed odd scaling. Let \(\vartheta_q\) denote its operator-valued Fourier coefficient. Repeated integration by parts gives

\[
\|\vartheta_q\|_{\rm op}
\le C_s\epsilon(1+|q|)^{-s}.
\tag{14}
\]

The relative Schur matrix is exactly

\[
(B_\vartheta)_{k\ell}
=\frac1{\bar k}
\sum_q\vartheta_{k-q}
\bigl(E(q)-E(\ell)\bigr)\vartheta_{q-\ell},
\qquad k\ne0.
\tag{15}
\]

Here \(k=k_1+ik_2\), and the zero row is omitted. Splitting the sum into frequencies within a fixed fraction of the external frequency and its rapidly decaying complement, the mean-value estimate for \(E\) and (14) give, for any fixed adequate \(N\),

\[
\|(B_\vartheta)_{k\ell}\|_{\rm op}
\le C_s\epsilon^2
(1+|k|)^{-2}(1+|k-\ell|)^{-N}.
\tag{16}
\]

Choose \(s\) larger than \(N\) by a fixed amount; neither order depends on \(R\). Small external frequencies change only the constant. Define the scalar majorant matrix \(\widehat B_{k\ell}=\|(B_\vartheta)_{k\ell}\|_{\rm op}\). The lattice sums in (16) prove

\[
\|\widehat B\|_{\rm op}\le C_s\epsilon^2,
\qquad
\|\widehat B\|_{\rm HS}^2\le C_s\epsilon^4.
\tag{17}
\]

This uses an operator-valued kernel estimate, rather than tracing over the \(2^R\)-dimensional exterior space. In particular, for \(m\ge2\),

\[
\left\|\operatorname{Tr}_{\rm ws}B_\vartheta^m\right\|_{\rm op}
\le
\|\widehat B\|_{\rm HS}^2
\|\widehat B\|_{\rm op}^{m-2}.
\tag{18}
\]

The trace is over worldsheet Fourier modes only. The even Grassmann coefficients commute, while their operator realization supplies a submultiplicative norm.

## The borderline linear trace

There is an explicit check of the remaining trace in this model. Put \(\ell=k\) in (15), and change variables to \(p=k-q\):

\[
(B_\vartheta)_{kk}
=\frac1{\bar k}\sum_p
\vartheta_p\bigl(E(k-p)-E(k)\bigr)\vartheta_{-p}.
\tag{19}
\]

Taylor expansion at large \(k\), with the large-\(p\) tail controlled by (14), gives

\[
(B_\vartheta)_{kk}
=\frac{U}{\bar k^2}
+\frac{k\,V}{\bar k^3}
+R_k,\qquad
\|R_k\|_{\rm op}\le C_s\epsilon^2|k|^{-3},
\tag{20}
\]

\[
U=-\sum_p p\,\vartheta_p\vartheta_{-p},
\qquad
V=\sum_p\bar p\,\vartheta_p\vartheta_{-p},
\qquad
\|U\|+\|V\|\le C_s\epsilon^2.
\tag{21}
\]

The degree-minus-two terms have angular harmonics two and four. Their circular means vanish. This proves more than a formal statement that the principal residue is zero: their radially truncated lattice sums converge. Indeed, compare each lattice value of the homogeneous degree-minus-two function with its integral over the surrounding unit square. The error is bounded by its gradient, of order \(|k|^{-3}\), and is summable. The integral over a circular annulus is zero, and the outer boundary-square error is \(O(\Lambda^{-1})\).

Together with the absolutely summable remainder in (20), this proves

\[
\boxed{
\tau_{\rm rad}(B_\vartheta)
:=\lim_{\Lambda\to\infty}
\sum_{0<|k|\le\Lambda}(B_\vartheta)_{kk},
\qquad
\|\tau_{\rm rad}(B_\vartheta)\|_{\rm op}
\le C_s\epsilon^2.}
\tag{22}
\]

The value is not declared zero. A different admissible ultraviolet prescription can change a finite local term, and identifying its value with the string-field prescription is part of the physical normalization problem. The stress/contact contribution encoded by this trace has been retained.

## A restricted finite-odd determinant theorem

Define the radially regularized relative determinant by

\[
\log\det_{\rm rad}(1+B_\vartheta)
=\tau_{\rm rad}(B_\vartheta)
+\sum_{m=2}^{\infty}
\frac{(-1)^{m+1}}{m}
\operatorname{Tr}_{\rm ws}B_\vartheta^m.
\tag{23}
\]

For a fixed finite Grassmann algebra the series terminates in odd degree. Choose \(\epsilon\), depending only on the fixed constants in (13), so that \(C_s\epsilon^2<1/2\). Equations (18) and (22) prove a uniform bound on (23), independent of \(R\) and of the Fourier cutoff:

\[
\left\|\log\det_{\rm rad}(1+B_\vartheta)\right\|_{\rm op}
\le C_s.
\tag{24}
\]

For any fixed number of matter fields, the corresponding determinant or Pfaffian power therefore has exterior-operator norm at most \(e^{C_s}\). Acting on the exterior vacuum bounds the \(\ell^2\) norm of its coefficient vector. Undoing the fixed odd scaling and using the \(2^R\) coefficient count gives

\[
\boxed{
\sum_I
\left|[\eta_I]\,
\det_{\rm rad}(1+B_\vartheta)^{\,\nu}\right|
\le e^{C_s}
2^{R/2}\max(1,\epsilon^{-1})^R
\le C_s'{}^{\,R+1}.}
\tag{25}
\]

Here the \(\vartheta\) in (25) is again the original unscaled field, and \(\nu\) is any fixed Gaussian power, with the branch having body one. Equation (25) is a finite, arbitrary-odd-degree estimate for overlapping smooth profiles in this periodic chiral model. It does not assume disjoint supports, and it does not use an inverse power of a spin eigenvalue tending to zero: the finitely many omitted low modes must be treated separately in the unnormalized Gaussian.

The prescription contracts the boson with \(E\) first and then truncates the trace of the resulting Schur operator. Cutting all component fields simultaneously can introduce a boundary-shell finite term. Identifying those prescriptions requires that term; no equality of their finite normalizations is inferred from ultraviolet convergence.

## A compact-cap high-mode extension

There is a useful globalization of the high relative determinant that does not require an unshifted scalar or spin gap. Its precise setting is a smooth compact capped surface \(X\) with

\[
\operatorname{Area}(X)=V\le C_Ln,\qquad
\operatorname{inj}(X)\ge i_L>0,
\tag{26}
\]

and fixed-order curvature/connection derivative bounds. The constant-sized cap and transition models may be fixed once at the intrinsic length \(L\). The thick core supplies the remaining charts. Disjoint-ball packing then gives an atlas of \(O_L(V)\) fixed-size charts with bounded overlap and fixed partition derivatives. Thus the geometric constants required below are uniform in valence for this specified cap construction. The profiles are supported in the core and extended by zero through the caps, with the collective bounds (13).

Let \(D_H^{-1}\) be the inverse spin operator on singular values at least one fixed \(\mu>0\); its low block is retained for the unnormalized Pfaffian calculation. Uniform elliptic estimates give

\[
D_H^{-1}:H^u\longrightarrow H^{u+1},
\qquad \|D_H^{-1}\|\le C_{L,u,\mu}.
\tag{27}
\]

These estimates also hold after tensoring by the exterior Hilbert space, independently of its dimension. A useful parametrix is \(D^\dagger(DD^\dagger+1)^{-1}\). The difference from \(D_H^{-1}\) has order minus three on the high block; its low spectral part is smoothing with uniformly bounded Sobolev operator norms, since its frequencies are bounded by \(\mu\).

The derivative scalar covariance has a similar gap-free decomposition. On one-forms, with the scalar constant removed,

\[
E_{\rm ex}=d\Delta_0^{-1}d^\dagger
=d(\Delta_0+1)^{-1}d^\dagger
+E_{\rm ex}(\Delta_1+1)^{-1}.
\tag{28}
\]

Here \(E_{\rm ex}\) is the orthogonal exact-form projection, so its norm is at most one and it commutes with the Hodge Laplacian. The second term in (28) maps \(H^u\) to \(H^{u+2}\), uniformly. Chiral blocks give the covariance \(E\) of (9). The first term is a uniformly controlled order-zero operator constructed from a gapped resolvent.

In covariant local frames, the principal symbols of \(E M_\vartheta\) and \(M_\vartheta E'\) coincide, where \(E'\) is the same principal-symbol operator on the appropriate spin tensor bundle. Thus their difference has order minus one. Multiplication by \(M_\vartheta\) kills the common principal term because \(\vartheta^2=0\). This is the bundle version of (10). Differentiating the gapped resolvents in (27)–(28), or using their local Fourier parametrices, proves

\[
\boxed{
B_H=D_H^{-1}C_\vartheta:
H^{-2}\longrightarrow L^2,\qquad
B_H^\dagger:H^{-2}\longrightarrow L^2,
\qquad
\|B_H\|_{-2\to0}+\|B_H^\dagger\|_{-2\to0}
\le C_{L,s,\mu}\epsilon^2.}
\tag{29}
\]

The adjoint estimate uses the adjoint odd multiplication operators, whose fixed spatial derivative norms are the same. All local commutator coefficients involve only a fixed number of derivatives in (13). No inverse scalar eigenvalue has entered: the only nonlocal scalar remainder in (28) is bounded by its projection norm. The corresponding full \(L^2\) norm of \(B_H\) is \(O(\epsilon^2)\).

To pass from (29) to a determinant without tracing over exterior dimension, let \(P_j\) be dyadic spectral bands of one fixed positive scalar-type bundle Laplacian \(1+\nabla^\dagger\nabla\), with frequencies comparable to \(2^j\). Fixed-time heat bounds imply

\[
\operatorname{rank}P_j\le C_L V\,2^{2j}.
\tag{30}
\]

Equation (29) implies

\[
\|B_HP_j\|+\|P_jB_H\|
\le C_L\epsilon^2\,2^{-2j}.
\tag{31}
\]

For an operator-valued worldsheet matrix \(A\), define the complete column and row square sums by

\[
\|A\|_{2,c}^2
=\left\|\sum_{i,j}A_{ij}^\dagger A_{ij}\right\|,
\qquad
\|A\|_{2,r}^2
=\left\|\sum_{i,j}A_{ij}A_{ij}^\dagger\right\|.
\tag{32}
\]

For \(B_HP_j\), each diagonal block of \((B_HP_j)^\dagger(B_HP_j)\) is bounded by \(\|B_HP_j\|^2 I\), and only \(\operatorname{rank}P_j\) input blocks occur. The analogous output statement applies to \(P_jB_H\). Summing (30)–(31) proves

\[
\boxed{
\|B_H\|_{2,c}^2+\|B_H\|_{2,r}^2
\le C_LV\epsilon^4.}
\tag{33}
\]

This argument counts scalar worldsheet frequencies, not \(2^R\) copies of them. Operator Cauchy–Schwarz then gives

\[
\left\|\operatorname{Tr}_{\rm ws}B_H^m\right\|
\le
\|B_H\|_{2,r}\|B_H\|_{2,c}
\|B_H\|^{m-2},
\qquad m\ge2.
\tag{34}
\]

Consequently the relative \(\det_2\) factor is bounded by \(\exp(C_LV)\) after one fixed odd scaling.

The linear trace still requires a prescription. Fix the heat finite trace

\[
\tau_{\mathcal L}(B_H)
=\operatorname{FP}_{t\downarrow0}
\operatorname{Tr}_{\rm ws}
\left(B_H e^{-t\mathcal L}\right),
\qquad
\mathcal L=1+\nabla^\dagger\nabla.
\tag{35}
\]

The order-minus-two principal symbol in an orthonormal coordinate frame is the one in (20), with ordinary derivatives replaced by covariant derivatives. Scalar connection terms multiplying \(\vartheta^2\) vanish. Its fiber-circle integral is therefore zero. Subtracting this principal symbol in each fixed chart leaves an order-minus-three operator with uniform \(H^{-3}\to L^2\) bounds \(C_L\epsilon^2\). Its trace is absolutely bounded: its dyadic trace contribution is at most \(C_LV2^{2j}\epsilon^2 2^{-3j}\), and the sum converges.

For the subtracted principal symbol, the leading local heat integral vanishes by its zero angular mean. Coordinate, cutoff, and lower heat-symbol terms have the same trace bound as an order-minus-three remainder. The bounded-overlap atlas has \(O_L(V)\) charts, so the finite local contribution is bounded as well. This establishes, in the specified fixed heat prescription,

\[
\boxed{
\|\tau_{\mathcal L}(B_H)\|
\le C_L V\epsilon^2.}
\tag{36}
\]

It does not set that contribution to zero. Replacing \(\mathcal L\) or the component regulator changes a retained finite local term; only a comparison using uniformly fixed geometric data has an \(O(V)\) bound.

Combining (33)–(36) with the logarithmic series (23), and then undoing the odd scaling, gives the compact-cap result

\[
\boxed{
\sum_I\left|
[\eta_I]\det_{\mathcal L}(1+B_H)^\nu
\right|
\le \exp(C_LV+C_LR)
\le A_L^n.}
\tag{37}
\]

The [unnormalized spin-minor theorem](string-spin-minor-bound.md) supplies the complementary finite low-mode Schur Pfaffian, including low/high mixing, with no lower spin-eigenvalue bound. Thus the high relative determinant is no longer an unspecified ultraviolet factor in this capped chiral **internal matter Gaussian**, with the prescription (35). The body vacuum determinant and its scalar conversion remain exactly as in that theorem. This statement does not normalize by a small vacuum Pfaffian.

## What this does and does not settle

The [spin-minor calculation](string-spin-minor-bound.md) treats the complementary small-mode issue in its stated all-NS cap scheme. The divergence (6) occurs after any fixed low-mode removal, so that result alone cannot repair the bulk positive-whitening estimate. Conversely, (10)–(25) show that the positive divergence is not an obstruction to a correctly ordered, renormalized chiral determinant.

Several physical steps remain outside these chiral matter theorems:

* Identifying the capped heat finite trace (35), including its finite local contact term, with the chosen full punctured string-field measure. The compact-cap result is not an identity between distinct cusp and cap regularizations.
* Keeping the mixed left-right matter contact and seagull in the nonchiral Schur complement. The local mixed principal term has different order until the prescribed contact combination is made; the one-chirality calculation cannot be used to discard it.
* Treating the complete ghost Schur complement and zero-mode constraints in the same regularization, then identifying the finite local terms with the established scalar normalization. Total central charge controls an anomaly; it is not a positive-norm inequality.
* Bounding the resulting weighted external surface state and its rigged-coordinate transport. A scalar determinant bound does not alone control an arbitrary output state.

Thus the present result is a precise ultraviolet obstruction to one auxiliary route and a constructive finite-odd Schur determinant estimate, including its compact-cap high-mode extension. It identifies the useful cancellation as the actual identity \(M_\vartheta E M_\vartheta=M_\vartheta[E,M_\vartheta]\), with its finite trace retained. It does not assert that the diffuse intrinsic hub already satisfies the full Type-II vertex majorant or resolves the thermal continuation problem.
