# Second-mode resummation and a complex saddle

Date: 2026-10-22. At a fixed endpoint of a symmetric scalar critical cut, the second physical source mode is an exact rank-one feedback. Solving that feedback retains its full coupling rather than truncating a connected expansion. Continuation from the signed first-mode saddle to the actual second-mode coupling gives a resolved numerical stationary branch with real action

$$
\boxed{
\operatorname{Re}\mathcal A_{[1,2]}=1.2867321761\ldots,
}
\tag{1}
$$

compared with \(1.6219337701\ldots\) before adding mode two. The branch has a numerically nondegenerate two-field Hessian after the common rotation is removed. The full second-mode effect is therefore substantial, even though every fixed connected coefficient on the rank class \(5\mid N\) can be \(O(N^{-1})\).

There is also an exact finite-rank auxiliary-contour statement: Cartesian Gaussian contours can be shifted through this complex two-field point, with every remaining physical source mode retained inside the conditional function. The second radial Gaussian coordinate has negative real part, so an ordinary constant rotation of the positive radial ray is not the appropriate justification.

The rank-one identities and Cartesian contour shift below are analytic statements. The continuum branch, action, and Hessian are floating-point calculations, not interval enclosures or proofs of infinite-dimensional existence. No canonical large-rank asymptotic, saddle participation, or full-index pressure theorem is claimed. The deductions await independent review.

## Physical two-mode family

Keep the original physical rank and regulator,

$$
\begin{aligned}
\beta&=\pi/\sqrt{15},&
\delta_N&=\beta/N^2,&
\zeta&=e^{2\pi i/5},\\
p&=e^{-\beta-i\pi/5},&
t_N&=\zeta e^{-\delta_N},&
v_N&=p\zeta^2e^{\delta_N/2}.
\end{aligned}
\tag{2}
$$

Define the actual regular coefficients

$$
g_m(\delta)=
(1-t_\delta^m)
\left[1-\frac{(1-v_\delta^m)^2}{(1-p^m)^2}\right],
\qquad
a_1(\delta)=g_1(\delta),\qquad
a_2(\delta)=g_2(\delta)/2.
\tag{3}
$$

The canonical scalar kernel is
\(S_t(x)=(1-x)(1-x^{-1})/[(1-tx)(1-t/x)]\).
With its normalized complex expectation, the two-mode family is

$$
F_N^{[1,2]}(\lambda)=
\left\langle
\exp\left[
a_1(\delta_N)P_1P_{-1}
+\lambda a_2(\delta_N)P_2P_{-2}
\right]\right\rangle_{N,t_N}.
\tag{4}
$$

The scalar kernel in (4) retains all its modes and the actual regulator. Only the regular source is restricted to its first two modes. This is a subfamily of the [full rooted canonical formula](finite-beta-closed-population-rooted-fredholm.md), not a source on the compact strip. Pair normalization and rooted normalization retain their respective known linear exponential factors; these have no effect on the \(N^2\) continuum stationary action.

The limiting physical couplings used in the continuum equation are

$$
\begin{aligned}
a_1&=3.426135947962322+1.415266519319636i,\\
a_2&=-0.325547098569384+0.393241299164213i.
\end{aligned}
\tag{5}
$$

In particular, \(|a_2|\) is about \(0.51\). No small-\(|a_2|\) assumption is made.

## Exact Cartesian auxiliary shift

This step is valid at each finite \(N\), before taking a continuum limit. It also allows the complete remainder
\(\mathcal R_N=\sum_{m\ge3}g_mP_mP_{-m}/m\) to remain in the conditional function. Its defining series converges on the unit torus at the actual regulator.

For \(j=1,2\), let \(u_j,v_j\) be real Cartesian Gaussian coordinates. Choose consistent complex square roots of \(a_j\), with \(a_2\) replaced by \(\lambda a_2\) when appropriate. The elementary identity

$$
\frac1\pi\int_{\mathbb R^2}
e^{-u^2-v^2}
e^{\sqrt a(u+iv)P+\sqrt a(u-iv)Q}\,du\,dv
=e^{aPQ}
\tag{6}
$$

is valid for arbitrary complex \(a,P,Q\). Thus (4), or the same expression with \(\mathcal R_N\) included, is exactly a four-dimensional Gaussian integral of the scalar conditional function.

That conditional function is entire in all four independent external fields. For fixed \(N\), compactness of the original gauge torus gives a bound

$$
|\mathcal H_N(A_1,B_1,A_2,B_2;\mathcal R_N)|
\le B_{N,\mathcal R}
\exp\left[N\sum_{j=1}^2(|A_j|+|B_j|)\right],
\tag{7}
$$

