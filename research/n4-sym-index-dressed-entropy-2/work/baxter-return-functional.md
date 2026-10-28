# Finite Baxter transfer with the source return

Date: 2026-10-28. Tenth analytic batch. Status: exact finite-rank transfer and source-return identities, with an evaluated two-step elliptic correction. The full unstable-family signed pressure remains unresolved.

The finite Baxter family obeys an exact multiplicative difference equation. Its source composition has an explicit return cocycle; additive Cauchy fusion is a different operation and has a finite coproduct formula. The ordinary and balanced elliptic kernels also have an exact off-diagonal conversion. At the specified unstable quarter-root family, the complete two-step conversion factor has upper logarithmic cost at most \(784\delta N^2/81\), where \(\delta=-\log r\).

That last estimate concerns a factor in a still-complex elliptic cycle integral. It does not compare the signed cycle integrals, and it does not give a pressure bound for the original index. The endpoint, coupled corners, finite width restriction, and determinant return remain present.

## Finite-rank setting

The [unit entry](../ENTRY.md) and [ninth continuation](../output/ninth-continuation.md) were reread in full. Use

\[
q=xuv/p,\qquad
A_m=\frac{1-x^m}{1-p^m},\qquad
H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m}.
\tag{1}
\]

All operators below are first defined on each finite homogeneous degree in the \(N\)-variable algebra \(\Lambda_N\). The Macdonald section \(\iota_N\), evaluation \(\pi_N\), and stable projection \(\Pi_N=\iota_N\pi_N\) are exactly those of [baxter-finite-inverse.md](baxter-finite-inverse.md). Put \(Q_N=1-\Pi_N\). This restriction is made before continuing a spectral parameter.

For a sequence \(H=(H_m)\), write

\[
\Gamma_Hp_\nu=H_\nu p_\nu,\qquad
S_H=\pi_N\Gamma_H\iota_N,\qquad
K_H=S_H\mathscr B_N^{-1}.
\tag{2}
\]

The finite inverse is
\(\mathscr B_N=\mathscr D_N(x)\mathscr N_N(p)\).
Its physical source-twisted kernel is trace class, and

\[
I_N=e^{-\sum_m f_m/m}\operatorname{Tr}K_H.
\tag{3}
\]

No ordinary \(N\)-power-sum substitution replaces the section in (2). Identities involving inserted operators are degreewise identities; their use as infinite analytic compositions requires the indicated completion. The physical single trace in (3) retains its already established kernel completion.

## Baxter difference equation

Let \(C_N(z)\) have the complete finite-rank multiplier

\[
d_{z;N,\lambda}
=\prod_{i=1}^{N}
\frac{(zx^{N-i+1};p)_{\lambda_i}}
{(zpx^{N-i};p)_{\lambda_i}},
\qquad\ell(\lambda)\le N.
\tag{4}
\]

Define

\[
\mathscr D_N(s)P_\lambda^{(N)}
=\prod_{i=1}^{N}(1-sp^{\lambda_i}x^{N-i})P_\lambda^{(N)},
\qquad
d_N^0(s)=(s;x)_N.
\tag{5}
\]

Taking the ratio of successive finite Pochhammer products in (4) gives

\[
\boxed{
d_N^0(xz)\,\mathscr D_N(pz)C_N(pz)
=d_N^0(pz)\,\mathscr D_N(xz)C_N(z).}
\tag{6}
\]

This is a finite-rank meromorphic operator identity. Multiplying by \(S_H\) and tracing gives

\[
d_N^0(xz)\,
\operatorname{Tr}\{\mathscr D_N(pz)C_N(pz)S_H\}
=d_N^0(pz)\,
\operatorname{Tr}\{\mathscr D_N(xz)C_N(z)S_H\}.
\tag{7}
\]

The inserted traces converge wherever the complete shape trace does: the eigenvalue in (5) is bounded independently of partition degree at fixed \(N,s\). Thus (7) is compatible with the rank-first meromorphic continuation.

Equation (7) retains inserted characteristic-polynomial correlators. It is not a scalar closed equation for \(\operatorname{Tr}(C_N(z)S_H)\). Its solution must also retain the finite-length endpoint and ordered corner sum in [baxter-residue-assembly.md](baxter-residue-assembly.md); neither is removed by (6).

There is an explicit source transfer in the variable realization. A single shift \(z_i\mapsto pz_i\) in the reduced source kernel multiplies it by \(\prod_j R_H(z_i/w_j)\), where

\[
\boxed{
R_H(s)=
\frac{(xuvs;q)_\infty(xqs;q)_\infty
(us;q)_\infty(vs;q)_\infty}
{(xus;q)_\infty(xvs;q)_\infty
(uvs;q)_\infty(qs;q)_\infty}.}
\tag{8}
\]

