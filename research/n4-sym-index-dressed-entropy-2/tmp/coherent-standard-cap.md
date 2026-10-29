# A fixed target average and its full source cost

Date: 2026-10-28. Fifteenth analytic batch, starting from `e8f2f40`. Status: a complete fixed-domain target-average estimate and an actual original-gauge variation obstruction, awaiting independent review. The entry and fifteenth coordination were read in full. No parameter scan or unchanged-proof rerun was used.

The complete original weighted period-and-proper-face variation is pressure-equivalent to the original gauge total variation when the centered auxiliary disks have subquadratic total logarithmic cost. A fixed disk therefore removes the large artificial cost of an extremely small twist domain. It does not remove the signed original-index problem: on the actual supporting family this original gauge variation has lower quadratic rate strictly above $7/120$, while the complete isolated standard sum has rate $P_0<7/250$.

The pole-free compensated full-period carrier has a corresponding fixed-domain bound with every source mode retained. Its complete Cauchy determinant cancels all apparent coordinate denominators simultaneously. This controls the original corner representative before localization; it does not bound the separate currents created by a geometric localization or assign a root that leaves a spatial cell to its old cell.

## Physical source and auxiliary domain

Use the original repeated-flavor equal-nome supporting sequence of [the complete standard theorem](../work/soft-regulator-pressure.md), including its selected common real perturbation. Put $d=N-1$, fix $z_N=1$, and retain
\[
I_N=c_N\int_{\mathbb T^d}\mathcal W_N\,d\mu,
\qquad c_N=\frac{\mathcal I_1^d}{N!},
\qquad T_i\mathcal W_N=A_i\mathcal W_N,
\qquad T_jA_i=A_i.
\tag{1}
\]
All factors and the original single $SU(N)$ subtraction remain. Let
\[
\mathbb D_{\mathbf r}
=\prod_{i=1}^d\{|\kappa_i-1|<r_i\},
\qquad 0<r_i\le r_*<\frac14,
\qquad d\nu_{\mathbf r}
=\prod_i\frac{d^2\kappa_i}{\pi r_i^2}.
\tag{2}
\]
The main case is one fixed $r_i=r$. Anisotropic disks are permitted under
\[
\boxed{\sum_{i=1}^d\log\frac1{r_i}=o(N^2).}
\tag{3}
\]
No individual standard root is required to stay in a selected chart throughout (2).

For $A\in\mathbb C$, define
\[
R(A,\kappa)=\frac{1+|\kappa A|}{|1-\kappa A|}.
\]
The elementary uniform bound is
\[
\boxed{
\int_{|\kappa-1|<r}R(A,\kappa)
\frac{d^2\kappa}{\pi r^2}
\le K(r):=5+\frac4r.}
\tag{4}
\]
For $A\ne0$, put $a=A^{-1}$. Then
\[
R=\frac{|a|+|\kappa|}{|a-\kappa|}
\le1+\frac{2(1+r)}{|a-\kappa|}.
\]
The normalized integral of $|a-\kappa|^{-1}$ over the radius-$r$ disk is at most $2/r$. This follows directly by integrating the areas of intersections with disks centered at $a$; their area is at most the smaller of the two disk areas. The case $A=0$ has $R=1$. Thus (4) is uniform even when $A$ becomes very large or small. The pole itself is area-integrable.

## Complete original face variation

Use the actual original carrier
\[
\Psi_{\boldsymbol\kappa}
=\frac{\mathcal W_N}{\prod_i(1-\kappa_iA_i)}\,d\mu.
\tag{5}
\]
Expand every original period face into its original corners. For a face set $S$ and a corner set $L\subseteq S$, its pulled-back integrand has coefficient
\[
(-1)^{|L|}\kappa_S(1-\boldsymbol\kappa)_{S^c}A_L.
\]
This is the complete weighted period-and-proper-face identity, including $S=\varnothing$ and all $S\subsetneq[d]$. No boundary current has been removed.

