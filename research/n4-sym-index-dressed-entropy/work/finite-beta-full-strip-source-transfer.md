# Full-strip source transfer and population sum

Date: 2026-10-22. The complete physical source on the full compact strip admits an exact binary-population polynomial, with its center dependence retained. A finite-rank Haar moment bound controls the total variation of this source by $6\,2^K\exp(0.02K+2\cdot10^{-5}K^2)$ after removing the known scalar pair normalization. This gives an explicit absolute error for truncating the source, including on a signed complement of any chosen core region. It does not yet estimate that complement or identify the compact strip with a completed physical cycle. These deductions await independent review.

The marked pair identity is already established in [the affine pair form](finite-beta-affine-pair-normal-form.md). Its new infinite-mode Gaussian and determinant implementation is given in [the source moment operator](finite-beta-affine-source-moment-operator.md). The compact Gaussian base, with its center integral retained, is treated in [the Fresnel endpoint calculation](finite-beta-full-strip-fresnel-endpoint.md). The results below concern the complete source on that same compact domain.

## Full-strip functional

Let $K$ be the number of core coordinates. The source regulator remains $\delta=\delta_N=\beta/N^2$; the formulas also hold uniformly for $0\le\delta\le\beta$. The core rank $K$ and the regulator label $N$ need not coincide. Put

$$
\begin{gathered}
\beta=\frac{\pi}{\sqrt{15}},\qquad
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
p=e^{2\pi i\tau},\\
\epsilon=e^{-\kappa},\qquad \kappa=\frac{\pi\sqrt{15}}2,\qquad
c_\delta=\exp\left(2S_\delta-\frac{i\pi}{6}\right).
\end{gathered}
\tag{1}
$$

Here $S_\delta$ and the full coefficients $C_m,V_m$ are those of the affine pair form. For real $\mathbf x\in[-1,1]^K$, define

$$
\begin{aligned}
P_m&=\sum_{j=1}^K e^{2\pi imx_j},&
X_m&=\sum_{j=1}^K x_j e^{2\pi imx_j},&
S&=\sum_jx_j,\\
\mathcal V(\mathbf x)&=\prod_{i<j}(2\sin\pi(x_i-x_j))^2,\\
F_\delta(\mathbf x)
&=\sum_{m\ge1}\left[
C_m(X_mP_{-m}-P_mX_{-m})
+V_m(P_mP_{-m}-K)\right].
\end{aligned}
\tag{2}
$$

The complete reduced density and the weighted compact integral are

$$
\begin{aligned}
G_\delta(\mathbf x)
&=\mathcal V(\mathbf x)
\exp\left[i\pi\left(K\sum_jx_j^2-S^2\right)+F_\delta(\mathbf x)\right],\\
Z_K[\chi]
&=\frac1{K!}\int_{[-1,1]^K}\chi(\mathbf x)G_\delta(\mathbf x)\,d^Kx,
\qquad |\chi|\le1.
\end{aligned}
\tag{3}
$$

The exact pair identity gives $\prod_{i<j}W_\delta(p^{x_i-x_j})=c_\delta^{K(K-1)/2}G_\delta(\mathbf x)$. Thus restoring the scalar pair factor multiplies every integral and every absolute error below by the same known factor. Additional physical Jacobians or fugacity factors must likewise be restored explicitly when this functional is used inside a larger current.

The main object is the whole cube. In particular, the factor $e^{-i\pi S^2}$ is present. No trace-zero slice is substituted for it. The exact marked expression (2) is recalled to fix this normalization; it is not a new rank identity.

## Population polynomial

Fold each coordinate as $x_i=q_i-\eta_i$, where $0\le q_i\le1$ and $\eta_i\in\{0,1\}$. On the real folded circle the full transport multiplier is

$$
R_\delta(r)=-e^{2\pi ir}\exp h_\delta(e^{2\pi ir}),\qquad
R_\delta(r+1)=R_\delta(r),\qquad
R_\delta(-r)=R_\delta(r)^{-1}.
\tag{4}
$$

It is finite and nonzero there. Set

$$
A_i(\mathbf q)=\prod_{j\ne i}R_\delta(q_i-q_j),\qquad
\mathcal P(s;\mathbf q)=\prod_{i=1}^K\left(1+\frac{s}{A_i(\mathbf q)}\right).
\tag{5}
$$

