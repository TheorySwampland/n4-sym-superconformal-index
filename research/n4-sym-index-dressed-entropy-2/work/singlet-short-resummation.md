# Complete source resummation and the signed hook obstruction

Date: 2026-10-28. Ninth analytic batch. Status: exact completion across symmetric degrees and an evaluated obstruction to taking absolute values of its hook terms. The original localized pressure at the small dressed target remains unevaluated. The unit entry, eighth-batch report, and current finite singlet theorem were read. No numerical scan, independent review, new cutoff, shared-report edit, or commit was performed.

## Result

The scalar cycles in the original finite singlet array can be summed before a positive estimate. Summing its ordinary diagrams and symmetric degrees first gives one signed hook expression, with the original SU factor and all four physical charges retained. Equation (9) below is that complete expression, rather than a selected symmetric-degree packet.

The natural next upper estimate fails at a precisely identified step. Taking absolute values of the hook terms has a quadratic exponential cost even after every scalar degree and the full finite-rank gauge projection have been summed. This can be tested on the strict original physical family

\[
x=r_N=e^{-1/\log(N+e)},\qquad
u=v=t=\frac14,\qquad p=-t,\qquad q=-r_Nt.
\tag{1}
\]

The complete original signed index has ordinary raw pressure zero there. The sum obtained by changing the alternating hook powers to positive powers, while keeping the entire physical source and original SU factor, instead has the evaluated pressure

\[
\boxed{
A_{\rm phys}(t)
=8\sum_{\substack{m\ge1\\m\ {\rm odd}}}
\frac{t^m}{m(1+t^m)^2},
\qquad A_{\rm phys}(1/4)>\frac{32}{25}.}
\tag{2}
\]

The absolute hook sum is at least this completed positive-power sum. Its finite-rank convergence is proved below, so (2) is not based on a divergent rearrangement or an isolated source mode.

An exact two-scalar coefficient face gives an additional check: there the absolute hook sum itself has pressure \(\log(5/3)\), while the completed original face has pressure zero. This face test also retains every source mode.

These results locate a concrete loss in a proposed estimate of the complete resummation. They do not give a lower bound for the original localized norm at

\[
\alpha_\star=(1,544/3375,544/3375,0),
\qquad S_\star=8\pi\sqrt2/75.
\tag{3}
\]

## Completion across the original degrees

Use the physical virtual alphabets

