# Complete transverse period as a signed hook pairing

Date: 2026-10-28. Fifteenth analytic batch, starting from `e8f2f40`. **The macroscopic signed Haar/scalar rate remains unevaluated.** This record eliminates all three inner physical coefficient circles exactly, before gauge modulus, as a finite complex-Poisson polynomial with every original source mode and SU term retained. It applies to every original transverse charge, not only the diagonal or equal-nome specialization. In the diagonal sector the complete polynomial is a tridiagonal hook pairing with an explicit signed spectrum. Its diagonal-hook cancellation and root null channel are exact at the regular-kernel level; they do not delete a scalar pole current. A whole-gauge first-degree period is also evaluated on every strict nonreal scalar fiber as a calibration. None of these statements supplies the missing signed rate at \(L\asymp N^2\), or performs the fourth scalar extraction.

The unit entry, fifteenth coordination, and fourteenth continuation were read. The complete scalar Hall–Littlewood rank operator in [connected-scalar-pressure.md, equation (2)](connected-scalar-pressure.md) is an unchanged input. The two-scalar Hall–Littlewood identity is already recorded in [signed-bmn-character.md, equation (20)](signed-bmn-character.md) and is not claimed as new. The Markdown style skill is applied. One symbolic identity checks the new first-degree assembly; no parameter scan, child assignment, unchanged-proof review, report edit, or commit was performed.

The eighth-batch [complete transverse coefficient period](complete-transverse-period.md), equations (7)–(8) and (34), already evaluates the complete conditional period at \(L\asymp N^2\) on explicit gauge-density neighborhoods and proves an above-gravity gauge-total-variation lower rate. That result includes every homologous three-fugacity contour change, including \(U\)-dependent contours, and an open scalar-phase arc for arbitrary \(r_N\to1\). The new contribution here is the all-charge finite Poisson/hook representation, its algebraic cancellations, and the fixed-degree whole-gauge calibration—not a newly completed obstruction class or a first macroscopic conditional saddle. For the original unweighted current, taking gauge modulus after (15) or (33) remains subject to that earlier obstruction. A useful estimate must retain the remaining signed Haar/scalar pairing; the old lower bound is not inferred for arbitrary inserted gauge weights.

## Original source and coefficient order

For an original unitary matrix, write

\[
p_m=\operatorname{Tr}U^m,
\qquad
T_m(U)=\frac{p_mp_{-m}-1}{m}.
\tag{1}
\]

The \(-1\) is the original SU subtraction. Always impose \(q=xuv/p\) in

