# Microscopic cell matching to the triangular profile

Date: 2026-10-23. Regular rational-density cells can be assembled into a determinant-one configuration at every sufficiently large integer rank whose empirical measure tends to the triangle and whose complete regulated force tends to zero in normalized Euclidean norm. Its imaginary height is only $N^{-1+o(1)}$, and its distance from every vector divisor is at least $N^{-1-o(1)}$. The real pointwise pair action tends to the full benchmark value $\operatorname{Re}S_0=\pi\sqrt{15}/10$.

The construction retains the original regulator and the entire modular source. It resolves the local density mismatch of a uniformly repeated half-density cell at the level of an approximate configuration. Its force need not be small on the block interfaces. A global inverse adapted to those interfaces, a nonlinear correction, and a physical-cycle contribution remain unproved. The new deductions await independent review.

The algebraic input is the existence of a regular physical-coupling cell for every pair of color multiplicities at least two, proved in [the rational-cell existence theorem](finite-beta-rational-cell-existence-30.md). The full physical force and pair factor are [the affine pair identity](finite-beta-affine-pair-normal-form.md). The [repeated grouped-cell inverse](finite-beta-grouped-cell-bloch-29.md) applies to a different, constant-density pattern; it is not silently transferred to the configuration constructed here.

## Finite stage

Fix an integer $M\ge2$ and put

$$
L=4M,\qquad
x_p=\frac{p+1/2}{M},\qquad
n_p=2(2M-2p-1),\qquad
k_p=2(2p+1),
\quad 0\le p<M.
\tag{1}
$$

Then $n_p+k_p=L$, $k_p/L=x_p$, and both color counts are at least two. Choose one regular $L$-site cell $q^{(p)}_a$, with binary labels $\epsilon^{(p)}_a\in\{0,1\}$, satisfying

$$
\frac{2\pi}{L}\sum_{b\ne a}
\cot\frac{\pi(q^{(p)}_a-q^{(p)}_b)}L
+2\pi i\bigl(x_p-\epsilon^{(p)}_a\bigr)=0.
\tag{2}
$$

There are $k_p$ labels with $\epsilon=1$. Choose logarithmic representatives with real parts in $[0,L)$ and label them by $a=0,\ldots,L-1$. No ordering condition on equal real parts is needed. Every cell has finite imaginary height and positive distance from its repeated-cell divisors.

Choose real numbers $\gamma_0,\ldots,\gamma_{M-1},\gamma_*$ in $[0,1]$ so that the finite sets

$$
\{\operatorname{Im}q^{(p)}_a+\gamma_p:0\le a<L\}
\quad(0\le p<M),\qquad \{\gamma_*\}
\tag{3}
$$

are pairwise disjoint across different displayed sets. These choices always exist: at each step only finitely many real values are forbidden. Within one cell no new separation requirement is imposed. The imaginary translations leave (2) unchanged.

Define finite constants $B_M\ge1$ and $0<d_M\le1$ so that

$$
|q^{(p)}_a+i\gamma_p-(a+1/2)|\le B_M,
\qquad |\gamma_*|\le B_M,
\tag{4}
$$

and $d_M$ is at most all of the following positive quantities:

* The repeated-cell distance $|q^{(p)}_a-q^{(p)}_b-Lm|$ for distinct repeated sites of a single chosen cell.
* The absolute difference between any two imaginary coordinates belonging to different sets in (3).
* The number $1$.

Only finitely many integer translates need be considered in the first item, because the cell coordinates are bounded. Thus $B_M$ and $d_M$ are well-defined finite-stage constants. No bound uniform in $M$ is presumed.

## Configuration at every rank

Given a large integer $N$, let

$$
K=\left\lfloor\frac{N}{ML}\right\rfloor,
\qquad H=KL,
\qquad R_*=N-MH,
\qquad 0\le R_*<ML.
\tag{5}
$$

For $j=pH+\nu L+a$, with $0\le p<M$, $0\le\nu<K$, and $0\le a<L$, set

