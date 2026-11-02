# Caloron infrared branch difference

## Result

At every fixed positive caloron size, all nonintegrable far-center terms of the complete leading scalar-Gaussian charged cubic insertion are a single-valued meromorphic function $C(\tau)^2$ times coefficients independent of the insertion time. There is a linear infrared divergence and a logarithmic one. The two-contraction term contributes to the first but not the second; the logarithmic coefficient comes entirely from the three-contraction channel.

Consequently a reference subtraction weighted by $C^2$ defines a convergent center germ at this order. Both counterterms cancel in a same-endpoint branch difference. They also cancel in the comparison between the prescribed continuation to $\tau_b$ and the physical value at $-\tau_b$, because $C(-\tau_b)^2=C(\tau_b)^2$.

This removes a far-center infrared ambiguity from the fixed-size branch difference of this bare semiclassical insertion. It does not construct the full screened correlator, perform the size integral, determine the global continued integration cycle, or justify the expansion at $\lambda_N=\sqrt N$.

## Convention and complete tail

Use canonical scalar components, $\langle Z^a(x)\bar Z^b(y)\rangle_0=\delta^{ab}G_\beta(x-y)$, and charged operators $O_+=\kappa_Nd^{abc}Z^aZ^bZ^c$, $O_-=\kappa_Nd^{abc}\bar Z^a\bar Z^b\bar Z^c$. At zero external spatial separation put

\[
C(\tau)=\frac1{4\beta^2\sin^2(\pi\tau/\beta)},
\qquad
u_\rho=1+\frac{2\pi^2\rho^2}{\beta^2}.
\tag{1}
\]

Let $\mathcal T_N(\tau;a_0,\mathbf a;\rho)$ denote the sum of all four Wick/profile terms after normalized core and orientation Grassmann integration, including the thermal partition subtraction. The center-independent measure and determinant factors are not included. Write $r=|\mathbf a|$; the insertions have the same spatial position. Then

\[
\boxed{
\mathcal T_N(\tau;a_0,\mathbf a;\rho)
=C(\tau)^2\left[\frac{A_{2,N}(\rho)}{r^2}
+\frac{A_{3,N}(\rho)}{r^3}\right]+O_N(r^{-4}),
}
\tag{2}
\]

with

\[
\boxed{
\begin{aligned}
A_{2,N}(\rho)
&=\frac{9\kappa_N^2\rho^2}{2\beta^2}
\frac{N^2-4}{N}
\left[\frac{2(N-2)}{u_\rho}-(2N-1)\right],\\
A_{3,N}(\rho)
&=\frac{9\pi\kappa_N^2(N^2-4)\rho^4}{\beta^3}.
\end{aligned}
}
\tag{3}
\]

These coefficients are for one charged ordering. The Hermitian probe doubles them. Restoring any common center-independent fermion partition factor, Jacobian, or determinant multiplies both coefficients and preserves their time dependence.

The remainder in (2) is uniform in $a_0\in[0,\beta]$ and on compact complex $\tau$-sets avoiding $\beta\mathbb Z$, at fixed $N$ and size. The same estimates hold on compact size sets away from zero-mode normalization zeros, with sufficiently large $r$. No rank-uniform remainder or size-integrated bound is asserted.

## Image sum before radial expansion

The exact scalar kernels are recorded in [caloron-contracted.md](caloron-contracted.md). At large $r$, their background sums satisfy

\[
s_x=s_y=\frac\pi{\beta r}+O(e^{-2\pi r/\beta}/r),
\qquad p_x-p_y=O(e^{-2\pi r/\beta}).
\]

Set

\[
h=\frac{\pi\rho^2}{\beta r},\qquad
\varpi=1+h,\qquad
d_r=\frac{\rho^2}{8\beta^2r^2\varpi},\qquad
q=\cot\frac{\pi\tau}{\beta}.
\tag{4}
\]

The exact outer image sums are evaluated before expanding $h$. For $\delta_k=\tau-k\beta$,

\[
\begin{aligned}
\mathsf L_1&=\sum_k\frac1{\delta_k^2+4r^2}
=\frac{\pi}{2\beta r}
\frac{\sinh(4\pi r/\beta)}
{\cosh(4\pi r/\beta)-\cos(2\pi\tau/\beta)},\\
\mathsf L_2&=\sum_k\frac1{(\delta_k^2+4r^2)^2}
=-\frac1{8r}\partial_r\mathsf L_1.
\end{aligned}
\tag{5}
\]

