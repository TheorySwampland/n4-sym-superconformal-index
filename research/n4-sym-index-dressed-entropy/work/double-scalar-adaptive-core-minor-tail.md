# Adaptive core minor tail

Date: 2026-10-20. A Fourier-dependent displaced core path can retain quadratic Fourier decay even when its height is \(O(M/(M+|\ell|))\). The direct roof-and-curtain argument does not prove this: the shrinking roof has only a fixed quadratic-rank damping factor at large \(|\ell|\). Finite triangular pole clearing repairs the argument. Every selected-row and selected-column minor of the cleared matrix has two smaller-rank Vandermonde factors, and its extra Schur factors have coefficient norm at most exponential in the number of removed rows times rank. At least \(m-d\) analytic core directions therefore retain a fixed-width endpoint tail, while the \(d=O(f)\) uncleared boundary rows supply only a polynomial Fourier cost. A product-gap choice of contour height avoids an \(f^2\log f\) loss. Endpoint-curtain pole contacts and the complete exceptional-current norm remain separate inputs. The deduction has not undergone a separate review.

Use the notation and exact triangular identity of [cleared contour core](double-scalar-cleared-contour-core.md), the original moment construction of [compact light core](squashed-geronimus.md), and the endpoint integral of [quadratic endpoint Fourier tail](double-scalar-quadratic-endpoint-tail.md). The corresponding exact current and finite height selection are recorded in [adaptive damping capture current](double-scalar-adaptive-damping-current.md). No earlier result is rechecked here.

## Adaptive path and the missing decay

Let \(I=[-R_-,R_+]\), \(x=\zeta u\), \(\zeta=e^{-i\theta}\), and \(m\asymp M\). The real Fourier phase is \(e^{-\pi i\ell\sum u_i}\). Set
\[
t=\frac{|\ell|}{M},\qquad
\eta(\ell)=\frac1{1+t}.
\tag{1}
\]
For \(\sigma=\operatorname{sgn}\ell\), let \(B_{\sigma,h}\) be the path from the left real endpoint down the \(\sigma\)-damping curtain, along \(I-i\sigma h\), and back along the right curtain. It has the same endpoints as \(A=I\). Choose
\[
a\eta\le h=h(\ell)\le2a\eta
\tag{2}
\]
for a fixed scaled height \(a>0\). Every point of \(A\) or \(B_{\sigma,h}\) lies in the closed damping half-plane.

The product-current identity \(A=B_{\sigma,h}+(A-B_{\sigma,h})\) is exact at each real \(\ell\). Its pole loops enclose only the poles crossed between these actual paths. Thus the captured-node set changes when \(h\) crosses a node level; it is not a fixed list of previously selected broad loops.

A direct all-roof estimate would contain
\[
e^{-\pi hm|\ell|}
\asymp e^{-c mM}
\quad\text{as }|\ell|\longrightarrow\infty.
\tag{3}
\]
This does not decay further in \(|\ell|\). Consequently one cannot insert a shrinking \(h\) into the fixed-height quadratic endpoint-tail theorem and retain its conclusion. The argument below uses fixed-width deformation only for the pole-cleared analytic matrix.

## Boundary-row hypothesis

Let \(W\) have \(f\) light flavors, let \(P_+,P_-\) be the fixed-layer clearing polynomials, and write
\[
H=P_+P_-W,\qquad d=L_0f.
\tag{4}
\]
The fixed clearing length \(L_0\) contains the largest adaptive strip and the enlarged saddle domain. The exact triangular identity is
\[
\mathsf X^{B} \longmapsto
T_-T_+\mathsf X^{B}
=\mathsf Y^A+\mathsf E^{B},
\qquad
\det T_-T_+=1.
\tag{5}
\]
Here \(\mathsf Y^A\) is the cleared moment matrix on the original interval, and \(\mathsf E^B\) is supported in at most \(d\) rows. The equality \(\mathsf Y^B=\mathsf Y^A\) follows from holomorphy of the cleared integrand in the crossed strip and the equality of endpoints. It holds for each selected adaptive height.

