# Bloch control of a repeated grouped cell

Date: 2026-10-23. The grouped period-four cell has no additional zero mode when arbitrarily many copies interact. Its exact Bloch determinant is positive at every nonzero real frequency. A uniform symbol estimate then controls the inverse in the particle maximum norm, rather than only the inverse of one four-site cell. At the specified repeated lifted pattern, the complete physical force Jacobian, including the Gaussian term, every modular source mode, and the original regulator, has inverse norm below \(0.36\) whenever \(N\ge32\) is divisible by four.

The repeated pattern is not the triangular density and its full force does not tend to zero. This result supplies a stability estimate for a prospective matched microscopic construction; it is not a stationary-point theorem, a nonlinear matching estimate, or an entropy bound. The new deduction awaits independent review.

The finite cell and its coupling path are [the period-four construction](finite-beta-period-four-critical-cell-28.md). The exact physical force and source coefficient bounds are [the balanced-grid linear step](finite-beta-balanced-fold-linear-step.md). The [symbolic and interval program](finite_beta_grouped_cell_bloch.py) and [certificate](finite_beta_grouped_cell_bloch.json) retain the calculation below.

## Repeated cell and its finite period

Set

\[
a=\frac2\pi\arctan3,\qquad h=\frac{\log5}{\pi},\qquad
(q_1,q_2,q_3,q_4)=(a+ih,-a+ih,2-a-ih,-2+a-ih).
\tag{1}
\]

The first two labels have color \(A\), the last two color \(B\). Their frozen source values are \(s_A=1/2\), \(s_B=-1/2\). The repeated microscopic lattice has sites \(4n+q_a\), \(n\in\mathbb Z\), and force derivative

\[
(\mathsf L u)_{a,n}
=-2\sum_{(b,m)\ne(a,n)}
\frac{u_{a,n}-u_{b,m}}{(q_a-q_b+4(n-m))^2}.
\tag{2}
\]

The sum converges absolutely for a bounded displacement. At the force level the corresponding paired principal sum, plus \(2\pi i s_a\), vanishes by the finite-cell theorem.

For a finite ring of \(K\) cells, put \(N=4K\), identify the microscopic coordinate modulo \(N\), and use the exact cotangent force

\[
\mathfrak f_{a,n}
=\frac{2\pi}{N}\sum_{(b,m)\ne(a,n)}
\cot\frac{\pi(q_a-q_b+4(n-m))}{N}+2\pi i s_a.
\tag{3}
\]

The finite cotangent multiplication identity reduces (3) to the four-site equation, so this frozen finite-ring force vanishes exactly for every \(K\). Differentiating the partial fraction expansion of the cotangent identifies its derivative with (2) on \(K\)-periodic displacements. Thus its Bloch frequencies are exactly \(\theta=j/K\), \(0\le j<K\); no infinite-size approximation is required for the derivative.

## Exact Bloch symbol

Use displacements \(u_{a,n}=e^{2\pi i\theta n}v_a\). At zero frequency let \(J(0)=\pi^2D\) be the derivative of the four-site force. Equivalently, with

\[
(w_1,w_2,w_3,w_4)=(1+3i,1-3i,-5+15i,-5-15i),
\]

define

\[
D_{ab}=-\frac{w_aw_b}{2(w_a-w_b)^2}\quad(a\ne b),
\qquad D_{aa}=-\sum_{b\ne a}D_{ab}.
\tag{4}
\]

Set \(C_{aa}=0\), \(C_{ab}=w_b/[2(w_a-w_b)]\) for \(a\ne b\), and

\[
\begin{gathered}
s=\theta(1-\theta),\qquad M(\theta)=D+\theta C-\frac s4I,\\
E(\theta)=\operatorname{diag}\bigl(e^{2\pi i\theta q_a/4}\bigr).
\end{gathered}
\tag{5}
\]

Then the full interacting Bloch symbol is

\[
\boxed{J(\theta)=\pi^2E(\theta)M(\theta)E(\theta)^{-1},
\qquad0<\theta<1.}
\tag{6}
\]

The gauge \(E\) is not unitary: the two colors have modulus factors \(5^{-\theta/2}\) and \(5^{\theta/2}\). It must be kept in a norm estimate.

Here is a direct summation proof. For \(0<\theta<1\), the paired partial fraction identity is

\[
\sum_{n\in\mathbb Z}\frac{e^{2\pi i\theta n}}{z-n}
=\frac{\pi e^{i\pi(2\theta-1)z}}{\sin\pi z}.
\tag{7}
\]

It follows by summing the geometric series of residues in either half-plane; the two expressions continue to the same meromorphic function. Its derivative is absolutely convergent. Apply that derivative at \(z=(q_a-q_b)/4\). If \(r=w_a/w_b\), the off-diagonal derivative is

\[
2\sum_{n\in\mathbb Z}\frac{e^{2\pi i\theta n}}{(q_a-q_b-4n)^2}
=-\frac{\pi^2}{2}e^{2\pi i\theta(q_a-q_b)/4}
\frac{(1-\theta)r+\theta}{(r-1)^2}.
\tag{8}
\]

