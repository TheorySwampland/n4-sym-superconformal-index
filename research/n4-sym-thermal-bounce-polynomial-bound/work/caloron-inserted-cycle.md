# Actual caloron insertion on the paired cycle

## Result and scope

The subsequent [global cycle theorem](caloron-global-cycle.md) completes the global passage left open in this note. It retains the physical comparison and an explicit zero-size boundary term, both $O(\sqrt N)$, so the paired-period asymptotic below is now also the asymptotic of the complete specified Gaussian weighted-reference germ. Transfer to the screened exact thermal correlator and the increasing-coupling remainder remain open.

The highest pole of the actual saturated cubic insertion now fixes a nonzero integrated contribution on the inherited Harrington–Shepard paired-divisor cycle. Its small-size endpoint is integrable, and the axis saddle controls this entire cycle component. This calculation uses the insertion coefficient in [caloron-wick-pole.md](caloron-wick-pole.md), the physical one-caloron measure in [caloron-residue-weight.md](caloron-residue-weight.md), and the cycle geometry in [caloron-hs-contour.md](caloron-hs-contour.md). It does not replace the insertion by a simple-pole denominator model.

The two profile divisors have maximal orders five at each insertion. Their unique highest bidegree $(5,5)$ produces a ninth-order center pole and an eighth normal derivative of the rank-dependent size weight. The actual lower Laurent and Wick coefficients have insufficient rank growth to cancel that leading derivative. Restoring the common measure and performing the three-dimensional radial saddle gives the algebraic rank power $N^5$.

More precisely, let $\mathscr V_{N,+-}^{\rm pair}$ denote the period of the actual leading Gaussian insertion on the inherited paired-divisor cycle, for one positive topological charge and one charged ordering. With the common collective-coordinate convention of the cited notes,

\[
\boxed{
\mathscr V_{N,+-}^{\rm pair}(z_b)
=\mathcal D_*\,N^5
\exp\!\left[Nh_0-\frac{8\pi^2}{g_{\rm YM}^2}
+i\theta_{\rm YM}\right]
\left[1+O(N^{-1})\right],
}
\tag{1}
\]

where

\[
\begin{gathered}
p=\frac\pi2,\quad S=\sinh p,\quad T=\cosh p,
\quad c=iS,\quad y_* =\frac{c-1}{2},\\
A=p(1+i),\qquad
K=\frac{\pi^2}{6}\left(S+\frac2S-i\right),\\
h_0=2+2\log S+i(\pi-2S),
\qquad
\mathcal B_*=
\exp\{4[B_a(\sqrt{y_*})-B_p(\sqrt{y_*})]\},
\end{gathered}
\tag{2}
\]

and the explicit coefficient is

\[
\boxed{
\mathcal D_*
=-\frac{\pi^7A^3\mathcal B_*}
{12288\,\beta^6T K^{3/2}}
\frac{(c-1)^{16}(1+c)^4(5-c)^4}{c^{13}}.
}
\tag{3}
\]

The branch of $K^{3/2}$ is fixed by $\operatorname{Re}K>0$. Formula (3) is nonzero: [caloron-determinant-continuation.md](caloron-determinant-continuation.md) proves that the rank-independent determinant is holomorphic and nonzero on the whole inherited size deformation. The Hermitian probe supplies two equal charged orderings. At $\theta_{\rm YM}=0$, parity supplies an equal anti-caloron contribution on the same branch, rather than its complex conjugate; see [caloron-parity.md](caloron-parity.md). Thus the corresponding Hermitian, two-sign cycle contribution is four times (1). Its contribution to $H$ has the additional factor $\beta^6z_b^6$.

Equation (1) is an integrated cycle component of the actual leading Gaussian insertion, with all four Wick terms included in the cancellation estimate. It is not a theorem about the complete screened Gibbs correlator. The relation of this cycle component to the full infrared-subtracted germ, possible other contour components and contributions, and the remainder along $\lambda_N=\sqrt N$ remain distinct issues. The completed infrared subtraction and the remaining global scope are stated at the end.

## Divisor coordinate

