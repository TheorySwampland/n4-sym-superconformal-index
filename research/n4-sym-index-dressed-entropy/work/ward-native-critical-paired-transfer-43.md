# Critical finite paired transfer

Date: 2026-10-25. Batch 43. An explicit repeated-row family makes an actual finite one-box paired transfer approach the leading constant $\pi^2$ at the physical corner. Its forward and reverse coefficients are equal, so no Gram condition factor accounts for this growth. The previous staircase example attained only $\pi^2/2$ on that scale. The new family rules out a strict improvement below $\pi^2$ for a uniform estimate that separates these local paired entries. It does not obstruct a bound for the complete normal-ordered source: the exact commutator already cancels the large entries, and the complete source also retains endpoint and bath sums.

## Exact finite entry

Use finite Macdonald multiplication and its bilinear adjoint,
\[
M=M_{p_1},\qquad A=G_N^{-1}M^{\mathsf T}G_N,
\qquad (G_N)_{\nu\nu}=g_{N,\nu}=D_{N,\nu}/b_\nu.
\tag{1}
\]
For a legal addition $\lambda=\nu+\mathbf1_i$, the [complete finite paired Pieri formula](ward-node-paired-pieri-amplification.md#finite-normalization) is
\[
\begin{aligned}
M_{\lambda\nu}&=\prod_{j<i}F(\nu_j-\nu_i,i-j),\\
A_{\nu\lambda}&=\prod_{j>i}F(\nu_i-\nu_j+1,j-i),\\
F(a,d)&=\frac{(1-h^au^{d-1})(1-h^{a-1}u^{d+1})}
{(1-h^au^d)(1-h^{a-1}u^d)}.
\end{aligned}
\tag{2}
\]
The second line includes the exact finite density ratio: its one-body factor has already canceled. Thus the actual selected contribution to $(AM)_{\nu\nu}$ is $A_{\nu\lambda}M_{\lambda\nu}$, with no replacement of the finite pairing by a stable one.

Fix integers $k,L\ge1$. Let
\[
N=2kL+1,\qquad i=kL+1,
\]
and take
\[
\boxed{
\nu=\bigl((2L)^k,(2L-1)^k,\ldots,(L+1)^k,
L^{k+1},(L-1)^k,\ldots,1^k\bigr).}
\tag{3}
\]
The superscripts denote multiplicities. The selected row $i$ is the first row of length $L$, so adding a box there is legal. For every $1\le d\le kL$,
\[
\nu_{i-d}-\nu_i=\left\lceil\frac d k\right\rceil,
\qquad
\nu_i-\nu_{i+d}+1=\left\lceil\frac d k\right\rceil.
\tag{4}
\]
The two products in (2) are therefore identical. Write their common value as $C_{k,L}$:
\[
\boxed{
M_{\lambda\nu}=A_{\nu\lambda}=C_{k,L},\qquad
g_{N,\lambda}=g_{N,\nu},\qquad
w_{k,L}:=A_{\nu\lambda}M_{\lambda\nu}=C_{k,L}^2.}
\tag{5}
\]
The equality of Gram coefficients follows from (1) and the first equality in (5), as an identity of rational functions. This selected edge is already balanced.

## Complete block product

Set $x=hu^k$. On the block $k(a-1)+1\le d\le ka$, direct telescoping gives
\[
\prod_{d=k(a-1)+1}^{ka}F(a,d)
=\frac{1-h^au^{k(a-1)}}{1-h^au^{ka}}
\frac{1-h^{a-1}u^{ka+1}}{1-h^{a-1}u^{k(a-1)+1}}.
\tag{6}
\]
Multiplication over $1\le a\le L$ proves the exact expression
\[
\boxed{
C_{k,L}(h,u)
=\frac{(h;x)_L(u^{k+1};x)_L}{(x;x)_L(u;x)_L},
\qquad x=hu^k.}
\tag{7}
\]
No absolute value is used in deriving (5)--(7). For a one-box transition there is only one creation path, so (7) is the complete creation coefficient for its fixed endpoints, rather than a term selected from several creation histories.

## Physical phase and asymptotic constant

Let $\beta,\epsilon>0$, and put
\[
\psi=\frac{\pi}{k+1},\qquad
h=e^{-\beta-ik\psi},\qquad
u=e^{-\epsilon+i\psi},\qquad
s=\beta+k\epsilon.
\tag{8}
\]
Then $x=e^{-s}$ is positive. Choose
\[
L=\left\lceil s^{-1}\log s^{-1}\right\rceil.
\tag{9}
\]
For fixed $k$, as $s\downarrow0$ with $\epsilon/\beta\to0$,
\[
\boxed{
\log|C_{k,L}|
=\frac{\pi^2k}{2(k+1)s}+O_k(\log s^{-1}),\qquad
\log|w_{k,L}|
=\frac{\pi^2k}{(k+1)s}+O_k(\log s^{-1}).}
\tag{10}
\]

For completeness, define
\[
\mathcal L(\phi)=\Re\operatorname{Li}_2(e^{i\phi})
=\frac{\pi^2}{6}-\frac{\pi\phi}{2}+\frac{\phi^2}{4},
\qquad 0\le\phi\le2\pi.
\tag{11}
\]
The last equality follows by integrating the elementary Fourier series for $\sum_{n\ge1}\sin(n\phi)/n$. Riemann-sum comparison of $\log|1-\zeta e^{-t}|$, with fixed $\zeta\ne1$, gives
\[
\log|(e^{-\alpha s}\zeta;e^{-s})_L|
=-\frac{\Re\operatorname{Li}_2(\zeta)}s+O_k(\log s^{-1})
\]
for the bounded nonnegative shifts occurring in (7). The factor $(e^{-s};e^{-s})_L$ has the same formula with $\zeta=1$, including its logarithmic endpoint error. The truncation tail is $O(e^{-sL}/s)=O(1)$. Thus the leading coefficient of $\log|C_{k,L}|$ is
\[
\frac1s\left(
\mathcal L(0)+\mathcal L(\psi)
-\mathcal L(k\psi)-\mathcal L((k+1)\psi)
\right).
\tag{12}
\]
Here $k\psi=\pi-\psi$ and $(k+1)\psi=\pi$. Substitution in (11) makes (12) equal to $\pi^2k/[2(k+1)s]$, proving (10).

These phases occur on the actual physical radius torus. In the convention
\[
(q,h,u)_{\rm native}=(t,tuw,u)_{\rm physical},
\]
choose
\[
t=e^{-\epsilon},\qquad
u=e^{-\epsilon+i\psi},\qquad
w=-e^{-\beta+2\epsilon}.
\tag{13}
\]
Then $tuw=h$ from (8). At the prescribed corner, take
\[
\beta=c/\theta,\qquad \epsilon=\theta^{-\kappa}/2,\qquad\kappa>1.
\]
The moduli in (13) are exactly $T=U=e^{-\eta/2}$ and $W=e^{\eta-c/\theta}$, with $\eta=\theta^{-\kappa}$. In particular $W<1$ for sufficiently large $\theta$, and (10) becomes
\[
\boxed{
\log|w_{k,L}|
=\frac{\pi^2k}{(k+1)c}\,\theta+o_k(\theta).}
\tag{14}
\]
The phase is not an exterior continuation of the parameters.

## Sharp limitation of local paired bounds

The rational functions in (2) are holomorphic in the strict native bidisk, so evaluation is bounded by their joint coefficient norm:
\[
\|w_{k,L}\|_{e^{-\beta},e^{-\epsilon}}
\ge|w_{k,L}(e^{-\beta-ik\psi},e^{-\epsilon+i\psi})|.
\tag{15}
\]
Given any proposed constant $A_0<\pi^2$, first choose a fixed integer $k$ with
\[
\frac{\pi^2k}{k+1}>A_0.
\]
Equations (9)--(15) exclude a uniform local estimate with exponential factor $e^{A_0/\beta}$ and only polynomial losses in rank and inverse parameter gaps. Indeed $N=O_k(\beta^{-1}\log\beta^{-1})$ along the corner, and the logarithms of all such polynomial losses are $O_k(\log\beta^{-1})$.

Consequently a bound obtained by uniformly estimating these complete local paired entries cannot achieve a leading constant strictly below $\pi^2$. The analogous forward-entry threshold is $\pi^2/2$ by (10). This identifies a sharp limitation of that method, rather than a lower bound on the completed source.

## Cancellation required by the actual commutator

The distinction is visible inside the same finite operator. The [exact boundary identity](ward-native-diagonal-commutator.md) gives
\[
[A,M]P_\nu=0\qquad\text{if }\nu_N>0.
\tag{16}
\]
The partition (3) has $\nu_N=1$. Therefore the full diagonal entry satisfies
\[
\sum_{\lambda\supset\nu,\ |\lambda|-|\nu|=1}
A_{\nu\lambda}M_{\lambda\nu}
\;=\!
\sum_{\mu\subset\nu,\ |\nu|-|\mu|=1}
M_{\nu\mu}A_{\mu\nu},
\tag{17}
\]
even though one summand on the left has the growth (14). The exact up/down subtraction cancels it before any norm of the commutator is taken.

Subtracting one full column from (3) leaves the same row differences and hence the same selected paired entry, but places the partition on the finite boundary. There the complete commutator obeys the previously proved bound
\[
\|[A,M]_{\nu\nu}\|_{H,U}
\le\mathcal J(H,U),\qquad
\log\mathcal J(H,U)
\le\frac{\pi^2}{2\beta}+O(\log\theta).
\tag{18}
\]
For $k>1$, (14) is exponentially larger than (18). Thus retaining the whole commutator produces a real, quantitatively essential cancellation, including at the boundary. The new [finite density current identities](ward-native-finite-density-endpoint-current-43.md) retain the additional density defect needed to use that commutator in the actual thermal trace.

## Scope

The result concerns an actual finite paired transfer with its normalization and physical phases fixed. It excludes a strict subcritical local-entry estimate. It does not show that the full normal-ordered packet $A^rM^r$, its endpoint sum, or its bath trace has the same growth. In particular, a normally ordered source cannot be replaced by repeated bounces on the selected edge. At fixed physical radii, a source-independent prefactor is also allowed to absorb finite local amplification; the present result does not contradict such a full-packet estimate.

To improve the complete source below the critical constant, the necessary extra mechanism must retain cancellation across the complete commutator, across creation endpoints, or inside the bath sum. Finite Gram balancing and an individual paired-entry estimate alone are insufficient. No endpoint scan, symbolic computation, or entropy conclusion is used.
