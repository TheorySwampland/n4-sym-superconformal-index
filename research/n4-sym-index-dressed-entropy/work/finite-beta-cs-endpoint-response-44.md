# Bare Chern–Simons endpoint response and a uniform bath projection

Date: 2026-10-25. Batch 44. The bare regularized Chern–Simons force has an explicit mass-zero Riemann–Hilbert inverse on its continued two-wrap cut. Fixed soft endpoints impose one scalar condition in the even sector. Its normalized projection has the exact value \(\mathcal P_d r=-t/(2t_0)\), while every integer sine or lifted cosine has projection \(O(d)\), with uniform exponentially weighted bounds given below. These identities retain the logarithmic support sheet.

The fixed-endpoint density/quadratic-source inverse is therefore a concrete Cauchy operator with a nonzero scalar denominator. The movable-endpoint inverse necessarily grows like \(d^{-1/2}\) in the endpoint coordinate along the positive real regularization ray. A bath smallness condition can be imposed on the explicit operator; invertibility at a fixed endpoint does not by itself solve the physical scalar endpoint equation.

## Cut, branch, and projection

Use the [bare CS family](finite-beta-cs-regularized-descent-43.md), with

\[
t_0=-2\pi i,\qquad t=t_0+d,\qquad
b=B-2\pi i,\qquad a=b/t_0=1+\frac{iB}{2\pi},
\qquad 2\log\cosh(B/2)=d.
\tag{1}
\]

For real \(d>0\), take \(B>0\). More generally, the positive-side endpoint germ is specified by

\[
\boxed{\quad d=2\operatorname{Log}[-\cos(\pi a)],\quad d(1)=0,\quad
t=t_0+d.\quad}
\tag{2}
\]

The logarithm in (2) is local at 1. It does not replace the continued logarithm \(t\) by its principal value. Put

\[
z=e^{2\pi ir},\quad r=ax,\quad -1\le x\le1,
\qquad \alpha=e^{-B},\quad \lambda=e^B,\quad
C=\frac{\alpha+\lambda}{2}=2e^d-1.
\tag{3}
\]

The oriented exponentiated cut \(\Gamma_d\) runs from \(\lambda\) to \(\alpha\) and winds twice. Write

\[
D(z)^2=(z-\alpha)(z-\lambda),\qquad D(z)\sim z\quad(z\to\infty),
\qquad D(0)=-1,
\tag{4}
\]

with the cut and boundary value \(D_+\) obtained by continuation from positive real CS coupling along the same path as the density. The plus side is the left side of the oriented arc. The lifted logarithm on \(\Gamma_d\) is \(2\pi ir\); it changes by \(4\pi i\) along the limiting two-wrap arc. Replacing it by a principal logarithm gives different answers for lifted observables.

For an odd analytic force \(h(r)\), define

\[
\boxed{\qquad
\mathcal P_d h=\int_{-a}^{a}\frac{h(r)}{D_+(e^{2\pi ir})}\,dr.
\qquad}
\tag{5}
\]

The same integral is used for other analytic test functions when evaluating its elementary moments. Direct contour continuation gives

\[
\mathcal P_d1=-\frac12,
\qquad
\boxed{\quad \mathcal P_d r=-\frac{t}{2t_0}.\quad}
\tag{6}
\]

For the first identity, \(dr=dz/(2\pi iz)\) and \(\int_{\Gamma_d}dz/(zD_+)=-i\pi\). For the second, the normalized bare measure solves \(\cot*\mu_d=-ic_dr\), with \(c_d=t_0/t\). Its soft-edge Cauchy transform satisfies the zeroth moment condition \(\int_{\Gamma_d}(1-c_dr)\,dz/(zD_+)=0\), giving \(\mathcal P_dr=\mathcal P_d1/c_d\). This also fixes the orientation and sign of the projection.

## Boundary limit of a fixed analytic force

For every fixed odd \(h\) holomorphic near \([-1,1]\),

