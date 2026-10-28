# Supersymmetric source-channel restriction

Date: 2026-10-28. Eighth analytic batch. Status: evaluated complete-source exclusion and exact signed packet identity, awaiting independent review. The full signed pressure remains unresolved.

At transverse radius $t=1/4$, the complete Macdonald source can be restricted to Kronecker channels lying within $O(N^2/\log N)$ boxes of a hook whose height and width are $O(\log N)$. The discarded contribution has raw pressure strictly below $-1$, uniformly over all four phases on the stated scalar tori. Its original coefficient contribution and complete Gaussian norm are exponentially small at the fixed dressed target, the latter for every $\kappa\ge4$.

This restriction retains every Macdonald row, symmetric degree, source mode, and derivative level. It follows from a supersymmetric vanishing identity applied before the upper estimate, with the infinite derivative tail retained exactly. It can be intersected with the existing high-row and phase remainder on one common torus. The surviving source channels still have an unevaluated signed contribution.

The [unit entry](../ENTRY.md) and [current report](../output/report.md) were reread in full. The [complete Macdonald shape series](multirow-determinant-pressure.md), [original four-charge localization](four-charge-localization.md), and [physical pressure allowance](scalar-pressure-tolerance.md) are retained with their stated scope. No shared report or earlier companion is edited.

## Exact channel

Use the independent physical variables $(x,u,v,p)$, the relation $q=xuv/p$, and

\[
H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m},\qquad
A_m=\frac{1-x^m}{1-p^m},\qquad
G=\sum_{m\ge1}\frac{A_mH_m}{m}.
\tag{1}
\]

For a Macdonald partition $\lambda$, use the hook products $c_\lambda,c'_\lambda$, integral transform $F_\lambda$, and exact rank multiplier $d_{N,\lambda}$ from the linked complete-shape proof. Expand

\[
F_\lambda(X;p,x)
=\sum_{\mu\vdash D}k_{\mu\lambda}(p,x)s_\mu(X),
\qquad D=|\lambda|,
\]
\[
V=(1-p)(1-x)\frac{u+v-uv-q}{1-q},
\qquad p_m[V]=(1-p^m)(1-x^m)H_m.
\tag{2}
\]

All alphabet expressions are plethystic. The physical angular variable $p$ remains distinct from the abstract power sums $p_m$.

Let $g_{\mu\nu\gamma}$ be the ordinary symmetric-group Kronecker coefficient. The exact bilinear source pairing is

\[
\left\langle F_\lambda,T_VF_\lambda\right\rangle_{\rm H}
=\sum_{\mu,\nu,\gamma\vdash D}
k_{\mu\lambda}(p,x)k_{\nu\lambda}(p,x)
g_{\mu\nu\gamma}\,s_\gamma[V].
\tag{3}
\]

Thus the full original SU index is

