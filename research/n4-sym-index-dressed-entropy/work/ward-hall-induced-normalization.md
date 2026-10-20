# Induced character normalization

Date: 2026-10-20. The normalized character operator induced from a trivial long row and an arbitrary tail is an exact contraction of the Hall coproduct. Its complete thermal trace is the paired Ward source contracted against one Schur function, with the cycle centralizer retained. Recovering an irreducible character $(d-b,\tau)$ from these induced characters has dimension-normalized absolute cost at most $4^b$; more precisely, an induced estimate with tail cost $C^r$ transfers with cost $[2(1+C)]^b$. These are exact reductions for growing tails, without an assumption $d\geq2b$. They do not themselves bound the remaining complete induced source. The deductions are new and await review.

## Character operator

For a homogeneous symmetric function $f$ of degree $d$, write

$$
\mathsf K_f p_\nu
=z_\nu[p_\nu]f\;p_\nu,
\qquad \nu\vdash d.
$$

Thus $\mathsf K_{s_\mu}$ has eigenvalue $\chi^\mu(\nu)$ on $p_\nu$. Let $\sigma\vdash r$, $0\leq r\leq d$, and define the complete induced trace

$$
Y_{d,r,\sigma}
=\operatorname{Tr}_{\Lambda_d}
\bigl(\mathsf K_{h_{d-r}s_\sigma}\mathsf R\bigr),
\tag{1}
$$

where $\mathsf R$ is the full degree-preserving Ward operator. The statements through the Bernstein transfer below apply to any degree-preserving operator and therefore retain the complete Ward dependence on all its parameters.

The dimension of the induced character is

$$
\dim(h_{d-r}s_\sigma)=\binom dr f^\sigma.
\tag{2}
$$

For a cycle type $\alpha=(1^{\alpha_1}2^{\alpha_2}\cdots)$, its character value is

$$
\chi^{h_{d-r}s_\sigma}(\alpha)
=
\sum_{\substack{\gamma_m\leq\alpha_m\\\sum_m m\gamma_m=r}}
\left(\prod_m\binom{\alpha_m}{\gamma_m}\right)
\chi^\sigma(\gamma).
\tag{3}
$$

Indeed, an invariant $r$-element subset is a union of cycles, and $\gamma$ records the selected cycles.

## Hall coproduct

Give each Hall space its positive Hermitian inner product, with normalized power sums

$$
|\alpha\rangle=\frac{p_\alpha}{\sqrt{z_\alpha}}
$$

orthonormal. Let $\Delta_{d-r,r}$ be the component of the ordinary coproduct $f[X]\mapsto f[X+Y]$ with degrees $(d-r,r)$. Its action is

$$
\Delta_{d-r,r}|\alpha\rangle
=
\sum_{\substack{\gamma\leq\alpha\\|\gamma|_{\mathrm{wt}}=r}}
\left(\prod_m\binom{\alpha_m}{\gamma_m}\right)^{1/2}
|\alpha-\gamma\rangle\otimes|\gamma\rangle.
\tag{4}
$$

The square root follows by combining the binomial coefficient in $p_\alpha[X+Y]$ with the power-sum normalization. Distinct input occupation vectors have disjoint output support in (4), because the pair $(\alpha-\gamma,\gamma)$ determines $\alpha$. Therefore

$$
\boxed{
\mathsf K_{h_{d-r}s_\sigma}
=\Delta_{d-r,r}^*
(I\otimes\mathsf K_{s_\sigma})
\Delta_{d-r,r}.
}
\tag{5}
$$

Equation (5) follows on each normalized power sum from (3).

Define

$$
C_{d,r}=\binom dr^{-1/2}\Delta_{d-r,r}.
$$

Then

$$
\boxed{\|C_{d,r}\|\leq1.}
\tag{6}
$$

In fact, its squared norm on $|\alpha\rangle$ is the number of invariant $r$-element subsets of a permutation of type $\alpha$, divided by the number $\binom dr$ of all such subsets. This ratio is at most one. It equals one on $p_1^d/\sqrt{d!}$.

Cyclicity of the finite-dimensional trace gives the exact normalized formula

$$
\boxed{
\frac{Y_{d,r,\sigma}}{\binom dr f^\sigma}
=
\operatorname{Tr}_{\Lambda_{d-r}\otimes\Lambda_r}
\left[
\left(I\otimes\frac{\mathsf K_{s_\sigma}}{f^\sigma}\right)
C_{d,r}\mathsf R C_{d,r}^*
\right].
}
\tag{7}
$$

Both $C_{d,r}$ and $\mathsf K_{s_\sigma}/f^\sigma$ are contractions. Formula (7) retains the complete trace; replacing its last factor by a trace-norm bound is a separate and potentially much stronger requirement.

## Normal ordering

The same operator has the exact normal-ordered expression

$$
\boxed{
\mathsf K_{h_{d-r}s_\sigma}\big|_{\Lambda_d}
=
\sum_{\gamma\vdash r}
\frac{\chi^\sigma(\gamma)}{z_\gamma}
M_{p_\gamma}p_\gamma^\perp
\big|_{\Lambda_d},
}
\tag{8}
$$

where $p_m^\perp=m\partial_{p_m}$. On an occupation vector $\alpha$,

$$
\frac{1}{z_\gamma}
M_{p_\gamma}p_\gamma^\perp p_\alpha
=\left(\prod_m\binom{\alpha_m}{\gamma_m}\right)p_\alpha.
$$

Thus (8) is precisely (3), including the cycle-length and multiplicity factorials.

Let $L$ be homogeneous degree and use the complete paired source