Use dimensionless spatial radius $a=2\pi r/\beta$, size $y=\pi^2\rho^2/\beta^2$, and center angle

\[
\theta=\frac{2\pi a_0}{\beta}-\pi z.
\]

For fixed $a,z$, define

\[
\begin{gathered}
C=\cosh a+\alpha_a y,
\qquad \alpha_a=\frac{2\sinh a}{a},\\
c=\cos\pi z,\quad s=\sin\pi z,\quad
\mathfrak q=\sqrt{c^2-1}=-is,\\
D_+=C-\cos(\theta-\pi z),\qquad
D_-=C-\cos(\theta+\pi z).
\end{gathered}
\tag{4}
\]

The branch $\mathfrak q=-is$ is inherited from the prescribed crossing; at $z_b$ it equals $iT$. The actual prepotentials are

\[
\Pi_\pm=\frac{D_\pm}{b_\pm},\qquad
b_\pm=\cosh a-\cos(\theta\mp\pi z).
\tag{5}
\]

Their paired intersection is

\[
\theta=0,\qquad
y=y_*(a,z)=\frac{c-\cosh a}{\alpha_a}.
\tag{6}
\]

At the spatial axis, $\alpha_0=2$, $b_\pm=1-c$ and $y_*=(c-1)/2$.

The diagonal $\Pi^{-10}$ coefficient would not, by itself, distinguish bidegrees such as $(6,4)$ and $(5,5)$. The separate endpoint bounds in the Wick-pole calculation are essential: every cubic insertion has pole weight at most five, including its mixed scalar blocks. Hence total weight ten has the unique bidegree $(5,5)$. The coefficient already computed on the midpoint axis is therefore the actual two-divisor coefficient

\[
\mathcal P_{N,+-}
=\frac{27\pi^6}{320\beta^6}
\frac{N}{(N+2)(N^2-1)}
\frac{(1+c)^4(3+c)^4(5-c)^4}{c(c-1)^7}.
\tag{7}
\]

The saturated scalar insertion is rotationally invariant and analytic in the spatial Cartesian center coordinates near zero, apart from the displayed divisors. Its invariant coefficient therefore has an expansion in $a^2$, with constant term (7). No off-axis profile approximation is needed to determine the leading radial saddle amplitude.

The actual local torus has the same nonzero intersection coefficient as in the HS denominator calculation. This is a statement about the integration chain, not an assumption that its numerator equals the model numerator. At the imaginary-axis crossing, the moving $D_+=D_-=0$ intersection crosses the original center/size contour. In a small tube containing this intersection and no other divisor, the contour difference is the unit double tube linking $D_+$ and $D_-$. Replacing the integrand by a different meromorphic form on the same divisor complement, or changing its pole multiplicities, changes its period but not this chain or its oriented intersection number. The prescribed post-crossing homotopy transports that tube to (6). All coefficient functions are regular in a sufficiently small radial collar of the axis along this transport; the determinant continuation excludes an extra cut there. Thus the actual insertion has the local period calculated below. This argument does not identify all components of the global continued contour.

## Universal center pole

For a regular numerator $B(\theta,C)$ and positive integers $m,n$, the singular part of the normalized center integral has highest pole

\[
\int\frac{d\theta}{2\pi}
\frac{B(\theta,C)}{D_+^mD_-^n}
=\frac{\binom{m+n-2}{m-1}B(0,c)}
{2^{m+n-1}\mathfrak q(C-c)^{m+n-1}}
+\text{lower poles}.
\tag{8}
\]

To derive this, first allow independent displacements $C_1-c$ and $C_2-c$ in the two denominators. The simple-pole pinch is

\[
\frac{1}{\mathfrak q[(C_1-c)+(C_2-c)]}.
\]

Applying $(-\partial_{C_1})^{m-1}(-\partial_{C_2})^{n-1}/[(m-1)!(n-1)!]$ and then setting $C_1=C_2=C$ proves (8). A numerator vanishing at the intersection reduces the pole order; its derivatives contribute to the lower Laurent coefficients. For the actual highest term,

