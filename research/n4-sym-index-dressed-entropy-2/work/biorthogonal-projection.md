# A positive Fock bound for a complex scalar trace

Date: 2026-10-28. Status: new analytic operator bound; the universal entropy proposition remains unresolved. The derivation awaits independent review.

A finite set of scalar modes admits a positive Fock comparison even when the scalar parameter is nonreal. The comparison changes the covariance and keeps the resulting complex operator bounded; it does not seek simultaneous normality of the original Hall–Littlewood rank and substitution operators. The finite-dimensional comparison cost is at most \(2^M\), and becomes exactly one in the logarithmic mode range at a fixed Diophantine scalar phase.

The complete physical trace then has subquadratic upper pressure on an explicit fixed scalar phase set of positive measure, together with an independent complex transverse neighborhood centered at \(u=v=p=1/2\). A marker disk of radius \(9/8\) gives exponentially negative upper pressure for extensive source order. The physical modes beyond the finite set remain inside the exact operator, with a controlled norm allowance.

## Scalar probability measure

Use the notation of [extensive-trace.md](extensive-trace.md):
\[
 n=N^2,\qquad q=xuv/p,\qquad
 f_m=x^m+g_m,\qquad g_m=(1-x^m)h_m,
\]
\[
 h_m=1-\frac{(1-u^m)(1-v^m)}
                  {(1-p^m)(1-q^m)},\qquad
 D_N(x)=\prod_{j=2}^N(1-x^j),\qquad P_N(w)=D_N(x)I_N(w).
 \tag{1}
\]
The marker \(w\) occurs once per regular-source insertion, without an Adams substitution.

For \(0<r<1\), define the positive probability measure
\[
 d\mu_{N,r}(U)
 =(r;r)_N
 \exp\left(\sum_{m\ge1}\frac{r^m}{m}
                     |\operatorname{Tr}U^m|^2\right)dU.
 \tag{2}
\]
Its normalization is the exact pure-scalar integral. For every polynomial in finitely many power sums, the positive Hall–Littlewood contraction proves
\[
 \int |F(U)|^2d\mu_{N,r}(U)\le\|F\|_r^2,
 \qquad
 \langle p_\nu,p_\mu\rangle_r
 =\delta_{\nu\mu}\prod_m
       \frac{m^{\nu_m}\nu_m!}{(1-r^m)^{\nu_m}}.
 \tag{3}
\]
This is equation (20) of the preceding trace note expressed as a quadratic form. It is used with that note's recorded evidence status.

## Finite-dimensional covariance change

Let \(\mu\) be a positive measure on \(\mathbb C^M\) satisfying
\[
 \int |F(z)|^2d\mu(z)\le\|F\|_{\mathcal F}^2
 \tag{4}
\]
for the standard Bargmann space with kernel \(e^{z\cdot\bar w}\). Let \(\lambda_m\ge1\), and put
\[
 d\mu_\lambda(z)
 =e^{-\sum_m(\lambda_m-1)|z_m|^2}d\mu(z).
\]
Let \(\mathcal F_\lambda\) be the Bargmann space with kernel
\[
 K_\lambda(z,w)=e^{\sum_m\lambda_m z_m\bar w_m}.
\]
Then
\[
 \boxed{
 \int |F(z)|^2d\mu_\lambda(z)
 \le C_\lambda\|F\|_{\mathcal F_\lambda}^2,
 \qquad
 C_\lambda=\prod_{m=1}^M
                  \max\left\{1,\frac2{\lambda_m}\right\}
 \le2^M.}
 \tag{5}
\]

Here is a direct proof with the dimension cost retained. Set \(d\nu(z)=e^{|z|^2}d\mu(z)\). Applying (4) to the normalized coherent state \(e^{z\cdot\bar w-|w|^2/2}\) gives
\[
 \int e^{-|z-w|^2}d\nu(z)\le1
 \quad\text{for every }w\in\mathbb C^M.
 \tag{6}
\]
The embedding from \(\mathcal F_\lambda\) to \(L^2(\nu)\), given by
\[
 F(z)\longmapsto e^{-\sum_m\lambda_m|z_m|^2/2}F(z),
\]
has normalized Gram kernel of modulus
\[
 |L_\lambda(z,w)|
 =\exp\left(-\sum_m\frac{\lambda_m}{2}|z_m-w_m|^2\right).
 \tag{7}
\]
Set \(q_m=\max\{1,2/\lambda_m\}\). The right side of (7) is at most
\[
 \exp\left(-\sum_m|z_m-w_m|^2/q_m\right).
\]
This last Gaussian is \(\prod_mq_m\) times the convolution of \(e^{-|z-w|^2}\) with a product of normalized complex Gaussian measures of variances \(q_m-1\); variance zero means a point mass. Equation (6) therefore bounds each row and column integral of (7) by \(\prod_mq_m\). Schur's kernel test proves (5). The proof starts with polynomials and extends by the bounded embedding.