where \(B_{N,\mathcal R}<\infty\) retains the full scalar variation and the complete remainder. It is not asserted to be a small constant.

For any finite complex shifts \(\eta_j,\xi_j\), including shifts proportional to \(N\), one may therefore replace

$$
(u_j,v_j)\in\mathbb R^2
\quad\text{by}\quad
(u_j,v_j)\in(\eta_j+\mathbb R)\times(\xi_j+\mathbb R).
\tag{8}
$$

To prove this, shift one coordinate on a finite rectangle. On its remote sides the Gaussian has decay \(\exp[-R^2+O_N(R)]\), while (7) has at most linear exponential growth. Those sides vanish as \(R\to\infty\). Fubini and repeated shifts give (8). No pole is crossed, because the external-field dependence is entire. The argument leaves the gauge contour and the original \(\delta_N\) unchanged.

For a reflection-symmetric candidate with external cosine fields \(c,d\), the shifts

$$
\eta_1=\frac{Nc}{\sqrt{a_1}},\qquad
\eta_2=\frac{Nd}{\sqrt{\lambda a_2}},\qquad
\xi_1=\xi_2=0
\tag{9}
$$

put that candidate on the auxiliary contour. This exact permission to shift does not prove that the candidate governs the integral.

## Continuum equation

Let

$$
K_\alpha(s)=
\cot\frac s2
-\frac12\cot\frac{s+\alpha}{2}
-\frac12\cot\frac{s-\alpha}{2},
\qquad \alpha=2\pi/5.
\tag{10}
$$

For the external potential \(2c\cos\theta+2d\cos2\theta\), the symmetric continuum equation is

$$
\operatorname{PV}\int K_\alpha(\theta-\eta)\,d\mu(\eta)
=2c\sin\theta+4d\sin2\theta,
\qquad \int d\mu=1.
\tag{11}
$$

The two Gaussian stationary equations are

$$
\boxed{
c=a_1m_1,\qquad d=\lambda a_2m_2,\qquad
m_j=\int\cos(j\theta)\,d\mu(\theta).
}
\tag{12}
$$

These equations use the physical complex couplings. Replacing \(a_2\) by its modulus or its real part would give a different saddle.

The continuum equation follows from the scalar canonical kernel and the two-mode source (4). Its use as a large-\(N\) asymptotic remains a separate analytic step. The preceding [scalar critical-curve calculation](finite-beta-scalar-critical-curve.md) supplies the signed one-mode starting point; the old [full-source critical-core calculation](finite-beta-full-source-critical-core.md) is a different continuation with all regular modes and is not substituted for (11).

## Full second-mode feedback

Fix a complex endpoint \(b\), and initially work on the reference segment \([-b,b]\). Suppose the scalar endpoint problem and its zero-mass response have solutions \((\mu_0,c_0)\) and \((\nu_2,c_d)\) satisfying

$$
\begin{aligned}
\int d\mu_0&=1,&
K_\alpha\mu_0&=2c_0\sin\theta,\\
\int d\nu_2&=0,&
K_\alpha\nu_2&=2c_d\sin\theta+4\sin2\theta.
\end{aligned}
\tag{13}
$$

Here the kernel notation abbreviates the same principal-value integral as in (11). Define

$$
m_j^0=\int\cos(j\theta)\,d\mu_0,\qquad
\chi_{j2}^{(b)}=\int\cos(j\theta)\,d\nu_2.
\tag{14}
$$

At this fixed endpoint, linearity gives the exact external-field solution

$$
\mu=\mu_0+d\nu_2,\qquad
c=c_0+dc_d,\qquad
m_j=m_j^0+d\chi_{j2}^{(b)}.
\tag{15}
$$

Imposing the second equation of (12) now sums the second mode completely:

$$
\boxed{
D(b,\lambda)=1-\lambda a_2\chi_{22}^{(b)},\qquad
d(b,\lambda)=
\frac{\lambda a_2m_2^0}{D(b,\lambda)},\qquad
m_2(b,\lambda)=\frac{m_2^0}{D(b,\lambda)}.
}
\tag{16}
$$

This is the Sherman–Morrison identity for the second-mode force. It retains every power of the physical coupling. Given uniqueness of the endpoint response in (13), any solution of (11)--(12) at the fixed endpoint must have the form (16).

There is a useful conditional uniform bound. On any endpoint set where (13) is controlled and
\(\sup_b|a_2\chi_{22}^{(b)}|\le\kappa<1\), every \(|\lambda|\le1\) obeys

$$
|D(b,\lambda)|\ge1-\kappa,\qquad
\|\mu-\mu_0\|
\le\frac{|a_2m_2^0|}{1-\kappa}\|\nu_2\|.
\tag{17}
$$

