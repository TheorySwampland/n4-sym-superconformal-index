# Signed completion of the closed fifth-root string

Date: 2026-10-28. Ninth analytic batch. Status: **an evaluated complete signed string resummation at the zeroth scalar normal jet**, with a quantitative exponentially thin exterior version; no new original-index entropy density. The derivation awaits independent review. The complete unit entry and current report were reread. All old-unit inputs were accessed only at `fa83ee2114784bf15feb4deebdc192b9a7d71d37`; no unpinned old-unit or cache input is used.

The new calculation sums every string whose length is divisible by five, including every composition of those lengths, before estimating the remaining current. Their balanced center measure has one common sign and an explicitly evaluated positive coarse normalization. The actual full-source result is

\[
\boxed{
\mathscr P_{5n+s}(w;\zeta,u,v,p)
=(5w-4)^n P_s(\zeta,u,v,p),
\quad 0\le s<5,
\quad \zeta=e^{-2\pi i/5}.
}
\tag{1}
\]

Here \(w\) marks the **total length divided by five of whole strings whose lengths are divisible by five**. It does not mark the residual slot count, the number of strings, or the regular-source insertion number. At \(w=1\), \(\mathscr P_N\) is the scalar-normalized original index. At \(w=0\), it is the complete normalized exterior current with no string length divisible by five. In particular,

\[
\boxed{
H_{5n+s}(\zeta,u,v,p)=(-4)^nP_s(\zeta,u,v,p).
}
\tag{2}
\]

All physical source modes, all other string lengths, and all three independent transverse fugacities remain in (1)–(2). For \(n>0\), the marked current has an exact zero of order at least \(n\) at \(w=4/5\). This is a signed cancellation of complete source integrals, not a bound obtained by taking their moduli.

The restriction to the zeroth scalar normal jet is essential. The original scalar principal part requires normal jets through order \(\lfloor N/5\rfloor-1\), together with the polynomial and other-root contributions. Neither (1) nor its thin exterior extension below supplies those jets.

## Normalization and current

Keep the original independent variables \((x,u,v,p)\), set \(q=xuv/p\), and write

\[
f_m=x^m+g_m,
\qquad
g_m=(1-x^m)h_m,
\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\quad G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{3}
\]

The complete regular source on an eigenvalue configuration \(U\) is

\[
R_N(x;U)=\sum_{m\ge1}\frac{g_m(x)}m p_m(U)p_{-m}(U).
\]

For every algebraic rank, including zero, use

\[
D_r(x)=\frac{(x;x)_r}{1-x},
\qquad
P_r=(x;x)_r e^{-G}I_r^U=D_r I_r^{SU}.
\tag{4}
\]

Thus \(D_0=(1-x)^{-1}\), \(I_0^{SU}=(1-x)e^{-G}\), and \(P_0=e^{-G}\). For physical rank \(r\ge2\), (4) is exactly the prescribed SU normalization. In particular, no decoupled U(1) coefficient is substituted for the target.

The pinned [global string continuation](../../n4-sym-index-dressed-entropy/work/scalar-chain-continuation.md) gives

\[
I_N^{SU,\mathrm{ac}}
=(1-x)e^{-G}x^{-b_N}
\sum_{\lambda\vdash N}
\frac{(-1)^{N-\ell(\lambda)}}{\prod_jm_j(\lambda)!}
\oint\det\left[\frac1{1-x^{\lambda_a}v_a/v_b}\right]
e^{R_N(x;\mathcal O_\lambda(x,v))}
\prod_a\frac{dv_a}{2\pi i v_a},
\tag{5}
\]

where \(b_N=N(N-1)/2\) and a string of length \(L\) contains \(v,xv,\ldots,x^{L-1}v\). This is applied before selecting a family or making a gauge-region restriction.

Let \(I_r^{\mathrm{head}}\) be the exact subcurrent of (5) containing every partition of \(r\) whose parts are not divisible by five, with its original signs, source, and normalization. Define \(H_r=D_rI_r^{\mathrm{head}}\). At rank zero, \(H_0=P_0=e^{-G}\). Multiplying each term of (5) by

