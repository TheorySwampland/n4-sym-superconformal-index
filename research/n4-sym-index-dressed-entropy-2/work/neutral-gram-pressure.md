# Actual Gram cancellation and a complete Green endpoint

Date: 2026-10-28. Fifteenth exploration, baseline \(\texttt{e8f2f40}\). Status: a positive canonical block in the actual folded Gram pairing exceeds the complete exterior ceiling. Its entire signed complement cancels it with a quadratic gap greater than \(1/200\), through all ranks and in the original window and full Gaussian norms. An exact global Green identity also reduces the whole band to its degree endpoints; the upper endpoint is controlled, leaving one explicit lower-endpoint correlation. Its signed rate remains unknown. No index lower bound or entropy equality is claimed. New derivations await independent review.

The full unit entry and [fifteenth coordination](../tmp/fifteenth-coordination.md) were read. The sole child record is [the actual neutral Gram operator](../tmp/neutral-gram-operator.md). The coordinated [scalar coefficient geometry](scalar-coefficient-geometry.md) gives a broader completion of the positive scalar-condensation input. The earlier column fold, exterior ceilings, and neutral cutoffs are inputs. The Markdown style skill is used. No numerical scan, unchanged-proof review, report edit, or commit was performed.

## Exact current

Keep the entire physical source and its original SU subtraction:
\[
S_N(X,U)=\sum_{m\ge1}\frac{f_m(X)}m
\bigl(p_m(U)p_{-m}(U)-1\bigr),\qquad
f=1-\frac{(1-x)(1-u)(1-v)}
{(1-p)(1-xuv/p)}.
\tag{1}
\]
The neutral weight is unchanged:
\[
Q_N=\sum_{m\ge1}\frac{a_m}{m}|p_m|^2,\qquad
a_m=\Lambda\mathfrak q^m,\qquad
w_k(q)=e^{-q}q^k/k!,
\]
\[
\chi_N=\sum_{K_N^\star<k\le L_N}w_k(Q_N),\qquad
K_N^\star=\lfloor\kappa_B^\star N^2\rfloor,\qquad
L_N=\lceil\Theta N^2\rceil,
\]
\[
\kappa_B^\star=\frac{3\Lambda S_B^3}{2560(1+2B)^2},
\qquad
B\in\{1035/21296,544/3375\}.
\tag{2}
\]
Every mode remains, and \(0\le\chi_N\le1\).
The original targets are \(\alpha_B=(1,B,B,0)\), with
\[
S_{1035/21296}=\frac{\pi\sqrt{2115}}{968},
\qquad
S_{544/3375}=\frac{8\pi\sqrt2}{75}.
\]

The exact physical-coefficient-first pairing, after every SU determinant-column lift and every off-diagonal entry is included, is
\[
\boxed{
b_N(a)=\operatorname{Tr}(G_N^\chi\mathcal A_N(a)),\qquad
G_N^\chi(\lambda,\mu)
=\int_{SU(N)}\chi_Ns_\lambda\overline{s_\mu}\,dU.}
\tag{3}
\]
The assigned full exterior is
\[
\boxed{e_N=b_N-b_N^\Omega,}
\tag{4}
\]
where the evaluated patch lies on
\[
R_0=((199/200)^2,1/4,1/4,199/800).
\]
Its complete overlap with the earlier optimized torus remains the coefficient identity in [neutral-exterior-pressure.md](neutral-exterior-pressure.md). No external phase mask is inserted into (3).

The complete exterior has the inherited strict Gaussian ceilings
\[
U_{544/3375}=733/1000,\qquad
U_{1035/21296}=337/1000
\tag{5}
\]
for every fixed localization strength \(\gamma\ge4096\). Its original local upper rates are no larger. These are bounds for all of (4).

## Cancellation in the actual Gram pairing

For pure-electric charges \(a=(A,B_2,B_3,0)\ge0\), let \(D=A+B_2+B_3\) and define
\[
\boxed{
\mathcal P_N(a)=
\sum_{\substack{\lambda\vdash D\\\ell(\lambda)\le N-1}}
G_N^\chi(\lambda,\lambda)\mathcal A_N(a)_{\lambda\lambda}.}
\tag{6}
\]
Set \(\mathcal P_N(a)=0\) on the other original charges. Every summand in (6) is nonnegative.