Assume \(d\le\kappa M\), with \(\kappa\) sufficiently small that \(m-d\asymp M\). Let \(B_*\) be the deterministic light and analytic-numerator allowance, and let \(X\) be the norm of the original Gaussian source fields. The required quantitative boundary estimate is
\[
\boxed{
\|\mathsf E^B_{j\bullet}(\ell)\|_2
\le
e^{B_*+CM+X}\,G(\eta),
\qquad
G(\eta)\le C^{L}\eta^{-L},
\qquad L\le C_0f.
}
\tag{6}
\]
This is an **unstripped** row norm, valid for all real \(\ell\). The damping phase has modulus at most one, so it contributes no increasing Fourier exponential.

The row estimate follows from the usual Gaussian integral bound if the product of the light pole distances on the actual roof and endpoint curtains has the stated lower bound. A height-selection argument for the roof is given below. Endpoint curtains require their own guard or their already completed residue current; moving the roof height does not remove a pole lying on a vertical curtain.

The constants in \(B_*\), the fixed Gaussian bounds, and the source width are those of the physical compact core. In particular, all original rank-dependent source correlations and the filter are retained.

## Selected analytic minor

Let \(0\le j\le d\), \(r=m-j\), and choose row and column index sets
\[
I_0=\{i_1<\cdots<i_r\},\qquad
J_0=\{j_1<\cdots<j_r\}
\subset\{1,\ldots,m\}.
\tag{7}
\]
Andréief writes the minor \(\det\mathsf Y^A_{I_0,J_0}\) as an \(r\)-variable compact integral with the two alternants selected from the original rank-\(m\) exponent lists.

For the row set, put
\[
\lambda_a=j+a-i_a,\qquad 1\le a\le r.
\tag{8}
\]
Since \(a\le i_a\le a+j\), the sequence is a partition with
\[
0\le\lambda_r\le\cdots\le\lambda_1\le j.
\]
Thus \(\lambda\subset j^r\). With \(z_b=e^{2\pi b x_b}\), the exact alternant identity, up to its fixed orientation sign, is
\[
\det[z_b^{(m+1)/2-i_a}]_{a,b=1}^{r}
=
\Delta_{b,r}(x)\,
s_\lambda(z_1,\ldots,z_r)
\prod_{b=1}^{r}z_b^{-j/2}.
\tag{9}
\]
The column set gives the same identity with a partition \(\mu\subset j^r\), \(w_b=e^{2\pi x_b/b}\), and \(\Delta_{1/b,r}\). Therefore both rank-\(r\) vector Vandermondes remain exactly present.

The coefficient norm of the extra Schur factor does not cost \(r^{rj}\). If the column lengths of \(\lambda\) are \(c_1,\ldots,c_{\lambda_1}\), a semistandard tableau is in particular a choice of a strictly increasing subset of \(\{1,\ldots,r\}\) in each column. Ignoring the additional row restrictions gives
\[
s_\lambda(1^r)
\le\prod_{a=1}^{\lambda_1}\binom r{c_a}
\le2^{rj}.
\tag{10}
\]
Each variable occurs at most once in each column, so every monomial of \(s_\lambda\) has degree at most \(j\) in each individual variable. After the half-monomial in (9), every exponent lies in \([-j/2,j/2]\). On a fixed-height scaled strip,
\[
\left|
s_\lambda(e^{2\pi bx})\prod_b e^{-\pi bjx_b}
\right|
\le
\exp[Crj+Cj\sum_b|\Re u_b|].
\tag{11}
\]
The column factor obeys the same bound.

The two additional Schur factors are entire in the additive coordinates. Their linear real-coordinate growth is absorbed against the physical Gaussian exactly as the ordinary vector growth is. Their constant factor is \(e^{O(rj)}\), with no \(\log m\). The fixed-strip endpoint proof consequently applies to every selected minor, uniformly in the index sets.

