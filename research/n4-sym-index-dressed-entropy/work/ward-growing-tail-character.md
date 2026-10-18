# Character bound in a growing tail window

The complete paired-current reduction gives a uniform character estimate for tails that grow as a small power of the external degree. For every fixed exponent $\alpha<1/6$, the character hypothesis of [ward-physical-character.md](ward-physical-character.md), equation (17), holds with exponential base $B=1$ throughout $|\tau|\leq d^\alpha$. The prefactor may depend on the fixed strict parameter radii. The proof keeps the scalar oscillator recurrence exact and estimates only its active error. It does not sum all tails. This derivation is new exploration and awaits independent review.

## Statement

Fix $0<\alpha<1/6$ and strict radii $\rho,Q,U<1$. For $\tau\vdash b$, set $\mu=(d-b,\tau)$ whenever this is a partition, and let $f^\lambda=\dim\lambda$. Then there is a degree- and shape-independent constant $A_\alpha(\rho,Q,U)$ such that

$$
\boxed{
\|X_{(d-b,\tau)}\|_{\rho,Q,U}
\leq A_\alpha(\rho,Q,U)\,p(d)f^{(d-b,\tau)}
\qquad(b\leq d^\alpha).
}
\tag{1}
$$

Thus, for example, the concrete window $b\leq d^{1/7}$ satisfies the requested estimate with universal base $B=1$, independent of the closing tangential radii. Only its prefactor and the onset of the asymptotic estimate may deteriorate as those radii approach one.

There is a stronger comparison. Write

$$
J_{d,\mu}=\operatorname{Tr}_{\Lambda_d}\mathsf K_\mu
=\sum_{\nu\vdash d}\chi^\mu(\nu),\qquad
R_\infty=(\xi;q)_\infty(\xi u;u)_\infty.
$$

For sufficiently large $d$, uniformly over $b\leq d^\alpha$ and $\tau\vdash b$,

$$
\boxed{
\|X_{(d-b,\tau)}-R_\infty J_{d,(d-b,\tau)}\|_{\rho,Q,U}
\leq f^\tau p(d)e^{-c d^{1/4}},
}
\tag{2}
$$

with $c>0$ depending on the fixed radii and $\alpha$. The scalar term in (2) satisfies

$$
|J_{d,\mu}|\leq p(d)f^\mu
\tag{3}
$$

for every shape, directly from $|\chi^\mu(\nu)|\leq f^\mu$.

## Quantitative paired-current budget

Choose larger strict radii $\rho_*,Q_*,U_*$, with $Q_*,U_*\geq1/2$ and quadratic irrational logarithmic ratio as in [ward-fixed-mark.md](ward-fixed-mark.md). All constants denoted $C_*,c_*$ below depend only on this fixed choice. Put $|h|=e^{-\varepsilon}$, $0<\varepsilon\leq1$.

Let $b$ bound the total positive box weight of a mixed block in [ward-fixed-multimode-degree.md](ward-fixed-multimode-degree.md). A primitive mode has its usual mode weight, and an analytic one-cell current has weight one. The following bound makes the previously fixed-$b$ reduction quantitative:

$$
\mathfrak C(b,\varepsilon)
=\exp\left[C_*(b+1)^2\log\frac{b+2}{\varepsilon}\right].
\tag{4}
$$

It bounds the complete analytic coefficient cost of one active reduction, including its finite normal-order branches, all thermal sums, the nested contour factors, and the scalar recurrence used afterward. This is a deliberately loose budget. The points establishing (4) are given next.

### Source conversion

[ward-source-growth.md](ward-source-growth.md) proves that the finite source lifts of a primitive mode $m$ have coefficient norm

$$
B_m\leq C_*e^{25m^2},
\qquad \delta_m=(16m)^{-1},
\tag{5}
$$

where $\delta_m$ is their analytic radius reserve. For a general analytic content ratio $f(0)=1$, the lift norm is at most $C_*e^{25m^2}$ times the supremum of $\prod_{i=1}^m f(z_i)^n-1$ on the larger disc.

Along one branch, an original primitive raising letter pays this source cost at most once. Its identity branch remains the same primitive letter and pays no $B_m$. Once its source branch is selected, the letter becomes analytic one-cell currents. No contraction creates a primitive letter. If the converted weights are $m_1,\ldots,m_s$, then

$$
\sum_i m_i\leq b,\qquad \sum_i m_i^2\leq b^2,
$$