This block survives **after** the original SU subtraction and full column fold. Its canonical labels have \(\lambda_N=0\) and size \(D=j(a)/2\). An unfolded cycle degree must be at least \(D\), while physical grading permits at most \(D\). Hence it equals \(D\), with zero column lift. At that degree the SU factor \(\operatorname{PE}[-f]\) contributes only its constant term, and every letter is one of the minimal-grade scalars \(x,u,v\). All same-charge subtraction terms, fermions, other canonical blocks, and column lifts remain in the complement.

The previously established block identity is therefore
\[
\boxed{
\sum_{\substack{\lambda\vdash D\\\ell(\lambda)\le N-1}}
\mathcal A_N(A,B_2,B_3,0)_{\lambda\lambda}
=
\int_{U(N-1)}
h_A[W]h_{B_2}[W]h_{B_3}[W]\,dV,
\quad W=V\otimes V^{-1}.}
\tag{7}
\]
The positive rank-\((N-1)\) scalar kernel appears only after this exact identification. It is not substituted for an unprojected SU scalar coefficient.

Define the entire remaining signed complement by
\[
\boxed{\mathcal R_N^{\rm ext}=e_N-\mathcal P_N.}
\tag{8}
\]
It includes every other diagonal, every off-diagonal, every lower cycle degree and column lift, all other original charges, and the complete \(-b_N^\Omega\) term.

At the all-rank sequence
\[
a_N=(N^2,\operatorname{round}(BN^2),
\operatorname{round}(BN^2),0),
\]
the new result is
\[
\boxed{
\liminf_NN^{-2}\log\mathcal P_N(a_N)>
\begin{cases}
313193/421875,&B=544/3375,\\
5730154253/16637500000,&B=1035/21296.
\end{cases}}
\tag{9}
\]
Both constants exceed the respective complete exterior ceilings (5) by more than \(1/200\). Thus
\[
\boxed{
\mathcal R_N^{\rm ext}(a_N)
=-\mathcal P_N(a_N)\left[1+O(e^{-N^2/200})\right]}
\tag{10}
\]
through every sufficiently large integer rank.

This also completes the cancellation at the prescribed window and Gaussian levels. For every charge window,
\[
\left|
\sum_W|\mathcal R_N^{\rm ext}(a)|
-\sum_W\mathcal P_N(a)
\right|
\le\sum_W|e_N(a)|.
\tag{11}
\]
Every fixed sufficiently small target window contains \(a_N\) through all large ranks. Hence the positive block and its entire complement have equal lower and upper original-window rates, while their coherent sum loses more than \(N^2/200\). The corresponding norm triangle inequalities give the same statement for the full Gaussian norms at every fixed \(\gamma\ge4096\). No exact value for their common rate is asserted.

These are actual-pairing cancellations. They do not lower-bound the original index, band, or exterior.

## Actual Gram weight and complete scalar condensation

Put
\[
\sigma_B=\sqrt{2\kappa_B^\star/a_1}.
\]
The child proves the uniform lower bound for the **actual** Gram diagonal:
\[
\boxed{
\liminf_N\inf_\lambda N^{-2}
\log G_N^\chi(\lambda,\lambda)
\ge-4\sigma_B+4\sigma_B^2.}
\tag{12}
\]
For every canonical label, the Littlewood–Richardson highest-weight term gives the exact inequality
\[
\int |s_\lambda|^2e^{vN(p_1+p_{-1})}dU
\ge\int e^{vN(p_1+p_{-1})}dU.
\tag{13}
\]
The right side has subcritical Haar pressure \(v^2\). For \(v>2\sigma_B\), this forces the \(|s_\lambda|^2dU\) mass of
\(\operatorname{Re}p_1/N\ge\sigma_B\) to be at least
\(e^{-N^2(2v-v^2+o(1))}\), uniformly in the label. On that whole event, \(Q_N\ge2\kappa_B^\star N^2\), and both Poisson deletion tails are exponentially small. Thus \(\chi_N\ge1/2\). Taking \(v\downarrow2\sigma_B\) after the rank limit proves (12).

