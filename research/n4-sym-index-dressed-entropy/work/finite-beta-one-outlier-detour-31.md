# A uniform signed one-outlier detour

Date: 2026-10-23. Batch 31. A one-coordinate deformation removes the shrinking scalar-pole distance from the complete exterior integral, uniformly over every configuration in the core arc. A monic-polynomial insertion bound then controls the adjacent core ranks without a quadratic loss. For a sufficiently large fixed real source, the entire sector containing exactly one outlier is exponentially small relative to the signed core integral.

The exterior deformation retains an arbitrary uniformly bounded analytic source tail. The relative signed conclusion additionally assumes that this tail is real on the core arc. No joint deformation of several outliers, general complex-tail noncancellation, or complete fixed-source theorem is inferred.

## Scalar source and core

Use the original scalar parameter
\[
q=q_N=e^{-\delta_N+i\alpha},\qquad
\alpha=\frac{2\pi}{5},\qquad
\delta_N=\frac{\beta}{N^2},\qquad
\beta=\frac{\pi}{\sqrt{15}},
\]
and
\[
S_q(z)=\frac{(1-z)(1-z^{-1})}{(1-qz)(1-q/z)}.
\tag{1}
\]
The source is
\[
F_N(z)=\exp\!\left[Ng(z+z^{-1})+h_N(z)\right].
\tag{2}
\]
Assume \(h_N\) is holomorphic on a fixed annulus
\(e^{-b}<|z|<e^b\), with \(|h_N|\le B\) there. Every Fourier mode of this tail is retained.

Fix \(0<a<\alpha/8=\pi/20\), and write
\[
I=\{e^{i\theta}:|\theta|\le a\},\qquad
J=\mathbb T\setminus I.
\]
For arbitrary \(M\) core points \(z_j=e^{i\theta_j}\in I\), including confluent configurations, define the signed exterior insertion
\[
\mathcal E_{M,N}(\boldsymbol z)
=\int_J F_N(w)\prod_{j=1}^M S_q(w/z_j)
\frac{dw}{2\pi iw}.
\tag{3}
\]
The contour \(J\) has the orientation inherited from the unit circle.

## Pole-free exterior deformation

Fix \(0<\eta<\pi/2\) and assume
\[
|\arg g|\le\frac{\pi}{2}-\eta.
\]
Choose a small fixed \(0<\kappa<b\), and a smooth periodic radial function \(H\) satisfying
\[
H(\theta)=\kappa\quad\text{on }|\theta-\alpha|\le2a,\qquad
H(\theta)=-\kappa\quad\text{on }|\theta+\alpha|\le2a,
\tag{4}
\]
with support in the corresponding bands of radius \(3a\), and \(|H|\le\kappa\). In particular \(H=0\) near \(I\). Deform the exterior arc by
\[
w_s(\theta)=e^{sH(\theta)+i\theta},\qquad 0\le s\le1.
\tag{5}
\]
The only poles involving a core point are
\[
w=qz_j,\qquad w=z_j/q.
\]
The first lies in the positive-angle plateau at radius \(e^{-\delta_N}<1\), whereas that plateau moves outward. The second lies in the negative-angle plateau at radius \(e^{\delta_N}>1\), whereas that plateau moves inward. Thus no pole crosses (5). The endpoints are fixed, and the tail stays in its original annulus. Consequently (3) equals the integral over the deformed exterior arc.

Put
\[
d=\min\{1-e^{-\kappa},\sin a\},\qquad
C_S=\frac{(1+e^\kappa)^2}{d^2}.
\tag{6}
\]
On the deformed arc, both scalar denominator factors have modulus at least \(d\), uniformly in \(N\), \(j\), and the core spacings. Near the possible pole angle, the appropriate plateau gives radial separation \(1-e^{-\kappa}\). Away from that plateau, the angular distance is at least \(a\). Hence
\[
|S_q(w/z_j)|\le C_S.
\tag{7}
\]

The detour can preserve a fixed source deficit. It is enough to choose \(\kappa\) so that
\[
2(e^\kappa-1)
\le \sin\eta\,\bigl[1-\cos(\alpha-3a)\bigr].
\tag{8}
\]
Outside the support of \(H\), the deficit is at least
\(2\sin\eta(1-\cos a)|g|\). On its support, use
\[
|w+w^{-1}-2\cos\theta|\le2(e^\kappa-1)
\]
and \(|\theta|\ge\alpha-3a\). Thus, with a fixed \(c=c(a,\eta)>0\),
\[
\operatorname{Re}\{g(w+w^{-1})\}
\le2\operatorname{Re}g-c|g|.
\tag{9}
\]
The deformed logarithmic length is a fixed constant \(C_H\). Equations (3)--(9) give the complete conditional bound
\[
\boxed{
|\mathcal E_{M,N}(\boldsymbol z)|
\le C_H e^B C_S^M
\exp\!\left[2N\operatorname{Re}g-cN|g|\right].
}
\tag{10}
\]
In particular no factor \(\delta_N^{-M}\) occurs. This is a bound after the signed exterior integration, not a pointwise bound on its original unit-circle integrand.

## An adjacent-rank insertion bound

Now let \(g>0\) be real. Keep the original \(N\) in the source while varying the number \(M\) of core particles. Define
\[
Z_{M,N}^{\mathrm{abs}}
=\frac1{M!}\int_{[-a,a]^M}
\prod_{i<j}|S_q(e^{i(\theta_i-\theta_j)})|
\prod_i e^{2Ng\cos\theta_i+\operatorname{Re}h_N(e^{i\theta_i})}
\frac{d^M\theta}{(2\pi)^M}.
\tag{11}
\]
Set \(Z_{0,N}^{\mathrm{abs}}=1\). Uniformly for \(x,\theta\in[-a,a]\),
\[
|S_q(e^{i(x-\theta)})|
\ge\frac{(x-\theta)^2}{\pi^2}.
\tag{12}
\]
Indeed the scalar denominator has modulus at most four, while
\(4\sin^2((x-\theta)/2)\ge4(x-\theta)^2/\pi^2\).

