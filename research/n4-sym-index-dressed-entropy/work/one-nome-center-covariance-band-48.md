# A covariance bound on an actual middle-center band

Date: 2026-10-27. Batch 48, baseline `410cdb5`. The entry was reread in full. At the unchanged physical source $\theta=13/10$, the complete center cycle of batch 47 has a new certified band:

$$
\boxed{
\left|r-\frac7{10}\right|\le10^{-8}
\quad\Longrightarrow\quad
\mathscr E_{c(r)}(\rho)\le-\frac3{20}
}
\tag{1}
$$

for every complex centered moment sequence of a probability measure with finite Haar logarithmic energy. Here $c(r)=re^{i\psi_{47}(r)}$. Since this band lies above $0.37$, its phase is exactly the original global profile $\psi_{45}$. The corresponding **actual finite-rank complete-shape integral** has the bound

$$
\boxed{\operatorname{TV}\left(\left|r-\frac7{10}\right|\le10^{-8}\right)
\le C N^4 e^{-3N^2/20},\qquad N\ge3.}
\tag{2}
$$

The constant is independent of rank. The outward rate upper bound before weakening it to (1) is $-0.1901490145855873$. All source modes, all centered moments, both real and imaginary moment components, and the actual center Jacobian are included. This result is new and awaits separate review.

The main new device is a positive covariance multiplier. It permits a Gaussian bound after subtracting a finite positive quadratic form whose cost is controlled by positivity of the centered shape measure. A positive-operator inequality retains the stabilizing vector contribution without requiring a very large full compression of that contribution.

## A centered covariance inequality

Use the exact complete form from [batch 45](one-nome-global-center-transport-45.md), with the normalization of [batch 46](one-nome-all-shape-center-shell-46.md):

$$
y_k=\frac{\rho_k}{\sqrt{k}},\quad k\ge2,
\qquad
\mathscr E_c(\rho)=\operatorname{Re}S(c)
+2\operatorname{Re}(\tau(c)^*y)+y^*(H(c)-I)y.
\tag{3}
$$

Let $G$ be any positive semidefinite Hermitian matrix on modes $1,\ldots,M$. On the unit circle put $h_k(u)=u^k/\sqrt{k}$. If $\rho_1=0$, Jensen's inequality gives

$$
\left(\int h\,d\rho\right)^*G\left(\int h\,d\rho\right)
\le\int h^*Gh\,d\rho.
$$

Let $C$ be the compression of $G$ to modes $2,\ldots,M$, extended by zero to the remaining modes. Define

$$
q_0=\sum_{k=1}^M\frac{G_{kk}}k,
\qquad
q_n=\sum_{k=1}^{M-n}\frac{G_{k,k+n}}{\sqrt{k(k+n)}},
\qquad
\eta_n=\sqrt n\,\overline{q_n}\quad(n\ge2).
\tag{4}
$$

Coefficients beyond $M-1$ vanish. The first harmonic of $h^*Gh$ integrates to zero because the shape is centered. Consequently

$$
\boxed{y^*Cy\le q_0+2\operatorname{Re}(\eta^*y).}
\tag{5}
$$

Mode one must remain in $G$ and in the polynomial $h^*Gh$: its mean is zero, but its variance and its covariance with higher modes are useful. The witness below is real symmetric; no restriction to real moments is made in (5).

If $A=I-H+C\ge\alpha I>0$, completing the square in (3) proves

$$
\boxed{\mathscr E_c(\rho)
\le\operatorname{Re}S(c)+q_0
+(\tau(c)+\eta)^*(I-H(c)+C)^{-1}(\tau(c)+\eta).}
\tag{6}
$$

Thus $H<I$ is no longer required. The sufficient condition is $H-C<I$, with the explicit constant and source cost in (4).

## The actual finite-rank inequality

For a centered configuration set $X_k=P_k/\sqrt{k}=Ny_k$. Equation (5) is then the exact pointwise inequality

$$
X^*CX\le N^2q_0+2N\operatorname{Re}(\eta^*X).
$$

Apply the [negative-quadratic estimate of batch 47](one-nome-negative-quadratic-rate-47.md) to the **actual** trace-class operator $H-C$ and source $\tau+\eta$. The centered coarea comparison gives

$$
\int e^{X^*HX+2N\operatorname{Re}(\tau^*X)}\,d\sigma_N
\le C_0N^4
\exp\left\{N^2\left[q_0+(\tau+\eta)^*(I-H+C)^{-1}(\tau+\eta)\right]\right\}.
\tag{7}
$$

On a compact nested center set, the required trace and weighted coefficient sums are uniformly finite. Subtracting the finite matrix $C$ preserves those properties. The determinant prefactor is therefore finite and uniform in the band. Multiplying by the exact scalar $e^{N^2\operatorname{Re}S}|1-c^2|^{-2}$ proves the integrand version of (2) once (6) is certified.

No Gaussian distribution replaces the centered Haar measure in this argument. A scalar multiple of the infinite identity will be used below only to bound the gap and the resolvent; it is never inserted into the Gaussian determinant.

## A positive vector remainder