\[
w^{K(\lambda)},\qquad
K(\lambda)=\sum_{5\mid L}\frac{L}{5}m_L(\lambda),
\tag{6}
\]

and then by \(D_N\) defines \(\mathscr P_N(w;x,u,v,p)\). For fixed rank this is a polynomial in \(w\) of degree at most \(\lfloor N/5\rfloor\). Its physical source is never truncated.

## A legal balanced center contour

Initially take

\[
x=\zeta e^\delta,\qquad \delta>0,\qquad \delta N<c,
\tag{7}
\]

with \(c\) smaller than a fixed transverse analytic margin. A local logarithm of \(x\) is fixed. For every string simultaneously, deform

\[
v_a=x^{-t(\lambda_a-1)/2}z_a,
\qquad |z_a|=1,
\qquad 0\le t\le1.
\tag{8}
\]

No scalar pole is crossed: the modulus in the \((a,b)\) denominator is

\[
|x|^{(1-t/2)\lambda_a+(t/2)\lambda_b}>1.
\]

The string members remain in the original allowed annulus, now with smaller maximal radial displacement. The complete regular source therefore stays holomorphic throughout this deformation. At the endpoint the strings are

\[
\{x^{j-(L-1)/2}z:0\le j<L\},
\]

and the weighted scalar matrix is

\[
K^{\rm bal}_{ab}
=\frac1{1-x^{(\lambda_a+\lambda_b)/2}z_a/z_b}.
\tag{9}
\]

All original contact factors are still present in (9). This is a deformation of closed center tori, not a continuation of restricted clump cells.

## Exact mixed scalar contact

Let \(L\) be divisible by five and let \(B\) be a residual string length, so \(5\nmid B\). The complete scalar pair product between these balanced strings is, by the pinned Cauchy product identity,

\[
\begin{aligned}
F_{L,B}(z)
={}&x^{-L(B-1)}
\frac{(1-x^{(B-L)/2}z)(1-x^{(B-L)/2}/z)}
{(1-x^{(L+B)/2}z)(1-x^{(L+B)/2}/z)}.
\end{aligned}
\tag{10}
\]

