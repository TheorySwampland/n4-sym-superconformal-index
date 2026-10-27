# Fifth-root conditioning of the physical scalar family

Date: 2026-10-27. Batch 56. The total-variation comparison left by [the paired-defect estimate](scalar-fifth-root-defect-comparison-55.md) encounters an actual exponential cancellation already on the original two-scalar face at the fifth-root phase. For an explicit fixed transverse fugacity of modulus less than one, the original interior physical kernel has total variation at least \(\exp[\gamma N^2-O(N\log N)]\), while its exact normalized physical value has only \(\exp[O(N)]\) growth. Here
\[
\gamma=\frac{1-\cos(2\pi/5)}{80}>0.
\]
The same lower bound applies to the total variation of the exact exterior composition measure. It follows from the actual singleton summand and retains the prescribed \(N^{-2}\) regulator.

This is a conditioning obstruction for a specific physical source at the same scalar phase as the paired-defect theorem. It does not use gauge marks, change the original charges, or refute charge capture. The face calculation does not establish a gap at the interior transverse benchmark. The value of the isolated exterior singleton core requires a separate comparison, identified explicitly below.

## Exact exterior inversion

This section recalls [the reciprocal-current identity](scalar-exterior-reciprocal-current-51.md) in the measure normalization needed for the new conditioning estimate. The inversion itself is an existing result.

Let \(E_N=N(N-1)/2\), retain the original physical relation \(q=xuv/p\), and write
\[
g=(1-x)h,
\qquad
h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)},
\qquad
\mathcal A_g(W)=\operatorname{PE}[g\chi_{\rm adj}(W)].
\tag{1}
\]
Every Adams substitution in this note retains that relation. The exterior singleton functional of the actual composition identity is
\[
\mathscr P_N^{\rm out}[F]
=\frac{(x;x)_N x^{-E_N}}{N!}
\oint_{\mathbb T^N}
\det\left[\frac1{1-xw_i/w_j}\right]
\mathcal A_g(W)F(W)\prod_i\frac{dw_i}{2\pi iw_i}.
\tag{2}
\]
For \(|x|>1\), put \(y=x^{-1}\). Entrywise,
\[
\frac1{1-xw_i/w_j}
=-x^{-1}\frac{w_j}{w_i}
\frac1{1-yw_j/w_i}.
\]
The row and column factors cancel inside the determinant, so
\[
\det K_x=(-x^{-1})^N\det K_y,
\qquad
(x;x)_N=(-1)^Nx^{N(N+1)/2}(y;y)_N.
\tag{3}
\]
Define the normalized interior scalar functional
\[
\mathscr L_{N,y}[F]
=\frac{(y;y)_Ny^{-E_N}}{N!}
\oint\det K_y(W)F(W)\prod_i\frac{dw_i}{2\pi iw_i},
\qquad \mathscr L_{N,y}[1]=1.
\tag{4}
\]
The exact inversion, including its global scalar factor, is
\[
\boxed{
\mathscr P_N^{\rm out}[F]
=y^{E_N}\mathscr L_{N,y}[\mathcal A_gF].
}
\tag{5}
\]
In particular the exterior pure-scalar singleton vacuum is \(y^{E_N}\). The common factor in (5) cancels from its total-variation-to-value ratio.

For a common-scaling-invariant insertion, (5) can be written with the usual normalized Haar measure:
\[
\mathscr P_N^{\rm out}[F]
=y^{E_N}D_N(y)
\int_{SU(N)}\operatorname{PE}[b\chi_{\rm adj}]F\,dU,
\qquad D_N(y)=\prod_{j=2}^N(1-y^j),
\tag{6}
\]
where the effective Adams letter is
\[
b_j=y^j+(1-x^j)h_j(x,u,v,p).
\tag{7}
\]
The regular physical source remains evaluated at \(x\). In particular (6) is not the physical index obtained by replacing every occurrence of \(x\) by \(y\). This distinction matters for its signed value, even though its scalar kernel now has an interior representation.

## Explicit original-charge face

Retain the original coefficients with \(a_3=a_4=0\). On this semigroup face the full letter and regular source are
\[
f=x+u-xu,
\qquad g=(1-x)u.
\tag{8}
\]
This is coefficient restriction in the original four-charge family; it does not substitute zero into the quotient expression \(q=xuv/p\). The fermionic term \(-xu\) is retained.

Choose
\[
\zeta=e^{2\pi i/5},\quad c=\cos(2\pi/5),\quad
u_0=\frac35(1-\overline\zeta),\quad
b_0=|u_0|=\frac65\sin(\pi/5)<1,
\tag{9}
\]
and use the exact exterior regulator
\[
x_N^+=\zeta R_N,
\qquad R_N=e^{\kappa/N^2},\qquad\kappa>0.
\tag{10}
\]
For all sufficiently large \(N\), \(R_N^Nb_0<1\), so the complete regular source and every composition contour stay in their strict analytic chamber.