\[
\frac{35B(0,c)}{256\mathfrak q(C-c)^9}
\tag{9}
\]

is the leading center pole. On converting the size measure to $C$, its residue takes eight derivatives. This explains the power $N^8$, but the complete normal-coordinate formula below also tracks every numerator and Jacobian derivative.

## Exact normal residue

Set $U=D_+$ and $V=D_-$. Near their transverse intersection,

\[
\begin{aligned}
\kappa(U,V)&=\sqrt{1-\frac{(V-U)^2}{4s^2}},\qquad\kappa(0,0)=1,\\
\theta(U,V)&=\arcsin\frac{V-U}{2s},\\
y(U,V)&=
\frac{(U+V)/2+c\kappa(U,V)-\cosh a}{\alpha_a}.
\end{aligned}
\tag{10}
\]

The Jacobian is

\[
\det\frac{\partial(U,V)}{\partial(\theta,y)}
=-2\alpha_a s\kappa.
\tag{11}
\]

Thus it is nonzero near the bounce intersection. Write

\[
W_N(y)=(1+2y)^{2N}e^{-4Ny}=e^{Nh(y)},
\qquad h(y)=2\log(1+2y)-4y.
\tag{12}
\]

For an integrand $B_N(\theta,y;a)W_N(y)/(D_+^mD_-^n)$, including any regular measure coefficient in $B_N$, its exact local double-tube period is

\[
\boxed{
\Delta_{mn}(a)
=-\frac{\pi i}
{\mathfrak q\alpha_a(m-1)!(n-1)!}
\left.
\partial_U^{m-1}\partial_V^{n-1}
\left[\frac{B_N(\theta(U,V),y(U,V);a)W_N(y(U,V))}
{\kappa(U,V)}\right]
\right|_{U=V=0}.
}
\tag{13}
\]

The orientation of the double tube is fixed by the simple-pole continuation in the HS contour note: the moving $C=c$ pole crosses the real contour from below to above, giving $-2\pi i$ times its $C$ residue. Equation (13) reduces to $-\pi i B_N(0,y_*)W_N(y_*)/(\mathfrak q\alpha_a)$ at $m=n=1$, fixing its sign without an independent orientation choice.

For an actual term $A_{mn}/(\Pi_+^m\Pi_-^n)$ one uses

\[
B_N=A_{mn}[U-\alpha_a y(U,V)]^m
[V-\alpha_a y(U,V)]^n
\tag{14}
\]

before including the regular common measure. The brackets in (14) are exactly $b_+$ and $b_-$. Equations (10)–(14) retain the generic analytic numerator jets; they are not restricted to a constant-numerator model.

At the intersection,

\[
y_U=y_V=\frac1{2\alpha_a}.
\]

Consequently, putting $\ell=m+n-2$, the term in which all normal derivatives act on the exponential is

