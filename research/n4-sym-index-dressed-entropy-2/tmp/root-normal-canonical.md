# Joint canonical root-normal flow

Date: 2026-10-28. Tenth analytic batch. Status: complete-source connected-pole factorization, an exactly evaluated order-\(N\) normal coefficient, an auxiliary marking that cancels an entire macroscopic normal band, and a common normal domain with a signed analytic remainder. **The source-averaged regular factor is not bounded at the gravitational pressure, and no new original-index equality density is established.** New derivations await independent review.

The full [entry](../ENTRY.md) and [ninth continuation](../output/ninth-continuation.md) were reread. The ninth [finite-density current](../work/finite-density-signed-current.md) and [canonical residual resummation](finite-density-residual-resummation.md) are inputs. The global scalar-chain identity is used only at old-unit commit fa83ee2114784bf15feb4deebdc192b9a7d71d37. No cache result, unpinned old-unit file, agent delegation, numerical scan, report edit, or commit is used.

## Result and normalization

Put
\[
\zeta=e^{2\pi i/5},\qquad
x=x(h)=\zeta(1+h)^{1/5},\qquad
h=x^5-1,
\qquad
\tau=N^2\log(x/\zeta)=\frac{N^2}{5}\log(1+h).
\tag{1}
\]
All four original fugacities remain independent, with \(q=xuv/p\). Let
\[
g_m=(1-x^m)h_m,\quad
G=\sum_{m\ge1}\frac{g_m}{m},\quad
P_N=(x;x)_Ne^{-G}x^{-N(N-1)/2}J_N.
\tag{2}
\]
Here \(J_N\) is the exact continued scalar Cauchy functional with its complete regular source. Thus \(P_N=D_N I_N\) with the original \(SU(N)\) normalization.

For a string of length \(5j\), insert a scalar weight \(c_j\); all other lengths keep weight one. This marking is performed in the exact global string sum, before any estimate. It is not an Adams modification of the physical source. Write \(J_N^{\mathbf c}\) and \(Q_N^{\mathbf c}\) for the resulting unnormalized and normalized currents. The original index corresponds to \(c_j=1\).

Define
\[
F_{\mathbf c}(z)
=\frac1{1+z}+B_{\mathbf c}(z^5),\qquad
B_{\mathbf c}(Y)=\sum_{j\ge1}(-Y)^j(c_j-1),
\]
\[
\beta_n(\mathbf c)=[z^n]\log F_{\mathbf c}(z),\qquad
A_{\mathbf c}(a)=
\sum_{j\ge1}\frac{\beta_{5j}(\mathbf c)}{j}a^{5j}.
\tag{3}
\]
Every expression is first read canonically through activity degree \(N\). The complete source has the factorization
\[
\boxed{
\sum_{n=0}^N a^nJ_n^{\mathbf c}(x)
=
\exp\!\left(\frac{A_{\mathbf c}(a)}h\right)
\mathscr R_{N,\mathbf c}(a,h)
\pmod{a^{N+1}},
}
\tag{4}
\]
where every coefficient of \(\mathscr R_{N,\mathbf c}\) is holomorphic at \(h=0\), with the entire physical source and its signed Gaussian average retained. This is not a factorization into independently estimated source blocks. The explicitly evaluated singular factor in (4) is source independent; the regular factor contains the full Hardy return and the unresolved signed pressure.

For the ninth marker \(c_j=w^j\), the critical value \(w=4/5\) gives
\[
\beta_5=0,\qquad \beta_{10}=-\frac7{25},\qquad
\beta_{15}=\frac{62}{125}.
\tag{5}
\]
Consequently, if \(M=\lfloor N/5\rfloor\),
\[
\boxed{\operatorname{ord}_{h=0}Q_N(w=4/5)\ge
M-\left\lfloor\frac N{10}\right\rfloor.}
\tag{6}
\]
This is a band of order \(N\) of complete signed normal coefficients, not a zeroth-jet identity. More sharply, for \(N=10L+s\), \(0\le s\le4\),
\[
\boxed{
[h^L]Q_{10L+s}(4/5;x(h))
=\left(-\frac72\right)^L\frac{(2L)!}{L!}\,
P_s(\zeta).
}
\tag{7}
\]
The entire source on the right has rank at most four. The algebraic conventions \(P_0=e^{-G(\zeta)}\) and \(P_1=1\) are retained. Equation (7) evaluates an actual macroscopic normal order; it does not evaluate the complete normal function at \(\tau=O(N)\).