The inverted singleton letter from (7) is now
\[
b_{N,j}=\bar\zeta^jR_N^{-j}
+(1-\zeta^jR_N^j)u_0^j.
\tag{11}
\]
Its first real mode obeys
\[
\operatorname{Re}b_{N,1}-1
=R_N^{-1}c+\frac35(1+R_N)(1-c)-1
\longrightarrow\frac{1-c}{5}>0.
\tag{12}
\]
The original interior physical kernel, at
\[
x_N^-=\zeta R_N^{-1},
\qquad f_{N,j}=(x_N^-)^j+(1-(x_N^-)^j)u_0^j,
\tag{13}
\]
has the same limiting first real mode. Its regulator and physical letter remain those of the original index.

The example is stable within this face. Every fixed \(u\) in the open set
\[
|u|<1,
\qquad
\operatorname{Re}[(1-\zeta)u]>1-c
\]
has the same argument with positive rate
\(\gamma(u)=\{c-1+\operatorname{Re}[(1-\zeta)u]\}/16\). The choice (9) supplies a simple explicit constant.

## Direct total-variation lower bound

The lower bound can be proved without selecting a gauge saddle or resolving pole clusters. For any of the letters \(d_j=b_{N,j}\) or \(d_j=f_{N,j}\), write its normalized kernel as
\[
d\nu_N(W)
=\frac{C_N}{N!}
\prod_{i<j}|w_i-w_j|^2
\operatorname{PE}[d\chi_{\rm adj}(W)]
\prod_i\frac{d\theta_i}{2\pi},
\qquad w_i=e^{i\theta_i}.
\tag{14}
\]
For the exterior singleton, \(C_N=y_N^{E_N}D_N(y_N)\), with \(y_N=(x_N^+)^{-1}\). For the original normalized interior kernel, \(C_N=D_N(x_N^-)\).

The displayed eigenangle integral uses \(U(N)\); its central phase integrates to one because every factor depends only on gauge ratios. It is therefore exactly the SU integral in (6), not an additional trace constraint.

Use the positive product probability density
\[
\varrho(\theta)=1+\frac12\cos\theta
\quad\text{relative to }\frac{d\theta}{2\pi}.
\tag{15}
\]
It has Fourier moments \(\varrho_{\pm1}=1/4\) and \(\varrho_j=0\) for \(|j|\ge2\). Let \(H_\varrho=\int\varrho\log\varrho\,d\theta/(2\pi)\). Jensen's inequality applied to the positive absolute kernel under \(\varrho^{\otimes N}\) gives
\[
\begin{aligned}
\log\int|d\nu_N|
\ge{}&\log|C_N|-\log N!-NH_\varrho\\
&+(N-1)\alpha_N
+\frac{N(N-1)}{16}(\operatorname{Re}d_1-1),
\end{aligned}
\tag{16}
\]
where \(\alpha_N=\sum_{j\ge1}\operatorname{Re}d_j/j\).

To verify every term, the expected adjoint character is
\[
\mathbb E_{\varrho^{\otimes N}}\chi_{\rm adj}(W^j)
=N-1+N(N-1)|\varrho_j|^2.
\]
The expected logarithm of the Vandermonde is
\(-N(N-1)\sum_{j\ge1}|\varrho_j|^2/j=-N(N-1)/16\). This follows either from the integrable Fourier series of \(\log|1-e^{i\theta}|\) or by radial regularization. Its logarithmic diagonal singularity is integrable under the bounded product density. All plethystic series in (16) are absolutely convergent for each finite \(N\).

The diagonal term is uniformly bounded before multiplication by \(N-1\). On the exterior side it is exactly
\[
\alpha_N
=-\log|1-y_N|-\log|1-u_0|+\log|1-x_N^+u_0|,
\tag{17}
\]
and the interior expression replaces \(y_N,x_N^+\) by \(x_N^-,x_N^-\). The fifth root is separated from one and \(|u_0|<1\), so these expressions remain bounded.

The scalar normalization also has only a subquadratic cost. For \(2\le j\le N\) and sufficiently large \(N\),
\[
|1-y_N^j|\ge1-R_N^{-j}
\ge\frac{\kappa j}{2N^2}.
\tag{18}
\]
The same bound holds for \(x_N^-\). Thus \(\log|D_N|\ge-O_\kappa(N\log N)\), while \(\log|y_N^{E_N}|\ge-\kappa/2\). Combining (12)–(18) gives both actual kernel bounds
\[
\boxed{
\int|d\nu_N^{\rm out}|,
\ \int|d\nu_N^{\rm in}|
\ \ge\exp\left[
\frac{1-c}{80}N^2-O_{\kappa,u_0}(N\log N)
\right].
}
\tag{19}
\]
This is integrated total variation, not a large value at a single gauge configuration. It includes the determinant/Haar factor, scalar normalization, full face source, and the SU subtraction.