$$
\mathcal A_h(A,B)
=\operatorname{Tr}
\left(h^L T_A\mathsf R P_B\right),
\qquad
T_Af[X]=f[X+A],
\qquad
P_Bf[X]=\Omega[BX]f[X].
$$

The bilinear Hall pairing in both source alphabets gives

$$
\left\langle\mathcal A_h(A,B),s_\sigma[AB]\right\rangle_{A,B}
=
\sum_{\gamma\vdash r}\frac{\chi^\sigma(\gamma)}{z_\gamma}
\operatorname{Tr}\left(h^L p_\gamma^\perp\mathsf R M_{p_\gamma}\right),
$$

$$
\boxed{
h^r\left\langle\mathcal A_h(A,B),s_\sigma[AB]\right\rangle_{A,B}
=\sum_{d\geq r}h^dY_{d,r,\sigma}.
}
\tag{9}
$$

For the normalization in the first line, each source vertex contributes $1/z_\gamma$, the expansion of $s_\sigma[AB]$ contributes $\chi^\sigma(\gamma)/z_\gamma$, and the two Hall pairings contribute $z_\gamma^2$. One factor $1/z_\gamma$ remains. For the second line, cyclicity moves the degree-$r$ multiplication from an input trace on $\Lambda_{d-r}$ to the corresponding normal-ordered trace on $\Lambda_d$.

Equation (9) is the same complete source used in [the thermal Hall source](ward-hall-thermal-source.md) and [the whole-Schur quotient](ward-schur-quotient-source.md). It introduces no isolated spectral projector or separate grand coefficient.

## Bernstein dimension budget

Let $\tau\vdash b$ and $a=d-b\geq\tau_1$, so $\mu=(a,\tau)$ is a valid partition. Put

$$
f_j=e_j^\perp s_\tau=s_{\tau/(1^j)},
\qquad
D_j=\dim f_j,
\qquad 0\leq j\leq b.
$$

These are Schur-positive characteristics, with zero values allowed. The exact Bernstein identity is

$$
s_\mu=\sum_{j=0}^b(-1)^j h_{a+j}f_j.
\tag{10}
$$

The total dimension $D_j$ counts standard tableaux of the skew shape $\tau/(1^j)$ and satisfies

$$
D_j\leq f^\tau.
\tag{11}
$$

To see this directly, fill the removed first-column cells with $1,\ldots,j$ in order and increase every skew-tableau entry by $j$. This injects the skew tableaux into standard tableaux of $\tau$.

The hook-length formula gives the exact first-row ratio

$$
\frac{f^\mu}{\binom db f^\tau}
=
\prod_{k=1}^{\tau_1}
\frac{a-k+1}{a-k+1+\tau_k'}.
\tag{12}
$$

Since $a-k+1\geq1$ and $1+n\leq2^n$ for integers $n\geq0$,

$$
\boxed{
f^\mu\geq2^{-b}\binom db f^\tau.
}
\tag{13}
$$

This bound holds for every valid first row, including $b>d/2$.

Also

$$
\frac{\binom d{b-j}}{\binom db}
=\frac{b(b-1)\cdots(b-j+1)}
{(a+1)(a+2)\cdots(a+j)}
\leq\binom bj.
\tag{14}
$$

Combining (11), (13), and (14) proves the absolute dimension budget

$$
\boxed{
\frac1{f^\mu}
\sum_{j=0}^b
\dim\bigl(h_{a+j}f_j\bigr)
\leq4^b.
}
\tag{15}
$$

Every Schur constituent $s_\sigma$ of $f_j$ has $|\sigma|=b-j$ and $\sigma_1\leq\tau_1\leq a+j$. Thus every induced term in (10) stays within the valid long-row range.

## Growing-tail transfer

Let $\|\cdot\|$ be any seminorm satisfying the triangle inequality and absolute scalar homogeneity; the joint Taylor coefficient norm is the intended example. Suppose the complete induced traces obey

$$
\|Y_{d,r,\sigma}\|
\leq A\,C^r\,p(d)\binom dr f^\sigma
\qquad
d-r\geq\sigma_1,
\tag{16}
$$

with $A$ independent of $d,r,\sigma$ and $C\geq0$. The scalar case $r=0$ is included with $C^0=1$.

Apply (16) to every Schur-positive induced term in (10). Retaining its actual tail degree $b-j$ gives

$$
\begin{aligned}
\|X_\mu\|
&\leq A p(d)
\sum_{j=0}^b
C^{b-j}\binom d{b-j}D_j\\
&\leq A p(d)\binom db f^\tau
\sum_{j=0}^b\binom bj C^{b-j}\\
&=A p(d)\binom db f^\tau(1+C)^b.
\end{aligned}
$$

Consequently,

$$
\boxed{
\|X_{(d-b,\tau)}\|
\leq A\,[2(1+C)]^b\,p(d)f^{(d-b,\tau)}.
}
\tag{17}
$$

For $C\geq1$, the coarser base $4C$ is also valid. The physical tail statistic satisfies $\kappa_*(\tau)=\sum_{(i,j)\in\tau}\min(i,j)\geq b$, so any base at least one in (17) also supplies the corresponding $B^{\kappa_*(\tau)}$ form.

## Scope

The result supplies an exact dimension budget for passing from complete induced sources to irreducible sparse-tail characters as the tail grows. It does not require coefficient positivity of the induced trace and does not discard the Bernstein signs before the exact identity (10).

The remaining analytic input is (16), or an appropriate replacement established directly for the contracted paired source in (9). The coproduct contraction (6) alone does not prove that input: in particular, it fixes the normalized vector $p_1^d$, so it does not automatically remove a large complete Ward diagonal. Any successful use of this reduction must retain the bath trace cancellation or otherwise prove the completed induced estimate.