Indeed its logarithm is
\(-\sum_m(1-x^m)H_ms^m/m\).
Combining (8) with the usual finite subset formula for \(\mathscr D_N\) gives an exact inserted-kernel expression for (7). It preserves every physical mode but does not collapse the inserted correlators to a scalar fugacity shift.

## Composition and the exact return

Write \(HJ=(H_mJ_m)\). Since \(\Gamma_H\Gamma_J=\Gamma_{HJ}\) on stable symmetric functions, insertion of \(1=\Pi_N+Q_N\) gives

\[
\boxed{
S_HS_J=S_{HJ}-\mathcal R_N(H,J),
\qquad
\mathcal R_N(H,J)=
\pi_N\Gamma_HQ_N\Gamma_J\iota_N.}
\tag{9}
\]

Consequently the completed inverse factors have the exact degreewise composition law

\[
\boxed{
K_H\mathscr B_NK_J
=K_{HJ}-\mathcal R_N(H,J)\mathscr B_N^{-1}.}
\tag{10}
\]

Associativity fixes the return cocycle:

\[
\boxed{
\mathcal R_N(HJ,L)+\mathcal R_N(H,J)S_L
=\mathcal R_N(H,JL)+S_H\mathcal R_N(J,L).}
\tag{11}
\]

This follows by expanding \((S_HS_J)S_L=S_H(S_JS_L)\) with (9). It is an exact compatibility relation, not a smallness estimate.

The determinant return is the multiplication version of the same mechanism. For stable multiplication by \(e_N^k\), the finite operator is multiplication by \((\det Z)^k\), and

\[
\begin{aligned}
S_HM_{(\det Z)^k}
={}&M_{e_N[HZ]^k}S_H-\mathcal C_{N,k}(H),\\
\mathcal C_{N,k}(H)
={}&\pi_N\Gamma_HQ_NM_{e_N^k}\iota_N.
\end{aligned}
\tag{12}
\]

Tracing (12) with the finite inverse and the inverse determinant produces precisely the completed determinant-insertion term minus the return in the preceding residue note. The nonzero degree-two correction recorded there therefore belongs to this functional transfer; it cannot be omitted at another step of the calculation.

## Additive fusion is a different operation

The pointwise product of two reduced Cauchy kernels adds their source sequences. Operator convolution in (10) multiplies them componentwise and produces a return. These operations should not be identified.

There is nevertheless an exact finite formula for addition. Let \(\Delta\) be the stable coproduct, \(\Delta p_m=p_m\otimes1+1\otimes p_m\), and set

\[
\Delta_N=(\pi_N\otimes\pi_N)\Delta\iota_N.
\]

The Macdonald section space is a coalgebra:
\(\Delta(\operatorname{im}\iota_N)\subset
\operatorname{im}\iota_N\otimes\operatorname{im}\iota_N\).
One way to see this is to use duality with multiplication. The evaluation kernel is an ideal, so a Macdonald product with one factor of length greater than \(N\) has no coefficient of length at most \(N\). The dual coproduct has the asserted support.

Let \(m_N\) be ordinary multiplication of finite symmetric polynomials. Since
\(\Gamma_{H+J}=m(\Gamma_H\otimes\Gamma_J)\Delta\), and \(\pi_N\) is an algebra homomorphism, one obtains

\[
\boxed{
S_{H+J}=m_N(S_H\otimes S_J)\Delta_N.}
\tag{13}
\]

Terms leaving the section after either source application are killed by the evaluation ideal under multiplication. Thus (13) is exact, without deleting a return. In inverse-kernel notation,

\[
K_{H+J}
=m_N\{(K_H\mathscr B_N)\otimes
(K_J\mathscr B_N)\}\Delta_N\mathscr B_N^{-1}.
\tag{14}
\]

Iteration gives the corresponding four-source fusion identity. Its trace is a trace with \(m_N\) and \(\Delta_N\), not a product of four traces or an ordinary four-operator convolution. The elliptic kernel below has both positive and negative output powers; its conversion must also be retained before importing this polynomial fusion law.

## Ordinary and elliptic kernel

Use

\[
\Gamma(z;p,q)=
\prod_{a,b\ge0}\frac{1-p^{a+1}q^{b+1}/z}{1-p^aq^bz},
\qquad
\theta(z;p)=(z;p)_\infty(p/z;p)_\infty.
\]

The balanced elliptic Cauchy kernel is

