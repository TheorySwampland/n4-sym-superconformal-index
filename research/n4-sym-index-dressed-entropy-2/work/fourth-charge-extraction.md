# Canonical scalar kernel and the remaining signed extraction

Date: 2026-10-28. Fifteenth analytic batch, starting at `e8f2f40`. **The full fourth-charge rate remains unresolved.** The new work evaluates the complete positive scalar coefficient at every positive scalar-charge density, proves that a natural family of complete source-weighted occupation-hole currents has exactly the original coefficient pressure, and retains the entire scalar-root and polynomial forcing in an exact recurrence. A proposed sign closure fails for the actual source, and a nonzero resonant source datum survives at target charges. No new original entropy ceiling, lower rate, or equality is claimed. New derivations await independent review.

The full [entry](../ENTRY.md) and [fifteenth coordination](../tmp/fifteenth-coordination.md) were read. The route's new companions are [scalar coefficient geometry](scalar-coefficient-geometry.md), [complete scalar conditioning](scalar-charge-thermal.md), and [the signed recurrence](scalar-charge-recurrence.md). The Markdown style skill is applied. One exact finite-rank symbolic calculation tested a new sign mechanism; no parameter scan, unchanged-proof rerun, shared-report edit, or commit was performed.

## Result at the actual scalar-charge scale

Keep

\[
n=N^2,\qquad b=\frac{544}{3375},\qquad
\alpha_\star=(1,b,b,0),\qquad
S_\star=\frac{8\pi\sqrt2}{75}.
\tag{1}
\]

The earlier signed amplitude at \(x=1-N^{-12}\) and the ordinary zero rate of the whole unit-root principal part are unchanged inputs from [scalar-convolution-cancellation.md](scalar-convolution-cancellation.md). They sum over scalar charges and do not give the requested coefficient near \(A=N^2\).

The first new theorem is an actual scalar **coefficient** asymptotic. Let \(\rho\) be a probability density on the circle with bounded density and \(\rho_1\ne0\), where

\[
\rho_m=\int e^{im\theta}\,d\rho(\theta),\qquad
\mathcal E(\rho)=\sum_{m\ge1}\frac{|\rho_m|^2}{m},\qquad
\mathcal A_c(\rho)=\sum_{m\ge1}|\rho_m|^2.
\tag{2}
\]

Choose its rank-\(N\) quantile eigenangles and allow each angle to vary in a box of width \(N^{-3}\). For the complete scalar kernel, uniformly on this box and on every compact positive interval of \(K/n\),

\[
\boxed{
\frac1n\log h_K[U\otimes U^{-1}]
=\Phi_{K/n}(\rho)+o(1),\qquad
\Phi_a(\rho)=\inf_{0<r\le1}
\left\{-a\log r+\sum_{m\ge1}\frac{r^m|\rho_m|^2}{m}\right\}.
}
\tag{3}
\]

Every integer coefficient and every scalar mode is included. For \(a<\mathcal A_c\), the minimizer is the unique \(r_a<1\) satisfying \(\sum_mr_a^m|\rho_m|^2=a\). For \(a\ge\mathcal A_c\),

\[
\boxed{\Phi_a(\rho)=\mathcal E(\rho).}
\tag{4}
\]

The Haar cost of the same box is \(\mathcal E(\rho)\). Since the scalar normalization \(p_N(K)=\int h_K[U\otimes U^{-1}]dU\) has logarithm \(O(N)\) for \(K=O(n)\), the actual energy-conditioned scalar measure

\[
d\nu_{N,K}(U)=\frac{h_K[U\otimes U^{-1}]}{p_N(K)}\,dU
\tag{5}
\]

has box-mass rate \(\Phi_{K/n}-\mathcal E\). Thus (4) identifies a complete range with **zero quadratic gauge-density cost after the scalar coefficient has been extracted**. This is a statement about the positive scalar kernel, not about the signed physical insertion that remains attached to it.

