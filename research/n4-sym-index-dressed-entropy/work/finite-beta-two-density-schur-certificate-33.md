# Complete nonlinear certificate for a two-density configuration

Date: 2026-10-23. At rank \(N=40\), the physical force with its original regulator \(\delta_{40}=\beta/40^2\) has a unique exact trace-zero critical point within maximum distance \(10^{-10}\) of the decimal center in [the Newton construction](finite-beta-density-interface-newton-33.json). Every modular mode is retained through explicit evaluation and a rigorous remainder enclosure. The complete Jacobian is invertible throughout this ball, with inverse maximum-row-sum norm below \(0.155\), and every vector-divisor distance stays above \(0.0164610838\).

The starting array joins half-density period-four cells to three-fifths-density period-five cells. A full optical/acoustic Schur factorization certifies both that joined array and the final center, including every interaction between the different cells. The computation therefore resolves actual different-density optical matching and nonlinear correction at this finite rank. It does not provide a uniform two-bulk inverse as rank grows, a triangular limit, or physical-cycle incidence. The new deduction awaits separate independent review.

The executable [certificate](finite-beta-two-density-schur-certificate-33.py) produces [the joined-array enclosure](finite-beta-two-density-schur-certificate-33.json) and [the critical-point enclosure](finite-beta-two-density-critical-certificate-33.json). The displayed center is interpreted as exact decimal rational coordinates and then centered by subtracting its exact mean.

## Joined geometry

Use the sorted period-four cell from [the interface note](finite-beta-interface-dipole-parametrix-32.md),

$$
\begin{gathered}
a=\frac2\pi\arctan3,\qquad h=\frac{\log5}{\pi},\\
q^{(4)}=(a-ih,\ 2-a+ih,\ 2+a+ih,\ 4-a-ih),\\
\epsilon^{(4)}=(1,0,0,1).
\end{gathered}
\tag{1}
$$

For the five-site cell, let \(a_5=\sqrt{52}/7\) and use

$$
A(z)=z^2+a_5z+1,
\qquad
B(z)=z^3-\frac72a_5z^2+7z-\frac{1029}{26}a_5.
\tag{2}
$$

Take \(q=5\log w/(2\pi i)\) at each root, with real part in \([0,5)\), remove the common imaginary mean, and add the common microscopic translation \(0.13i\). Order these representatives by increasing real part. The roots of \(A\) have color zero, and those of \(B\) color one; the ordered color word is \((1,1,0,0,1)\).

The first twenty microscopic positions are five consecutive four-cells; the last twenty are four consecutive five-cells. Divide their coordinates by forty, subtract their color lifts, and remove the common mean. This is the exact starting configuration \(r^{\rm join}\), with determinant one. The nonlinear center \(r^0\) is specified independently by the saved decimal coordinates, in the same particle ordering. Their cell partition is retained for the Schur factorization even after the particles move.

## Complete source enclosure

The force is the full [affine pair force](finite-beta-affine-pair-normal-form.md):

$$
f_i(r)=\frac1N\sum_{j\ne i}F_{\delta_N}(r_i-r_j),
$$
$$
F_\delta(s)=2\pi\cot\pi s+2\pi is+S_\delta(s),
\qquad
S_\delta(s)=h_\delta(s)+s h_\delta'(s)+v_\delta'(s).
\tag{3}
$$

The program evaluates the actual \(C_m,V_m\) from that identity at \(\delta_{40}\), through mode \(M=20\), with 256-bit Arb arithmetic. The exact uniform bounds

$$
|C_m|\le1.02\frac{\varepsilon^m}{m},
\qquad
|V_m|\le3.3\frac{\varepsilon^m}{m},
\qquad\varepsilon<1/400
\tag{4}
$$

enclose every remaining mode. If \(|s|\le R\), \(|\operatorname{Im}s|\le Y\), and \(\rho=e^{2\pi Y}/400<1\), put

$$
T_0=\frac{\rho^{M+1}}{1-\rho},
\qquad
T_1=\frac{\rho^{M+1}[(M+1)-M\rho]}{(1-\rho)^2}.
\tag{5}
$$

Then the omitted source and source derivative obey