Apply (5) to the pushforward of (2) under
\[
 z_m=\sqrt{\frac{1-r^m}{m}}\,p_m(U),\qquad 1\le m\le M.
\]
For any real \(a_m\le r^m\), set
\[
 \lambda_m=\frac{1-a_m}{1-r^m},\qquad
 \langle p_\nu,p_\mu\rangle_a
 =\delta_{\nu\mu}\prod_{m\le M}
       \frac{m^{\nu_m}\nu_m!}{(1-a_m)^{\nu_m}}.
\]
The resulting form estimate is
\[
 \boxed{
 \int |F(U)|^2
 e^{-\sum_{m\le M}(r^m-a_m)|p_m(U)|^2/m}
 d\mu_{N,r}(U)
 \le C_M(r,a)\|F\|_a^2,}
\]
\[
 C_M(r,a)=\prod_{m\le M}
       \max\left\{1,\frac{2(1-r^m)}{1-a_m}\right\}.
 \tag{8}
\]
Unlike an unrestricted Gaussian replacement of the gauge measure, (8) keeps the finite-rank pure-scalar partition function exactly.

## Exact complex operator

Take \(x=re^{i\theta}\), and let \(a_m=\operatorname{Re}x^m\) for \(m\le M\). These numbers satisfy \(a_m\le r^m<1\). On the corresponding positive Fock space \(\mathcal F_a\), let \(e_\nu\) be its normalized power-sum basis. Define the complete-tail matrix
\[
 (A_{N,M}(x,w))_{\nu\mu}
 =(x;x)_N\int_{U(N)}
 e^{\sum_{m\ge1}x^m|p_m(U)|^2/m}
 e^{w\sum_{m>M}g_m(|p_m(U)|^2-1)/m}
 \overline{e_\nu(U)}e_\mu(U)\,dU.
 \tag{9}
\]
The bar concerns the evaluation of the real-coefficient basis \(e_\nu\); it does not conjugate \(x\), \(w\), or any physical fugacity.

Put
\[
 T_M=\sum_{m>M}\frac{|g_m|}{m},\qquad
 G_{\le M}=\sum_{m\le M}\frac{g_m}{m},\qquad
 b_m=\frac{w g_m}{1-\operatorname{Re}x^m}.
 \tag{10}
\]
The whole scalar source is retained in (9), including all scalar modes after \(M\). Since \(\operatorname{Re}x^m\le r^m\) also in those modes, Schwarz and (8) prove the operator bound
\[
 \boxed{
 \|A_{N,M}(x,w)\|
 \le\frac{|(x;x)_N|}{(r;r)_N}
       C_M(r,\operatorname{Re}x)
       e^{(n-1)|w|T_M}.}
 \tag{11}
\]
The factor \(n-1\) bounds the complete adjoint character in modulus. The tail has been bounded inside this exact operator; it has not been dropped from the trace.

Let \(\Gamma_b p_\nu=(\prod_{m\le M}b_m^{\nu_m})p_\nu\). If \(|b_m|<1\), then \(\Gamma_b\) is trace class on \(\mathcal F_a\), with trace norm \(\prod_{m\le M}(1-|b_m|)^{-1}\). The diagonal kernel identity gives the exact physical assembly
\[
 \boxed{
 P_N(w)=e^{-wG_{\le M}}
             \operatorname{Tr}_{\mathcal F_a}
                      \bigl(A_{N,M}(x,w)\Gamma_b\bigr).}
 \tag{12}
\]
Indeed, summing its power-sum diagonal gives
\[
 \sum_\nu b_\nu|e_\nu(U)|^2
 =\exp\left(\sum_{m\le M}\frac{w g_m}{m}|p_m(U)|^2\right),
\]
and the remaining singlet factor in (12) supplies exactly the head's \(-1\). Equation (9) already contains the tail's singlet subtraction.

Combining (11)–(12), and canceling the scalar normalization, gives the finite-rank inequality
\[
 \boxed{
 |I_N(w)|
 \le\frac{|1-x|}{(r;r)_N}\,
 C_M(r,\operatorname{Re}x)
 \exp\left\{|w|\sum_{m\le M}\frac{|g_m|}{m}
                      +(n-1)|w|T_M\right\}
 \prod_{m\le M}
 \left(1-\frac{|w g_m|}{1-\operatorname{Re}x^m}\right)^{-1}.}
 \tag{13}
\]
It applies at arbitrary nonreal scalar values whenever the displayed head ratios are strictly below one. It is a bounded, generally nonnormal complex operator followed by a diagonal trace-class operator. No common positive metric for the original two operators is assumed.