The exact transport of each pair, including its Gaussian and affine source, yields

$$
\boxed{
G_\delta(\mathbf q-\boldsymbol\eta)
=G_\delta(\mathbf q)\prod_{i=1}^K A_i(\mathbf q)^{-\eta_i},\qquad
\sum_{\substack{\boldsymbol\eta\in\{0,1\}^K\\|\boldsymbol\eta|=m}}
G_\delta(\mathbf q-\boldsymbol\eta)
=G_\delta(\mathbf q)[s^m]\mathcal P(s;\mathbf q).
}
\tag{6}
$$

These identities extend through the vector zeros by continuity. Since $\prod_iA_i=1$, the constant and highest coefficients of $\mathcal P$ are both one. No population, Fourier mode, or regulator term has been discarded.

Consequently the entire cube is

$$
\boxed{
Z_K[1]=\frac1{K!}\int_{[0,1]^K}
G_\delta(\mathbf q)\mathcal P(1;\mathbf q)\,d^Kq.
}
\tag{7}
$$

For a weight that depends only on the folded coordinates, the same weight can be inserted in (7). A general weight $\chi(\mathbf q-\boldsymbol\eta)$ must remain inside the sum over $\boldsymbol\eta$ in (6); it need not factor into a population polynomial. The error bound below permits either kind of weight.

## Center section

The exact section at a real center value $c$ is a separate functional,

$$
Z_K(c)=\frac1{K!}\int_{[-1,1]^K}
\delta\left(\sum_jx_j-c\right)G_\delta(\mathbf x)\,d^Kx.
\tag{8}
$$

Its measure is the induced hyperplane measure divided by $\sqrt K$, equivalently the coordinate measure obtained by eliminating one $x_j$. Folding the actual lifts gives

$$
\boxed{
Z_K(c)=\frac1{K!}\int_{[0,1]^K}G_\delta(\mathbf q)
\sum_{m=0}^K\delta\left(\sum_jq_j-m-c\right)
[s^m]\mathcal P(s;\mathbf q)\,d^Kq,
\qquad
Z_K[1]=\int_{-K}^K Z_K(c)\,dc.
}
\tag{9}
$$

Equivalently, its center Fourier transform is

$$
\widehat Z_K(\lambda)
=\int_{-K}^K e^{2\pi i\lambda c}Z_K(c)\,dc
=\frac1{K!}\int_{[0,1]^K}
G_\delta(\mathbf q)e^{2\pi i\lambda\sum_jq_j}
\mathcal P(e^{-2\pi i\lambda};\mathbf q)\,d^Kq.
\tag{10}
$$

Thus $\widehat Z_K(0)$ is the whole cube, whereas the trace-zero slice is $Z_K(0)$, obtained by a Fourier projection with the usual regularization. The center constraint acts on $\sum q_j-\sum\eta_j$. Keeping only a coefficient at center zero does not produce the full cube. Although the pair density is invariant under common translation of all coordinates, the section boundary depends on $c$ and remains in (9).

## Uniform coefficient bound

The exact modular coefficient parameters obey, throughout $0\le\delta\le\beta$,

$$
\begin{gathered}
|Q|=\epsilon^5,\qquad
|a_1|\le\epsilon,\qquad
|a_2|=|a_3|\le\epsilon^{7/4},\\
|b_1|\le\epsilon^{7/2},\qquad
|b_2|=|b_3|\le\epsilon^3.
\end{gathered}
\tag{11}
$$

For example, the upper bound on $|a_2|$ follows from $|a_2|=\exp(-2\kappa+15\delta/8)$ and $\kappa=15\beta/2$. Define

$$
\begin{aligned}
a_*&=1+2\epsilon^{3/4}+\epsilon^{5/2}+2\epsilon^2,\\
c_C&=\frac{a_*}{1-\epsilon^5},\\
c_V&=c_C\left(6+\frac1{2\pi}
+\frac{\epsilon^5}{|\tau|(1-\epsilon^5)}\right)
+\frac{2\epsilon^4}{1-\epsilon^5}.
\end{aligned}
\tag{12}
$$

Equations (4)--(5) of the affine pair form give

$$
\boxed{
|C_m|\le c_C\frac{\epsilon^m}{m},\qquad
|V_m|\le c_V\frac{\epsilon^m}{m},\qquad
c_C<1.027,\quad c_V<6.4.
}
\tag{13}
$$