The second theorem concerns an actual complete signed current. In every scalar kernel, project onto partitions whose bottom row is at least \(\ell\), equivalently onto an empty interval of \(\ell\) levels at the fermion wall. After summing every physical source layer,

\[
\boxed{
c_N^{\mathrm{hole},\ell}(A,B,C,D)
=c_N(A-N\ell,B,C,D).
}
\tag{6}
\]

For every sequence of nonnegative integers \(\ell_N=o(N)\), this complete hole current has exactly the original lower and upper local-window pressures and every fixed-strength full Gaussian pressure. Such a hole sector is not a smaller-rate complementary current. The complete occupied-bottom current is the difference

\[
c_N^{\mathrm{occupied}}(A,B,C,D)
=c_N(A,B,C,D)-c_N(A-N,B,C,D),
\tag{7}
\]

whose own rate has not been evaluated.

## Complete canonical current

Retain the original physical balance, every mode, and the SU subtraction:

\[
q=xuv/p,\qquad f_m=x^m+g_m,\qquad
g_m=(1-x^m)\left[1-
\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}\right],
\]
\[
\chi_m(U)=|\operatorname{Tr}U^m|^2-1.
\tag{8}
\]

For a supported transverse charge \(\beta=(B,C,D)\), put

\[
H=B+C+D,\qquad M=H+\min(B,C),
\]
\[
Q_{N;\beta}(U;x)
=(1-x)[u^Bv^Cp^D]
\exp\!\left[\sum_{m\ge1}\frac{g_m}{m}\chi_m(U)\right]
=\sum_{j=0}^{M+1}Q_{N;\beta,j}(U)x^j.
\tag{9}
\]

The established sharp degree theorem is an input. It gives the exact original coefficient

\[
\boxed{
c_N(A,\beta)
=\int_{U(N)}\sum_{j=0}^{M+1}
Q_{N;\beta,j}(U)h_{A-j}[U\otimes U^{-1}]\,dU.
}
\tag{10}
\]

Set \(h_K=0\) for \(K<0\). Equation (10) retains the entire scalar convolution, with its common gauge variable and all lower scalar layers. When \(H<n\), it is also exactly the coefficient of the complete scalar determinant-pole packet; the entire assigned outer current is absent after the complete transverse extraction. The frozen derivative background and repeated poles have already been included in this identity. This operation is not a physical phase mask.

At \((B,C,D)=(L,L,0)\), every scalar index in (10) lies in

\[
A-3L-1\le K\le A,
\qquad
\frac Kn\in
\left[\frac{581}{1125}+o(1),1+o(1)\right]
\tag{11}
\]

at the target. These are positive macroscopic scalar energies. They are not the dilute scalar-energy distribution sampled by \(x=1-N^{-12}\).

For clarity, the full fourth extraction can also be written as one exact signed conditional expectation. Use

\[
d\mu_{N,r}(U,\lambda)
=\frac{r^{|\lambda|}|s_\lambda(U)|^2}{Z_N^U(r)}\,dU,
\qquad \ell(\lambda)\le N,\qquad
Z_N^U(r)=\prod_{j=1}^N(1-r^j)^{-1}.
\tag{12}
\]

Then

\[
\boxed{
c_N(A,\beta)
=Z_N^U(r)r^{-A}
\mathbb E_{\mu_{N,r}}\!\left[
r^{A-|\lambda|}Q_{N;\beta,A-|\lambda|}(U)
\mathbf1_{\{0\le A-|\lambda|\le M+1\}}
\right].
}
\tag{13}
\]

At \(r=e^{-s/N}\) with fixed \(s>0\), its normalizer has logarithm \(O(N)\). The scalar energy has mean of order \(N^2\) and variance of order \(N^3\). Formula (13) therefore uses the appropriate scalar scale, but its signed energy/source correlation is still the quantity requiring estimation. Replacing it by the unconditioned scalar sum would undo the fourth extraction.

## Why the scalar coefficient theorem includes every charge

The [geometry companion](scalar-coefficient-geometry.md) proves (3) directly from the full positive series