## Exact physical value

The complete two-scalar normalized numerator has the exact finite formula recorded in [the original scalar module](scalar-module.md):
\[
P_N^U(x,u)
=\sum_{j=0}^N
\frac{u^j\prod_{a=N-j+1}^{N}(1-x^a)}{(u;u)_j},
\qquad
P_N^{SU}(x,u)=\frac{1-u}{1-xu}P_N^U(x,u).
\tag{20}
\]
At \(u=u_0\), \(|x|\le R_N\), its absolute value is bounded by
\[
|P_N^{SU}(x,u_0)|
\le
\frac{1+b_0}{1-R_Nb_0}
\frac{e^{\kappa(N+1)/(2N)}}{(b_0;b_0)_\infty}
\sum_{j=0}^N(2b_0)^j
=\exp[O_{\kappa,u_0}(N)].
\tag{21}
\]
The product estimate uses \(|1-x^a|\le2R_N^a\), and the denominator is bounded below by the convergent positive product \((b_0;b_0)_\infty\). Thus (21) holds on both prescribed scalar regulators and retains the actual signed physical numerator.

Let \(\mathfrak C_N^{\rm in}=\int|d\nu_N^{\rm in}|/|P_N^{SU}(x_N^-,u_0)|\). With value \(+\infty\) when the denominator vanishes, (19)–(21) imply
\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}\log\mathfrak C_N^{\rm in}
\ge\gamma=\frac{1-c}{80}>0.
}
\tag{22}
\]
Multiplying both kernel and value by \(D_N(x_N^-)^{-1}\) leaves this ratio unchanged. Equation (22) therefore also holds for the unnormalized original SU index.

The proof also permits rank \(m=N-\ell\) while retaining the regulator \(e^{\pm\kappa/N^2}\). Its lower exponent is \(\gamma m^2-O(m\log N)\), and the exact physical value still has logarithm \(O(m)\). In particular, a rank loss \(\ell=o(N)\) does not remove this obstruction for the original interior physical core.

For the exterior continuation, let \(d\nu_N^{\rm comp}\) be the actual signed measure on the disjoint union of the ordered-composition center tori in [the complete string identity](scalar-chain-continuation.md). Its integral is \(P_N^{SU}(x_N^+,u_0)\), and its all-singleton component is exactly (2). Hence
\[
\int|d\nu_N^{\rm comp}|\ge\int|d\nu_N^{\rm out}|,
\qquad
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\frac{\int|d\nu_N^{\rm comp}|}
{|P_N^{SU}(x_N^+,u_0)|}
\ge\gamma.
}
\tag{23}
\]
All composition signs and their exact scalar factors remain in the denominator through the complete identity. The numerator in (23) is the total variation of that actual integration measure. It is not the sum of absolute values of already integrated composition currents; (19) does not evaluate the cancellations within those separate currents.

## Consequence for the paired route

The exterior singleton denominator \(\mathscr P_N^{\rm out}[1]\) is governed by (6)–(7). Formula (20) instead evaluates the completed physical numerator. Thus (23) does not supply an exponential lower bound for the isolated exterior singleton ratio from batch 55. What is now ruled out is a uniform small-conditioning argument for the original interior physical measure or for the full exterior composition measure across this physical face. Completing the composition identity does not make its integration measure close to positive in this example.

The near-identity theorem for \(\mathcal V_\ell\) remains valid at \(u_0\). It concerns a particular inserted function and can survive a large total-variation ratio through a small signed correlation. The actual condition
\[
\delta_N\,
\frac{\int|d\nu_m^{\rm out}|}{|\mathscr P_m^{\rm out}[1]|}\to0
\]
is still unproved for its exterior singleton core. The new calculation gives no reason to replace it by a generic positivity assertion, and it does not imply that this particular defect changes the physical pressure.

A productive next target is therefore the signed paired current itself, or its covariance with the kernel phase, using the complete residual source. [The scalar-projected paired response](scalar-projected-paired-response-56.md) organizes all growing modes and paired degrees in finite-variable Hall–Littlewood moments; retaining the rest of \(\mathcal A_g\) is an additional requirement. A variance bound taken with absolute kernel measure must explicitly account for the exponential conditioning demonstrated here on the original face. No result in this note extends that face obstruction to the full interior transverse benchmark or settles the four-charge capture statement.