Retain the full Dirichlet composition operator $D_A$ on modes $k\ge1$ from batch 46. The physical map is

$$
T_A(u)=M_{-c}(A M_c(u)),\qquad M_c(u)=\frac{u+c}{1+cu}.
$$

The maps $T_{p^n}$ are iterates of $T_p$. Hence their operators satisfy $D_{p^n}=D_p^n$, and

$$
V_p=-\sum_{n\ge1}D_{p^n}=-D_p(I-D_p)^{-1}.
\tag{8}
$$

The series converges in operator norm by the small-factor estimate. Nesting makes $D_p$ a contraction. The Cayley identity therefore gives

$$
B:=\frac12I-\operatorname{Re}V_p
=\frac12(I-D_p^*)^{-1}(I-D_p^*D_p)(I-D_p)^{-1}\ge0.
\tag{9}
$$

Let $P$ select modes $1,\ldots,M$, set $F=BP$, and assume $B_{PP}=PBP>0$. The positive block-matrix Schur complement implies

$$
\boxed{B\ge F B_{PP}^{-1}F^*.}
\tag{10}
$$

All these operators include mode one. Centering is imposed after (10). This order is needed for the composition identity and for the positive remainder.

For the finite certificate, $M=24$ and $F_0$ retains its first $J=192$ rows. The complete omitted-row and omitted-factor estimate is supplied by the [column-tail proof](one-nome-vector-nystrom-column-tail-48.md) and [its outward witness](one-nome-vector-column-tail-certificate-48.json):

$$
\|F-F_0\|\le\varepsilon_F<8.857550\times10^{-6},
\qquad
\|B_{PP}-B_{PP,0}\|<7.636192\times10^{-7},
\tag{11}
$$

before the separately bounded finite input conversion errors. The certificate adds $10^{-14}$ for each relevant conversion norm.

Put $D=B_{PP,0}+10^{-5}I$ and $L=D^{-1}$. Outward LDL factorizations prove

$$
D\ge\frac{13}{1000}I,\qquad F_0^*F_0\le10I,
\qquad B_{PP}\le D.
$$

Thus $B_{PP}^{-1}\ge L$, and (10) gives

$$
B\ge F_0LF_0^*-\varepsilon_{\rm Nys}I,
\qquad
\varepsilon_{\rm Nys}
=\frac{1000}{13}\left(2\sqrt{10}\,\varepsilon_F+\varepsilon_F^2\right)
<0.004310.
\tag{12}
$$

This keeps the useful negative contribution of $V_p$ while requiring only 24 complete columns. The column tails converge much faster than a full compression estimate for $V_p$ at this center.

## The remaining complete kernel and source

Write the full operator as

$$
H=\operatorname{Re}V_p+H_{\rm rem}.
$$

The remaining source coefficients are exactly

$$
g_m=\frac{3(\xi^m-\xi^{2m})}{(1-p^m)(1-q^m)}
-\frac{q^m}{1-q^m}.
\tag{13}
$$

At the profile point $r=7/10$, the image-circle outer radius is
$b=\sqrt{1+y^2}+y$, with $y=2\operatorname{Im}c/(1-|c|^2)$. Here $|\xi|b^2<1$. Thus the original source expansion for (13) converges absolutely in operator norm, even though the vector $p$ family was handled separately by (8).

The finite input uses 100 source modes for $H_{\rm rem}$, evaluated in 512-bit Arb arithmetic. Since

$$
\|M_c^m\|_{\mathcal D}
\le m b^{m-1}\frac{|1-c^2|}{1-|c|^2},
$$

the entire omitted source tail is bounded by geometric sums of the form $\sum_{m>100}m z^m$. Its certified norm is below $1.446\times10^{-14}$. The full moment-compression tail of $H_{\rm rem}$ is bounded separately with the physical-factor column-area formula of batch 46, including every omitted factor. It is below $5.147\times10^{-6}$.

The complete linear vector uses the exact physical logarithmic coefficients

$$
L_k=\frac{(-1)^k}{k}
\left[c^k+\sum_A m_A(d_A^k-c^k)\right],
\qquad
d_A=\frac{c(1-A)}{1-Ac^2},
\tag{14}
$$

where $m_A$ is the coefficient of $D_A$ in the full operator. Retained factors are $p^n$ through $n=220$, $q^n$ through $n=3$, and both chiral families with $0\le a\le220$, $0\le b\le3$. The geometric omitted-factor sum and the full $k>192$ tail are included. The scalar uses 100 source modes and the bound $|f_m|<30$ for its remainder.

Combining (12)--(14), at the point one obtains an upper operator of the form

$$
H\le\overline H
=\frac12I+P_JH_{{\rm rem},0}P_J-F_0LF_0^*
+\varepsilon_0 I,
\qquad \varepsilon_0<0.004315.
\tag{15}
$$

The upper operator has a scalar tail. It is used through inverse monotonicity in (6), while the actual operator remains in (7).

## Extension along the actual profile

The exact point is

$$
c_0=\frac7{10}e^{i\psi_{45}(7/10)},
\qquad
\psi_{45}(r)=\arcsin\frac{\sin\psi_0(1-r^2)}
{\sqrt{(1-r^2)^2+(2r\sin\psi_0/(49/100))^2}},
\quad \psi_0=-\frac12\arg(1-f_1).
\tag{16}
$$

