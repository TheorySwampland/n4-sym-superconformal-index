# Polynomial transfer to a scalar root

Date: 2026-10-18. At a sufficiently large integer scalar onset, fixing the scalar phase selects one of the two conjugate saddles. A three-variable Gaussian extraction gives a nonzero transverse coefficient just inside the scalar circle. The exact interaction polynomial has only polynomial degree growth at the relevant transverse grading. A sharp bound on a short inward interval therefore transfers that coefficient to the scalar root with exponentially small error. This supplies a quantitative endpoint amplitude for the interaction polynomial, without an exterior continuation estimate. These new deductions await independent review.

The rank-convolution and scalar-root bookkeeping used below are proved in [scalar-retained-residue.md](scalar-retained-residue.md). This note proves the transverse saddle and polynomial transfer steps. It does not by itself compare the complete scalar coefficient with all other root contributions or with the scalar polynomial part.

## Coordinate and normalization

Fix a sufficiently large integer $s$ and the onset of [scalar-onset.md, equation (36)](scalar-onset.md):

$$
\alpha_0=(a_0,B,B,0),\qquad
a_0=\frac{s^3}{2},\quad B=\frac{s^3-s}{2},\quad
\beta=\frac\pi{\sqrt{(s+1)(3s-1)}}.
\tag{1}
$$

Its scalar phase is the root

$$
\zeta=e^{2\pi i(s-1)/(3s-1)},\qquad
d=\frac{3s-1}{\gcd(s-1,2)},
\tag{2}
$$

and $\zeta\ne\overline\zeta$. Choose the chart with this phase; its conjugate has the opposite phase. Let $b_{\rm tr}=(\beta,\beta,\beta)$ be the radii for the independent transverse fugacities $(z,w,p)=(x_2,x_3,p)$. The balanced fourth physical decay is determined by $q=tzw/p$.

Write $P_0$ for the formal pressure at the full onset saddle. For a rank $r$, define

$$
J_r(t,z,w,p)=t^{r(r-1)/2}I_{U(r)}(t,z,w,p),
\qquad
\Xi(v,t)=\sum_{r\ge0}v^rJ_r(t),
$$

$$
\Xi_0(v,t)=(-v;t)_\infty,
\qquad Q(v,t)=\Xi(v,t)/\Xi_0(v,t)=\sum_{r\ge0}v^rQ_r(t).
\tag{3}
$$

Every identity can be read coefficientwise in the transverse fugacities. For $q=(q_2,q_3,q_p)\in\mathbb Z^3$, write $Q_{r,q}(t)=[z^{q_2}w^{q_3}p^{q_p}]Q_r(t)$ and $H(q)=q_2+q_3+q_p$. Scalar-cycle polynomiality gives, whenever $H(q)\ge1$,

$$
Q_{r,q}(t)\in\mathbb C[t],\qquad
\deg Q_{r,q}\le(r+1)H(q)-r.
\tag{4}
$$

The fixed-rank $U(r)$ and $SU(r)$ indices differ by the same abelian factor $I_{U(1)}$. At the transverse radii above and $t$ near $\zeta$, that factor is holomorphic and nonzero. Indeed its pure scalar factor is $(1-t)^{-1}$, while all remaining letters have positive transverse decay and give an absolutely convergent holomorphic exponential. Thus the $U(r)$ factor may be retained as a nonzero analytic amplitude in the saddle below.

## Inward interval

Fix $0<\nu<1$ and $K>2$. Choose $\varepsilon>0$ sufficiently small as required by scalar-retained-residue.md. For large $N$ put

$$
\delta_N=e^{-\varepsilon N},\qquad
\Delta_N=N^{-K},\qquad
t=\zeta(1-\delta),\qquad
\delta_N\le\delta\le\Delta_N.
\tag{5}
$$

Consider ranks $\nu N\le r\le N$. The first physical decay is $-\log(1-\delta)$, the other independent decays remain $\beta$, and the balanced $q$ decay increases by the first decay. The logarithm of the scalar pole distance is at most $\varepsilon N+O(1)$. With $\varepsilon$ chosen below a fixed multiple of $\nu$, the full source-amplitude rank condition therefore holds uniformly for these ranks on the entire interval.

