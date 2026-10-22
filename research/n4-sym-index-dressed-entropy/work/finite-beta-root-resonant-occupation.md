# Resonant occupation and a signed source response

Date: 2026-10-22. The canonical scalar occupation formula gives a uniform estimate for every resonant trace covariance on the actual balanced approach:

$$
\boxed{
\sum_{\substack{m\ge1\\5\mid m}}\rho^m
\left|\mathbb E_{N,t_N}(P_mP_{-m})-5N\right|
\le C_\rho,\qquad 0<\rho<1.
}
\tag{1}
$$

Here \(t_N=e^{2\pi i/5-\beta/N^2}\), and the expectation is the normalized complex scalar Cauchy measure. The constant is independent of \(N\), for sufficiently large \(N\). It is not an absolute-value expectation.

Consequently the actual infinite resonant part of the physical regular source has a negative signed first response. In the pair normalization of the [rooted Fredholm reduction](finite-beta-closed-population-rooted-fredholm.md), its coefficient is

$$
-\frac{\kappa_{\rm pair}}{N^3}+O(N^{-4}),
\qquad
\kappa_{\rm pair}
=-4\beta^2
\sum_{k\ge1}\frac{5k(-e^{-5\beta})^k}
{1-(-e^{-5\beta})^k}>0.
\tag{2}
$$

The corresponding coefficient with the diagonal regular source included is \(-\kappa_U/N^3+O(N^{-4})\), where \(\kappa_U=5\kappa_{\rm pair}/4\). These are genuine signed asymptotics at positive regulator, with every resonant mode retained. They concern differentiation in the regular-source strength at zero. They do not evaluate the full source at strength one, or give a lower bound for the complete physical index. These deductions await independent review.

## Canonical scalar measure

Keep

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\zeta=e^{2\pi i/5},\qquad
\delta_N=\frac{\beta}{N^2},\qquad
t=t_N=\zeta e^{-\delta_N},\qquad
P_m=\sum_{j=1}^Nz_j^m.
\tag{3}
$$

Define

$$
S_t(x)=\frac{(1-x)(1-x^{-1})}
{(1-tx)(1-t/x)},\qquad
\mathbb E_{N,t}F=
\frac{\displaystyle\int_{\mathbb T^N}
F(\mathbf z)\prod_{i<j}S_t(z_i/z_j)d\mu^N}
{\displaystyle\int_{\mathbb T^N}
\prod_{i<j}S_t(z_i/z_j)d\mu^N}.
\tag{4}
$$

The denominator is nonzero for \(|t|<1\). This is the scalar canonical family inside the complete rooted formula, before the regular Gaussian average. The physical rank continues to set \(t_N\) throughout.

The Cauchy expansion represents (4) as a mixture of Fourier Slater determinants indexed by finite sets \(A\subset\mathbb Z_{\ge0}\), \(|A|=N\), with normalized complex weights

$$
\mathbb P_{N,t}(A)=
\frac{t^{\sum_{a\in A}a}}{e_N(D_t)},\qquad
e_N(D_t)=\frac{t^{N(N-1)/2}}{(t;t)_N}.
\tag{5}
$$

The weights sum to one. They are not positive. Each individual Slater density is a probability density on the angle torus, so its trace covariance is

$$
\mathbb E_A(P_mP_{-m})
=N-\#\{a\in A:a+m\in A\},
\qquad m\ge1.
\tag{6}
$$

One way to check (6) is to use the projection kernel
\(\sum_{a\in A}z^aw^{-a}\) and integrate its two-point determinant. The one-point Fourier trace is zero, and the overlap of \(A\) with its shift by \(m\) supplies the subtracted term.

## Finite occupation formula

Let

$$
R_m(A)=\#(A\cap\{0,\ldots,m-1\}),\qquad
M_m(N,t)=\mathbb E_{N,t}(P_mP_{-m}).
$$

For a set \(A\), the right side of (6) counts particles that can move upward by \(m\) into an unoccupied level. Moving such a particle upward gives a bijection with downward moves in the resulting set, and multiplies its weight by \(t^m\). The difference between the two move counts is \(R_m\). Therefore

$$
\boxed{
(1-t^m)M_m(N,t)=\mathbb E_{N,t}R_m.
}
\tag{7}
$$