$$
Q_j=pH+\nu L+q^{(p)}_a+i\gamma_p,
\qquad \epsilon_j=\epsilon^{(p)}_a.
\tag{6}
$$

For the remaining indices $MH\le j<N$, use

$$
Q_j=j+1/2+i\gamma_*,\qquad \epsilon_j=0.
\tag{7}
$$

Thus every index has the form

$$
Q_j=j+1/2+e_j,\qquad |e_j|\le B_M.
\tag{8}
$$

Finally define the physical additive coordinates

$$
\bar r=\frac1N\sum_{j=0}^{N-1}
\left(\frac{Q_j}{N}-\epsilon_j\right),
\qquad
r_j=\frac{Q_j}{N}-\epsilon_j-\bar r.
\tag{9}
$$

They satisfy $\sum_jr_j=0$ exactly. Consequently $z_j=p^{r_j}$ obeys the original determinant-one constraint.

For sufficiently large $N$ at the fixed stage,

$$
\boxed{
\min_{i\ne j,\,m\in\mathbb Z}|r_i-r_j-m|
\ge\frac{d_M}{N}.
}
\tag{10}
$$

For sites in different blocks, (3) bounds their imaginary difference below by $d_M$ before division by $N$, independently of every integer translate. Within one block, the relevant unscaled differences are repeated-cell differences; nonzero translates by $N$ stay far away because a block has length at most $N/2$ and the coordinate displacements are bounded by $B_M$. The short remainder block has ordinary unit spacing. This also explains why the construction works for every integer $N$, without a divisibility restriction.

The complete source strip is available for large rank: pair imaginary parts are at most $2B_M/N$, and real parts stay in $(-2-o(1),2+o(1))$.

## Approximation of the empirical measure

Let $T(s)=(1-|s|)_+$ and let $\mu_N=N^{-1}\sum_j\delta_{r_j}$, regarded as a probability measure on the complex plane. Use the ordinary Euclidean transport distance to compare it with the real triangular measure $T(s)\,ds$.

At the fixed stage, the associated continuum measure has folded coordinate $x\in[0,1]$ uniformly distributed and color probability $x_p$ on the interval $I_p=[p/M,(p+1)/M]$. Its two lifts are $x$ and $x-1$. Replacing $x_p$ by $x$ costs at most

$$
\sum_p\int_{I_p}|x_p-x|\,dx=\frac1{4M}
\tag{11}
$$

in transport distance, since the two lifts have separation one. The resulting measure is exactly $T(s)\,ds$.

Within a finite cell, transporting each color to its uniform fraction across that cell costs at most $C(L+B_M)/N$. The short remainder and the common shortening of the $M$ blocks cost at most $CML/N$. The stage continuum measure has mean zero, so the mean subtraction in (9) costs no more than the same finite-rank error. Hence

$$
\boxed{
W_1(\mu_N,T\,ds)
\le\frac{C}{M}+C\frac{B_M+ML}{N},
\qquad
|\bar r|\le C\frac{B_M+ML}{N}.
}
\tag{12}
$$

The constants denoted $C$ from now on are independent of the stage and rank, once the configuration lies in the fixed source strip.

## Microscopic cotangent comparison

Extend (8) to all $j\in\mathbb Z$ by $Q_{j+N}=Q_j+N$. The exact finite-rank cotangent sum is the symmetric principal sum over this repeated infinite array:

$$
\frac{2\pi}{N}\sum_{j\ne i}
\cot\frac{\pi(Q_i-Q_j)}N
=2\operatorname{PV}\sum_{j\in\mathbb Z,\,j\ne i}
\frac1{Q_i-Q_j}.
\tag{13}
$$

The omitted same-site images cancel in pairs. The bounded displacement in (8) makes the paired principal sums well-defined.

Suppose $i$ lies in block $p$, at index distance at least $R$ from either end, where

$$
R\ge4B_M+2,
\qquad R\le H/2.
\tag{14}
$$

Compare the actual infinite array with the infinite repetition of cell $p$, aligned so that it agrees with $Q_i$. Their indexed positions agree for $|j-i|<R$, and both differ from the same uniform reference by at most $B_M$. For all remaining indices,

