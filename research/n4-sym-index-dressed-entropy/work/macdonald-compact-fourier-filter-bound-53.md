# Compact Fourier bound for the complete Ward filter

Date: 2026-10-27. Batch 53, starting from `83186bc`. The original finite filter has a small fully assembled gauge-Fourier norm: at quadratic degree it is at most \(\exp(O(N\log N))\). Charge-dependent Ward inverses preserve this scale through \(O(N)\) captures. This avoids taking absolute values of the binomial or power-sum expansion before its cancellations have occurred.

Combined with the actual [Ward-history operator identity](macdonald-ward-filter-operator-53.md), the estimate closes the charge-dependent filter reconstruction cost for the full forward chain, full backward chain, and chain-plus-singleton families controlled in batch 52. It does not bound an arbitrary terminal neutral bath or confluent jet packet. In particular, a bound for an unmarked scalar period is not a bound for those packets.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. All arguments are analytic; no numerical calculation or old check is rerun.

## Assemble the gauge Fourier coefficient first

For \(Z=(Z_1,\ldots,Z_N)\), set

\[
x(Z)=\frac{p_1(Z)p_{-1}(Z)}{N^2}.
\]

Keep the original integers \(K,J_0\), with \(0\le J_0\le K\), and the exact complementary tails

\[
C_K(1-x)=\sum_{j=0}^{J_0}\binom Kj(1-x)^j x^{K-j},
\qquad
D_K(1-x)=\sum_{j=J_0+1}^{K}\binom Kj(1-x)^j x^{K-j}.
\tag{1}
\]

Consider

\[
F(Z)=x(Z)^r B_K(1-x(Z)),
\qquad B_K=C_K\text{ or }D_K,
\qquad B=K+r.
\tag{2}
\]

On the compact phase torus, \(Z_i=e^{i\theta_i}\),

\[
x(Z)=\left|\frac1N\sum_i e^{i\theta_i}\right|^2\in[0,1].
\]

Both tails in (1) lie in \([0,1]\), so \(|F|\le1\). Expand the already assembled Laurent polynomial,

\[
F(Z)=\sum_{\mathbf k}f_{\mathbf k}Z^{\mathbf k}.
\]

Its support satisfies

\[
\sum_i k_i=0,\qquad
\sum_i|k_i|\le2B,\qquad |k_i|\le B.
\tag{3}
\]

Indeed, a monomial of \(x^b\) is a product of \(b\) ratios \(Z_i/Z_j\), and (2) has degree at most \(B\) in \(x\). Each Fourier coefficient is the flat compact-phase integral of the full polynomial against a unit-modulus character. Hence

\[
|f_{\mathbf k}|\le1.
\]

There are at most \((2B+1)^{N-1}\) possible frequencies: the first \(N-1\) coordinates determine the last by (3). Therefore

\[
\boxed{
\|F\|_{\mathrm{gauge},1}
:=\sum_{\mathbf k}|f_{\mathbf k}|
\le(2B+1)^{N-1}.
}
\tag{4}
\]

For \(B=O(N^2)\), the logarithm is \(O(N\log N)\). Equation (4) is not a bound on the uncanceled coefficients of \(C_K\) as a polynomial in \(x\). It uses the complete gauge Laurent polynomial after all those terms have been combined.

The same proof applies to the normalized adjoint mark \((x-N^{-2})^r\): its modulus on the compact torus is at most one, and its support still satisfies (3). More generally, a compact bound \(H\) multiplies the right side of (4) by \(H\).

The compact phase integral here extracts a finite Laurent coefficient. It does not replace the physical gauge measure, its continuation, or any inherited contour by a positive measure.

## Inverse as a circle operator

For a subset \(C\) of the original labels, let

\[
(U_C(\phi)F)(Z)=F(Z_1',\ldots,Z_N'),
\qquad
Z_i'=\begin{cases}e^{i\phi}Z_i,&i\in C,\\Z_i,&i\notin C.\end{cases}
\]

Its charge on a monomial is \(K_C(\mathbf k)=\sum_{i\in C}k_i\), whose absolute value is at most \(B\) by (3). Define

\[
E_CF=\frac1{2\pi}\int_0^{2\pi}U_C(\phi)F\,d\phi,
\]

\[
D_C(q)Z^{\mathbf k}
=m_{K_C(\mathbf k)}(q)Z^{\mathbf k},
\qquad
m_0=0,\quad
m_k=\frac1{1-q^k}\quad(k\ne0).
\tag{5}
\]