## Canonical connected-pole derivation

Use the complete balanced Gaussian realization
\[
V_\xi(z)=
\exp\left[\sum_{m\ge1}\sqrt{g_m/m}
(\xi_mz^m+\overline{\xi_m}z^{-m})\right],
\quad
T_\xi=M_{V_\xi}D_x,\quad D_xf(z)=f(xz).
\tag{8}
\]
The same square root is used in both terms. Let \(P_-\) project onto the negative Fourier modes. The marked exact canonical determinant is
\[
\Xi_{N,\mathbf c}(a;\xi)
=\det\left[
I+\sum_{\ell=1}^N(-a)^\ell\omega_\ell
T_\xi^\ell P_-
\right]\pmod{a^{N+1}},
\quad
\omega_\ell=
\begin{cases}
c_{\ell/5},&5\mid\ell,\\
1,&5\nmid\ell.
\end{cases}
\tag{9}
\]
Its Gaussian average reproduces every original signed global string composition. Rank extraction occurs before any untruncated length sum.

Consider one logarithmic determinant word of total length \(n\le N\):
\[
\operatorname{Tr}
(T_\xi^{\ell_1}P_-\cdots T_\xi^{\ell_k}P_-),
\qquad \ell_1+\cdots+\ell_k=n.
\tag{10}
\]
Subtract \(\operatorname{Tr}(T_\xi^nP_-)\). The difference is a finite sum of terms containing crossings from negative to nonnegative Fourier modes and back. Those terms have trace-class analytic continuations through the root. A direct Fourier argument makes the regularity explicit. If a Fourier path crosses the boundary, its increments have total variation at least twice its range. The analytic Fourier coefficients of the one-body multipliers contribute \(e^{-a_0\sum|\Delta n_j|}\). Radial dilation contributes at most \(e^{n|\log(x/\zeta)|\max|n_j|}\). Choosing
\[
n|\log(x/\zeta)|<a_0/2
\tag{11}
\]
leaves an absolutely summable majorant for all translated boundary paths. The finite number of placements of the crossings changes only the constant. This continuation keeps both Hardy crossings; it does not move the projection through \(T_\xi\).

The uncompressed trace is exact on the exterior side:
\[
\operatorname{Tr}(T_\xi^nP_-)
=\frac{[z^0]V_{n,\xi}(z)}{x^n-1},
\qquad
V_{n,\xi}(z)=\prod_{j=0}^{n-1}V_\xi(x^jz).
\tag{12}
\]
For \(5\mid n\), the complete orbital potential vanishes at the root. Nonresonant modes have a factor \(S_n(\zeta^m)=0\); resonant modes have \(g_m(\zeta)=0\). More quantitatively, the nonresonant coefficients of \(\log V_{n,\xi}\) are \(O(h)\), and its resonant coefficients are \(O(\sqrt h)\). The constant Fourier coefficient of the linear potential is zero, so
\[
[z^0]V_{n,\xi}-1=O(h).
\tag{13}
\]
The conditional expression can be read on a local square-root cover; after Wick averaging, only integer powers of the physical activities remain. Equivalently, one can first prove the claim coefficientwise in the physical source and then use normal convergence.

It follows that the complete connected pole of (10) is exactly
\[
\frac1{x^n-1}\qquad(5\mid n),
\tag{14}
\]
with its determinant-word coefficient, independent of the source and the Gaussian field. For \(5\nmid n\), the denominator is nonzero at the root. Summing the logarithmic words gives the same pole coefficients as the source-free determinant
\[
\prod_{k\ge1}F_{\mathbf c}(a x^{-k}),\qquad
\log\Xi_{N,\mathbf c}^{(0)}
=\sum_{n=1}^N\frac{\beta_n(\mathbf c)a^n}{x^n-1}
\pmod{a^{N+1}}.
\tag{15}
\]
For \(n=5j\),
\[
\frac1{x^{5j}-1}
=\frac1{(1+h)^j-1}
=\frac1{jh}+\text{a function holomorphic at }h=0.
\tag{16}
\]
Equations (10)–(16) prove the conditional version of (4).

