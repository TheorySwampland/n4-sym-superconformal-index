# Uniform outer-circle spectral bound

The complete physical quadratic operator has at most one unstable complex direction throughout the actual center sector \(4/5\le r<1\). In a common reference-circle coordinate, one fixed rational vector \(u\), supported on modes \(1,\ldots,15\), satisfies

\[
 H_{\rm rem}(y)\preceq\frac25 I+6uu^*,\qquad
 H(y)\preceq\frac9{10}I+6uu^*,\qquad
 \frac{97}{200}\le y\le\frac{49}{100}.
 \tag{1}
\]

Thus \(Q=H-6uu^*\preceq(9/10)I\), with a uniform stable gap \(1/10\). Every mode, including mode one, and every physical source is retained. The certificate is an operator estimate. The remaining one-complex-variable variational estimate is separate work.

The exact rational direction is

\[
 10^8u=(99448633,\ 2154414,\ -10207616,\ 901492,\ 554717,
 -109245,\ -11785,\ 4823,\ -590,\ 209,\ 7,\ -46,\ 11,\ 2,\ -2,
 0,\ldots).
 \tag{2}
\]

Its normalization is deliberately left exact:

\[
 1.0000000025443345<\|u\|^2<1.000000002544335.
 \tag{3}
\]

## Definition

Fix the physical endpoint

\[
 \theta=\frac{13}{10},\quad
 p=e^{-\theta/17-5\pi i/102},\quad q=p^{50},\quad
 \xi=ie^{-\theta}.
\]

Write \(P=|p|\), \(Q_0=|q|\), and \(X=|\xi|\). The physical trace coefficient decomposes as

\[
 f_m=-\frac{p^m}{1-p^m}+g_m,\qquad
 g_m=\frac{3(\xi^m-\xi^{2m})}{(1-p^m)(1-q^m)}
       -\frac{q^m}{1-q^m}.
 \tag{4}
\]

For \(y>0\), put

\[
 t=\frac{y}{\sqrt{1+y^2}+1},\qquad c=it,\qquad
 M_c(w)=\frac{w+c}{1+cw},\qquad
 M_c(w)^m=c^m+\sum_{k\ge1}C_{mk}(c)w^k.
\]

The reference image circle has center \(iy\), radius

\[
 a=\sqrt{1+y^2},\qquad b=a+y.
\]

On \(\ell^2(\mathbb N)\), define \(v_m(c)_k=\sqrt{k}C_{mk}(c)\) and

\[
 K_{\rm rem}(c)=\sum_{m\ge1}\frac{g_m}{m}v_m(c)v_m(c)^T,
 \qquad H_{\rm rem}(y)=\operatorname{Re}K_{\rm rem}(it).
 \tag{5}
\]

Here the entrywise real part equals the Hermitian part because the kernel is complex symmetric. The source series converges in trace norm: on the whole height interval \(Xb^2<1\), \(X^2b^2<1\), and \(Q_0b^2<1\). Consequently this part of the physical kernel needs no continuation of a divergent Fourier series.

## Vector contribution

The \(p\)-vector contribution is treated using its complete factor operator. Let \(T\) be Dirichlet composition by

\[
 T_p(w)=M_{-c}\bigl(pM_c(w)\bigr),
\]

with constants removed. The nested-circle condition is

\[
 y<\frac{\sinh(\theta/34)}{\sin(5\pi/204)}.
\]

It holds throughout the stated band because

\[
 \frac{\sinh(13/340)}{\sin(5\pi/204)}
 >\frac{273}{550}>\frac{49}{100}.
\]

Thus \(T_p(\overline{\mathbb D})\subset\mathbb D\), and Dirichlet composition gives \(\|T\|<1\). The complete vector family is

\[
 V_p=-\sum_{n\ge1}T^n=-T(I-T)^{-1}.
\]

The exact identity

\[
 \operatorname{Re}V_p
 =\frac12 I-\frac12(I-T^*)^{-1}(I-T^*T)(I-T)^{-1}
 \preceq\frac12I
 \tag{6}
\]

then proves the second inequality in (1) from the first. This step retains every \(p^n\) factor. The \(q\) family remains in \(g_m\).

## Finite certificate

The midpoint is especially simple:

\[
 y_0=\frac{39}{80},\qquad c_0=\frac{3i}{13},\qquad
 a_0=\frac{89}{80},\qquad b_0=\frac85.
\]

Let \(P_J\) project onto modes \(1,\ldots,J\), with \(J=64\), and retain source orders \(1\le m\le100\). A 320-bit Arb calculation encloses the complete \(64\times64\) matrix from these source orders. It proves