For negative \(k\), use \(m_{-k}=-q^k/(1-q^k)\), \(k>0\). Thus every multiplier is holomorphic for \(|q|<1\), including at \(q=0\), and

\[
|m_k(q)|\le\frac1{1-|q|}.
\tag{6}
\]

On this finite gauge-frequency space,

\[
D_C(q)F
=\frac1{2\pi}\int_0^{2\pi}
\left(\sum_{0<|k|\le B}m_k(q)e^{-ik\phi}\right)
U_C(\phi)F\,d\phi.
\tag{7}
\]

Component rotations preserve every product torus of fixed radii. Consequently

\[
\boxed{
\|E_C\|_{\infty\to\infty}\le1,
\qquad
\|D_C(q)\|_{\infty\to\infty}
\le\frac{2B}{1-|q|}.
}
\tag{8}
\]

The gauge Fourier \(\ell^1\) norm has the sharper diagonal estimate

\[
\|E_C\|_{1\to1}\le1,
\qquad
\|D_C(q)\|_{1\to1}\le\frac1{1-|q|}.
\tag{9}
\]

All these operators commute on the original-label Fourier basis, even when their subsets overlap. If \(T_C\) multiplies the labels in \(C\) by \(q\), then

\[
(1-T_C)D_C=1-E_C.
\tag{10}
\]

The companion note uses (10) to reconstruct the actual complete Stokes history, including its zero-charge decisions and terminal projection. A fixed history of depth \(d\le N-1\) has filter operator

\[
\mathcal H_{\mathfrak h}(q)
=E_{\mathfrak h}\prod_{\nu=1}^{d}D_{C_\nu}(q),
\tag{11}
\]

where \(E_{\mathfrak h}\) is one joint compact zero-charge projector. It has norm at most one, regardless of how many zero tests were recorded. Thus (4) and (9) give the actual charge-dependent estimate

\[
\boxed{
\|\mathcal H_{\mathfrak h}(q)F\|_{\mathrm{gauge},1}
\le(2B+1)^{N-1}(1-|q|)^{-d}.
}
\tag{12}
\]

This is the whole filter acted on by its history-dependent inverses. It is not the forward-chain value of the original filter inserted after the operator.

## Radial evaluation and finite gauge jet

Suppose a gauge configuration has radii satisfying

\[
\big|\log|Z_i|-\sigma_0\big|\le a
\quad\text{for all }i.
\tag{13}
\]

The common scale \(e^{\sigma_0}\) cancels because the total charge is zero. Equation (3) implies

\[
|Z^{\mathbf k}|\le e^{2Ba}.
\]

For logarithmic derivatives \(\partial_i=Z_i\partial_{Z_i}\), and a multi-index \(\alpha\) with total order \(R\), each monomial gains at most \(B^R\). Hence

\[
\boxed{
\left|\partial^\alpha\mathcal H_{\mathfrak h}(q)F(Z)\right|
\le
B^R(2B+1)^{N-1}(1-|q|)^{-d}e^{2Ba}.
}
\tag{14}
\]

For \(B=O(N^2)\), \(d,R=O(N)\), \(1-|q|\ge b/M\), and \(a\le cN/M\), this has logarithm

\[
O\!\left(N\log(NM)+\frac{N^3}{M}\right).
\tag{15}
\]

Taking \(M\ge N^{3/2}\) makes (15) subquadratic. This proves that the radial compact-circle estimate survives the complete charge-dependent inverse operator. The bound includes the assembled support count once; it incurs no \(2^K\) factor.

For comparison, a direct radial estimate of the original polynomial follows by comparing \(x(Z)\) with its value at the same phases and common radius. Their difference is at most \(e^{2a}-1\), giving
\(|B_K(1-x)|\le(1+2(e^{2a}-1))^K\).
Together with (8), it yields the same scale through \(O(N)\) inverses. Formula (14) also handles derivatives and is more convenient for the exact history expansion.

Neither (13) nor \(R=O(N)\) is imposed on arbitrary inherited capture currents. Large winding, contact multiplicity, and the complete differential operators must be recorded in their actual neutral packet. Equation (14) states their explicit carrier cost when these quantities are controlled.

## Retained source coefficient

The scalar inverse also has a direct finite coefficient estimate:

\[
m_k(q)=\sum_{n\ge0}q^{nk}\quad(k>0),
\qquad
m_{-k}(q)=-\sum_{n\ge1}q^{nk}\quad(k>0).
\tag{16}
\]