Let
\[
K_r=\left\lceil\frac{r^2}{2}\right\rceil.
\]
Using the fixed cleared strip, the physical Gaussian, and both same-endpoint zero sets yields
\[
\boxed{
\left|\det\mathsf Y^A_{I_0,J_0}(\zeta^{-1}\ell)\right|
\le
\exp[rB_*+rX+CM^2]
\left(\frac{CM}{|\ell|}\right)^{K_r},
\qquad |\ell|\ge CM.
}
\tag{12}
\]
The bound is written before dividing by the pure reference. That division costs at most another \(e^{CM^2}\) and is included in the final estimate. The constants in (12) are independent of \(m,j,R_\pm\), temperature, and scalar regulators under the fixed scaled-strip and physical amplitude hypotheses.

To see the endpoint degree directly, assign the \(r\) analytic coordinates to a fixed-height roof and its two curtains. A curtain pair from the same endpoint supplies \(|t_a-t_b|^2\), because both rank-\(r\) Vandermondes in (9) remain. The exact endpoint integral is
\[
\int_{[0,\infty)^k}e^{-\pi|\ell|\sum t_a}\Delta(t)^2\,d^kt
=k!\prod_{a=0}^{k-1}(a!)^2(\pi|\ell|)^{-k^2}.
\tag{13}
\]
The fixed-height roof supplies all missing powers, exactly as in the original quadratic-tail argument. The selected Schur factors are estimated by (11) after their zeros have been separated; no endpoint zero is used twice.

## Adaptive determinant tail

Expand \(\det(\mathsf Y^A+\mathsf E^B)\) in the at most \(d\) supported boundary rows. A term using \(j\) of these rows has a \(j\times j\) minor of \(\mathsf E^B\) and an \((m-j)\times(m-j)\) minor of \(\mathsf Y^A\). Hadamard and (6) bound the first minor by
\[
\exp[jB_*+CMj+jX]\,G(\eta)^j.
\tag{14}
\]
There are at most
\[
\sum_{j=0}^{d}\binom dj\binom mj
\le(1+m)^d
\tag{15}
\]
row/column choices. This produces only \(O(d\log(m+1))\), rather than a quadratic rank logarithm.

For \(|\ell|\ge CM\), the ratio \(CM/|\ell|\) can be made at most one by fixing its threshold. Since \(K_{m-j}\ge K_{m-d}\), (12)–(15) give
\[
\boxed{
\begin{aligned}
\frac{|U_{m,M,B_{\sigma,h(\ell)}}^{\zeta^{-1}\ell}|}
{|Z_{U,M,b}^{\infty}|}
\le{}&
\exp[mB_*+mX+CM^2+Cd\log(m+1)]\\
&\times
(1+|\ell|/M)^{P}
\left(\frac{CM}{|\ell|}\right)^{K_{m-d}},
\qquad
P=Ld=O(f^2).
\end{aligned}
}
\tag{16}
\]
The factor \(C^{Ld}\) from (6) is absorbed in \(CM^2\), since \(f,d\le C\kappa M\). It may instead be retained as an explicit \(O(f^2)\) allowance. This is the adaptive replacement for the invalid inference from (3).

The field coefficient \(mX\) belongs only to the high-Fourier estimate. The original Gaussian source expectation absorbs it, together with any \(O(D)\) exceptional field values, in \(CM^2\). At low Fourier parameter, \(|\ell|\le\Lambda M\), the height satisfies \(h\ge a/(1+\Lambda)\). The exact same cleared matrix and \(d\) boundary rows therefore give the signed low-Fourier bound of cleared-contour-core (13), with its sharper \(O(f)X\) coefficient. The additional factor \(G(\eta)^d\le e^{C_\Lambda f^2}\) is absorbed in \(C_\Lambda Mf\) for the sparse flavor fraction.