\[
\boxed{\quad
\mathcal P_dh\longrightarrow-\int_0^1h(r)\,dr
\quad\text{as }B\to0,\ \operatorname{Re}B>0.
\quad}
\tag{6a}
\]

Thus the limit holds on the full local positive-contact sheet \(\operatorname{Im}a>0\), with \(d\) defined by (2); no fixed-sector restriction is needed for this scalar limit.

To prove it, reflection and \(D_+(1/z)=D_+(z)/z\) give

\[
\mathcal P_dh=
\int_0^a h(r)\frac{1-e^{2\pi ir}}{D_+(e^{2\pi ir})}\,dr
=a\int_0^1h(ax)G_B(x)\,dx,
\quad
G_B(x)=\frac{1-e^{qx}}{D_+(e^{qx})},\quad q=2\pi i-B.
\tag{6b}
\]

On every compact subinterval of \((0,1)\), the continued branch gives \(G_B\to-1\) uniformly. Its sign is fixed on the positive real \(B\) ray; continuation in the right half-plane preserves it, since the root equations there have no interior real solution.

The only potentially nonuniform regions are \(x=0\) and \(x=1\). Put \(\zeta=B/q\). Near zero, the two denominator roots are exactly \(\zeta,-\zeta\). Near one they are \(1,1+2\zeta\). Factoring each exponential difference by its simple root leaves analytic units bounded above and below independently of small \(B\). Choose \(\sigma\in\{\zeta,-\zeta\}\) with \(\operatorname{Re}\sigma\ge0\). For a fixed sufficiently small endpoint neighborhood and \(s=1-x\), this gives

\[
\begin{aligned}
|G_B(x)|&\le C\left(1+\frac{\sqrt{|B|}}{\sqrt{|x-\sigma|}}\right)
&&\text{near }0,\\
|G_B(1-s)|&\le C\left(1+\frac{\sqrt{|B|}}{\sqrt s}
+\frac{\sqrt{|B|}}{\sqrt{|s+2\zeta|}}\right)
&&\text{near }1.
\end{aligned}
\tag{6c}
\]

For example, the first estimate uses \(|x+\sigma|\ge x\) and \(x\le|x-\sigma|+|\sigma|\). For the second, the numerator is \(O(s+|B|)\), and the denominator is comparable to \(\sqrt{s|s+2\zeta|}\); triangle inequalities split their ratio into the two displayed square-root terms.

For any complex \(z\), \(\int_0^\eta|x-z|^{-1/2}dx\le4\sqrt\eta\). Therefore the integral of \(|G_B|\) over either endpoint interval of length \(\eta\) is at most \(C\eta+C\sqrt{|B|\eta}\), uniformly even when \(\operatorname{Re}B/|B|\to0\). These estimates prove uniform integrability. Since \(h(ax)\to h(x)\) uniformly, the interior convergence now proves (6a).

In particular, for any fixed complex \(k\),

\[
\mathcal P_d\sin(kr)\longrightarrow-\frac{1-\cos k}{k},
\tag{6d}
\]

with the removable value at \(k=0\). This applies to the noninteger physical head \(k=b_v\), while the stronger holomorphic coefficient bounds below apply to every integer bath mode.

## Mass-zero inverse and the soft-edge condition

For a zero-mass measure \(\nu\), let

\[
\mathcal C_\nu(z)=\int_{\Gamma_d}\frac{d\nu(w)}{z-w}.
\]