$$
\eta_S\le\frac{2(1.02)}{M+1}T_0
+4\pi[1.02R+3.3]T_0,
$$
$$
\eta_{S'}\le8\pi(1.02)T_0
+8\pi^2[1.02R+3.3]T_1.
\tag{6}
$$

Complex rectangles containing these disks are included in each matrix entry before inversion. At the final center, the resulting pairwise tail caps are

$$
\eta_S<2.583\times10^{-41},
\qquad
\eta_{S'}<3.415\times10^{-39}.
\tag{7}
$$

Thus the certificate is for the complete physical force, not for a twenty-mode model. The maximal pair imaginary part is below \(0.213311\), safely inside the common source strip. The exact regulator used in both computations is

$$
\delta_{40}=\frac{\pi}{1600\sqrt{15}}
=0.0005069723344967\ldots.
\tag{8}
$$

## Actual optical matching

Extend the physical Jacobian from trace zero by assigning the constant vector its Gaussian eigenvalue \(2\pi i\). Its off-diagonal entries are

$$
\widehat J_{ij}
=\frac1N\left[2\pi^2\csc^2\pi(r_i-r_j)
-S_{\delta_N}'(r_i-r_j)\right],\qquad i\ne j,
\tag{9}
$$

and its diagonal is the negative off-diagonal row sum plus \(2\pi i\). The complete source and every cross-interface edge occur in this matrix.

In each cell, take its normalized constant vector and an orthonormal real Helmert basis for its zero-sum vectors. Combining the nine cell constants first gives a real orthogonal matrix \(U\), and

$$
U^T\widehat J U=
\begin{pmatrix}
A&B\\
B^T&D
\end{pmatrix}.
\tag{10}
$$

Here \(A\) has dimension nine and \(D\) has dimension thirty-one. The latter is the full optical block of the joined configuration, not a direct sum of isolated cell Hessians. Arb inversion certifies \(D^{-1}\), then the actual acoustic Schur complement

$$
\mathcal S=A-BD^{-1}B^T.
\tag{11}
$$

The standard block inverse is reconstructed and transformed back by \(U\). Finally subtract \(\mathbf1\mathbf1^T/(2\pi iN)\) to obtain the inverse on the physical trace-zero section, extended by zero on constants. The same subtraction in the acoustic basis uses the vector whose cell component is the square root of that cell's size.

The resulting rigorous upper bounds are:

| Quantity | Joined array | Final decimal center |
| --- | --- | --- |
| Full optical-block inverse row norm | 0.019404 | 0.182164 |
| Acoustic Schur trace-inverse row norm | 0.035487 | 0.043895 |
| Physical trace-inverse row norm | 0.044420 | 0.154063 |
| Full force maximum norm | 2.899383 | \(2.430524\times10^{-14}\) |
| Linear Newton displacement maximum norm | 0.048326 | \(1.146330\times10^{-16}\) |
| Vector-divisor clearance lower bound | 0.0199720 | 0.0164610840 |

The optical-block norms refer to the displayed orthonormal cell coordinates; the physical inverse and force norms refer to particle coordinates. No equality of these coordinate norms is presumed.

These are finite-dimensional interval certificates at the actual two-density configurations. In particular, the right-half-plane optical eigenvalues of the isolated five-site cell do not prevent the required inverse. No coercive real-part hypothesis is used.

## Exact nonlinear zero

Set \(R_*=10^{-10}\), and consider the closed maximum-norm ball of radius \(R_*\) about \(r^0\), restricted to trace zero. The center's certified divisor guard is

$$
d_0=0.01646108403412.
\tag{12}
$$

Every pair difference in the ball stays at distance at least \(d=d_0-2R_*\) from the integer vector divisors. To make this a complete integer guard, the program checks the three integers surrounding each pair's real midpoint and verifies that all omitted integers have real separation greater than one.

For any complex \(s\), reduction of its real part to \([-1/2,1/2]\) gives

$$
|\sin\pi s|\ge2\operatorname{dist}(s,\mathbb Z),
\qquad
|\cos\pi s|\le e^{\pi|\operatorname{Im}s|}.
\tag{13}
$$

The cotangent second derivative is consequently bounded by

$$
\left|\frac{d^2}{ds^2}(2\pi\cot\pi s)\right|
\le\frac{\pi^3e^{\pi Y}}{2d^3}.
\tag{14}
$$

The complete smooth source has the normally convergent bound

$$
\sup|S_{\delta_N}''|
\le24\pi^2(1.02)\frac\rho{(1-\rho)^2}
+16\pi^3[1.02R+3.3]\frac{\rho(1+\rho)}{(1-\rho)^3},
\tag{15}
$$

using the ball's pair size and height. The normalized Laplacian row sum and the variation of a pair difference each cost a factor two. Thus a valid maximum-norm Jacobian Lipschitz constant is

$$
L=\frac{2\pi^3e^{\pi Y}}{d^3}+4\sup|S_{\delta_N}''|
<2.717329\times10^7.
\tag{16}
$$

Let \(C=0.1540622422442\) be the certified upper bound for \(\|J(r^0)^{-1}\|_\infty\). The interval calculation proves

$$
C\|f(r^0)\|_\infty
<3.744520\times10^{-15}<\frac{R_*}{2},
$$
$$
CLR_*<0.000418638<\frac12.
\tag{17}
$$

The fixed-point map

$$
\mathcal T(r)=r-J(r^0)^{-1}f(r)
\tag{18}
$$

therefore maps the trace-zero ball into itself and is a strict contraction there. For example, its displacement from the center is at most
\(C\|f(r^0)\|_\infty+(CL/2)R_*^2<R_*\), and its Lipschitz factor is at most \(CLR_*\). The force is holomorphic throughout the ball by its vector guard and source strip. Banach's theorem yields a unique exact critical point in this ball, and the same resolvent estimate gives

$$
\|J(r)^{-1}\|_\infty
\le\frac{C}{1-CLR_*}<0.155
\tag{19}
$$

throughout it. Thus the exact critical point is nondegenerate on the trace-zero section.

## Scope of the nonlinear correction

The Newton calculation reaches this center from the joined array, but the final correction is not certified to preserve the initial microscopic geometry. At rank forty its largest physical displacement is about \(0.130671\), and its maximum imaginary height grows from about \(0.016379\) to about \(0.144096\). A tiny final contraction ball does not make the earlier displacement tiny.

The proof establishes a bounded, nonremote, complete-force critical point at one rank and certifies optical matching at two actual different-density configurations. It gives no height or displacement estimate along a sequence of ranks. The fixed two-fraction profile also does not approach the triangular target. Extending the construction to a growing number of rational densities, proving an inverse uniform in rank, controlling the microscopic nonlinear displacement, and establishing physical-cycle incidence remain separate tasks.

Reproduce the two certificates with

~~~sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-two-density-schur-certificate-33.py
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-two-density-schur-certificate-33.py --coordinates research/n4-sym-index-dressed-entropy/work/finite-beta-density-interface-newton-33.json --root-radius 1e-10 --output research/n4-sym-index-dressed-entropy/work/finite-beta-two-density-critical-certificate-33.json
~~~