\[
\sum_{K\ge0}h_K[U\otimes U^{-1}]x^K
=\exp\!\left[\sum_{m\ge1}
\frac{|\operatorname{Tr}U^m|^2}{m}x^m\right].
\tag{14}
\]

Its Cauchy upper bound is the variational expression in (3). The lower bound needs an actual mechanism for filling the scalar charge; a fixed-mode saddle alone would leave that obligation open.

For the quantile configurations, Fejér positivity supplies an actual finite-rank mode

\[
N^{1/3}<m_N\le C_\rho N+1,
\qquad |\operatorname{Tr}U^{m_N}|^2\ge c_\rho N.
\tag{15}
\]

The proof subtracts the low-mode mass from

\[
n+2\sum_{m=1}^{M}
\left(1-\frac m{M+1}\right)|\operatorname{Tr}U^m|^2
\ge N(M+1),
\]

and takes \(M=C_\rho N\) with \(C_\rho>1+2\mathcal A_c\). The quantile error controls all modes through \(N^{1/3}\), uniformly in the box.

Choose a finite scalar head at a trial tilt \(r\) whose energy is strictly below \(K/n\). Its optimal positive occupation counts supply the corresponding truncated variational rate. The mode (15) supplies **all remaining scalar charge** with factorial cost at most

\[
O(N^{5/3}\log N)=o(n).
\tag{16}
\]

Changing the mode-one occupation by at most \(m_N/2=O(N)\) fixes every remaining residue class, at another subquadratic cost; \(\rho_1\ne0\) makes that head occupation of order \(n\). Every other scalar factor can be kept at its positive constant term. Hence the unused-mode complement cannot cancel the constructed lower contribution.

Only after taking the all-integer-rank limit does the finite head increase and the tilt approach its minimizer. This proves the complete coefficient theorem, including the boundary case \(a=\mathcal A_c\). Compactness and continuity of \(\Phi_a\) make it uniform over all integers \(K\) in any compact positive energy interval. The argument uses positivity of the scalar kernel alone; it makes no analogous sign assertion for \(Q\).

## One gauge density survives every scalar layer in the target window

A concrete consequence applies to the **whole original four-charge window**, not only to its balanced center. Choose the bounded Poisson-kernel density

\[
d\rho_\tau(\theta)
=\frac{1-\tau^2}{2\pi(1-2\tau\cos\theta+\tau^2)}d\theta,
\qquad \tau=\frac1{\sqrt3}.
\tag{17}
\]

Its Fourier moments and the two scalar quantities are

\[
(\rho_\tau)_m=3^{-m/2},\qquad
\mathcal A_c(\rho_\tau)=\frac12,\qquad
\mathcal E(\rho_\tau)=\log\frac32.
\tag{18}
\]

Take the fixed original window \(\varepsilon=1/1000\) about \(\alpha_\star\). For every supported charge in it, (9) gives

\[
\frac{A-M-1}{n}
\ge1-3b-5\varepsilon-\frac1n
=\frac{4603}{9000}-\frac1n,
\qquad
\frac An\le\frac{1001}{1000}.
\tag{19}
\]

Consequently **every** scalar index in the complete convolution lies eventually in

\[
\frac Kn\in\left[\frac{51}{100},\frac{1001}{1000}\right]
\subset(\mathcal A_c(\rho_\tau),\infty).
\tag{20}
\]

Let \(\mathcal B_N\) be one quantile box for (17). Equations (3)–(5) now give, uniformly over all such charges and all their scalar layers,

\[
\boxed{
\frac1n\log h_K[U\otimes U^{-1}]
\longrightarrow\log\frac32
\quad(U\in\mathcal B_N),
\qquad
\frac1n\log\nu_{N,K}(\mathcal B_N)\longrightarrow0.
}
\tag{21}
\]

The complete canonical scalar coefficient cancels this density's Haar cost at every one of the required energies. Thus a scalar-energy constraint cannot discard this particular gauge family from the missing signed extraction. Its first-moment square is \(1/3\), and every higher moment in (18) remains.