The full Gaussian average does not create a new pole. At fixed canonical rank, all words use total string length at most \(N\), within the common analytic source annulus. Their conditional bounds are at most a canonical combinatorial factor times \(e^{NY}\), where \(Y\) is a weighted sum of the Gaussian radii with summable weights. That exponential has a finite Gaussian moment, uniformly in a sufficiently small root disk. Finite-mode Wick expansion is analytic in the activities \(g_m\); dominated convergence restores every mode and integer-power holomorphy in \(h\). Thus \(\mathscr R_{N,\mathbf c}\) in (4) is the complete signed source-averaged regular factor.

## Evaluated critical normal coefficient

For \(c_j=w^j\),
\[
B_w(Y)=\frac{Y(1-w)}{(1+Y)(1+wY)}.
\tag{17}
\]
The entire resonant connected generating function can be evaluated without finding separate high derivatives:
\[
\prod_{r=0}^4F_w(\zeta^rz)
=\frac{(1+B_w(Y))^5+Y B_w(Y)^5}{1+Y},
\qquad Y=z^5,
\]
\[
\boxed{
A_w(a)=\frac15\int_0^{a^5}
\log\left[
\frac{(1+B_w(Y))^5+YB_w(Y)^5}{1+Y}
\right]\frac{dY}{Y}.
}
\tag{18}
\]
The integral is its formal analytic germ at zero. It evaluates the complete connected polar factor, while the regular factor in (4) remains.

Expanding the first three resonant coefficients gives
\[
\beta_5=\frac45-w,\qquad
\beta_{10}=\frac{w^2}{2}+w-\frac75,
\]
\[
\beta_{15}=-\frac1{15}
+(1-w^3)-(1-w)(w^2-1)+\frac{(1-w)^3}{3}.
\tag{19}
\]
At \(w=4/5\), (5) follows, and
\[
A_{4/5}(a)=-\frac7{50}a^{10}
+\frac{62}{375}a^{15}+O(a^{20}).
\tag{20}
\]
Every pole in the exponential of (4) now consumes at least ten units of canonical rank. This proves the pole-order bound \(\lfloor N/10\rfloor\) for \(J_N^{4/5}\), and hence (6).

For \(N=10L+s\), \(s<5\), the highest surviving pole uses exactly \(L\) copies of the first term in (20). Its remaining activity degree is \(s\), so its complete regular coefficient is \(J_s(\zeta)\), unaffected by the marker. With \(M=2L\),
\[
(x;x)_N
=5^M(-1)^MM!h^M
\prod_{j=1}^{s}(1-\zeta^j)[1+O_N(h)].
\tag{21}
\]
Also \(\zeta^{-N(N-1)/2}=\zeta^{-s(s-1)/2}\). Combining (20)–(21), the coefficient is
\[
25^L\frac{(2L)!}{L!}\left(-\frac7{50}\right)^LP_s(\zeta),
\]
which is exactly (7). Every lower normal coefficient vanishes. If \(N\bmod10\) is between five and nine, the same maximum-pole calculation has two terms: the residual degree below ten and one possible rank-fifteen pole. Both residual functions have bounded rank. No rank subsequence is discarded in the order bound (6).

## Cancellation of every resonant connected pole