The identity \(\cot\pi(r-r')=i(z+w)/(z-w)\) gives

\[
\cot*\nu=h
\quad\Longleftrightarrow\quad
\frac{\mathcal C_{\nu,+}+\mathcal C_{\nu,-}}2=H,
\qquad H(z)=\frac{h(r(z))}{2iz}.
\tag{7}
\]

Here the Cauchy transform must be \(O(z^{-2})\) at infinity, because the variation has zero total mass. Its unique inverse-square-root solution is

\[
\boxed{\quad
\mathcal C_h(z)=\frac1{\pi iD(z)}
\int_{\Gamma_d}\frac{D_+(w)H(w)}{w-z}\,dw.
\quad}
\tag{8}
\]

The integral is understood off the arc, followed by its Plemelj limits. The analytic density numerator is

\[
\begin{aligned}
N_h(z)&=D(z)[\mathcal C_h(z)-H(z)]\\
&=(C-z)H(z)+\frac1{\pi i}\int_{\Gamma_d}
D_+(w)\frac{H(w)-H(z)}{w-z}\,dw,
\end{aligned}
\tag{9}
\]

and

\[
d\nu(z)=-\frac{N_h(z)}{\pi iD_+(z)}\,dz.
\tag{10}
\]

The second formula in (9) removes the diagonal singularity and defines the numerator holomorphically wherever the lifted source is holomorphic. To derive it, use
\(\frac1{\pi i}\int_{\Gamma_d}D_+(w)(w-z)^{-1}dw=D(z)-z+C\).

Uniqueness is exact: for zero forcing, \(D\mathcal C_\nu\) extends through the cut and its endpoints, and tends to zero at infinity. It is therefore zero. This argument permits the integrable inverse-square-root endpoint response; imposing soft endpoints instead would omit the moving-endpoint coordinate.

For fixed endpoints, a soft-edge solution has the alternative representation \(\mathcal C=D\mathcal A\). Its two conditions at infinity are

\[
I_0=\int_{\Gamma_d}\frac{H(w)}{D_+(w)}\,dw=0,
\qquad
I_1=\int_{\Gamma_d}\frac{wH(w)}{D_+(w)}\,dw=0.
\tag{11}
\]

Inversion symmetry sends \(r\mapsto-r\), reverses the oriented arc, and gives \(D_+(1/z)=D_+(z)/z\). For odd \(h\), it implies \(I_1=-I_0\). Since \(I_0=\pi\mathcal P_dh\), the condition is exactly

\[
\boxed{\quad \text{fixed soft endpoints and zero mass}\quad
\Longleftrightarrow\quad \mathcal P_dh=0.\quad}
\tag{12}
\]

Equivalently, the endpoint values of (9) are

\[
N_h(\alpha)=i(1+\lambda)\mathcal P_dh,
\qquad
N_h(\lambda)=i(1+\alpha)\mathcal P_dh.
\tag{13}
\]

Thus the two apparent endpoint constraints are one scalar condition in the inversion-even measure sector.

## Integer source projection

Let \(P_n(C)\) be the Legendre polynomial, with \(P_0=1\), \(P_1=C\). Continued arcsine moments give, for \(m\ge1\),

\[
\mathcal P_d z^m=-\frac12P_{m-1}(C),\qquad
\mathcal P_d z^{-m}=-\frac12P_m(C).
\tag{14}
\]

For lifted moments, define the degree derivative on the same continued branch,

\[
D_n(t)=tP_n(C)+R_n(C),\qquad R_0=0,\quad R_1=C-1,
\tag{15}
\]

where, for \(n\ge1\),

\[
(n+1)R_{n+1}=(2n+1)CR_n-nR_{n-1}
+\frac{CP_n-P_{n-1}}{n+1}.
\tag{16}
\]

These formulas follow from the Laplace integral for the arcsine moments and differentiation in its exponent. Equivalently, differentiate the Legendre three-term recurrence; the elementary degree-zero logarithmic integral is \(\log[(C+1)/2]=t\) on the continued branch. Reflection of the degree gives the negative-exponent formula. In particular, the polynomial remainder \(R_n\) vanishes at \(C=1\).

The exact odd-force projections are

\[
\boxed{\begin{aligned}
\mathcal P_d\sin(2\pi mr)
&=\frac{P_m(C)-P_{m-1}(C)}{4i},\\
\mathcal P_d[r\cos(2\pi mr)]
&=\frac{D_m(t)-D_{m-1}(t)}{8\pi i}.
\end{aligned}}
\tag{17}
\]

Both extend holomorphically through \(d=0\), even though the support coordinate uses \(\sqrt d\). For every fixed \(m\),

\[
\mathcal P_d\sin(2\pi mr)=-\frac{im}{2}d+O_m(d^2),
\qquad
\mathcal P_d[r\cos(2\pi mr)]
=\frac{mt_0+1}{4\pi i}d+O_m(d^2).
\tag{18}
\]

Indeed, \(P_n'(1)=n(n+1)/2\), and (16) gives \(R_n'(1)=n\).

## Uniform coefficient majorant

The following bound holds on the full complex disk \(|d|\le1/20\), with the analytic endpoint branch (2):

\[
\boxed{\quad
|\mathcal P_d\sin(2\pi mr)|\le\frac12|d|4^m,
\qquad
|\mathcal P_d[r\cos(2\pi mr)]|\le|d|4^m,
\quad m\ge1.
\quad}
\tag{19}
\]

Here is a coefficient proof, without sampling the degenerating cut. On \(|z|=1/4\), the Legendre generating function has

\[
1-2Cz+z^2=(1-z)^2-2(C-1)z,
\qquad |1-2Cz+z^2|>\frac12,
\tag{20}
\]

because \(|C-1|\le2(e^{1/20}-1)<2/19\). Coefficient estimates give

\[
|P_n|\le\sqrt2\,4^n,
\quad |\partial_CP_n|\le\frac{\sqrt2}2\,4^n,
\quad |\partial_dP_n|<\frac32\,4^n.
\tag{21}
\]

Since \(P_m(1)-P_{m-1}(1)=0\), integration along the radial segment from 0 to \(d\) yields

\[
\left|\frac{P_m(C)-P_{m-1}(C)}d\right|
\le\frac{15}{8}4^m.
\tag{22}
\]

For completeness, put \(U_n=R_n/(C-1)\) and \(Q_n=(P_n-P_{n-1})/(C-1)\). Their removable values are used at \(C=1\). Equations (16), (21) imply

\[
|Q_n|\le\frac{5\sqrt2}{8}4^n,
\qquad
(n+1)U_{n+1}=(2n+1)CU_n-nU_{n-1}
+\frac{P_n+Q_n}{n+1}.
\tag{23}
\]

The elementary induction \(|U_n|\le4^n\), starting with \(U_0=0\), \(U_1=1\), closes because \(|C|<21/19\) and

\[
\frac{|C|}{2}+\frac1{16}
+\frac{13\sqrt2}{128}<1.
\tag{24}
\]

Thus \(|R_n/d|\le(40/19)4^n\). Using \(|t|<7\) gives

\[
\left|\frac{D_m-D_{m-1}}d\right|
\le\left(\frac{105}{8}+\frac{50}{19}\right)4^m
<16\,4^m.
\tag{25}
\]

Equations (17), (22), and (25), with \(\pi>3\), prove (19).

In particular, for an absolutely convergent bath force written as

\[
h_{\rm bath}(r)=\sum_{m\ge1}
\left[\alpha_m\,r\cos(2\pi mr)+\beta_m\sin(2\pi mr)\right],
\tag{26}
\]

the complete projection satisfies

\[
\boxed{\quad
|\mathcal P_dh_{\rm bath}|
\le |d|\sum_{m\ge1}4^m
\left(|\alpha_m|+\frac12|\beta_m|\right).
\quad}
\tag{27}
\]

For the physical coefficient decay \(400^{-m}\), moment bounds with weight \(8^{-m}\) leave the convergent factor \((32/400)^m\). Any polynomial factors in \(m\) from differentiating the complete force remain summable. Hence a bath coefficient bound linear in the moment norm \(A\) gives \(|\mathcal P_dh_{\rm bath}|\le K|d|A\), with an explicit geometric-series constant. No truncation of the physical bath is needed.

## Fixed and movable endpoint response

The fixed-endpoint augmented response solves

\[
\cot*\nu+i\dot c\,r=h,
\qquad \nu[1]=0,
\qquad \nu\text{ has soft edges at the fixed endpoints}.
\tag{28}
\]

Its scalar coefficient and density are explicitly

\[
\boxed{\quad
\dot c=\frac{\mathcal P_dh}{i\mathcal P_dr}
=\frac{2it_0}{t}\mathcal P_dh,
\qquad
\nu=\mathcal R_d\bigl(h-i\dot c\,r\bigr),
\quad}
\tag{29}
\]

where \(\mathcal R_d\) is (8)--(10). Its scalar denominator stays separated from zero as \(d\to0\). This does not assert that the density norm is uniform through the pinching exponentiated support.

In the notation used for the complete moment-force system, define

\[
\Pi_dh=h-r\frac{\mathcal P_dh}{\mathcal P_dr},
\qquad
\boxed{\quad S_dh:=\mathcal R_d(\Pi_dh).\quad}
\tag{29a}
\]

This is a well-defined zero-mass soft-edge response on the two-wrap cut for every odd source holomorphic on the stated lifted neighborhood. It obeys \(\cot*S_dh=\Pi_dh\). On the compatible subspace \(\mathcal P_dh=0\), it is the actual inverse of the fixed-endpoint force operator. The source quotient has been removed explicitly, rather than hidden in a choice of inverse.

For movable endpoints at fixed coefficient, the inverse-square-root response in (10) contains the endpoint displacement. Differentiating the exact bare family gives

\[
\frac{dt}{db}=\tanh(b/2),\qquad
\frac{dc_d}{db}=-\frac{t_0}{t^2}\tanh(b/2).
\tag{30}
\]

Its numerator at the positive angular endpoint \(z=\alpha\) is

\[
N_{\partial_b\mu_d}(\alpha)=\frac{\lambda-1}{2t}.
\tag{31}
\]

This also follows by differentiating the algebraic resolvent: in the inverse coordinate \(X=e^{-2\pi ir}\), \(\partial_t\omega(X)=(X+1)/\sqrt{(X-\alpha)(X-\lambda)}\). Matching (13) to (31) gives the exact endpoint response

\[
\boxed{\quad
\dot b=2it\coth(b/2)\,\mathcal P_dh,
\qquad \dot a=\dot b/t_0.
\quad}
\tag{32}
\]

For a change in the bare quadratic coefficient itself, \(h=-i\dot c\,r\), this becomes

\[
\boxed{\quad
\frac{da}{dc}=-\left(\frac{t}{t_0}\right)^2\coth(b/2)
=-d^{-1/2}(1+O(d))
\quad(d\downarrow0).
\quad}
\tag{33}
\]

Thus any inverse norm that charges the physical endpoint displacement \(|\dot a|\) has at least this growth. The soft-edge fixed-endpoint inverse and the movable-endpoint inverse are different operators, even though both come from the same Cauchy formula.

## An analytic norm and a complete-bath criterion

Here is a concrete analytic realization of the inverse, useful when a full bath operator is supplied. On the positive real ray, or a closed sector with \(\operatorname{Re}B\ge\kappa|B|>0\), take nested tubular neighborhoods \(U_d^-\Subset U_d^+\) of \(\Gamma_d\), of widths proportional to \(\operatorname{Re}B\), on which the lifted logarithm is single-valued. The proportionality constant is fixed small enough to separate the different turns. Use

\[
\|h\|_{Y_d}=\sup_{U_d^+}|H|,
\qquad
\|\nu\|_{X_d}=\sup_{U_d^-}|N_\nu|,
\tag{34}
\]

with \(H\) and \(N\) as in (7), (10). These are sup-norm analytic spaces, restricted to the stated symmetry and mass conditions. For soft-edge densities the endpoint zeros are imposed as closed linear conditions. A separate \(|\dot a|\) term can be added when using the moving-endpoint chart.

Formula (9) gives the direct bound

\[
\|N_h\|_{U_d^-}\le
(|C|+\sup_{U_d^-}|z|)\|H\|_{U_d^+}
+\frac1\pi\int_{\Gamma_d}|D_+(w)|\,|dw|
\sup_{\substack{z\in U_d^-\\w\in\Gamma_d}}
\left|\frac{H(w)-H(z)}{w-z}\right|.
\tag{35}
\]

The last divided difference is bounded by a constant times \((\operatorname{Re}B)^{-1}\|H\|_{U_d^+}\): use Cauchy's derivative bound for close points and the trivial difference bound for points separated by a fixed fraction of the tube width. The contour length and \(\sup|D|\) stay bounded. Therefore

\[
\|\mathcal R_d\|_{Y_d\to X_d}\le
\frac{C_\kappa}{|B|}.
\tag{36}
\]

The endpoint functional has a better direct bound. Its numerator (13) is an endpoint value of the integral in (8); the integrals
\(\int_{\Gamma_d}|D_+(w)/(w-\alpha)|\,|dw|\) and its \(\lambda\)-analogue stay bounded. Near the terminating endpoint their integrands are bounded by a constant times \(1+\sqrt{|B|/s}\), with \(s\) the local arc distance; on each other turn the two endpoint distances are comparable. Hence \(|\mathcal P_dh|\le C_\kappa\|h\|_{Y_d}\). Combining this fact with (29), (32), and (36) bounds both augmented and movable responses by \(C_\kappa/|B|\). Together with (33), the latter has order \(d^{-1/2}\) in this analytic numerator-plus-endpoint norm on the real ray. For an unrestricted positive-side approach, the tube estimate depends on \((\operatorname{Re}B)^{-1}\); the sector qualification cannot be omitted.

Let \(\mathcal B_d\) denote a complete analytic bath force acting linearly on measures. Define its operator bound using (34), with no mode truncation. Formula (10) supplies the elementary estimate

\[
\|\nu\|_{\rm TV}\le V_d\|\nu\|_{X_d},
\qquad
V_d=\frac1\pi\int_{\Gamma_d}\frac{|dz|}{|D_+(z)|}<\infty.
\tag{37}
\]

All bath moments can therefore be bounded by their analytic suprema times \(V_d\). Along the real ray, \(V_d=O(1+|\log B|)\); the logarithmic contribution comes from the close turns near the limiting endpoint value \(z=1\). The precise integral in (37), rather than this asymptotic, can be used in a bound.

Let \(M_d\) be the explicit norm of the augmented inverse (29), estimated through (35), the endpoint integral bounds, and (6). If

\[
\boxed{\quad M_d\|\mathcal B_d\|_{X_d\to Y_d}<1,\quad}
\tag{38}
\]

then the complete fixed-endpoint mass-one force equation has a unique density and quadratic coefficient near the bare pair, obtained by the convergent Neumann series

\[
(\nu,\dot c)=\mathfrak R_d[-\mathcal B_d\mu_d-\mathcal B_d\nu],
\qquad \mu=\mu_d+\nu,\quad c=c_d+\dot c.
\tag{39}
\]

Its norm is bounded by \(M_d\|\mathcal B_d\mu_d\|/(1-M_d\|\mathcal B_d\|)\). This is a complete-bath linear criterion in specified analytic spaces, not a generic implicit-function assertion. Positivity or nonvanishing of the new edge factor would need a corresponding smallness margin against the bare density. The remaining physical condition is the scalar equation \(c=1\), or its source-modified counterpart. Equations (6), (19), and (27) control that equation even when the coarse norm criterion (38) becomes inefficient near the pinched boundary.

No positive-mass contour or pair-divisor certificate is supplied here; those are separate geometric tasks. The present result keeps the bare support sheet, identifies the exact endpoint obstruction, and gives uniform all-mode projection bounds for the complete moment-force analysis.