The convolution estimate in scalar-retained-residue.md gives, uniformly over the transverse phase torus,

$$
|Q_r(t)-J_r(t)|
\le C_\beta N^{C_\beta}
\exp\!\left[(r^2-1)P_0-c_\beta r\right].
\tag{6}
$$

It also gives the corresponding sharp upper bound for $Q_r$ and $J_r$ with the negative term omitted. The variation of the formal action on (5) costs only $O_\beta(N^2\Delta_N)=o(1)$. The scalar factor $t^{r(r-1)/2}$ has modulus $1+o(1)$ on this interval. After transverse Cauchy extraction, (6) becomes

$$
|Q_{r,q}(t)-J_{r,q}(t)|
\le C_\beta N^{C_\beta}
\exp\!\left[(r^2-1)P_0+b_{\rm tr}\cdot q-c_\beta r\right].
\tag{7}
$$

This absolute coefficient comparison does not divide by a possibly vanishing coefficient of $J_r$.

## One transverse saddle

Let $q_r$ be any coordinatewise nearest integer to

$$
(r^2-1)\alpha_{0,\rm tr},\qquad
\alpha_{0,\rm tr}=(B,B,0).
\tag{8}
$$

For the integer $s$ fixed here, $B$ is an integer, so one may take $q_r=((r^2-1)B,(r^2-1)B,0)$ exactly.

The scalar argument is fixed at $\arg t=\arg\zeta$. It lies in only one surviving phase box. The other conjugate maximum has first scalar argument $\arg\overline\zeta$ and is excluded from this slice. All other transverse phases have the strict exact-index gap supplied by the scalar-onset phase exclusion and the formal nondegenerate maximum. Consequently transverse Cauchy extraction has one dominant complex Gaussian, without a cosine sum.

At $\delta=0$, the formal action is stationary in the three transverse phases at the onset point. For small positive $\delta$, the transverse maximum and its charge move by $O_\beta(\delta)$, by the implicit function theorem. Thus

$$
q_r-(r^2-1)\alpha_{\rm tr}(\delta)=O_\beta(1)
\tag{9}
$$

uniformly on (5). In deriving (9), use $r^2\Delta_N=o(1)$ and retain that the scalar phase, rather than its varying full four-phase optimum, is fixed. Only the three transverse stationarity equations are needed.

Let $H_3$ be the negative Hessian of the formal action in these three physical phase coordinates. Its real part is positive definite, and

$$
\kappa_3=
\left(\frac{\det\operatorname{Re}H_3}{|\det H_3|}\right)^{1/2}>0.
\tag{10}
$$

This ratio is bounded away from zero at sufficiently small temperature. In the scaled coordinates of quantitative-core-coefficient (11), fixing the first electric phase leaves one electric direction and two angular directions. The limiting Hessian has one positive real block times $e^{i\pi/6}$ and two positive real directions times $e^{-i\pi/6}$. Hence

$$
\kappa_3=\left(\frac{\sqrt3}{2}\right)^{3/2}+O(\beta).
\tag{11}
$$

The source-amplitude error $O(e^{-\gamma/\beta})$ is smaller than this fixed margin when $s$ is sufficiently large. The nonzero abelian factor is retained in the Gaussian amplitude; its relative variation over a phase neighborhood of radius $1/r$ is $o_\beta(1)$. The same is true of all fixed-rank-independent analytic normalizations. The scalar factor $t^{r(r-1)/2}$ is constant during transverse extraction and contributes only its harmless unit phase and the modulus already discussed.

Writing $L_r=r^2-1$, the single-box Gaussian calculation gives