The new estimate of (7) retains the complete scalar coefficient \(h_{N^2}\). The explicit GWW density with first moment \(5/6\) has
\[
I(\rho)=\sum_{m\ge1}\frac{|\rho_m|^2}{m}
=\frac14+\frac12\log3,\qquad
A_c(\rho)=\sum_{m\ge1}|\rho_m|^2<1.
\tag{14}
\]
The latter follows from
\[
1+2A_c=2\pi\int\rho^2d\theta
\le16/(\pi\sqrt3)<3.
\]
At scalar density one, the actual positive coefficient \(h_{N^2}\) supplies exponent \(I(\rho)\) on all-rank quantile boxes, cancelling the full Haar cost. The child completes every scalar charge with a positive finite head and a higher harmonic before taking limits. The coordinated [scalar geometry theorem](scalar-coefficient-geometry.md) gives a stronger finite-rank completion. No scalar boundary value replaces an unextracted charge.

Keeping first-cycle occupations for the two transverse coefficients then gives the complete unweighted block exponent
\[
2B\left[1+\log\frac{25}{36B}\right].
\]
Multiplying the uniform actual-Gram bound into the nonnegative sum proves
\[
\boxed{
\liminf_NN^{-2}\log\mathcal P_N(a_N)
\ge
2B\left[1+\log\frac{25}{36B}\right]
-4\sigma_B+4\sigma_B^2.}
\tag{15}
\]
The fixed rational certificates
\[
\sigma_{544/3375}<3/250,\qquad
\sigma_{1035/21296}<13/5000
\]
and the logarithm bounds in the child record yield (9).

The endpoint's complete Gaussian norms are finite. Its coefficients are bounded by the positive rank-\((N-1)\) three-scalar series, whose value at \(x=u=v=1/4\) is uniformly bounded by
\(\prod_m(1-3\cdot4^{-m})^{-1}\).
Thus every Gaussian charge tail in (11) is retained.

## Exact multiplication alignment

On \(L^2_{\rm class}(SU(N))\), let \(T_m\) multiply by \(p_m\). The actual operator is
\[
\mathsf Q_N=\sum_m\frac{a_m}{m}T_m^\dagger T_m,\qquad
\boxed{
G_N^\chi=e^{-\mathsf Q_N}
\sum_{K_N^\star<k\le L_N}\frac{\mathsf Q_N^k}{k!}.}
\tag{16}
\]
The first sum converges in operator norm. Every character multiplier commutes with \(G^\chi\).

For a finite matrix unit,
\[
|s_\lambda\rangle\langle s_\mu|
=|s_\lambda\overline{s_\mu}\rangle\langle1|
-[M_{\overline{s_\mu}},|s_\lambda\rangle\langle1|].
\]
Summing the fully folded coefficient matrix gives
\[
\boxed{
\mathcal A_N(a)=|F_{N,a}\rangle\langle1|-\mathcal K_N(a),
\qquad F_{N,a}(U)=[X^a]e^{S_N(X,U)},}
\]
\[
\boxed{\operatorname{Tr}(G_N^\chi\mathcal K_N(a))=0.}
\tag{17}
\]
This is an exact global cancellation of the entire commutator packet before any norm. The remaining rank-one vector is the complete signed physical coefficient function.

Finite compression must retain its excursions. If \(P\) is a finite character projection,
\[
[PGP,PTP]=PT(1-P)GP-PG(1-P)TP.
\tag{18}
\]
Products and dual characters may leave the original character-degree cutoff. The uncompressed identity (17) keeps them.

## A complete Green endpoint

Let \(\mathscr L_N\) be the Haar diffusion generator. On common-rotation-invariant class functions its radial expression is
\[
\mathscr L_N=
\sum_i\partial_{\theta_i}^2+
\sum_{i<j}\cot\frac{\theta_i-\theta_j}{2}
(\partial_{\theta_i}-\partial_{\theta_j}).
\tag{19}
\]
It is the radial form of a smooth group operator; integration by parts has no gauge boundary. Set
\[
\mathscr C_N=-\mathscr L_N,\qquad
\Gamma_N(h,k)=\sum_i\partial_{\theta_i}h\,\partial_{\theta_i}k.
\]
The latter is bilinear: no conjugation is inserted into signed identities. The center-direction correction vanishes on the invariant functions here.