## Diophantine scalar phase

Suppose a fixed scalar phase satisfies
\[
 |\sin(m\theta/2)|\ge\kappa m^{-v}
 \qquad(m\ge1)
 \tag{14}
\]
for some \(\kappa>0\), \(v>0\). For \(0\le s\le1\),
\[
 \frac{|1-se^{i\phi}|}{1-s\cos\phi}
 \le\frac1{|\sin(\phi/2)|}.
 \tag{15}
\]
To verify this, square the left side and write it as
\(1+[s\sin\phi/(1-s\cos\phi)]^2\); its maximum over the radial variable is attained at \(s=1\).

Consequently exponentially small \(h_m\) produce summably small ratios
\[
 \frac{|g_m|}{1-\operatorname{Re}x^m}
 \le\kappa^{-1}m^v|h_m|.
 \tag{16}
\]
At \(r_N=e^{-\tau/n}\) and \(M_N=O(\log N)\), (14) also implies
\[
 \frac{1-r_N^m}{1-\operatorname{Re}x_N^m}
 \le\frac{\tau m^{2v+1}}{2\kappa^2n r_N^m}
 =o(1)
 \quad(1\le m\le M_N),
 \tag{17}
\]
uniformly for fixed \(\kappa,v,\tau\). Thus \(C_{M_N}=1\) for all sufficiently large ranks.

If all transverse moduli are at most \(T<1\), then the complete tail obeys
\[
 T_M\le12\sum_{m>M}\frac{T^m}{m(1-T^m)^2}.
 \tag{18}
\]
Choosing \(M_N=\lceil4\log N/|\log T|\rceil\) makes \(nT_{M_N}\to0\). This is only a norm allowance in (11), with the full tail still present in the identity (12).

If a fixed marker radius \(w_0>1\) satisfies
\[
 \sup_m\frac{w_0|g_m|}{1-\operatorname{Re}x^m}<1
 \tag{19}
\]
uniformly in the stated parameter set, and the ratios have a uniform summable majorant, equations (13), (17), and (18) yield
\[
 \sup_{|w|\le w_0}|I_N(w)|
 \le\frac{C}{(r_N;r_N)_N}.
 \tag{20}
\]
The constant is independent of rank. The pure-scalar denominator has logarithm \(O_\tau(N\log(N+1))\). Cauchy's formula in the marker therefore gives
\[
 \limsup_N N^{-2}\log
 \left|I_N^{\ge\lceil\varepsilon N^2\rceil}\right|
 \le-\varepsilon\log w_0.
 \tag{21}
\]
These conclusions concern the complete index with all original source modes and the full \(SU(N)\) factor.

## Explicit transverse domain at one half

The criterion is satisfied near the Schur center \(u=v=p=t=1/2\) at generic nonreal scalar phases. Let
\[
 \mathcal E=
 \left\{\theta\in[2\pi/3,4\pi/3]:
       |\sin(m\theta/2)|\ge\frac1{100m^2}
       \text{ for every }m\ge1\right\}.
 \tag{22}
\]
This set has positive Lebesgue measure. For each \(m\), the excluded subset of the entire scalar circle has measure \(4\arcsin(1/(100m^2))\le2\pi/(100m^2)\). Hence
\[
 |\mathcal E|
 \ge\frac{2\pi}{3}-\frac{2\pi}{100}\zeta(2)>0.
 \tag{23}
\]
The set need not contain an interval; no open scalar arc is claimed.

Take \(T=3/5\), \(\eta=10^{-9}\), and independently vary
\[
 |u-\tfrac12|,\ |v-\tfrac12|,\ |p-\tfrac12|<\eta,
 \qquad q=xuv/p.
 \tag{24}
\]
All transverse moduli, including \(|uv/p|\), are less than \(T\), uniformly for \(0<|x|\le1\).

At the center,
\[
 h_m^{(0)}=\frac{(1-x^m)t^m}{1-x^m t^m},
 \qquad
 \frac{|g_m^{(0)}|}{1-\operatorname{Re}x^m}
 =\frac{t^m|1-x^m|^2}
        {(1-\operatorname{Re}x^m)|1-x^m t^m|}.
 \tag{25}
\]
Since \(|1-z|^2\le2(1-\operatorname{Re}z)\) for \(|z|\le1\), the last expression is at most \(2t^m/(1-t^m)\le2/3\) for \(m\ge2\). For \(m=1\) and \(\theta\in[2\pi/3,4\pi/3]\), write \(-\cos\theta=a\ge1/2\). Then
\[
 \frac{|1-re^{i\theta}|^2}{1-r\cos\theta}\le1+r,
 \qquad
 |1-tre^{i\theta}|\ge1+rt/2,
\]
so the first-mode ratio is at most \(t(1+r)/(1+rt/2)\le4/5\).