Define its total variation after this complete pullback and target average by
\[
\mathfrak V_N^{\rm face}(\mathbf r)
=|c_N|\int_{\mathbb T^d}|\mathcal W_N|
\int_{\mathbb D_{\mathbf r}}
\prod_{i=1}^d
\frac{|1-\kappa_i|+|\kappa_i|(1+|A_i|)}
{|1-\kappa_iA_i|}
\,d\nu_{\mathbf r}\,d\mu.
\tag{6}
\]
At each coordinate the numerator is the sum of the absolute values of the three terms
\[
(1-\kappa_i)+\kappa_i-\kappa_iA_i
=1-\kappa_iA_i.
\]
It is therefore at least the denominator. It is also at most
\[
(1+2r_i)(1+|\kappa_iA_i|).
\]
Writing
\[
\operatorname{TV}_N
=|c_N|\int_{\mathbb T^d}|\mathcal W_N|\,d\mu,
\]
independence of the target coordinates and (4) give the exact sandwich
\[
\boxed{
\operatorname{TV}_N
\le\mathfrak V_N^{\rm face}(\mathbf r)
\le\operatorname{TV}_N
\prod_{i=1}^d(1+2r_i)K(r_i).}
\tag{7}
\]
Under (3), the logarithm of the final product is $o(N^2)$. Thus the lower and upper quadratic rates of this complete face variation equal the corresponding rates of the actual original gauge variation. This is a whole-current normalization statement, not a count of residues or an inverse-determinant estimate.

The signed sum is exactly the original source pointwise before any modulus. The bound also proves joint absolute integrability of its expanded corner terms on the fixed target domain. Consequently the identity extends through the auxiliary crossing sets by Fubini, without choosing a separate value for an individual singular face. If a later localization moves roots between spatial clusters, every resulting crossing tube and joining face must remain; (7) does not bound their separate masses.

## An actual supporting variation barrier

Write the complete physical single-letter coefficient as
\[
f_{N,m}=1-
\frac{(1-x_N^m)(1-u_N^m)^2}{(1-p_N^m)^2}
=x_N^m+g_{N,m}.
\tag{8}
\]
The original source representation, including the single $SU(N)$ subtraction, is
\[
\operatorname{TV}_N
=\frac1{N!}\int_{\mathbb T^N}
|\Delta(\mathbf z)|^2
\exp\!\left[
\sum_{m\ge1}\frac{\operatorname{Re}f_{N,m}}m
(|p_m(\mathbf z)|^2-1)\right]d\mu_N.
\tag{9}
\]
The extra common phase in passing from $d$ to $N$ variables integrates to one, because the complete source depends only on ratios. Equation (9) therefore uses the same original Haar pullback and normalization as (1).

Take the probability density
\[
d\rho(\theta)=\frac{1+\cos\theta}{2\pi}\,d\theta.
\tag{10}
\]
Its only nonzero positive Fourier coefficient is $\widehat\rho(1)=1/2$, and its relative entropy against the uniform circle measure is finite and at most $\log2$. Under the independent law $\rho^{\otimes N}$,
\[
\mathbb E|p_m|^2
=N+N(N-1)|\widehat\rho(m)|^2,
\qquad
\mathbb E\log|\Delta|^2=-\frac{N(N-1)}4.
\tag{11}
\]
The latter identity follows from the integrable Fourier series of the logarithmic sine kernel. The full chiral source series is absolutely convergent at every finite rank. Thus Gibbs' inequality applied directly to (9) gives
\[
\begin{aligned}
\log\operatorname{TV}_N\ge{}
&\frac{N(N-1)}4(\operatorname{Re}f_{N,1}-1)
+(N-1)\operatorname{Re}\sum_{m\ge1}\frac{f_{N,m}}m\\
&-\log N!-N D(\rho\Vert d\theta/(2\pi)).
\end{aligned}
\tag{12}
\]
Every source mode is present in the second term. Since
\[
\sum_m\frac{f_{N,m}}m
=-\log(1-x_N)+\sum_m\frac{g_{N,m}}m,
\qquad |g_{N,m}|\le16\,4^{-m},
\]
that term is $O(N)$ on the stated supporting family, where $x_N$ tends to the nontrivial eighteenth root $e^{i\pi/9}$. No source tail has been discarded. Therefore
\[
\boxed{
\liminf_N\frac1{N^2}\log\operatorname{TV}_N
\ge\frac{\operatorname{Re}f_{\infty,1}-1}{4}.}
\tag{13}
\]

