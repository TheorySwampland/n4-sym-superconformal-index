# A certified gap for the five activation coefficients

Date: 2026-10-22. All five finite activation coefficients in the completed binary-core calculation are uniformly nonzero. An Arb certificate encloses the complete physical source, its natural logarithmic phase, and both infinite-series tails. It proves a modulus gap greater than \(0.3\) on neighborhoods that contain the actual regulator and activation parameters for every \(N\ge1000\). This is the finite coefficient step; the physical current decomposition and its asymptotic remainder are supplied separately. The new deduction awaits independent review.

The executable proof is [finite-beta-activation-class-certificate.py](finite-beta-activation-class-certificate.py). Its source inputs are the natural transport phase in [the scalar-residue asymptotic](finite-beta-binary-scalar-residue-asymptotic.md), the complete affine Fourier source, and the uniform mean bound in [the activation phase calculation](finite-beta-activation-phase-mean.md).

## Exact coefficient

Put

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
L=2\pi i\tau,\qquad
Q=e^{-2\pi i/\tau},\qquad
\epsilon=e^{-\pi\sqrt{15}/2}.
\tag{1}
$$

For a nonnegative regulator \(\delta\), use the complete physical branches

$$
\begin{gathered}
\Delta_1=\frac15+\frac{i\delta}{2\pi},\qquad
\Delta_2=\Delta_3=\frac3{10}
+\frac{i(\beta-\delta/2)}{2\pi},\\
a_I=e^{-2\pi i\Delta_I/\tau},\qquad b_I=Q/a_I,\qquad
C_m=\frac{\sum_Ia_I^m-\sum_Ib_I^m}{m(1-Q^m)},\\
h_\delta(z)=\sum_{m\ge1}C_m(z^m-z^{-m}).
\end{gathered}
\tag{2}
$$

Here \(a_I,b_I\) are source parameters; they are distinct from the geometric constant \(a\) below. For real \(\alpha\) near \(2/5\), let \(z=e^{2\pi i\alpha}\), and extract the exact scalar mode:

$$
\begin{aligned}
h_{{\rm rem},\delta}(z)
&=\sum_{m\ge1}
\left[
\left(\frac{C_m}{a_1^m}-\frac1m\right)z^m
-C_ma_1^m z^{-m}
\right],\\
r_t&=\frac{-\delta+2\pi i/5}{L},\\
\Lambda_{T,\delta}(\alpha)
&=2\pi i(r_t+\alpha)+i\pi-\operatorname{Log}(1-z)
+h_{{\rm rem},\delta}(z).
\end{aligned}
\tag{3}
$$

The logarithm in (3) is its analytic branch near \(\alpha=2/5\). The scalar transport calculation proves that this is the natural phase of the regularized gamma row, including its winding. In particular,

$$
q_R=e^{-\Lambda_{T,\delta}(\alpha)}
=R_\delta(tp^\alpha)^{-1}.
\tag{4}
$$

Let

$$
\begin{aligned}
J_\delta
&=\int_0^1
\partial_s\log R_\delta(p^s)\,
\frac{R_\delta(tp^s)}{1+R_\delta(tp^s)}\,ds,\\
H_{\delta,\alpha}
&=\Lambda_{T,\delta}(\alpha)
+i\pi(2\alpha-1)-4\pi i+h_\delta(z)+J_\delta,\\
a&=\frac{25-5i\sqrt{15}}{32},\qquad
\kappa_J=1-a=\frac{7+5i\sqrt{15}}{32}.
\end{aligned}
\tag{5}
$$

The complete-source mean lemma gives the rigorous enclosure

$$
\left|J_\delta-2\pi i(1-a_1)\right|
\le26\pi\epsilon^2
<0.000425,
\qquad 0\le\delta\le\beta/100.
\tag{6}
$$

For \(\xi>0\), the coefficient to be certified is

$$
\boxed{
\mathcal C_{\delta,\alpha,\xi}
=1-\kappa_J(1-q_R)
\sum_{\ell\ge0}q_R^\ell
e^{aH_{\delta,\alpha}(\xi+\ell)}
\frac{e^{2\pi ia(\xi+\ell)}-1}
{2\pi ia(\xi+\ell)}.}
\tag{7}
$$

No phase in (3)--(7) is selected by fitting a numerical value.

## Parameter neighborhood

The certificate covers simultaneously

$$
0\le\delta\le10^{-6},\qquad
\left|\alpha-\frac25\right|\le10^{-6},\qquad
|\xi-\xi_j|\le10^{-3},
\tag{8}
$$

where, in \(K\bmod5=0,1,2,3,4\) order,

$$
(\xi_0,\xi_1,\xi_2,\xi_3,\xi_4)
=\left(\frac12,\frac9{10},\frac3{10},\frac7{10},\frac1{10}\right).
\tag{9}
$$

