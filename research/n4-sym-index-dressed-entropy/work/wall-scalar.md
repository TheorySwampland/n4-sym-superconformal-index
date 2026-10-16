# Scalar action across the chiral wall

Date: 2026-10-17. Combining the external modular scalar, the light determinant scalar, and the trace-duality contact term removes all rank-dependent mass terms outside the rank-one magnetic integral. The magnetic integral grows exponentially on part of the physical far-wall path because its first pole has crossed the real axis. Its residue action combines with the external scalar to retain a uniform negative action of order \(N/\beta^2\). The full external hyperbolic vector factor can also be retained through the polynomial insertion identity.

This proves suppression of the specified completed hyperbolic wall model, uniformly in rank at each fixed sufficiently small \(\beta\). It does not bound the exact finite-\(\tau\) modular defect or identify the completed model with the compact elliptic contribution. Those are separate problems in [wall-contour.md](wall-contour.md) and [wall-insertion.md](wall-insertion.md).

## Parameter and normalization

Use
\[
\tau=b(-1/\sqrt3+i),\qquad b=\frac{\beta}{2\pi},\qquad
n=N-1\ge4,\qquad t=\frac13+s,
\]
\[
c=-\frac tn,\qquad d=t-c=\frac{Nt}{n},\qquad
r=s-c=d-\frac13,\qquad
\mu=\frac{2i}{3}-\frac{ir}{\tau}.
\tag{1}
\]
In particular, with
\[
a=\frac{3r}{4b},\qquad h=\frac23+\frac a{\sqrt3},
\]
the physical mass path is
\[
\boxed{\mu=-a+ih.}
\tag{2}
\]
Fix an interval \(s\in[-\rho,1/6]\), where \(0<\rho<1/6\). For fixed \(b>0\), the resulting values of \(a\) lie in a compact interval independent of \(N\ge5\). Negative \(a\) occurs on the central side of the wall and must not be replaced by an absolute value in the magnetic pole action.

Write the trace-free core as \(u_j=c-i\tau x_j\), \(\sum_jx_j=0\), and put \(z_j=e^{2\pi x_j}\). The common all-clumped scalar is the one in [clump-contour.md, equation (37)](clump-contour.md). After dividing by that scalar, retain the central-branch polynomial, the exact light hyperbolic factors, the core hyperbolic Vandermonde, and the external hyperbolic vector factor. All other transformed products belong to the finite-\(\tau\) insertion and are outside the model estimated here.

The conditional central-branch polynomial is
\[
\exp\left[\frac{\pi iN^2t^2}{n\tau^2}
-\pi iN\sum_jx_j^2\right].
\tag{3}
\]
This follows from \(\sum_{i<j}(u_i-u_j)^2=N\sum_i u_i^2\) with the original trace constraint imposed before any integration. In particular, no independent core-center saddle is introduced.

The external vector factor splits exactly as
\[
\begin{aligned}
\prod_{j=1}^n4\sinh^2\!\left(\frac{\pi i(t-u_j)}\tau\right)
&=\exp\left(\frac{2\pi iNt}{\tau}\right)
\prod_{j=1}^n(1-\eta z_j)^2,\\
\eta&=e^{-2\pi i d/\tau}.
\end{aligned}
\tag{4}
\]
The linear factor \(e^{-2\pi\sum_jx_j}\) is one on the trace plane.

## Contact cancellation

Let \(w_0=-i\mu\). Extraction of the three light gamma functions contributes the scalar
\[
S_{\rm light}
=\pi i\left[\frac{3n}{2}(\mu-i)^2+\frac n4\right]
\tag{5}
\]
and changes the electric level to \(n-1/2\). The exact trace-duality contact exponent from [wall-duality.md, equation (22)](wall-duality.md) is
\[
S_{\rm contact}
=\pi i\left[-\frac32(n+1)\mu^2+3ni\mu
-\frac12(n^2-3n+1)\right].
\tag{6}
\]
Their sum is
\[
\boxed{
S_{\rm light}+S_{\rm contact}
=-\frac{3\pi i}{2}\mu^2
+\pi i\left(-\frac{n^2}{2}+\frac n4-\frac12\right).
}
\tag{7}
\]
Every \(n\mu^2\) and \(n\mu\) term cancels. The remaining rank-dependent term in (7), the factor \(\zeta^{n(n-1)}\), and the FI Gaussian phase all have modulus one.