For the second estimate, use $|1-\Delta_I/\tau|\le3$ and $|1+(1-\Delta_I)/\tau|<6$ on this regulator interval, and bound both coefficient groups by $6$. The remaining terms in the explicit formula for $V_m$ are respectively bounded by $1/(2\pi)$ times the same geometric numerator, the $\epsilon^5/|\tau|$ term in (12), and the final vector term in (12). The simple inequality $\epsilon<0.003$ gives the displayed numerical bounds. These are estimates on the exact finite-regulator coefficients, not values obtained by setting $\delta=0$.

In particular, the following quantities are uniformly finite:

$$
\begin{aligned}
v_*&=\sum_{m\ge1}|V_m|
\le c_V[-\log(1-\epsilon)]<0.02,\\
B_\delta&=2\sum_{m\ge1}m^3|C_m|^2
\le\frac{2c_C^2\epsilon^2}{(1-\epsilon^2)^2}
<B_*:=2\cdot10^{-5}.
\end{aligned}
\tag{14}
$$

## Haar moment bound

Let $U$ be Haar distributed in $U(K)$, and write $p_m(U)=\operatorname{Tr}U^m$. For any finite nonnegative sequence $b_m$ with $mb_m<1$,

$$
\boxed{
\mathbb E_{U(K)}\exp\left(\sum_m b_m|p_m(U)|^2\right)
\le\prod_m\frac1{1-mb_m}.
}
\tag{15}
$$

Here is a finite-rank proof. For a partition $\lambda=(1^{k_1}2^{k_2}\cdots)$, the Frobenius character expansion and Haar orthogonality of Schur characters imply

$$
\mathbb E_{U(K)}\prod_m|p_m(U)|^{2k_m}
=\sum_{\substack{\mu\vdash|\lambda|\\\ell(\mu)\le K}}
|\chi^\mu(\lambda)|^2
\le\sum_{\mu\vdash|\lambda|}|\chi^\mu(\lambda)|^2
=\prod_m m^{k_m}k_m!.
\tag{16}
$$

Expanding the exponential into its nonnegative power series proves (15). Monotone convergence extends it to infinitely many $b_m$ whenever the product on the right converges. This does not assert that the traces are independent Gaussian variables at finite $K$; only the displayed upper bound is used.

On the real strip, $P_{-m}=\overline{P_m}$, $X_{-m}=\overline{X_m}$, and $|X_m|\le K$. For any $m$,

$$
2K|C_m||P_m|
\le\frac{|P_m|^2}{2m^3}+2K^2m^3|C_m|^2.
\tag{17}
$$

Therefore (2) obeys the pointwise upper bound

$$
\operatorname{Re}F_\delta(\mathbf x)
\le K^2B_\delta+Kv_*
+\sum_{m\ge1}b_m|P_m|^2,
\qquad b_m=|V_m|+\frac1{2m^3}.
\tag{18}
$$

The majorant depends only on the folded eigenvalues; it is valid for every binary lift and population. Moreover,

$$
\begin{aligned}
\sup_m mb_m&\le\frac12+6.4\epsilon<0.5192,\\
\sum_m mb_m&\le\frac{\pi^2}{12}
+\frac{6.4\epsilon}{1-\epsilon}<0.842,\\
\prod_m(1-mb_m)^{-1}&<6.
\end{aligned}
\tag{19}
$$

The final inequality follows by $-\log(1-y)\le y/(1-0.5192)$ on the displayed interval. All estimates remain valid if the source is truncated to any number of modes.

## Total variation on the whole cube

Let $F_{\delta,M}$ retain the first $M$ modes of (2), with $M=\infty$ denoting the complete source. The Gaussian phase in (3) has modulus one on the real strip. Since every folded point has two lifts in each coordinate, the circular Vandermonde measure gives

$$
\frac1{K!}\int_{[-1,1]^K}
\mathcal V(\mathbf x)f(P_1,P_2,\ldots)\,d^Kx
=2^K\,\mathbb E_{U(K)}f(p_1(U),p_2(U),\ldots)
\tag{20}
$$

for any integrable function of the folded traces. Combining (15), (18), and (20) proves the actual finite-rank bound

