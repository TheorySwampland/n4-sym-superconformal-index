# Affine corner jet

Date: 2026-10-20. A clipped two-variable corner has an exact singular germ, including its dependence on the original coupled source. Every scalar divided difference splits into a uniformly bounded holomorphic packet and the divided difference of this explicit endpoint germ. For a pole of arbitrary order, all negative regulator powers are finite normalized corner-jet functionals with explicit coefficients. After those power terms have been canceled by the actual completed current, the remainder has only one logarithmic regulator factor. An equivalent real-radius integration-by-parts formula preserves the Fourier damping convention and gives normalized polynomial Fourier growth, without a positive exponential in the Fourier parameter.

These are exact local statements. They identify the endpoint identity that a physical color sum or incidence current must satisfy; retaining a boundary face does not by itself prove that identity. The original source, filter, and signed-core Banach norm can remain inside the coupled holomorphic amplitude. The deduction awaits independent review.

The physical simple endpoint completion is [damped endpoint completion](double-scalar-damped-endpoint-completion.md), and its first color pairing is [axis endpoint contraction](double-scalar-axis-endpoint-contraction.md). The fixed physical source and its raw boundary-row interface are [boundary row source](double-scalar-boundary-row-source.md) and [clipped source transfer](double-scalar-clipped-source-transfer.md). The one-variable counterpart is [endpoint divided difference](double-scalar-endpoint-divided-difference.md). The relative-chain condition for replacing a completed current by an absolute packet is stated separately in [relative packet criterion](double-scalar-relative-packet-criterion.md).

## Exact corner germ

Fix a corner scale \(\eta>0\). Let \(H(P,Q)\) be holomorphic on a neighborhood of the closed bidisk
\[
|P|,|Q|\le4\eta,
\qquad
\|H\|_\infty\le H_0.
\tag{1}
\]
The same argument applies to a Banach-valued \(H\). Start at \(\operatorname{Re}z>0\) with
\[
I_H(z)=\int_0^\eta\int_0^\eta
\frac{H(P,Q)}{P+Q+z}\,dP\,dQ.
\tag{2}
\]
Its continuation uses one fixed branch of \(\operatorname{Log}z\), and the same boundary prescription in every term.

Define
\[
g_H(r)=\int_0^1H(r\theta,r(1-\theta))\,d\theta,
\qquad
B_H(z)=z\,g_H(-z).
\tag{3}
\]
Both are holomorphic on their fixed physical disks, with
\[
\|g_H\|_{|r|\le4\eta}\le H_0.
\tag{4}
\]
There is a holomorphic function \(A_H\) on \(|z|<\eta\), bounded on \(|z|\le\eta/2\), such that
\[
\boxed{
I_H(z)=A_H(z)+B_H(z)\operatorname{Log}(z/\eta),
\qquad
\|A_H\|_{|z|\le\eta/2}\le C\eta H_0.
}
\tag{5}
\]

Here is a direct construction. Split the square into \(P+Q<\eta\) and its complement. In the triangle, use \(r=P+Q\), \(P=r\theta\), \(Q=r(1-\theta)\), with Jacobian \(r\). If \(f(r)=r g_H(r)\), the triangular part is
\[
\int_0^\eta\frac{f(r)}{r+z}\,dr.
\]
Since \(f(-z)=-B_H(z)\), it equals
\[
\int_0^\eta
\frac{f(r)-f(-z)}{r+z}\,dr
-B_H(z)\operatorname{Log}(1+z/\eta)
+B_H(z)\operatorname{Log}(z/\eta).
\tag{6}
\]
The difference quotient in (6) is holomorphic through \(r+z=0\); its apparent pole is removable. Its integral and the second term are holomorphic for \(|z|<\eta\). The complementary region has \(P+Q\ge\eta\), so its integral is also holomorphic there. These three terms define \(A_H\). On \(|z|\le\eta/2\), the source Cauchy estimate bounds the difference quotient by \(CH_0\), while the complementary integral is at most \(2\eta H_0\). This proves (5).