Assume \(g\ge a^{-2}\). For any \(M-1\) core points, integrate the new point over \([-g^{-1/2},g^{-1/2}]\). Its source weight is at least \(e^{2Ng-N-B}\). The remaining product in (12) is the square of a monic polynomial of degree \(M-1\). The extremal \(L^2\) norm of a monic polynomial on this interval is attained by the monic Legendre polynomial, and is at least
\[
\int_{-g^{-1/2}}^{g^{-1/2}}
\left|\prod_{j=1}^{M-1}(x-\theta_j)\right|^2dx
\ge
\frac{2g^{-M+1/2}}{(2M-1)4^{M-1}}.
\tag{13}
\]
For example, the exact Legendre norm has denominator
\((2M-1)[2^{-(M-1)}\binom{2M-2}{M-1}]^2\), which is at most
\((2M-1)4^{M-1}\).

Insert this lower bound before averaging over the other particles. The factorial normalization contributes \(1/M\), yielding
\[
\boxed{
\frac{Z_{M-1,N}^{\mathrm{abs}}}{Z_{M,N}^{\mathrm{abs}}}
\le
\pi M(2M-1)(4\pi^2)^{M-1}
g^{M-1/2}e^{-2Ng+N+B},
\qquad 1\le M\le N.
}
\tag{14}
\]
This retains the complete scalar interaction. A comparison between two separate Gaussian partition estimates would lose a term proportional to \(N^2/g\); the insertion argument has only a cost proportional to \(M\log g+N\).

## Signed core comparison

Assume additionally that \(h_N(e^{i\theta})\) is real for \(|\theta|\le a\). Let \(J_{M,N}\) be (11) with \(S_q\) in place of \(|S_q|\).

For real \(x\), put
\[
A_x=\cos x-\cos\alpha\cosh\delta_N,\qquad
B_\delta=\sin\alpha\sinh\delta_N.
\]
There is an exact identity
\[
S_q(e^{ix})
=(1-q)^{-2}(2-2\cos x)
\frac{A_0+iB_\delta}{A_x+iB_\delta}.
\tag{15}
\]
For \(N\ge2\), \(\delta_N\le\beta/4<1/4\). On \(|x|\le2a<\pi/5\),
\[
A_0>\frac{13}{20},\qquad A_x>\frac9{20},\qquad
B_\delta\le\frac{21}{20}\delta_N.
\]
The residual phase in (15) is nonpositive, with absolute value at most
\[
\frac{B_\delta(1-\cos x)}{A_0A_x}
\le\frac{28}{39}\delta_N.
\tag{16}
\]
After removing the fixed phase of \((1-q)^{-M(M-1)}\), the entire core integrand therefore lies in a phase interval of width at most
\[
\frac{14}{39}\delta_NM(M-1)
\le\frac{14\beta}{39}<\frac{\pi}{4}.
\]
Its source factor is positive under the present reality assumption. Hence
\[
\boxed{
|J_{M,N}|\ge c_\beta Z_{M,N}^{\mathrm{abs}},
\qquad c_\beta=\cos(14\beta/39)>0.
}
\tag{17}
\]
This estimate proves core noncancellation uniformly in the rank; it does not discard the regulator.

## The complete one-outlier sector

Let \(\mathcal O_{1,N}\) be the contribution with exactly one variable on \(J\) and all others on \(I\), in the symmetric \(N\)-particle scalar integral with its \(1/N!\) normalization. Summing the \(N\) choices of the outlier leaves the core normalization \(1/(N-1)!\). Equation (10) gives
\[
|\mathcal O_{1,N}|
\le C_H e^B C_S^{N-1}
e^{2Ng-cNg}Z_{N-1,N}^{\mathrm{abs}}.
\tag{18}
\]
Combining (14), with \(M=N\), and (17) proves
\[
\boxed{
\frac{|\mathcal O_{1,N}|}{|J_{N,N}|}
\le
\frac{\pi C_H}{c_\beta}N(2N-1)
(4\pi^2C_S)^{N-1}
g^{N-1/2}e^{-cNg+N+2B}.
}
\tag{19}
\]
In particular,
\[
\log\frac{|\mathcal O_{1,N}|}{|J_{N,N}|}
\le-cNg+N\log g+CN+O(\log N).
\tag{20}
\]
For sufficiently large fixed real \(g\), this is at most \(-c'Ng\) for all sufficiently large \(N\), with a fixed \(c'>0\). Both ranks use the same source \(Ng\), the same complete tail, and the original \(\delta_N\). The scalar normalization and \(SU(N)\) prefactor multiply both sectors and cancel in this relative comparison.

## Scope

The shrinking scalar poles do not obstruct a uniform signed estimate for one outlier: their complete exterior integral admits the regular detour (5). The adjacent-rank comparison also retains the core repulsion and costs only \(O(N\log g+N)\).

A common independent detour for several outliers is not justified by this argument. The radial function in (4) is not five-periodic, and crossed outlier–outlier divisors can create \(q\)-strings. Their complete residues or another global determinant bound are required for a many-outlier conclusion. For a general complex analytic tail, (10), (14), and (18) remain valid, but the signed comparison (17) requires a separate local noncancellation theorem. No complete fixed-complex-source asymptotic is claimed here.