Thus $\mathsf L_1=\pi/(2\beta r)+\text{exponentially small}$ and $\mathsf L_2=\pi/(16\beta r^3)+\text{exponentially small}$. The odd companion sum $\sum_k\delta_k/(\delta_k^2+4r^2)$ is exponentially small, whereas the symmetric meromorphic sum $\sum_k1/\delta_k=(\pi/\beta)\cot(\pi\tau/\beta)$ remains. The combinations used in the original kernels are absolutely convergent.

Substitution into the exact triplet and doublet kernels gives, up to exponentially small terms, the algebraic expressions

\[
\begin{aligned}
b_0&=C-d_r,& b_3&=q\,d_r,\\
u&=C-2d_r,&v&=2q\,d_r,\\
w&=C-\frac{\rho^2}{4\beta^2r^2\varpi^2}
-\frac{\rho^4}{8\beta^2r^4\varpi^2}.
\end{aligned}
\tag{6}
\]

The regular longitudinal propagator term is essential here. Its algebraic part is $h^2[\pi/(2\beta r)-1/(2r^2)]$ before division by $4\pi^2\varpi^2$, and cancels one of the quadratic-$h$ terms in the longitudinal image sum.

Expanding (6) only after this summation yields

\[
\begin{aligned}
b_0-C&=-\frac{\rho^2}{8\beta^2r^2}
+\frac{\pi\rho^4}{8\beta^3r^3}+O(r^{-4}),\\
u-C&=-\frac{\rho^2}{4\beta^2r^2}
+\frac{\pi\rho^4}{4\beta^3r^3}+O(r^{-4}),\\
w-C&=-\frac{\rho^2}{4\beta^2r^2}
+\frac{\pi\rho^4}{2\beta^3r^3}+O(r^{-4}).
\end{aligned}
\tag{7}
\]

The off-diagonal coefficients $v,b_3$ start at $r^{-2}$ and enter the cubic invariant only quadratically. There are three triplet and $4(N-2)$ real doublet components. Hence

\[
\operatorname{tr}_{\rm adj}(\Delta-C\mathbf1)
=-\frac{(2N-1)\rho^2}{4\beta^2r^2}
+\frac{N\pi\rho^4}{2\beta^3r^3}+O(r^{-4}).
\tag{8}
\]

The three-propagator color product linearizes as
$3C^2(N^2-4)\operatorname{tr}_{\rm adj}(\Delta-C\mathbf1)/N$. Nonlinear corrections begin at $r^{-4}$. Its Wick factor $6\kappa_N^2$ therefore gives

\[
\mathcal T_{N,3}^{\rm sub}
=C^2\left[
-\frac{9\kappa_N^2\rho^2(N^2-4)(2N-1)}{2N\beta^2r^2}
+\frac{9\pi\kappa_N^2(N^2-4)\rho^4}{\beta^3r^3}
\right]+O_N(r^{-4}).
\tag{9}
\]

The free term has already been removed by the thermal partition subtraction. For $N=3$, before multiplying by $6\kappa_3^2$, the color bracket is $-25\rho^2C^2/(4\beta^2r^2)+15\pi\rho^4C^2/(2\beta^3r^3)+O(r^{-4})$.

## Absence of a profile logarithm

The exact orientation scalar coefficient in [caloron-profile.md](caloron-profile.md) is

\[
t(x)=\frac{S(x)[1+\rho^2A(r)]}{\Pi_x},
\qquad
\Pi_x=1+\rho^2S(x),
\qquad A(r)=\frac\pi{\beta r}\tanh\frac{\pi r}{\beta}.
\]

Thus

\[
t(x)-S(x)=\frac{\rho^2S(x)[A(r)-S(x)]}{\Pi_x}
\]

is exponentially small, and the orientation-only product has no algebraic $r^{-3}$ correction. Its normalized two-contraction contribution is consequently

\[
\mathcal T_{N,2}^{\rm orient}
=\frac{9\kappa_N^2\rho^2(N^2-4)(N-2)}
{N\beta^2u_\rho}\frac{C^2}{r^2}
+O_N(r^{-4})+\text{exponentially small}.
\tag{10}
\]

The potential core contribution can be excluded at order $r^{-3}$ by its exact Grassmann grading. Decompose its quadratic profile into

\[
C_{\rm core}=C_{\xi\xi}+C_{\xi t}+C_{tt},
\qquad
C_{\xi\xi}=O(r^{-3}),\quad
C_{\xi t}=O(r^{-2}),\quad
C_{tt}=O(r^{-1}).
\tag{11}
\]