Each \(F_{N,a}\) is a finite character polynomial, since the original physical grading bounds its gauge cycle degree. Define the exact group-Casimir pseudoinverse
\[
\mathcal H_{N,a}=\mathscr C_N^\dagger F_{N,a},\qquad
\mathscr C_N\mathcal H_{N,a}=F_{N,a}-c_N(a).
\tag{20}
\]
Constants are annihilated; every other character is divided by its positive Casimir. This acts on the diagonal class function, not on the difference of two matrix-label Casimirs.

Let \(g_N=\int\chi_NdU=G_N^\chi(0,0)\). Since
\[
\chi_N'(q)=w_{K_N^\star}(q)-w_{L_N}(q),
\]
Haar integration by parts gives
\[
\boxed{
b_N(a)=g_Nc_N(a)+J_{N,K}(a)-J_{N,L}(a),}
\]
\[
J_{N,k}(a)=\int_{SU(N)}w_k(Q_N)
\Gamma_N(Q_N,\mathcal H_{N,a})\,dU.
\tag{21}
\]
This identity completes the entire neutral-degree interior into its two actual endpoints, preserving the signed physical coefficient before the Green operator acts.

The actual Haar mean is evaluated:
\[
\boxed{
\lim_NN^{-2}\log g_N
=\kappa_B^\star\log\frac{a_1}{a_1+1}<0.}
\tag{22}
\]
This is the complete positive neutral-moment theorem at \(f_m=0\): the first ratio \(1/a_m\) is uniquely minimal, and
\(\kappa_B^\star<(a_1+1)/4\). All higher modes and every upper degree are included. Also \(0<g_N<1\) at each finite rank.

Write \(\ell_N,t_N\) for the full low prefix and high-tail arrays. Since \(c_N=\ell_N+b_N+t_N\),
\[
\boxed{
(1-g_N)c_N=\ell_N+t_N+J_{N,K}-J_{N,L}.}
\tag{23}
\]
The entire assigned exterior is consequently
\[
\boxed{
e_N=
\frac{J_{N,K}-J_{N,L}+g_N(\ell_N+t_N)}{1-g_N}
-b_N^\Omega.}
\tag{24}
\]
The complete patch subtraction and all previous two-torus overlaps remain. No external mask has been commuted through the Green operator.

## Complete upper-endpoint control

The Green inverse introduces only a polynomial cost in the following estimate. A canonical SU partition \(\lambda_N=0\), of size \(D\), has
\[
c_\lambda=ND+\sum_i\lambda_i(\lambda_i-2i+1)-D^2/N\ge D.
\]
Indeed the linear term is a sum of column contributions \(h(N-h)\ge h\), and the remaining quadratic term is nonnegative. Also
\(\dim\lambda\le N^D\), and the number of partitions of \(D\) is at most \(2^D\).

For the heat semigroup \(P_t=e^{-t\mathscr C_N}\), put \(T_N=\log(4N^2)\). Its complete character expansion gives
\[
\sup_U|k_{T_N+s}(U)-1|
\le\sum_{D\ge1}(e^{-s}/2)^D\le e^{-s}.
\]
Markov contraction before \(T_N\), followed by this full tail, therefore proves
\[
\boxed{
\|\mathscr C_N^\dagger F\|_\infty
\le(2T_N+1)\|F\|_\infty.}
\tag{25}
\]

For \(F_{N,a}\), let \(D_{\max}=\lfloor j(a)/2\rfloor\) on its physical support. The Casimir and its pseudoinverse preserve the finite balanced representation space of that gauge degree. A one-angle Fourier coefficient estimate gives
\[
\|\partial_{\theta_i}\mathcal H_{N,a}\|_\infty
\le D_{\max}(D_{\max}+1)(2T_N+1)
\|F_{N,a}\|_\infty.
\]
Since \(|\partial_{\theta_i}Q_N|\le2N\sum_m a_m\), the insertion in (21) costs only a polynomial in rank and the charge.

