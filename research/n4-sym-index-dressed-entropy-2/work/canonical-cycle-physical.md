# Physical obstruction to the rooted canonical majorant

Date: 2026-10-28. Status: a quadratic-rate obstruction on an actual physical kernel and its original Gaussian field space, awaiting independent review. It disproves the unmodified pointwise comparison with the naturally rooted relative cycle determinant and a fixed linear orbital-bulk cost. It does not disprove a comparison after Gaussian averaging, a clipped quadratic majorant, or the entropy proposition.

The root guide and full unit entry were read. This note uses the exact canonical identity in [fermion-cluster-pressure.md](fermion-cluster-pressure.md), the symmetric-field convention in [root-cycle-boundary.md](root-cycle-boundary.md), and the completed orbital norm in [root-cycle-bulk.md](root-cycle-bulk.md). No numerical scan, report edit, commit, or independent review was performed. The Markdown style skill was applied.

## Physical family

Take

\[
t=\frac29,\qquad
r_N=\exp[-1/\log(N+e)],\qquad
x_N=-r_N,\qquad
u=v=-t,\quad p=t,\quad q=-r_Nt.
\tag{1}
\]

These are legal original physical fugacities, with the dependent fugacity \(q=xuv/p\). Retain the full physical source

\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad g_m=(1-x^m)h_m.
\tag{2}
\]

For the first mode, write

\[
H_N=-h_1
=\frac{(1+t)^2}{(1-t)(1+r_Nt)}-1>0,
\qquad
\gamma_N=-g_1=(1+r_N)H_N.
\tag{3}
\]

Then

\[
H_N\longrightarrow\frac47,
\qquad \gamma_N\longrightarrow\frac87.
\tag{4}
\]

Use the actual symmetric Gaussian field

\[
V_\xi(z)=\sum_{m\ge1}\sqrt{g_m/m}
\left(\xi_mz^m+\overline{\xi_m}z^{-m}\right).
\tag{5}
\]

At the field point \(\xi_1=y\in\mathbb R\), \(\xi_m=0\) for \(m\ge2\), choose \(\sqrt{g_1}=i\sqrt{\gamma_N}\). The field is

\[
V_y(z)=i\sqrt{\gamma_N}\,y(z+z^{-1}).
\tag{6}
\]

This selects points of the full physical field space. It does not replace or truncate the physical couplings in (2).

## Exact canonical characteristic function

Let \(D_xe_j=x^je_j\) on the Hardy basis and define

\[
\mathfrak F_N(y)
=\frac{[s^N]\det[I+sD_xT(e^{V_y})]}{a_N^0},
\qquad
a_N^0=\frac{x^{N(N-1)/2}}{(x;x)_N}.
\tag{7}
\]

The Cauchy determinant identity, including its scalar normalization, gives

\[
\mathfrak F_N(y)
=\int_{U(N)}
\exp\left[iy\,2\sqrt{\gamma_N}\operatorname{Re}\operatorname{Tr}U\right]
\,d\mu_{N,x}(U),
\tag{8}
\]

where

\[
d\mu_{N,x}(U)
=(x;x)_N
\exp\left[\sum_{m\ge1}\frac{x^m}{m}
|\operatorname{Tr}U^m|^2\right]dU,
\qquad x=-r_N.
\tag{9}
\]

For every fixed \(N\), the series in (9) converges uniformly in \(U\). Its exponential is strictly positive because every \(x^m\) is real. Every factor of \((x;x)_N\) is positive, and the scalar Cauchy integral is \((x;x)_N^{-1}\), so (9) is a probability measure. The original unitary contour has not moved.

Thus (8) is the characteristic function of a real random variable

\[
X_N=2\sqrt{\gamma_N}\operatorname{Re}\operatorname{Tr}U,
\qquad |X_N|\le A_N:=2\sqrt{\gamma_N}N.
\tag{10}
\]

The scalar measure is invariant under \(U\mapsto e^{i\phi}U\). Hence \(X_N\) is centered and symmetric, \(\mathfrak F_N\) is even on the real axis, and \(|\mathfrak F_N(y)|\le1\). All these assertions concern the actual single coefficient in (7), rather than a product of rotated grand determinants.

The auxiliary \(U(N)\) measure in (9) is exactly the one in the fixed-rank representation of the original \(SU(N)\) index. The complete relation is

\[
D_N(x)I_N=e^{-G}\,\mathbb E\mathfrak F_N(\xi),
\qquad
D_N(x)=\prod_{j=2}^N(1-x^j),
\quad G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{11}
\]