These estimates follow from the ADHM inverse and projected fermionic rows. With the positive diagonal comparison operator
$D_{0,ii}=r^2+(\operatorname{Re}\tau-a_0-i\beta)^2$, the Sherman–Morrison formula gives a uniform bound on $D_0^{1/2}fD_0^{1/2}$ for large $r$. The analytic left and right rows for $\xi$ are $O(r^{-3/2})$ in this weighted norm, while those for $t$ are $O(r^{-1/2})$. Their products give (11); the closed scalar-inverse core term is of type $\xi t$ and is $O(r^{-2})$. Complex continuation uses separate analytic rows, not complex conjugation of $\tau$.

Each power of $\mathcal K$ supplies two $\xi$ and two $t$ coordinates. The product of two core scalar profiles must therefore supply $\xi^2t^2$. Its surviving possibilities are $C_{\xi\xi}C_{tt}$ and $C_{\xi t}C_{\xi t}$, both $O(r^{-4})$. The apparent $C_{tt}C_{\xi t}$ term of order $r^{-3}$ cannot saturate the core integral. Products involving mixed coset profiles have core degrees not divisible by four and vanish in this two-profile channel; a core–orientation product vanishes for the same reason.

Finally $\Delta-C\mathbf1=O(r^{-2})$, so replacing either of the two leading free propagators in (10) gives at most $O(r^{-4})$. This proves that the complete two-contraction term has no logarithmic tail. The zero- and one-contraction terms contain six and four scalar profiles, each $O(r^{-1})$, and are $O(r^{-6})$ and $O(r^{-4})$. Adding (9)–(10) proves (2)–(3) for the entire insertion.

The weighted ADHM bounds and exact hyperbolic image sums are uniform for bounded complex insertion times away from contact. At sufficiently large $r$, the covariant denominators and $\Pi_x,\Pi_y$ are bounded away from zero uniformly on those compact sets. Thus the $O(r^{-4})$ remainder is holomorphic and integrable uniformly in the far-center region. This is stronger than a real-axis power count and is needed for the continuation statement below.

## Weighted reference and branch difference

At fixed size define the center cutoff integral

\[
\mathcal G_{N,L}(\tau;\rho)
=\int_0^\beta da_0\int_{|\mathbf a|<L}d^3\mathbf a\,
\mathcal T_N(\tau;a_0,\mathbf a;\rho).
\]

Its complete divergent part is

\[
\mathcal G_{N,L}^{\rm div}(\tau;\rho)
=4\pi\beta C(\tau)^2
\left[A_{2,N}(\rho)L
+A_{3,N}(\rho)\log(L/\ell)\right],
\tag{12}
\]

where $\ell$ is a fixed positive reference length. Both terms are single-valued meromorphic functions of $\tau$. There is no additional nonintegrable dependence involving $\cot(\pi\tau/\beta)$: those off-diagonal kernel terms enter only the integrable remainder.

Choose a fixed separated physical reference time $\tau_\star$. Then

\[
\boxed{
\mathcal D_N(\tau,\tau_\star;\rho)
=\lim_{L\to\infty}
\left[
\frac{\mathcal G_{N,L}(\tau;\rho)}{C(\tau)^2}
-\frac{\mathcal G_{N,L}(\tau_\star;\rho)}{C(\tau_\star)^2}
\right]
}
\tag{13}
\]

has an absolutely convergent far-center integral and defines the corresponding center germ. The weight by $C^2$ is essential. Equivalently, one may subtract (12) before taking the cutoff limit; changing $\ell$ changes that finite part only by a multiple of $C^2$, which drops out of (13).

Analytic continuation of the finite-center portion may still require a deformed collective-coordinate cycle. The far-center counterterms themselves have no monodromy. Consequently two continuations to the same endpoint have the same counterterms and their difference is independent of the linear and logarithmic infrared subtraction. In particular, because $C$ is even,

\[
C(-\tau_b)^2=C(\tau_b)^2,
\]

and the counterterms also cancel between the inherited upper-arc value at $\tau_b$ and the physical comparison value at $-\tau_b$. The same statement holds for the problem's $H$ after multiplication by its fixed endpoint factor $\beta^6z_b^6$, since $(-z_b)^6=z_b^6$. This cancellation can be taken before any size integration or restoration of a center-independent measure; it does not supply ultraviolet control of that remaining size integral.

The conclusion concerns the infrared ambiguity of this branch difference at the displayed semiclassical order. It leaves the finite part of the center integral, its global cycle, the caloron size integral, thermal screening beyond the bare calculation, and the increasing-'t-Hooft-coupling remainder open.
