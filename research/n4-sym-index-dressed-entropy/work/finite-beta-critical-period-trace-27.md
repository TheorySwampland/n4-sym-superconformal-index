# The critical period functional on odd force traces

Date: 2026-10-23. Batch 27. The endpoint period functional has a uniformly bounded extension to odd continuous force traces as the multiplicative cut collides at one elliptic period. Pairing the two halves of the logarithmic cut cancels the apparently divergent weight. In a fixed sector of the positive-contact sheet, the resulting weight converges to the flat interval weight in $L^1$ at rate $O(|\alpha-1|)$.

This gives a concrete sufficient condition for the actual two-mode forcing to retain its certified critical projection. If the densities pulled back to $[-1,1]$ converge to the triangle in any fixed Hölder norm, with zero extension at the endpoints, then the force traces converge uniformly and their endpoint projection tends to $-2\mathcal M_\delta$, uniformly at every original regulator $\delta_N=\beta/N^2$. A common complex neighborhood of analyticity is unnecessary for this trace limit. The note does not prove that the physical stationary density has this regularity, or derive its free-endpoint equation. Those remain separate requirements.

The deductions await independent review. The [critical endpoint coordinate](finite-beta-critical-endpoint-coordinate.md) fixes the logarithmic lift and the Chern–Simons normalization; the [folded response](finite-beta-folded-boundary-response-26.md) fixes $\mathcal M_\delta$ and the physical two-mode force; the [triangular boundary force](finite-beta-triangular-boundary-force-26.md) fixes the positive contact sheet.

## Endpoint functional and branch

Let

$$
a=2\pi i\alpha,\qquad \alpha=1+q,
$$

and let the logarithmic cut be $u=at$, $-1\le t\le1$. Its multiplicative image $Z=e^u$ is a simple spiral when $\operatorname{Re}a\ne0$. Write

$$
R_a(Z)=\sqrt{(Z-e^{-a})(Z-e^a)}
$$

with the branch normalized by $R_a(Z)\sim Z$ at infinity and the cut drawn along this spiral. For a function $f$ holomorphic on a neighborhood of its lifted cut, define

$$
\Pi_a[f]=\frac1{2\pi i}
\oint_{\mathcal C_a}
\frac{f(\log Z)}{R_a(Z)}\,dZ.
\tag{1}
$$

The logarithm is continued along the cut from $u=-a$ to $u=a$, rather than reselected as a principal logarithm at each point. The contour is a positively oriented small circuit of the cut on that logarithmic neighborhood.

The required continuation starts from the small-cut branch and approaches $a=2\pi i$ through $\operatorname{Re}a<0$. In particular, it passes to the left of the intermediate collision at $a=\pi i$. Equivalently, the local endpoint coordinate satisfies $\operatorname{Im}q>0$. This is the sheet selected by the positive rigid tilt of the full physical pair force.

Suppose now that $f$ is odd. Collapsing the contour to the two banks of the cut and pairing $u$ with $-u$ gives the exact formula

$$
\boxed{
\Pi_a[f]=-\frac1{\pi i}\int_0^a f(u)\,
\frac{\sinh(u/2)}
{\sqrt{\sinh^2(u/2)-\sinh^2(a/2)}}\,du.
}
\tag{2}
$$

The root in (2) is fixed by analytic continuation from

$$
\sqrt{\sinh^2(at/2)-\sinh^2(a/2)}
=\frac{ia}{2}\sqrt{1-t^2}\,[1+O(a^2)]
\tag{3}
$$

at the small cut. In particular, its sign for negative real $a$ is obtained from the factor $a$ in (3). Independently choosing a positive-imaginary root there would select the other continuation.

To see the odd pairing directly, use

$$
R_a(e^u)
=2e^{u/2}
\sqrt{\sinh^2(u/2)-\sinh^2(a/2)}.
$$

The denominator is even in $u$ on the lifted cut. The two numerator factors $e^{u/2}f(u)$ and $e^{-u/2}f(-u)$ therefore combine to $2\sinh(u/2)f(u)$. This numerator is essential: estimating the unpaired factors separately gives a misleading singular bound near the critical collision.