Consequently the non-phase scalar multiplying the magnetic integral is
\[
\boxed{
\mathcal S_N(t)
=\frac{\pi iN^2t^2}{n\tau^2}
+\frac{2\pi iNt}{\tau}
-\frac{3\pi i}{2}\mu^2.
}
\tag{8}
\]
Set \(\kappa=n-3/2\). Without the external-vector polynomial, the remaining magnetic model is
\[
I_n(a)=\int_{\mathcal C(a)}
e^{F_n(y)}\Gamma_h(i-\mu-y;i,i)^3\,dy,
\qquad F_n(y)=\pi i\kappa y^2-3\pi i\mu y.
\tag{9}
\]
The contour starts at \(e^{i\pi/6}\mathbb R\) when \(a=0\) and is continued with the poles. For example,
\[
\mathcal C(a)=a(1-i/\sqrt3)+e^{i\pi/6}\mathbb R
\tag{10}
\]
is a pole-safe transported contour: the argument of its gamma factor becomes \(i/3-e^{i\pi/6}x\). Formula (10) specifies the continuation, rather than a useful sharp bound.

There is no hidden factorial loss in this reduction. The induced trace measure decomposes as
\[
d_{H_N}\lambda=\sqrt{\frac Nn}\,d\lambda_e\,d_{H_n}x,
\qquad d\lambda_e=\frac{i}{\tau}\,dt.
\]
Thus a marked-outlier density in the \(1/N!\)-normalized \(J_N\) is, up to a phase,
\[
\frac{i}{\tau\sqrt N}\,e^{\mathcal S_N(t)}I_n(a).
\tag{11}
\]
The exact external-vector insertion replaces \(I_n\) as below. The central pure-sector modulus is \(\sqrt N\); summing over the \(N\) choices of the outlier therefore leaves only \(|\tau|^{-1}\) times the scalar-magnetic bound when comparing with that central sector.

## Magnetic pole and saddle

The magnetic poles are
\[
y_m=i-\mu+im
=a+i\left(m+\frac13-\frac a{\sqrt3}\right),
\qquad m\ge0,
\tag{12}
\]
with order \(3(m+1)\). A fixed \(\pi/6\) tilted line is crossed at
\[
a=\frac{\sqrt3}{2}\left(m+\frac13\right),
\tag{13}
\]
whereas the real axis is crossed at \(a=\sqrt3(m+1/3)\). For \(a<0\), every pole stays above the tilted line and none is crossed.

With consistent indentation at (13), the continued integral equals the fixed-contour integral plus positively oriented \(2\pi i\) times the crossed residues. In particular, it is incorrect to use the fixed tilted integral alone on the whole physical path.

Define
\[
R_m(a)=\operatorname{Re}(\pi i y_m^2)
=2\pi a\left(\frac a{\sqrt3}-m-\frac13\right).
\tag{14}
\]
The exact pole action is
\[
\begin{aligned}
F_n(y_m)
&=\pi i\left(n+\frac32\right)\mu^2
+2\pi n(m+1)\mu-\pi i\kappa(m+1)^2,\\
\operatorname{Re}F_n(y_m)
&=nR_m(a)+\sqrt3\pi a^2+2\pi a.
\end{aligned}
\tag{15}
\]
It follows that the mass scalar in (8) cancels the entire rank-independent real correction at every pole:
\[
\boxed{
\operatorname{Re}\left[-\frac{3\pi i}{2}\mu^2+F_n(y_m)\right]
=nR_m(a).
}
\tag{16}
\]

For completeness, the shift relation and \(\Gamma_h(i)=1\) imply
\(\Gamma_h(z)=i/(2\pi z)+O(1)\) at zero. Hence the first pole has
\[
2\pi i\operatorname{Res}_{y=y_0}
\left[e^{F_n(y)}\Gamma_h(i-\mu-y)^3\right]
=\frac{n^2y_0^2}{2}e^{F_n(y_0)}[1+O_a(n^{-1})].
\tag{17}
\]
The leading coefficient is nonzero throughout the real \(a\)-path. The ordinary saddle near zero contributes
\[
\frac{e^{i\pi/4}}{\sqrt\kappa}\Gamma_h(i-\mu)^3[1+O_a(n^{-1})].
\tag{18}
\]
The gamma factor in (18) has neither a pole nor a zero on this path.

For every fixed real \(a\), these formulas give
\[
\lim_{n\to\infty}\frac1n\log|I_n(a)|
=\Phi(a),\qquad
\Phi(a)=
\begin{cases}
0,&a\le1/\sqrt3,\\
2\pi a(a/\sqrt3-1/3),&a>1/\sqrt3.
\end{cases}
\tag{19}
\]
At \(a=1/\sqrt3\), the first residue has order \(n^2\) and dominates (18), but its exponential rate is still zero. The formal positive value of \(R_0(a)\) for negative \(a\) is irrelevant because that pole has not crossed. No uniform lower bound is asserted in a rank-dependent neighborhood of the saddle-residue transition.