This is a signed algebraic identity; no positivity estimate is used.

The distribution of \(R_m\) is also explicit. Choosing \(a\) occupied levels below \(m\), and then \(N-a\) levels above it, gives

$$
\boxed{
\pi_{m,a}^{(N)}(t):=
\mathbb P_{N,t}(R_m=a)
=
t^{(m-a)(N-a)}
{m\brack a}_t\,w_N(a;t),
\qquad
w_N(a;t)=\prod_{j=N-a+1}^{N}(1-t^j).
}
\tag{8}
$$

The range is \(0\le a\le\min(m,N)\). In deriving (8), the lower-level generating function is
\(t^{a(a-1)/2}{m\brack a}_t\), and the upper one is
\(t^{m(N-a)}t^{(N-a)(N-a-1)/2}/(t;t)_{N-a}\).
Division by (5) gives the displayed exponent and product. In particular, \(\sum_a\pi_{m,a}^{(N)}=1\).

Combining (7) and (8), and using
\({m\brack a}_t/(1-t^m)={m-1\brack a-1}_t/(1-t^a)\), gives the useful form

$$
\boxed{
M_m(N,t)=
\sum_{a=1}^{\min(m,N)}
\frac{
a\,t^{(m-a)(N-a)}
{m-1\brack a-1}_t\,w_N(a;t)}
{1-t^a}.
}
\tag{9}
$$

The potentially resonant denominator now depends on the number \(a\) of occupied low levels, rather than the observable frequency \(m\). This permits a bound uniform in the complete mode sum.

## Five-level suppression

Put

$$
x_N=\frac{\delta_N N}{2}=\frac{\beta}{2N}.
$$

Every five consecutive factors of \(w_N(a;t_N)\) include one positive-real resonant factor \(1-e^{-\delta_Nj}\). The other factors have modulus at most two. Consequently

$$
|w_N(a;t_N)|
\le2^a x_N^{\lfloor a/5\rfloor},
\qquad 1\le a\le N.
\tag{10}
$$

There is no occupation independence assumption in this bound.

For \(5\nmid a\),

$$
|1-t_N^a|\ge c_*:=\sin(2\pi/5)>0.
$$

For \(5\mid a\), the denominator is real and obeys

$$
1-t_N^a=1-e^{-\delta_Na}
\ge e^{-\beta}\delta_Na.
\tag{11}
$$

The Gaussian binomial has nonnegative integer coefficients, so

$$
\left|{m-1\brack a-1}_{t_N}\right|
\le\binom{m-1}{a-1}.
\tag{12}
$$

Its weighted sum is

$$
\sum_{m\ge a}\rho^m\binom{m-1}{a-1}
=\left(\frac{\rho}{1-\rho}\right)^a.
\tag{13}
$$

Write \(B_\rho=2\rho/(1-\rho)\). For sufficiently large \(N\), \(x_NB_\rho^5\le1/2\). Equations (9)--(13) then bound all nonresonant occupation terms by

$$
\sum_{\substack{a\ge1\\5\nmid a}}
\frac{a}{c_*}\,
B_\rho^a x_N^{\lfloor a/5\rfloor}
\le C_\rho.
\tag{14}
$$

All resonant occupation terms with \(a\ge10\) satisfy

$$
\frac{e^\beta}{\delta_N}
\sum_{b\ge2}(B_\rho^5x_N)^b
\le C_\rho\frac{x_N^2}{\delta_N}
=O_\rho(1).
\tag{15}
$$

The last equality uses the actual balanced relation \(\delta_NN^2=\beta\). Thus only the five-level term \(a=5\) can contribute at order \(N\).

## Leading resonant covariance

Write \(N=5M+r\), \(0\le r<5\). The five consecutive factors in \(w_N(5;t_N)\) include the unique resonant index \(5M=N-r\). The other four factors approach one complete set of nontrivial fifth roots, whose product is five. It follows that

$$
\frac{w_N(5;t_N)}{1-t_N^5}
=N-r+O(\delta_NN^2)=N-r+O(1).
\tag{16}
$$

For clarity, the resonant factor ratio is