If an additional exceptional-current estimate costs
\[
e^{A_{\rm raw}+C\Gamma M}(1+|\ell|/M)^{P_{\rm raw}},
\tag{17}
\]
the high-Fourier integral is convergent and quadratically small whenever
\[
P+P_{\rm raw}\le\vartheta K_{m-d}-2,\qquad \vartheta<1.
\tag{18}
\]
Indeed, substitute \(t=|\ell|/M\) in (16). A fixed sufficiently large threshold \(\Lambda\) makes the tail at most
\[
\exp[mB_*+A_{\rm raw}+C\Gamma M
+Cd\log(m+1)-cM^2].
\tag{19}
\]
The deterministic allowance \(mB_*\) remains explicit. No \(P\log M\) or \(P_{\rm raw}\log M\) is introduced. For \(f=O(D)\), \(P_{\rm raw}=O(D^2)\), and sufficiently small fixed \(D/M\), condition (18) holds.

## Product-gap height

A minimum-distance pigeonhole choice among \(O(f)\) normal levels gives a gap \(O(\eta/f)\). Charging that gap separately in every light factor and every boundary row would create an unnecessary \(f^2\log f\) term.

Instead let \(y_1,\ldots,y_L\) be the relevant normal levels, repeated with multiplicity, in a fixed bounded scaled window. They may be complex and may coincide. Consider the monic polynomial
\[
p(h)=\prod_{\alpha=1}^{L}(h-y_\alpha).
\tag{20}
\]
For \(L\ge1\), use the \(L+1\) heights
\[
h_j=a\eta\left(1+\frac jL\right),
\qquad 0\le j\le L.
\tag{21}
\]
The \(L\)-th finite difference of a monic degree-\(L\) polynomial is exact:
\[
L!\left(\frac{a\eta}{L}\right)^L
=
\left|\sum_{j=0}^{L}(-1)^{L-j}\binom Lj p(h_j)\right|
\le2^L\max_j|p(h_j)|.
\tag{22}
\]
Since \(L!\ge(L/e)^L\), one selected height satisfies
\[
\boxed{
\prod_{\alpha=1}^{L}|h_j-y_\alpha|
\ge\left(\frac{a\eta}{2e}\right)^L.
}
\tag{23}
\]
No factor \(L^{-L}\) remains. For \(L=0\), choose any height in (2).

All levels in the fixed window and all heights are bounded by a fixed constant. Replacing each distance by \(\min(1,|h-y_\alpha|)\) therefore changes the right side only by another fixed constant to the power \(L\). The factors from outside the relevant window have a fixed lower bound and are absorbed in the same manner.

Finite gamma clearing reduces the roof pole bound to such a product of at most \(C_0f\) normal distances, times its already recorded analytic numerator and Gaussian allowances. Thus (23) supplies \(G(\eta)\le C^L\eta^{-L}\) in (6) for the roof, uniformly through confluence. No assumption that every separate gap is a fixed fraction of \(\eta\) is needed.

The selected height may change between finite chambers as the external parameters or \(\ell\) change. The complete identity \(A=B+(A-B)\) remains exact at every selection. A discontinuously chosen individual fiber is not, by itself, an asserted joint holomorphic contour. Any use in an external homotopy must retain the accompanying pole-loop and connector currents, or pair the full completed identity before that homotopy.

This product-gap argument does not control the vertical curtains: their whole interval of heights is present. If an external pole lies on one, the endpoint completion is still required. Nor does it bound the dense full exceptional kernel after auxiliary merger residues.

## Physical use and scope

The adaptive construction keeps the original real Fourier parameter. The same-endpoint path is always on its damping side, and the corrected node set is defined by the actual difference \(A-B_{\sigma,h(\ell)}\). It therefore avoids assigning a permanent opposite-side pole loop whose phase would grow exponentially in \(|\ell|\).

All current identities use the original physical source, its rank, its balancing data, and its analytic filter. The low-Fourier proof decouples the original quadratic source before row selection and retains every exceptional field value. The high-Fourier proof uses the physical Gaussian bound and the original filter's complex plateau on a fixed encompassing tube. Shrinking the adaptive path does not consume additional source width.

What is proved is the selected-minor quadratic tail, its assembly into (16), and a product-gap choice that avoids a quadratic flavor logarithm on the roof. Together these supply a signed-core input for a verified FI-adaptive completed current. They do not identify the full mean current with a proposed auxiliary transport, discard inverse-node residues, or provide the remaining endpoint-curtain and dense exceptional-kernel norm.