This is a positive scalar-kernel statement. It does not assert that the sum of the signed \(Q_j\) is large on \(\mathcal B_N\), or that this box can be separated from its gauge complement in the original index. The coordinated neutral Gram route uses the general scalar-density theorem only inside its already specified positive Gram calculation.

## Complete occupation-hole current

The exact character identity is

\[
h_K[U\otimes U^{-1}]
=\sum_{\substack{\lambda\vdash K\\\ell(\lambda)\le N}}
|s_\lambda(U)|^2.
\tag{22}
\]

The bottom fermion level is \(G=\lambda_N\). For every integer \(\ell\ge0\), subtracting the rectangle \((\ell^N)\) is a bijection on the event \(G\ge\ell\), and

\[
s_{\mu+(\ell^N)}(U)=(\det U)^\ell s_\mu(U).
\]

Hence, pointwise on the entire original gauge group,

\[
\boxed{
\sum_{\substack{\lambda\vdash K\\\lambda_N\ge\ell}}
|s_\lambda(U)|^2=h_{K-N\ell}[U\otimes U^{-1}].
}
\tag{23}
\]

Inserting (23) into every term of (10), before the sum or a modulus, proves (6) for arbitrary transverse charges. In generating-function form,

\[
I_N^{\mathrm{hole},\ell}=x^{N\ell}I_N,
\qquad I_N^{\mathrm{occupied}}=(1-x^N)I_N.
\tag{24}
\]

The operator form uses the simultaneous level shift \(V_\ell=(S^\ell)^{\wedge N}\). For the whole normal-ordered conditional source \(O=e^Be^A\), creation shifts commute with \(V_\ell\), and the corresponding coanalytic shifts commute with \(V_\ell^*\). Therefore \(V_\ell^*OV_\ell=O\), giving

\[
\operatorname{Tr}\left[x^{\mathcal E_N}
\mathbf1_{\{G\ge\ell\}}O\right]
=x^{N\ell}\operatorname{Tr}\left[x^{\mathcal E_N}O\right].
\tag{25}
\]

Canonical rank is already fixed here. The complete physical Gaussian average and the SU factor remain on both sides. This compression identity is restricted to the whole normal-ordered source; an interspersed contact operator or a product of several Toeplitz factors need not obey it.

For the original Gaussian norm, the exact coefficient translation gives

\[
\|c_N^{\mathrm{hole},\ell_N}\|_{\kappa,\alpha}
=\|c_N\|_{\kappa,\alpha-(\ell_N/N)e_1}.
\tag{26}
\]

If \(\ell_N=o(N)\), fixed local windows are squeezed between windows whose radii differ by \(o(1)\). This preserves both prescribed rank-then-window limits. For (26), the established complete coefficient bound \(|c_N(a)|\le e^{Cn+\Lambda\cdot a}\) controls every Gaussian tail uniformly on compact center sets. Inside a sufficiently large fixed intensive ball, the logarithmic weight change is at most

\[
4\kappa R N\ell_N+2\kappa\ell_N^2=o(n).
\tag{27}
\]

The tails can be made exponentially smaller than the added one, or than the vacuum lower bound for the ordinary norm. Thus all fixed-strength Gaussian upper and lower pressures agree. No regularity of the unknown entropy function is assumed.

The unweighted probability supplies a separate scale comparison. If \(K/n\to a>0\) and \(s(a)\) solves

\[
a=\int_0^1\frac{y}{e^{s(a)y}-1}\,dy,
\]

then, for fixed \(\ell\),

\[
\mathbb P_{N,K}(G\ge\ell)
=\frac{p_N(K-N\ell)}{p_N(K)}
=e^{-s(K/n)\ell}\bigl(1+O(N^{-1/2})\bigr).
\tag{28}
\]

The [thermal companion](scalar-charge-thermal.md) proves this uniformly over all indices in (11), using a complete-circle local estimate for the independent geometric partition modes. Both bottom occupancy and a fixed-depth hole have nonzero limiting probability. The deep normal regime \(x=1-N^{-12}\), where bottom occupancy is of order \(N^{-11}\), has a different limit. Equation (28) is never factored out of the signed source; the exact weighted statement is (6).

