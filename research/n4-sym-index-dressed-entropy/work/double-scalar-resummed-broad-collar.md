# Resummed broad collar

Date: 2026-10-22. Every ordinary \(q/R\)-circle monomial in the complete captured-family resummation can be moved into a fixed inward band while retaining its radial order. An allocation proportional to each occupied block's rank gives a joint source domain for its signed Hall–Littlewood operations. More importantly for the remaining inner moment difference, that domain leaves a fixed-width holomorphic collar in every original, positive and central parameter, independent of the former captured degree.

The weighted signed functional in [weighted broad functional](double-scalar-weighted-broad-functional.md) can be applied on this actual domain. It keeps an angular source norm rather than a global source supremum. The result below does not identify angle-dependent central coordinates after that functional has consumed their scalar kernel. A mixed-core contraction must use its designated central alphabet first and supply its actual analytic output on the stated domain. The deduction awaits independent review.

The complete family and all its coefficients are [central defect resummation](double-scalar-central-defect-resummation.md), especially equations (9) and (11). The original rank-proportional annulus estimate is [signed annular block](double-scalar-annular-signed-block.md). The present construction places those annuli around the actual inward circles of the resummed family and records the remaining parameter collar.

## Actual monomial

Use \(|t|=|u|=e^\delta\), \(0<\epsilon<\delta/2\), and

$$
b=C_{-\delta/2},\qquad p=C_{\delta-\epsilon}.
\tag{1}
$$

A resummed summand has the complete positive primitive, a normalized common inner difference \((p^h-b^h)/h!\), and an ordinary product of occupied inward \(q\)-levels and possibly \(R\). It acts on the full symmetric physical density. Combine variables at each occupied inward radius. In decreasing radial order, write their ranks as

$$
n_1,\ldots,n_s\ge1,\qquad \sum_{j=1}^s n_j=K.
\tag{2}
$$

No unoccupied level needs an annulus. The case \(K=0\) has no broad operator and is omitted below.

Take the universal initial choice

$$
q_i=C_{-2i\delta-\epsilon},\qquad R=C_{-a_0},
\tag{3}
$$

with \(a_0\asymp\beta\) and the resummation guards. Choose a fixed \(a\asymp\beta\), small enough for the original physical source domain, and assume

$$
\delta\le\frac{a}{64K},\qquad
(2k+3)\delta+\epsilon<a/8,
\tag{4}
$$

where \(k\) is the total auxiliary degree of the family. These conditions hold for the common \(N^{-2}\) regulator at fixed temperature and \(k\le\kappa N\) for sufficiently large \(N\). One may choose \(a_0=a\); more generally all initial circles and the interpolation below must remain in the original source annulus.

During the initial broad deformation, the original roots, positive primitive and \(p/b\) contours remain on their original prescribed paths. Every broad circle starts below \(b/t,b/u\), below the inverse images of the narrow positive primitive, and above \(tR,uR\) when it is a \(q\)-circle. These are the actual provider guards of the resummation.

## Fixed-band allocation

For the occupied blocks in (2), set

$$
\boxed{
\begin{aligned}
s_j&=-\frac a4-\frac{a}{2K}
\left(\sum_{i<j}n_i+\frac{n_j}{2}\right),\\
h_j&=\frac{a n_j}{16K}.
\end{aligned}
}
\tag{5}
$$

Move block \(j\) to the common circle of logarithmic radius \(s_j\). Its source annulus is

$$
\mathcal A_j=\{s_j-h_j\le\log|z|\le s_j+h_j\}.
\tag{6}
$$

All these annuli lie strictly in

$$
-3a/4<\log|z|<-a/4.
\tag{7}
$$

For \(i<j\), put

$$
d_{ij}=n_i+2\sum_{i<\ell<j}n_\ell+n_j.
\tag{8}
$$

The centers and annuli satisfy

$$
s_i-s_j=\frac{a d_{ij}}{4K},\qquad
s_i-s_j-h_i-h_j\ge\frac{3a d_{ij}}{16K}.
\tag{9}
$$

The target block gaps are therefore larger than \(\delta\). A simultaneous linear interpolation of the occupied logarithmic radii preserves every gap larger than \(\delta\), because it does so at both endpoints. Equal-radius variables remain equal-radius variables. Hence no interblock scalar pole is crossed.

