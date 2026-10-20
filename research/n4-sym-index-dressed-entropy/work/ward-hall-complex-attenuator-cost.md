# Complex Hall attenuator cost

Date: 2026-10-20. The analytic continuation of the real Hall attenuator has exact operator norm $(|1-u|+|u|)^d$ when applied to the algebra of degree-preserving operators through degree $d$ and restricted to output degree $d$. Fresh environments conserve instantaneous total degree but do not bound the sum of successive environmental excursions: the actual Bernstein operator has a nonzero history with excursion sum $jd$ in its $j$th power. A separate exact current representation has a scalar complex Hall measure whose total variation is bounded independently of $j$. These statements identify what the dilation and scalar-measure estimates do and do not control; they do not establish a bound for the complete complex Hall operator. The deductions are new and await review.

## Convention

Use the positive Hall Fock space and normalized occupation basis

$$
|\alpha\rangle=\frac{p_\alpha}{\sqrt{z_\alpha}},
\qquad
|\alpha|_{\mathrm{wt}}=\sum_{m\geq1}m\alpha_m,
\qquad
N=\sum_{m\geq1}m a_m^*a_m.
$$

Here $\alpha_m$ is the number of parts equal to $m$. Let

$$
\mathcal F_{\leq d}=\bigoplus_{k=0}^d\Lambda_k,
\qquad
\mathcal A_{\leq d}=\bigoplus_{k=0}^d\mathcal B(\Lambda_k),
$$

with $\|A\|=\max_{k\leq d}\|A|_{\Lambda_k}\|$. The zero mode and its balanced conjugate are those of [the real attenuator note](ward-hall-real-attenuator-contraction.md):

$$
D_u=\operatorname{CT}_z
\exp\left(\sum_{m\geq1}\frac{z^ma_m^*}{\sqrt m}\right)
\exp\left(-\sum_{m\geq1}\frac{(1-u^m)z^{-m}a_m}{\sqrt m}\right),
$$

$$
\widetilde D_u=S_uD_uS_u^{-1},
\qquad
S_up_m=\sqrt{1-u^m}\,p_m.
$$

All formulas below are degreewise and assume $|u|<1$. The square roots of $1-u^m$ can be taken on the principal branch. The estimates do not assume that $S_u^{-1}$ is bounded on the full Fock space.

## Continued channel

Put $\eta_m=1-u^m$. For an occupation vector $\ell$, define the lowering matrix

$$
L_\ell(u)|\alpha\rangle
=
\begin{cases}
\displaystyle
\prod_{m\geq1}
\binom{\alpha_m}{\ell_m}^{1/2}
u^{m\ell_m/2}\eta_m^{(\alpha_m-\ell_m)/2}
|\alpha-\ell\rangle,
&\ell\leq\alpha,\\
0,&\text{otherwise}.
\end{cases}
\tag{1}
$$

The consistent square-root choices for powers of $u$ disappear from the quadratic expression

$$
\Phi_u(A)=\sum_\ell L_\ell(u)^T A L_\ell(u).
\tag{2}
$$

The transpose in (2) is the matrix transpose in the displayed occupation basis, without complex conjugation. The sum is finite on $\mathcal F_{\leq d}$. For real $0\leq u<1$, (2) is the Kraus expansion of the vacuum compression in the real attenuator note. Thus its analytic continuation satisfies

$$
\Phi_u(B_0)=\widetilde D_u.
\tag{3}
$$

Equivalently, the matrix entries of (2) are

$$
[\Phi_u(A)]_{\alpha\beta}
=\sum_{\ell\leq\alpha,\beta}
\left[\prod_m
\binom{\alpha_m}{\ell_m}^{1/2}
\binom{\beta_m}{\ell_m}^{1/2}
u^{m\ell_m}
\eta_m^{(\alpha_m+\beta_m)/2-\ell_m}
\right]
A_{\alpha-\ell,\beta-\ell}.
\tag{4}
$$

For equal weighted input degrees this uses only the degree-preserving blocks of $A$.

Define

$$
b_m=|1-u^m|+|u|^m,
\qquad
b=|1-u|+|u|.
$$

Then the exact norm of the full continued channel is

$$
\boxed{
\left\|\Phi_u:\mathcal A_{\leq d}\longrightarrow
\mathcal B(\Lambda_d)\right\|
=\max_{|\alpha|_{\mathrm{wt}}=d}\prod_m b_m^{\alpha_m}
=b^d.
}
\tag{5}
$$