The norm can be any norm on the analytic density space for which the displayed solutions are defined. Thus the relevant feedback size is \(a_2\chi_{22}^{(b)}\), not \(a_2\) alone. Numerical samples below support a small feedback on the continued branch; they are not a proof of the supremum hypothesis in (17).

After (16), only one complex endpoint equation remains:

$$
\boxed{
c_0(b)-a_1m_1^0(b)
+d(b,\lambda)
\left[c_d(b)-a_1\chi_{12}^{(b)}(b)\right]=0.
}
\tag{18}
$$

This is the nonlinear equation solved along \(0\le\lambda\le1\). No truncation in \(\lambda\) is used.

## Continued two-mode saddle

The density is represented by even Chebyshev coefficients with its mass fixed exactly, as in the scalar critical-curve calculation. At each endpoint, a single linear solve with two right-hand sides constructs (13). Equation (16) then supplies the full second-mode field. The endpoint is continued using (18).

Representative points of the resulting branch are:

| \(\lambda\) | Endpoint \(b\) | \(\operatorname{Re}\mathcal A\) |
| --- | --- | --- |
| \(0\) | \(0.7530911061-0.2886162579i\) | \(1.62193369\) |
| \(0.5\) | \(0.7468783264-0.3763779369i\) | \(1.46981666\) |
| \(1\) | \(0.7146080744-0.5131321507i\) | \(1.28673210\) |

The table uses mass quadrature order \(128\). At full second-mode coupling, the fields and moments are

$$
\begin{aligned}
c&=3.19788977195387+1.66271920645389i,\\
d&=-0.401684738162614+0.230165820890161i,\\
m_1&=0.968577340121575+0.085205061924583i,\\
m_2&=0.849045811089167+0.318583877319893i.
\end{aligned}
\tag{19}
$$

The denominator is

$$
D(b,1)=0.989638721692837+0.023897120555795i.
\tag{20}
$$

Across the 21 saved coupling values,
\(\min|D|=0.9870950109\ldots\) and
\(\max|1-D|=0.0260466593\ldots\).
These are sampled bounds, not enclosures over the continuous path.

At \(\lambda=1\), Chebyshev sizes \(24,32,48\) give endpoints differing by less than \(8\times10^{-15}\). Independent force probes, at points different from the collocation grid and with doubled quadrature, have relative residual below \(1.8\times10^{-14}\). Cumulative-mass inversion gives a sampled positive-mass curve with residual below \(1.4\times10^{-13}\), and sampled scalar-pole distance approximately \(0.732866\). These checks support a resolved continuum branch. They do not bound the infinite-dimensional discretization error.

## Stationary action and phase

Let \(\mathcal S(c,d)\) be the scalar conditional action with both external fields. Its envelope derivatives are
\(\partial_c\mathcal S=2m_1\) and
\(\partial_d\mathcal S=2m_2\).
The two-mode Gaussian action is

$$
\mathcal A(c,d;\lambda)
=\mathcal S(c,d)
-\frac{c^2}{a_1}
-\frac{d^2}{\lambda a_2}.
\tag{21}
$$

At a stationary point, this equals the scalar pair energy plus
\(a_1m_1^2+\lambda a_2m_2^2\). Along a smooth stationary branch,

$$
\boxed{
\frac{d\mathcal A_*}{d\lambda}=a_2m_2(\lambda)^2.
}
\tag{22}
$$

This derivative is evaluated on the fully resummed branch, rather than at zero coupling.

At \(\lambda=1\), mass quadrature orders \(128,256,512\) give

$$
1.2867320991,\qquad
1.2867321690,\qquad
1.2867321761
\tag{23}
$$

for the real stationary action. Integrating (22) on the saved coupling grid gives

$$
\mathcal A_*(1)-\mathcal A_*(0)
\approx-0.3352016257+0.0945191011i.
\tag{24}
$$

Its real part agrees with direct action subtraction to about \(3.3\times10^{-8}\) at quadrature order \(128\). The second mode therefore changes the formal action by order one, not by the size of any fixed connected coefficient.

The two radial Gaussian coordinates at the full-coupling saddle are

$$
y_1=\frac{c^2}{a_1}
=2.9557314764+1.8829485424i,\qquad
y_2=\frac{d^2}{a_2}
=-0.4143758640+0.0674510447i.
\tag{25}
$$

The second coordinate is in the left half-plane. A constant rotation of a positive radial Laplace ray that stays in its decaying right half-plane does not pass through this point. The Cartesian shift (8)--(9) gives an exact auxiliary-contour justification without making such a radial assertion. It still leaves the signed saddle analysis on the shifted contour to be done.