In normalized coordinates, (2) becomes

$$
\boxed{
\Pi_a[f]=-2\alpha\int_0^1 f(at)\,\chi_\alpha(t)\,dt,
\qquad
\chi_\alpha(t)=
\frac{\sin(\pi\alpha t)}
{\sqrt{\sin^2(\pi\alpha t)-\sin^2(\pi\alpha)}}.
}
\tag{4}
$$

The square root in (4) is the one induced by (2)–(3). On every compact subinterval of $0<t<1$ it satisfies

$$
\chi_\alpha(t)\longrightarrow1
\tag{5}
$$

on the specified sheet.

## Normalization check

Two elementary evaluations fix the normalization and monodromy:

$$
\boxed{
\Pi_a[\sinh u]=\frac{\cosh a-1}{2},
\qquad
\Pi_a[u]=-2\pi i+
2\log\cosh\!\left(\frac{a-2\pi i}{2}\right)
}
\tag{6}
$$

near $a=2\pi i$. The logarithm in the second formula is its analytic germ at zero.

For the first identity, $(Z-Z^{-1})/2=\sinh u$, and the elementary cut moments are

$$
\frac1{2\pi i}\oint_{\mathcal C_a}\frac{Z}{R_a(Z)}\,dZ
=\cosh a,\qquad
\frac1{2\pi i}\oint_{\mathcal C_a}\frac{Z^{-1}}{R_a(Z)}\,dZ
=1.
$$

For the second, begin with a small real cut. Its arcsine representation gives

$$
\Pi_a[u]
=\frac1\pi\int_0^\pi
\log\bigl(\cosh a+\sinh a\cos\theta\bigr)\,d\theta
=2\log\cosh(a/2).
\tag{7}
$$

The last equality follows by factoring the positive expression into its elementary circle factors, or by differentiating the integral and fixing the value at $a=0$. Continuing $a$ to $2\pi i$ through the left half-plane takes $\cosh(a/2)$ from $1$ to $-1$ through the lower half-plane. Its continuous logarithm gains $-\pi i$. This yields the second identity in (6), including the value $T_0=-2\pi i$.

Thus the lift in (1)–(4) is the same one used in the critical endpoint coordinate. In particular,

$$
\Pi_a[u]=-2\pi i+\frac{(a-2\pi i)^2}{4}
+O\bigl((a-2\pi i)^4\bigr).
\tag{8}
$$

## Uniform sector estimate

Fix $c\in(0,1]$ and restrict to

$$
0<|q|<q_0,\qquad
\operatorname{Im}q\ge c|q|.
\tag{9}
$$

The constant $q_0>0$ can be chosen depending only on $c$. This keeps the approach away from tangency to the real period line. It is a restriction on the endpoint approach, independent of the physical fugacity regulator.

There is a constant $C_c$ such that

$$
\boxed{
\int_0^1|\chi_{1+q}(t)-1|\,dt\le C_c|q|,
\qquad
\int_0^1|\chi_{1+q}(t)|\,dt\le1+C_c|q|.
}
\tag{10}
$$

Here is a direct proof. The denominator factors as

$$
\sin^2(\pi\alpha t)-\sin^2(\pi\alpha)
=\sin\bigl(\pi\alpha(t-1)\bigr)
\sin\bigl(\pi\alpha(t+1)\bigr).
\tag{11}
$$

Near $t=0$, its two nearby zeros are at $t=\pm q/\alpha$. The sector in (9) keeps these points a controlled nonzero angle from the real integration interval. Uniformly on $0\le t\le1/2$,

$$
\left|\sin^2(\pi\alpha t)-\sin^2(\pi\alpha)\right|
\ge c_1(t+|q|)^2,\qquad
|\sin(\pi\alpha t)|\le C_1t.
\tag{12}
$$

Near $t=1$, set $v=1-t$. One zero is the endpoint $v=0$ and the other is $v=2q/\alpha$. The same sector argument gives, for $0<v\le1/2$,