## The physical finite differences remain signed

The coordinated [complete transverse-period transform](poisson-hook-period.md), recorded in [signed-inner-period.md](signed-inner-period.md), makes the actual coefficient differences explicit. It uses a finite polynomial \(\mathcal P_\beta(\mathbf J;x)\) of weighted degree at most \(H\), assigning weight \(m\) to \(J_m\). Write its Newton coefficients as

\[
(\Delta^{\mathbf r}\mathcal P_\beta)(0;x)
=\sum_{k=0}^{\min(B,C)}d_{\mathbf r,k}x^k,
\qquad d_{\mathbf r,k}\in\mathbb Z,
\qquad \sum_mmr_m\le H.
\tag{29}
\]

Let \(\nabla_mh_K=h_K-h_{K-m}\),
\(\chi_{\mathbf r}=\prod_m\chi_m^{r_m}\), and
\(z_{\mathbf r}=\prod_m m^{r_m}r_m!\). Its exact original fourth-charge formula can be written in the positive scalar-kernel convention used here as

\[
\boxed{
c_N(A,\beta)
=\sum_{\substack{\mathbf r:\,\sum_mmr_m\le H\\
0\le k\le\min(B,C)}}
\frac{(-1)^{|\mathbf r|}d_{\mathbf r,k}}{z_{\mathbf r}}
\int_{U(N)}\chi_{\mathbf r}(U)
\left(\nabla_1\prod_m\nabla_m^{r_m}h\right)_{A-k}(U)\,dU.
}
\tag{30}
\]

The additional \(\nabla_1\) is exactly the original scalar SU factor: the pure-adjoint scalar character is \(h_A-h_{A-1}\). Every mode, Newton order, scalar shift, and source sign occurs in (30). There is no scalar contour crossing or source-order approximation.

Formula (30) identifies what the new positive theorem does and does not control. It evaluates every individual positive kernel appearing after expansion of the differences. It does not evaluate differences of macroscopic order or their complete signed source sum. On the explicit density (17), all the kernels in (30) can have the same leading rate \(\log(3/2)\); their leading rates alone therefore say nothing about the cancellations in those differences.

## Entire root packet and polynomial forcing

The [recurrence companion](scalar-charge-recurrence.md) keeps

\[
F_{N;\beta}(x)=[u^Bv^Cp^D]I_N
=\frac{B_{N;\beta}(x)}{D_N(x)},\qquad
D_N(x)=\prod_{j=2}^N(1-x^j),
\]
\[
B_{N;\beta}(x)=\sum_{j=0}^{K}b_jx^j,\qquad
K\le NH+\min(B,C),\qquad
\sigma_N=\deg D_N=\frac{N(N+1)}2-1.
\tag{31}
\]

Use \(p_N^{\mathrm{SU}}(k)=[x^k]D_N^{-1}\), zero for negative \(k\). If \(F=Q+T\), where \(Q\) is its complete polynomial quotient and \(T\) is the sum of **all** scalar-root principal parts, then

\[
\boxed{
c_N(A,\beta)=\sum_{j\le A}b_jp_N^{\mathrm{SU}}(A-j),
}
\]
\[
\boxed{
[x^A]Q=(-1)^{N-1}
\sum_{j\ge A+\sigma_N}b_jp_N^{\mathrm{SU}}(j-A-\sigma_N),
\qquad
[x^A]T=c_N(A,\beta)-[x^A]Q.
}
\tag{32}
\]

These are coherent identities for the complete root packet and its complete polynomial complement. The partition kernels cost at most \(e^{O(N^{3/2})}\) throughout the actual forcing range \(K=O(N^3)\). That bound does not estimate either signed numerator sum in (32). The target \(A=O(N^2)\) lies before the numerator forcing ends.

The direct sign-based attempt is false for the actual completed source. Two exact examples are

\[
F_{3;1,1,0}(x)=\frac{1-2x^4-x^5}{1-x^3},
\tag{33}
\]

