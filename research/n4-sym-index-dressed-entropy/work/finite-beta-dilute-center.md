# A signed dilute-center amplitude

Date: 2026-10-18. Complete radial five-strings can be integrated out uniformly in arbitrary retained unit-circle spectator positions. Their scalar center gas has a signed one-body insertion equal to a nonzero mean raised to the block rank, with a uniform relative error. The full regular background source remains a relative small perturbation at the chosen finite-period radial scale. This strengthens the center-only calculation in [finite-beta-grouped-root.md](finite-beta-grouped-root.md). It leaves the retained particles' mutual poles and signed integral unchanged; it does not prove a convergence radius for all cleared root jets.

## Mixed center integral

Keep the balanced benchmark notation of the linked note:

$$
\beta=\pi/\sqrt{15},\quad p=e^{-\beta-\pi i/5},\quad
a=\zeta r,\quad b=\zeta^2p r^{-1/2},\quad
A=r^5,\quad\delta=1-A>0.
\tag{1}
$$

Suppose there are $M$ complete strings $v_j a^s$, $0\le s<5$, and $k$ retained particles $u_i\in\mathbb T$, with $5M+k\le N$. Internal string residue constants and Weyl factors are excluded from the center integral below. The cross kernel of one retained particle and one string is

$$
H_A(u/v)=\prod_{s=0}^4W_r(u/(va^s)).
\tag{2}
$$

Move every center contour together from $|v_j|=1$ to $|v_j|=r^{-2}$. For a fixed retained particle, the only scalar endpoint poles in $v$ are $v=au$ and $v=u/A$; their moduli are $r$ and $r^{-5}$. Neither is crossed. Center ratios stay unchanged, and the regular source is holomorphic throughout this deformation. No deformation of a retained coordinate is made. In particular, poles between retained particles are preserved.

After writing $v=r^{-2}z$, define the one-body insertion

$$
B(z)=\prod_{i=1}^kH_A(r^2u_i/z),\quad |z|=1,
\qquad b_0=\int B\,d\mu,\quad
K=\|B\|_\infty,\quad\epsilon=\|B-1\|_1.
\tag{3}
$$

All estimates below are uniform in the $u_i$. From the scalar and regular estimates in equations (21)--(24) of the linked note,

$$
K\le e^{32k\delta},\qquad
\epsilon\le k e^{32(k-1)\delta}
\left[3\delta\log(8/\delta)+\frac{e^{30\delta}-1}{A}\right].
\tag{4}
$$

The leading logarithmic constant is three. Indeed $H_A=\mathcal S_Ae^{\mathcal L_A}$ on the centered circle, so

$$
\|H_A-1\|_1
\le\|\mathcal S_A-1\|_1+
\|\mathcal S_A\|_\infty(e^{\|\mathcal L_A\|_\infty}-1)
\le3\delta\log(8/\delta)+A^{-1}(e^{30\delta}-1).
\tag{5}
$$

## Canonical cycle estimate

The normalized scalar center measure has density proportional to

$$
\prod_{i<j}S_A(z_i/z_j),\qquad
S_A(x)=\frac{(1-x)(1-x^{-1})}{(1-Ax)(1-A/x)}\ge0
\quad (|x|=1).
\tag{6}
$$

Let $D_Ae_n=A^ne_n$ on the nonnegative Hardy modes and let $T_B$ be the Toeplitz operator with symbol $B$. The Cauchy determinant and Andreief integration give the exact canonical insertion

$$
\mathcal E_M(B)
:={\mathbb E}_{A,M}\prod_{j=1}^MB(z_j)
=\frac{[s^M]\det(1+sD_AT_B)}{[s^M]\det(1+sD_A)}.
\tag{7}
$$

Set $\tau_l(B)=\operatorname{Tr}[(D_AT_B)^l]$. Since $\|T_B\|\le K$ and $\|D_A\|_1=\delta^{-1}$,

$$
\tau_1(B)=\frac{b_0}{\delta},\qquad
|\tau_l(B)|\le\frac{K^l}{\delta}.
\tag{8}
$$

The second trace has a stronger perturbation estimate. The kernel product in its double integral is $|1-Az/w|^{-2}$, hence

$$
|\tau_2(B)-\tau_2(1)|
\le\frac{(K+1)\epsilon}{1-A^2},\qquad
\tau_2(1)=\frac1{1-A^2}.
\tag{9}
$$

The following estimate retains complex $B$. If $K$ is bounded, $|b_0|$ is bounded away from zero, $M^2\delta$ is bounded, and $M\delta\to0$, then

$$
[s^M]\det(1+sD_AT_B)
=\frac{\tau_1(B)^M}{M!}
\exp\!\left[-\frac{M(M-1)\tau_2(B)}{2\tau_1(B)^2}\right]
\bigl[1+O(M^3\delta^2)\bigr].
\tag{10}
$$

The constants depend only on the indicated bounds, not on the spectator positions. To prove this, use the exact permutation-cycle expansion and normalize by $\tau_1^M/M!$. A collection with $n_l$ cycles of length $l\ge2$ has weight

$$
(M)_{\sum l n_l}
\prod_{l\ge2}\frac1{n_l!}
\left[\frac{(-1)^{l-1}\tau_l}{l\tau_1^l}\right]^{n_l}.
\tag{11}
$$

Replacing the falling factorial by $M^{\sum l n_l}$ bounds the sum of absolute weights of cycles of length at least three by