$$
J_{r,q_r}(t)
=\frac{r L_r^{-3/2}}{(2\pi)^{3/2}}
e^{L_r F_\delta+b_{\rm tr}\cdot q_r-iq_r\cdot\theta_{{\rm tr},\delta}}
t^{r(r-1)/2}A_\delta
\left[(\det H_{3,\delta})^{-1/2}+E_{r,\delta}\right],
\tag{12}
$$

where $A_\delta=I_{U(1)}$ at that saddle is nonzero and

$$
|E_{r,\delta}|
\le\left[C_D e^{-\gamma/\beta}+o_\beta(1)\right]
\bigl[\det\operatorname{Re}H_{3,\delta}\bigr]^{-1/2}.
\tag{13}
$$

The error is uniform on the interval and for $\nu N\le r\le N$. As in quantitative-core-coefficient.md, it uses only the pointwise amplitude estimate and the formal analytic phase, not derivative bounds across the shrinking scalar convergence margin. The exterior transverse integral is exponentially smaller. Equations (10)–(13) therefore imply

$$
\boxed{
|J_{r,q_r}(\zeta(1-\delta))|
\ge c_\beta r^{-2}
\exp\!\left[(r^2-1)P_0+b_{\rm tr}\cdot q_r\right].
}
\tag{14}
$$

The same lower bound, after changing the constant, holds for $Q_{r,q_r}$ by (7). There is no charge shift to avoid conjugate interference, since this slice contains only one saddle.

## Elementary polynomial transfer

Here is a complex polynomial version of the required endpoint estimate. Suppose $p$ has degree at most $D$ and

$$
|p(x)|\le M\quad(a\le x\le b),\qquad L=b-a>0.
$$

For any $h>0$, expand $p$ in Chebyshev polynomials on this interval. Their coefficient integral gives $|c_0|\le M$ and $|c_k|\le2M$ for $k\ge1$, also for complex coefficients. For $1\le y\le1+2h/L$, write $y=\cosh u$. Then $u\le2\sqrt{h/L}$ and

$$
|T_k'(y)|
=k\frac{\sinh(ku)}{\sinh u}
\le k^2e^{ku}
\le k^2e^{2D\sqrt{h/L}}.
\tag{15}
$$

The limiting value at $u=0$ is included. Applying the affine coordinate change back to $[a,b]$, summing $k^2$, and integrating the derivative from $b$ to $b+h$ proves

$$
\boxed{
|p(b+h)-p(b)|
\le C M\frac{D^3h}{L}
\exp\!\left(2D\sqrt{h/L}\right).
}
\tag{16}
$$

The harmless replacement of $D^3$ by $(D+1)^3$ includes constant polynomials. A sharper Markov inequality would reduce the degree power, but is unnecessary here.

Apply (16) to

$$
p(\rho)=Q_{r,q_r}(\zeta\rho),\qquad
[a,b]=[1-\Delta_N,1-\delta_N],\qquad h=\delta_N.
\tag{17}
$$

The transverse grading in (8) satisfies $H(q_r)=O_\beta(N^2)$, so (4) gives $D=O_\beta(N^3)$. The sharp inward upper bound and Cauchy extraction give

$$
M\le C_\beta N^{C_\beta}
\exp\!\left[(r^2-1)P_0+b_{\rm tr}\cdot q_r\right].
\tag{18}
$$

Moreover $L=\Delta_N-\delta_N\asymp N^{-K}$ and

$$
D\sqrt{\delta_N/L}\longrightarrow0,
\qquad
\frac{D^3\delta_N}{L}
\le C_\beta N^{9+K}e^{-\varepsilon N}.
\tag{19}
$$

Thus the extrapolation error is exponentially smaller than the $r^{-2}$ lower bound in (14). Combining (7), (14), and (16)–(19) proves

$$
\boxed{
|Q_{r,q_r}(\zeta)|
\ge c_\beta r^{-2}
\exp\!\left[(r^2-1)P_0+b_{\rm tr}\cdot q_r\right],
\qquad \nu N\le r\le N.
}
\tag{20}
$$