so all source coefficients along the branch cost at most

$$
C_*^b e^{25b^2}.
\tag{6}
$$

Charging (5) again at every thermal stage would incorrectly replace this by a cubic exponent in $b$.

### Contraction and branch count

Each contraction reduces the balanced box weight by at least one, so a branch has at most $b$ contractions. Primitive/analytic contraction has at most $m^2$ displayed terms and coefficient mass at most $2^{m-1}$ before the bounded exchange factors, by [ward-mode-contraction.md](ward-mode-contraction.md). Its adjoint has the same form, up to fixed-torus factors bounded by $C_*m$.

There are at most $2b$ current letters at any stage. An overly generous count of all choices of contraction positions, source selections, Cartan summands and residual words is $(C_*b)^{C_*b^2}$. This already includes the at most $b$ thermal stages. It is finite because neither a contraction nor a source conversion increases the box weight; there is no count of individual vertical Taylor coefficients. The latter have been summed in analytic source lifts and divided differences.

At most $b$ new Cartan factors are introduced. Moving each to the outside crosses at most $2b$ current positions. Thus at most $2b^2$ scalar exchange factors need to be bounded. On the nested discs below each has a fixed bound, so their cost is at most $C_*^{2b^2}$.

### Contour and thermal sum

Use one new contour level for a contraction and, if necessary, one for the source radius reserve at its thermal stage. There are at most $2b+1$ levels. A sufficient common ratio is

$$
\sigma=\frac{c_*\varepsilon}{(b+1)^4},\qquad
s_j=\sigma^{j+1},\qquad 0\leq j\leq2b.
\tag{7}
$$

The fixed fourth power accommodates the source reserve $16m$, the sum of at most $m-1$ residual contents in a divided difference, and the product of at most $b$ Cartan ratios. On every larger disc used by a source lift, the adjusted ratio

$$
f(x)=r(x)\prod_{j}\zeta(x/z_j)
$$

therefore satisfies $\|f-1\|\leq c_*\varepsilon/(b+1)$ after reducing $c_*$ if needed. Here the norm is an analytic coefficient norm on a fixed reserve disc; the elementary estimates for $r$ and $\zeta$ are uniform on the selected parameter torus.

A thermal stage of positive weight $w$ consequently has a majorant of the form

$$
C_*^s e^{25\sum_{i=1}^s m_i^2}
(1+n\varepsilon)^s e^{-wn\varepsilon/2},
\tag{8}
$$

where $s$ is the number of primitive letters converted at that stage. Each source contributes at most one polynomial factor in $n\varepsilon$; the analytic current factors contribute only to the exponential already absorbed by the thermal margin. The converted letters are disjoint between stages. Summing (8) over $n\geq1$ costs at most

$$
\varepsilon^{-1}C_*^{s+1}s!
$$

times its source coefficient factor. Over all stages, $\sum s\leq b$, giving at most $\varepsilon^{-b}C_*^{2b}b!$ in addition to (6).

The normalized logarithmic contour measures have no radius cost. Divided differences lose one content degree and their explicit degree-one factors restore it. A final Cartan replacement costs at most $s_{2b}^{-1}$, whose logarithm is

$$
O_*(b\log((b+2)/\varepsilon)).
$$

Analytic Taylor norms use fixed reserves at each step; their accumulated finite-variable factors are bounded by the branch budget above. This proves (4) for a direct active reduction.

### Scalar recurrence

The exact multimode recurrence is retained, rather than estimated together with its scalar main term. Its error recurrence has at most $2^b$ terms at a step, coefficient sum at most $8^b b!$, and thermal denominator cost at most $C_*\varepsilon^{-1}$. Its depth is at most $b$. Thus its additional logarithmic cost is at most

$$
C b^2\log(b+2)+C b\log(1/\varepsilon),
$$

which is absorbed into (4). No factor from this estimate is placed in front of the exact scalar oscillator main term.

## Uniform cutoff estimate

Let $\Pi$ cut at Durfee side $L$. Assume

$$
2b+1\leq L\leq\varepsilon^{-1},\qquad
L\geq C_*(b+1)\log\frac{b+2}{\varepsilon}.
\tag{9}
$$

All intermediate corners then lie inside the smallest circle in (7), and the Cartan currents are uniformly close to $a=qu$. The simultaneous-scaling cancellation of [ward-fixed-multimode-degree.md](ward-fixed-multimode-degree.md) gives the high-Durfee active contribution