Here
\[
x_\infty=e^{i\pi/9},\qquad
p_\infty=\frac14e^{-5\pi i/12},\qquad
u_\infty=\frac14e^{19\pi i/36}.
\]
Let $\epsilon=\pi/36$ and write
\[
\frac{1-u_\infty}{1-p_\infty}=c-id.
\]
Elementary rational bounds give
\[
\frac{959}{1000}<c<\frac{961}{1000},\qquad
\frac{513}{1000}<d<\frac{515}{1000},\qquad
\sin(4\epsilon)>\frac{342}{1000},
\qquad \cos(4\epsilon)>\frac9{10}.
\tag{14}
\]
The [new exact interval certificate](coherent-corner-certificate.py) verifies these inequalities using rational square-root brackets, alternating Taylor bounds, and $3.14159<\pi<3.14160$. It evaluates no parameter grid.

Since $0<c<1$,
\[
\begin{aligned}
\operatorname{Re}g_{\infty,1}
&=(1-\cos4\epsilon)(1-c^2+d^2)
+2cd\sin4\epsilon\\
&>2\frac{959}{1000}\frac{513}{1000}\frac{342}{1000}
>\frac13.
\end{aligned}
\]
Combining this with (13)–(14) proves
\[
\boxed{
\liminf_N\frac1{N^2}\log\mathfrak V_N^{\rm face}(\mathbf r)
=\liminf_N\frac1{N^2}\log\operatorname{TV}_N
>\frac7{120}>P_0.}
\tag{15}
\]
The last comparison uses the inherited certified $P_0<7/250$ from [the basic-pressure calculation](supporting-standard.md). Equation (15) is a lower bound for a complete absolute variation estimator, not for $|I_N|$ or for the signed Bethe remainder. It excludes the proposed strategy of obtaining a below-$P_0$ bound merely by enlarging the target disk and taking absolute values of the entire original face family.

## Compensated full-period variation

The [pole-free dual-theta construction](bethe-dual-theta-period.md) has
\[
S_{\boldsymbol\kappa}
=\prod_i\frac{\theta_p(z_i/\kappa_i)}{\theta_p(z_i)},
\qquad
\widetilde\Psi_{\boldsymbol\kappa}
=\frac{\mathcal W_N S_{\boldsymbol\kappa}}
{\prod_i(1-\kappa_iA_i)}\,d\mu.
\tag{16}
\]
Its full alternating corner sum equals $\mathcal W_N S_{\boldsymbol\kappa}\,d\mu$. The physical period is holomorphic throughout (2), so centered averaging recovers $I_N$ exactly. The same construction retains the original proper-face contribution by its full conversion identity; no original face has been declared zero.

Let $\mathfrak V_N^\theta(\mathbf r)$ be the area average of the sum of the absolute values of all its $2^d$ pulled-back full-period corners. Then
\[
\mathfrak V_N^\theta
=|c_N|\int_{\mathbb T^d}|\mathcal W_N|
\int_{\mathbb D_{\mathbf r}}
|S_{\boldsymbol\kappa}|\prod_iR(A_i,\kappa_i)
\,d\nu_{\mathbf r}\,d\mu.
\tag{17}
\]
The signed sum of these corners is $\mathcal W_N S_{\boldsymbol\kappa}$, and $\langle S_{\boldsymbol\kappa}\rangle=1$ pointwise away from the removable coordinate collision. Applying the triangle inequality only after the complete corner sum and target average therefore gives
\[
\mathfrak V_N^\theta(\mathbf r)\ge\operatorname{TV}_N.
\tag{17a}
\]
Thus the actual variation barrier (15) also applies to the compensated complete-corner estimator, independently of the upper bound below.

The uniform divided derivative has the exact form
\[
\frac{\theta_p(z_i/\kappa_i)}{\theta_p(z_i)}
=1+(\kappa_i-1)\frac{H_i(z_i,\kappa_i)}{1-z_i},
\qquad |H_i|\le H_*.
\tag{18}
\]
The bound holds for the compact physical nome family, $|z_i|=1$, and the entire fixed target disk. The original vector zero cancels each apparent coordinate pole. Expanding the product in (18) and using (4) independently in every target coordinate yields
\[
\mathfrak V_N^\theta
\le\left(\prod_iK(r_i)\right)
|c_N|\sum_{J\subseteq[d]}
H_*^{|J|}\prod_{i\in J}r_i
\int_{\mathbb T^d}
\frac{|\mathcal W_N|}{\prod_{i\in J}|1-z_i|}\,d\mu.
\tag{19}
\]