For an arbitrary fixed transverse label with $H(q)=O_\beta(N^2)$, the same argument gives the endpoint upper bound corresponding to (18), without invoking the saddle lower bound. The endpoint estimate retains the actual value of the polynomial; it does not bound a sum of its coefficients in absolute value.

The same interval controls every endpoint jet with only a polynomial cost per derivative. Set

$$
\rho=\frac{L}{64(D+1)^2},\qquad h\le\rho.
\tag{21}
$$

On the disk $|z-(b+h)|\le\rho$, the affine interval coordinate lies within $C/(D+1)^2$ of $1$. The elementary identity $T_j(y)=(w^j+w^{-j})/2$, where $w=y+\sqrt{y^2-1}$, bounds $|T_j(y)|\le C$ for every $j\le D$: both $w$ and $w^{-1}=y-\sqrt{y^2-1}$ have modulus at most $1+C/(D+1)$. The Chebyshev coefficient bound therefore gives $\sup|p|\le C(D+1)M$ on that disk. Cauchy's formula proves

$$
\boxed{
\left|\frac{p^{(k)}(b+h)}{k!}\right|
\le C(D+1)M\left[\frac{64(D+1)^2}{L}\right]^k,
\qquad k\ge0.
}
\tag{22}
$$

For (17), condition $h\le\rho$ holds for all sufficiently large ranks. Thus (22) gives an $N^{O(k)}$ cost for each required root jet, uniformly even when the derivative order grows with rank. Changing from the scalar coordinate to $x=1-t^d$ at the fixed root changes only the constants and the fixed polynomial factor per derivative.

## Special-unitary amplitude

For the actual $SU(N)$ coefficient problem, define the generating-function product

$$
\widehat Q_r=I_{U(1)}^{-1}Q_r.
\tag{23}
$$

This division occurs before transverse extraction. The abelian inverse is $(1-t)e^{-R_1}$, whose transverse grading-$H$ coefficient is a polynomial of scalar degree at most $2H+1$. Since $Q_{r,0}=0$ for $r\ge1$, equation (4) therefore gives

$$
\deg_t\widehat Q_{r,q}\le(r+1)H(q)-r+1,
\qquad r\ge1,\ H(q)\ge1.
\tag{24}
$$

Indeed, a convolution summand with positive quotient grading $H'$ has degree at most $(r+1)H'-r+2(H-H')+1$, which is maximized at $H'=H$. The abelian inverse is uniformly bounded on the full transverse torus near the fixed $\zeta\ne1$. Multiplying the inward generating-function comparison (6) by it yields the same comparison of $\widehat Q_r$ with $t^{r(r-1)/2}I_{SU(r)}$. Thus the single-saddle argument, interval bound, endpoint transfer, and all-jet estimate apply unchanged, with the abelian amplitude $A_\delta$ removed from (12). In particular,

$$
\boxed{
|\widehat Q_{r,q_r}(\zeta)|
\ge c_\beta r^{-2}
\exp\!\left[(r^2-1)P_0+b_{\rm tr}\cdot q_r\right].
}
\tag{25}
$$

One does not infer (25) by dividing a single extracted coefficient in (20) by the abelian factor. The polynomial and the transverse saddle are treated for the product (23) itself.

## Interface with the retained residue

The local analytic factor at a primitive $d$th root is not $Q$ itself. Scalar-retained-residue.md proves that it is $H_{\rm reg}=\Psi_d Q$, where the rank series $\Psi_d$ has constant coefficient one and polynomially bounded coefficients at the root. Thus its rank-$r$ endpoint coefficient contains $Q_{r,q}(\zeta)$ with coefficient one. The other terms have lower rank. The sharp inward bounds, polynomial endpoint transfer, and the explicit vacuum coefficient bounds allow their rank loss to be compared with (20).

The same scalar-retained-residue note treats the local jets required for higher-cycle terms. Equations (14) and (20) supply the previously missing nonzero high-rank coefficient, with an error small enough for those comparisons. They establish no domination over distinct scalar roots and no bound for the scalar polynomial part of the final coefficient extraction. Those are separate steps before a dressed lower bound can be concluded.