To prove the upper bound, note that $L_\ell^*L_\ell$ and $\overline{L_\ell}^{\,*}\overline{L_\ell}$ are diagonal and

$$
\sum_\ell L_\ell^*L_\ell|\alpha\rangle
=\prod_m b_m^{\alpha_m}|\alpha\rangle.
$$

For unit vectors $x,y\in\Lambda_d$, apply Cauchy–Schwarz to

$$
\langle y,\Phi_u(A)x\rangle
=\sum_\ell
\langle\overline{L_\ell}y,A L_\ell x\rangle.
$$

This gives the first maximum in (5).

For $u\neq0$, put $\theta=\arg u$, $\phi_m=\arg(1-u^m)$ and choose the degree-preserving diagonal unitary

$$
A_\theta|\alpha\rangle
=\exp\left(i\sum_m(m\theta-\phi_m)\alpha_m\right)|\alpha\rangle.
\tag{6}
$$

Every term in its diagonal image has the same phase. Consequently

$$
\Phi_u(A_\theta)|\alpha\rangle
=e^{i\theta|\alpha|_{\mathrm{wt}}}
\prod_m b_m^{\alpha_m}|\alpha\rangle,
\tag{7}
$$

which attains the first maximum. At $u=0$, the identity operator attains norm one.

For the second equality in (5), set $r=|u|$ and $a=|1-u|$, so $b=a+r\geq1$. Then

$$
\begin{aligned}
|1-u^m|
&\leq a\sum_{k=0}^{m-1}r^k\\
&\leq a\sum_{k=0}^{m-1}b^{m-1-k}r^k
=b^m-r^m.
\end{aligned}
$$

Hence $b_m\leq b^m$, and the occupation $\alpha_1=d$ attains $b^d$.

The number $b$ equals one precisely for real $u\in[0,1]$ within the closed unit disc. It is greater than one at every nonreal $u$ in the open unit disc. Moreover, the same contraction (6) gives

$$
\boxed{
\|[\Phi_u(A_\theta)|_{\Lambda_d}]^j\|=b^{dj}.
}
\tag{8}
$$

Thus the facts $\|B_0\|=1$ and total-degree conservation, without additional information about $B_0$, cannot yield a bound of size $\exp(C\sqrt d)$ uniform in the power. Equation (8) concerns the test operator $A_\theta$, not $B_0$; it is an obstruction to that general dilation argument, not a lower bound for $\|\widetilde D_u^j\|$.

## Fresh environment

For each factor take a fresh Hall Fock environment $E_k$. Let $U_k(u)$ be the bosonic second quantization of the complex-orthogonal rotations

$$
\begin{pmatrix}
\sqrt{1-u^m}&u^{m/2}\\
-u^{m/2}&\sqrt{1-u^m}
\end{pmatrix}
$$

between the system mode $m$ and its copy in $E_k$. At real $u\in[0,1)$ these are the unitary rotations used in the real attenuator construction. At complex $u$, inverse and adjoint must be distinguished. On each finite total-degree space, all operators below are finite matrices and

$$
W_k(u)=U_k(u)^{-1}(B_0\otimes I)U_k(u),
$$

$$
\boxed{
\widetilde D_u^{\,j}
=
\langle0_{E_1}\cdots0_{E_j}|
W_j(u)\cdots W_1(u)
|0_{E_1}\cdots0_{E_j}\rangle.
}
\tag{9}
$$

Each environmental factor occurs in only its own $W_k$. Taking its vacuum matrix element therefore reproduces (2), in the correct operator order.

The rotations conserve the system-plus-environment weighted degree, and $B_0$ preserves system degree. Starting in degree $d$, the instantaneous total weighted degree is always $d$. This does not bound the sum of the successive environmental excursions.

Indeed, $B_0$ fixes the system vacuum. In (1), for $|\alpha|_{\mathrm{wt}}=d$,

$$
L_\alpha|\alpha\rangle=u^{d/2}|0\rangle.
$$

The term in which the whole input is transferred to the environment, $B_0$ acts on the vacuum, and the input returns therefore contributes $u^d|\alpha\rangle\langle\alpha|$. Summing these terms over all $\alpha$ of degree $d$ gives the exact component $u^dI_{\Lambda_d}$ of the channel expansion. Choosing this component at every stage of (9) gives

$$
\boxed{
u^{jd}I_{\Lambda_d}
\quad\text{with accumulated environmental weighted degree }jd.
}
\tag{10}
$$

This is a nonzero history for the actual Bernstein zero mode. Its magnitude is radially damped when $|u|<1$, and other histories can cancel it. Equation (10) consequently rules out a proposed cumulative-excitation cutoff at $d$; it does not itself force growth of the complete power or grand operator.