whose eventual residue-class values are \(1,-2,-1\), and

\[
F_{2;2,2,0}(x)
=23-21x+14x^2-2x^3-x^5-3x^6-x^8
-\frac{22}{1+x}.
\tag{34}
\]

In (34), \(c_7=22\), \(c_8=-23\), and \(c_A=22(-1)^{A+1}\) for \(A\ge9\). Thus signs remain mixed beyond the intrinsic degree \(3L\), and the polynomial quotient can still change coefficients there. A real scalar amplitude cannot be transferred to the fourth coefficient by assuming a fixed tail sign.

There is also an explicit surviving diagonal datum in the proposed Casimir recursion. Mark the complete regular exponent by \(f_m(z)=x^m+zg_m\), keeping the physical endpoint \(z=1\). For every sufficiently large prime \(P\), set

\[
L=544P,\qquad A=3375P,\qquad
N=\left\lceil\sqrt{3375P}\right\rceil.
\]

The companion proves, after the entire divisor-mode and occupation sums,

\[
\boxed{
[x^Au^Lv^Lp^0]D_N(x)[z]I_N(z)=\frac2P\ne0.
}
\tag{35}
\]

The charges converge to \(\alpha_\star\) and satisfy \(2L<n\). This is a complete first-insertion-order **resonant trace datum**, not a nonzero resonant Ward right-hand side. The latter must vanish in the equal-eigenvalue block. It shows that off-resonant Casimir inversion does not set the target trace forcing to zero after the scalar difference. Its own pressure is zero, the ranks form a subsequence, and every higher insertion order remains; it gives no original lower rate.

## Parity-preserving interface

The independently constructed [derived Casimir fibres](parity-first-descent.md) agree with the occupation filter at the level of complete currents. Write

\[
\mathcal E_N=I_N-\mathcal A_N^{\mathrm{Cart}},
\qquad
B_j(x)=1+x+\cdots+x^{j-1}.
\]

The whole Cartan array has zero original pressure. The actual relative derived fibres retain every internal Euler sign and every specialization Tor, and obey

\[
\mathcal F_{N,N}=B_N(x)\mathcal E_N,
\qquad
\mathcal F_{N-1,N}=B_{N-1}(x)\mathcal E_N,
\qquad
\mathcal E_N=\mathcal F_{N,N}-x\mathcal F_{N-1,N}.
\tag{36}
\]

Their **joint** four-charge norm preserves the original pressure: the forward filters have only \(O(N)\) shifts and the inverse has one shift. In particular,

\[
(1-x^N)I_N
=(1-x)\mathcal F_{N,N}
+(1-x^N)\mathcal A_N^{\mathrm{Cart}}.
\tag{37}
\]

Equation (37) identifies the occupied-bottom difference with a signed derived fibre, up to a complete zero-pressure error. It does not prove that this one difference has the original rate. The finite inverse belongs to the adjacent fibre pair, and its internal signed growth at the target is still unknown.

## Remaining fourth-charge estimate

The positive scalar extraction is now evaluated at its actual \(N^2\) coefficient scale, including every high mode and every charge residue. The complete signed hole current is also identified exactly, with its original local and full Gaussian pressures preserved. The scalar-phase and polynomial complements remain assembled in (10), (30), and (32); none has been assigned zero pressure without control.

The unresolved quantity is the complete signed correlation in (13), equivalently the full finite-difference pairing (30), or the actual derived-fibre pair in (36). The new kernel rate is flat across every required layer for the explicit density (17). To use that rate in the index, a further argument must therefore control the relative scalar differences and the source signs, not merely the leading exponential size of each positive kernel.

No signed full fourth-charge asymptotic, new complete upper bound, original lower rate, or counterexample follows from this batch. The current complete Gaussian ceiling below \(733/1000\) still exceeds \(S_\star\). The most direct next target is a uniform estimate of the macroscopic Adams-mode finite differences in (30), retaining their full source-weighted gauge sum or the equivalent parity-preserving fibre current.