$$
\mathfrak C(b,\varepsilon)\,
\mathcal Z(e^{-\varepsilon})e^{-c_*L}.
\tag{10}
$$

The small-Durfee estimate can also be made uniform in the word weight. The prefix-strip and Newton bounds in [ward-mark-cost.md](ward-mark-cost.md) give, for a closed word of total positive weight at most $b$, external degree $n$, and Durfee side at most $L$,

$$
\sum_{\text{closed paths}}|\text{undecorated path weight}|
\leq
\exp[C_*b\log(L+b+2)]
[C_*(n+b+1)]^{C_*b(L+b+1)}.
\tag{11}
$$

Partition norm factors telescope around the closed path. Each primitive letter is expanded by Newton's identity and a legal-prefix vertical-strip sum; its coefficient mass is exponential in its mode, and the total absolute mode weight is at most $2b$. One-cell analytic letters use the same base edges. The number of possible intermediate endpoints is at most $(2L+2b+1)^{2b}$. These facts give (11) directly; its scalar decorations are kept separately in (4).

Splitting $e^{-\varepsilon n}$ into two equal factors absorbs the degree power in (11). The Durfee generating bound on the other half then gives the thermal estimate

$$
\exp\left[
C_*b(L+b+1)
\log\frac{(b+1)(L+b+2)}{\varepsilon}
\right].
\tag{12}
$$

This is the explicit version of the fixed-word cutoff estimate; [ward-variable-tail.md](ward-variable-tail.md) records the same interface. It applies also to every cutoff boundary term, by enlarging $L$ by at most a fixed multiple of $b$.

For

$$
\mathcal D_\gamma(h)
=\mathcal M_\gamma(h)
-\gamma!\prod_m\left(\frac{h^m}{1-h^m}\right)^{\gamma_m}\mathcal T(h),
\qquad \sum_m m\gamma_m\leq b,
$$

the full recombined bound is therefore

$$
\boxed{
|\mathcal D_\gamma(h)|
\leq\mathfrak C(b,\varepsilon)
\left\{
\mathcal Z(e^{-\varepsilon})e^{-c_*L}
+\exp\left[C_*b(L+b+1)
\log\frac{(b+1)(L+b+2)}{\varepsilon}\right]
\right\}.
}
\tag{13}
$$

This estimate is uniform in all phases on the chosen larger parameter torus. Only the recombined holomorphic trace is used for parameter coefficient extraction.

## Growing marked range

For $h$-coefficient degree $d$, choose

$$
\varepsilon=\sqrt{\frac{\pi^2}{6d}},\qquad
L=\lceil d^{1/3}\rceil,\qquad
b\leq d^\alpha,\qquad \alpha<1/6.
\tag{14}
$$

The contour condition (9) holds for sufficiently large $d$. The logarithm of (4) is

$$
O_*(d^{2\alpha}\log d)=o(d^{1/3}),
$$

while the logarithm in (12) is

$$
O_*(d^{\alpha+1/3}\log d)=o(\sqrt d).
$$

Using $\mathcal Z(e^{-\varepsilon})\leq e^{\pi^2/(6\varepsilon)}$ and $p(d)\geq c d^{-1}e^{2\pi\sqrt{d/6}}$, Cauchy extraction in $h$ and the parameters yields

$$
\boxed{
\sup_{\sum m\gamma_m\leq d^\alpha}
\|[h^d]\mathcal D_\gamma\|_{\rho,Q,U}
\leq p(d)e^{-c d^{1/3}}
}
\tag{15}
$$

for sufficiently large $d$. The scalar case $\gamma=0$ has zero error in (15).

The scalar trace can next be replaced by $R_\infty\mathcal Z$. Its known coefficient error is at most $Cp(n)e^{-c n^{1/4}}$. The global partition-ratio bound and a split at $n=d/2$ give, uniformly in $\gamma$,

$$
\left\|[h^d]
\gamma!\prod_m\left(\frac{h^m}{1-h^m}\right)^{\gamma_m}
(\mathcal T-R_\infty\mathcal Z)\right\|
\leq C\gamma!(C\sqrt d)^{\sum\gamma_m}
\prod_m m^{-\gamma_m}p(d)e^{-c d^{1/4}}.
\tag{16}
$$

Since $\sum m\gamma_m\leq d^\alpha$ with $\alpha<1/6$, the logarithm of the prefactor in (16) is $O(d^\alpha\log d)=o(d^{1/4})$. Combining (15) and (16) gives the uniform marked comparison

