# Exact five-string quotient on the balanced approach

Date: 2026-10-20. Contracting scalar strings whose lengths are multiples of five gives exactly the ordinary scalar string weight at the real fugacity $R=t^5$, multiplied by one explicit scalar. For a gas consisting entirely of strings of length five with unit-circle centers, this produces a positive scalar measure. Its first-mode field, even when the original field is of order $N$, changes the normalized integral by only $O(N^{-1})$ on the balanced approach. The complete physical regular source changes it by $O(N^{-3})$.

These statements concern the specified residue weight and its center integral. They do not assert that this center cycle occurs with a given coefficient in a deformation of the original contour, nor compare its contribution with the sum of other residue strata. The new deductions have not received independent review.

## Residue convention

Use the weighted Cauchy string formula already proved in [scalar-chain-continuation.md](scalar-chain-continuation.md). For positive string lengths $\boldsymbol\ell=(\ell_1,\ldots,\ell_k)$ with sum $n$, put

$$
b_n=\frac{n(n-1)}2,\qquad
\mathcal W_t^{\boldsymbol\ell}(v)
=(-1)^{n-k}t^{-b_n}
\det_{1\le i,j\le k}
\left[\frac1{1-t^{\ell_i}v_i/v_j}\right].
\tag{1}
$$

This is the scalar weight after contracting the internal edges of the ordered strings

$$
\{v_i,tv_i,\ldots,t^{\ell_i-1}v_i\}.
\tag{2}
$$

The convention takes the residue at $u_{\mathrm{head}}=t u_{\mathrm{tail}}$ in the head logarithmic differential. That residue has sign $+1$; the sign in (1) comes from contraction of the determinant permutation. Reversing the residue orientation can add a geometric sign, which is not included in (1).

In a permutation term every vertex has one incoming and one outgoing edge. A nonzero compatible set of scalar edge residues is consequently a disjoint union of directed paths; a closed contracted cycle would require $t^\ell=1$. The determinant in (1) retains the uncontracted edge at each string endpoint. In particular, a length-five string at $|t|<1$ retains its factor $(1-t^5)^{-1}$.

The same formula has the physical pair representation

$$
\mathcal W_t^{\boldsymbol\ell}
=\prod_{i=1}^k
\frac{(-1)^{\ell_i-1}t^{-b_{\ell_i}}}{1-t^{\ell_i}}
\prod_{i<j}S_{\ell_i,\ell_j}(t;v_i/v_j),
\tag{3}
$$

where

$$
S_{a,b}(t;x)
=t^{-ab}
\frac{(1-x)(1-t^{a-b}x)}
{(1-t^a x)(1-t^{-b}x)}.
\tag{4}
$$

Formula (4) is the exact product of all physical scalar pairs between the two strings. Intermediate poles in that expanded product are canceled before evaluation. Both (1) and (4) are identities from the existing string-continuation calculation, rather than new assumptions about a contour homotopy.

## Fivefold quotient

Suppose $\ell_i=5a_i$, put $A=\sum_i a_i$, and set $R=t^5$. Then

$$
\boxed{\mathcal W_t^{(5a_1,\ldots,5a_k)}(v)
=t^{-10A^2}\mathcal W_R^{(a_1,\ldots,a_k)}(v).}
\tag{5}
$$

Indeed, the two weighted Cauchy matrices are identical. Their permutation signs differ by $(-1)^{4A}=1$, and

$$
t^{-b_{5A}}R^{b_A}
=t^{-b_{5A}+5b_A}
=t^{-10A^2}.
\tag{6}
$$

Thus (5) holds at finite regulator, including every interaction among the centers. Equivalently, each self-weight has ratio $t^{-10a_i^2}$ and each cross-weight has ratio $t^{-20a_i a_j}$.

Now take

$$
t=\zeta e^{-\delta},\qquad
\zeta=e^{2\pi i/5},\qquad
R=e^{-5\delta}\in(0,1).
\tag{7}
$$