Use the complete scalar Cauchy determinant, before taking its modulus:
\[
D_N(\mathbf z)=\det\left[\frac1{1-x_Nz_i/z_j}\right]_{i,j=1}^N,
\qquad
c_N\mathcal W_N
=\frac{(1-x_N)e^{-G_N}x_N^{-N(N-1)/2}}{N!}
D_N\exp\!\left[\sum_m\frac{g_{N,m}}m|p_m|^2\right],
\tag{20}
\]
where $G_N=\sum_mg_{N,m}/m$. For every subset $J$, subtract row $N$ from each row $i\in J$. The exact difference
\[
\frac1{1-x_Nz_i/z_j}-\frac1{1-x_N/z_j}
=\frac{x_N(z_i-1)/z_j}
{(1-x_Nz_i/z_j)(1-x_N/z_j)}
\]
divides by all $1-z_i$ simultaneously. With $a_N=1-|x_N|$,
\[
\left|\frac{D_N}{\prod_{i\in J}(1-z_i)}\right|
\le N^{N/2}a_N^{-N-|J|}.
\tag{21}
\]
No coordinate divisor or coincident-anchor current is omitted by this algebraic row operation.

For a probability measure $\mu$ on the physical gauge circle, retain the entire regular-source action
\[
E_N(\mu)
=\sum_{m\ge1}\frac{\operatorname{Re}g_{N,m}}m
|\widehat\mu(m)|^2.
\tag{22}
\]
Equations (19)–(21) give the explicit complete estimate
\[
\boxed{
\begin{aligned}
\mathfrak V_N^\theta(\mathbf r)\le{}
&\frac{2e^{|G_N|+\delta_NN(N-1)/2}}{N!}
N^{N/2}a_N^{-N}
\prod_{i=1}^d\left[K(r_i)
\left(1+\frac{H_*r_i}{a_N}\right)\right]\\
&\times\exp\!\left[N^2\sup_\mu E_N(\mu)\right].
\end{aligned}}
\tag{23}
\]
Since $\delta_N\to0$, $\log a_N^{-1}=O(\log\log N)$, and (3) holds, every factor outside the last exponential has subquadratic logarithm. The complete source coefficients converge with the uniform summable majorant $16\,4^{-m}/m$. Hence
\[
\boxed{
\limsup_N\frac1{N^2}\log\mathfrak V_N^\theta
\le E_*:=\sup_\mu E_\infty(\mu)
\le16\log(4/3).}
\tag{24}
\]
The crude final constant is optional; the source functional in (22) is the retained cost. In fact (10) and (14) give
\[
\boxed{E_*\ge E_\infty(\rho)
=\frac{\operatorname{Re}g_{\infty,1}}4
>\frac1{12}>P_0.}
\tag{25}
\]
This is an obstruction to the displayed post-Hadamard source-envelope estimate. The stronger original-face statement (15) concerns actual original gauge variation and does not depend on Hadamard's inequality.

## Coherent remainder boundary

Let $S_N$ be the already evaluated complete isolated standard sum, and let $\mathfrak R_N=I_N-S_N$ be the actual complete remainder of [the global original-chain construction](global-bethe-incidence-chain.md). The exact fixed-domain average and the triangle inequality imply
\[
|\mathfrak R_N|\le\mathfrak V_N^\theta+|S_N|,
\qquad
\limsup_NN^{-2}\log|\mathfrak R_N|
\le\max(E_*,P_0)=E_*.
\tag{26}
\]
This bound retains every current through the exact original identity, but is no improvement of the original source-modulus estimate. Equation (15) explains why simply replacing the small average by a fixed one does not produce the needed signed pressure theorem.

The one-label integer-cover cap remains exactly $-b_N$ with rate $P_0$. Extending such a local cancellation to every standard endpoint was considered, but even a consistent all-standard zero-germ packet would leave an exterior equal to the complete original period. No all-standard cap assignment is used as an estimate here. The new quantitative result is instead the complete fixed-domain comparison (7), together with its explicit supporting variation barrier (15).

Neither (15) nor (25) lower-bounds the signed index, the actual signed complement, or the four-charge coefficient array. A successful continuation must estimate a coherent signed grouping or deform the physical gauge current with every contact and transport contribution retained. Enlarging the auxiliary averaging domain alone cannot supply that cancellation.