\[
\boxed{
I_N=\frac{R_N(p,x)e^{-G}}{D_N(x)}
\sum_{\ell(\lambda)\le N}
\frac{d_{N,\lambda}(p,x)}{c_\lambda c'_\lambda}
\sum_{\mu,\nu,\gamma\vdash|\lambda|}
k_{\mu\lambda}k_{\nu\lambda}g_{\mu\nu\gamma}s_\gamma[V].}
\tag{4}
\]

Here $D_N(x)=\prod_{j=2}^N(1-x^j)$ and $R_N$ is the exact reference factor. The label $\gamma$ is the auxiliary representation occurring in the Kronecker product in (3). It is neither the Macdonald shape $\lambda$ nor an original physical flavor representation.

The previous positive comparison bounds the absolute sum of the expanded terms in (3), not only their already summed pairing: the Kostka coefficients and Kronecker coefficients used in that comparison are nonnegative after the indicated real specialization. Consequently (4) may be grouped by any prescribed set of channels $\gamma$ at finite rank. Its convergence is locally uniform in the strict physical chamber. No absolute convergence of the unrestricted stable sum over all Macdonald lengths is inferred.

## Finite supersymmetric alphabet and exact tail

For an integer $K\ge1$, define

\[
V^{<K}=(1-p)(1-x)(u+v-uv-q)
\sum_{j=0}^{K-1}q^j.
\]

The exact self-similar decomposition is

\[
\boxed{V=V^{<K}+q^K V.}
\tag{5}
\]

There is no truncation in (5). Every derivative level at or above $K$ remains in its second term.

The numerator of $V$ has eight positive and eight negative letters. The positive letters are

\[
u,\ v,\ puv,\ pq,\ xuv,\ xq,\ pxu,\ pxv,
\]

and the negative letters are

\[
uv,\ q,\ pu,\ pv,\ xu,\ xv,\ pxuv,\ pxq.
\]

Thus $V^{<K}$ is a difference of two finite alphabets with at most $8K$ letters each.

For an integer $h\ge0$, write

\[
\mathscr H_h=\{\mu:\mu_{h+1}\le h\},\qquad
\delta_h(\gamma)=\sum_{i>h}(\gamma_i-h)_+.
\tag{6}
\]

The quantity $\delta_h$ counts the boxes outside the $(h,h)$ hook. It is the minimum number of boxes removed from $\gamma$ to obtain a subpartition in $\mathscr H_h$.

The supersymmetric Schur identity gives

\[
s_\mu[V^{<K}]=0\qquad(\mu\notin\mathscr H_{8K}).
\tag{7}
\]

This standard vanishing statement is recorded, for example, in [Pragacz, equation (22)](https://www.impan.pl/~pragacz/download/thom.pdf#page=9). It also follows directly from
$s_\mu[A-B]=\sum_{\eta\subseteq\mu}(-1)^{|\mu|-|\eta|}s_\eta[A]s_{\mu'/\eta'}[B]$: with $|A|=a$, a nonzero first factor requires $\ell(\eta)\le a$; if $\mu_{a+1}>b=|B|$, the remaining skew diagram has a column too long for a semistandard tableau on $b$ letters.

Combining (5) with the skew-Cauchy identity therefore gives the exact signed grouping

\[
s_\gamma[V]
=\sum_{\substack{\mu\subseteq\gamma\\\mu\in\mathscr H_{8K}}}
q^{K(|\gamma|-|\mu|)}
s_\mu[V^{<K}]\,s_{\gamma/\mu}[V].
\tag{8}
\]

Every term in (8) uses at least $\delta_{8K}(\gamma)$ boxes from the complete tail. The tail is small because of these forced boxes; it has not been discarded before evaluating its signed contribution.

## Uniform channel estimate

Take the original physical radii

\[
|x|=r\le1,\qquad |u|=|v|=|p|=t<1,\qquad |q|=rt\le t.
\tag{9}
\]

The positive and negative letters of $V$ are each bounded in modulus by the same positive alphabet $\mathcal S_t$, with

\[
p_m[\mathcal S_t]
=\frac{3t^m+4t^{2m}+t^{3m}}{1-t^m}.
\]

Let $\omega p_m=(-1)^{m-1}p_m$ and set

\[
\mathcal B_t=\mathcal S_t+\omega\mathcal S_t.
\tag{10}
\]

The difference-alphabet skew-Schur formula proves both

\[
|s_\mu[V^{<K}]|\le s_\mu[\mathcal B_t],\qquad
|s_{\gamma/\mu}[V]|\le s_{\gamma/\mu}[\mathcal B_t].
\tag{11}
\]

Every Schur and skew-Schur value on the right is nonnegative. Absolute convergence for the countable alphabet follows from $t<1$.

Put $\varepsilon=t^{K/2}$. In each summand of (8), set $d=|\gamma|-|\mu|\ge\delta_{8K}(\gamma)$ and split

\[
|q|^{Kd}\le t^{Kd}
=\varepsilon^{2d}
\le\varepsilon^{\delta_{8K}(\gamma)}\varepsilon^d.
\]

Applying (11), then restoring the unrestricted skew-Cauchy sum, yields

\[
\boxed{
|s_\gamma[V]|
\le\varepsilon^{\delta_{8K}(\gamma)}
s_\gamma[\mathcal B_t+\varepsilon\mathcal B_t].}
\tag{12}
\]

The last alphabet is a disjoint union with a scaled copy; its power sums are $(1+\varepsilon^m)p_m[\mathcal B_t]$. In particular, (12) is not a claim that a virtual negative letter can be replaced by an ordinary positive letter without the supersymmetric involution.

## Complete discarded current

Let $\Sigma_N$ be any selected set of Macdonald shapes with $\ell(\lambda)\le L\le N$. Define $E_{N,\Sigma;K,M}$ by the original current (4), retaining only $\lambda\in\Sigma_N$ and channels satisfying

\[
\delta_{8K}(\gamma)\ge M.
\tag{13}
\]

All inner sums in this definition remain algebraic signed sums. In particular, $E$ denotes an actual additive contribution to the original index.

The previous exact hook cancellation and Macdonald positivity give

\[
\left|\frac{d_{N,\lambda}}{c_\lambda c'_\lambda}\right|
\le\mathfrak A_t^N N!,\qquad
|k_{\mu\lambda}(p,x)|\le k_{\mu\lambda}(t,1),
\]
\[
F_\lambda(X;t,1)
=\left[\prod_i(t;t)_{\lambda_i}\right]h_\lambda[X/(1-t)],
\qquad 0<\prod_i(t;t)_{\lambda_i}\le1.
\tag{14}
\]

The constant $\mathfrak A_t$ is independent of $N$, $r$, and degree. Substitution of (12) in (3), followed by (14), proves

\[
\left|\frac{D_Ne^G}{R_N}E_{N,\Sigma;K,M}\right|
\le\mathfrak A_t^N N!\,\varepsilon^M
\sum_{\ell(\lambda)\le L}
\left\langle h_\lambda,
T_{(\mathcal B_t+\varepsilon\mathcal B_t)/(1-t)^2}
h_\lambda\right\rangle_{\rm H}.
\tag{15}
\]

In fact the right side bounds the sum of the absolute contributions before summing the selected $\lambda,\mu,\nu,\gamma$. Thus the result survives arbitrary further shape or channel selections.

The complete-symmetric Cauchy identity evaluates the last sum by the same diagonal-coefficient argument as the complete-row proof. Define

\[
\mathcal C_t(\varepsilon)
=2\sum_{\substack{m\ge1\\m\ \mathrm{odd}}}
\frac{(1+\varepsilon^m)(3t^m+4t^{2m}+t^{3m})}
{m(1-t^m)^3},\qquad
\mathcal C_t=\mathcal C_t(0).
\tag{16}
\]

Padding each partition by zeros to length $L$ places its coefficient in the one positive kernel on $L\times L$ pairs. Summing these distinct diagonal coefficients is bounded by evaluating that kernel at one. Consequently

\[
\boxed{
\left|\frac{D_Ne^G}{R_N}E_{N,\Sigma;K,M}\right|
\le\mathfrak A_t^N N!\,
\varepsilon^M e^{\mathcal C_t(\varepsilon)L^2},
\qquad
\mathcal C_t(\varepsilon)\le(1+\varepsilon)\mathcal C_t.
\tag{17}
\]

This estimate is uniform in all physical phases and every $0<r<1$. Its normalized form extends continuously to $r=1$ after the exact scalar hook cancellation. It sums every degree and every derivative order.

## Evaluated exclusion

Set

\[
n=N^2,\qquad t=\frac14,\qquad \beta=\log4,\qquad
\Lambda_N=\log(N+e),
\]
\[
K_N=\left\lceil\frac{2\Lambda_N}{\beta}\right\rceil,
\qquad h_N=8K_N,\qquad
M_N=\left\lceil\frac{6n}{\Lambda_N}\right\rceil.
\tag{18}
\]

Then $\varepsilon_N=t^{K_N/2}\le e^{-\Lambda_N}$ and $\varepsilon_N^{M_N}\le e^{-6n}$. The complete-row source estimate gives $\mathcal C_{1/4}<5$. Since $N\log N=o(n)$, (17) yields

\[
\boxed{
\limsup_N\frac1n\log
\sup_{\mathbb T^4}
\left|\frac{D_Ne^G}{R_N}E_{N,\Sigma;K_N,M_N}\right|
\le\mathcal C_{1/4}-6<-1.}
\tag{19}
\]

Take the same slow scalar torus as the existing phase assembly,

\[
|x|=r_N=e^{-1/\Lambda_N}.
\tag{20}
\]

Here $R_N$ and $e^{-G}$ are uniformly bounded, while
$|D_N|^{-1}\le(1-r_N)^{-(N-1)}=\exp[O(N\log\Lambda_N)]$.
Thus (19) also holds for $E$ itself:

\[
\boxed{
\limsup_N\frac1n\log
\sup_{\mathbb T^4}|E_{N,\Sigma;K_N,M_N}|<-1.}
\tag{21}
\]

The same conclusion holds on any scalar sequence on which the displayed reference and scalar prefactor have subquadratic logarithmic cost. Uniformity of the normalized bound (19) does not by itself remove a scalar denominator on an arbitrarily fast approach to its poles.

For the full shape set, let $E_N=E_{N,\mathrm{all};K_N,M_N}$ and $J_N=I_N-E_N$. The exact retained channel restriction is

\[
\boxed{
\delta_{h_N}(\gamma)<M_N,
\qquad h_N=O(\log N),\quad M_N=O(N^2/\log N).}
\tag{22}
\]

No bound on the Macdonald length is imposed in (22), and no upper bound on $|\gamma|=|\lambda|$ is imposed.

## Original charge and complete Gaussian transfer

Let $e_N(a)$ be the original coefficient array of $E_N$. Its Cauchy estimate on (20) is

\[
|e_N(a)|
\le\exp\!\left[-n+o(n)
+\frac{a_1}{\Lambda_N}
+\beta(a_2+a_3+a_4)\right].
\tag{23}
\]

The $o(n)$ is uniform in $a$. This statement also holds for the coefficient current obtained by restricting $E$ to any phase set on the same torus, even though that restricted array need not be an analytic function's coefficient array.

At the fixed interior target

\[
\alpha_\star=(1,544/3375,544/3375,0),\qquad
S_\star=\frac{8\pi\sqrt2}{75},
\tag{24}
\]

the scalar Cauchy cost vanishes after division by $n$. The polynomial window cardinality gives the unaugmented local upper exponent

\[
\lim_{\epsilon\downarrow0}\limsup_N\frac1n
\log\sum_{a\in W_{N,\epsilon}(\alpha_\star)}|e_N(a)|
\le-1+\frac{1088}{3375}\log4<0.
\tag{25}
\]

The entire four-charge Gaussian norm satisfies

\[
\limsup_N\frac1n\log\|e_N\|_{N,\kappa,\alpha_\star}
\le-1+\frac{1088}{3375}\log4
+\frac{3\log^2 4}{4\kappa}.
\tag{26}
\]

This is square completion with logarithmic-radius vector
$(1/\Lambda_N,\beta,\beta,\beta)$, followed by the full lattice Gaussian sum. Every charge tail is included. Since $\log4<7/5$, for $\kappa\ge4$ the last upper bound is strictly below

\[
-1+\frac{7616}{16875}+\frac{147}{400}<0.
\tag{27}
\]

Thus this error is exponentially small at the target both locally and in the complete Gaussian norm. The two original added-one local rates are unchanged by replacing $I_N$ with $J_N$. Their finite-strength Gaussian pressures are likewise unchanged in the rank limit for $\kappa\ge4$.

## Explicit overlap with the row and phase restriction

All estimates above are pointwise on the full common torus (20). Let $L_N=\lfloor N/14\rfloor$, and let $I_N^{\le L_N}$ be the complete low-row current. The source proof gives its raw pressure at most $5/196$ on this torus; the hook/reference estimate (14) has the same subquadratic prefactor there.

Use the completed full-index phase bounds assembled in [gaussian-phase-remainder.md](gaussian-phase-remainder.md), without making any Gaussian-field restriction. With $\theta_x=\arg x$, let

\[
\begin{aligned}
\mathcal U&=\{|\arg u+\arg v|_{\mathbb T}\le1/25\},\\
\mathcal V&=\{|\theta_x|_{\mathbb T}\le1/200\},\\
\mathcal A_N&=\{|\theta_x-\pi|_{\mathbb T}
\le9/(1600\Lambda_N)\},\\
\mathcal C_N&=\mathcal U\cup\mathcal V\cup\mathcal A_N.
\end{aligned}
\tag{28}
\]

Their complete-index raw pressure is at most $12/625$. Define $E_N^{>L_N}$ by (13), selecting only shapes of length greater than $L_N$. The new theorem bounds it by (21). The following two currents sum exactly to the original index:

\[
\begin{aligned}
\mathcal E_N={}&\mathbf1_{\mathcal C_N}I_N
+\mathbf1_{\mathcal C_N^c}I_N^{\le L_N}
+\mathbf1_{\mathcal C_N^c}E_N^{>L_N},\\
\mathcal R_N={}&\mathbf1_{\mathcal C_N^c}
\left(I_N-I_N^{\le L_N}-E_N^{>L_N}\right).
\end{aligned}
\tag{29}
\]

The retained current has simultaneously

\[
\ell(\lambda)>N/14,
\qquad \delta_{h_N}(\gamma)<M_N,
\qquad (x,u,v,p)\notin\mathcal C_N.
\tag{30}
\]

The new source-channel error is imposed only on the surviving rows and phase region. Its overlap with the full-index phase term and low-row term is therefore counted once. The raw pressure of $\mathcal E_N$ remains at most $5/196$. At (24), its original coefficient gap below gravity remains greater than $73/49000$, and its full Gaussian gap remains positive for $\kappa\ge1024$, by the same exact estimates in [multirow-source-pressure.md](multirow-source-pressure.md).

Equation (29) does not impose a Gaussian-field event on a Macdonald shape. It uses only full-index phase bounds and pointwise bounds on the selected shape/channel current.

## Exact boson–fermion packet identity

A separate signed grouping clarifies what the supersymmetry alone does and does not evaluate. Let $C_N$ be the exact rank operator in the stable symmetric-function space. In the power-sum basis, write

\[
c_N(\nu)=[p_\nu]C_Np_\nu,
\qquad \nu=(\nu_1,\nu_2,\ldots),
\qquad H_\nu=\prod_mH_m^{\nu_m}.
\]

Introduce only an auxiliary degree marker $z$ and define

\[
\mathcal T_N(z)=\sum_\nu c_N(\nu)H_\nu z^{|\nu|},
\qquad Q_H(z)=\prod_{m\ge1}(1-H_mz^m).
\tag{31}
\]

These finite-rank series converge absolutely for $|z|t<1$. One direct justification uses the marked reference integral: each occupation coefficient is bounded by a constant depending on the fixed rank times
$\prod_m(|A_m|N^2/m)^{\nu_m}/\nu_m!$, while $|H_m|=O_t(t^m)$. The complete reference density has finite total variation in the strict chamber. Thus this justification does not appeal to unrestricted stable shape convergence.

More explicitly, if $\langle\cdot\rangle_{N,\mathrm{ref}}$ is the normalized finite-rank reference functional, the exact power-sum norm formula is

\[
c_N(\nu)=\frac{\prod_m A_m^{\nu_m}}{z_\nu}
\left\langle\prod_m|\operatorname{Tr}U^m|^{2\nu_m}
\right\rangle_{N,\mathrm{ref}},\qquad
z_\nu=\prod_m m^{\nu_m}\nu_m!.
\]

The functional is generally complex. Its fixed-rank total variation and $|\operatorname{Tr}U^m|\le N$ give the stated convergence bound.

For $S$ a subset of the occupied mode labels, let $\mathbf1_S$ subtract one occupation from each mode in $S$. Multiplying the absolutely convergent series in (31) gives

\[
\boxed{
Q_H(z)\mathcal T_N(z)
=\sum_\nu H_\nu z^{|\nu|}\,
\sum_{S\subseteq\operatorname{supp}\nu}
(-1)^{|S|}c_N(\nu-\mathbf1_S).}
\tag{32}
\]

This is the complete occupation packet formed by one formal fermionic partner for each bosonic oscillator. If $c_N$ were identically one, every nonempty packet would vanish. Degreewise, this is precisely the basis-independent identity

\[
\sum_{\lambda\vdash D}[P_\lambda]T_HP_\lambda
=\sum_{\nu\vdash D}H_\nu.
\tag{33}
\]

At $z=1$, the physical supersymmetric factor is evaluated exactly:

\[
\boxed{
Q_H(1)
=\prod_{m\ge1}\frac{(1-u^m)(1-v^m)}{1-q^m}.}
\tag{34}
\]

It is uniformly nonzero and bounded in both directions at fixed $t<1$. Hence (32) is an exact signed finite-rank resummation with harmless exterior normalization. It does not bound the residual finite differences of $c_N$.

## Packetwise modulus limit

The latter gap is quantitative at a genuine physical point. Take

\[
x=-r_N,\qquad p=u=v=-t,\qquad q=r_Nt,
\qquad t=1/4,
\tag{35}
\]

with the slow radius (20). Here

\[
H_1=-s_N,\qquad
s_N=\frac{2t+t^2+r_Nt}{1-r_Nt}\longrightarrow\frac{13}{12}>1.
\tag{36}
\]

The reference mode is $b_m=(x^m-p^m)/(1-p^m)\in\mathbb R$, and $A_m>0$ for every $m$. Its gauge weight is positive. In particular $c_N((1^k))\ge0$ for every $k$. Let

\[
C_N^{(1)}(s)=\sum_{k\ge0}c_N((1^k))s^k.
\]

The single-mode part of the absolute packet sum in (32) is at least

\[
\begin{aligned}
\sum_{k\ge0}s_N^k
|c_N((1^k))-c_N((1^{k-1}))|
&\ge\left|(1-s_N)C_N^{(1)}(s_N)\right|\\
&=(s_N-1)C_N^{(1)}(s_N),
\end{aligned}
\tag{37}
\]

where $c_N((1^{-1}))=0$. Thus even the full boson–fermion subtraction within each packet does not make its absolute sum small.

To evaluate its pressure floor, $C_N^{(1)}(s_N)$ is the reference-normalized gauge integral with the complete reference modes $b_m$ and the additional first-mode source $A_1s_N$. The effective first mode is

\[
f_1^+=b_1+A_1s_N
=\frac{-r_N+t}{1+t}+\frac{1+r_N}{1+t}s_N,
\qquad f_m^+=b_m\quad(m\ge2).
\tag{38}
\]

The resulting integral is positive. Apply Weyl integration and Jensen's inequality to independent eigenangles with density $1+\cos\theta$ relative to normalized Haar circle measure. Its first Fourier moment is $1/2$ and the others vanish. The quadratic contribution is $(f_1^+-1)N(N-1)/4$; the diagonal source sum, density entropy, reference normalization, and $N!$ cost are all $o(N^2)$ on (20). In particular the complete $b_m$ tail is present and has absolute sum $O_t(1+\log(1/(1-r_N)))$.

Since $b_1\to-3/5$, $A_1\to8/5$, and $s_N\to13/12$, this proves

\[
\boxed{
\liminf_N\frac1{N^2}\log C_N^{(1)}(s_N)
\ge\frac14\left(-\frac35+\frac85\frac{13}{12}-1\right)
=\frac1{30}>\frac{27}{1000}.}
\tag{39}
\]

The complete absolute packet sum has at least this pressure by (37), and dividing by the physical $Q_H(1)$ changes no quadratic rate. This is a lower bound for a proposed packetwise modulus estimator only. The actual point (35) lies on the already controlled conjugate-flavor family and has zero signed pressure. In particular, (39) supplies no positive-pressure statement for the original index.

The unrestricted stable degree series at (35) has its first-mode pole at $z=-1/s_N$ inside the unit circle for large $N$. The finite-rank series (31) is analytic there. Thus the evaluated product (34) is not a justification for summing an unrestricted stable shape series at $z=1$; its singularities must be canceled by the finite-rank packets.

## Remaining signed channel

The source-channel restriction (22) and its common current (29) are the evaluated new results. The physical signs within every retained $s_\gamma[V]$ and between different retained channels remain exact.

The hook restriction does not force a small Macdonald shape. The trivial Kronecker channel $\gamma=(D)$ lies in every nonempty hook and satisfies $g_{\mu\nu,(D)}=\delta_{\mu\nu}$ for all $\mu,\nu$. Thus it can receive contributions from every Macdonald shape. Neither this observation nor the packet-modulus floor is an obstruction to further cancellation in the complete signed current.

No full signed pressure below $27/1000$, no new coefficient equality region, and no interior entropy counterexample is established. The surviving high-row current outside the controlled phase regions, with the additional source-channel condition (22), remains to be evaluated. The exact root-center rank reduction is inherited and is not claimed as a new result here. No numerical rank sampling, independent review, shared-report edit, or commit was performed.