## Two-field Hessian

Let \(f=(c,d)\), \(A=\operatorname{diag}(a_1,\lambda a_2)\), and let
\(\chi^{\rm even}_{ij}=\partial m_i/\partial f_j\)
be the scalar conditional response with the endpoint allowed to move. The stationary Jacobian and Gaussian Hessian are

$$
J_{\rm even}=I-A\chi^{\rm even},\qquad
H_{\rm even}=2\chi^{\rm even}-2A^{-1}.
\tag{26}
$$

At full second-mode coupling the calculation gives

$$
\chi^{\rm even}\approx
\begin{pmatrix}
-0.02352044-0.02490318i&
-0.06971807-0.10901854i\\
-0.06971807-0.10901854i&
-0.18173261-0.45120645i
\end{pmatrix},
$$
$$
\det J_{\rm even}\approx0.8086954419+0.0433455623i.
\tag{27}
$$

The symmetry residual is below \(1.4\times10^{-11}\). The endpoint derivative in this calculation uses a centered step of \(10^{-5}\); the displayed Hessian is a numerical diagnostic.

For the odd fields \(2e_1\sin\theta+2e_2\sin2\theta\), allow the center of the cut to move as well. The corresponding odd response satisfies the exact common-rotation relation

$$
\chi^{\rm odd}\binom{c}{2d}=\binom{m_1}{2m_2},
\qquad
(I-A\chi^{\rm odd})\binom{c}{2d}=0.
\tag{28}
$$

The saved calculation verifies this null vector to approximately \(2.5\times10^{-15}\). After fixing the first-mode phase, the remaining odd Gaussian curvature is

$$
2\chi^{\rm odd}_{22}-\frac2{a_2}
\approx4.9413552317+2.3632434497i.
\tag{29}
$$

Thus the numerical saddle is nondegenerate in the even sector and in the remaining relative-phase direction. The common rotation is the expected zero direction. Since these curvatures are complex, this statement does not assign a steepest-descent contour or its coefficient.

For the independent first-mode analysis, the same endpoint response at \(\lambda=0\) gives

$$
\begin{aligned}
m_1'(c_*)&\approx0.00372250502425-0.02212196757081i,\\
D_1:=1-a_1m_1'(c_*)&\approx
0.95593771167550+0.07052453160519i.
\end{aligned}
\tag{30}
$$

With \(y_*=c_*^2/a_1\), the resulting formal source-order second derivative is

$$
y_*\frac{1+a_1m_1'(c_*)}{1-a_1m_1'(c_*)}
\approx3.3396370359+1.2586198316i.
\tag{31}
$$

It follows by differentiating \(c=a_1m_1(c)\). It is a curvature of the candidate planar action, not an independently proved finite-\(N\) variance theorem.

## Remaining contour and source question

The final critical curve has real span
\(2\operatorname{Re}b\approx1.42921615>\alpha\).
Its sampled radial height difference between angular positions
\(-\alpha/2\) and \(+\alpha/2\) is about \(0.904354\).
The common star-shaped contour restriction
\(-\delta<h(\theta+\alpha)-h(\theta)<4\delta\)
from the scalar critical-curve note is therefore not compatible with this limiting numerical geometry along \(\delta_N=\beta/N^2\). A multidimensional contour or residue reconstruction would still be needed to connect this critical measure to the canonical conditional integral.

Also, (1) remains above \(3\beta/2=1.2167336028\ldots\) by about \(0.069999\). The two-mode calculation has not included the regular modes \(m\ge3\), and no relative estimate permitting their omission has been proved here. The exact Cartesian shift remains valid when those modes are retained, but its conditional integrand then changes.

The new progress is the exact full-coupling second-mode feedback, a resolved complex stationary branch, its coupled Hessian, and a legal finite-\(N\) Cartesian Gaussian contour through the candidate fields. A uniform canonical estimate on that shifted contour, with the remaining physical source controlled, is the next analytic step. The action in (1) is not asserted to be the physical pressure.

## Reproduction

The [script](finite-beta-two-mode-resummation.py) uses the scalar continuum kernel, solves two endpoint right-hand sides, applies (16), and continues the signed stationary equation. The [data](finite-beta-two-mode-resummation.json) retain all coupling samples, endpoint and action resolutions, force probes, the positive-mass curve diagnostics, and both scalar and two-mode Hessians.

Run

~~~sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-two-mode-resummation.py
~~~

This is a continuum calculation at the limiting physical couplings, with an exact finite-regulator auxiliary-contour identity proved separately above. It does not replace growing-rank control by another finite-rank extrapolation.