## Uniform contour estimate

For a fixed compact real \(a\)-interval, only finitely many poles can cross the tilted line. Each crossing point in (13) lies strictly in the first quadrant, away from zero. Choose small fixed disks around these crossing points, contained in that quadrant. In a small parameter neighborhood of a crossing, replace the tilted chord by an arc below the moving pole. A finite parameter cover gives reference contours uniformly separated from every pole, with every added arc satisfying \(\operatorname{Re}y\operatorname{Im}y>0\).

Their integrals are \(O_A(n^{-1/2})\): the central segment has the ordinary Gaussian bound, the fixed arcs have \(e^{-c_A n}\) decay, and the asymptotic gamma quadratic leaves positive Gaussian decay for \(n\ge4\). Each crossed residue is an exponential times a polynomial in \(n\) of degree at most \(3m+2\). For positive \(a\),
\[
R_m(a)=R_0(a)-2\pi am.
\tag{20}
\]
Whenever a pole can be included in the residue part of this finite cover, \(a\) has a fixed positive lower bound. Therefore the gap in (20) absorbs the extra power \(n^{3m}\) for every \(m\ge1\). Increasing the compact-parameter constant to cover finitely many smaller ranks gives
\[
\boxed{
|I_n(a)|\le C_A n^2e^{n\Phi(a)},\qquad n\ge4.
}
\tag{21}
\]
The constant depends on the compact mass interval, hence on fixed \(b\), but not on rank. This is a fixed-\(\beta\) estimate; it does not assert a joint limit with arbitrary \(\beta=\beta(N)\).

## Exact external vector

The polynomial left in (4) can be retained without changing the action estimate. Put \(A=e^{-2\pi\mu}\), \(v=e^{2\pi y}\), and define
\[
b_j(v)=\sum_{\ell=0}^j(-v)^\ell
\binom{3}{j-\ell}A^{j-\ell},
\tag{22}
\]
with the binomial coefficient zero outside \(0\le j-\ell\le3\). The trace insertion identity [wall-insertion.md, equations (16) and (20)](wall-insertion.md) maps
\[
\prod_{j=1}^n(1-\eta z_j)^2
\quad\longmapsto\quad
\Psi_n(y)=\left[\sum_{j=0}^n(-\eta)^j b_j(v)\right]^2.
\tag{23}
\]
This is an entire exponential polynomial in \(y\). In particular, it introduces no new poles. Direct summation of (22) gives the bound
\[
|\Psi_n(y)|
\le\frac{(1+|\eta A|)^6}{(1-|\eta v|)^2},
\qquad |\eta v|<1.
\tag{24}
\]

The two small parameters have a useful exact relation:
\[
|\eta A|=e^{-\pi/(2b)},\qquad
|\eta v|=\exp\left[-\frac{3\pi d}{2b}+2\pi\operatorname{Re}y\right].
\tag{25}
\]
Replace the far ends of each reference contour by vertical tails at
\(\operatorname{Re}y=\pm(|a|+1)\), retaining the central tilted part and the finite crossing detours. The replacement crosses no pole because every pole has real part \(a\). On a slightly wider strip, (25) is uniformly smaller than a fixed \(q<1\) for sufficiently small \(b\). Indeed, for \(a\ge0\), the exponent at the right boundary is \(-\pi/(2b)+O(1)\). For \(a<0\), it is
\[
-\frac{3\pi}{b}\left(\frac16+r\right)+O(1)
\le-\frac{3\pi}{b}\left(\frac16-\rho\right)+O(1).
\tag{26}
\]
Thus (24) and Cauchy estimates bound \(\Psi_n\) and the finitely many needed residue derivatives independently of \(n\).

The vertical tails converge uniformly for sufficiently large \(n\). To see this without an asymptotic assumption near the pole axis, note that the real part of the gamma argument there stays at least one away from zero. Repeated use of \(\Gamma_h(z+i)=-2i\sinh(\pi z)\Gamma_h(z)\) bounds its logarithmic modulus by \(C_A(1+|\operatorname{Im}y|)\). The magnetic Gaussian supplies a negative slope proportional to \(n(|a|+1)|\operatorname{Im}y|\), which dominates this bound. The tail integral is exponentially small in rank. A finite number of smaller ranks can again be included in the compact-parameter constant by the transported Gaussian contour (10).

