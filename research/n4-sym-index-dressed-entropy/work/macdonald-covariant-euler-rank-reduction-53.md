# Covariant Euler rank reduction and the first normal correction

Date: 2026-10-27. Batch 53, from commit 83186bc. Two nontrivial covariants of the commuting Euler current admit exact finite sums of lower-rank vacuum currents: the first-mode insertion and the resolvent which supplies the first normal correction. A Hall–Littlewood change of parameter also gives an exact carrier for every higher normal correction. The latter is not bounded here.

The [entry](../ENTRY.md) was reread in full, and the style-markdown skill is used. This continues the [full correction comparison](macdonald-commuting-euler-normal-obstruction-52.md), retaining its physical chamber and special-unitary scalar. The work is analytic, with no numerical scan or independent review. It does not establish the full polar sum.

## Exact covariant formula

Use the unitary commuting Euler functional
\[
\mathscr H_N[F](x,y)
=\int_{U(N)}F(U)
\frac{\det(1-xyA_N(U))}
{\det(1-xA_N(U))\det(1-yA_N(U))}\,dU,
\qquad
H_N=\mathscr H_N[1],
\tag{1}
\]
where \(A_N=\operatorname{End}(\mathbb C^N)\), and initially \(|x|,|y|<1\). Define \(H_0=1\), \(H_r=0\) for \(r<0\), and
\[
a=xy,\qquad
a_1(x,y)=\frac{1-xy}{(1-x)(1-y)},\qquad
\chi_n(U)=p_n(U)p_{-n}(U),\qquad X=\chi_1.
\tag{2}
\]

The vacuum formula is
\[
H_N(x,y)=\sum_{\ell=0}^N
\frac{y^\ell}{(x;x)_{N-\ell}(y;y)_\ell}.
\tag{3}
\]
The following two identities hold for every \(N\ge1\), as identities in the same continued rational functions:
\[
\boxed{
C_N(x,y):=\mathscr H_N[X](x,y)
=a_1(x,y)\sum_{r=0}^{N-1}(xy)^rH_{N-1-r}(x,y).
}
\tag{4}
\]
\[
\boxed{
R_N(x,y):=\mathscr H_N\!\left[
\sum_{n\ge1}(xy)^n\chi_n
\right](x,y)
=\sum_{j=1}^N
\frac{j(xy)^j}{(1-x^j)(1-y^j)}H_{N-j}(x,y).
}
\tag{5}
\]

The infinite series in (5) is the rational adjoint resolvent trace. It is first expanded in its scalar argument and then continued together with the functional. Formula (5) evaluates the complete resolvent, not a truncation to its first Adams mode.

The naive Weyl permutation carrier for \(X\) would give only \(a_1H_{N-1}\). Equation (4) supplies its exact correction:
\[
C_N-a_1H_{N-1}
=a_1\sum_{r=1}^{N-1}(xy)^rH_{N-1-r}.
\tag{6}
\]
In particular, the missing term is not exhausted by one lower-rank vacuum current. This corrects a single adjoint covariant before taking any normal coefficient.

## Hall–Littlewood decomposition