$$
\left|
\frac1{Q_i-Q_j}-\frac1{Q_i-Q_j^{\mathrm{cell}}}
\right|
\le\frac{CB_M}{|i-j|^2}.
\tag{15}
$$

The difference is absolutely summable. Equation (2) consequently gives the bulk estimate

$$
\left|
\frac{2\pi}{N}\sum_{j\ne i}
\cot\bigl(\pi(r_i-r_j)\bigr)
+2\pi i(x_p-\epsilon_i)
\right|
\le\frac{CB_M}{R}.
\tag{16}
$$

The argument of the cotangent in (16) is simply $\pi(r_i-r_j)$; integer lifts and the common mean do not change it. All microscopic neighbors inside the retained block have been summed through the exact cell equation before estimation.

There is also a bound on every site, including the interface and remainder sites. In the same comparison, separate at most $C(B_M+1)$ nearby indices, use the clearance $d_M$ there, and use the summable estimate (15) outside that range. The uniform grid is the reference for a remainder site. This proves a finite stage cap

$$
\left|\frac{2\pi}{N}\sum_{j\ne i}
\cot\bigl(\pi(r_i-r_j)\bigr)\right|
\le H_M,
\qquad
H_M\le C(B_M+1)(1+d_M^{-1}).
\tag{17}
$$

An absolute harmonic sum of the original cotangent terms would introduce a false logarithmic loss. The summable difference of two bounded-displacement arrays is what gives (17).

## Complete regulated force

Retain the original parameters, in particular $\delta_N=\beta/N^2$. The complete normalized force is

$$
f_{N,i}=\frac1N\sum_{j\ne i}
F_{\delta_N}(r_i-r_j),
$$
$$
F_\delta(s)=2\pi\cot\pi s+2\pi is+S_\delta(s),
\qquad
S_\delta=h_\delta+s h_\delta'+v_\delta'.
\tag{18}
$$

The Gaussian average is exactly $2\pi i r_i$, because the trace is zero. For a bulk point in block $p$,

$$
|r_i-(x_p-\epsilon_i)|
\le\frac{C}{M}+C\frac{B_M+ML}{N}.
\tag{19}
$$

The entire modular source has a further useful exact cancellation. For every nonzero integer $m$,

$$
\int T(s)e^{2\pi ims}\,ds=0,
\qquad
\int sT(s)e^{2\pi ims}\,ds=0.
\tag{20}
$$

Normal convergence of the actual complete Fourier series implies

$$
\int S_\delta(r-s)T(s)\,ds=0
\tag{21}
$$

for every $r$ in the chosen source strip. Its first derivative is bounded uniformly in $0\le\delta\le\beta/4$ on a fixed smaller strip. Using (12), and $S_\delta(0)=0$ for the omitted self term, gives

$$
\max_i\left|\frac1N\sum_{j\ne i}S_{\delta_N}(r_i-r_j)\right|
\le\frac{C}{M}+C\frac{B_M+ML}{N}.
\tag{22}
$$

Thus every modular mode and the original regulator have been retained. The source is controlled by an actual empirical-measure estimate, not by substituting a frozen-cell source for it.

At most $2MR+ML$ sites fail the bulk condition (14). Combining (16)–(22) proves

$$
\boxed{
\left(\frac1N\sum_i|f_{N,i}|^2\right)^{1/2}
\le
\frac{C}{M}
+C\frac{B_M+ML}{N}
+C\frac{B_M}{R}
+C H_M\sqrt{\frac{2MR+ML}{N}}.
}
\tag{23}
$$

Increasing the absolute constant in $H_M$ absorbs the bounded Gaussian and source terms at the exceptional sites.

## All-rank diagonal choice

Choose the cell catalog and translations once at each integer stage $M$. Select increasing rank thresholds $N_M$ so large that, whenever $N\ge N_M$,

$$
B_M+d_M^{-1}+M\le N^{1/M},
\tag{24}
$$

and all elementary strip and block-size conditions used above hold. Define the stage at rank $N$ by the largest $M$ with $N_M\le N$, increasing the thresholds further if necessary to make this finite. Then $M=M(N)\to\infty$, and every stage constant in (24) is $N^{o(1)}$.