Here \(\mathfrak F_N(\xi)\) denotes (7) for the full field (5). At (1), \(|G|=O_t(1)\), and both scalar normalization directions satisfy \(\log^+|D_N^{\pm1}|=O(\log N)\). Consequently restoring these \(SU(N)\) factors cannot remove a quadratic-rate obstruction for the fixed-field coefficient.

## Logarithmic integral bound

Let \(F(z)=\mathbb E e^{izX}\), where \(X\) is real, centered, and supported in \([-A,A]\). Then

\[
\boxed{\displaystyle
\int_{\mathbb R}\frac{-\log|F(t)|}{t^2}\,dt\le\pi A.}
\tag{12}
\]

The integral is understood as an extended nonnegative integral; the bound proves its finiteness. In particular, isolated real zeros cause no problem.

To prove (12), set \(H(z)=e^{iAz}F(z)\). For \(\operatorname{Im}z>0\),

\[
H(z)=\mathbb E e^{iz(X+A)},\qquad |H(z)|\le1.
\]

The Poisson–Jensen inequality for the bounded analytic function \(H\) gives, for every \(v>0\),

\[
\log|H(iv)|
\le\frac1\pi\int_{\mathbb R}
\frac{v}{t^2+v^2}\log|H(t)|\,dt.
\tag{13}
\]

The same statement follows by applying the subharmonic mean inequality on upper half-discs and passing to their limit. On the real boundary \(|H(t)|=|F(t)|\). Also \(F(iv)=\mathbb E e^{-vX}\ge1\) by Jensen's inequality and \(\mathbb EX=0\). Therefore (13) implies

\[
\frac1\pi\int_{\mathbb R}
\frac{-\log|F(t)|}{t^2+v^2}\,dt
\le A-\frac{\log F(iv)}v\le A.
\tag{14}
\]

Let \(v\downarrow0\) and apply monotone convergence. This proves (12) without a field asymptotic or a matrix saddle approximation.

Applying (12) to (8), then setting \(t=Nz\), gives the exact estimate

\[
\boxed{\displaystyle
\int_{\mathbb R}\frac{-\log|\mathfrak F_N(Nz)|}{z^2}\,dz
\le2\pi\sqrt{\gamma_N}\,N^2.}
\tag{15}
\]

## Quadratic gap inside the retained field annulus

For the two-cycle, the naturally rooted relative boundary determinant of [root-cycle-boundary.md](root-cycle-boundary.md) is

\[
\mathcal C_2(x;\xi)
=\exp\left[\sum_{m\ge1}b_{2,m}(x)h_m|\xi_m|^2\right],
\qquad b_{2,m}(x)=\frac{1-x^{-m}}2.
\tag{16}
\]

At (6), put

\[
\alpha_N=\frac{1+r_N^{-1}}2H_N>0.
\]

Then

\[
|\mathcal C_2(x;Nz,0,\ldots)|
=e^{-\alpha_NN^2z^2},
\qquad \alpha_N\longrightarrow\frac47.
\tag{17}
\]

Define

\[
R_N(z)=\log|\mathfrak F_N(Nz)|+\alpha_NN^2z^2.
\]

On \(E=[-8,-1]\cup[1,8]\), equation (15) yields

\[
\int_E\frac{R_N(z)}{z^2}\,dz
\ge N^2\left(14\alpha_N-2\pi\sqrt{\gamma_N}\right).
\tag{18}
\]

Since \(\int_Ez^{-2}dz=7/4\) and \(R_N\) is even, there is a \(z_N\in[1,8]\) such that

\[
\boxed{
\frac1{N^2}\log
\frac{|\mathfrak F_N(Nz_N)|}
{|\mathcal C_2(x;Nz_N,0,\ldots)|}
\ge c_N,
\qquad
c_N=\frac47\left(14\alpha_N-2\pi\sqrt{\gamma_N}\right).}
\tag{19}
\]

The lower bound has the strictly positive limit

\[
\boxed{
c_N\longrightarrow
c_*:=\frac{32}7-\frac{8\pi}7\sqrt{\frac87}
>\frac{248}{343}>\frac7{10}.}
\tag{20}
\]

For the displayed elementary comparison, use \(\pi<22/7\) and \(\sqrt{8/7}<15/14\). No numerical scan is involved. The existence of \(z_N\) follows from a weighted average of the actual coefficient, and does not require choosing any favorable rank subsequence.