Write \(P_\lambda(U;x)\) for the Hall–Littlewood polynomial, and let \(m_i=m_i(\lambda)\) be its part multiplicities, including
\[
m_0=N-\ell(\lambda),\qquad
b_\lambda(x)=\prod_{i\ge1}(x;x)_{m_i},
\qquad [r]_x=\frac{1-x^r}{1-x}.
\tag{7}
\]
The Cauchy and one-box Pieri identities used below are the standard formulas in Macdonald, [*Symmetric Functions and Hall Polynomials*, Chapter III, §§3–4](https://math.berkeley.edu/~corteel/MATH249/macdonald.pdf). Finite-variable orthogonality, including zero-part multiplicities, is also proved in Venkateswaran, [*Vanishing integrals for Hall–Littlewood polynomials*, Theorem 3.1](https://arxiv.org/pdf/1011.4734).

It is convenient to include the diagonal scalar factor in the one-boson pairing:
\[
\langle f,g\rangle_{N,x}
=\int_{U(N)}
\frac{f(U)g(U^{-1})}{\det(1-xA_N(U))}\,dU.
\tag{8}
\]
Then
\[
\langle P_\lambda,P_\mu\rangle_{N,x}
=\frac{\delta_{\lambda\mu}}
{b_\lambda(x)(x;x)_{m_0}}.
\tag{9}
\]
The Cauchy identity gives
\[
\frac{\det(1-xyA_N)}{\det(1-yA_N)}
=\sum_{\ell(\lambda)\le N}
y^{|\lambda|}b_\lambda(x)
P_\lambda(U;x)P_\lambda(U^{-1};x).
\tag{10}
\]
Combining (9) and (10),
\[
H_N=\sum_{\ell(\lambda)\le N}
\frac{y^{|\lambda|}}{(x;x)_{N-\ell(\lambda)}}.
\tag{11}
\]
Thus, with a formal rank variable \(\zeta\),
\[
\mathcal Z(\zeta;x,y):=\sum_{N\ge0}H_N(x,y)\zeta^N
=\frac1{(\zeta;x)_\infty}
\prod_{i\ge1}\frac1{1-\zeta y^i}.
\tag{12}
\]
Equivalently, the occupation \(m_0\) has weight
\(\zeta^{m_0}/(x;x)_{m_0}\), and each \(m_i\), \(i\ge1\), has geometric weight \((\zeta y^i)^{m_i}\). These are formal generating-function weights; no probability interpretation after physical continuation is assumed.

## One-box insertion

Multiplication by \(p_1=e_1\) moves one part from size \(i-1\) to size \(i\). The one-box Pieri coefficient is \([m_i+1]_x\). If the resulting partition is \(\mu\), the norm ratio in (9) is
\[
\frac{\langle P_\mu,P_\mu\rangle_{N,x}}
{\langle P_\lambda,P_\lambda\rangle_{N,x}}
=\frac{[m_{i-1}]_x}{[m_i+1]_x}.
\tag{13}
\]
Orthogonality therefore gives the exact diagonal insertion
\[
C_N
=\sum_{\ell(\lambda)\le N}
\frac{y^{|\lambda|}}{(x;x)_{m_0}}
\sum_{i\ge1}[m_{i-1}]_x[m_i+1]_x.
\tag{14}
\]
The factor \([m_{i-1}]_x\) automatically removes a forbidden move.

For a geometric occupation with parameter \(r\), normalized summation gives
\[
\mathbb E([m]_x)=\frac r{1-xr},
\qquad
\mathbb E([m+1]_x)=\frac1{1-xr}.
\tag{15}
\]
For the zero occupation in (12),
\[
\mathbb E([m_0]_x)=\frac{\zeta}{1-x}.
\tag{16}
\]
Consequently, the \(i=1\) contribution to the grand-canonical ratio is
\[
\frac{\zeta}{(1-x)(1-x\zeta y)}.
\tag{17}
\]
The remaining contributions telescope:
\[
\begin{aligned}
\sum_{i\ge2}
\frac{\zeta y^{i-1}}
{(1-x\zeta y^{i-1})(1-x\zeta y^i)}
&=\frac1{x(1-y)}
\sum_{i\ge2}
\left(
\frac1{1-x\zeta y^{i-1}}
-\frac1{1-x\zeta y^i}
\right)\\
&=\frac{\zeta y}{(1-y)(1-x\zeta y)}.
\end{aligned}
\tag{18}
\]
Adding (17) and (18) proves
\[
\boxed{
\sum_{N\ge0}C_N\zeta^N
=\mathcal Z(\zeta;x,y)
\frac{a_1(x,y)\zeta}{1-xy\zeta}.
}
\tag{19}
\]
Coefficient extraction in \(\zeta\) proves (4). The calculation is an exact sum over all partitions; it does not approximate the adjoint by its Cartan restriction.

## Independent numerator deformation

Introduce an independent Hall–Littlewood parameter \(\theta\):
\[
\mathcal K_N[F](x,y;\theta)
=\int_{U(N)}F(U)
\frac{\det(1-\theta yA_N(U))}
{\det(1-xA_N(U))\det(1-yA_N(U))}\,dU.
\tag{20}
\]
Thus \(\mathcal K_N[F](x,y;x)=\mathscr H_N[F](x,y)\). Expand the finite-variable change of basis
\[
P_\lambda(U;\theta)
=\sum_{\substack{\mu\vdash|\lambda|\\\ell(\mu)\le N}}
T_{\lambda\mu}(\theta,x)P_\mu(U;x).
\tag{21}
\]
The matrix is triangular in dominance order, with
\[
T_{\lambda\lambda}=1,\qquad
T_{\lambda\mu}(x,x)=0\quad(\lambda\ne\mu).
\tag{22}
\]
For a fixed homogeneous degree \(|\lambda|\), this is a finite polynomial change of basis. The coefficients with \(\lambda\ne\mu\) are divisible by \(\theta-x\).

Using the Cauchy identity with parameter \(\theta\), followed by the \(x\)-pairing (9), gives the full exact vacuum carrier
\[
\boxed{
\mathcal K_N[1](x,y;\theta)
=\sum_{\ell(\lambda)\le N}y^{|\lambda|}b_\lambda(\theta)
\sum_{\substack{\mu\vdash|\lambda|\\\ell(\mu)\le N}}
\frac{T_{\lambda\mu}(\theta,x)^2}
{b_\mu(x)(x;x)_{N-\ell(\mu)}}.
}
\tag{23}
\]
The square is algebraic, not complex conjugation. Equation (23) is first a formal identity coefficientwise in \(y\), and then uses the same defining-chamber continuation as (20).

For clarity about degree, \(P_\lambda(U;\theta)\) is homogeneous of degree \(|\lambda|\) in the eigenvalues. Its symmetrization formula gives parameter degree at most
\[
\binom N2-\sum_{i\ge0}\binom{m_i(\lambda)}2.
\tag{24}
\]
The same bound holds for the \(\theta\)-degree of each \(T_{\lambda\mu}\), because the target basis in (21) is independent of \(\theta\). Together with
\[
\deg_\theta b_\lambda(\theta)
=\sum_{i\ge1}\frac{m_i(m_i+1)}2,
\tag{25}
\]
this bounds the \(\theta\)-degree of each summand in (23) by \(N^2\). The complete expression is polynomial of degree \(N^2\) in \(\theta\), as is already clear from its numerator determinant.

At first order around \(\theta=x\), all off-diagonal squares in (23) disappear. Therefore
\[
\left.\partial_\theta\mathcal K_N[1]\right|_{\theta=x}
=\sum_{\ell(\lambda)\le N}
\frac{y^{|\lambda|}}{(x;x)_{m_0}}
\frac{b_\lambda'(x)}{b_\lambda(x)},
\tag{26}
\]
where
\[
\frac{b_\lambda'(x)}{b_\lambda(x)}
=-\sum_{i\ge1}\sum_{j=1}^{m_i}
\frac{j x^{j-1}}{1-x^j}.
\tag{27}
\]
For a geometric occupation with parameter \(r\), the normalized mean of
\(1_{\{m_i\ge j\}}\) is \(r^j\). Summing (27) with the weights (12) yields
\[
\sum_{N\ge0}\zeta^N
\left.\partial_\theta\mathcal K_N[1]\right|_{\theta=x}
=-\mathcal Z
\sum_{j\ge1}
\frac{j x^{j-1}(\zeta y)^j}
{(1-x^j)(1-y^j)}.
\tag{28}
\]
On the original integrand,
\[
\left.\partial_\theta\mathcal K_N[1]\right|_{\theta=x}
=-\frac1x\,\mathscr H_N\!\left[
\sum_{n\ge1}(xy)^n\chi_n
\right].
\tag{29}
\]
Equations (28) and (29) prove (5).

This calculation supplies the separate fermionic resolvent which parameter differentiation of the vacuum Euler identity alone did not isolate. It also evaluates the two bosonic resolvents:
\[
\mathscr H_N\!\left[\sum_{n\ge1}x^n\chi_n\right]
=x\partial_xH_N+R_N,
\qquad
\mathscr H_N\!\left[\sum_{n\ge1}y^n\chi_n\right]
=y\partial_yH_N+R_N.
\tag{30}
\]

## Physical normal parameter and special-unitary factor

For the physical slice, retain
\[
x=-s,\qquad y=-s/p,\qquad h=1-s^2,\qquad
\theta=\frac1x,\qquad
\kappa=\frac{\theta}{x}-1
=\frac{h}{1-h}.
\tag{31}
\]
Then \(\theta y=p^{-1}\), so (20) absorbs the full numerator correction exactly:
\[
\boxed{
\mathcal I_N^G[f(X);s,p,z]
=(-p)^{M_G}
\mathcal K_N^G[f(X)\mathcal S^G](x,y;1/x),
\qquad
M_U=N^2,\quad M_{SU}=N^2-1.
}
\tag{32}
\]
The full source \(\mathcal S^G\) is the carrier in the [batch-52 comparison](macdonald-commuting-euler-normal-obstruction-52.md). It stays inside the functional.

For a general \(\theta\), the unitary scalar factor is
\[
a_1(\theta;x,y)
=\frac{1-\theta y}{(1-x)(1-y)}.
\tag{33}
\]
Dividing it out gives the special-unitary current. At \(\theta=x\),
\[
\mathscr H_N^{SU}[X]=a_1^{-1}C_N,\qquad
\mathscr H_N^{SU}[1]=a_1^{-1}H_N.
\tag{34}
\]
With the traceless adjoint resolvent
\[
\mathcal F_{SU}(a)
=\sum_{n\ge1}a^n(\chi_n-1),
\]
the exact special-unitary version of (5) is
\[
\boxed{
R_N^{SU}
=a_1^{-1}
\left[
\sum_{j=1}^N
\frac{j a^j}{(1-x^j)(1-y^j)}H_{N-j}
-\frac{a}{1-a}H_N
\right],
\qquad a=xy.
}
\tag{35}
\]
Thus the abelian inverse is retained in both the first-mode and resolvent formulas.

Writing \(\theta=x(1+\kappa)\), the first two coefficients of the vacuum numerator deformation are
\[
\mathcal K_N^U[1]
=H_N-\kappa R_N+O_{\mathrm{def}}(\kappa^2),
\qquad
\mathcal K_N^{SU}[1]
=a_1^{-1}H_N-\kappa R_N^{SU}
+O_{\mathrm{def}}(\kappa^2).
\tag{36}
\]
The remainder notation refers to degree in the independent deformation \(\kappa\), before restricting \(x,y\) to the physical normal curve. It does not assert a holomorphic \(O(h^2)\) remainder after ignoring the scalar-wall poles. The higher coefficients remain meromorphic currents whose pole orders must be retained.

For even \(N=2m\), the \(j=2\) term in (5) supplies the highest \(h^{-m}\) coefficient of \(R_N(-s,-s/p)\). It equals the highest vacuum coefficient times
\[
\frac{2N}{p^2-1},
\tag{37}
\]
in agreement with the previously retained first lower-pole correction. Equation (5) contains every lower pole of this first deformation coefficient as well, through its complete finite rank sum.

## Whole first-block coefficient bound

The finite formulas imply more than a fixed-deficit estimate for the vacuum and first deformation block. Let
\[
B_N^U(h,p)=(-p)^{N^2}\bigl(H_N-\kappa R_N\bigr),
\qquad
B_N^{SU}(h,p)=(-p)^{N^2-1}
\bigl(a_1^{-1}H_N-\kappa R_N^{SU}\bigr),
\tag{38}
\]
with the physical substitutions (31). For every fixed \(L>0\), the complete principal parts obey
\[
\boxed{
\sum_{\ell\ge1}\sum_{|\nu|\le LN^2}
\left|[p^\nu h^{-\ell}]B_N^G\right|
\le \exp\!\bigl(C_LN\log(N+2)\bigr),
\qquad G=U,SU.
}
\tag{39}
\]

Here is a direct finite-product bound. Each \(H_r\) in (3) has at most \(r+1\) summands with at most \(r\le N\) binomial denominator factors. On the physical curve, invert only their already continued scalar nome factors:
\[
\frac1{1-y^j}
=-\frac{y^{-j}}{1-y^{-j}},
\qquad y^{-j}=(-s)^{-j}p^j.
\tag{40}
\]
For the resolvent summand, its potentially negative nome power cancels exactly:
\[
\frac{j(xy)^j}{(1-x^j)(1-y^j)}
=-\frac{j x^j}{(1-x^j)(1-y^{-j})}.
\tag{41}
\]
All resulting nome shifts and numerator \(s\)-exponents have magnitude \(O(N^2)\). The special-unitary factors in (35), and \(\kappa=h/s^2\), add only a fixed number of scalar factors.

There are \(O(N^2)\) summands. A quadratic nome window in each has at most
\(\binom{C_LN^2+CN}{CN}\) nonnegative denominator allocations. Their \(s\)-exponents are \(O_L(N^2)\). Clearing the at most \(O(N)\) even-cycle scalar poles and extracting every negative normal power uses only \(O(N)\) Taylor orders. Exact binomial coefficients for the numerator and normalized scalar cycle factors then cost at most \(\exp(C_LN\log(N+2))\). These bounds prove (39).

The same reasoning applies to the complete matched Euler first-mode block \((-p)^{M_G}\mathscr H_N^G[X]\), using (4): the extra shifts from \((xy)^r\) have magnitude at most \(N\). The established scalar-residue weights at charges \(|q_N|\le LN^2\) add only another \(\exp(C_LN\log(N+2))\), and their common nome shift keeps the window quadratic. Thus these complete, explicitly identified blocks have subquadratic logarithmic cost after the scalar weighting.

This is a bound for the whole principal part of the displayed block, not for the full physical current. The omitted deformation coefficients and the complete source are not included in (39).

## Exact remaining carrier

Equation (23) exhibits the first new term in the unresolved deformation. Its diagonal part is
\[
D_N(x,y;\theta)
=\sum_{\ell(\lambda)\le N}
\frac{y^{|\lambda|}b_\lambda(\theta)}
{b_\lambda(x)(x;x)_{N-\ell(\lambda)}},
\tag{42}
\]
with rank-generating function
\[
\sum_{N\ge0}D_N\zeta^N
=\frac1{(\zeta;x)_\infty}
\prod_{i\ge1}
\left[
\sum_{r\ge0}
\frac{(\theta;\theta)_r}{(x;x)_r}
(\zeta y^i)^r
\right].
\tag{43}
\]
The exact difference \(\mathcal K_N[1]-D_N\) is the off-diagonal part of (23). It begins at degree two in \(\theta-x=x\kappa\), and is generally present. For example,
\[
P_{(2)}(U;\theta)
=P_{(2)}(U;x)+(x-\theta)P_{(1,1)}(U;x),
\tag{44}
\]
so, when \(N\ge2\), the \(\lambda=(2)\), \(\mu=(1,1)\) summand is
\[
\frac{y^2(1-\theta)(x-\theta)^2}
{(1-x)(1-x^2)(x;x)_{N-2}}.
\tag{45}
\]
For real \(0<x,\theta,y<1\), the off-diagonal sum in (23) is nonnegative and this term is nonzero if \(\theta\ne x\). Dropping the off-diagonal transition cannot give an exact continuation formula. Positivity in this auxiliary chamber is not used as a physical absolute-value estimate.

A finite polynomial insertion \(f(X)=\sum_k f_kX^k\) has the analogous exact carrier. Define
\[
p_1(U)^kP_\lambda(U;\theta)
=\sum_{\substack{\mu\vdash|\lambda|+k\\\ell(\mu)\le N}}
A_{\lambda\mu}^{(k)}(\theta,x)P_\mu(U;x).
\tag{46}
\]
Then
\[
\boxed{
\mathcal K_N[f(X)]
=\sum_k f_k
\sum_{\ell(\lambda)\le N}y^{|\lambda|}b_\lambda(\theta)
\sum_{\substack{\mu\vdash|\lambda|+k\\\ell(\mu)\le N}}
\frac{A_{\lambda\mu}^{(k)}(\theta,x)^2}
{b_\mu(x)(x;x)_{N-\ell(\mu)}}.
}
\tag{47}
\]
More general source coefficients use the corresponding multiplication matrices for power-sum products, with a bilinear product in place of the square when the two products differ. At each fixed source degree the original source supplies a finite Laurent polynomial, so this is an exact route to its coefficients; no source cutoff is enlarged.

What is still missing is a completed estimate or summation of these transition and multiplication matrices through the required normal degree, with the original signed filter and source coefficients. The separate formulas (4) and (5) do not factor a mixed insertion such as \(X\mathcal F_{xy}\), and they do not evaluate arbitrary products of resolvents. In particular, the physical source \(\mathcal S^G\) and the coefficients of \(\kappa^r\) for \(r\ge2\) cannot be removed from (32). The finite rank reductions prove cancellation beyond the vacuum and identify a concrete next algebraic carrier, while leaving the macroscopic physical polar sum unresolved.
