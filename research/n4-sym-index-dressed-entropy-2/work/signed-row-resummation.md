# Signed row and source-channel resummation

Date: 2026-10-28. Eighth analytic batch. Status: evaluated supersymmetric channel exclusion and exact signed resummation identities, awaiting independent review. The full signed pressure and the universal entropy equality remain unresolved.

The absolutely convergent physical Macdonald expansion can now be regrouped by its signed symmetric-group source channel. At transverse radius \(1/4\), channels more than \(6N^2/\log(N+e)\) boxes outside a hook of height and width \(O(\log N)\) have complete raw upper rate strictly below \(-1\). This excludes an actual contribution containing every Macdonald row, source degree, and derivative level. It follows from supersymmetric vanishing before the upper estimate; no derivative tail is omitted.

The new exclusion is compatible with the previous row and phase bounds. One exact current retains only Macdonald rows greater than \(N/14\), the indicated source channels, and phases outside the flavor tube, unit-root arc, and antipodal arc. Its discarded coefficient contribution remains below gravity by more than \(73/49000\) at the fixed small-charge target, including the full Gaussian transfer for strength at least \(1024\). The retained signed current has not been evaluated.

## Exact physical current

The [unit entry](../ENTRY.md) and [current report](../output/report.md) were reread in full. The original four charges and SU normalization are unchanged. The [complete source-channel proof](signed-row-cancellation.md) contains the derivation of the new bound; [signed-row-vertex.md](signed-row-vertex.md) records the separate vertex resummation and its remaining finite-rank gap.

Write

\[
q=xuv/p,\qquad
H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m},\qquad
A_m=\frac{1-x^m}{1-p^m},\qquad
G=\sum_{m\ge1}\frac{A_mH_m}{m}.
\tag{1}
\]

For the Macdonald parameters \((p,x)\), put

\[
F_\lambda(X;p,x)=J_\lambda[X/(1-x);p,x]
=\sum_{\mu\vdash|\lambda|}k_{\mu\lambda}(p,x)s_\mu(X),
\]
\[
V=(1-p)(1-x)\frac{u+v-uv-q}{1-q}.
\tag{2}
\]