A retained nonnegative \(q\)-band through degree \(D_{\rm eff}\) therefore has coefficient \(\ell^1\) norm at most \(D_{\rm eff}+1\) for each inverse. If the multiplying bath or captured carrier has a negative band, \(D_{\rm eff}\) must include that entire translation. Through a depth-\(d\) history, the inverse cost is at most

\[
(D_{\rm eff}+1)^d.
\tag{17}
\]

Thus any polynomial retained band has \(\exp(O(N\log N))\) scalar inverse cost. After \(q=-sz\), finite normal coefficients through order \(J=O(N)\) of retained powers \(q^n\), \(n\le D_{\rm eff}\), add at most \(\exp(O(J\log(D_{\rm eff}+J+2)))\). This follows from the binomial coefficients of \((1-h)^{n/2}\). These are finite-jet bounds; they do not bound an arbitrary enlarged-window bath, and they do not authorize discarding its negative source band.

## Actual reconstructed chain family

Take any actual Ward history whose terminal flag is one of the ordinary, nonconfluent families established in batch 52. Use its exact transformed insertion \(\mathcal H_{\mathfrak h}F\), before performing the flag residue. The operator coefficients are meromorphic in \(q\), with no gauge pole, and the gauge support remains (3).

For a full forward chain, the original letters are \(Z_j=\tau^jX\). On the paired-chain coefficient contours, their radial spread is \(O(1/M)\). For a full backward chain, \(Z_j=z^jX\), the spread is \(O(N/M)\). The exact one-singleton formula evaluates the remaining insertion on its separating circle and at both contact points; the original chain letters and singleton have radial spread \(O(1/M)\) at all three locations.

Choose throughout

\[
M=N^{3/2}+\sqrt{P+D+1},
\quad |p|=e^{-\beta/M},\quad |z|=e^{-\gamma/M},
\quad |h|\le\frac{\eta}{NM},
\qquad \gamma\gg\beta\gg\eta>0.
\tag{18}
\]

The common-contour estimates in the [paired-chain theorem](macdonald-paired-chain-cubic-band-52.md) bound the actual scalar full-chain current. The [chain-singleton theorem](macdonald-chain-singleton-contact-bound-52.md) bounds its actual remaining period by the separating-circle integral plus both crossing residues. That transfer estimate accepts any finite gauge Laurent insertion with meromorphic parameter coefficients bounded at those locations; it does not require the insertion to remain a function of \(x\) after the operator has acted.

Apply (14), with \(R=0\) for these ordinary residues, to each exact transformed insertion. The scalar current bounds add \(\exp(O(M+N\log(NM)))\). Joint coefficient extraction and \(O(N)\) normal derivatives add the same subquadratic costs as in batch 52. Therefore, for \(P,D\le AN^3\), original \(K,r\le AN^2\), and \(J\le AN\),

\[
\boxed{
\sum_{j=0}^{J}\sum_{|a|\le P}\sum_{b=0}^{D}
\left|[h^jp^az^b]\,
h\mathcal J_{\mathfrak h}^G[\mathcal H_{\mathfrak h}F]\right|
\le \exp\!\left(C_A N^{3/2}+C_A N\log N\right),
\quad G=U,SU.
}
\tag{19}
\]

The full abelian quotient is included exactly as in those actual current formulas. Finite negative source powers in the backward-chain carrier are retained on the common contour. The inverse factors in (11) are estimated there before coefficient extraction, so no hidden shift to an unretained window is made.

The complete hierarchy has depth at most \(N-1\) and at most \(N^3\) component/pole choices at each step. Thus its number of unexpanded histories is \(\exp(O(N\log N))\). Summing all histories whose actual terminal current belongs to the controlled families preserves (19). This proves a bound for those contributions in the charge-dependent Ward reconstruction, not only for a raw filter evaluated on an isolated chain.

## Remaining neutral packet

The terminal zero-charge projection makes the insertion invariant under every terminal component's common phase. It does not turn a continued fused partition current into its unmarked value. Captured parameter monomials, normal derivatives of the insertion, bath derivatives, parameter-cycle poles, and inherited periods remain in the complete neutral packet.

The result above controls the filter and inverse cost, and supplies actual reconstructed bounds for the specified batch-52 families. A complete-current conclusion still requires the remaining terminal neutral packets to satisfy the necessary joint norm estimate, with their actual bands and confluent orders. Positive pressure in such a packet is compatible with (4), (12), and a subquadratic unmarked scalar period. No norm bound for arbitrary neutral forests, and no full entropy conclusion, is inferred from the compact Fourier estimate alone.