For a rectangular chart with side lengths comparable to \(\eta\), the same triangular argument gives the same assertion with a changed constant. Thus the result is local at the actual corner, rather than an assumption that all anchor intervals have identical lengths.

The entire singular germ is \(B_H(z)\operatorname{Log}(z/\eta)\). The source is evaluated at the original pair of corner coordinates in (3); it has not been replaced by a constant corner value. In particular,
\[
B_H(z)=H(0,0)z+O(z^2).
\tag{7}
\]

## Complete scalar divided difference

For \(m\) nodes \(z_1,\ldots,z_m\), let \([z_1,\ldots,z_m]\) be the ordinary divided difference of order \(m-1\), including its continuous Hermite extension at repeated nodes. For distinct nodes it is
\[
[z_1,\ldots,z_m]F
=\sum_{a=1}^m
\frac{F(z_a)}{\prod_{b\ne a}(z_a-z_b)}.
\tag{8}
\]
The elementary rational identity gives
\[
\int_{[0,\eta]^2}
\frac{H(P,Q)}{\prod_{a=1}^m(P+Q+z_a)}\,dP\,dQ
=(-1)^{m-1}[z_1,\ldots,z_m]I_H.
\tag{9}
\]
Consequently its exact decomposition is
\[
\boxed{
(-1)^{m-1}[z_1,\ldots,z_m]A_H
+
(-1)^{m-1}[z_1,\ldots,z_m]
\{B_H(z)\operatorname{Log}(z/\eta)\}.
}
\tag{10}
\]
For every \(|z_a|\le\eta/4\), the holomorphic term has the fixed-boundary representation
\[
[z_1,\ldots,z_m]A_H
=\frac{1}{2\pi i}
\int_{|w|=\eta/2}
\frac{A_H(w)}{\prod_{a=1}^m(w-z_a)}\,dw,
\tag{11}
\]
and hence
\[
\boxed{
\|[z_1,\ldots,z_m]A_H\|
\le C\,4^m\eta^{2-m}H_0.
}
\tag{12}
\]
There is no inverse color separation in this bound. Every confluence is taken in the complete divided difference, with its usual factorial normalization.

Equation (10) is also valid for a jointly holomorphic family \(H_z(P,Q)\), interpreted as a divided difference of the whole function \(I_{H_z}(z)\). In this case (9) need not be a single common-amplitude product kernel, but the decomposition and fixed-boundary bound still hold if the family has a common bound on the displayed physical domain and the parameter disk. Its endpoint germ is
\[
z\int_0^1
H_z(-z\theta,-z(1-\theta))\,d\theta
\operatorname{Log}(z/\eta).
\tag{13}
\]
This includes the differing captured source evaluations in a color pairing, provided they belong to that actual analytic family.

The logarithmic term in (10) has not been estimated by (12). It is precisely the part that prevents a general clipped packet from being represented by a uniformly bounded holomorphic boundary. A completed color or sector identity removes it only when its full endpoint germs cancel.

## Complete power coefficient

For a repeated node define
\[
T_{m,z}[H]
=\int_{[0,\eta]^2}
\frac{H(P,Q)}{(P+Q+z)^m}\,dP\,dQ
=\frac{(-1)^{m-1}}{(m-1)!}
\partial_z^{m-1}I_H(z).
\tag{14}
\]
Expand the original source in normalized coefficients,
\[
H(P,Q)=\sum_{a,b\ge0}h_{ab}P^aQ^b,
\qquad
h_{ab}=\frac{\partial_P^a\partial_Q^bH(0,0)}{a!b!},
\tag{15}
\]
and write \(g_H(r)=\sum_{k\ge0}g_k r^k\). The beta integral gives the exact corner moments
\[
\boxed{
g_k=\sum_{a+b=k}
\frac{a!b!}{(k+1)!}\,h_{ab}.
}
\tag{16}
\]
Their coefficient weights have sum at most one. Indeed
\[
\sum_{a+b=k}\theta^a(1-\theta)^b
\le(\theta+1-\theta)^k=1,
\]
and integration over \(\theta\) gives that claim. In particular,
\[
\|g_k\|\le H_0(4\eta)^{-k}.
\tag{17}
\]