The outermost inward block moves farther below the old central providers. The innermost \(R\)-block may move outward, but stays below the adjacent occupied block by the same interpolation argument. Throughout the deformation, every broad variable remains below all original, positive and \(p/b\) scalar images relevant to the inverse capture annulus. The regular source remains in its original domain. This proves a deformation of each actual full mixed-circle product; it does not replace the Abel polynomial by a different polynomial or add capture histories.

Every broad contour is a full circle after the angular completion used in the resummation. There are therefore no new angular endpoint curtains in this radial deformation. The construction does not itself establish that preceding angular completion.

## Remaining parameter collar

After (5), retain the original, positive and inner central variables as parameters in

$$
\mathcal K_0
=\{z:\ |\log|z||\le a/16\}.
\tag{10}
$$

The actual original roots and the initial narrow positive and \(p/b\) contours lie inside this collar for sufficiently small \(\delta\). No restriction on the parameter angles is needed for the following radial assertion.

For \(z\in\mathcal A_j\), \(w\in\mathcal K_0\), one has

$$
\log|w/z|\ge3a/16.
\tag{11}
$$

Subtracting either scalar radial log leaves a fixed multiple of \(a\). Thus all four scalar factors between a broad variable and a remaining parameter satisfy

$$
\boxed{
|1-tz/w|,\ |1-tw/z|,\ |1-uz/w|,\ |1-uw/z|
\ge c a.
}
\tag{12}
$$

In particular, a broad slot introduces no provider into the remaining central slab or the small positive capture domain. This holds jointly for all occupied blocks, independently of \(K\).

The complete broad-to-parameter product is therefore holomorphic on an open neighbourhood of
\(\mathcal K_0^{r+m+h}\times\prod_j\mathcal A_j^{n_j}\), before any broad variable is integrated. All near-return factors among the remaining parameters stay explicitly outside this broad source; (12) does not absorb one of them into a holomorphic numerator.

For the exact regular physical source, the standard power-sum representation is normally convergent whenever the logarithmic radial span of all physical slots is strictly smaller than \(\beta-2\delta\). Choosing, for example, \(a\le\beta/8\), the span in (7) and (10) is at most \(13a/16\). This supplies a strict physical margin for \(F_N=e^{R_N}B_N\), including a holomorphic collective insertion with all its original slots and normalization. The collar is established for the physical source, not merely for the rational pair factors.

Consequently any complete broad signed integration produces a holomorphic family in the remaining parameters on a smaller fixed collar, such as \(|\log|w||<a/32\). Its width does not shrink to \(a/K\) or to \(\delta\). Source jets subsequently used by the inner complete-pole operator can be taken on this collar, once an appropriate norm for that broad signed family has been supplied.

This statement concerns the remaining physical parameters on their actual paths and their analytic germs. If a later Gaussian core completion moves internal integration paths beyond this collar, its pole clearing and endpoint currents still belong to that completion. Equation (12) alone is not a proof of their mixed-core norm or of their global path admissibility.

## Joint signed broad norm

Within each block, keep its full scalar pair kernel. The cross-block factors are holomorphic on the product of the annuli (6), and (4), (9) give

$$
|Q(z/w)|\le C\left(\frac{K}{a d_{ij}}\right)^4,
\qquad z\in\mathcal A_i,\quad w\in\mathcal A_j.
\tag{13}
$$

Partition \(\{1,\ldots,K\}\) into consecutive intervals of lengths \(n_j\). The weighted-distance calculation then gives

$$
\sum_{i<j}n_i n_j\log\frac K{d_{ij}}\le CK^2.
\tag{14}
$$

Likewise,

$$
\sum_j n_j^2\log\frac1{h_j}
\le K^2\left(\log\frac{16}{a}+\frac1e\right).
\tag{15}
$$

These are the reasons that the actual allocation does not produce a quadratic \(\log K\) or \(\log(1/\delta)\) cost.

Let \(\mathcal B_{\mathbf n}\) be the product of the normalized signed block functionals, with the original full interblock kernel and a Banach-valued holomorphic amplitude \(H\). Each block has its exact factor \(c(t,u)^{n_j}/n_j!\). Put

$$
\Lambda(t,u)=
\frac{1-|t^{-1}u^{-1}|}
{(1-|t^{-1}|)(1-|u^{-1}|)}.
\tag{16}
$$

The weighted broad functional gives, simultaneously for all blocks,