Take $R=\lfloor\sqrt N\rfloor$. Equation (23) yields

$$
\boxed{
\left(\frac1N\sum_i|f_{N,i}|^2\right)^{1/2}\longrightarrow0
\qquad(N\to\infty\text{ through all integers}).
}
\tag{25}
$$

The number of exceptional interface sites is $N^{1/2+o(1)}$. Away from them the force bound tends to zero uniformly. The same choice gives

$$
\boxed{
\mu_N\longrightarrow T(s)\,ds,\qquad
\max_i|\operatorname{Im}r_i|\le N^{-1+o(1)},\qquad
\min_{i\ne j,\,m\in\mathbb Z}|r_i-r_j-m|
\ge N^{-1-o(1)}.
}
\tag{26}
$$

These statements make no assumption about a uniform cell inverse as the local period grows. The slowly growing stage is necessary because the general existence theorem supplies no quantitative bound on all chosen cell heights and clearances.

## Real pointwise action

The affine pair identity gives, on these actual configurations,

$$
\log|W_\delta(p^s)|
=2\operatorname{Re}S_\delta
+\operatorname{Re}[i\pi s^2+s h_\delta(s)+v_\delta(s)]
+2\log|2\sin\pi s|.
\tag{27}
$$

The Gaussian real part is $O(B_M/N)$ after normalization by $N^2$. The smooth affine and periodic source averages tend to zero by (12), (20), and the same uniform derivative bounds used above. The vector term can be compared directly with the uniform folded grid.

For circular index separation greater than $4B_M+2$, integrating the logarithmic derivative of the sine along the displacement from the uniform grid gives a logarithm difference at most $CB_M/|i-j|_{\mathrm{circ}}$. Summing these pairs costs $CNB_M\log(N+1)$. The remaining $O(N(B_M+1))$ pairs have unscaled separation bounded by $C(B_M+1)$ and bounded below by $d_M$. Their logarithm difference costs at most $C[1+\log(B_M+1)+|\log d_M|]$ per pair. Therefore

$$
\begin{aligned}
\frac1{N^2}\left|
\sum_{i<j}2\log|2\sin\pi(r_i-r_j)|
-N\log N\right|
\le{}&
\frac{C(B_M+1)}N\\
&\times\bigl[\log(N+1)+\log(B_M+1)+|\log d_M|+1\bigr].
\end{aligned}
\tag{28}
$$

Here $N\log N$ is the exact log squared Vandermonde of the uniform $N$-grid. The lower divisor guard is used only for the finitely many microscopic neighbors; it is not replaced by an unproved uniform density bound.

Under (24), the right side of (28) tends to zero. Consequently the complete physical pair action obeys

$$
\boxed{
\frac1{N^2}\sum_{i<j}
\log|W_{\delta_N}(p^{r_i-r_j})|
\longrightarrow\operatorname{Re}S_0
=\frac{\pi\sqrt{15}}{10}.
}
\tag{29}
$$

The already fixed Cartan, Weyl, and trace-coordinate factors have at most $O(N\log N)$ logarithmic size at the same fugacities, so they do not alter this pointwise quadratic rate. Equation (29) is a modulus evaluation of a density at the displayed configuration. It does not identify a logarithmic phase, an integrated contribution, or an index coefficient.

## Remaining interface problem

The construction supplies exact local microscopic equilibria at the correct varying rational densities, a microscopic pole guard, the complete pointwise action, and an all-rank vanishing Euclidean force remainder. It leaves a small population of interfaces where the force can be of finite stage size. The fixed-pattern Bloch inverse does not control those interfaces, nor the interaction of cells whose period and density change.

A stationary-point theorem still requires a global inverse or an interface resummation compatible with the localized remainder in (23), followed by a nonlinear correction in a domain that retains (10). The original signed cycle, the integrated normalization, competing configurations, and coefficient-window extraction remain additional obligations. The approximate construction does not by itself settle the benchmark or the universal entropy claim.