\[
-\frac{\pi i B_N(0,y_*;a)}
{\mathfrak q\alpha_a(m-1)!(n-1)!}
\left[\frac{Nh'(y_*)}{2\alpha_a}\right]^\ell
e^{Nh(y_*)}.
\tag{15}
\]

Every derivative assigned to a regular numerator or Jacobian, or to a higher derivative of $h$ instead of a product of first derivatives, loses at least one power of $N$. This statement presupposes the rank bounds on numerator jets established in the next section.

At $a=0$,

\[
h'(y_*)=\frac{4(1-c)}c,
\qquad
B_{55,N}(0,y_*)=(1-c)^{10}\mathcal P_{N,+-}
\]

before the common measure. Therefore the actual highest pole contributes

\[
\boxed{
\Delta_{55}(0)
=-\frac{\pi i\mathcal P_{N,+-}(1-c)^{18}}
{1152\mathfrak q c^8}
N^8e^{Nh_0}
\left[1+O(N^{-1})\right],
}
\tag{16}
\]

where the error includes the lower normal jets of this highest-pole term. The factor $(1-c)^{18}$ includes ten powers from converting $\Pi$ to $D$ and eight from the differentiated size exponent.

## Why lower poles do not cancel

Highest pole order alone is insufficient for a weighted residue. For example, the exact two-form

\[
\partial_U\!\left[
\frac{e^{Nh(y(U,V))}b(U,V)}{U^4V^5}
\right]dU\wedge dV
\tag{17}
\]

has zero double period. It has a nonzero $(5,5)$ Laurent coefficient, but the lower $(4,5)$ coefficient contains an extra $N$ and cancels its residue. Thus the rank dependence must be examined before using (16) for the complete insertion.

For the actual Gaussian insertion this loophole is excluded. The finite-rank Grassmann and color grading is recorded in [caloron-residue-weight.md](caloron-residue-weight.md). Let $r$ be the number of scalar Wick contractions, let $2k$ count the orientation bilinears, containing $4k$ orientation Grassmann coordinates, and let $4j$ be the core Grassmann degree of the remaining profiles. Degree saturation gives $j+k=3-r$. The normalized orientation moment has rank degree at most $k$; the core moment is rank independent. An unmarked spectator color loop contributes at most one further power of $N$. With $l$ such loops and vacuum normalization $\nu_N^2=O(N^{-3})$, a coefficient has rank degree at most $k+l-3$.

The actual color tensors give $l=0$ for $r=0,1$, $l\leq1$ for $r=2$, and $l\leq3$ for $r=3$. A loop containing a spectator scalar profile carries an orientation bilinear rather than an additional bare spectator dimension. These restrictions prevent double-counting the same color sum in both $k$ and $l$. The canonical coupling powers also cancel after normalized Grassmann saturation, so they do not insert hidden rank powers when a coupling trajectory is substituted.

For a Laurent term of bidegree $(m,n)$ and coefficient $O(N^d)$, (13) bounds its normal residue by $N^{d+m+n-2}e^{Nh(y_*)}$. The resulting grading is

| Channel | Coefficient rank degree | Total pole order | Normal residue rank degree |
| --- | ---: | ---: | ---: |
| $r=0$, $k=1$, highest term | $-2$ | $10$ | $6$ |
| $r=0$, $k=1$, lower Laurent term or numerator jet | $-2$ | at most $9$ | at most $5$ |
| $r=0$, $k=2$ | $-1$ | at most $8$ | at most $5$ |
| $r=0$, $k=3$ | $0$ | at most $6$ | at most $4$ |
| $r=1$ | at most $-1$ | at most $8$ | at most $5$ |
| $r=2$ | at most $-1$ | at most $6$ | at most $3$ |
| $r=3$ | at most $0$ | at most $4$ | at most $2$ |

Fixed-order analytic numerator derivatives preserve these rank degrees: the profile functions are rank independent, and all rank dependence is in fixed-degree orientation moments and color contractions. In particular there is no actual $(4,5)$ or $(5,4)$ coefficient of order $N^{-1}$ capable of realizing the cancellation in (17). The full normal residue therefore has the nonzero leading $N^6$ term fixed by (16), before its common measure and radial integral. The thermal partition subtraction is regular in the paired external divisors and has zero double residue.

## Restored measure and radial saddle

The completed dimensionless measure is

\[
d\mathcal W_N
=e^{-8\pi^2/g_{\rm YM}^2+i\theta_{\rm YM}}
\frac{10\pi^{3/2}}9
\frac{\Gamma(N-\tfrac12)}{\Gamma(N-1)}
b(y)e^{Nh(y)}\,d^4(a_{\rm phys}/\beta)\,dy,
\tag{18}
\]

where

\[
b(y)=\frac{y^5\exp\{4[B_a(\sqrt y)-B_p(\sqrt y)]\}}
{(1+y/2)^4(1+2y)^4}.
\tag{19}
\]

For the rotational scalar insertion,

\[
d^4(a_{\rm phys}/\beta)
=\frac{a^2da}{2\pi^2}\frac{d\theta}{2\pi}.
\]

The regular coefficient multiplying the center and size integral is therefore

\[
\frac5{9\sqrt\pi}
\frac{\Gamma(N-\tfrac12)}{\Gamma(N-1)}b(y),
\qquad
b(y_*)=\frac{8(c-1)^5\mathcal B_*}{c^4(c+3)^4}.
\tag{20}
\]

The Gamma ratio is $\sqrt N[1+O(N^{-1})]$. No additional factorial exponential or explicit power of $g_{\rm YM}$ remains in (18).

The inherited paired cycle has

\[
a=Av,\qquad
y(v)=\frac{Av}{2}\frac{c-\cosh(Av)}{\sinh(Av)},
\qquad 0\leq v\leq1.
\tag{21}
\]

Its spatial-axis expansion is

\[
h(y(v))=h_0-Kv^2+O(v^4),\qquad
a^2da=A^3v^2dv.
\tag{22}
\]

Thus the local radial integral supplies

\[
\frac{A^3\sqrt\pi}{4K^{3/2}}N^{-3/2}.
\tag{23}
\]

Combining (16), (20), and (23) with (7) gives the finite-rank factor

\[
N^{13/2}
\frac{\Gamma(N-\tfrac12)}{\Gamma(N-1)}
\frac{N}{(N+2)(N^2-1)}
=N^5[1+O(N^{-1})]
\tag{24}
\]

and the coefficient (3). Each lower entry in the preceding table is at most $N^4$ after the same common measure and radial saddle. An analytic amplitude vanishing at the axis loses further powers rather than gaining them.

This also makes the dependence on localization explicit. Restricting the residue cycle to any fixed small collar of $v=0$, with a smooth cutoff equal to one near zero, gives the same coefficient (3). It is an asymptotic localization of the inherited contour after its definition, not a new prescription for the original physical germ.

## Small-size endpoint

The endpoint $v=1$ of (21) has $y=0$ and $a=A$, and requires a separate argument from the axis saddle. The apparent bare image poles in singular-gauge formulas must first be removed. At either insertion write

\[
R=\rho^2,\qquad q_n=(t-n\beta)^2+r^2,
\qquad S_{\rm reg}=\sum_{n\ne0}\frac1{q_n}.
\]

At the paired endpoint, $t=\pm\tau/2$ and $r=-i\tau/2$, so

\[
q_0=0,\qquad q_n=n\beta(n\beta\mp\tau)\ne0\quad(n\ne0).
\]

The nonzero-image sums are normally convergent and analytic in a neighborhood of this point because $q_n\sim n^2\beta^2$. Define

\[
d=q_0(1+RS_{\rm reg})+R=q_0\Pi.
\tag{25}
\]

The exact diagonal-plus-rank-one ADHM inverse becomes

\[
f_{00}=\frac{1+RS_{\rm reg}}d,
\qquad f_{0j}=-\frac{R}{dq_j},
\qquad
f_{ij}=\frac{\delta_{ij}}{q_i}-\frac{Rq_0}{dq_iq_j}
\quad(i,j\ne0).
\tag{26}
\]

It has analytic numerators and only the physical divisor $d=0$. Locally $d$ and $D_\pm$ differ by a nonvanishing analytic factor.

The same cancellation can be made manifest in the ADHM null vector. Write $X_n$ for the displacement quaternion, with algebraic reverse $\widetilde X_n$ and $\widetilde X_nX_n=q_n$. Multiplying the singular-gauge frame by $X_0/\sqrt{q_0}$ gives a regular frame whose core blocks, up to fixed signs, are

\[
\frac{X_0}{\sqrt d},\qquad
\frac{\rho\mathbf1_2}{\sqrt d},\qquad
\frac{\rho\widetilde X_jX_0}{q_j\sqrt d}\quad(j\ne0).
\tag{27}
\]

Gauge-invariant insertions and contracted propagators are unchanged by this algebraic gauge transformation. The projected core fermion row is $\rho/\sqrt d$ times an analytic row: its upper data are proportional to $\rho$, its lower diagonal data are independent of $R$, and its lower off-diagonal data are proportional to $R$. The completed chain sums retain this analyticity. Their large-index factors are summable after the same projection and scalar inverse used in the preceding thermal profile calculation.

Equations (26)–(27) and the scalar ADHM formula imply the following numerator powers after the physical divisor has been factored:

* A core scalar has a factor $R$ and pole order at most two.
* A mixed core–spectator scalar has a factor $\sqrt R$ and pole order at most $3/2$.
* An embedding scalar has no negative power of $R$ and pole order at most one.

The core scalar-inverse term has an additional positive power of $R$. The $R^{-1}$ term in the embedding scalar inverse is canceled by its two frame factors $\rho$. The fundamental and adjoint Green numerators likewise have no negative power of $R$: their regular-frame products have this property, and the additional triplet term is proportional to $R^2$ after $s_xs_y/(\Pi_x\Pi_y)$ is written using $D_xD_y$. Apparent denominators such as $\delta_k^2+4r^2$ in completed image formulas must be canceled in this regular representation at their removable endpoint.

A monomial with $4j$ external core coordinates therefore supplies at least $R^{2j}$. This cancels the normalized core moment $a_c^{-j}\propto R^{-2j}$. Its $4k$ spectator coordinates supply $a_\nu^{-k}\propto R^k$ times an analytic factor. Including the physical size density gives, before the finite normal derivatives,

\[
y^{5+k}\times\text{analytic numerator}\times
\mathcal D(y)W_N(y),
\qquad \mathcal D(y)=e^{4\Delta B(y)}.
\tag{28}
\]

For the highest classical channel, $k=1$ and the normal derivative order is eight. Other classical channels have $k\geq2$ and derivative order at most $10-2k$. The other Wick channels have at most six derivatives and $k\geq0$.

The determinant need not be holomorphic through $y=0$ for this endpoint argument. Its exact integral in [caloron-determinant-continuation.md](caloron-determinant-continuation.md) gives the uniform sectorial expansion

\[
\Delta B(y)=\frac y2+O(y^2),\qquad
\mathcal D(y)=1+2y+O(y^2).
\tag{29}
\]

For clarity, near a real four-dimensional integration radius $\sigma=0$ in that determinant formula,

\[
f=(\pi^2\sigma^2)^{-1}+O(1),\qquad
kD=\frac32(\pi^2\sigma^2)^{-1}+O(1).
\]

Replacing these by their leading terms over $\mathbb R^4$ gives exactly

\[
3\pi^2\int_0^\infty\sigma\,d\sigma
\left(\frac{y}{\pi^2\sigma^2+y}\right)^4=\frac y2.
\]

In any closed sector away from the negative axis, the two local error bounds are constants times

\[
|y|^4\int_0^{\sigma_0}
\frac{\sigma^5\,d\sigma}{(\sigma^2+|y|)^5},
\qquad
|y|^4\int_0^{\sigma_0}
\frac{\sigma^3\,d\sigma}{(\sigma^2+|y|)^4},
\]

both $O(|y|^2)$. The complement of the local ball contributes $O(y^4)$. This proves (29), including its uniformity. Sectorial Cauchy estimates give the corresponding finite-order derivative bounds.

In the worst channel, subtract the analytic terms $y^6+2y^7$ from $y^6\mathcal D(y)$; its remainder is $O(y^8)$, so eight normal derivatives are bounded. Derivatives of the low-degree analytic terms vanish when their order exceeds their degree. They do not create inverse powers of $y$. More generally the nonanalytic remainder in (28), after $\ell$ normal derivatives, is $O(y^{7+k-\ell})$, never worse than $O(1)$ for the actual channel bounds. The remaining analytic factors and $W_N$ do not change fixed-rank boundedness.

Since $y(v)=A^2(1-v)/2+O((1-v)^2)$, the whole actual paired residue density is bounded and integrable at $v=1$ for each finite rank. Its bounds have polynomial rank dependence apart from the already displayed exponential: only a fixed finite number of derivatives of $W_N$ occurs. This closes the small-size endpoint of this cycle component without a finite-part prescription.

## Determinant path and whole cycle

The continuation of the rank-independent factors in (19) is established in [caloron-determinant-continuation.md](caloron-determinant-continuation.md). Its exact integral representation proves that $\Delta B(y)=B_a(\sqrt y)-B_p(\sqrt y)$ is holomorphic on $\mathbb C\setminus(-\infty,0]$, so its exponential is finite and nonzero there. The full post-crossing homotopy stays in this domain and adds no determinant monodromy. The rational factors are also regular and nonzero at $y_*$. For the endpoint size curve, avoidance of the negative real axis can be seen directly without sampling. Write $a=t(1+i)$ with $0<t<\pi/2$ and put

\[
U=\sinh t\cos t,\quad V=\cosh t\sin t,
\quad X=\cosh t\cos t,\quad Y=\sinh t\sin t.
\]

Then

\[
\operatorname{Im}y
=\frac{t[(S-Y)(U+V)+X(V-U)]}{2(U^2+V^2)}>0,
\tag{30}
\]

because $Y<S$ and $V-U=\cosh t\cos t(\tan t-\tanh t)>0$. The limit at $t=0$ is $S/2$, while $y(1)=0$. The determinant tends to one at this zero-size endpoint from the indicated sector.

There is no further image singularity on the open paired segment. For $0<v<1$, a bare nonzero-image denominator could vanish only if $v=\pm(1\mp2n/z_b)$; this is not real for $n\ne0$. The analogous propagator denominators require $v=\pm(1-k/z_b)$ and likewise have no nonzero-integer solution on the segment. The remaining hyperbolic and scalar-inverse denominators are nonzero there; their apparent singularity at the axis is removable, and their small-size endpoint has just been handled in a regular gauge. The convergent thermal sums therefore define analytic coefficient functions on compact interior subarcs.

The previous HS contour calculation proves a strict global maximum of $\operatorname{Re}h(y(v))$ at $v=0$. The actual rank bounds and the completed endpoint estimate now extend the local saddle to the entire inherited paired-cycle component: compact portions away from zero have a strictly smaller exponential rate, and the endpoint has rate approaching zero and a bounded density. Neither can cancel (1). This establishes the period stated in the result, rather than just a possible contribution of an unassigned local pole. An analytic infrared regulator equal to $1+O(a^2)$ near the axis does not change (3).

[caloron-infrared-difference.md](caloron-infrared-difference.md) separately identifies every fixed-size nonintegrable center tail as $C(\tau)^2[A_{2,N}(\rho)/r^2+A_{3,N}(\rho)/r^3]$. These terms are single-valued meromorphic in the insertion time. Both the linear and logarithmic divergences cancel in a same-endpoint branch difference, and the weighted reference subtraction gives a convergent fixed-size center germ. Thus the infrared ambiguity of that branch difference is resolved at this Gaussian order; it should not be confused with an unevaluated cancellation of the paired residue.

What is not established here is a complete global identity equating that infrared-subtracted germ's continuation to only the paired cycle plus a controlled physical-sheet integral after the remaining size integration. Other relative-cycle components and the size-integrated reference term must be accounted for in such an identity. Constructing the fully screened thermal correlator, bounding higher-loop corrections and other topological sectors, and controlling the exact increasing-'t Hooft-coupling sequence remain further tasks. None of these remaining issues is a local Gaussian Wick cancellation or an endpoint divergence of the cycle evaluated in (1).

## Coupling limit

Including the classical action, the magnitude of the displayed local contribution has exponential rate

\[
N\left[2+2\log\sinh(\pi/2)-\frac{8\pi^2}{\lambda}\right],
\qquad \lambda=g_{\rm YM}^2N.
\tag{31}
\]

The sign changes in this displayed one-loop expression at

\[
\lambda_*=
\frac{8\pi^2}{2+2\log\sinh(\pi/2)}
=21.532033715828756\ldots.
\tag{32}
\]

In the parametrically weak-'t Hooft-coupling regime, the classical suppression wins. Substituting $\lambda_N=\sqrt N$ formally gives $\exp[3.666947407326\ldots N-8\pi^2\sqrt N]$, but enters a regime where no uniform semiclassical remainder has been supplied. Equations (1) and (27) therefore do not refute or prove the exact polynomial thermal bounce bound.