For $M$ strings, each of length five, define the center integral with the usual identical-string coefficient $1/M!$:

$$
\mathcal Z_{M,\delta}[F]
=\frac1{M!}\oint_{\mathbb T^M}
\mathcal W_t^{(5,\ldots,5)}(v)
F\!\left(\bigcup_{j=1}^M\{v_j,tv_j,\ldots,t^4v_j\}\right)
\prod_{j=1}^M\frac{dv_j}{2\pi i v_j}.
\tag{8}
$$

Its vacuum value is exactly

$$
\boxed{\mathcal Z_{M,\delta}[1]
=\frac{t^{-10M^2}}{(R;R)_M},\qquad
(R;R)_M=\prod_{j=1}^M(1-R^j).}
\tag{9}
$$

Here $t^{-10M^2}=e^{10\delta M^2}>0$. Let $\mathbb E_{M,R}$ denote the positive probability measure obtained by dividing the ordinary scalar $U(M)$ integral at fugacity $R$ by $(R;R)_M^{-1}$. Then (8) divided by (9) is precisely the expectation of the fused insertion under $\mathbb E_{M,R}$.

For the balanced regulator $\delta=\beta/N^2$, fixed $\beta>0$, and $0\le M\le N/5$,

$$
0\le\log\mathcal Z_{M,\delta}[1]
=10\delta M^2-\sum_{j=1}^M\log(1-e^{-5\delta j})
=O_\beta(N\log N).
\tag{10}
$$

For example, once $5\delta M\le1$, use $1-e^{-x}\ge x/2$ to bound the product by $(5\delta/2)^M M!$. Thus this entire vacuum stratum has zero $N^2$ pressure.

## Fused first-mode field

Write

$$
A_5(u)=1+u+u^2+u^3+u^4,\qquad
p_m(v)=\sum_{j=1}^M v_j^m.
\tag{11}
$$

On the string configuration in (8), the original rank-$5M$ power sums satisfy

$$
P_m=A_5(t^m)p_m,\qquad
P_{-m}=A_5(t^{-m})p_{-m}
=t^{-4m}A_5(t^m)p_{-m}.
\tag{12}
$$

Allow the original first-mode field to be $Nc(P_1+P_{-1})$, where $c$ ranges over any fixed compact subset of $\mathbb C$. Its fused form is

$$
X=a_Np_1+b_Np_{-1},\qquad
a_N=Nc\,\frac{1-R}{1-t},\qquad
b_N=t^{-4}a_N.
\tag{13}
$$

Uniformly on this compact set, $|a_N|+|b_N|=O(N\delta)=O(N^{-1})$.

The positive scalar measure is invariant under a common rotation of the centers. Hence

$$
\mathbb E_{M,R}p_1=0,\qquad
\mathbb E_{M,R}p_1^2=0.
\tag{14}
$$

The canonical variance estimate from [gaussian-fredholm.md](gaussian-fredholm.md) gives

$$
\mathbb E_{M,R}|p_m|^2\le M,\qquad
\mathbb E_{M,R}|p_1|^2=\frac{1-R^M}{1-R}.
\tag{15}
$$

For completeness, the first inequality follows by expanding the positive scalar Cauchy determinant into projection determinants on Fourier occupation sets $S$ of size $M$. For each set, the determinantal variance is $M-|S\cap(S-m)|\le M$; the canonical measure is a positive mixture of these sets.

Put $B=M(|a_N|+|b_N|)=O(1)$. Since $|X|\le B$, $\mathbb E X=0$, and

$$
\mathbb E|X|^2
=(|a_N|^2+|b_N|^2)\mathbb E|p_1|^2,
\tag{16}
$$

the elementary Taylor bound gives

$$
\boxed{
\left|\mathbb E_{M,R}e^X-1\right|
\le\frac{e^B}{2}M(|a_N|^2+|b_N|^2)
=O(N^{-1}).}
\tag{17}
$$

