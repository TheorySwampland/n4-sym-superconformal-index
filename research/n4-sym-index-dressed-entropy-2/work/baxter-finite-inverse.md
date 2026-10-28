# Finite-rank Baxter inverse and physical source kernel

Date: 2026-10-28. Ninth analytic batch. Status: exact finite-variable inverse construction and a complete physical kernel, with uniform all-degree spectral bounds. The required signed pressure bound remains unresolved.

After restricting to partitions of length at most \(N\), the inverse of the exact Macdonald rank operator has a convergent finite-variable difference-operator realization. A finite Macdonald difference generator times Noumi's operator gives the inverse directly at the physical rank, without an expansion over longer partitions. Its vacuum normalization cancels the complete U-reference factor. The original SU index is then the signed trace of this inverse followed by the physical source compressed through the Macdonald section.

The forward operator and its inverse have uniformly polynomial spectral bounds at a legal slow scalar radius, through every partition degree and all complex phases. An explicit source-twisted inverse kernel is also obtained, and its finite-rank trace is well defined at the physical source. Its signed trace has not been bounded below the required \(0.027\) allowance. Taking the kernel's modulus returns the original gauge-integrand estimator and is not a new estimate for that trace.

## Finite space and physical source

The [unit entry](../ENTRY.md) and [current report](../output/report.md) were reread in full. Use

\[
q=xuv/p,\qquad
f_m=b_m+A_mH_m,\qquad
b_m=\frac{x^m-p^m}{1-p^m},
\]
\[
A_m=\frac{1-x^m}{1-p^m},\qquad
H_m=\frac{u^m+v^m-(uv)^m-q^m}{1-q^m}.
\tag{1}
\]

Let \(\Lambda_N\) be the algebra of symmetric polynomials in \(N\) auxiliary variables \(Z=(z_1,\ldots,z_N)\). Ordinary Macdonald polynomials \(P_\lambda^{(N)}(Z;p,x)\), with \(\ell(\lambda)\le N\), form a basis. Write \(\pi_N\) for evaluation of a stable symmetric function on these \(N\) variables, and define the linear section

\[
\iota_N P_\lambda^{(N)}=P_\lambda
\qquad(\ell(\lambda)\le N).
\tag{2}
\]

The finite source operator used throughout is exactly

\[
T_H^{[N]}=\pi_NT_H\iota_N,
\qquad
T_H p_\nu=H_\nu p_\nu.
\tag{3}
\]

The section in (2) is part of the definition. For a generic physical alphabet, \(T_H\) does not preserve \(\ker\pi_N\), so (3) is not the algebra homomorphism obtained by assigning \(p_m\mapsto H_mp_m\) in an arbitrary \(N\)-variable polynomial presentation. No such replacement is made below.

The original rank operator on this finite-variable space has the nonzero multiplier

\[
C_NP_\lambda^{(N)}=d_{N,\lambda}P_\lambda^{(N)},\qquad
d_{N,\lambda}
=\prod_{i=1}^{N}
\frac{(x^{N-i+1};p)_{\lambda_i}}
{(px^{N-i};p)_{\lambda_i}}.
\tag{4}
\]

Zero rows are included by \((a;p)_0=1\). Every factor is nonzero in \(|p|,|x|<1\). Partitions longer than \(N\) are absent before any inverse or infinite product is considered.

## Finite Noumi inverse

Define the finite Macdonald difference generator \(\mathscr D_N(s)\) by its spectral action

\[
\mathscr D_N(s)P_\lambda^{(N)}
=\prod_{i=1}^{N}(1-s a_i)P_\lambda^{(N)},
\qquad
a_i=p^{\lambda_i}x^{N-i}.
\tag{5}
\]

It is a polynomial of degree \(N\) in \(s\), whose coefficients are the usual finite Macdonald difference operators. Let \(\mathscr N_N(\zeta)\) be Noumi's operator with eigenvalue

\[
\mathscr N_N(\zeta)P_\lambda^{(N)}
=\prod_{i=1}^{N}
\frac{(\zeta x a_i;p)_\infty}
{(\zeta a_i;p)_\infty}
P_\lambda^{(N)}.
\tag{6}
\]