$$
\boxed{
\mathcal T_{K,M}:=
\frac1{K!}\int_{[-1,1]^K}\mathcal V(\mathbf x)
e^{\operatorname{Re}F_{\delta,M}(\mathbf x)}\,d^Kx
\le6\,2^K\exp(0.02K+B_*K^2),\qquad
B_*=2\cdot10^{-5}.
}
\tag{21}
$$

This is a total-variation bound for the specified complete compact-strip density, uniform in $K$, $M$, and $0\le\delta\le\beta$. It is stronger than the pointwise source estimate of order $K^2\epsilon$: the Vandermonde integration reduces the quadratic coefficient to order $\epsilon^2$. The exponent in (21) still grows with $K^2$, and (21) gives no lower bound for a signed integral.

The Haar argument applies to the full cube. It is not a pointwise bound on every center section in (9). The latter would require its own section estimate, or an integration of the full center dependence as in (20).

## Absolute source-tail transfer

Define the exact tail budget

$$
D_{>M}=\sum_{m>M}(2|C_m|+|V_m|),\qquad
\tau_{K,M}=K(K-1)D_{>M}.
\tag{22}
$$

For $x_i-x_j\in[-2,2]$, the pair form gives a bound $4|C_m|+2|V_m|$ on the absolute value of the mode-$m$ pair source. Summing the pairs, followed by (13), yields

$$
\boxed{
\sup_{[-1,1]^K}|F_\delta-F_{\delta,M}|\le\tau_{K,M},\qquad
D_{>M}\le
\frac{8.5\,\epsilon^{M+1}}{(M+1)(1-\epsilon)}.
}
\tag{23}
$$

Let $Z_{K,M}[\chi]$ be (3) with $F_\delta$ replaced by $F_{\delta,M}$, keeping $c_\delta$ and all other factors exact. The elementary inequality $|e^z-1|\le |z|e^{|z|}$ and (21) now give

$$
\boxed{
|Z_K[\chi]-Z_{K,M}[\chi]|
\le E_{K,M}:=
6\,2^K e^{0.02K+B_*K^2}
\tau_{K,M}e^{\tau_{K,M}},
\qquad |\chi|\le1.
}
\tag{24}
$$

The same estimate holds for the indicator of an arbitrary complement, not just for a product domain or a particular microscopic box. It is an absolute estimate on complex integrals; no cancellation has been replaced by an integral of a phase-free surrogate in its conclusion.

For example, for any fixed $\sigma>0$, choose

$$
M_K=\left\lceil\frac{(B_*+\sigma)K^2}{\kappa}\right\rceil.
\tag{25}
$$

Then (23)--(24) give

$$
E_{K,M_K}\le\exp\left[-\sigma K^2+O(K+\log K)\right].
\tag{26}
$$

Thus the complete source can be transferred to an explicitly finite determinant problem at any prescribed exponential accuracy. The required finite problem may still be large. A cutoff chosen only to make the pointwise source tail small, such as $M$ of order $\log K$, does not by this argument give an error small relative to a signed integral of size $e^{-o(K^2)}$; the total-variation budget in (24) must also be paid.

## Signed complement criterion

Let $D_K$ be a chosen measurable core region, and write $A_{K,M}=Z_{K,M}[\mathbf1_{D_K}]$ and $C_{K,M}=Z_{K,M}[\mathbf1_{[-1,1]^K\setminus D_K}]$. Suppose a further signed calculation supplies explicit numbers $L_K,U_K$ with

$$
|A_{K,M}|\ge L_K,\qquad
|C_{K,M}|\le U_K,\qquad
L_K>U_K+2E_{K,M}.
\tag{27}
$$

Then the complete physical source on the entire cube satisfies

$$
\boxed{|Z_K[1]|\ge L_K-U_K-2E_{K,M}>0.}
\tag{28}
$$

If an anchor lower bound is already available for the complete source, only the complement needs to be transferred, and only one tail error is required. Equations (24)--(28) give a concrete way to upgrade a signed finite-mode estimate; they do not supply $U_K$ themselves.

The auxiliary determinant in the companion note is complex, and the population coefficients in (6) can cancel. No estimate obtained here shows that a microscopic anchor controls its enlarged complement. The remaining task is a signed estimate for that compact full-domain determinant, together with any physical outer-seam completion required by the chosen contour. The present result removes an uncontrolled source truncation from that task while retaining every population and the full center.