\[
\mathcal E_u(Z,W)
=\prod_{i,j=1}^{N}
\frac{\Gamma(uz_i/w_j;p,q)}
{\Gamma(xuz_i/w_j;p,q)}.
\tag{15}
\]

The physical balance \(v=pq/(xu)\) gives its convergent logarithm on the unit tori:

\[
\log\mathcal E_u(Z,W)
=\sum_{m\ge1}\frac1m
\left[
U_m P_m(Z,W)+V_m P_m(W,Z)
\right],
\tag{16}
\]

\[
P_m(Z,W)=p_m(Z)p_m(W^{-1}),\qquad
U_m=\frac{A_mu^m}{1-q^m},\qquad
V_m=\frac{A_mv^m}{1-q^m}.
\]

This full kernel intertwines the elliptic Ruijsenaars operators; see [Ren–Huang, equations (16)–(18)](https://arxiv.org/html/2604.00924v1#S2). No rank-uniform estimate for its elliptic spectral coefficients is imported from that formal expansion.

Put

\[
L_m=\frac{A_m((uv)^m+q^m)}{1-q^m},
\qquad
c_{\mathrm e}=(p;p)_\infty(q;q)_\infty\Gamma(x;p,q),
\]

\[
\Delta_{\mathrm e}(W)
=\prod_{i\ne j}
\frac{\Gamma(xw_i/w_j;p,q)}{\Gamma(w_i/w_j;p,q)}.
\tag{17}
\]

Let \(E_u\) be the integral operator with full kernel
\(c_{\mathrm e}^N\Delta_{\mathrm e}(W)\mathcal E_u(Z,W)/N!\).
Let \(\mathsf K_H(Z,W)\) denote the full ordinary-\(L^2\) kernel of \(K_H\), including its measure factor, as in the finite inverse note. Direct logarithmic comparison proves

\[
\boxed{
\mathsf K_H(Z,W)
=\mathsf E_u(Z,W)\,\mathcal Q(Z,W),}
\tag{18}
\]

\[
\boxed{
\log\mathcal Q(Z,W)
=\sum_{m\ge1}\frac1m
\left[
L_m\{P_m(W,W)-P_m(Z,W)\}
+V_m\{P_m(Z,W)-P_m(W,Z)\}
\right].}
\tag{19}
\]

For the scalar normalization, the same computation uses
\(c_{\mathrm e}=c_0\exp[-\sum_mL_m/m]\).
The measure ratio is
\(\Delta_{\mathrm e}/\Delta_{p,x}
=\exp[-\sum_mL_m\{P_m(W,W)-N\}/m]\).
These formulas verify every Cartan term in (18).

Both full kernels are trace class at each fixed strict physical point. The elliptic kernel is analytic in an annulus in the output variables; its Fourier coefficients give the same fixed-rank nuclear argument as in the finite inverse note. Since

\[
\mathcal Q(Z,Z)=1,
\]

their diagonal traces agree exactly. This is not a similarity of operators. In particular, their compositions have the nontrivial correction

\[
\boxed{
\mathcal Q(Z,W)\mathcal Q(W,Z)
=\exp\left[
\sum_{m\ge1}\frac{L_m}{m}
\{p_m(Z)-p_m(W)\}
\{p_m(Z^{-1})-p_m(W^{-1})\}
\right].}
\tag{20}
\]

On unit tori the product in braces is a squared modulus. Thus (20) explicitly identifies the operation that would be lost by transferring the elliptic intertwiner to a two-step ordinary-kernel convolution without its return.

## Evaluated quarter-root correction

Now specialize to the complete physical family

\[
x=ir,\qquad u=v=it,\qquad
p=te^{-i\pi/4},\qquad q=rp,\qquad
0<t\le\frac14,\quad r=e^{-\delta}<1.
\tag{21}
\]

For a mode \(m\), write
\[
a=t^m,\quad \phi=-m\pi/4,\quad
\alpha=ae^{i\phi},\quad \zeta=i^m,\quad R=r^m.
\]
Then

\[
L_m(R)=
\frac{(1-R\zeta)\{(-1)^ma^2+R\alpha\}}
{(1-\alpha)(1-R\alpha)}.
\tag{22}
\]

At \(R=1\), its real part is nonpositive for every mode. To verify this without truncating the mode sum, put

\[
X=a^2(\cos4\phi-\cos2\phi),\quad
Y=2a\sin\phi-a^2\sin2\phi,\quad
D=1-2a\cos\phi+a^2\cos2\phi.
\]

Then \(L_m(1)=(X+iY)/(D-iY)\).
For \(4\mid m\), it is zero. For odd \(m\), \(X=-a^2\) and \(D\ge1-\sqrt2a>0\), so its real numerator \(XD-Y^2\) is negative. For \(m=2\bmod4\), that numerator is \(-2a^2(1+a^2)\). These cases cover every \(m\).

Differentiating (22) in \(R\in[0,1]\) gives the uniform bound

\[
|L_m'(R)|
\le a\left[
\frac{3+t}{(1-t)^2}
+\frac{2t(1+t)}{(1-t)^3}\right]
\le\frac{196}{27}\,t^m.
\tag{23}
\]

Since \(1-r^m\le m\delta\), the complete positive real remainder satisfies

\[
\boxed{
\sum_{m\ge1}\frac{[\operatorname{Re}L_m(r^m)]_+}{m}
\le\frac{196}{27}\delta\sum_{m\ge1}t^m
\le\frac{196}{81}\delta.}
\tag{24}
\]

Using \(|p_m(Z)-p_m(W)|\le2N\) in (20) proves

\[
\boxed{
|\mathcal Q(Z,W)\mathcal Q(W,Z)|
\le\exp\left[\frac{784}{81}\delta N^2\right]
\qquad(Z,W\in\mathbb T^N).}
\tag{25}
\]

At the legal slow regulator \(\delta_N=1/\log(N+e)\), the upper logarithmic cost in (25) is \(o(N^2)\), uniformly in all auxiliary eigenangles. This evaluates the complete two-step correction, including every physical mode.

The background two-step elliptic current remains complex. Equations (20)–(25) therefore do not imply
\(|\operatorname{Tr}K_H^2|\le e^{o(N^2)}|\operatorname{Tr}E_u^2|\), or any relative signed-trace estimate. No such inference is used.

## Four-rotation identity

The physical specialization also has

\[
\rho=u/p=e^{3\pi i/4},\qquad
\tau=\rho^2=-i,\qquad
x=iq/p,\qquad xu=q\rho^{-1}.
\tag{26}
\]

For a single pair put
\[
\mathcal E(s)=
\frac{\Gamma(p\rho s;p,q)}{\Gamma(q\rho^{-1}s;p,q)}.
\]

The functional equations
\(\Gamma(pz;p,q)=\theta(z;q)\Gamma(z;p,q)\) and
\(\Gamma(qz;p,q)=\theta(z;p)\Gamma(z;p,q)\), followed by permutation of the four root phases, give

\[
\boxed{
\prod_{a=0}^{3}\mathcal E(\tau^as)
=\frac{\theta(-s^4;q^4)}{\theta(-s^4;p^4)}.}
\tag{27}
\]

All elliptic gamma factors cancel in this pointwise product. On \(|s|=1\), the common factor \(1+s^4\) cancels; the ratio is regular even at its apparent zeros. Since \(q^4=r^4p^4\), its logarithm, continued from \(r=1\), obeys

\[
\boxed{
\sup_{|s|=1}
\left|\log\frac{\theta(-s^4;q^4)}{\theta(-s^4;p^4)}\right|
\le
8\delta\sum_{j\ge1}\frac{j\,t^{4j}}{1-t^{4j}}
\le\frac{8\delta t^4}{(1-t^4)^3}.}
\tag{28}
\]

This is a pointwise four-kernel identity. It does not identify an integral-operator convolution with that product. The finite fusion maps in (13)–(14), and the off-diagonal conversion in (18)–(20), specify why those operations differ. No new full-index bound is inferred from the assigned quartet or from (27).

## Remaining signed cycle

The complete finite-rank relation now consists of the Baxter transfer (6), the source return (9)–(12), and additive fusion (13)–(14). It is compatible with the preceding ordered endpoint-and-corner assembly. The latter still has its coupled source coefficient and the additional finite width restriction in the super-Macdonald corner realization.

The ordinary dual-index estimate obtained in the companion branch concerns the dual row trace, with its own rank multiplier and length cutoff. The original dual trace instead has a different multiplier and a width cutoff. Their complete signed difference is still required before the ordinary dual estimate can control the original trace. Neither that difference nor the determinant return is removed by the identities here.

The new evaluated result is the uniform bound (25) on the complete two-step ordinary/elliptic correction, supplemented by the exact root relation (27) and its complete product bound (28). The unresolved object is the signed elliptic cycle current carrying these factors, with its finite fusion or convolution operation fixed. Complex conjugation of the physical quarter-root family rotates both angular nomes; it is not the same operation as rotating the output in (27). No positive or otherwise controlled cycle background has been established.

Accordingly, no full unstable-quarter-root amplitude, no pressure below the small-charge allowance, and no new original coefficient equality or counterexample follows. No additional positive norm, row cutoff, bare packet, numerical rank scan, report edit, or commit was used.