$$
\boxed{
\|\mathcal B_{\mathbf n}[H]\|_{\mathcal B}
\le
\Lambda(t,u)^K
\exp\!\left[CK^2\left(1+\log\frac1a\right)\right]
\mathfrak L_{\mathbf n}(H).
}
\tag{17}
$$

Here \(\mathfrak L_{\mathbf n}(H)\) is the joint angular \(L^1\) norm of the full amplitude on the ordered radial ladders inside the block annuli. For a source not symmetric within a block, use the radial-permutation average specified in the weighted functional note. The exact interblock factors may alternatively be left inside that \(L^1\) norm; (13)–(14) give the displayed version with their supremum taken only after the signed same-block operation has been represented.

The common parameter collar (10) can be included in the Banach norm in (17). Thus the output norm and all its normalized parameter jets have the same bound, with an additional \((C/a)^{|\alpha|}\) for a jet of order \(|\alpha|\). This factor is independent of the number of occupied broad levels.

For the common \(N^{-2}\) regulator, \(\log\Lambda^K=O(K\log N)\). The entire scalar-kernel allowance in (17) is consequently

$$
O\!\left(K^2[1+|\log\beta|]+K\log N\right),
\tag{18}
$$

with the actual \(q/R\) geometry and a fixed remaining parameter collar.

The normalized composition expansion in the resummation already supplies the factorial of each occupied common-circle block. The bound is applied to those exact block-normalized terms. Any scalar factors \(c^{n_j}\) in (17) are taken from the original physical scalar normalization; they are not additional insertions. The outer \(\rho^m/m!\), the inner \((p^h-b^h)/h!\), and their common coefficients remain unchanged. Summing the whole family uses its existing coefficient mass, at most \(2^{k+1}-2k-2\), rather than a new history count.

## Angular action and core order

Suppose the correct signed-core operation has already produced a holomorphic broad amplitude whose bound on these actual ordered radial tori is

$$
\|H(\theta)\|_{\mathcal B}
\le \mathfrak M\,
\exp\!\left[-\frac{cN}{\beta^2}Q(\theta)+\mathcal E(\theta)\right].
\tag{19}
$$

Here \(Q(\theta)\) is the actual far-slot count or another supplied nonnegative action weight. The weighted operator keeps the right side inside the joint angular integral. It neither replaces \(Q\) by a favorable count inferred from a radial contour nor inserts a nonholomorphic angular cutoff into the source. Any fixed far population, such as the original positive captures, remains available through a verified lower bound for \(Q\).

To use (19), the kernel must be split before the Hall–Littlewood step into the designated central kernel, designated external block kernels, and their complete cross interaction. The signed core acts on the full central kernel before the angular norm is taken. The one-sided Hall–Littlewood factors then depend only on the designated external variables. This order preserves every central vector zero and every original Fourier mark.

A variable whose scalar kernel has already entered a Hall–Littlewood block cannot subsequently be declared a new central-core variable according to its angle without a new kernel argument. The weighted functional note gives an explicit two-variable obstruction to the required holomorphic refactorization. A one-sided term has only one equality zero where the original kernel had two. Symmetrization can restore that double zero, but dividing even the symmetric zero-partition term by the old full kernel introduces product-wheel poles inside the fixed source annulus. Thus the issue is not resolved merely by restoring a Vandermonde. A measurable far-count weight in the final norm does not remove those poles or authorize the reassignment; a new pair-pole theorem or a suitable full resummation would be required.

This is the remaining scope of the interface. The raw whole resummed family has an actual broad product collar and the signed estimate (17). Applying it with \(K\) equal to a large central population still costs \(O(K^2)\); that cost need not be absorbed by an action proportional only to a small original positive population. The multimeasure mixed-core construction must decide its central alphabet, keep its boundary rows and stopping faces, and prove (19) on the ordered broad homotopy before claiming a whole-family action bound. The present construction supplies the required physical radial domain and removes the artificial quadratic regulator loss; it does not assume that final assignment and source theorem.

In particular, an active far factor produced by a later central/far/defect decomposition may be a relative arc or interface current, rather than the original full circle. Its actual far support is distinct from its formal degree. Neither a bound \(K=O(m+\text{far count})\) nor a weighted source estimate turns that factor into a whole-circle Hall–Littlewood alphabet. Its endpoint and interface currents must first be identified with a legal complete one-sided homotopy. Until then, the norm of that active relative current remains explicit and is not supplied by (17).