$$
\frac{1-e^{-\delta_N(N-r)}}{1-e^{-5\delta_N}}
=\frac{N-r}{5}[1+O(\delta_NN)],
$$

and the product of the other four factors is \(5+O(\delta_NN)\). These two estimates prove (16).

For \(5\mid m\), the \(a=5\) term in (9) is

$$
T_{m,5}=
5e^{-\delta_N(m-5)(N-5)}
{m-1\brack4}_{t_N}
\frac{w_N(5;t_N)}{1-t_N^5}.
\tag{17}
$$

At \(\zeta\), its binomial equals one:
\({m-1\brack4}_{\zeta}=1\). The finite product formula proves this directly, since none of its four denominator factors vanishes. Its degree is \(4(m-5)\), and its coefficient sum is \(\binom{m-1}{4}\), so

$$
\left|{m-1\brack4}_{t_N}-1\right|
\le C\delta_Nm^5.
\tag{18}
$$

Also \(|e^{-\delta_N(m-5)(N-5)}-1|\le\delta_NmN\). Together with (16), these bounds show

$$
|T_{m,5}-5N|
\le C\left(1+m+\frac{m^5}{N}\right),
\qquad 5\mid m.
\tag{19}
$$

Summation with \(\rho^m\), followed by (14) and (15), proves (1). In particular, the bound includes the complete Fourier tail, not just any fixed collection of frequencies.

## Exact root value

There is a useful signed calibration before imposing the balanced relation. For fixed \(N=5M+r\) and fixed \(m\) divisible by five, let \(t\) tend radially to \(\zeta\). In (9), only \(a\le r\) and \(a=5\) survive. Thus

$$
\boxed{
M_m(N,\zeta)=25M+\chi_r,\qquad 5\mid m,
}
\tag{20}
$$

where

$$
\chi_r=
\sum_{a=1}^{r}
\frac{
a\,\zeta^{-a(r-a)}
{4\brack a-1}_{\zeta}}
{1-\zeta^a}
\prod_{j=r-a+1}^{r}(1-\zeta^j),
\qquad\chi_0=0.
\tag{21}
$$

The formula is independent of the positive multiple \(m/5\). For example, \(\chi_1=1\); in particular \(M_m(5M,\zeta)=25M=5N\). The constants \(\chi_r\) can be complex, which is another reason to retain the signed occupation calculation.

Equation (1) is stronger than this fixed-rank calibration for the present purpose: it controls the simultaneous large-rank and positive-regulator limit, and it permits summing the actual source.

## Physical resonant source

Use the same actual \(p,v,t_N\) as in the rooted note:

$$
p=e^{-\beta-i\pi/5},\qquad
v=p\,e^{4\pi i/5+\delta_N/2},\qquad
c_m(\delta)=\frac{g_m(\delta)}m,\qquad
g_m(\delta)=(1-t_\delta^m)
\left[1-\frac{(1-v_\delta^m)^2}{(1-p^m)^2}\right].
\tag{22}
$$

For \(m=5k\), set \(Y_m=p^m=(-1)^ke^{-\beta m}\). There is an exact real formula

$$
g_m(\delta)=
(1-e^{-\delta m})
\frac{
Y_m(e^{\delta m/2}-1)
[2-Y_m(1+e^{\delta m/2})]}
{(1-Y_m)^2}.
\tag{23}
$$

For \(0<\delta<\beta/2\), the square bracket is positive. Consequently \(g_{5k}\) is real, negative for odd \(k\), and positive for even \(k\).

Taylor expansion with a uniform geometric remainder gives, for a fixed sufficiently small \(\delta_0>0\),

$$
c_m(\delta)=
\delta^2m\,\frac{Y_m}{1-Y_m}
+O\!\left(\delta^3m^2e^{-(\beta-\delta_0/2)m}\right),
\qquad
5\mid m,\quad0\le\delta\le\delta_0.
\tag{24}
$$

This estimate follows either by differentiating (23) three times or by the uniformly convergent exponentials in that formula. The denominator \(1-Y_m\) stays uniformly separated from zero.

Define the two exact response functions