For \(m\ge3\), the complete negative-power part of (14) is
\[
\boxed{
\mathcal P_{m,z}[H]
=\sum_{k=0}^{m-3}
\frac{(k+1)!(m-k-3)!}{(m-1)!}\,
g_k\,z^{k+2-m}.
}
\tag{18}
\]
For \(m=1,2\), put \(\mathcal P_{m,z}=0\). Thus the first cases are
\[
\mathcal P_{3,z}[H]=\frac{H(0,0)}{2z},
\qquad
\mathcal P_{4,z}[H]
=\frac{H(0,0)}{6z^2}
+\frac{\partial_PH(0,0)+\partial_QH(0,0)}{6z}.
\tag{19}
\]
All coefficients in (18) are at most one; there is no unnormalized derivative factorial.

The exact logarithmic coefficient is the holomorphic function
\[
\mathcal L_{m,H}(z)
=\frac{(-1)^{m-1}}{(m-1)!}
\partial_z^{m-1}B_H(z).
\tag{20}
\]
There is a holomorphic \(R_{m,H}\) such that
\[
\boxed{
T_{m,z}[H]
=\mathcal P_{m,z}[H]
+\mathcal L_{m,H}(z)\operatorname{Log}(z/\eta)
+R_{m,H}(z).
}
\tag{21}
\]
On \(|z|\le\eta/4\),
\[
\|\mathcal L_{m,H}\|+\|R_{m,H}\|
\le C^m\eta^{2-m}H_0.
\tag{22}
\]
To verify (18), differentiate \(z g_H(-z)\operatorname{Log}z\) in (5). Equivalently, the monomial \(g_k r^{k+1}\) has leading negative-power coefficient
\[
g_k z^{k+2-m}
\int_0^\infty\frac{t^{k+1}}{(1+t)^m}\,dt
=g_k z^{k+2-m}
\frac{(k+1)!(m-k-3)!}{(m-1)!}.
\]
Only \(k\le m-3\) yields such a power. The normalized Leibniz formula gives (20); the remaining singularity at zero is removable after (18) and (20) are subtracted. Cauchy estimates for \(A_H\) and \(B_H\), first on a larger fixed disk and then on \(|z|=\eta/4\), give (22). The at most \(m\) Leibniz terms are absorbed by \(C^m\).

For \(m\ge2\), the leading logarithm is
\[
\mathcal L_{m,H}(0)=-g_{m-2}.
\tag{23}
\]
Thus a squared corner pole has a logarithm with coefficient \(-H(0,0)\), while a cubed pole already has the power \(H(0,0)/(2z)\). These are exact functionals of the actual source, not degree counts of the full cluster.

## Damping-preserving remainder

The fixed complex parameter boundary in (11) is useful for the source and the scalar germ. It must not be used to estimate a complexified Fourier phase by a broad-disk supremum. Such an estimate can introduce a positive exponential in the real Fourier parameter. An equivalent real-radius identity avoids that problem.

Retain an affine physical phase
\[
e^{i\lambda\Theta_*}
e^{i\lambda(aP+bQ)},
\qquad
a,b\in\mathbb R,
\qquad
|e^{i\lambda\Theta_*}|\le1,
\tag{24}
\]
on the actual real or damping-side chart. Let \(A_{\rm tr}=|a|+|b|\). The coefficients are those of the original roots in the trace. They are not assigned to auxiliaries. Set
\[
f_\lambda(r)
=r\int_0^1
e^{i\lambda r(a\theta+b(1-\theta))}
H(r\theta,r(1-\theta))\,d\theta.
\tag{25}
\]
The original constant phase is retained outside this expression. On real \(0\le r\le\eta\), the exponential in (25) has modulus one.

