# Giant-graviton assembly at quadratic charge

Date: 2026-10-28. Status: exact coefficient reduction and cancellation theorem; the interior entropy proposition remains unresolved. The new derivations await independent review.

The single-sum giant-graviton expansion has an exact finite interpretation on every original charge prefix, but its unprojected wrapping rank can be of order \(N^2\) when the requested charges are of order \(N^2\). An explicit coefficient slice of the original \(SU(N)\) index exhibits terms of this rank with positive quadratic exponential growth, while their complete sum has zero quadratic rate. The cancellation can be performed before taking a rank limit: remove the identically zero partition-length blocks, after which the surviving expansion truncates exactly at wrapping rank \(O(N)\), independently of the transverse charge cutoff. This projected expansion retains the full source and the original coefficient chamber, but its terms are no longer standalone smaller-rank brane indices.

## Source

The root instruction, the unit [entry](../ENTRY.md), the authoritative [problem](../input/81-n4-sym-index-dressed-entropy.md), its [input record](../input/README.md), the current [report](../output/report.md), and the pinned cache entry were read. The inherited finite-rank trace is used at its recorded evidence status. No old unit or cache file was changed.

The external algebraic input is the single-sum theorem and finite Hall–Littlewood formula in [Huang, arXiv:2610.18452v1, Section 2](https://arxiv.org/html/2610.18452v1#S2). Its continuation is coefficientwise in the transverse fugacities; the original brane integration contour is not kept after scalar inversion. That paper does not prove the generic three-species brane expansion. The finite-rank identity itself is also recorded in the pinned [joint reduction](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0081-n4-sym-index-dressed-entropy/attempt/20261027-common-moment-obstruction/work/joint-rank-source-reduction.md). The cancellation and uniform-prefix consequences below are deductions from that identity.

## Complete wrapping term

Write the physical variables as \((x,u,v,p)\), with \(q=xuv/p\), and retain

\[
 f_m=x^m+(1-x^m)h_m,
 \qquad
 h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
 \qquad
 G=\sum_{m\ge1}\frac{(1-x^m)h_m}{m}.
 \tag{1}
\]

Let \(T\) act on symmetric functions by \(T p_m=h_mp_m\), and let \(a_\lambda=[P_\lambda]TP_\lambda\) in the Hall–Littlewood basis with parameter \(x\). Put

\[
 A_\ell=\sum_{\ell(\lambda)=\ell}a_\lambda,
 \qquad
 b_{N,k}=kN+\frac{k(k+1)}2.
 \tag{2}
\]

Combining the single-sum theorem with its trace expression and restoring the full \(SU(N)\) singlet factor gives

\[
 \mathcal I_N=\sum_{k\ge0}\mathcal G_{N,k},
 \qquad
 \mathcal G_{N,k}
 =\frac{e^{-G}}{(x^2;x)_\infty}
   \frac{(-1)^k x^{b_{N,k}}}{(x;x)_k}
   \sum_{\ell\ge0}x^{-k\ell}A_\ell.
 \tag{3}
\]

Here \((x^2;x)_\infty=\prod_{j=2}^{\infty}(1-x^j)\). Equation (3) is the original single-sum contribution, including its large-rank prefactor and the \(SU(N)\) correction. In particular, no supergravity or singlet factor is silently omitted. All physical species remain inside \(h_m\).

At fixed transverse monomial \(u^bv^cp^d\), use the grading \(H=b+c+d\). Each \(h_m\) begins at transverse degree \(m\) and has nonnegative scalar powers in the original chamber. The Hall–Littlewood transition matrix and its inverse are regular at \(x=0\), since their specialization there is the Schur transition matrix. Consequently

\[
 [a_\lambda]_{H<K}=0\quad\text{if }|\lambda|\ge K,
 \qquad
 \operatorname{val}_x [a_\lambda]_{u^bv^cp^d}\ge0.
 \tag{4}
\]

The same nonnegative scalar support holds for \(e^{-G}\). These statements concern formal coefficients, so they do not assume convergence of the untruncated transverse trace on a chosen torus.

## Exact unprojected cutoff

Fix integers \(A,K\ge0\). On the full physical prefix \(0\le a\le A\), \(0\le H\le K\), equations (3)–(4) give

\[
 \operatorname{val}_x[\mathcal G_{N,k}]_{H\le K}
 \ge kN+\frac{k(k+1)}2-kK.
 \tag{5}
\]

Thus the original coefficients on that prefix receive no contribution from a wrapping rank satisfying

\[
 k> K-N-\frac12+
       \sqrt{\left(K-N-\frac12\right)^2+2A}.
 \tag{6}
\]

This is an exact support statement. It turns the coefficientwise entire-series construction into a finite sum with a uniform cutoff that is allowed to vary with the requested prefix and with \(N\). No interchange of an uncontrolled infinite wrapping sum with a quadratic-charge limit is required.

For \(A,K=O(N^2)\), this bound is \(O(N^2)\). Its large value is not merely due to an overly loose estimate: the two-scalar calculation below attains the minimum exponent in (5). The continued brane coefficient contains negative scalar powers. Its classical \(x^{kN}\) factor therefore does not imply that only \(k=O(N)\) can affect an original quadratic-charge prefix.

## Projected resummation

For each fixed partition length \(\ell\), Euler's identity gives

\[
 \sum_{k\ge0}\frac{(-1)^k x^{kN+k(k+1)/2-k\ell}}
                         {(x;x)_k}
 =(x^{N+1-\ell};x)_\infty.
 \tag{7}
\]

If \(\ell>N\), this product has a factor \(1-x^0\) and vanishes identically. If \(\ell\le N\), it equals \((x;x)_\infty/(x;x)_{N-\ell}\). These cancellations are valid after any fixed original transverse extraction, including cutoffs \(K=K_N\), because only finitely many lengths then occur and (6) makes each requested scalar coefficient a finite sum.

Define the projected contribution by retaining the complete source but discarding only those identically zero length blocks before the wrapping sum:

\[
 \widetilde{\mathcal G}_{N,k}
 =\frac{e^{-G}}{(x^2;x)_\infty}
   \frac{(-1)^k x^{b_{N,k}}}{(x;x)_k}
   \sum_{\ell=0}^{N}x^{-k\ell}A_\ell.
 \tag{8}
\]

Then, exactly in the original four-charge chamber,

\[
 \mathcal I_N=\sum_{k\ge0}\widetilde{\mathcal G}_{N,k},
 \qquad
 \operatorname{val}_x\widetilde{\mathcal G}_{N,k}
 \ge\frac{k(k+1)}2.
 \tag{9}
\]

The second inequality uses \(\ell\le N\), together with the nonnegative scalar support of the complete physical source. It is independent of \(H\). Hence every coefficient with \(0\le a\le A\) satisfies the finite identity

\[
 \boxed{
 [x^a u^bv^cp^d]\mathcal I_N
 =\sum_{k=0}^{K_A}
 [x^a u^bv^cp^d]\widetilde{\mathcal G}_{N,k},
 \quad
 K_A=\left\lfloor\frac{\sqrt{8A+1}-1}{2}\right\rfloor.}
 \tag{10}
\]

For quadratic scalar charge this is an exact \(O(N)\)-term expansion, with every transverse species and every source order retained. It is a constructive uniform resummation, not an error estimate obtained by deleting the original high-wrapping terms separately. The projector \(\ell\le N\) depends on the original rank. Accordingly, \(\widetilde{\mathcal G}_{N,k}\) must not be replaced by an ordinary rank-\(k\) brane index with transformed fugacities.

The same construction commutes with the exact source-insertion marker: replace \(p_m\mapsto h_mp_m\) by \(p_m\mapsto w h_mp_m\), and \(e^{-G}\) by \(e^{-wG}\). The marker is used once per insertion, without an Adams substitution. Equations (5)–(11) then hold coefficientwise in \(w\), so any complete retained source-order range can be imposed before or after the null-block resummation and the cutoff (10). This compatibility does not turn an individual source order into a positive sector.

Summing (9) in the opposite order recovers

\[
 \mathcal I_N=(1-x)e^{-G}
       \sum_{\ell=0}^{N}\frac{A_\ell}{(x;x)_{N-\ell}}.
 \tag{11}
\]

Thus the finite Hall–Littlewood or Newton assembly and the projected wrapping expansion are exactly equivalent. Equation (10) adds a uniform physical-scalar support theorem to that equivalence; it does not by itself evaluate the remaining signed trace. The discarded blocks can also be contracted at an arbitrary wrapping cutoff through a finite Euler boundary expression, derived in the companion [resummation note](giant-graviton-resummation-detail.md).

## Physical cancellation example

Take the original coefficient slice \(v^0p^0\). This is well defined in the prescribed chamber: \(v^0\) excludes both \(v\) and \(q=xuv/p\), after which \(p^0\) excludes \(p\). The surviving exact single-letter function is

\[
 f_m=x^m+u^m-(xu)^m,
 \qquad h_m=u^m,
 \qquad e^{-G}=\frac{1-u}{1-xu}.
 \tag{12}
\]

Since \(T\) is scalar multiplication by \(u^D\) on the homogeneous symmetric-function degree-\(D\) block,

\[
 a_\lambda=u^{|\lambda|},
 \qquad
 A_\ell=\frac{u^\ell}{(u;u)_\ell}.
 \tag{13}
\]

The exact two-scalar index consequently has the finite form

\[
 \mathcal I_N^{(2)}(x,u)
 =\frac{(1-x)(1-u)}{1-xu}
   \sum_{\ell=0}^{N}
       \frac{u^\ell}{(u;u)_\ell(x;x)_{N-\ell}}.
 \tag{14}
\]

Let \(p(j)\) be the ordinary partition number, with \(p(j)=0\) for \(j<0\). Its classical estimate \(\log p(j)=\pi\sqrt{2j/3}+O(\log(j+2))\) is recorded in [DLMF 27.14.8](https://dlmf.nist.gov/27.14.E8). For \(0\le A,D\le C N^2\), extracting coefficients of (14) gives the simple uniform upper bound

\[
 \left|[x^A u^D]\mathcal I_N^{(2)}\right|
 \le4(N+1)(\min(A,D)+1)p(A)p(D)
 =\exp[O_C(N+\log(N+1))].
 \tag{15}
\]

Indeed, the reciprocal factors count restricted partitions and are bounded by the unrestricted counts; \(1/(1-xu)\) contributes at most \(\min(A,D)+1\) shifts, and the two numerator factors contribute at most four terms. The complete coefficients therefore have zero quadratic exponential rate. The same bound holds for every polynomial-sized window lying in this exact slice.

Before wrapping assembly, however, (3) becomes

\[
 \mathcal G_{N,k}^{(2)}
 =\frac{(-1)^k x^{b_{N,k}}}{(x^2;x)_\infty(x;x)_k}
   \frac1{1-xu}
   \left[(1-u)+
     \sum_{\ell\ge1}
       \frac{x^{-k\ell}u^\ell}
            {\prod_{j=2}^{\ell}(1-u^j)}\right].
 \tag{16}
\]

Everything inside the sum over \(\ell\ge1\) has nonnegative coefficients. The only negative term inside brackets is \(-u\), at \(\ell=0\). If \(A<b_{N,k}\), that term cannot contribute to \(x^A\), even after multiplication by \(1/(1-xu)\). Hence, for \(k\ge1\), \(A<b_{N,k}\), and

\[
 M=A+k(D-N)-\frac{k(k+1)}2\ge0,
 \tag{17}
\]

the coefficient has sign \((-1)^k\), and its \(\ell=D\) contribution alone gives

\[
 \left|[x^A u^D]\mathcal G_{N,k}^{(2)}\right|
 \ge[x^M]\frac1{(x^2;x)_\infty(x;x)_k}
 \ge p(M).
 \tag{18}
\]

The last inequality follows because \((x;x)_k^{-1}\) supplies a factor \((1-x)^{-1}\), which completes \((x^2;x)_\infty^{-1}\) to the ordinary partition generating function, with remaining nonnegative factors.

Fix \(\gamma>0\), let \(D_N=\lfloor\gamma N^2\rfloor\), and take any nonnegative \(A_N=O(N^2)\). Set \(k_N=D_N-N-1\), which is positive for all sufficiently large \(N\). Then

\[
 \frac{k_N}{N^2}\longrightarrow\gamma,
 \qquad
 M_N=A_N+\frac{(D_N-N)(D_N-N-1)}2,
 \qquad
 \frac{M_N}{N^4}\longrightarrow\frac{\gamma^2}{2},
 \tag{19}
\]

and \(A_N<b_{N,k_N}\). Equations (18)–(19) imply

\[
 \boxed{
 \liminf_{N\to\infty}\frac1{N^2}
 \log\left|[x^{A_N}u^{D_N}]\mathcal G_{N,k_N}^{(2)}\right|
 \ge\frac{\pi\gamma}{\sqrt3}>0,}
 \tag{20}
\]

whereas the complete coefficient obeys (15). This is actual exponential cancellation between continued wrapping contributions at original physical charges, with the full \(SU(N)\) factor included. It is not inferred from a saddle, a modulus of an integrand, or a single matrix entry.

For \(k\ge1\) and \(D\ge1\), the minimum scalar exponent in (16) at fixed \(u^D\) is exactly

\[
 b_{N,k}-kD,
 \tag{21}
\]

with coefficient \((-1)^k\). This also proves the sharpness of the support mechanism behind (5). For the large length \(\ell=D_N>N\) responsible for (20), the complete Euler sum is exactly zero. The projected resummation removes the whole cancelling block before any estimate is taken.

## Signed tail on the slice

The preceding theorem does not prove that the complete high-wrapping tail has positive entropy. In fact its signed sum can be controlled on the same slice.

Let \(L_N=o(N^2)\), with \(L_N\ge0\). For \(0\le A,D\le CN^2\), every scalar partition number occurring in a coefficient of (16) with \(k\le L_N\) has argument at most

\[
 A+kD\le C N^2(1+L_N).
\]

Coefficientwise,

\[
 \frac1{(x^2;x)_\infty(x;x)_k}
 \le\frac1{(x;x)_\infty^2}.
\]

The two-color partition coefficient at argument \(M\) is at most \((M+1)p(M)^2\). Summing the polynomially many length and diagonal-shift choices, and using the partition bound also for the \(u\) factors, gives

\[
 \log\left(1+
   \sum_{k=0}^{L_N}
      \left|[x^A u^D]\mathcal G_{N,k}^{(2)}\right|\right)
 \le O_C\!\left(N\sqrt{1+L_N}+N+\log(N+2)\right)
 =o(N^2).
 \tag{22}
\]

The constants are uniform over the displayed coefficient prefix. At \(k=0\), the same bound follows directly from (16), or from the unrestricted two-color partition majorant. Combining (22) with the complete coefficient bound (15) yields

\[
 \log\left(1+
 \left|[x^A u^D]\sum_{k>L_N}\mathcal G_{N,k}^{(2)}\right|\right)
 =o(N^2).
 \tag{23}
\]

Thus the complete signed tail has zero quadratic rate even though it contains the exponentially large terms in (20). Taking absolute values term by term before resummation loses precisely this property. Equations (22)–(23) are a constructive tail result on a physical specialization, not a claimed general tail theorem for independent transverse fugacities.

## Consequence for the entropy target

The two-scalar intensive charges have the form \((\alpha_1,\gamma,0,0)\). They lie outside the interior domain of the dressed-entropy claim. Therefore (20) is an obstruction to a termwise wrapping Laplace principle, not a counterexample to that claim.

The full-source result is (10): after exact null-block resummation, every requested quadratic-charge coefficient has a uniformly finite expansion with \(O(N)\) projected wrapping terms. The remaining task is still to control the signed coefficients of the full rank-projected trace and their cancellation across its allowed terms. The estimate (20) proves that this projection or an equally complete signed resummation cannot simply be omitted on the basis of a classical wrapping-charge argument.

No numerical experiment, numerical saddle fit, or old certificate rerun was used. No new equality region in the interior, target lower bound, or counterexample to the universal proposition is claimed.