The unweighted field norm used in [gaussian-boundary-pressure.md](gaussian-boundary-pressure.md) is

\[
W_0=\sum_m\sqrt{|h_m|/m}\,|\xi_m|.
\]

At the field in (19),

\[
\frac{W_0}N=\sqrt{H_N}\,z_N
\in[\sqrt{H_N},8\sqrt{H_N}].
\tag{21}
\]

Its limiting range lies in \((0,10)\), since \(8\sqrt{4/7}<10\). Therefore the obstruction lies inside the retained annulus \(\epsilon N<W_0<10N\), for every fixed \(0<\epsilon<\sqrt{4/7}\) and all sufficiently large ranks. It is not relegated to the previously controlled very large Gaussian tail.

## Complete orbital bulk does not repair the comparison

For the negative orbital shifts required by the operator identity, the exact two-cycle field at (6) is

\[
V_y(z)+V_y(x^{-1}z)
=i\sqrt{\gamma_N}\,y
\left[(1-r_N^{-1})z+(1-r_N)z^{-1}\right].
\tag{22}
\]

Thus its Wiener norm on the original auxiliary circle is

\[
\sqrt{\gamma_N}|y|(1-r_N)(1+r_N^{-1}).
\tag{23}
\]

The centered all-field bulk majorant of [root-cycle-bulk.md](root-cycle-bulk.md), with the original-circle annulus choice \(a=\delta_N/2\), is on this field

\[
Y_{2,N}(y)
=2\sqrt{\gamma_N}|y|\frac{1-r_N}{r_N}.
\tag{24}
\]

Indeed the exact effective covariance is
\(g_1^{(2)}=g_1(1+x)(1+x^{-1})=\gamma_N(1-r_N)^2/r_N\). Formula (24) bounds (23) and includes the same original-circle margin used for the complete bulk estimate.

Uniformly for \(1\le z\le8\),

\[
Y_{2,N}(Nz)=O(\delta_NN).
\tag{25}
\]

Consequently, for every fixed \(c\ge0\), the family (19) satisfies

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}\log
\frac{|\mathfrak F_N(Nz_N)|}
{|\mathcal C_2(x;Nz_N,0,\ldots)|
 e^{cNY_{2,N}(Nz_N)}}
\ge c_*>0.}
\tag{26}
\]

In particular, no deterministic \(\ell_N=o(N^2)\) can make

\[
|\mathfrak F_N(\xi)|
\le e^{\ell_N}|\mathcal C_2(x;\xi)|e^{cNY_{2,N}(\xi)}
\tag{27}
\]

hold throughout the physical Gaussian field space, or throughout the retained macroscopic annulus. The same conclusion holds with the actual orbital symbol norm \(\|A_2\|^{cN}\), since it is bounded by the exponential in (27). Multiplicative scalar or \(SU(N)\) factors of subquadratic logarithmic size do not alter the contradiction.

The radius in (1) is not essential: (19)–(26) hold for any \(r_N\to1\). Its specified slow choice demonstrates the obstruction in precisely the regime where the central canonical field contribution has already been evaluated.

## Gaussian scope

The finitely supported field in (19) is not a typical Gaussian sample. This does not rescue a uniform pointwise inequality, including an almost-sure version with a deterministic loss: for each fixed \(N\), the strict violation persists on an open neighborhood of that field in an analytic weighted Wiener norm. The fixed-rank integral, the rooted quadratic factor, and the orbital norm are continuous there. The original Gaussian law has positive measure on every such neighborhood of a finitely supported field. One may see this by first restricting finitely many independent Gaussian coordinates and then making the weighted tail small using its summable expectation.

No lower bound on the size of these neighborhood probabilities at speed \(N^2\) is claimed. Hence (26) is not an obstruction to a bound obtained only after the full Gaussian average. It also does not exclude replacing a negative boundary exponent by zero, using a directional half-variance quadratic form, or retaining cancellation in the weighted canonical correction. In particular, a factor such as \(\max\{1,|\mathcal C_2|\}\) is not contradicted by this purely imaginary-field family.

The reason for failure is precise: the modulus of the relative determinant predicts Gaussian suppression in a negative physical quadratic direction, whereas a compactly supported canonical characteristic function cannot sustain that suppression over a macroscopic interval. The full weighted boundary correction must compensate at quadratic scale somewhere in that interval. This establishes a physical limitation of the unmodified rooted determinant comparison and leaves the signed Gaussian average unresolved.