For \(m\ge2\), repeated integration by parts gives the exact identity
\[
\begin{aligned}
\int_0^\eta\frac{f_\lambda(r)}{(r+z)^m}\,dr
={}&
\sum_{j=0}^{m-2}
c_{m,j}
\left[
\frac{f_\lambda^{(j)}(0)/j!}{z^{m-1-j}}
-
\frac{f_\lambda^{(j)}(\eta)/j!}{(\eta+z)^{m-1-j}}
\right]
\\
&+
\int_0^\eta
\frac{f_\lambda^{(m-1)}(r)/(m-1)!}{r+z}\,dr,
\\
c_{m,j}
={}&
\frac{j!(m-2-j)!}{(m-1)!}
=\frac{1}{(m-1)\binom{m-2}{j}}.
\end{aligned}
\tag{26}
\]
Since \(f_\lambda(0)=0\), the lower-endpoint sum is precisely (18), with the source replaced by its full phase times \(H\). It is a finite source/Fourier jet at the actual corner. Every upper endpoint and the residual integral remains present in (26).

Let \(M>0\) be the retained-core rank scale and put \(X=1+|\lambda|/M\). Cauchy applies only to the regular source in (25), while the Fourier exponential is differentiated with its exact \(1/j!\). For \(0\le r\le\eta\),
\[
\boxed{
\left\|\frac{f_\lambda^{(k)}(r)}{k!}\right\|
\le
4\eta H_0(3\eta)^{-k}
e^{3A_{\rm tr}\eta M}X^k.
}
\tag{27}
\]
For example, the relevant finite exponential sum is bounded by
\[
\sum_{j=0}^k
\frac{(3A_{\rm tr}\eta|\lambda|)^j}{j!}
\le
e^{3A_{\rm tr}\eta M}
\left(1+\frac{|\lambda|}{M}\right)^k.
\tag{28}
\]
There is no \(M^k\) hidden in \(X^k\).

Take \(|z|\le\eta/4\), with the inherited nonzero imaginary detuning. The simple residual denominator satisfies
\[
\int_0^\eta\frac{dr}{|r+z|}
\le
C\left[1+\log\left(1+\frac{\eta}{|\operatorname{Im}z|}\right)\right].
\tag{29}
\]
The part of the square with \(P+Q\ge\eta\) is bounded directly, since its denominator is at least \(3\eta/4\). Combining these bounds with (26) gives
\[
\boxed{
\begin{aligned}
\bigl\|T_{m,z}[e^{i\lambda(aP+bQ)}H]
-\mathcal P_{m,z}[e^{i\lambda(aP+bQ)}H]\bigr\|
\le{}&
C^m\eta^{2-m}H_0\,
e^{3A_{\rm tr}\eta M}
\left(1+\frac{|\lambda|}{M}\right)^{m-1}
\\
&\times
\left[1+\log\left(1+\frac{\eta}{|\operatorname{Im}z|}\right)\right].
\end{aligned}
}
\tag{30}
\]
For \(\operatorname{Re}z\ge0\), one may replace \(|\operatorname{Im}z|\) in this estimate by \(|z|\). The one-sided boundary value is taken only after the complete current has been assembled.

The phase in (24) remains damping. Estimate (30) has polynomial Fourier order \(m-1\), with a coefficient \(e^{O(A_{\rm tr}\eta M)}\) independent of \(\lambda\). For \(A_{\rm tr}=O(D)\), \(M\asymp N\), and \(\eta\asymp\beta\), this fits the existing \(O(ND)\) allowance and the normalized adaptive-core Fourier tail. It does not introduce \(e^{c|\lambda|}\).

## Trace-tangent squared corner