$$
\left|\sin^2(\pi\alpha t)-\sin^2(\pi\alpha)\right|
\ge c_2v(v+|q|),\qquad
|\sin(\pi\alpha t)|\le C_2(v+|q|).
\tag{13}
$$

The bounds in (12)–(13) follow by factoring out the simple sine zeros and using the nonvanishing analytic quotients on the indicated compact intervals. They imply

$$
|\chi_\alpha(t)|\le C_3
\quad (0\le t\le1/2),\qquad
|\chi_\alpha(t)|\le
C_3\sqrt{1+\frac{|q|}{1-t}}
\quad (1/2\le t<1).
\tag{14}
$$

Remove endpoint intervals of length $K|q|$, with $K$ sufficiently large. On the remaining interval, if $d(t)=\min(t,1-t)$, the selected branch has

$$
\chi_\alpha(t)=
\left[1-\frac{\sin^2(\pi\alpha)}
{\sin^2(\pi\alpha t)}\right]^{-1/2},
\qquad
|\chi_\alpha(t)-1|
\le C_4\frac{|q|^2}{d(t)^2}.
\tag{15}
$$

Its integral is $O(|q|)$. Equation (14) gives the same bound for the integral of $|\chi_\alpha-1|$ over each removed endpoint interval, including the integrable square-root singularity at $t=1$. This proves (10).

The estimate does not hold with a sector-independent constant as $\operatorname{Im}q/|q|\to0$. A nearly tangent approach can bring the second zero of (11) close to the real parameter interval, and must be treated separately.

## Extension to force traces

Formula (4) defines a bounded functional for every bounded odd trace on the lifted cut, whether or not that trace is the restriction of a function holomorphic on a common neighborhood. For a force with a self-interaction cut, use its principal-value average trace in this definition. No contour identity for an individual bank of that nonholomorphic force is asserted.

Let

$$
g_a(t)=f_a(at),\qquad 0\le t\le1,
$$

and suppose $\|g_a-g_0\|_\infty\to0$ in the sector (9). Equations (4) and (10) give

$$
\boxed{
\Pi_a[f_a]\longrightarrow-2\int_0^1g_0(t)\,dt.
}
\tag{16}
$$

More quantitatively,

$$
\left|\Pi_a[f_a]+2\int_0^1g_0(t)\,dt\right|
\le C_c\left[
\|g_a-g_0\|_\infty+|q|\,\|g_0\|_\infty
\right]
\tag{17}
$$

for sufficiently small $q$. In particular, the operator norms on bounded odd traces remain uniformly finite.

A shrinking holomorphic neighborhood of the force is therefore not by itself an obstruction to its critical projection. The relevant unresolved question is convergence of its actual traces in a norm that controls (4). Conversely, weak convergence of the densities alone does not provide uniform control of a Cauchy force; it cannot be substituted for the trace hypothesis in (16).

## Physical two-mode trace

Keep the original parameters

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
L=-\beta-\frac{i\pi}{5},\qquad
t=e^{-\delta+2\pi i/5},\qquad
\delta_N=\frac{\beta}{N^2}.
$$

Let $F_{12,\delta}$ denote the complete two-mode pair force defined in the folded-response note. On a fixed complex neighborhood of the real difference interval $[-2,2]$, it has the exact decomposition

$$
F_{12,\delta}(s)=\frac2s+A_\delta(s),
\tag{18}
$$

where $A_\delta$ is holomorphic, with uniformly bounded fixed derivatives for $0\le\delta\le\beta/4$ on a smaller common neighborhood. The diagonal residue is $2$; every other scalar or chiral divisor stays a fixed distance from that interval. The two retained source modes are entire.

Let a symmetric normalized measure on $s=\alpha x$, $-1\le x\le1$, be written as

$$
d\mu_\alpha(\alpha x)=r_\alpha(x)\,dx,
\qquad r_\alpha(-x)=r_\alpha(x).
\tag{19}
$$

Suppose the zero extensions of $r_\alpha$ and of

$$
T(x)=(1-|x|)_+
$$