Consequently (21), the residue estimate used to prove it, and the combined action below hold with \(I_n\) replaced by
\[
I_n^{\rm vec}(a)
=\int_{\mathcal C(a)}e^{F_n(y)}\Gamma_h(i-\mu-y)^3\Psi_n(y)\,dy.
\tag{27}
\]
For small \(b\), the insertion is also nonzero at the ordinary saddle and the first pole in the large-rank limit. Therefore it does not change the pointwise exponential rate (19).

## Combined action gap

Let
\[
C_b=\frac{3\sqrt3\pi}{8b^2}.
\]
The scalar at the ordinary saddle obeys the exact identity
\[
\operatorname{Re}\mathcal S_N(t)
=-C_b\frac{N^2t^2}{n}
+\frac{3\pi Nt}{2b}-\sqrt3\pi a^2-2\pi a.
\tag{28}
\]
The last two terms are at most \(\pi/\sqrt3\), for every real \(a\).

At a magnetic pole, (16) and \(r=d-1/3\) instead give
\[
\boxed{
\begin{aligned}
\operatorname{Re}[\mathcal S_N(t)+F_n(y_m)]
={}&-C_b\left(\frac{2Nt}{3}-\frac n9\right)\\
&+\frac{3\pi}{2b}
\left[\frac{2Nt}{3}+\frac n9-nrm\right].
\end{aligned}
}
\tag{29}
\]
The cancellation responsible for its leading term is
\[
\frac{N^2t^2}{n}-nr^2=\frac{2Nt}{3}-\frac n9.
\tag{30}
\]
Every crossed pole has \(r>0\), so its height \(m\) only improves the combined action.

For the whole positive wall interval \(0\le s\le1/6\), both the saddle and every crossed residue therefore have a gap of at least
\[
\frac{C_bN}{9}=\frac{\pi^3N}{2\sqrt3\,\beta^2}.
\tag{31}
\]
The positive finite-temperature term in (28) is at most \(3\pi^2N/(2\beta)\); the corresponding term in (29) is at most \(4\pi^2N/(3\beta)\). Combining the contour and residue estimates yields a finite constant \(K_\beta\), independent of \(N\) and \(s\), such that
\[
\boxed{
\left|e^{\mathcal S_N(t)}I_n^{\rm vec}(a)\right|
\le K_\beta n^2
\exp\left[-\frac{\pi^3N}{2\sqrt3\,\beta^2}
+\frac{3\pi^2N}{2\beta}\right],
\quad 0\le s\le\frac16.
}
\tag{32}
\]
Here the suppression between higher residues in (20) absorbs their extra rank powers before the common bound is taken. The harmless constant in (28) is included in \(K_\beta\).

The estimate also extends uniformly to \(-\rho\le s\le1/6\). Put \(t_-=1/3-\rho\) and take \(N\) large enough that \(n/9\ge Nt_-^2\). For a crossed pole, \(r>0\) implies \(t>n/(3N)\), so its leading gap in (29) is at least \(C_bn/9\). The saddle gap is at least \(C_bNt_-^2\). Thus
\[
\left|e^{\mathcal S_N(t)}I_n^{\rm vec}(a)\right|
\le K_{\beta,\rho}n^2
\exp\left[-\frac{3\sqrt3\pi^3t_-^2}{2\beta^2}N
+\frac{3\pi^2N}{2\beta}\right].
\tag{33}
\]

In particular, for each sufficiently small fixed \(\beta\), (32) implies an \(e^{-cN/\beta^2}\) bound for all sufficiently large ranks, uniformly across the positive wall. For example, after increasing the rank threshold depending on \(\beta\), one may take \(c=\pi^3/(4\sqrt3)\). Formula (33) supplies a positive constant depending on \(\rho\) on the two-sided interval. The measure factor in (11), the finite outlier interval, and the sum over its labels do not alter this exponential conclusion.

## Scope

The result uses the complete meromorphic rank-one magnetic continuation, including every pole crossed at fixed \(\beta\). It does not truncate the electric capture expansion at a fixed number of particles. The external vector polynomial is retained exactly. The trace center and every non-phase modular and duality scalar in this model are explicit.

The remaining gap is not a failure of the scalar action. An application to the original index still needs a controlled map for the full finite-\(\tau\) insertion on these physical mass paths, and a contour identity with a sufficiently small exterior contribution. The bounded magnetic insertion estimates proved near \(\operatorname{Re}\mu\ge0\) cannot simply be reused for the present negative-real-mass path without the continuation and residues described here.