The first physical color confluence has a stronger bound when its raw phase is \(e^{i\lambda(P-Q)}\). Put
\[
\mathscr D=\frac{\partial_P+\partial_Q}{2},
\qquad
K_z=(P+Q+z)^{-1}.
\tag{30a}
\]
Then \(\mathscr D e^{i\lambda(P-Q)}=0\) and \(\mathscr D K_z=-(P+Q+z)^{-2}\). One exact integration by parts gives
\[
\boxed{
T_{2,z}[e^{i\lambda(P-Q)}H]
=
\int_{[0,\eta]^2}e^{i\lambda(P-Q)}
(\mathscr D H)K_z\,dP\,dQ
-
\int_{\partial[0,\eta]^2}
e^{i\lambda(P-Q)}H K_z
(\mathscr D\!\cdot n)\,ds.
}
\tag{30b}
\]
Here \(n\) is the outward unit normal, and \(\mathscr D\!\cdot n\) denotes the constant vector \((1/2,1/2)\) dotted with it. All four edges are retained, with their displayed signs. The two lower edges have denominators \(P+z\) or \(Q+z\); the two upper edges have denominators bounded below by \(3\eta/4\).

The source Cauchy bound gives \(\|\mathscr D H\|\le H_0/(3\eta)\) on the real square. The simple corner and the two lower edge integrals have at most the logarithm in (29). Thus
\[
\boxed{
\|T_{2,z}[e^{i\lambda(P-Q)}H]\|
\le
C H_0
\left[1+\log\left(1+\frac{\eta}{|\operatorname{Im}z|}\right)\right],
}
\tag{30c}
\]
uniformly for real \(\lambda\) and \(|z|\le\eta/4\). At \(z=i\varepsilon\), the interior simple-corner integral is uniformly bounded even before the logarithmic edge estimate. The only derivative in (30b) acts on the regular source, so its established Gaussian-field allowance is unchanged. No polynomial Fourier factor is needed in (30c).

For a complete first divided difference with the same phase and a jointly holomorphic source family, the parameter derivative consists of a simple-corner source derivative and a squared-corner term times the actual contact derivative. Formula (30b), together with those complete source and endpoint terms, therefore gives the same logarithmic conclusion with their actual derivative coefficients. It does not remove a parameter derivative of an additional Fourier phase; the original real-trace convention must first supply the stated phase.

## Moving physical endpoint

Let the original local rectangle be
\[
x\in[a(\theta),A(\theta)],
\qquad
y\in[b(\theta),B(\theta)],
\]
with denominator \(x+y+z(\theta)\). Move to the actual corner coordinates \(P=x-a(\theta)\), \(Q=y-b(\theta)\), and retain the translated original source \(\widetilde H_\theta(P,Q)\). The contact parameter is
\[
\delta(\theta)=z(\theta)+a(\theta)+b(\theta).
\tag{31}
\]
As long as the upper sides remain a fixed distance from this corner, their contribution is holomorphic in the local parameters. The exact lower-corner germ is
\[
\boxed{
\delta(\theta)
\int_0^1
\widetilde H_\theta(-\delta(\theta)u,-\delta(\theta)(1-u))\,du
\operatorname{Log}(\delta(\theta)/\eta).
}
\tag{32}
\]
At a simple contact, a total parameter derivative has leading logarithmic coefficient
\[
\delta'(\theta)\,\widetilde H_\theta(0,0).
\tag{33}
\]
Derivatives of the source or of a regular prefactor multiply \(\delta\operatorname{Log}\delta\) and do not cancel this leading logarithm by themselves. Actual endpoint motion changes \(\delta'\) by \(a'+b'\). It cancels the coefficient when the full motion is tangent to the contact, \(\delta'=0\), or when the actual completed coefficient vanishes at the corner. Endpoint retention alone implies neither condition.