The parent route supplies a stronger auxiliary marking. Let \(B_*(Y)\) be the analytic germ with \(B_*(0)=0\) solving
\[
\boxed{(1+B_*)^5+YB_*^5=1+Y.}
\tag{22}
\]
Write
\[
B_*(Y)=\sum_{j\ge1}(-Y)^j(c_j^*-1).
\tag{23}
\]
The first two weights are
\[
c_1^*=\frac45,\qquad c_2^*=\frac{23}{25}.
\tag{24}
\]
Equation (22) and the product identity in (18) imply
\[
\beta_{5j}(\mathbf c^*)=0\qquad(j\ge1).
\tag{25}
\]
Therefore the complete marked unnormalized current \(J_N^{\mathbf c^*}\) is holomorphic at the fifth root for every rank and every physical source. The normalized current has the exact macroscopic zero band
\[
\boxed{\operatorname{ord}_{h=0}Q_N^{\mathbf c^*}\ge
\lfloor N/5\rfloor.}
\tag{26}
\]
This is a cancellation statement about the entire signed marked assembly, including the Hardy correction, every physical mode, and all compositions. It does not identify the auxiliary marking with the original index.

There is a fixed activity domain for the marker weights. For \(|Y|\le1/8\), the map
\[
B\longmapsto(1+Y-YB^5)^{1/5}-1
\]
maps \(|B|\le1/16\) strictly into itself and is a contraction there, using the branch equal to one at the origin. Hence
\[
|[Y^j]B_*|\le 8^j/16.
\tag{27}
\]
These exponential coefficient bounds are sufficient for all canonical estimates; no assertion about an untruncated exterior grand determinant is needed.

## Joint marker and normal band

Interpolate to the actual unmarked current by
\[
c_j(\lambda)=1+(1-\lambda)(c_j^*-1).
\tag{28}
\]
Thus \(\lambda=0\) has the complete connected-pole cancellation, while \(\lambda=1\) is the original index. The canonical rank-\(N\) current \(Q_N^\lambda\) is a polynomial in \(\lambda\) of degree at most \(M=\lfloor N/5\rfloor\), because each marked string consumes at least five slots.

Its polar generator \(A_\lambda(a)\) vanishes at \(\lambda=0\). In particular,
\[
\beta_5(\lambda)=-\lambda/5.
\]
Factoring (4) and using that \((x;x)_N\) has order \(M\) proves
\[
\boxed{[\lambda^j h^k]Q_N^\lambda=0
\quad\text{whenever}\quad j+k<M.}
\tag{29}
\]
This is an exact joint triangular band of macroscopic width, with the complete signed remainder already assembled. Every normal jet below order \(M-j\) vanishes in the coefficient of \(\lambda^j\).

The original current is reconstructed exactly:
\[
P_N(x)=Q_N^{\lambda=1}(x)
=\sum_{j=0}^{M}[\lambda^j]Q_N^\lambda(x).
\tag{30}
\]
No limit is exchanged with this finite sum. On a fixed circle \(|\lambda|=R>1\), (27) implies
\[
|c_j(\lambda)|\le C_R\,8^j.
\]
The product of marker weights in any rank-\(N\) composition is consequently at most \(e^{O_R(N)}\). Thus passing to this common marker domain costs only \(O_R(N)\) in the logarithm of a complete absolute-current bound. Cauchy reconstruction of (30) adds only the factor \(\sum_{j=0}^M R^{-j}\le R/(R-1)\). It does not add a quadratic entropy cost.

The band (29) also states the remaining issue precisely. A normal coefficient of order \(k<M\) in the original current can receive contributions only from marker degrees \(j\ge M-k\). Recovering the principal part therefore needs macroscopic marker response. The low marker orders in (26) cannot be promoted to the unmarked value.

## Common normal domain and complete analytic remainder

There is a normal disk of order \(1/N\), rather than the exponentially thin collar of the ninth batch. Fix a compact strict transverse chamber and a sufficiently small constant \(a_0>0\). Choose \(c_0>0\) so that the physical one-body source is analytic on a gauge annulus wider than \(4c_0\), and set
\[
|h|\le c_0/N.
\tag{31}
\]
At the benchmark one may take \(c_0\le1/100\), after reserving a fixed source annulus. This disk contains no scalar root of order at most \(N\) other than \(\zeta\). Nonresonant phases retain the fixed fifth-root separation; for \(n=5j\),
\[
|(1+h)^j-1|\ge j|h|/2
\]
on its boundary, after decreasing the fixed \(c_0\) if needed.