\[
f_m=x^m+(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad q=xuv/p,
\]
\[
g_m=(1-x^m)h_m,\qquad
G=\sum_{m\ge1}\frac{g_m}{m},\qquad E=(1-x)e^{-G}.
\tag{4}
\]

The source \(h\) includes the physical dependence of \(q\) on \(x\). It is not an independent positive alphabet.

Let \(g(\lambda,\lambda,\mu)\) denote the ordinary Kronecker multiplicity. For each ordinary diagram \(\lambda\vdash D\), character orthogonality and one-letter Schur branching give

\[
\begin{aligned}
\mathcal A_\lambda[f]
&:=\sum_{\nu\vdash D}
\frac{\chi^\lambda(\nu)^2}{z_\nu}f_\nu\\
&=\sum_{\mu\vdash D}g(\lambda,\lambda,\mu)s_\mu[f]\\
&=\sum_{d=0}^{D}x^{D-d}
\sum_{\eta\vdash d}b_{\lambda,\eta}s_\eta[(1-x)h],
\end{aligned}
\tag{5}
\]
\[
b_{\lambda,\eta}
=\sum_{\substack{\mu\vdash D\\\mu/\eta\text{ a horizontal strip}}}
g(\lambda,\lambda,\mu)\ge0.
\]

For \(d=0\), \(b_{\lambda,\varnothing}=1\): only the trivial source representation \((D)\) remains.

Set \(n=N^2\), \(M_N=\lfloor3n/2\rfloor\), and let \(\mathcal C_N(D)\) be the forbidden ordinary diagrams of degree \(D\) with \(\ell(\lambda)>N\) and \(f^\lambda>e^{7n/15}\). Before using (5), restore the total-cycle and short-cycle selections from [singlet-localized-pressure.md](singlet-localized-pressure.md). Their complete errors are already below the common \(7/15\) threshold. Thus the complete cycle sum at each retained \(\lambda\), rather than a partial sum of conjugacy classes, is an equivalent target at (3). This restores controlled terms; it is not a new deletion.

Sum all retained \(\lambda\) and \(D\) into the finite polynomials

\[
\boxed{
B_{N,\eta}(x)
=\sum_{D=d}^{M_N}x^{D-d}
\sum_{\lambda\in\mathcal C_N(D)}b_{\lambda,\eta},
\qquad |\eta|=d.}
\tag{6}
\]

The family \(\mathcal C_N(D)\) is empty when \(D\le N\). In particular,
\(B_{N,\varnothing}(x)=\sum_D|\mathcal C_N(D)|x^D\).
Every coefficient of (6) is a nonnegative integer, but (6) is evaluated at the original generally complex \(x\).

For \(d\ge1\), define

\[
T_{\eta\rho}^{(d)}(x)
=\sum_{k=0}^{d-1}(-x)^k
g\bigl(\eta,(d-k,1^k),\rho\bigr),
\qquad\eta,\rho\vdash d.
\tag{7}
\]

The elementary specialization \(s_\gamma[1-x]\) vanishes unless \(\gamma=(d-k,1^k)\), in which case it equals \((1-x)(-x)^k\). Hence

\[
\boxed{
s_\eta[(1-x)h]
=(1-x)\sum_{\rho\vdash d}
T_{\eta\rho}^{(d)}(x)s_\rho[h].}
\tag{8}
\]

The specialization follows directly from the complete-function generating series \((1-xz)/(1-z)\) and Jacobi–Trudi; (8) then follows by the Kronecker expansion of a product alphabet.

Let \(P_N\) be the original physical coefficient projection onto \(j(a)\le3n\), with \(j(a)=2(a_1+a_2+a_3)+3a_4\). The completed forbidden contribution is exactly

\[
\boxed{
\mathcal R_N^{\rm comp}
=-P_N E\left[
B_{N,\varnothing}(x)
+(1-x)\sum_{d=1}^{M_N}
\sum_{\eta,\rho\vdash d}
B_{N,\eta}(x)T_{\eta\rho}^{(d)}(x)s_\rho[h]
\right].}
\tag{9}
\]

All scalar cycles, ordinary diagrams, and symmetric degrees have been assembled into (9). The labels \(\eta,\rho\) are source representations; they are neither the forbidden ordinary diagram \(\lambda\) nor a Macdonald row.

For the coefficient array \(r_N^{\rm comp}(a)\), the target remains

\[
\sum_{a\in\mathbb Z^4}
|r_N^{\rm comp}(a)|^2
\exp\left[-\frac{2\kappa}{n}|a-n\alpha_\star|^2\right].
\tag{10}
\]

The absolute value in (10) is outside the complete coefficient of (9). The saved physical-tail, stable-gas, and small-dimension bounds give the same \(7/15\) complete error as before, in particular for \(\kappa\ge4096\). No source Gram diagonal or coincident gauge replica replaces (10), and the rank limit still precedes strong localization.

The transverse grade of every monomial of \(h_m\) is at least \(m\). A coefficient of transverse grade \(H=a_2+a_3+a_4\) therefore uses only \(d\le H\) in (9). This is an exact support fact, not a norm estimate. Because \(q=xuv/p\) remains inside \(h\), a scalar coefficient does not generally isolate one hook power in (7).

## Sum over the full gauge projection

To test a proposed positive comparison after summing the ordinary diagrams, take the actual finite-rank family \(\ell(\lambda)\le N\) and sum every \(D\ge0\). The complete counterpart of (6) is

\[
\boxed{
B_{N,\eta}^{\rm full}(x)
=\int_{U(N)}
\exp\left[\sum_{m\ge1}\frac{x^m}{m}|P_m(U)|^2\right]
s_\eta[U\otimes U^{-1}]\,dU,
\qquad P_m(U)=\operatorname{Tr}U^m.}
\tag{11}
\]

The Schur Cauchy identity applied to \(g\) and the \(N^2\) eigenvalue ratios gives (11). Expanding its scalar Cauchy kernel gives the same nonnegative coefficients as the all-degree version of (6). Thus, for \(0<r<1\),

\[
B_{N,\eta}^{\rm full}(r)\ge0,\qquad
B_{N,\varnothing}^{\rm full}(r)
=Z_N^{\rm sc}(r)=\frac1{(r;r)_N}.
\tag{12}
\]

The expression (11) performs the complete scalar and finite-rank assembly before the hook index is estimated.

There is enough convergence to carry out the following test without a formal rearrangement. The alphabet \(U\otimes U^{-1}\) has \(N^2\) unit-modulus letters, so

\[
|B_{N,\eta}^{\rm full}(r)|
\le Z_N^{\rm sc}(r)s_\eta[1^{N^2}],
\qquad B_{N,\eta}^{\rm full}=0\quad\text{if }\ell(\eta)>N^2.
\tag{13}
\]

At fixed \(N,r\), the Euclidean norm of the degree-\(d\) vector in (13) grows at most polynomially in \(d\). Weyl's dimension formula in the fixed dimension \(N^2\), and the polynomial number of partitions with at most \(N^2\) rows, prove this assertion.

For any complex source with \(|h_m|\le C_t t^m\), Hall Cauchy gives, for every \(q_0>t\),

\[
\sum_\rho |s_\rho[h]|^2q_0^{-2|\rho|}
=\exp\left[\sum_{m\ge1}\frac{|h_m|^2}{m q_0^{2m}}\right]
<\infty.
\tag{14}
\]

Kronecker multiplication by \((d-k,1^k)\) is diagonal in the character-class basis, with operator norm at most its dimension \(\binom{d-1}{k}\). Therefore

\[
\sum_{k=0}^{d-1}r^k\|K_{d,k}\|
\le(1+r)^{d-1}.
\tag{15}
\]

Combining (13)–(15) with Cauchy–Schwarz proves absolute convergence of the fully expanded hook series whenever \((1+r)q_0<1\). At \(t=1/4\), choose \(q_0=3/8\); this holds for every \(r<1\). The constants in this convergence argument are not claimed to have subquadratic rank growth. They justify the complete fixed-rank sum and the comparison below.

## Reversing the alternating hook powers

Let \(\omega r\) denote the fermionic letter with power sums \((-1)^{m-1}r^m\). The companion specialization is

\[
s_{(d-k,1^k)}[1+\omega r]=(1+r)r^k.
\tag{16}
\]

Thus replacing \((-r)^k\) by \(r^k\) in the complete hook sum, while retaining its original factor \(1-r\), gives

\[
(1-r)\sum_{k,\rho}r^k
g\bigl(\eta,(d-k,1^k),\rho\bigr)s_\rho[h]
=a_r s_\eta[(1+\omega r)h],
\qquad a_r=\frac{1-r}{1+r}.
\tag{17}
\]

Define

\[
Z_N[b;r]
=\int_{U(N)}
\exp\left[\sum_{m\ge1}\frac{r^m+b_m}{m}|P_m(U)|^2\right]dU,
\qquad
\widetilde g_m=(1-(-r)^m)h_m.
\tag{18}
\]

The \(h_m\) in (18) are evaluated at the original physical scalar \(x=r\), including its original dependent fugacity \(q\).

Equations (11), (16), and (17) sum every hook, source degree, scalar degree, and ordinary diagram. The resulting expression is exactly

\[
\boxed{
\mathcal J_N^+
=E\left[(1-a_r)Z_N^{\rm sc}(r)
+a_r Z_N[\widetilde g;r]\right].}
\tag{19}
\]

The original SU factor \(E=(1-r)e^{-G}\), with \(G=\sum_m(1-r^m)h_m/m\), remains in (19). It has not been changed to the singlet factor of the modified source.

Let \(\mathcal M_N\) be the upper expression obtained from the original completed hook expansion by taking the absolute value of each hook/source-channel term, including the scalar term. Then the triangle inequality and absolute convergence give

\[
\boxed{\mathcal M_N\ge|\mathcal J_N^+|.}
\tag{20}
\]

No Schur positivity of the physical \(h\) is needed for (20). Its source values \(s_\rho[h]\) may have either sign. Equation (19), rather than positivity of those values, evaluates the comparison used below.

## Complete positive-source pressure

Fix the slow \(r_N\) in (1). Suppose

\[
b_{N,m}\ge0,\qquad b_{N,m}\longrightarrow b_m,\qquad
0\le b_{N,m}\le C t^m\quad(t<1).
\]

Then

\[
\boxed{
\lim_{N\to\infty}\frac1n\log Z_N[b_N;r_N]
=\sum_{m\ge1}\frac{b_m}{m}.}
\tag{21}
\]

For the upper bound, \(|P_m|^2\le n\) and exact scalar integration give

\[
Z_N[b_N;r_N]
\le Z_N^{\rm sc}(r_N)
\exp\left[n\sum_m\frac{b_{N,m}}m\right],
\qquad
\log Z_N^{\rm sc}(r_N)\le\frac{\pi^2}{6(-\log r_N)}=o(n).
\]

For the lower bound, fix a bounded probability density \(\rho\) on a small circle arc, relative to normalized flat measure, and apply Jensen to the Weyl integral with independent eigenangles of law \(\rho\). Put \(\rho_m=\int e^{im\theta}d\rho(\theta)\). The scalar pair term is \(N(N-1)L_r(\rho)\), where

\[
L_r(\rho)=\iint
\log\frac{|1-e^{i(\theta-\phi)}|}
{|1-re^{i(\theta-\phi)}|}\,
d\rho(\theta)d\rho(\phi)\longrightarrow0.
\tag{22}
\]

The logarithm is bounded below by the integrable function
\(\log|1-e^{i(\theta-\phi)}|-\log2\), and above by \(-\tfrac12\log r\). The scalar diagonal, Weyl normalization, and density-change terms have logarithm \(o(n)\) on (1). Since
\(\mathbb E_\rho|P_m|^2=N+N(N-1)|\rho_m|^2\), Jensen yields

\[
\liminf_N\frac1n\log Z_N[b_N;r_N]
\ge\sum_m\frac{b_m}{m}|\rho_m|^2.
\tag{23}
\]

Take \(\rho\) uniform on an arc of width \(2\epsilon\), then send \(\epsilon\downarrow0\). Each \(|\rho_m|\to1\), and the geometric majorant permits passage through the entire sum. This proves (21) through every integer rank with all source modes retained.

## Strict physical family with every mode retained

On (1), the complete exact source is

\[
h_m(r)
=1-\frac{(1-t^m)^2}
{(1-(-t)^m)(1-(-rt)^m)}\ge0.
\tag{24}
\]

For even \(m\), this equals \(1-(1-t^m)/(1-r^mt^m)\ge0\). For odd \(m\), its denominator is \((1+t^m)(1+r^mt^m)\), larger than the numerator. There is a uniform geometric envelope, and

\[
h_m(r)\longrightarrow
\begin{cases}
4t^m/(1+t^m)^2,&m\text{ odd},\\
0,&m\text{ even}.
\end{cases}
\tag{25}
\]

For the original index, \(g_m=(1-r^m)h_m\ge0\), and dominated convergence gives \(\sum_m g_m/m\to0\). The scalar upper comparison and its positive lower counterpart prove

\[
\boxed{
\lim_N\frac1n\log I_N(r_N,t,t,-t)=0.}
\tag{26}
\]

This concerns the complete original signed index on the displayed physical family. Its integral is positive there; no physical mode or SU subtraction has been removed.

For (19), every \(\widetilde g_m=(1-(-r)^m)h_m\) is nonnegative. By (25), it tends to \(8t^m/(1+t^m)^2\) on odd modes and to zero on even modes. Equation (21) therefore evaluates its complete pressure as \(A_{\rm phys}(t)\).

Both \(E\) and \(a_{r_N}\) are positive with logarithm \(o(n)\), and the other summand in (19) has pressure zero. Hence

\[
\boxed{
\lim_N\frac1n\log\mathcal J_N^+
=A_{\rm phys}(t),\qquad
\liminf_N\frac1n\log\mathcal M_N
\ge A_{\rm phys}(t).}
\tag{27}
\]

At \(t=1/4\), the first term of the complete series is \(8t/(1+t)^2=32/25\), and every remaining odd term is positive. This proves (2).

Thus, even after summing the full gauge projection and every scalar degree, the alternating hook terms can cancel an exponential amount. A subquadratic comparison between the original completed sum and the absolute hook sum cannot hold uniformly on the original physical family (1).

## Complete two-scalar face

First extract \(v^0\), then \(p^0\), from the original expansion. The original support makes this multiplicative: the first extraction removes every \(q\) factor, and the second removes the remaining nonnegative powers of \(p\). The exact source and SU factor become

\[
f_m=x^m+(1-x^m)u^m,\qquad h_m=u^m,\qquad
E=\frac{(1-x)(1-u)}{1-xu}.
\tag{28}
\]

Here \(h\) is one positive letter when \(u=t>0\). The source Schur values in the absolute hook sum are nonnegative, so (20) is an equality. At \(x=r_N\), the complete modified source is \(\widetilde g_m=(1-(-r_N)^m)t^m\). Equation (21) gives

\[
\boxed{
\lim_N\frac1n\log\mathcal M_N^{\rm face}
=2\sum_{m\ {\rm odd}}\frac{t^m}{m}
=\log\frac{1+t}{1-t}.}
\tag{29}
\]

At \(t=1/4\), this is \(\log(5/3)>0\). In contrast, the entire original face has pressure zero, because its complete nonnegative regular source satisfies

\[
\sum_{m\ge1}\frac{(1-r_N^m)t^m}{m}
=\log\frac{1-r_Nt}{1-t}\longrightarrow0.
\]

Every source mode, scalar cycle, and symmetric degree is included. This is not a first-mode test. The original coefficient face also has the separate subquadratic coefficient bounds recorded in [forbidden-tail-pressure.md](forbidden-tail-pressure.md).

## Remaining signed estimate

Equation (9) preserves the complete original finite coefficient problem and its four-charge Gaussian weights. Equations (19)–(29) show why its next step cannot be an unqualified triangle inequality in the hook index, even after the scalar cycles and ordinary diagrams have been summed.

The obstruction is a comparison statement. The large positive quantity in (27) is a changed hook sum, not the original index or its Gaussian norm. A raw torus test does not by itself give a local lower rate on the fixed physical prefix, and the two-scalar face is outside the interior target (3). Family (1) also lies on the already controlled unit-root scalar region. The result excludes a global absolute-hook transfer; an estimate adapted to the retained phase region or to the completed coefficient at its original Gaussian center remains open.

What remains is a bound on the signed combination
\(\sum_{\eta,\rho}B_{N,\eta}(x)T_{\eta\rho}^{(d)}(x)s_\rho[h]\)
after its full cross-degree and physical charge convolution. No evaluated upper or lower pressure for that completed target was obtained here. The new conclusion is the exact resummation and a full-source, full-rank demonstration of the exponential cancellation that the missing bound must retain.