For the accepted pure-axis endpoint fiber, the effective return has
\[
\delta(\theta)
=k\,c(\theta)-2A(\theta)+ik\,\epsilon(\theta),
\tag{34}
\]
up to the sign convention absorbed into its inherited coefficient. If its actual local contribution is \(C(\theta)I_{H_\theta}(\delta(\theta))\), the first color-confluent logarithmic coefficient is
\[
C(\theta)\,\delta'(\theta)\,H_\theta(0,0).
\tag{35}
\]
Equation (35) is a test on the full coefficient, including its zeros and any other terms of the completed physical current. It is compatible with an allowed logarithmic endpoint loss. It is not a proof that one isolated axis fiber supplies an additional cancelling side current.

## Actual packet interface

Suppose a completed physical packet has been expressed, with its inherited signs and normalization, as a finite sum of corner currents of the form (14) or (9), plus terms already regular on the fixed source tube. Keep its full exceptional kernel, all incidence terms, and all original source slots while making this identification.

The preceding formulas provide two distinct tests.

* To obtain a genuinely holomorphic fixed-width packet boundary, the complete sum of the logarithmic germs in (10), including all endpoint motions and source evaluations, must cancel. Equation (11) then supplies the explicit boundary and its norm.
* To obtain the weaker growing-deficit bound allowing logarithms, only the complete negative-power endpoint functional (18) needs to cancel or satisfy an independent bound of the size in (30). The remaining logarithm is retained, rather than discarded.

With a common analytic detuning and analytic coefficients, cancellation of all negative Laurent coefficients is the precise finite test for removal of power divergences. The relevant source moments are exactly (16), through degree \(m-3\); a quadratic pole therefore requires no power subtraction, whereas a cubed pole already tests the corner value. If the source family also varies with the detuning, take the Laurent principal part of (18) after that dependence has been inserted. This still involves only finitely many normalized physical source jets.

For a scalar divided difference taken in another parameter, the actual map from that parameter to the contact \(\delta\) remains part of the operator. Formula (12) is a bound in contact coordinates; it does not erase a large derivative of that map or license replacing several different captured source families by one.

There is a useful coupled-source product consequence. For \(r\) disjoint corner pairs with orders \(m_1,\ldots,m_r\), the operators
\[
\mathsf R_j=\mathsf T_j-\mathsf P_j
\]
act on separate physical variables and may be applied as Banach-valued operators to an arbitrary jointly holomorphic source. No factorization of that source is needed. Their product is the exact finite sum
\[
\prod_{j=1}^r(\mathsf T_j-\mathsf P_j)
=\sum_{S\subset\{1,\ldots,r\}}
(-1)^{|S|}
\prod_{j\in S}\mathsf P_j
\prod_{j\notin S}\mathsf T_j.
\tag{36}
\]
Thus, if the actual completed packet contains these endpoint subtractions with these coefficients, its norm has at most \(r\) logarithms, a coefficient \(C^{\sum_jm_j}\), and Fourier degree \(\sum_j(m_j-1)\). The original trace coefficients contribute their actual sum to the exponent in (30).

For \(r=O(D)\), \(\sum_jm_j=O(D^2)\), \(\eta\asymp\beta\), and polynomial scalar regulators, this gives logarithmic costs
\[
O\!\left(D^2[1+|\log\beta|]\right)
+O(D\log\log N),
\tag{37}
\]
apart from the existing source, Fourier, history-count, and deterministic physical allowances. There is no \(D^2\log N\) term. Formula (36) is a sufficient explicit identity, not a claim that all interacting physical corners are disjoint or have already been reduced to that form.

The concrete gain is therefore an exact endpoint certificate: a candidate full-kernel color cancellation can be checked against (13), (18), and (32). A successful germ cancellation produces a fixed-width holomorphic packet; cancellation of only the power moments produces the damping-compatible logarithmic norm (30). Identifying either cancellation in the actual completed affine current remains a physical algebra and incidence problem, rather than a consequence of source holomorphy or relative closedness.