Here \(c_\lambda,c'_\lambda\) are the usual hook products, and \(J_\lambda=c_\lambda P_\lambda\). The exact rank multiplier is

\[
d_{N,\lambda}
=\prod_{(i,j)\in\lambda}
\frac{1-p^{j-1}x^{N-i+1}}{1-p^jx^{N-i}},
\qquad \ell(\lambda)\le N.
\tag{3}
\]

Let \(g_{\mu\nu\gamma}\) denote an ordinary Kronecker coefficient. Define the complete shape and source-channel contribution

\[
\mathcal J_{N;\lambda,\gamma}
=\frac{R_N(p,x)e^{-G}}{D_N(x)}
\frac{d_{N,\lambda}}{c_\lambda c'_\lambda}
s_\gamma[V]
\sum_{\mu,\nu\vdash|\lambda|}
k_{\mu\lambda}k_{\nu\lambda}g_{\mu\nu\gamma},
\tag{4}
\]

where \(D_N=\prod_{j=2}^N(1-x^j)\) and \(R_N\) is the exact reference factor. Then

\[
\boxed{
I_N=\sum_{\ell(\lambda)\le N}
\sum_{\gamma\vdash|\lambda|}\mathcal J_{N;\lambda,\gamma}.}
\tag{5}
\]

The products in (4) have no complex conjugation. The channel \(\gamma\) is an auxiliary symmetric-group representation from the Kronecker pairing. It is distinct from the Macdonald shape \(\lambda\) and from a physical flavor representation.

The [seventh-batch bound](multirow-determinant-pressure.md) controls the absolute sum before the inner Schur and Kronecker labels are assembled, so (5) may be regrouped by prescribed shape and channel selections. The pure-\(x\) hook factors have already combined into the Gaussian multinomial

\[
\frac{(x;x)_N}
{(x;x)_{N-\ell(\lambda)}\prod_j(x;x)_{m_j(\lambda)}}.
\tag{6}
\]

No separate root denominator is introduced in the new grouping. This finite-rank convergence does not assert absolute convergence of an unrestricted stable sum over every Macdonald length.

## Supersymmetric source restriction

The full physical alphabet has the exact decomposition

\[
V=V^{<K}+q^K V,
\qquad
V^{<K}=(1-p)(1-x)(u+v-uv-q)
\sum_{j=0}^{K-1}q^j.
\tag{7}
\]

Its finite part has at most \(8K\) positive and \(8K\) negative letters. A Schur function on this finite supersymmetric alphabet vanishes outside the \((8K,8K)\) hook. For a channel \(\gamma\), define its number of boxes outside the \((h,h)\) hook by

\[
\Delta_h(\gamma)=\sum_{i>h}(\gamma_i-h)_+.
\tag{8}
\]

The signed skew-Cauchy identity gives

\[
s_\gamma[V]
=\sum_{\substack{\eta\subseteq\gamma\\\eta_{8K+1}\le8K}}
q^{K(|\gamma|-|\eta|)}
s_\eta[V^{<K}]s_{\gamma/\eta}[V].
\tag{9}
\]

Every summand draws at least \(\Delta_{8K}(\gamma)\) boxes from the full derivative tail. Equation (9) retains every level of that tail and the physical signs.

On \(|u|=|v|=|p|=t\), \(|x|\le1\), use the positive superalphabet \(\mathcal B_t=\mathcal S_t+\omega\mathcal S_t\) of the complete-row proof, where

\[
p_m[\mathcal S_t]
=\frac{3t^m+4t^{2m}+t^{3m}}{1-t^m},
\qquad \omega p_m=(-1)^{m-1}p_m.
\]

Set \(\varepsilon=t^{K/2}\). Applying the skew-Schur bound after (9), then restoring the whole positive skew-Cauchy sum, proves

\[
\boxed{
|s_\gamma[V]|
\le\varepsilon^{\Delta_{8K}(\gamma)}
s_\gamma[\mathcal B_t+\varepsilon\mathcal B_t].}
\tag{10}
\]

Indeed \(|q|^{Kd}\le\varepsilon^{\Delta_{8K}(\gamma)}\varepsilon^d\) whenever \(d\ge\Delta_{8K}(\gamma)\). The two alphabets on the right of (10) remain supersymmetric; the involution in \(\mathcal B_t\) has not been discarded.

Let \(E_{N,\Sigma;K,M}\) select any shape set \(\Sigma\subset\{\ell(\lambda)\le L\le N\}\) and only channels with \(\Delta_{8K}(\gamma)\ge M\) in (5). The complete row kernel, now with the additional scaled alphabet in (10), gives

\[
\boxed{
\left|\frac{D_Ne^G}{R_N}E_{N,\Sigma;K,M}\right|
\le\mathfrak A_t^N N!\,
\varepsilon^M
\exp\{\mathcal C_t(\varepsilon)L^2\},}
\tag{11}
\]
\[
\mathcal C_t(\varepsilon)
=2\sum_{\substack{m\ge1\\m\ \mathrm{odd}}}
\frac{(1+\varepsilon^m)(3t^m+4t^{2m}+t^{3m})}
{m(1-t^m)^3}
\le(1+\varepsilon)\mathcal C_t(0).
\]

This bounds the absolute sum over the selected channels before their signed assembly, uniformly in all degrees and all phases. The retained channels in (5) keep their original signs.

## Evaluated error

Use one common legal torus and the cutoffs

\[
n=N^2,\qquad \Lambda_N=\log(N+e),\qquad
|x|=e^{-1/\Lambda_N},\qquad |u|=|v|=|p|=\frac14,
\]
\[
K_N=\left\lceil\frac{2\Lambda_N}{\log4}\right\rceil,
\qquad h_N=8K_N,
\qquad M_N=\left\lceil\frac{6n}{\Lambda_N}\right\rceil.
\tag{12}
\]

Then \(\varepsilon_N\le e^{-\Lambda_N}\), \(\varepsilon_N^{M_N}\le e^{-6n}\), and the already evaluated complete constant satisfies \(\mathcal C_{1/4}(0)<5\). The exact reference and SU factors in (11) have subquadratic logarithmic cost. Therefore, for every selected shape family,

\[
\boxed{
\limsup_N\frac1n\log
\sup_{\mathbb T^4}|E_{N,\Sigma;K_N,M_N}|
\le\mathcal C_{1/4}(0)-6<-1.}
\tag{13}
\]

The restriction \(\Delta_{h_N}(\gamma)<M_N\) imposes no degree cutoff and no additional Macdonald-row cutoff. Its forced-tail argument concerns the complete source.

For its original coefficient error at any charge \(a\), the Cauchy estimate is

\[
|e_N(a)|\le
\exp\left[-n+o(n)+a_1/\Lambda_N
+\log4\,(a_2+a_3+a_4)\right].
\tag{14}
\]

At

\[
\alpha_\star=(1,544/3375,544/3375,0),
\qquad S_\star=\frac{8\pi\sqrt2}{75},
\tag{15}
\]

the local unaugmented error exponent is at most
\(-1+(1088/3375)\log4<0\). The complete four-charge Gaussian bound adds \(3\log^2(4)/(4\kappa)\), which keeps the exponent negative for every \(\kappa\ge4\). Thus this channel replacement alone preserves both original added-one local rates and both finite-strength Gaussian pressures at those strengths. All charge tails and all sufficiently large integer ranks are included.

## One common remainder

Let \(L_N=\lfloor N/14\rfloor\), and let \(I_N^{\le L_N}\) contain all source channels of those rows. Define the three already controlled full-index phase regions on (12):

\[
\begin{aligned}
\mathcal U&=\{|\arg u+\arg v|_{\mathbb T}\le1/25\},\\
\mathcal V&=\{|\arg x|_{\mathbb T}\le1/200\},\\
\mathcal A_N&=\{|\arg x-\pi|_{\mathbb T}
\le9/(1600\Lambda_N)\},\\
\mathcal C_N&=\mathcal U\cup\mathcal V\cup\mathcal A_N.
\end{aligned}
\tag{16}
\]

The [saved phase estimates](gaussian-phase-remainder.md) give complete-index caps \(12/625\), \(4/225\), and zero, respectively. The complete low-row cap is \(5/196\). No Gaussian-field event is used here.

Let \(E_N^{>L_N}\) select only the bad channels from shapes longer than \(L_N\). The exact discarded and retained currents are

\[
\begin{aligned}
\mathcal E_N={}&\mathbf1_{\mathcal C_N}I_N
+\mathbf1_{\mathcal C_N^c}
(I_N^{\le L_N}+E_N^{>L_N}),\\
\mathcal R_N={}&\mathbf1_{\mathcal C_N^c}
(I_N-I_N^{\le L_N}-E_N^{>L_N}).
\end{aligned}
\tag{17}
\]

They sum pointwise to \(I_N\). Equivalently, the retained current is exactly the sum of (4) subject to

\[
\boxed{
\ell(\lambda)>N/14,\qquad
\Delta_{h_N}(\gamma)<M_N,\qquad
(x,u,v,p)\notin\mathcal C_N.}
\tag{18}
\]

The source-channel subtraction is applied only on the surviving rows and phase set. The pointwise bound (13) controls that overlap directly. Hence the discarded raw pressure remains at most \(5/196\), and its original coefficient cap at (15) remains

\[
E_\star=\frac{1088}{3375}\log4+\frac5{196}
<S_\star-\frac{73}{49000}.
\tag{19}
\]

The full Gaussian gap remains positive for \(\kappa\ge1024\). The original entropy equality at (15) is equivalent to the same equality for the Cauchy coefficients of (17)'s retained current, by the two added-one triangle inequalities. This does not identify the row/channel current with the separate Gaussian-annulus current.

## Signed packet and vertex assembly

There is an exact stable boson–fermion subtraction that retains all finite-rank information. Write \(c_N(\nu)=[p_\nu]C_Np_\nu\) for the exact rank operator's power-sum diagonal, and let \(\nu_m\) be the occupation of mode \(m\). With an auxiliary degree marker \(z\),

\[
Q_H(z)=\prod_{m\ge1}(1-H_mz^m),
\qquad
\mathcal T_N(z)=\sum_\nu c_N(\nu)H_\nu z^{|\nu|}.
\]

The completed finite-rank reference integral makes these series normally convergent for \(|z|t<1\). Their exact product is

\[
\boxed{
Q_H(z)\mathcal T_N(z)
=\sum_\nu H_\nu z^{|\nu|}
\sum_{S\subseteq\operatorname{supp}\nu}
(-1)^{|S|}c_N(\nu-\mathbf1_S).}
\tag{20}
\]

All nonempty packets vanish when the rank operator is replaced by the identity. At the physical source,

\[
Q_H(1)=\prod_{m\ge1}
\frac{(1-u^m)(1-v^m)}{1-q^m}
\tag{21}
\]

is uniformly bounded and nonzero. Equation (20) removes the complete stable oscillator contribution, while leaving the signed finite differences of the actual rank operator explicit.

Taking a modulus after each packet remains insufficient. The [companion proof](signed-row-cancellation.md) evaluates a floor of \(1/30>27/1000\) for that absolute estimator at the legal point \(x=-r_N\), \(p=u=v=-1/4\). The original index at this same point has zero pressure by the existing conjugate-flavor estimate. This is a limitation of the packetwise modulus estimate, not a physical positive-pressure result.

The vertex route retains a different complete cancellation. Its thermal contraction uses the exact physical ratio

\[
\frac{H_m}{1-H_m}
=\frac{u^m+v^m-(uv)^m-q^m}
{(1-u^m)(1-v^m)}.
\tag{22}
\]

On the legal anisotropic torus \(|u|=|v|=1/4\), \(|p|=4/5\), the complete one-vertex trace is a uniformly bounded product. The established activity bound also gives

\[
|H_m/p^m|\le(205/236)^m<1.
\]

The Nazarov–Sklyanin identity \(A(0)=p^{-\mathsf E}\), with \(\mathsf E\) the symmetric degree operator, then resums every packet length degreewise:

\[
\operatorname{Tr}(A(0)T_H)
=\prod_{m\ge1}(1-H_m/p^m)^{-1}.
\tag{23}
\]

The product is uniformly bounded, with the explicit cap \(\exp(48380/961)\). This statement concerns the complete degree-assembled unweighted packet sum; it is not an estimate for the finite-rank product merely from its separate spectra.

The actual rank insertion is a Baxter ratio, with its scalar content parameter fixed at \(y=x^N\). It requires shifted \(A\)-operators and their inverses, rather than only (23). The [vertex companion](signed-row-vertex.md) keeps those inverse factors and their continuation problem explicit. Its evaluated multipoint trace has a direct common convergence annulus only through six vertices at the displayed radii; crossing the next scalar pole produces a generically nonzero contact term. Separately, \(A(0)^2T_H\) already fails absolute thermal convergence on an allowed physical family, where the first-mode absolute ratio tends to \(1025/944>1\). These facts concern separate packet estimates and leave cancellation within the full Baxter ratio possible.

Neither the bounded one-vertex result nor (23) controls that complete growing packet. No scalar Cauchy debit is needed for a new estimate on any \(r_N\to1\), but this freedom does not supply the missing signed bound.

## Remaining estimate

The strongest evaluated new result is the complete source-channel exclusion (13) and its exact common remainder (18). Its retained channel condition still permits every Macdonald row family: the trivial channel \(\gamma=(D)\) lies inside every nonempty hook and satisfies \(g_{\mu\nu,(D)}=\delta_{\mu\nu}\). A small auxiliary hook therefore does not imply a short Macdonald shape or a low physical flavor depth.

The remaining task is to bound the signed sum in (18), preserving cancellations within the surviving supersymmetric source values and across macroscopic rows. The bounded stable and unweighted vertex traces demonstrate complete cancellations, but the finite-rank inverse Baxter insertion has not been brought under the required estimate. No full pressure below \(27/1000\), infinite-subsequence version of that bound, new equality region, or interior counterexample is obtained.

The argument uses exact identities and fixed analytic bounds. No numerical rank sampling, independent review, shared-report edit, or commit was performed.