satisfy, for some fixed $0<\kappa<1$,

$$
\|r_\alpha-T\|_{C^\kappa(\mathbb R)}\longrightarrow0.
\tag{20}
$$

This includes vanishing endpoint traces. For ordinary square-root soft edges, one may choose $0<\kappa<1/2$. The required convergence is stronger than a uniform Hölder bound and is a sufficient hypothesis, not a consequence proved for the physical stationary branch.

Define the principal-value two-mode force

$$
B_{\delta,\mu_\alpha}(s)
=\operatorname{PV}\int F_{12,\delta}(s-y)\,d\mu_\alpha(y).
\tag{21}
$$

Its pulled-back trace is exactly

$$
B_{\delta,\mu_\alpha}(\alpha x)
=\frac2\alpha\operatorname{PV}\int_{-1}^1
\frac{r_\alpha(y)}{x-y}\,dy
+\int_{-1}^1A_\delta\bigl(\alpha(x-y)\bigr)r_\alpha(y)\,dy.
\tag{22}
$$

For a function $r$ vanishing at both endpoints,

$$
\operatorname{PV}\int_{-1}^1\frac{r(y)}{x-y}\,dy
=\int_{-1}^1\frac{r(y)-r(x)}{x-y}\,dy
+r(x)\log\frac{1+x}{1-x}.
\tag{23}
$$

The first term is bounded by its Hölder seminorm times the integrable kernel $|x-y|^{\kappa-1}$. The second is uniformly bounded because $r(x)=O((1-|x|)^\kappa)$ at the endpoints. The endpoint values in (23) are interpreted by their finite limits. Thus the Cauchy trace is a bounded map from this $C^\kappa$ space to $C^0[-1,1]$.

Combining (18), (22), and (23) gives the quantitative estimate

$$
\boxed{
\sup_{|x|\le1}
\left|B_{\delta,\mu_\alpha}(\alpha x)
-B_{\delta,T}(x)\right|
\le C_\kappa\left[
\|r_\alpha-T\|_{C^\kappa(\mathbb R)}
+|\alpha-1|
\right],
}
\tag{24}
$$

uniformly in $0\le\delta\le\beta/4$ for $\alpha$ sufficiently close to $1$. All the original $\delta_N$, $N\ge2$, are included. The limiting trace is continuous: its only nonanalytic part is the triangular Cauchy transform

$$
2\operatorname{PV}J(x),\qquad
J(z)=(z+1)\log(z+1)-2z\log z+(z-1)\log(z-1),
$$

which has $x\log|x|$ behavior at its three branch locations, and hence belongs to every fixed $C^\kappa$ class with $\kappa<1$.

To express (24) in the logarithmic variable of the endpoint functional, put

$$
f_{\alpha,\delta}(u)
=B_{\delta,\mu_\alpha}\!\left(\frac{u}{2\pi i}\right).
$$

Its trace is odd and satisfies the hypotheses of (16). With the certified scalar

$$
\mathcal M_\delta=\int_0^1B_{\delta,T}(x)\,dx
$$

from the folded-response note, the conclusion is

$$
\boxed{
\Pi_a[f_{\alpha,\delta}]
=-2\mathcal M_\delta+
O_{c,\kappa}\!\left(
\|r_\alpha-T\|_{C^\kappa(\mathbb R)}
+|\alpha-1|
\right).
}
\tag{25}
$$

The error is uniform on the original regulator sequence. In particular, the scalar projection entering a free-endpoint equation is retained under the explicit density hypothesis (20), even though the force does not extend holomorphically across a fixed neighborhood of the collapsing cut.

## Remaining requirement

The odd-trace functional and its sector estimate supply the endpoint projection limit. To use it for the actual physical branch, one must still prove that the branch exists arbitrarily close to the triangle, approaches inside a fixed sector, and has sufficient trace convergence. Hölder convergence in (20) is one concrete sufficient route; it may be weakened if a direct weighted-force estimate for (4) is available. The result does not replace the free-endpoint compatibility equation, its affine-source response, a finite-rank connection estimate, or signed noncancellation.