$$
\exp[O(M^2\delta)]\left\{
\exp\!\left[\sum_{l\ge3}\frac1\delta
\frac{(M\delta K/|b_0|)^l}{l}\right]-1\right\}
=O(M^3\delta^2).
\tag{12}
$$

The remaining transpositions exponentiate with the displayed exponent in (10). Their disjointness error has the same order: for every $j$, with $(M)_{2j}=0$ when $2j>M$,

$$
0\le1-\frac{(M)_{2j}}{[M(M-1)]^j}
\le\frac{Cj(j-1)}M\qquad(M\ge2).
\tag{13}
$$

Summing this error against the exponential series gives $O(M^{-1}(M^2\delta)^2)=O(M^3\delta^2)$. The limiting transposition exponential has modulus bounded below, so the estimate is relative. Ranks zero and one satisfy (10) directly.

Divide (10) by its value at $B=1$. Equations (8)--(9), together with $|b_0-1|\le\epsilon$, give

$$
\mathcal E_M(B)
=b_0^M\exp\!\left[-\frac{M(M-1)\delta^2}{2}
\left(\frac{\tau_2(B)}{b_0^2}-\tau_2(1)\right)\right]
\bigl[1+O(M^3\delta^2)\bigr]
=b_0^M\bigl[1+O(M^2\delta\epsilon+M^3\delta^2)\bigr].
\tag{14}
$$

Thus the quadratic cycle contribution need not be small individually. Its difference from the uninserted scalar background is small; no positivity of $B$ was used.

## Uniform radial scaling

Fix $c>0$ and impose

$$
0<\delta N^2\le c,\qquad 5M+k\le N.
\tag{15}
$$

Then $\epsilon=O_c(\log N/N)$, $K=1+O_c(N^{-1})$, and (14) becomes

$$
\mathcal E_M(B)=b_0^M
\left[1+O_c\!\left(\frac{\log N}{N}\right)\right].
\tag{16}
$$

The mean is nonzero for sufficiently large $N$. More quantitatively, $Mk\le N^2/20$ and (4) imply

$$
M\epsilon\le\frac{3c}{10}\log N+O_c(1),\qquad
C_c^{-1}N^{-3c/10}\le|b_0|^M\le e^{8c/5}.
\tag{17}
$$

For the lower bound, use $\log|b_0|\ge\log(1-\epsilon)$ and $M\epsilon^2=o(1)$. Uniformity as $\delta N^2\downarrow0$ follows from boundedness of $x\log(8/x)$ on $0<x\le c$. The upper bound follows directly from $K^M$.

The full regular source of the complete background, including its diagonal in the $U(N)$ convention, is

$$
\mathcal R_{\mathrm{bg}}(z)
=\sum_{m\ge1}\frac{c_m}{m}V_mV_{-m},\qquad
V_m=\sum_{j=1}^Mz_j^m,
\qquad |\mathcal R_{\mathrm{bg}}|\le45\delta^2M^2.
\tag{18}
$$

Here $c_m$ is the exact two-string coefficient from equations (27)--(29) of the linked note. The common radial center shift cancels from $V_mV_{-m}$. Define the full normalized mixed background multiplier

$$
\widetilde{\mathcal E}_{M,k}(u)
={\mathbb E}_{A,M}\left[e^{\mathcal R_{\mathrm{bg}}(z)}
\prod_{j=1}^MB(z_j)\right].
\tag{19}
$$

The positive scalar measure gives the absolute estimate

$$
|\widetilde{\mathcal E}_{M,k}-\mathcal E_M(B)|
\le(e^{45\delta^2M^2}-1)K^M=O_c(N^{-2}).
\tag{20}
$$

Combining this with (16)--(17) proves the signed relative result

$$
\boxed{
\widetilde{\mathcal E}_{M,k}(u)=b_0(u)^M
\left[1+O_c\!\left(\frac{\log N}{N}
+N^{-2+3c/10}\right)\right],\qquad 0<c<\frac{20}{3}.}
\tag{21}
$$

It is uniform in all retained positions. In particular, the multiplier is nonzero for sufficiently large $N$. The benchmark choice $r=e^{-\beta/N^2}$ has $\delta N^2<5\beta=5\pi/\sqrt{15}<20/3$, so it lies in this range. The regular-source error there is $O(N^{-2+3\beta/2})$, whose exponent is negative. In the $SU(N)$ convention, retain the single rank-independent factor $e^{-G}$ described in equation (33) of the linked note. Internal residue constants and permutation factors remain separate.

## Remaining root-jet problem

Equation (21) removes a possible background source of quadratic growth in a growing retained rank: the integrated background has only polynomial loss, uniformly even when $k$ is proportional to $N$. It does not turn the remaining signed core into a positive integral. The nonzero factor $b_0(u)^M$ depends on the retained positions and cannot be extracted as a constant from their integral. Their mutual scalar pinches are still present.

The finite-rank reduction of each fixed root jet is already established in [hl-root.md](hl-root.md). To promote it to an estimate for all jet orders, one still needs control of the rank-$O(j)$ retained core and its differentiated insertions. A generic bound $e^{Cj^2}$ is not repaired by dividing by $j!$: the $j$th root of $e^{Cj^2}/j!$ diverges. The present argument supplies a radial real-$A$ theorem, not a bound on a complex disk around $A=1$ that could be used in Cauchy's derivative estimate. Thus neither the requested $N^{2j}$ coefficient bound nor a nonzero convergence radius for the complete cleared root-jet series follows from (21) alone.