This is the off-diagonal part of (6). The same-color image terms change the zero-frequency diagonal by

\[
-\frac18\sum_{n\ne0}\frac{1-e^{2\pi i\theta n}}{n^2}
=-\frac{\pi^2}4\theta(1-\theta),
\tag{9}
\]

which supplies its remaining diagonal. The separate finite-ring phase check in the program compares (6) with the exact twelve-site cotangent derivative; it is a normalization diagnostic, not the proof of a rank limit.

## No additional zero mode

The exact determinant simplifies to

\[
\boxed{
\det M(\theta)
=sR(s),\qquad
R(s)=\frac{81s^3+324s^2+540s+400}{20736}>0.
}
\tag{10}
\]

Thus every nonzero real Bloch frequency is invertible. Only the common translation survives at frequency zero.

A stronger spectral statement is also explicit. Write

\[
\begin{aligned}
\det(xI-M)
={}&x^4+A_3x^3+A_2x^2+A_1x+A_0,\\
A_3={}&s+\tfrac12,\\
A_2={}&\tfrac38s^2+\tfrac12s+\tfrac{35}{432},\\
A_1={}&\tfrac1{16}s^3+\tfrac5{32}s^2+\tfrac{35}{432}s+\tfrac{25}{1296},\\
A_0={}&sR(s).
\end{aligned}
\tag{11}
\]

All coefficients are positive when \(s>0\), and

\[
A_3A_2-A_1=\frac{810s^3+1377s^2+648s+55}{2592}>0,
\tag{12}
\]

\[
A_3A_2A_1-A_1^2-A_3^2A_0
=\frac{104976s^6+419904s^5+546264s^4+270216s^3+53865s^2+11550s+2750}{6718464}>0.
\tag{13}
\]

For a nonzero imaginary root \(x=iy\), the imaginary part of (11) would require \(y^2=A_1/A_3\); its real part would then contradict (13). A zero root is excluded by (10). Near \(s=0\), the three optical roots are the previously computed roots with negative real parts, while the new acoustic root is \(-s+O(s^2)\). Continuity therefore puts every eigenvalue in the open left half-plane for \(0<s\le1/4\). This statement is spectral; the real symmetric part of the physical cell still has a positive direction and is not asserted to be a descending slice.

## A norm bound retaining the complex gauge

The program proves, for every \(0\le\theta\le1\), the componentwise estimate

\[
\boxed{
s\,|J(\theta)^{-1}_{ab}|\le\mathsf B_{ab},\qquad
\mathsf B=\frac1{1000}
\begin{pmatrix}
72&29&60&29\\
29&72&29&60\\
60&29&72&29\\
29&60&29&72
\end{pmatrix}.
}
\tag{14}
\]

At an endpoint, the left side denotes its finite continued value. In particular every row sum of \(\mathsf B\) is \(c=0.19\).

The certification has no unresolved frequency tail. Algebra first cancels the factor \(s\) using (10). Each remaining entry is a degree-at-most-six complex polynomial divided by \(\pi^2R(s)\), multiplied in modulus by \(5^{\theta(\epsilon_a-\epsilon_b)/2}\), where \(\epsilon=(-1,-1,1,1)\). Arb arithmetic on 4096 closed intervals covering \([0,1]\) bounds these explicit expressions by (14). The positive denominator is enclosed on each interval. This includes both acoustic endpoints; the program never inverts a singular endpoint matrix.

Let \(P=\mathbf1\mathbf1^T/4\). The zero-frequency inverse on the orthogonal trace-zero section, extended by zero on constants, is

\[
J(0)^+=\pi^{-2}\bigl[(D+P)^{-1}-P\bigr],
\]

and its exact maximum-row-sum norm is

\[
c_0=\frac3{20\pi^2}\bigl(\sqrt{305}+\sqrt{257}+10\bigr)
=0.6610518563487\ldots<0.662.
\tag{15}
\]

The endpoint optical estimate is kept separately from the acoustic pole in (14).

## Physical scaling and the Gaussian term

The physical coordinate is the microscopic coordinate divided by \(N\). Therefore its bare cotangent Jacobian is \(N\) times the finite-ring matrix with symbols (6). The actual Gaussian derivative adds \(2\pi iI\) on the trace-zero section. At a nonzero frequency the resulting inverse is

\[
\frac1N\left[J(\theta)+\frac{2\pi i}{N}I\right]^{-1}.
\tag{16}
\]

For \(K\ge8\), \(\theta=j/K\), and \(j\ne0\),

\[
\frac{2\pi}{Ns}
=\frac{\pi K}{2j(K-j)}\le\frac{4\pi}{7}.
\tag{17}
\]

The entrywise geometric series with the positive matrix \(\mathsf B\) consequently bounds the shifted inverse in (16) by a matrix whose row sum, after multiplication by \(s\), is at most

\[
c_*:=\frac{c}{1-4\pi c/7}.
\tag{18}
\]