On a fixed strict physical torus \(R\), put
\[
C_R=\sum_m\sup_{\mathcal T_R}|f_m|/m.
\]
Cauchy's formula bounds
\[
\|F_{N,a}\|_\infty\le R^{-a}e^{(N^2+1)C_R}.
\]
The complete Poisson upper endpoint satisfies
\[
w_{L_N}(Q_N)\le e^{-N^2J(\Theta\mid A_\Lambda)},\qquad
A_\Lambda=-\Lambda\log(1-\mathfrak q),
\]
\[
J(\Theta\mid A_\Lambda)
=\Theta\log(\Theta/A_\Lambda)-\Theta+A_\Lambda.
\]
Thus
\[
\boxed{
|J_{N,L}(a)|
\le\operatorname{poly}(N,|a|)\,
R^{-a}e^{N^2\{C_R-J(\Theta\mid A_\Lambda)\}+O(1)}.}
\tag{26}
\]
The existing high cutoff was chosen with this complete source allowance and an arbitrary negative margin. Equation (26) preserves that negative original-window and full Gaussian error. Its additional charge polynomial does not change a quadratic rate.

The original equality test above its old subgravity error consequently transfers to the **single actual lower Green endpoint** \(J_{N,K}\). The factor \(1-g_N\) tends to one by (22). The lower Green kernel retains all nonconstant characters and all original charges; its signed correlation remains unestimated.

## Ward constraint and resonant forcing

The bare Ward insertion has a complete subgravity bound:
\[
\begin{aligned}
W_N(a)
&=[X^a]\int\chi_Ne^{S_N}
\{\mathscr L_NS_N+\Gamma_N(S_N,S_N)\}\,dU\\
&=-[X^a]\int(w_{K_N^\star}-w_{L_N})(Q_N)
e^{S_N}\Gamma_N(Q_N,S_N)\,dU.
\end{aligned}
\tag{27}
\]
On the full optimized torus, \(|\Gamma_N(Q_N,S_N)|\le CN^3\), because
\[
|\partial_{\theta_i}Q_N|\le2N\sum_ma_m,\qquad
|\partial_{\theta_i}S_N|\le2N\sum_m|f_m|.
\]
The complete coercive marker-disk bound therefore gives
\[
\boxed{s_+(W;\alpha_B)\le S_B/2.}
\tag{28}
\]
The high endpoint remains controlled. Fixed further Casimir powers give corresponding finite endpoint identities with polynomial insertions.

Equation (28) does not bound (21): the latter contains the nonlocal inverse applied to the full signed coefficient function. The polynomial-insertion argument cannot replace that Green correlation.

The child also proves the fully column-folded cut-and-join identity. Its forcing is
\[
f_{m+n}-f_mf_n
=g_{m+n}-x^mg_n-x^ng_m-g_mg_n,\qquad f_m=x^m+g_m,
\]
of transverse grade at least \(\min(m,n)\). All equal-Casimir matrix blocks remain. After complete charge-conjugation symmetrization, the off-resonant kernel is real antisymmetric and has zero diagonal, so its actual Gram pairing is another exact two-endpoint normal-derivative current. No resonant forcing or resolvent kernel is assigned a small rate merely from that identity.

## Remaining signed rate

The quantitative result is (10), a global cancellation in the actual fully resummed Gram pairing and its entire outside-phase complement, with original-window and full Gaussian extensions. The structural result is the complete lower Green endpoint in (23)–(26), after its whole upper endpoint is controlled.

The complete scalar-packet coefficient identity may be applied to \(F_{N,a}\) before the Green operator: its outer transverse support remains absent in the target windows. An external phase mask cannot be inserted into that support argument. The patch subtraction in (24) and every previous whole-torus overlap remain explicit.

The signed lower Green-endpoint correlation, equivalently the original exterior rate after its completed errors, is still unknown. The positive canonical block is not an index lower bound, and the evaluated cancellation does not establish the universal entropy equality.