This is a relative estimate for the complex insertion under the specified positive center measure. It does not require $c$ to be real.

## Complete physical regular source

Use the physical benchmark of [finite-beta-stable-remainder.md](finite-beta-stable-remainder.md):

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
p=e^{-\beta-i\pi/5},\qquad
v_\delta=p\zeta^2e^{\delta/2},
$$
$$
g_m(\delta)
=(1-t^m)\left[1-\frac{(1-v_\delta^m)^2}{(1-p^m)^2}\right].
\tag{18}
$$

After fusion, the complete regular source, or the conditional higher source with mode one omitted, is

$$
T=\sum_{m\in J}\frac{\gamma_m(\delta)}m|p_m|^2,
\qquad
\gamma_m=g_m(\delta)A_5(t^m)A_5(t^{-m}),
\tag{19}
$$

where respectively $J=\{1,2,\ldots\}$ or $J=\{2,3,\ldots\}$. This keeps all physical couplings and their complex phases.

There are constants $C,\sigma>0$, independent of $m$ and $0<\delta\le\delta_0=\beta/100$, such that

$$
\boxed{|\gamma_m(\delta)|\le C\delta^2m^2e^{-\sigma m}.}
\tag{20}
$$

Here is an all-mode proof. For $5\nmid m$, $|1-t^m|$ has a uniform positive lower bound, so

$$
|A_5(t^m)|
=\left|\frac{1-e^{-5m\delta}}{1-t^m}\right|
\le C m\delta.
\tag{21}
$$

The explicit physical formula gives $|g_m|\le C e^{-(\beta-\delta_0/2)m}$ in this case. For $5\mid m$, one has $|A_5(t^m)|\le5$, while the resonant estimate in the cited note gives

$$
|g_m|\le C\delta^2m^2e^{-(\beta-\delta_0/2)m}.
\tag{22}
$$

In both cases $|A_5(t^{-m})|=e^{4m\delta}|A_5(t^m)|$. Taking any $\sigma\le\beta-9\delta_0/2>0$ proves (20). In particular, the infinite source series converges normally on the center torus.

Equations (15), (19), and (20) imply

$$
\sup_{\mathbb T^M}|T|\le C M^2\delta^2,\qquad
\mathbb E_{M,R}|T|\le C M\delta^2.
\tag{23}
$$

Consequently, at $\delta=\beta/N^2$ and $M\le N/5$,

$$
\boxed{\mathbb E_{M,R}e^T=1+O(N^{-3}),}
\tag{24}
$$
$$
\boxed{
\mathbb E_{M,R}e^{X+T}
=\mathbb E_{M,R}e^X+O(N^{-3})
=1+O(N^{-1}).}
\tag{25}
$$

Indeed, $|e^T-1|\le e^{\sup|T|}|T|$ proves (24); multiplication by $|e^X|\le e^B$ gives the first equality in (25). These errors are uniform for $c$ in a compact set. In particular they apply to the bounded physical first-mode ray over the retained interval $0.6\le y\le6.6$.

## Scope of the reduction

The quotient (5) is an exact identity for every string partition with all lengths divisible by five. The relative estimates (17) and (24)–(25) use the more specific cycle (8), containing only length-five strings and unit-circle centers. On that cycle, neither the bounded complex first-mode field nor the full physical regular source can create an $N^2$ pressure.

The original wide-arc contour problem additionally determines which residue cycles occur, their winding coefficients and orientations, and how mixed strings couple to the retained eigenvalue core. Those data are not fixed by (5), and an arbitrary wide common curve can intersect a scalar pole divisor. Thus (9) is not a stand-alone lower bound for the original conditional integral. The pole-free coupled contour construction in [finite-beta-coupled-gate-cycle.md](finite-beta-coupled-gate-cycle.md) is a separate approach to its geometric access.