$$
\begin{aligned}
\mathcal R_N^{\rm pair}(\lambda)
&=\mathbb E_{N,t_N}
\exp\left[
\lambda\sum_{5\mid m}c_m(\delta_N)(P_mP_{-m}-N)
\right],\\
\mathcal R_N^{U}(\lambda)
&=\mathbb E_{N,t_N}
\exp\left[
\lambda\sum_{5\mid m}c_m(\delta_N)P_mP_{-m}
\right].
\end{aligned}
\tag{25}
$$

They equal one at \(\lambda=0\). At \(\lambda=1\), they retain the complete physical resonant regular source, with or without its diagonal part. They are entire in \(\lambda\) at every fixed rank, because the logarithmic source is uniformly bounded on the compact torus.

Put

$$
S_\beta=
\sum_{k\ge1}\frac{5k(-e^{-5\beta})^k}
{1-(-e^{-5\beta})^k}.
\tag{26}
$$

Apply (1) with a geometric weight large enough to absorb the factors \(m\) and \(m^2\) in (24). The leading covariance is \(5N\), and the weighted remainder is \(O(1)\). Therefore

$$
\boxed{
\begin{aligned}
(\mathcal R_N^U)'(0)
&=5N\delta_N^2S_\beta+O(\delta_N^2+N\delta_N^3)
=\frac{5\beta^2S_\beta}{N^3}+O(N^{-4}),\\
(\mathcal R_N^{\rm pair})'(0)
&=4N\delta_N^2S_\beta+O(\delta_N^2+N\delta_N^3)
=\frac{4\beta^2S_\beta}{N^3}+O(N^{-4}).
\end{aligned}
}
\tag{27}
$$

The subtraction of \(N\) in the pair source accounts for the difference between four and five. The normalization factors in the rooted formula cannot be omitted when translating a response between these conventions.

The leading constant is strictly negative by an elementary infinite-tail estimate. Let \(a=e^{-5\beta}<1/50\). The first term of (26) is \(-5a/(1+a)\), while

$$
\left|
\sum_{k\ge2}\frac{5k(-a)^k}{1-(-a)^k}
\right|
\le
\frac{5a^2(2-a)}{(1-a^2)(1-a)^2}
<
\frac{5a}{1+a}.
\tag{28}
$$

The final inequality follows from \(a(2-a)<(1-a)^3\). Hence \(S_\beta<0\), proving the signs in (2) and (27) without numerical certification. For orientation, direct convergent summation gives
\(\kappa_{\rm pair}\approx0.2163680711\) and
\(\kappa_U\approx0.2704600889\).

## Limit of the response estimate

The canonical occupation weights have exact total variation

$$
\sum_{|A|=N}|\mathbb P_{N,t_N}(A)|
=\frac{|(t_N;t_N)_N|}
{(e^{-\delta_N};e^{-\delta_N})_N}.
\tag{29}
$$

For \(N=5M+r\), grouping the numerator into fifth-root blocks gives

$$
|(t_N;t_N)_N|
=e^{O(1)}C_r\,25^M\delta_N^M M!,
\qquad
(e^{-\delta_N};e^{-\delta_N})_N
=e^{O(1)}\delta_N^N N!,
\tag{30}
$$

where \(C_r=\prod_{j=1}^r|1-\zeta^j|\), with \(C_0=1\). The \(O(1)\) terms are uniform on the balanced sequence: the accumulated errors are \(O(\delta_NN^2)\).

Stirling's formula therefore yields

$$
\log\sum_{|A|=N}|\mathbb P_{N,t_N}(A)|
=\frac45N\log N+O(N).
\tag{31}
$$

This is an exact statement about the occupation measure. It is also the natural absolute majorant obtained from its Slater decomposition; it is not a claimed lower bound for the variation of the pushed-forward angle measure.

In particular, the pointwise \(O(N^2\delta_N^2)=O(N^{-2})\) size of the resonant logarithmic source does not, through this majorant, give a relative estimate for \(\mathcal R_N(1)\). The cancellation used in (7)--(19) controls the first response. Higher connected trace moments require their own signed estimate.

The result thus isolates a small negative resonant susceptibility and shows that its apparent \((1-t^{5m})^{-1}\) enhancement is reduced to order \(N\) after canonical occupation is retained. It does not transfer the source-free covariance estimate to a measure containing the nonresonant physical source, and it does not claim that the complete physical index has negative pressure.