The actual activation boundary and distance are

$$
\alpha_N=\frac25-\frac{4\delta_N}{5\beta}
=\frac25-\frac4{5N^2},
\qquad
\xi_N=\xi_{K\bmod5}-\frac{4K\delta_N}{5\beta}
=\xi_{K\bmod5}-\frac{4K}{5N^2},
\tag{10}
$$

with \(K=N-1\). These parameters belong to (8) for every \(N\ge1000\). The small shift does not change which midpoint is the last active one, since the smallest unshifted distance is \(1/10\).

If the asymptotic coefficient is instead evaluated at the limiting boundary \(\alpha=2/5\), it is already included in the same certificate. Formula (8) supplies a margin for both formulations.

## Fourier enclosure

The program uses 192-bit Arb complex balls. It computes the first twelve modes of (2) and (3) directly. The scalar extraction is performed algebraically before any evaluation:

$$
\begin{aligned}
\frac{C_m}{a_1^m}-\frac1m
&=
\frac{
\sum_{I=2,3}(a_I/a_1)^m
-\sum_I(b_I/a_1)^m+Q^m
}{m(1-Q^m)},\\
-C_ma_1^m
&=
\frac{-\sum_I(a_Ia_1)^m+\sum_I(b_Ia_1)^m}
{m(1-Q^m)}.
\end{aligned}
\tag{11}
$$

Arb verifies that every geometric base in (2) and (11) has modulus less than \(r=0.004\) throughout (8). Since \(\alpha\) is real, \(|z|=1\). Both Fourier tails after \(M=12\) are therefore bounded by

$$
\frac{12r^{M+1}}
{(M+1)(1-r)(1-|Q|)}
<6.22\times10^{-32}.
\tag{12}
$$

This error is added to both real and imaginary coordinates, so the rectangle contains the full complex tail disk. The independent disk (6) is then added to the exact center of \(J_\delta\). Interval dependence is never discarded; using rectangular balls only enlarges the final enclosure.

For orientation, the resulting enclosures include

$$
\begin{aligned}
H_{\delta,\alpha}
&\in[5.432\pm0.000704]
+i[-5.651\pm0.000618],\\
q_R
&\in[0.0013212\pm0.0000000923]
+i[-0.0041181\pm0.0000000581].
\end{aligned}
\tag{13}
$$

These printed intervals are rounded outward; the assertions use the underlying Arb balls.

## Lerch tail and nonzero result

Define

$$
r_+=q_Re^{a(H_{\delta,\alpha}+2\pi i)},\qquad
r_-=q_Re^{aH_{\delta,\alpha}},\qquad
\Phi(r,1,\xi)=\sum_{\ell\ge0}\frac{r^\ell}{\ell+\xi}.
\tag{14}
$$

Then the series in (7) is exactly

$$
\frac{
e^{a(H_{\delta,\alpha}+2\pi i)\xi}\Phi(r_+,1,\xi)
-e^{aH_{\delta,\alpha}\xi}\Phi(r_-,1,\xi)}
{2\pi ia}.
\tag{15}
$$

Arb proves \(|r_\pm|<0.46\) over the entire parameter box. After the first \(M_L=100\) terms, each Lerch remainder has the elementary bound

$$
\left|\sum_{\ell=M_L}^{\infty}\frac{r^\ell}{\ell+\xi}\right|
\le
\frac{|r|^{M_L}}
{(M_L+\xi_{\min})(1-|r|)},
\tag{16}
$$

where \(\xi_{\min}\) is the lower endpoint of the relevant interval in (8). The program adds this tail before multiplying by the exponential prefactors in (15).

The completed interval calculation proves the following outward-rounded lower bounds:

| \(K\bmod5\) | Center \(\xi_j\) | Certified lower bound for \(\lvert\mathcal C_{\delta,\alpha,\xi}\rvert\) |
|---:|---:|---:|
| 0 | \(0.5\) | \(1.71\) |
| 1 | \(0.9\) | \(6.93\) |
| 2 | \(0.3\) | \(0.34\) |
| 3 | \(0.7\) | \(3.66\) |
| 4 | \(0.1\) | \(0.62\) |

In particular,

$$
\boxed{
\inf_{\text{all five boxes in (8)}}
|\mathcal C_{\delta,\alpha,\xi}|>0.3.}
\tag{17}
$$

The executable assertion is strict and includes both analytic series tails and the full-source error in \(J_\delta\). It is stronger than checking approximate values at five isolated points.

Run the certificate from the repository root with:

~~~text
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-activation-class-certificate.py
~~~

The run completed successfully. This proves the required finite coefficient gap. Converting it to the completed physical-current leading term also uses the separately proved global cap tail, activation-layer asymptotic, scalar fusion identity, and core-box stability; those arguments are not replaced by the certificate.