Numerically $c_0\simeq0.6892955415832981+0.12194940079142554i$, but the certificate constructs (16) in Arb from the exact physical source.

The complex disk $|c-c_0|\le10^{-3}$ has height below $0.483483$, while the full vector nesting threshold is above $0.497175$. The chiral nesting condition holds as well. On this disk, summing contraction bounds for large physical factors and the explicit small-factor bounds proves

$$
\|K\|<68.059,\qquad
\|\Pi_{\ge2}L\|_{\mathcal D}<23.671,\qquad
|S|<20.959.
\tag{17}
$$

For the linear bound, the exact logarithmic coefficient norm is used; the differences $d_A^k-c^k$ retain their $O(|A|)$ size in the physical tail. The scalar bound follows from $|f_m|<30$.

The established global profile derivative bound $|\psi_{45}'|<32$ implies $|c'(r)|<33$. Therefore the radial interval in (1) is contained in $|c-c_0|\le33\times10^{-8}$. Banach-valued Cauchy estimates extend (15), the complete source vector, and the scalar to the entire radial interval. The resulting error budget is:

| Quantity | Outward upper bound |
| --- | ---: |
| Point operator error | $0.004315$ |
| Operator variation over the band | $0.022467$ |
| Complete linear error, including variation | $0.007817$ |
| Scalar variation | $0.006919$ |
| Covariance constant $q_0$ | $0.581108$ |
| Complete resolvent source rate | $0.005005$ |

The [fixed rational matrix](one-nome-center-covariance-gram-48.json) has denominator $10^8$. Exact-ball LDL factorizations prove its positivity and the full gap

$$
I-\overline H+C\ge\frac1{20}I.
\tag{18}
$$

The infinite tail of this operator is scalar, and its finite block is verified in Arb. For the finite source $s_0$ and complete source error $\delta_s$, the bound used is

$$
(\tau+\eta)^*(I-H+C)^{-1}(\tau+\eta)
\le\left[\sqrt{s_0^*(I-\overline H+C)^{-1}s_0}
+\frac{\delta_s}{\sqrt{1/20}}\right]^2.
\tag{19}
$$

The finite solve is enclosed in Arb. Equations (6), (17)--(19), and the scalar remainder produce the successful outward rate bound in (1). The exact center Jacobian is bounded by 33 on this band, and $|1-c^2|^{-2}$ is bounded, so (7) yields (2).

## Reproduction and scope

The fixed witness uses these inputs and stages:

* [Rational Gram matrix](one-nome-center-covariance-gram-48.json).
* [Arb point-input generator](one-nome-center-covariance-nystrom-48.py) and [point data](one-nome-center-covariance-nystrom-48.json).
* [Outward vector-column tail generator](one-nome-vector-column-tail-certificate-48.py) and [tail data](one-nome-vector-column-tail-certificate-48.json).
* [Final interval certificate](one-nome-center-covariance-interval-certificate-48.py) and [successful output](one-nome-center-covariance-interval-certificate-48.json).

From the repository root, the reproducible commands are:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 uv run --with python-flint --with numpy python research/n4-sym-index-dressed-entropy/work/one-nome-center-covariance-nystrom-48.py
uv run --with python-flint python research/n4-sym-index-dressed-entropy/work/one-nome-vector-column-tail-certificate-48.py
uv run --with python-flint python research/n4-sym-index-dressed-entropy/work/one-nome-center-covariance-interval-certificate-48.py
```

The point-input generator now uses the saved rational Gram and performs no optimization. Finite SDP calculations selected the candidate; the final witness uses only fixed data, analytic tail bounds, and outward arithmetic. The separate [coarse finite diagnostic](one-nome-center-covariance-diagnostic-48.py) and [its output](one-nome-center-covariance-diagnostic-48.json) are not certificate inputs. That deliberately coarse vector majorant failed to establish negativity. The non-outward [column-tail assessment](one-nome-vector-column-tail-assessment-48.json) is likewise superseded by the outward tail certificate.

On the single admissible $\psi_{47}$ cycle, the currently covered regions are:

* The new [origin interval](one-nome-origin-all-shape-certificate-48.md), $0\le r\le1/20$, with rate $\mathscr E\le-(18/5)r^2$ and disk total variation $O(N^2)$.
* The previous batch-46 shell $|r-\sqrt{13}/12|\le10^{-6}$, whose constant phase agrees with $\psi_{47}$ there.
* The new band (1).
* The previously proved [outer boundary annulus](one-nome-center-boundary-suppression-46.md), where $\psi_{47}=\psi_{45}$.

The intervening compact radii, including the profile transition on $[0.36,0.37]$, remain unresolved. This is not a complete center cover or a conclusion about the physical index. A complete negative cover together with the polynomial origin estimate would give a subexponential upper bound; a nonzero signed limit would additionally require control of the signed origin contribution.

All workers exited. No report edit or commit was made by this branch. The batch stops at the successful origin and middle-band certificates; no adaptive radial sweep was started.