\[
F_N(X,U)=\exp\left[\sum_{m\ge1}T_m(U)f_m(X)\right],
\quad
f_m=1-\frac{(1-x^m)(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{2}
\]

For \(|x|<1\), its complete scalar factor is

\[
\mathscr S_N(x,U)
=\exp\left[\sum_{m\ge1}T_m(U)x^m\right]
=(1-x)\prod_{i,j=1}^{N}(1-xz_i/z_j)^{-1}.
\tag{3}
\]

All scalar modes are present in (3). Define the actual inner period at fixed original gauge matrix by

\[
\mathcal C_{N;B,C,D}(U;x)
=[u^Bv^Cp^D]F_N(x,u,v,p;U),
\tag{4}
\]

where the bracket is the complete three-circle Cauchy integral in the strict physical chamber. No transverse phase patch has been selected. The relevant nonempty support has

\[
B,C\ge0,\qquad D\ge-\min(B,C),
\qquad H:=B+C+D\ge0.
\tag{5}
\]

Outside this support the coefficient is zero. The weight \(H\) assigns grade one to each of \(u,v,p,q\), with \(x\) grade zero. Thus every nonconstant transverse term in Adams mode \(m\) has grade at least \(m\).

## A finite complex-Poisson functional

For \(1\le m\le H\), introduce indeterminates \(J_m\) and the parameters

\[
\zeta_m=-(1-x^m)T_m(U).
\tag{6}
\]

Define the linear functional \(\mathfrak P_{\boldsymbol\zeta}\) on polynomials by its falling-factorial moments:

\[
\boxed{
\mathfrak P_{\boldsymbol\zeta}
\prod_{m=1}^{H}(J_m)_{\underline{a_m}}
=\prod_{m=1}^{H}\zeta_m^{a_m}.}
\tag{7}
\]

This is finite algebra. Equivalently, for a polynomial \(P\),

\[
\mathfrak P_{\boldsymbol\zeta}P
=e^{-\sum_m\zeta_m}
\sum_{j_1,\ldots,j_H\ge0}
P(\mathbf j)\prod_m\frac{\zeta_m^{j_m}}{j_m!},
\tag{8}
\]

but the polynomial moment definition (7) is used before taking any rank limit. The parameters are generally complex or negative. This is not a positive probability law, and its squares below are bilinear squares, not absolute squares.

Let

\[
\mathsf H_{\mathbf J}(z)
=\prod_{m=1}^{H}(1-z^m)^{-J_m}
=\sum_{k\ge0}h_k(\mathbf J)z^k,
\]
\[
\mathsf E_{\mathbf J}(z)
=\mathsf H_{\mathbf J}(z)^{-1}
=\sum_{k\ge0}e_k(\mathbf J)z^k.
\tag{9}
\]

Here \(e_k\) is the coefficient of the reciprocal generating series, so it is the **signed** elementary function. Set \(h_0=e_0=1\), with negative subscripts zero. Each displayed coefficient is a polynomial in the finitely many \(J_m\); assigning weight \(m\) to \(J_m\) gives weighted degree at most its subscript.

## Exact elimination of all three electric circles

Define the finite polynomial

\[
\boxed{
\mathcal P_{B,C,D}(\mathbf J;x)
=\sum_{k=\max(0,-D)}^{\min(B,C)}
x^k h_{k+D}(\mathbf J)h_k(\mathbf J)
e_{B-k}(\mathbf J)e_{C-k}(\mathbf J).}
\tag{10}
\]

An empty range means zero. The complete inner period is exactly

\[
\boxed{
\mathcal C_{N;B,C,D}(U;x)
=\mathscr S_N(x,U)\,
\mathfrak P_{\boldsymbol\zeta}
\mathcal P_{B,C,D}(\mathbf J;x).}
\tag{11}
\]

To prove it, put

\[
R_m=\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\]

The exact factor of mode \(m\) after removing its scalar part is

\[
e^{T_m(f_m-x^m)}
=e^{\zeta_m(R_m-1)}
=\mathfrak P_{\zeta_m}R_m^{J_m}.
\tag{12}
\]

For the finite head, the product of the powers \(R_m^{J_m}\) is

\[
\mathsf E_{\mathbf J}(u)\mathsf E_{\mathbf J}(v)
\mathsf H_{\mathbf J}(p)\mathsf H_{\mathbf J}(xuv/p).
\tag{13}
\]

In its complete \(p^D\) extraction, a term \(h_jp^j\) from the first denominator series pairs with \(h_k(xuv/p)^k\), so \(j=k+D\). The remaining powers of \(u,v\) are \(B-k,C-k\). This gives precisely (10), including every derivative split and the independent spin-difference charge.

The finite head is exact. By (5), a nonconstant transverse term from \(m>H\) cannot contribute to the requested coefficient. Every such mode contributes its full scalar factor, already retained in (3). Thus (11) is not an approximation obtained by truncating physical modes. One may prove it first at any finite mode cutoff greater than \(H\) and then restore the normally convergent scalar product.

The polynomial in (10) has weighted \(J\)-degree at most

\[
(k+D)+k+(B-k)+(C-k)=H.
\tag{14}
\]

After (7), it is a polynomial in \(x\) of degree at most \(H+\min(B,C)\). This matches the existing finite physical-grade interface; no new sharp degree theorem is being claimed. The new point is that the **complete three-circle sign cancellation** has been carried out in the explicit finite polynomial (10) before gauge modulus.

## Exact original weighted current

Let \(\chi_N(U)\) be any bounded, physical-fugacity-independent, common-rotation-invariant original-gauge weight. Integrating (11) on the unchanged original gauge cycle gives

\[
\boxed{
C_{N;B,C,D}^{\chi}(x)
=\int_{SU(N)}\chi_N(U)\mathscr S_N(x,U)
\mathfrak P_{\boldsymbol\zeta(U,x)}
\mathcal P_{B,C,D}(\mathbf J;x)\,dU.}
\tag{15}
\]

It is exactly the full inner coefficient of the weighted index. The common-rotation property permits the normalized U lift when useful; it does not change the original SU factor in (1) or (3). A finite neutral Poisson-band weight is allowed, but is not silently replaced by the unweighted Haar measure.

For every original scalar charge \(A\),

\[
\boxed{
c_N^\chi(A,B,C,D)=[x^A]C_{N;B,C,D}^{\chi}(x).}
\tag{16}
\]

Equations (10)–(16) hold coefficientwise through every rank before any local window, Gaussian norm, or asymptotic limit. They therefore preserve the entire physical charge family needed for those later operations. No phase edge, contact boundary, or assigned complement has been dropped: the three inner circles have been integrated as complete periods, and the gauge and scalar cycles are unchanged.

The rest of this record simplifies the exactly diagonal case \(B=C=L,D=0\). Its special hook structure is not asserted for neighboring off-diagonal charges; those retain the general formula (10).

## The diagonal period is a tridiagonal hook pairing

For the diagonal charge, (10) becomes

\[
\mathcal P_L(\mathbf J;x)
=\sum_{k=0}^{L}x^k
\{h_k(\mathbf J)e_{L-k}(\mathbf J)\}^2.
\tag{17}
\]

Introduce the virtual alphabet \(\mathcal A_{\mathbf J}\) by

\[
p_n(\mathcal A_{\mathbf J})
=\sum_{m\mid n}mJ_m.
\tag{18}
\]

Then \(h_k(\mathbf J)\) is its complete symmetric function, while
\(e_k(\mathbf J)=(-1)^k e_k^{\rm std}(\mathcal A_{\mathbf J})\). The Pieri identity gives adjacent hooks. Write

\[
R_j=s_{(L-j,1^j)}(\mathcal A_{\mathbf J}),
\qquad0\le j\le L-1,
\qquad R_{-1}=R_L=0.
\tag{19}
\]

The square in (17) removes the elementary-function sign, and the entire sum is

\[
\boxed{
\mathcal P_L
=(1+x)\sum_{j=0}^{L-1}x^{L-j-1}R_j^2
+2\sum_{j=1}^{L-1}x^{L-j}R_jR_{j-1}.}
\tag{20}
\]

This is a coherent identity before the complex-Poisson functional and the original gauge integral. No absolute value or diagonal approximation has been taken.

Choose a local square root of \(x\ne0\) and put

\[
S_j=x^{(L-j-1)/2}R_j.
\]

Then

\[
\mathcal P_L=\mathbf S^{\mathsf T}M_L(x)\mathbf S,
\quad
M_L(x)=
\begin{pmatrix}
1+x&\sqrt x&&\\
\sqrt x&1+x&\sqrt x&\\
&\ddots&\ddots&\ddots\\
&&\sqrt x&1+x
\end{pmatrix}.
\tag{21}
\]

The sine transform diagonalizes this matrix exactly. With

\[
Y_k=\sqrt{\frac2{L+1}}\sum_{j=0}^{L-1}
\sin\!\left(\frac{(j+1)k\pi}{L+1}\right)S_j,
\]

we obtain the full signed spectral form

\[
\boxed{
\mathcal P_L=\sum_{k=1}^{L}\lambda_k(x)Y_k^2,
\qquad
\lambda_k(x)=1+x+2\sqrt x\cos\frac{k\pi}{L+1}.}
\tag{22}
\]

Although the chosen coordinates use a square root, (20) is a polynomial identity and fixes the branch-independent period. For \(x=e^{i\theta}\),

\[
\lambda_k(x)=2e^{i\theta/2}
\left(\cos\frac\theta2+\cos\frac{k\pi}{L+1}\right).
\tag{23}
\]

The real signs in parentheses are generally mixed. In addition, \(\mathfrak P_{\boldsymbol\zeta}\) is a complex functional. Thus (22) does not turn (15) into a positive norm; replacing its signed terms by their moduli would lose the newly explicit cancellation.

## Evaluated factor-level cancellation and the retained pole current

Equation (20) proves that the **entire diagonal-hook channel** has the exact factor \(1+x\). At \(x=-1\), all of those diagonal terms cancel simultaneously, pointwise as a regular coefficient polynomial for every original gauge matrix. What remains is exactly the adjacent-hook term in (20), followed by the same complete functional (7) and scalar/gauge factors. It is not an omitted complement.

The determinant gives a second exact identity:

\[
\boxed{
\det M_L(x)=1+x+\cdots+x^L.}
\tag{24}
\]

Indeed the continuant satisfies \(D_L=(1+x)D_{L-1}-xD_{L-2}\), with \(D_0=1,D_1=1+x\). If \(\omega=e^{2\pi i a/d}\ne1\) and \(d\mid L+1\), precisely one channel of (22) vanishes at \(x=\omega\). For \(x=i\) and \(L\equiv3\pmod4\), it is

\[
k=\frac{3(L+1)}4,
\qquad \lambda_k(i)=0.
\tag{25}
\]

Its zero is simple; on a local branch,

\[
\lambda_k'(\omega)=\frac{\omega-1}{2\omega}\ne0.
\tag{26}
\]

These are evaluated zeros of a **regular algebraic kernel**, not zeros of the original index at a scalar boundary. The factor \(\mathscr S_N(x,U)\) in (3) still has its scalar pole and contact structure. After gauge integration, a vanishing kernel factor can lower a pole order while leaving a nonzero principal part. For an arbitrary bounded gauge weight, no meromorphic extension through the unit scalar circle has been assumed at all.

Inside \(|x|<1\), the original current (15) is well defined and the complete factors in (20)–(22) stay in it. In particular, none of these eigenvalues is exactly zero there, since (24) has no zero in the open disk. A root evaluation or a small factor near a root does not justify discarding its scalar pole continuation, any normal jet, or the adjacent-hook current. The whole original scalar extraction in (16) remains.

## Whole-gauge first-degree calibration on a nonreal scalar fiber

For \(B=C=1,D=0\), only \(J_1\) occurs in (17):

\[
\mathcal P_1=(1+x)J_1^2.
\]

Let \(\mathfrak a=(1-x)(|p_1|^2-1)\), so \(\zeta_1=-\mathfrak a\). Since \(\mathfrak P_\zeta J^2=\zeta^2+\zeta\), the complete original conditional period is

\[
\boxed{
\mathcal C_{N;1,1,0}(U;x)
=\mathscr S_N(x,U)(1+x)\mathfrak a(\mathfrak a-1).}
\tag{27}
\]

This is already an all-mode identity: every higher mode contributes its full scalar factor in (3). It can also be gauge-integrated exactly. Put

\[
D_N(x)=\prod_{j=2}^{N}(1-x^j).
\]

The complete scalar integral is \(\int\mathscr S_N\,dU=D_N^{-1}\). Its normalized first two trace moments are

\[
M_1=\frac{\int\mathscr S_N|p_1|^2dU}{\int\mathscr S_NdU}
=\frac{1-x^N}{1-x},
\]
\[
M_2=\frac{\int\mathscr S_N|p_1|^4dU}{\int\mathscr S_NdU}
=\frac{(1-x^N)\{2-(1+x)x^{N-1}\}}{(1-x)^2}.
\tag{28}
\]

For clarity, (28) follows from the saved scalar Hall–Littlewood rank operator in degrees one and two. Its length-one multiplier is \(c_1=1-x^N\), and its length-two multiplier is \(c_2=(1-x^{N-1})(1-x^N)\). In degree two,

\[
P_{(2)}=\tfrac12(1-x)p_1^2+\tfrac12(1+x)p_2,
\qquad P_{(1,1)}=\tfrac12(p_1^2-p_2),
\]

so \([p_1^2]C_Np_1^2=\{(1-x)c_1+(1+x)c_2\}/2\). The scalar source normalization then gives (28). It also works for \(N=1\), when \(c_2=0\). No new large-rank approximation enters this calculation.

Substitution into (27) gives a complete original signed period for every \(N\ge1\) and \(|x|<1\):

\[
\boxed{
[u v p^0]I_N(x,u,v,p)=\frac{Q_N(x)}{D_N(x)},}
\tag{29}
\]
\[
\boxed{
Q_N(x)=(1+x)
\left[1-x+x^2-x^{N-1}-2x^{N+1}
+(1+x)x^{2N-1}\right].}
\tag{30}
\]

The numerator vanishes identically at \(N=1\), as required for SU(1). For \(N\ge2\), it has constant term one and is generically nonzero. The exact algebra in (30), including all finite-rank terms, was checked with \(x\) and \(x^{N-1}\) treated as independent formal variables.

For any fixed compact subset of \(|x|<1\), (29) has the uniform full amplitude

\[
[u v p^0]I_N(x)
=\frac{1+x^3}{\prod_{j=2}^{\infty}(1-x^j)}
\{1+O(R^{N-1})\},\qquad |x|\le R<1.
\tag{31}
\]

The limiting factor is nonzero inside the disk. This includes every strict nonreal scalar fiber, with all gauge configurations and physical modes integrated.

There is also a direct uniform statement on the actual native scalar radius for this **fixed transverse degree**. At \(x_N=\pm i e^{-\delta_N}\), \(\delta_N=1/\log(N+e)\), equations (29)–(30) and the complete product tail give

\[
\boxed{
[u v p^0]I_N(x_N)
=\frac{1+x_N^3}{\prod_{j=2}^{\infty}(1-x_N^j)}
\left\{1+O\left(\delta_N^{-1}e^{-(N-1)\delta_N}\right)\right\}.}
\tag{32}
\]

Here \(|1+x_N^3|\ge1\), so the stated relative error is legitimate. The scalar product has \(\log\)-modulus \(\pi^2/(96\delta_N)+O(\log(1/\delta_N))\), as recorded in [quantitative-original-amplitude.md](quantitative-original-amplitude.md). Thus (32) is nonzero eventually and has ordinary quadratic rate zero through all ranks. The fourth scalar coefficient is not extracted by this pointwise evaluation.

Equations (29)–(32) use the unweighted original gauge integral. For a general \(\chi_N\), the complete exact identity is (27) integrated against that same weight; Hall–Littlewood diagonal moments cannot be inserted after an arbitrary gauge mask.

## Actual macroscopic current left by the transform

At \(L=\lfloor bN^2\rfloor\), the complete diagonal inner period is exactly

\[
\boxed{
C_{N;L,L,0}^{\chi}(x)
=\int_{SU(N)}\chi_N(U)\mathscr S_N(x,U)
\mathfrak P_{\boldsymbol\zeta(U,x)}
\left[\sum_{k=1}^{L}\lambda_k(x)Y_k(\mathbf J,x)^2\right]dU.}
\tag{33}
\]

The formula retains the entire signed hook pairing, the complex-Poisson contractions, all scalar modes, and the full original gauge current. No positive trace norm or componentwise absolute sum is substituted. Its signed large-\(N\) rate on a nonreal scalar arc is not evaluated here. The fixed-degree amplitude (32), the old two-scalar boundary identity, and the algebraic zeros (24)–(26) do not establish that rate.

For neighboring transverse charges in an original window, one must use (10) and (15), rather than extrapolate the diagonal hook spectrum. Even an eventual evaluation of (33) at one scalar point would still leave the complete fourth extraction (16) and its scalar-phase complement. The useful completed contribution of this record is the exact finite signed physical-period transform, its evaluated factor-level cancellation, and the full first-degree calibration. The macroscopic Poisson–hook–Haar pairing remains the next target.