The Fourier boundary-path argument (11) gives a common analytic continuation of the regular factor in (4) throughout (31). To make its size explicit, choose deterministic coefficients \(b_m\) such that on the enlarged source annulus
\[
|\log V_\xi(z)|\le Y,\qquad
Y=2\sum_{m\ge1}b_m|\xi_m|,\qquad
\sum_m b_m<\infty,\qquad\sum_m b_m^2<\infty.
\tag{32}
\]
They can be chosen uniformly in all transverse phases from the complete geometric bound on \(g_m\).

For each fixed \(|\lambda|\le R\), canonical activity coefficients of the conditional regular factor obey
\[
|[a^n]\mathcal R_{N,\lambda}(a,h;\xi)|
\le e^{nY+O_R(N\log(N+1))},\qquad n\le N.
\tag{33}
\]
One way to obtain (33) is to bound each connected boundary word by \(e^{nY}C^n\), each remaining scalar denominator on \(|h|=c_0/N\) by \(O(N)\), and the finite canonical exponential by its activity circle of radius \(O_R(N^{-1})\). The total activity degree is at most \(N\), so the conditional source cost is \(e^{NY}\), not a separate such factor at each normal derivative. Maximum modulus then restores the interior of the regular disk.

For standard circular Gaussians, the Rayleigh exponential bound gives
\[
\log\mathbb E e^{NY}
\le 2N\sum_m b_m\mathbb E|\xi_m|
+N^2\sum_m b_m^2.
\tag{34}
\]
The sums are finite on the reserved annulus. Thus the full signed source-averaged regular factor satisfies
\[
\boxed{
\sup_{\substack{|h|\le c_0/N\\|\lambda|\le R}}
|[a^n]\mathscr R_{N,\lambda}(a,h)|
\le e^{C_tN^2+O_{t,R}(N\log(N+1))},
\qquad n\le N,
}
\tag{35}
\]
for an explicit finite source constant obtained from (32)–(34). The constant is not shown to be below the gravitational allowance.

This is a common-domain bound for the complete signed analytic remainder, not a termwise normal-jet comparison. For every \(K\ge0\) and \(0<\theta<1\), its Taylor remainder on \(|h|\le\theta c_0/N\) is bounded by
\[
\boxed{
e^{C_tN^2+O_{t,R}(N\log(N+1))}
\frac{\theta^{K+1}}{1-\theta}.}
\tag{36}
\]
Each normal coefficient separately costs at most \((N/c_0)^K\) times the same common bound. Through \(K=O(N)\), that additional logarithmic cost is \(O(N\log N)\), with no artificial \(O(K^2)\) loss. In terms of (1), this domain includes \(|\tau|\le cN\) for a fixed \(c>0\).

Three costs must remain distinct:

* The common marker reconstruction has logarithmic cost \(O_R(N)\).
* Resolving individual normal coefficients through order \(O(N)\) adds \(O(N\log N)\); a single normal contour can instead extract their entire principal-part combination.
* The Gaussian-averaged regular-factor bound in (35) still has the potentially quadratic base \(C_tN^2\).

The first two statements do not remove the third. At \(h\asymp N^{-2}\), (35) remains too large to evaluate the original pressure. The geometric remainder estimate (36) is exact but does not by itself make a truncation at \(K=O(N)\) exponentially small relative to the desired entropy.

## Remaining regular-factor problem

The connected polar generator (18), the macroscopic coefficient (7), and the joint band (29) give direct control beyond root values and exponentially thin collars. They retain the actual canonical rank, every source mode, the Fourier projection, all scalar-root orders, and the original SU factor.

The unresolved object is now the common analytic factor \(\mathscr R_{N,\lambda}\) at \(h\sim N^{-2}\), with macroscopic marker response required by (29). The positive closed-packet process of the companion route can represent part of this factor, but its scalar contact expectation against the residual signed current is not replaced by one in (4).

No below-gravity regular-factor bound, matching signed lower estimate, complete benchmark coefficient asymptotic, or new original-index equality region follows. The current work supplies an exact order-\(N\) normal cancellation theorem and a normal domain large enough for the original principal-part extraction, while exposing the quadratic source norm that still must be evaluated.