This includes both orientations of the original scalar pair interaction. Since \(x^L=e^{L\delta}>1\), the numerator and denominator parameters in each ratio have the same phase. Their positive moduli \(A=e^{(B-L)\delta/2}\), \(B'=e^{(L+B)\delta/2}\) obey \(B'>A\) and \(A+B'\ge2e^{B\delta/2}>2\). For every \(|z|=1\),

\[
|1-Ae^{i\theta}|\le|1-B'e^{i\theta}|.
\]

The remaining prefactor in (10) has modulus at most one and phase one. Therefore

\[
\boxed{|F_{L,B}(z)|\le1.}
\tag{11}
\]

This repairs the growth of the unbalanced contact. It does not replace that contact by one.

There is a uniform integral estimate, with constants depending only on the primitive root and an upper bound on \(N\delta\):

\[
\boxed{
\int_{\mathbb T}|F_{L,B}(z)-1|\,\frac{dz}{2\pi iz}
\le C\delta LB+C\delta L\log(e/\delta).
}
\tag{12}
\]

To prove (12), first remove the prefactor, whose distance from one is at most \(C\delta LB\). The two remaining parameters differ by \(O(L\delta)\). Their possible unit-circle contacts are separated uniformly because their limiting squared phase is \(\zeta^B\ne1\). The rational difference is consequently bounded by

\[
CL\delta\left(
|1-x^{(L+B)/2}z|^{-1}
+|1-x^{(L+B)/2}/z|^{-1}\right).
\]

Each circle integral is \(O(\log(e/\delta))\). This proves the estimate for every residual length, including macroscopic lengths. Contacts between two lengths divisible by five are not estimated by (12); they remain together in the positive coarse measure below.

## Positive coarse completion

Suppose the closed string lengths are \(5k_1,\ldots,5k_j\), with \(\sum k_a=K\), and set \(X=x^5=e^{5\delta}>1\). After harmless independent rotations of their centers, their matrix (9) is

\[
\frac1{1-X^{(k_a+k_b)/2}z_a/z_b}
=-\sum_{n\ge1}X^{-(k_a+k_b)n/2}z_a^{-n}z_b^n.
\tag{13}
\]

It is a negative Gram matrix. Its determinant has sign \((-1)^j\). Multiplying by the exact string coefficient \((-1)^{5K-j}\) leaves the common sign \((-1)^K\), independently of the closed-string partition. Thus the whole closed-block sum at fixed total length \(5K\), including all of its center integrations and all compositions, has a positive normalized measure after removing one common phase.

Its free scalar normalization is evaluated exactly:

\[
\boxed{
Z_K(x)
=x^{-b_{5K}}\frac{X^{b_K}}{(X;X)_K}
=\frac{(-1)^K X^{-(5K^2+K)/2}}
{(X^{-1};X^{-1})_K}.
}
\tag{14}
\]

Indeed, the entire closed-string sum is the coarse global continuation of the free rank-\(K\) Cauchy functional at \(X\), multiplied by \(x^{-b_{5K}}\). Its value is \(X^{b_K}/(X;X)_K\). This is also obtained directly from the Gram expansion: distinct negative Fourier levels yield the geometric product for the free coarse fermions, and the complete string-length sum gives its continued coefficient. There is no grand-rank/Gaussian exchange.

Denote the resulting probability measure on the disjoint union of closed-string partitions and center tori by \(\mu_{K,X}\). Every individual center has uniform circle marginal, conditional on its string partition, by common-rotation invariance. No independence of different centers is asserted.

## Evaluated conditional full-source amplitude

Fix an arbitrary residual partition of \(r=N-5K\) with no part divisible by five and arbitrary unit-circle residual centers. Let \(R_r\) be its exact regular source, at the same \(x,u,v,p\). Define

\[
\Phi_{K,\lambda}^{(N)}
=\mathbb E_{\mu_{K,X}}
\left[
\prod_{a\in\mathrm{closed},\,b\in\mathrm{residual}}
F_{5k_a,\lambda_b}(z_a/z_b)
\exp(R_N-R_r)
\right].
\tag{15}
\]

This is the actual completed signed closed-packet integral, with all physical regular modes. Its scalar normalization has already been evaluated in (14).

The complete source difference satisfies

\[
|R_N-R_r|\le C_t\delta N^2
\tag{16}
\]

on every fixed strict transverse torus, uniformly over all partitions and centers. For clarity, a closed balanced string contributes

\[
S_{L,m}(x)=\sum_{j=0}^{L-1}x^{m(j-(L-1)/2)}.
\]

If \(5\nmid m\), grouping the string into blocks of five gives
\(|S_{L,m}|\le CLm\delta e^{Lm\delta/2}\); if \(5\mid m\), use \(|S_{L,m}|\le Le^{Lm\delta/2}\). The complete physical source has \(|g_m|\le C_t\rho^m\) in the first case and \(|g_m|\le C_tm\delta\rho^m\) in the second, for a fixed \(\rho<1\). Residual power sums have modulus at most \(re^{rm\delta/2}\). Summing the two mixed terms and the closed-closed term proves (16). Resonant modes are bounded using their exact \(1-x^m\) factor; none is omitted.

Because every factor in (11) is contractive,

\[
\left|\prod F_{L,B}-1\right|
\le\sum|F_{L,B}-1|.
\]

Average this inequality using the uniform one-center marginals and (12). The sums of closed and residual lengths are respectively \(5K\) and \(r\), and the number of residual strings is at most \(r\). Together with (16), this proves

\[
\boxed{
\left|\Phi_{K,\lambda}^{(N)}-1\right|
\le C_tN^2\delta\log(e/\delta)
\exp(C_t\delta N^2).
}
\tag{17}
\]

For example, at \(\delta_N=N^{-3}\), the right side is \(O_t(\log N/N)\), uniformly in every residual partition and center configuration. Thus (17) is a genuine completed signed amplitude, rather than a pointwise comparison of unintegrated strings. It alone does not permit multiplication through a residual signed integral at the entropy scale.

## Scalar-normalized variation

A quantitative bridge is available after scalar normalization. For \(r\le N\), let \(\mathcal V_r(\delta)\) be the sum of the absolute values of the complete residual integrands, including their partition coefficients and SU factor, multiplied by \(|D_r(x)|\). At the benchmark transverse radius \(t=e^{-\pi/\sqrt{15}}<9/20\),

\[
\boxed{
\mathcal V_r(\delta)
\le\exp\left[34r^2+
O\bigl(N\log(N+1)+N\log\log(e/\delta)\bigr)\right]
}
\tag{18}
\]

whenever \(N\delta\) is sufficiently small. The constants are uniform in all three transverse phases and arbitrary selections of residual partitions.

Here is the scalar part of the proof. Expand a balanced weighted Cauchy determinant into permutation cycles. A cycle with \(j\) centers and total string length \(L\) has scalar closure phase \(\zeta^L\). Put \(\mathcal L_\delta=C\log(e/\delta)\).

* If \(5\mid L\), bound one edge by \(C/\delta\), and integrate the remaining chain. The resulting absolute cycle integral is at most \((C/\delta)\mathcal L_\delta^{j-1}\).
* If \(5\nmid L\), the sum of edge angles has fixed nonzero distance from \(2\pi\mathbb Z\). At least one edge is separated by \(c_5/j\). Splitting according to that edge bounds its factor by \(Cj\); integration of the other edges and summation of the possible choices give \(Cj^2\mathcal L_\delta^{j-1}\).

There are at most \(\lfloor r/5\rfloor\) resonant cycles, since each uses at least five slots. The corresponding \(\delta^{-1}\) factors are canceled by the \(\lfloor r/5\rfloor\) zero factors of \((x;x)_r\). The remaining scalar factors, permutations, compositions, and logarithmic chain integrals cost exactly the subquadratic terms displayed in (18).

For the complete regular source, on these balanced strings one may use

\[
\sum_m\frac{|g_m|}{m}
|p_m p_{-m}|
\le48\log2\,r^2<34r^2
\]

once \(t e^{(r+2)\delta}<1/2\). The uniform physical numerator bound is \(|g_m|\le12(t e^{2\delta})^m/(1-(t e^\delta)^m)^2\). This proves (18), including all modes and the retained singlet exponential. The estimate is used for error control, not as a proposed sharp pressure.

## Exact root convolution

Factor the global partition sum uniquely into its closed parts and its remaining parts. Define

\[
A_{N,K}(x)
=\frac{D_N(x)}{D_{N-5K}(x)}Z_K(x)
=\frac{(x;x)_N}{(x;x)_{N-5K}}
x^{-b_{5K}}\frac{X^{b_K}}{(X;X)_K}.
\tag{19}
\]

The exact current contains \(\Phi_{K,\lambda}^{(N)}\) from (15). Replacing this already-integrated factor by one gives

\[
\mathscr P_N(w;x)
=\sum_{K=0}^{\lfloor N/5\rfloor}
w^K A_{N,K}(x)H_{N-5K}(x)
+\mathcal E_N(w;x).
\tag{20}
\]

At fixed rank, \(\mathcal E_N\to0\) as \(x=\zeta e^\delta\to\zeta\). Indeed (17) supplies a factor \(\delta\log(e/\delta)\), while the normalized cycle estimate leaves only a fixed power of that logarithm. All closed scalar poles have already canceled in (19).

These root values are actual holomorphic values of the normalized currents. For a Laurent monomial in the analytic source, expand each exterior edge of a weighted permutation cycle in negative geometric powers. The edge-flow constraints determine every exponent from one integer \(C\), with a single lower bound on \(C\). Summing that integer produces one geometric denominator \(1-x^L\), where \(L\) is the total string length in that cycle. Its remaining scalar exponent has absolute value at most \(Cr\sum_a|n_a|\), where \(n_a\) are the monomial's gauge exponents. This statement also holds in the balanced variables, using the fixed local logarithm of \(x\).

For every primitive root order \(d\), the number of cycle denominators with \(d\mid L\) is at most \(\lfloor r/d\rfloor\). Hence their product divides \((x;x)_r\), root by root, and that product clears every finite scalar pole. Negative scalar powers of a selected current can depend on the transverse degree; no claim that \(x^{b_r}\) alone clears them is needed here.

At fixed rank the complete source is holomorphic on a product gauge annulus of some fixed width \(\eta>0\). Its Laurent coefficients therefore decay as \(C_r e^{-\eta\sum|n_a|}\). Restricting \(x\) to a sufficiently small neighborhood of \(\zeta\), of width proportional to \(\eta/r\), makes the scalar monomial factor just described cost at most \(e^{\eta\sum|n_a|/2}\). The pole-cleared Laurent sum consequently converges normally there. This proves the claimed holomorphic root value directly for every selected current and its full physical source. The full-index analytic disk used later is separately the inherited scalar-polynomial argument of [nonreal-trace.md](../work/nonreal-trace.md). No singular modular coefficient ladder is evaluated separately.

Write \(N=5n+s\), \(0\le s<5\). Each complete block of five consecutive scalar factors in the ratio in (19) has four nonresonant factors with product tending to five. Its resonant factor is \(-5j\delta(1+o(1))\). The coarse denominator contributes \((-5\delta)^KK!\), and \(\zeta^{-b_{5K}}=1\). Hence

\[
\boxed{
\lim_{\delta\downarrow0}A_{N,K}(\zeta e^\delta)
=5^K\binom nK.
}
\tag{21}
\]

Taking the root value in (20) gives the full-source identity

\[
\mathscr P_{5n+s}(w;\zeta)
=\sum_{K=0}^{n}\binom nK(5w)^K
H_{5(n-K)+s}(\zeta).
\tag{22}
\]

The source parameters \((u,v,p)\) remain arbitrary in the strict transverse chamber throughout this calculation.

## Evaluated signed amplitude

The exact Hall–Littlewood rank identity gives root descent

\[
P_{5n+s}(\zeta,u,v,p)=P_s(\zeta,u,v,p).
\tag{23}
\]

At every fixed transverse grading, the diagonal coefficient
\(a_\lambda=[P_\lambda]\mathcal T_hP_\lambda\) is polynomial in \(x\) and the physical \(h_m\). At \(x=\zeta\), the factor \((x;x)_N/(x;x)_{N-\ell(\lambda)}\) vanishes for \(\ell(\lambda)>s\) and equals the corresponding rank-\(s\) factor otherwise. This proves (23), and the normal-convergence argument just stated restores the complete physical source. Regularity of \(h_m/(1-x^m)\) is not required. The identity holds with independent transverse flavors, not only at a Schur specialization.

Set \(w=1\) in (22) and use (23). Binomial inversion gives

\[
H_{5n+s}(\zeta)
=\sum_{j=0}^n\binom nj(-5)^{n-j}P_s(\zeta)
=(-4)^nP_s(\zeta),
\]

which is (2). Substituting this into (22) proves (1). The rank-five normalization is a useful exact check: the full normalized root value is \(P_0=e^{-G}\), the completed length-five contribution is \(5e^{-G}\), and the no-divisible-length head is \(-4e^{-G}\).

On a fixed strict transverse torus the finitely many functions \(P_0,\ldots,P_4\) are bounded. Consequently the complete no-divisible-length normalized current has zero added-one quadratic pressure at the root, through every rank. Eventual nonvanishing at a particular phase requires \(P_s\ne0\); the formula itself retains any zeros.

## Quantitative exterior version

The same construction yields a uniform signed approximation on an exponentially thin exterior sequence. Let

\[
\delta_N=e^{-aN^2},\qquad x_N=\zeta e^{\delta_N},\qquad a>120.
\tag{24}
\]

For \(|w|\le W\), (17)–(20) and (18) imply

\[
\mathcal E_N(w;x_N)
=O_W\!\left(
e^{-(a-34)N^2+O_W(N\log N)}
\right).
\tag{25}
\]

Uniformly in \(K\), (21) has relative error \(O(\delta_NN^2)\). The factors \(5^K\binom nK\), their binomial inverse, and bounded marker weights have only \(e^{O_W(N)}\) norm.

For completeness, the original normalized functions admit the uniform analytic bound

\[
|P_j(x,u,v,p)|\le
e^{120j^2+O(j\log(j+1))},\qquad
|x|\le e^{c/j},\quad 1\le j\le N,
\tag{26}
\]

on the benchmark transverse torus and a fixed slightly larger chamber. Rank zero is the explicit analytic function \(P_0=e^{-G}\) and satisfies the needed fixed-rank bound directly. Here \(2/3\) is an enlarged transverse radius: the common homogeneous scaling is \(s_0=(2/3)/t>1\), where the actual benchmark radius is \(t=e^{-\pi/\sqrt{15}}\). The complete source bound on that enlarged torus is

\[
12\sum_{m\ge1}\frac{(2/3)^m}{m(1-(2/3)^m)^2}
\le\frac{12}{(1-2/3)^2}\log3
=108\log3<120.
\]

Choose the fixed outer constant \(c<\log s_0\), for example a sufficiently small \(c<1/10\). The finite homogeneous scalar-degree bound and the factor \(s_0^{-H}\) then give normal convergence in \(|x|\le e^{c/j}\), exactly as in the existing exterior analytic-disk argument. This uses no condition \(t<(2/3)^2\). The radius \(2/3\) is chosen by homogeneous scaling, not by squaring the original radius. Cauchy's derivative estimate on a disk of width proportional to \(c/j\) gives first the bound \(e^{-aN^2+120j^2+O(N\log N)}\), and hence uniformly for \(j\le N\),

\[
P_j(x_N)-P_j(\zeta)
=O\!\left(e^{-(a-120)N^2+O(N\log N)}\right)
\tag{27}
\]

uniformly for \(j\le N\). Apply the binomial inverse of (20), first with \(w=1\), using (25)–(27); then return to bounded \(w\). The result is

\[
\boxed{
\mathscr P_{5n+s}(w;x_N,u,v,p)
=(5w-4)^nP_s(\zeta,u,v,p)
+O_W\!\left(e^{-(a-120)N^2+O_W(N\log N)}\right).
}
\tag{28}
\]

In particular, \(a=130\) makes the normalized error \(e^{-10N^2+o(N^2)}\). Equation (28) keeps the complete exterior head and every closed string, with no rank subsequence or finite-mode cutoff. The estimate is on the stated radial sequence; it is not a fixed-width scalar phase estimate.

## Why this does not yet evaluate a charge window

The object in (1) is the zeroth scalar normal jet. Its marker is auxiliary and does not replace any original charge. All transverse dependence remains exact, but the scalar charge dependence is contained in the uncomputed higher normal jets. At a fifth root, the full scalar residue needs orders through \(\lfloor N/5\rfloor-1\). The original polynomial contribution and every other root remain necessary as well.

The thin sequence (24) does not restore that missing information. Cauchy extraction of a normal derivative of order proportional to \(N\) from a disk of radius \(e^{-aN^2}\) has a factor of order \(e^{\Theta(N^3)}\). Dividing (28) by \(D_N\) likewise introduces the root-pole scale \(\delta_N^{-\lfloor N/5\rfloor}\). Thus its exponentially small normalized error cannot simply be inserted into the original four-charge scalar residue or coefficient filter.

This distinction is already visible in the inherited high-density region: its normalized value at a fixed onset root descends to bounded rank even though the nearby original coefficients have positive quadratic entropy. A root value of zero pressure therefore neither contradicts gravity nor establishes the required finite-density equality.

The new evaluated result is the signed polynomial \((5w-4)^n\), obtained by an actual balanced contour and complete positive coarse packet measure. Extending this completion to the required macroscopic normal-jet range remains a concrete next task. No new benchmark coefficient lower bound, full-index equality density, or counterexample is claimed.