This is valid because \(4\pi c/7<1\). At zero frequency the optical inverse has norm at most \(c_0/(1-2\pi c_0/N)\) before the overall factor \(N^{-1}\).

To pass from Bloch bounds to the particle maximum norm, use Parseval and Cauchy–Schwarz on each matrix entry of the inverse discrete Fourier transform. The exact frequency sum is

\[
\sum_{j=1}^{K-1}\frac1{[j(K-j)/K^2]^2}
=2K^2H_{K-1}^{(2)}+4KH_{K-1}.
\tag{19}
\]

Here \(H_r^{(2)}=\sum_{j\le r}j^{-2}\). Since \(H_{K-1}^{(2)}\le\pi^2/6\) and \(H_{K-1}/K\le H_7/8=363/1120\) for \(K\ge8\), (14)–(19) give the all-rank bound

\[
\boxed{
\|\mathsf J_{N,\mathrm{bare}}^{-1}\|_{\infty\to\infty}
\le
\frac{c}{4(1-4\pi c/7)}
\sqrt{\frac{\pi^2}3+\frac{363}{280}}
+\frac{0.662}{32-2\pi(0.662)}
<0.178161.
}
\tag{20}
\]

The two terms in (20) are added. The first estimates every nonzero Bloch block, and the second estimates the zero-frequency optical block. The common translation is omitted because the original trace is fixed. This proof does not multiply a single-cell inverse bound by the number of cells.

## Complete physical source at the lifted pattern

Use the exact benchmark parameters and regulator from the preceding physical notes. For \(0\le n<K\), define

\[
x_{a,n}=\frac{4n+q_a+2}{N},\qquad
r_{a,n}=x_{a,n}-\mathbf1_{a\in B}.
\tag{21}
\]

These positions have \(\sum r_{a,n}=0\), so the physical eigenvalues \(z_{a,n}=p^{r_{a,n}}\) have determinant one. Integer lifts leave the cotangent Jacobian unchanged. Their pair differences satisfy

\[
|\operatorname{Re}(r_i-r_j)|<2,\qquad
|\operatorname{Im}(r_i-r_j)|\le\frac{2h}{N},
\qquad |r_i-r_j|\le\frac{33}{16}\quad(N\ge32).
\tag{22}
\]

The full force is exactly

\[
F_\delta(r)=2\pi\cot\pi r+2\pi ir+S_\delta(r),
\qquad S_\delta=h_\delta+r h_\delta'+v_\delta'.
\tag{23}
\]

For the complete physical Fourier coefficients, the prior explicit bounds are

\[
|C_m|\le1.02\frac{\varepsilon^m}{m},\qquad
|V_m|\le3.3\frac{\varepsilon^m}{m},\qquad
\varepsilon=e^{-\pi\sqrt{15}/2}<\frac1{400},
\tag{24}
\]

uniformly for the original \(\delta_N=\beta/N^2\). On (22), set \(\rho=5^{1/8}/400\). Differentiating the whole normally convergent source gives

\[
\sup|S_{\delta_N}'|
\le8\pi(1.02)\frac\rho{1-\rho}
+8\pi^2\left(\frac{33}{16}(1.02)+3.3\right)
\frac\rho{(1-\rho)^2}.
\tag{25}
\]

The source Jacobian is the normalized symmetric Laplacian with edge weight \(S_{\delta_N}'(r_i-r_j)\). It preserves the trace-zero section and has maximum-row-sum norm at most twice (25). The interval calculation proves

\[
\|\mathsf E_N\|_\infty<2.781958.
\tag{26}
\]

Combining (20) and (26) by the Neumann inverse gives the full physical result

\[
\boxed{
\left\|\left(D\left[\frac1N\sum_{j\ne i}F_{\delta_N}(r_i-r_j)\right]
\Big|_{\sum r_i=0}\right)^{-1}\right\|_{\infty\to\infty}
<0.353237<0.36,
\qquad N\ge32,\quad4\mid N.
}
\tag{27}
\]

Every modular mode is included in this bound. The complex displacement of the cell has been allowed in the source tube; (24) is not applied only on a real grid.

## What remains to be matched

The frozen repeated-cell equation and the true physical equation have different backgrounds. At (21), the exact cancellation of the frozen cell leaves the bare physical force

\[
\frac1N\sum_{j\ne i}
\bigl[2\pi\cot\pi(r_i-r_j)+2\pi i(r_i-r_j)\bigr]
=2\pi i(x_i-1/2).
\tag{28}
\]

The complete physical force also retains the \(S_{\delta_N}\) average. The right side of (28) is order one; it is not the discrepancy derivative that was small after inversion at the balanced triangular grid. Thus (27) is not a Newton contraction or an all-rank critical-point construction.

The new input is that a genuinely interacting array of bounded grouped cells has controlled acoustic and optical modes, with the Gaussian and full modular perturbations retained at the specified pattern. A matched triangular construction still needs cells of the correct local density, estimates across changes of the microscopic word, and a force remainder small in a norm compatible with this inverse. Those obligations are separate from the physical-cycle cancellation needed by the original coefficient-window problem.