\[
 \frac8{25}I-P_{64}\operatorname{Re}
 \left(\sum_{m=1}^{100}\frac{g_m}{m}v_m(c_0)v_m(c_0)^T\right)P_{64}
 +6uu^*\succ0
 \tag{7}
\]

by interval \(LDL^T\) elimination. Every diagonal pivot is strictly positive; the smallest lower bound exceeds \(0.04435820347090749\). No floating eigenvalue is used in this proof. The separate finite discovery computation only selected the rational vector (2).

The coefficient recurrence used for the exact enclosure is

\[
 \begin{split}
 C_{m0}&=c^m,\qquad C_{m1}=m(1-c^2)c^{m-1},\\
 c(k+1)C_{m,k+1}
 &=\bigl[m(1-c^2)-k(1+c^2)\bigr]C_{mk}
   -c(k-1)C_{m,k-1}.
 \end{split}
 \tag{8}
\]

## Complete remainder

For a disk of center modulus \(z\) and radius \(a\), conformal invariance of Dirichlet energy gives the exact norm

\[
 \nu_m(z,a)^2
 =m^2\sum_{j=0}^{m-1}\binom{m-1}{j}^{\!2}
       \frac{z^{2(m-1-j)}a^{2j+2}}{j+1},
 \qquad \nu_0=0.
 \tag{9}
\]

In particular \(\|v_m(c)\|=\nu_m(y,a)\le ma b^{m-1}\). For \(m>L\),

\[
 |g_m|\le
 \frac{3(X^m+X^{2m})}{(1-P^{L+1})(1-Q_0^{L+1})}
 +\frac{Q_0^m}{1-Q_0^{L+1}}.
 \tag{10}
\]

Equations (9)–(10) and

\[
 \sum_{m>L}mz^m
 =z^{L+1}\left[\frac{L+1}{1-z}+\frac{z}{(1-z)^2}\right]
 \tag{11}
\]

bound every omitted midpoint source. At \(L=100\), the operator error is less than \(8.029946\times10^{-14}\).

For the complete mode tail, use the coefficient contour \(R=5/4\). The image of \(R\mathbb D\) under \(M_{it_0}\) is a disk with

\[
 z_R=\frac{t_0(1+R^2)}{1-t_0^2R^2},\qquad
 a_R=\frac{R(1+t_0^2)}{1-t_0^2R^2},\qquad b_R=z_R+a_R.
\]

The weighted Dirichlet identity and coefficient projection imply

\[
 \|(I-P_J)v_m(c_0)\|
 \le R^{-J-1}\nu_m(z_R,a_R).
\]

Therefore the entire source series obeys

\[
 \|K_{\rm rem}-P_JK_{\rm rem}P_J\|
 \le 2R^{-J-1}\sum_{m\ge1}\frac{|g_m|}{m}
       \nu_m(y_0,a_0)\nu_m(z_R,a_R).
 \tag{12}
\]

The first 100 terms use (9). The rest use

\[
 \frac{\nu_m(y_0,a_0)\nu_m(z_R,a_R)}m
 \le ma_0a_R(b_0b_R)^{m-1}
\]

and (10)–(11). The controlling mixed ratio is

\[
 Xb_0b_R<0.907457213561902<1.
\]

This gives the full-mode error

\[
 \|K_{\rm rem}-P_{64}K_{\rm rem}P_{64}\|
 <1.569748\times10^{-5}.
 \tag{13}
\]

This bound is for all source orders simultaneously. There is no unestimated mode block.

## Uniform interval

The exact derivative relation

\[
 (1-c^2)\partial_c v_m(c)=m\bigl(v_{m-1}(c)-v_{m+1}(c)\bigr)
\]

gives, along \(c=it\),

\[
 \left\|\frac{dH_{\rm rem}}{dt}\right\|
 \le \frac2{1+t^2}\sum_{m\ge1}|g_m|
       \nu_m\bigl(\nu_{m-1}+\nu_{m+1}\bigr).
 \tag{14}
\]

Each nonnegative disk moment (9) increases with \(y\). Evaluating it at

\[
 y_+=\frac{49}{100},\qquad
 t_- =\frac{97/200}{\sqrt{1+(97/200)^2}+1}
\]

and using \(1+t^2\ge1+t_-^2\) bounds the whole band. For the source tail, write \(a_+=\sqrt{1+y_+^2}\), \(b_+=a_++y_+\); then

\[
 \nu_m(\nu_{m-1}+\nu_{m+1})
 \le \frac{a_+^2}{b_+^3}
 \bigl[(1+b_+^2)m^2+(b_+^2-1)m\bigr](b_+^2)^m.
 \tag{15}
\]

The certificate evaluates the first 100 terms outward and sums the remaining geometric first and second moments exactly. The resulting bounds are:

| Quantity | Outward bound |
| --- | ---: |
| Finite scalar bound in (7) | \(0.32\) |
| Complete omitted-source norm | \(8.029945174\times10^{-14}\) |
| Complete omitted-mode norm | \(0.0000156974769000\) |
| Maximum center displacement | \(0.001064558150304\) |
| Complete derivative norm in (14) | \(58.164301446958\) |
| Uniform variation | \(0.061919281162049\) |
| Complete uniform scalar bound | \(0.381934978639030<2/5\) |

Combining these bounds with (7) proves (1). The min–max principle then gives at most one eigenvalue of \(H\) above \(1\), since every vector orthogonal to \(u\) has quadratic form at most \(9/10\) times its squared norm.

## Actual outer sector

For the globally transported profile from batch 45, set

\[
 Y=\frac{49}{100},\qquad s=\sin\psi_0,\qquad
 \psi_0=-\frac12\arg(1-f_1).
\]

Its common image circle has height

\[
 y(r)=\frac{Y}{\sqrt{1+\left(\frac{Y}{2s}\right)^2(r^{-1}-r)^2}}.
 \tag{16}
\]

Since \(r^{-1}-r>0\) and its derivative is negative on \(0<r<1\), this height increases strictly and tends to \(Y\). The same Arb run proves

\[
 0.4854093018656539<y(4/5)<0.485409301865654.
 \tag{17}
\]

Thus (1) covers the entire actual sector \(4/5\le r<1\), where the batch-47 profile equals the batch-45 profile.

For completeness, any \(c=re^{i\psi(r)}\) with this height can be written

\[
 c=\frac{h+it}{1+iht},\qquad
 h=\frac{c-it}{1-itc}\in(-1,1),\qquad M_c=M_{it}\circ M_h.
\]

Composition by the real disk automorphism \(M_h\) is a real unitary map on Dirichlet space modulo constants. Consequently the full quadratic operator has the same spectral bound in the actual circle parameterization, with the corresponding transported rank-one direction. Scalar and linear terms must be transformed with the probability measure when using the common reference coordinate.

## Compact auxiliary disk

In the reference-circle probability coordinate, define

\[
 z_k=\frac1{\sqrt{k}}\int_{\mathbb T}w^k\,d\nu(w),\qquad
 h_u(w)=\sum_{k=1}^{15}\frac{u_k}{\sqrt{k}}w^k.
\]

The exact rational vector gives the outward bound

\[
 |u^*z|\le\sup_{\mathbb T}|h_u|
 \le\sum_{k=1}^{15}\frac{|u_k|}{\sqrt{k}}=:M
 <1.076152674118083.
 \tag{18}
\]

For a complex Gaussian auxiliary variable decoupling

\[
 e^{6N^2|u^*z|^2}
 =\frac{N^2}{\pi}\int_{\mathbb C}
 e^{-N^2|\zeta|^2+2N^2\sqrt6\operatorname{Re}(\bar\zeta u^*z)}
 \,d^2\zeta,
\]

the conditional mean has modulus at most

\[
 \sqrt6M<2.636024936920931.
\]

The disk \( |\zeta|\le3\) therefore loses at most the conditional Gaussian fraction

\[
 \exp\bigl[-N^2(3-\sqrt6M)^2\bigr]
 \le e^{-N^2/8},
 \qquad (3-\sqrt6M)^2>0.132477846543413>\frac18.
 \tag{19}
\]

This estimate holds for every reference-circle probability measure and every finite empirical measure. It provides explicit constants for the separate finite-\(N\) auxiliary-variable reduction. Determinant prefactors must use the actual trace-class stable operator \(H-6uu^*\), whose upper bound is

\[
 H-6uu^*\preceq\frac9{10}I.
\]

## Artifact

The [exact finite-\(N\) localization and support-dual reduction](one-nome-single-moment-positive-shape-reduction-51.md) uses this spectral certificate to reduce the actual absolute shape integral to the compact auxiliary disk and stable shape integrals.

The reproducible certificate is [one-nome-chiral-rank-one-certificate-51.py](one-nome-chiral-rank-one-certificate-51.py), with complete pivot enclosures, the exact rational direction, and all remainder bounds in [one-nome-chiral-rank-one-certificate-51.json](one-nome-chiral-rank-one-certificate-51.json). Run it with

```sh
uv run --with python-flint python research/n4-sym-index-dressed-entropy/work/one-nome-chiral-rank-one-certificate-51.py
```

The finite exploratory matrix is preserved separately in [one-nome-chiral-spectral-discovery-51.py](one-nome-chiral-spectral-discovery-51.py) and its JSON output. The final certificate uses one computation thread and 320-bit Arb arithmetic, with no rank scan or SDP solve. The final worker completed successfully. The analytic source, mode, derivative, and transport arguments were checked internally; no separate independent review is claimed.