$$
\sup_{\sum m\gamma_m\leq d^\alpha}
\left\|[h^d]\left(
\mathcal M_\gamma-
R_\infty\gamma!\prod_m\left(\frac{h^m}{1-h^m}\right)^{\gamma_m}\mathcal Z
\right)\right\|
\leq p(d)e^{-c'd^{1/4}}.
\tag{17}
$$

## Character transfer

The stable character polynomial for $\mu=(d-b,\tau)$ has factorial-moment coefficients

$$
c_{\tau,\gamma}
=\frac{(-1)^{b-r}}{\gamma!}
\chi^{\tau/(1^{b-r})}(\nu_\gamma),
\qquad r=\sum_m m\gamma_m\leq b.
\tag{18}
$$

This expansion is proved in [ward-fixed-tail-character.md](ward-fixed-tail-character.md). A standard-tableau deletion bounds the skew dimension by $f^\tau$, and hence

$$
\sum_\gamma|c_{\tau,\gamma}|
\leq f^\tau\sum_{j=0}^b\frac{\binom bj}{j!}
\leq f^\tau e^{2\sqrt b}.
\tag{19}
$$

[ward-variable-tail.md](ward-variable-tail.md) gives this exact error-transfer sum and its Laguerre-polynomial form. Applying (19) to (17) preserves the stretched-exponential decay, proving (2). The scalar marked terms recombine exactly into $R_\infty\operatorname{Tr}\mathsf K_\mu$; there is no absolute character-polynomial estimate in that main term.

Finally, the hook formula gives

$$
f^{(d-b,\tau)}
=\binom db f^\tau R_{d,\tau},\qquad
R_{d,\tau}\geq\frac{d-2b+1}{d-b+1}
\quad(d\geq2b).
\tag{20}
$$

For $b\leq d^\alpha$ and large $d$, (20) is at least $f^\tau/2$. Equations (2) and (3) consequently imply (1) with prefactor $\|R_\infty\|+1$ after a sufficiently large fixed-radii onset. There are only finitely many remaining degrees and shapes in the specified window. Enlarging the prefactor covers them, using the established holomorphy of each finite trace.

## Reach and limitation

This is a uniform growing-tail result, not merely a diagonal choice of an unspecified slowly growing window. It proves the exact requested character form, with $B=1$, on every fixed power window below exponent $1/6$. It also includes all tail shapes within that window; no assumption on tail Durfee side is used.

The present absolute error budget requires a cutoff satisfying, schematically,

$$
b^2\log(d+b)\ll L,
\qquad
bL\log(d+b)\ll\sqrt d.
\tag{21}
$$

Their simultaneous feasibility leads to $b^3\log^2(d+b)\ll\sqrt d$. The exponent $1/6$ is therefore a limitation of this quantitative cutoff proof. It is not a lower bound or a counterexample for the character trace.

The remaining tails $b>d^\alpha$ are still uncontrolled by (1). There is a sharper shape profile for the source cost. Let $r$ be the tail Durfee side and let $h_1,\ldots,h_r$ be its principal diagonal hook lengths. A nonzero stable skew-character coefficient forces its cycle partition to be weakly majorized by $(h_1,\ldots,h_r)$: a ribbon contains at most one cell of each content, so the union of the largest $j$ ribbons contains at most $\sum_i\min(j,n_i)$ cells, where $n_i$ are the content multiplicities of $\tau$. These partial sums are exactly $\sum_{i\leq j}h_i$. Consequently the source sum of squares is at most $\sum_i h_i^2$, while

$$
\kappa_*(\tau)=\sum_{i=1}^r i h_i.
$$

The shape calculation in [ward-variable-tail.md](ward-variable-tail.md) makes the residual thin-arm cost explicit. With $x_i=\tau_i-r$ and $y_i=\tau'_i-r$ for $i\leq r$,

$$
\sum_i h_i^2
\leq8\kappa_*(\tau)+4\sum_{i=1}^r(x_i^2+y_i^2).
\tag{22}
$$

In every fixed bounded-aspect class $\tau_1,\ell(\tau)\leq A r$, this source profile is at most $C_A\kappa_*(\tau)$. Long rows, long columns, and elongated rectangles retain a larger arm contribution. The other branch and cutoff costs have not yet been reduced to the physical shape penalty. Thus the full all-tail hypothesis remains open, with thin tails requiring additional cancellation or a direct resummation.