## Scalar current measure

There is a different exact representation in which the scalar complex measure has bounded mass uniformly in the number of currents. This prevents attributing every difficulty of the complex problem to the scalar measure alone.

For $z=(z_1,\ldots,z_j)$ on the unit torus put

$$
P_m(z)=\sum_{a=1}^jz_a^m,
$$

$$
\mathcal Q_u(z)=
\exp\left(\sum_{m\geq1}\frac{p_mP_m(z)}m\right)
\exp\left(-\sum_{m\geq1}(1-u^m)P_{-m}(z)\partial_{p_m}\right).
\tag{11}
$$

Let $\mathbb E_{\mathrm{CUE}_j}$ denote integration with the normalized unitary eigenvalue density

$$
\frac1{j!}\prod_{a\ne b}(1-z_a/z_b)
\prod_{a=1}^j\frac{dz_a}{2\pi i z_a}.
$$

Then, as an identity of finite-degree matrix coefficients,

$$
\boxed{
D_u^j=(u;u)_j\,
\mathbb E_{\mathrm{CUE}_j}\left[
\exp\left(\sum_{m\geq1}\frac{u^m|P_m(z)|^2}{m}\right)
\mathcal Q_u(z)\right].
}
\tag{12}
$$

To derive this, normal order the $j$ currents. Their scalar factor is

$$
K_u(z)=\prod_{a<b}\frac{1-z_b/z_a}{1-u z_b/z_a},
$$

whereas the remaining operator is the symmetric expression (11). Symmetrization gives

$$
\operatorname{Sym}K_u
=\frac{[j]_u!}{j!}\,
\Delta_u(z),
\qquad
[j]_u!=\frac{(u;u)_j}{(1-u)^j},
\qquad
\Delta_u(z)=\prod_{a\ne b}\frac{1-z_a/z_b}{1-u z_a/z_b}.
\tag{13}
$$

For an elementary verification of (13), divide the symmetrized expression by $\Delta_u$. The possible diagonal poles cancel in pairs. The resulting symmetric rational function has no remaining poles and is bounded as any variable tends to zero or infinity, hence is constant. A hierarchically separated-variable limit evaluates the sum as $\sum_{\sigma\in S_j}u^{\operatorname{inv}(\sigma)}=[j]_u!$.

Finally,

$$
\prod_{a\ne b}(1-u z_a/z_b)^{-1}
=
\exp\left(\sum_{m\geq1}\frac{u^m(|P_m(z)|^2-j)}m\right).
$$

The term $-j$ cancels the factor $(1-u)^{-j}$ in (13), yielding (12).

The scalar complex measure in (12) has total mass one. More strongly, if $|u|\leq U<1$ then

$$
\boxed{
\|\mu_{u,j}\|_{\mathrm{TV}}
\leq
\frac{|(u;u)_j|}{(|u|;|u|)_j}
\leq
\frac{(-U;U)_\infty}{(U;U)_\infty},
}
\tag{14}
$$

independently of $j$. To prove this, use the exact positive partition identity

$$
\mathbb E_{\mathrm{CUE}_j}
\exp\left(\sum_{m\geq1}\frac{r^m|P_m(z)|^2}{m}\right)
=\sum_{\ell(\lambda)\leq j}r^{|\lambda|}
=\frac1{(r;r)_j},
\qquad 0\leq r<1.
\tag{15}
$$

The first equality is the ordinary Schur Cauchy identity followed by unitary Schur orthogonality. Taking absolute values in the scalar weight in (12), using $\operatorname{Re}(u^m)\leq|u|^m$, and applying (15) proves (14). The mass-one assertion follows from the same identity by analytic continuation, or by applying (12) to the vacuum.

The uniform scalar estimate (14) leaves the operator-valued source $\mathcal Q_u$ intact. Its source amplitudes depend on $P_m(z)$ and hence on $j$. No uniform bound for those amplitudes, for $D_u^j$, or for the complete grand operator follows from (14).

## Scope

Equation (5) is an exact all-mode channel norm. Equation (10) is an explicit repeated-excursion history for the actual Bernstein input. Equation (14) is an exact uniform bound on a separate scalar complex current measure. Together they explain why instantaneous energy conservation and a bounded scalar bath measure do not automatically control powers of the complete operator.

This note makes no claim about a joint coefficient bound after signed character contraction. It also does not replace the complete grand operator by a single zero mode or infer a character counterexample from an operator norm.