The elementary physical perturbation bound from the preceding trace note gives
\[
 |h_m-h_m^{(0)}|
 \le\frac{20m\eta T^{m-1}}{(1-T)^4}.
\]
Using (15) and the defining bound in (22), its effect on the ratio in (25) is at most
\[
 \frac{2000\eta}{(1-T)^4}
       \sup_m m^3T^{m-1}
 \le\frac{2000\eta(1+4T+T^2)}{(1-T)^8}
 =\frac{91\,796\,875}{8}\eta<\frac1{40}.
 \tag{26}
\]
Therefore throughout (22)–(24), for every \(0<r<1\),
\[
 \frac{|g_m|}{1-\operatorname{Re}x^m}\le\frac{33}{40},
 \qquad
 w_0=\frac98,\qquad
 \frac{w_0|g_m|}{1-\operatorname{Re}x^m}
 \le\frac{297}{320}<1.
 \tag{27}
\]
A uniform summable majorant is \(3750m^2(3/5)^m\). Thus (20)–(21) hold uniformly on this entire fixed scalar phase set and independent complex transverse domain:
\[
 \boxed{
 \sup_{\substack{\theta\in\mathcal E\\(u,v,p)\ \mathrm{in}\ (24)}}
 N^{-2}\log\left(1+
 |I_N(r_Ne^{i\theta},u,v,p)|\right)\longrightarrow0,}
\]
\[
 \boxed{
 \limsup_N N^{-2}\log
 \sup_{\substack{\theta\in\mathcal E\\(u,v,p)\ \mathrm{in}\ (24)}}
 |I_N^{\ge\lceil\varepsilon N^2\rceil}|
 \le-\varepsilon\log(9/8).}
 \tag{28}
\]
The first assertion uses the added one. For the raw logarithm only the upper rate at most zero is proved.

A simpler single-phase example has a larger transverse neighborhood. Take \(\theta_0=2\pi\sqrt2\) modulo \(2\pi\). The integer inequality \(|2m^2-k^2|\ge1\), with \(k\) nearest to \(m\sqrt2\), proves
\[
 |\sin(m\theta_0/2)|\ge\frac1{2m}.
\]
Also \(\cos\theta_0<-1/2\). The same calculation permits \(\eta=1/2{,}000{,}000\) in (24), because its ratio perturbation is bounded by \((78125/2)\eta<1/40\). This is an explicit nonreal, non-root phase.

## Partial coefficient region

The positive-measure theorem can be inserted into the original Cauchy integral on
\[
 |x|=r_N,\qquad |u|=|v|=|p|=\frac12.
\]
Restrict the scalar phase to \(\mathcal E\) and the three transverse phases to a fixed sufficiently small box around zero lying in (24). Let \(d_N(a)\) be this restricted four-phase integral, after the complete signed gauge integral is evaluated. The inverse monomial weight is \(r_N^{-a_1}2^{a_2+a_3+a_4}\). Equation (28) therefore proves
\[
 \lim_{\epsilon\downarrow0}\limsup_N
 N^{-2}\log\left(1+
       \sum_{a\in W_{N,\epsilon}(\alpha)}|d_N(a)|\right)
 \le \max\{0,(\alpha_2+\alpha_3+\alpha_4)\log2\}.
 \tag{29}
\]
At the inherited benchmark \(\alpha_*=(5,3,3,0)\), this upper rate is \(6\log2\), strictly below \(\pi\sqrt{15}/2\).

This controls one actual region of positive four-phase measure. It does not control the complementary phase integral, and is not a counterexample or a complete benchmark upper bound. Exact entropy preservation under deleting this region would additionally need a lower rate exceeding its bound.

## Scope

The covariance-change lemma supplies an actual source-weighted complex operator estimate, with every finite-head dimension factor explicit. It bypasses the simultaneous-normality obstruction by using a bounded complex operator in a different positive Fock space, followed by the physical diagonal source operator.

The comparison is not yet sharp in regions where the head ratios in (19) exceed one. Those regions can carry the unresolved entropy. No lower bound for the complete original coefficients, no fixed open scalar interval, and no universal dressed-entropy equality is established. No numerical optimization or independent review was performed.