The explicit shift formula and eigenrelation are given in [Borodin–Corwin–Remenik, Definition 3 and Proposition 4](https://arxiv.org/pdf/1509.00701#page=2). In the present variables the formula is

\[
\begin{aligned}
(\mathscr N_N(\zeta)F)(Z)
={}&\sum_{\nu\in\mathbb Z_{\ge0}^{N}}
\zeta^{|\nu|}
\frac{\Delta(p^\nu Z)}{\Delta(Z)}
\prod_{i,j=1}^{N}
\frac{(xz_i/z_j;p)_{\nu_i}}
{(pz_i/z_j;p)_{\nu_i}}\\
&\hspace{20mm}\times
F(p^{\nu_1}z_1,\ldots,p^{\nu_N}z_N),
\qquad
\Delta(Z)=\prod_{i<j}(z_i-z_j).
\end{aligned}
\tag{7}
\]

Both sides are initially interpreted degreewise and near \(\zeta=0\). The physical evaluation \(\zeta=p\) is justified below.

The operator needed for the inverse is

\[
\boxed{\qquad
\mathscr B_N=\mathscr D_N(x)\mathscr N_N(p).
\qquad}
\tag{8}
\]

All operators in (8) have the same Macdonald eigenvectors. The elementary Pochhammer relation
\((z;p)_\infty=(1-z)(pz;p)_\infty\) gives

\[
\mathscr B_NP_\lambda^{(N)}
=B_{N,\lambda}P_\lambda^{(N)},\qquad
\boxed{
B_{N,\lambda}
=\prod_{i=1}^{N}
\frac{(x^{N-i+1}p^{\lambda_i};p)_\infty}
{(x^{N-i}p^{\lambda_i+1};p)_\infty}.}
\tag{9}
\]

Comparing (9) with (4) proves

\[
\boxed{
C_N^{-1}=\frac{\mathscr B_N}{B_{N,\varnothing}},
\qquad
C_N=B_{N,\varnothing}\mathscr B_N^{-1}.}
\tag{10}
\]

This is an identity of finite-variable operators on every degree. In particular, no limiting value of an operator on partitions longer than \(N\) is used.

The vacuum factor telescopes:

\[
\boxed{
B_{N,\varnothing}
=\prod_{j=0}^{N-1}
\frac{(x^{j+1};p)_\infty}{(px^j;p)_\infty}
=\frac{(x;x)_N(px^N;p)_\infty}{(p;p)_\infty}.}
\tag{11}
\]

The [actual-nome reference](scalar-uniform-projection.md) gives the original U-reference partition

\[
Z_N^{\mathrm{ref},U}
=\frac{(p;p)_\infty}
{(x;x)_N(px^N;p)_\infty}
=B_{N,\varnothing}^{-1}.
\tag{12}
\]

Thus the vacuum factor cancels exactly when the SU index is restored:

\[
\boxed{
I_N(x,u,v,p)
=\exp\left[-\sum_{m\ge1}\frac{f_m}{m}\right]
\operatorname{Tr}_{\Lambda_N}
\bigl(\mathscr B_N^{-1}T_H^{[N]}\bigr).}
\tag{13}
\]

The trace in (13) has the physical analytic interpretation established below. The entire SU subtraction is the displayed exponential.

## Convergence of the physical shift operator

Fix \(|p|=P<1\), \(|x|=r<1\), and a point \(Z\) of distinct unit-modulus coordinates. For every \(\nu_i\ge0\),

\[
\left|
\frac{(xz_i/z_j;p)_{\nu_i}}
{(pz_i/z_j;p)_{\nu_i}}
\right|
\le
M_{P,r}:=
\prod_{k\ge0}\frac{1+rP^k}{1-P^{k+1}}
<\infty.
\tag{14}
\]

Also \(|\Delta(p^\nu Z)|\le2^{N(N-1)/2}\). If \(F\) is bounded on the closed unit polydisc, every shifted value in (7) has modulus at most that bound. Consequently, for \(|\zeta|<1\),

\[
\sum_{\nu}
\left|\text{the \(\nu\)-term of (7)}\right|
\le
\frac{2^{N(N-1)/2}M_{P,r}^{N^2}}
{|\Delta(Z)|}
\|F\|_\infty(1-|\zeta|)^{-N}.
\tag{15}
\]

This proves fixed-rank absolute convergence at \(\zeta=p\), locally uniformly away from coordinate collisions. On a polynomial \(F\), the degreewise spectral action (6) is analytic throughout \(|\zeta|<1\), because \(|a_i|\le1\). It agrees with (7) near zero and therefore at \(\zeta=p\). Its symmetric polynomial value supplies the continuation across the removable coordinate collisions.

The cancellation at collisions is part of the complete shift operator; (15) is not used as a bound near \(\Delta(Z)=0\). Its \(N^2\) constant is also not a small-pressure estimate. The role of (15) is to remove a convergence ambiguity in the finite inverse representation.

## Exact inverse kernel

Set

\[
\gamma_{p,x}(w)=\frac{(xw;p)_\infty}{(w;p)_\infty},
\qquad
\Delta_{p,x}(Z)
=\prod_{i\ne j}\gamma_{p,x}(z_i/z_j)^{-1},
\qquad
c_0=\frac{(p;p)_\infty}{(x;p)_\infty}.
\tag{16}
\]

The finite Macdonald bilinear form is

\[
\langle F,G\rangle'_N
=\frac1{N!}\int_{\mathbb T^N}
\Delta_{p,x}(Z)F(Z)G(Z^{-1})\,d^\times Z.
\tag{17}
\]

Let \(b_\lambda\) be the inverse stable Macdonald norm. The Cauchy kernel

\[
\Pi_{p,x}(Z,W)
=\prod_{i,j=1}^{N}\gamma_{p,x}(z_iw_j)
=\sum_{\ell(\lambda)\le N}
b_\lambda P_\lambda^{(N)}(Z)P_\lambda^{(N)}(W)
\tag{18}
\]

and finite norm formula give

\[
\boxed{
(\mathscr B_N^{-1}F)(Z)
=\frac{c_0^N}{N!}
\int_{\mathbb T^N}
\Delta_{p,x}(W)\Pi_{p,x}(Z,W^{-1})F(W)\,d^\times W.}
\tag{19}
\]

For polynomial \(F\), (19) is first a coefficientwise kernel identity, or an integral with the \(Z\)-radii less than one. This is the finite Baxter Cauchy transform of [Gerasimov–Lebedev–Oblezin, Theorem 2.1](https://arxiv.org/pdf/1204.0926#page=11), with its scalar factor retained.

Here is a normalization check independent of any boundary kernel interpretation. Orthogonality makes the right side of (19) act on \(P_\lambda^{(N)}\) by \(c_0^N b_\lambda\langle P_\lambda,P_\lambda\rangle'_N\). The finite norm identity gives

\[
c_0^N b_\lambda\langle P_\lambda,P_\lambda\rangle'_N
=Z_N^{\mathrm{ref},U}d_{N,\lambda}
=B_{N,\lambda}^{-1},
\tag{20}
\]

which is exactly (9).

## Source compression inside the kernel

Apply \(T_H^{[N]}\) to the output variable in (19). The Macdonald section means precisely that \(P_\lambda^{(N)}(Z)\) is replaced by the stable plethystic evaluation \(P_\lambda[HZ]\), subsequently evaluated on the \(N\) variables \(Z\). The sum then evaluates by the stable Cauchy identity:

\[
\begin{aligned}
\sum_{\ell(\lambda)\le N}
b_\lambda P_\lambda[HZ]P_\lambda^{(N)}(W^{-1})
&=\sum_{\lambda}
b_\lambda P_\lambda[HZ]P_\lambda(W^{-1})\\
&=\exp\left[
\sum_{m\ge1}\frac{A_mH_m}{m}
p_m(Z)p_m(W^{-1})\right].
\end{aligned}
\tag{21}
\]

The extension of the sum in the first line is valid because \(P_\lambda(W^{-1})=0\) for \(\ell(\lambda)>N\). It does not assert preservation of the evaluation ideal by \(T_H\).

Therefore the complete source-twisted inverse has the kernel

\[
\boxed{
\mathcal K_{N,H}(Z,W)
=c_0^N\exp\left[
\sum_{m\ge1}\frac{A_mH_m}{m}
p_m(Z)p_m(W^{-1})\right].}
\tag{22}
\]

The associated integral measure is \(\Delta_{p,x}(W)d^\times W/N!\), exactly as in (19). This is a kernel for \(T_H^{[N]}\mathscr B_N^{-1}\), whose degreewise trace equals the trace in (13).

At the physical radii \(|u|=|v|=1/4\), \(|p|=4/5\), \(|q|\le5/64\), one has \(|H_m|\le(41/59)^m\). Also \(|A_m|\le2/(1-|p|)\). Hence the series in (22) converges absolutely and uniformly for \(Z,W\in\mathbb T^N\); in fact it is analytic for the \(Z\)-variables in a strictly larger polydisc. More generally, if \(|u|,|v|,|q|\le T<1\) and \(|p|\le P<1\), then

\[
|H_m|\le\frac{4T^m}{1-T},
\qquad
|A_mH_m|\le\frac{8T^m}{(1-P)(1-T)}.
\tag{22a}
\]

Thus this finite-rank kernel construction works throughout fixed strict physical compact sets, including points where an individual \(|H_m|\) exceeds one. It does not require a convergent unrestricted stable Fock trace.

For completeness, this yields a genuine trace-class realization at each finite rank without a common positive Macdonald metric. Regard (22), including its finite continuous measure factor, as an integral kernel on ordinary \(L^2(\mathbb T^N)\). Its output is symmetric and analytic in \(Z\) in a polydisc of radius \(R>1\). Expansion in the \(Z\)-monomials gives rank-one operators whose norms sum: their coefficients decay like \(R^{-D}\), while the number of degree-\(D\) monomials is polynomial in \(D\) for fixed \(N\). Thus the operator is trace class. Its image lies in the symmetric Hardy subspace, and its trace is the diagonal kernel integral. This statement is fixed-rank; the resulting trace-norm bound has not been made subquadratic in \(N\).

Taking that diagonal gives

\[
\boxed{
\operatorname{Tr}_{\Lambda_N}
\bigl(\mathscr B_N^{-1}T_H^{[N]}\bigr)
=\frac{c_0^N}{N!}
\int_{\mathbb T^N}
\Delta_{p,x}(Z)
\exp\left[\sum_{m\ge1}\frac{A_mH_m}{m}
|p_m(Z)|^2\right]\,d^\times Z.}
\tag{23}
\]

Indeed

\[
c_0^N\Delta_{p,x}(Z)
=\prod_{i\ne j}(1-z_i/z_j)
\exp\left[\sum_{m\ge1}\frac{b_m}{m}|p_m(Z)|^2\right].
\tag{24}
\]

Equations (13), (23), and (24) recover the exact original signed SU gauge integral. They keep its source compression and every mode; they do not replace the observable by a naive \(N\)-oscillator trace.

## Uniform spectral bounds including the inverse

The finite restriction also permits a two-sided bound uniform in the unbounded degree. Write \(r=e^{-\delta}\), \(\delta>0\), and keep \(|p|=P<1\). In (9),

\[
|a_i|=P^{\lambda_i}r^{N-i}\le r^{N-i}.
\]

Using \(\log|1-z|\le|z|\) and
\(-\log|1-z|\le |z|/(1-|z|)\) gives

\[
\boxed{
\log|B_{N,\lambda}|
\le\frac1{(1-r)(1-P)^2}.}
\tag{25}
\]

For the reciprocal, isolate the zero-\(p\)-power factor in each numerator Pochhammer of (9). Its total reciprocal is bounded by

\[
\prod_{i=1}^{N}
\bigl(1-r^{N-i+1}P^{\lambda_i}\bigr)^{-1}
\le(r;r)_N^{-1}.
\tag{26}
\]

All remaining numerator factors contain a positive \(p\)-power, as do the denominator factors. Summing their logarithmic estimates proves

\[
\boxed{
\log|B_{N,\lambda}^{-1}|
\le-\log(r;r)_N
+\frac{P(2-P)}{(1-P)^2(1-r)}.}
\tag{27}
\]

Neither (25) nor (27) uses a row or degree cutoff beyond the exact \(\ell(\lambda)\le N\). The complete scalar product obeys the elementary estimate

\[
\begin{aligned}
-\log(r;r)_N
&\le\sum_{j\ge1}\sum_{k\ge1}\frac{e^{-\delta jk}}k
=\sum_{k\ge1}\frac1{k(e^{\delta k}-1)}\\
&\le\frac1\delta\sum_{k\ge1}\frac1{k^2}
=\frac{\pi^2}{6\delta}.
\end{aligned}
\tag{28}
\]

Since \((1-e^{-\delta})^{-1}\le1+\delta^{-1}\), there is an explicit constant \(K_P\) such that

\[
\boxed{
\sup_{\ell(\lambda)\le N}
\max\{\log|B_{N,\lambda}|,\log|B_{N,\lambda}^{-1}|\}
\le K_P(1+\delta^{-1}).}
\tag{29}
\]

For example, the sum of \(1/(1-P)^2\), \(P(2-P)/(1-P)^2\), and \(\pi^2/6\) is a valid \(K_P\). Thus at

\[
\delta_N=\frac1{\log(N+1)}
\]

the complete finite-rank forward and inverse spectra have polynomial bounds, uniformly over every degree and all phases. The vacuum factor and the spectra of \(C_N^{\pm1}\) inherit polynomial bounds as well. This sharpens the earlier all-row forward estimate by retaining the inverse at full length.

These spectral facts are not operator-norm assertions in a positive space where the physical source is also normal. The source-twisted kernel in (22) provides such an ordinary Hilbert-space operator, but (29) does not bound its singular values.

## Remaining finite signed problem

The finite-rank inverse is now explicit through either the convergent difference formula (8) or the Cauchy transform (19). Its original SU trace is (13), with the correctly compressed source, and its complete physical kernel is (22). The accumulating long-partition poles from the preceding infinite-space construction are absent.

The missing estimate is a rank-uniform signed bound on (23), or an appropriate bound on the already assembled operator (22), at the small gravitational allowance. Separate eigenvalue bounds cannot supply it. Taking the modulus of the diagonal kernel in (23) and using (24) gives the original gauge-integrand modulus, so that operation does not produce a new signed estimate.

No complete pressure below \(27/1000\) at transverse radius \(1/4\), or below the alternative \(191/62500\) allowance, has been established. The construction does not add another row cutoff or use the earlier unweighted vertex packet as a replacement for the index. It supplies a finite-variable inverse and a fully specified analytic source kernel on which the remaining cancellation must be proved.

No numerical rank experiment, independent review, shared-report edit, or commit was performed. The universal entropy proposition remains unresolved.
