# Uniform signed pressure at the scalar boundary

Date: 2026-10-28. Fifth analytic batch. Status: an explicit counterexample test, a complete quantitative phase-completion theorem, and identified signed-estimate obligations. Uniform zero pressure at a transverse radius above \(e^{-\pi/2}\) has not been proved or refuted. The full entry and current report were reread. No numerical scan or independent review was performed.

## Direct test

Fix \(\tau>0\), put \(n=N^2\), and define the actual signed-index supremum

\[
M_N(t)=\sup_{\boldsymbol\theta\in\mathbb T^4}
\left|I_N(r_Ne^{i\theta_x},te^{i\theta_u},
te^{i\theta_v},te^{i\theta_p})\right|,
\qquad r_N=e^{-\tau/n},\qquad q=xuv/p.
\tag{1}
\]

This supremum is taken after the complete gauge integral. It is not the total variation of its integrand. A sufficient new result would be

\[
\limsup_N n^{-1}\log(1+M_N(t))=0
\quad\text{at one fixed }t>e^{-\pi/2}.
\tag{2}
\]

Such a theorem would refute the universal coefficient-entropy equality at a fixed scalar-dressed charge. The [exact geometric and coefficient transfer](scalar-uniformity-lower.md) makes the test concrete at \(t=1/4\):

\[
\alpha_0=\left(1,\frac{33}{125},\frac{33}{125},0\right),
\qquad
\widehat s_{\mathrm{dress}}(\alpha_0)
=\frac{\pi\sqrt{143}}{50},
\]
\[
\widehat s_{\mathrm{dress}}(\alpha_0)
-\frac{66}{125}\log4>\frac{203}{25000}.
\tag{3}
\]

The point is strictly inside the scalar-dressed domain. Its maximizing core is

\[
\left(\frac{71}{100},\frac{11}{100},\frac{11}{100},
\frac{77}{500},\frac{77}{500}\right),
\]

with positive first-electric dressing \(17/125\). The inherited index lower theorem does not reach this small-charge point.

In fact, (2) is stronger than necessary. If the actual full-phase upper pressure at \(t=1/4\) were strictly below \(203/25000\), the original Cauchy formula would give

\[
s_+(\alpha_0)
\le\frac{66}{125}\log4
+\limsup_N n^{-1}\log(1+M_N(1/4))
<\widehat s_{\mathrm{dress}}(\alpha_0).
\tag{4}
\]

Thus the fifth-batch task is an evaluated complete signed pressure bound, rather than another exclusion of a small piece of the old benchmark remainder.

## Quantitative completion of a good phase set

There is now a rigorous way to fill a small uncontrolled scalar set. Let

\[
P_N=D_N(x)I_N,
\qquad D_N(x)=\prod_{j=2}^{N}(1-x^j).
\]

The completed string-current norm gives

\[
\|P_N\|_{1,t}\le2^{N-1}N!\exp[(2n+2)G(t)],
\quad
G(t)=\sum_{m\ge1}
\frac{4t^m+2t^{2m}}{m(1-t^m)^2}.
\]

The full transverse component of degree \(H\) is a scalar polynomial with

\[
0\le\deg_x[P_N]_H\le(N+1)H.
\tag{5}
\]

The upper bound follows from the source endpoint support and the nonnegative marked determinant height. The cancellation of negative scalar powers uses the complete sum of string partitions. Consequently, with

\[
c=\frac14\log(1/t),\qquad R_N=e^{c/N},
\]

the normalized full index is holomorphic on \(|x|\le R_N\) and obeys the uniform entire-transverse bound

\[
\sup_{|x|\le R_N,\ |u|=|v|=|p|=t}
\log(1+|P_N|)
\le nA_N,
\qquad A_N=2G(\sqrt t)+O_t(\log N/N).
\tag{6}
\]

Only \(P_N\) is analytically continued through scalar roots. On the original circle \(|x|=r_N\), both \(D_N\) and its inverse have logarithm \(O_\tau(N\log N)\), uniformly in phase.

Suppose an actual signed bound holds on a measurable scalar set \(G_N\), uniformly over the **whole** transverse phase torus:

\[
\sup_{\theta_x\in G_N,\ \boldsymbol\theta_\perp}
n^{-1}\log(1+|I_N|)\le\epsilon_N,
\qquad \mu_N=|\mathbb T\setminus G_N|.
\tag{7}
\]

The [complete Poisson and annulus argument](scalar-uniformity-cover.md) proves

\[
\boxed{
n^{-1}\log(1+M_N(t))
\le\epsilon_N+O_\tau(\log N/N)
+2A_N\sqrt{\frac{3N\mu_N}{2\pi c}}.}
\tag{8}
\]

It first averages the subharmonic function \(\log(1+|P_N|)\) to a slightly smaller scalar circle, then interpolates back to \(r_N\) using the exterior analytic disk. No bound on a signed truncated source is inferred from pointwise integrand closeness.

In particular,

\[
\boxed{\epsilon_N\to0,\qquad \mu_N=o(1/N)
\quad\Longrightarrow\quad\text{(2)}.}
\tag{9}
\]

The exceptional set need not have exponentially small measure. Conversely, the analytic-growth assumptions alone do not allow a general \(O(1/N)\) exceptional set to be filled at zero cost; the companion note gives an explicit holomorphic moving-peak example at that scale.

At \(t=1/4\), the current norm gives \(A_t<23\) and \(c>1/4\). A concrete sufficient certificate for the counterexample (3) is therefore

\[
\limsup_N\epsilon_N\le10^{-3},
\qquad \limsup_N N\mu_N\le10^{-8}.
\tag{10}
\]

Indeed (8) then gives pressure below

\[
10^{-3}+46\sqrt{2\cdot10^{-8}}
<\frac{79}{10000}<\frac{203}{25000}.
\]

No full-transverse signed good-set estimate satisfying (10) has yet been established. Equations (8)–(10) specify the quantitative input that would actually settle the original proposition negatively.

## Finite root and Diophantine cover

The logarithmic mode scale can be used without requiring a Diophantine condition at every Adams index. Define

\[
\mathcal D_{\le M}(\gamma,s)
=\{\theta:|\sin(m\theta/2)|\ge\gamma m^{-s},\ 1\le m\le M\},
\qquad s>1.
\]

Its complement is contained in the explicit finite root family

\[
\bigcup_{\substack{1\le q\le M\\(a,q)=1}}
\left\{\left|\theta-\frac{2\pi a}{q}\right|_{\mathbb T}
\le\frac{\pi\gamma}{q^{s+1}}\right\}.
\tag{11}
\]

The root at one is included. Reducing the nearest fraction \(a/m\) proves the cover, and there are only \(O(M^2)\) centers.

The exact covariance theorem in [biorthogonal-projection.md](biorthogonal-projection.md) retains every mode above

\[
M_N=\left\lceil\frac{4\log N}{|\log t|}\right\rceil
\]

inside its operator, with a complete tail allowance \(nT_{M_N}\to0\). Its finite covariance cost is at most \(2^{M_N}\), already subquadratic. Thus only the head ratios

\[
b_{m,N}=\frac{|g_m|}{1-\operatorname{Re}x^m},
\qquad 1\le m\le M_N,
\tag{12}
\]

must be controlled. A sufficient exact criterion on a proposed good set is

\[
b_{m,N}<1,
\qquad
\sup\sum_{m\le M_N}-\log(1-b_{m,N})=o(n).
\tag{13}
\]

Together with actual signed bounds on every root arc in (11), uniformly through denominator \(M_N\) and on the full transverse torus, this gives an exact finite cover of all phases. There is no remaining arithmetic high-denominator set in that finite-head version.

Alternatively, an all-mode Diophantine set with constant \(\gamma_N\), patched only through denominator \(Q_N\), leaves angular measure at most

\[
\mu_N\le\frac{2\pi\gamma_N}{s-1}Q_N^{1-s}.
\tag{14}
\]

The measure-completion theorem then applies if \(N\gamma_NQ_N^{1-s}\to0\) and the signed bounds remain uniform on these rank-dependent sets. The companion note gives explicit admissible parameter scalings and the corresponding growth requirements on a hypothetical root theorem.

Neither (11) nor (14) makes the physical activities in (12) small. The missing step is a signed bound on the low-mode regions where those activities exceed one, not simply a better count of rational phases.

## Exact threshold for a real-energy root comparison

The physical balance relation gives a useful exact diagnostic. At a scalar boundary mode with phase \(0<\phi\le\pi\), set \(s=t^m\), and allow all four transverse phase variables at modulus \(s\), subject to \(pq=e^{i\phi}uv\). Then

\[
\boxed{
\operatorname{Re}(f_m-1)\le0\text{ for every transverse phase}
\quad\Longleftrightarrow\quad
s\le\tan(\phi/8).}
\tag{15}
\]

This is a statement about the real mode energy, not an equality for the signed pressure.

Here is the exact calculation. Put \(h=\phi/2\), and write

\[
u=se^{i(S+D)},\quad v=se^{i(S-D)},\quad
p=se^{i(S+h+E)},\quad q=se^{i(S+h-E)}.
\]

Let \(A=1+s^2\), \(B=1-s^2\), and

\[
\mathcal D=A\cos(S+h)-2s\cos E-iB\sin(S+h).
\]

Direct factorization gives

\[
\operatorname{Re}(f_m-1)
=-\frac{2B\sin h}{|\mathcal D|^2}
\left[A\sin h-2s\cos D\sin(S+h)+2s\cos E\sin S\right].
\tag{16}
\]

For fixed \(h\), the minimum bracket over all physical phases is

\[
A\sin h-4s\cos(h/2)
=2\cos(h/2)\left[(1+s^2)\sin(h/2)-2s\right].
\]

The equality follows from
\(\max_S(|\sin(S+h)|+|\sin S|)=2\cos(h/2)\), attained at \(S=\pi/2-h/2\), with \(\cos D=1\), \(\cos E=-1\). Since \(0<s<1\), the sign condition is equivalent to \(s\le\tan(h/4)\), proving (15).

Consequently, at \(t=1/4\), the entire transverse torus has zero index upper pressure at the scalar phases \(1,-1,e^{\pm2\pi i/3}\), and uniformly on any shrinking arc about each of these roots. The unit root follows directly from \(g_m=(1-r_N^m)h_m\); the negative root uses \(t<\tan(\pi/8)=\sqrt2-1\), and the cubic roots use

\[
t<\tan(\pi/12)=2-\sqrt3.
\tag{17}
\]

To make the last implication uniform, retain a fixed head of \(M\) modes. At the root its boundary real energy is nonpositive by (15). Moving the scalar phase by \(\delta\) changes the head's summed positive energy by at most \(M L_t\delta\), where \(L_t=((1+t)/(1-t))^3\). The complete remaining positive tail is bounded by

\[
T_M(t)=\sum_{m>M}\frac{\Psi(t^m)}m,
\qquad \Psi(s)=\frac{8s^2(1+s^2)}{(1-s^2)^2},
\]

and tends to zero as \(M\to\infty\). The regulated radial error in the fixed head is \(O(M/n)\); the full Haar and singlet cost is \(O(N\log N)\). Thus

\[
\limsup_N\sup_{\text{root arc }\delta,\ \boldsymbol\theta_\perp}
n^{-1}\log(1+|I_N|)
\le\inf_{M\ge1}\{M L_t\delta+T_M(t)\},
\tag{18}
\]

which tends to zero with \(\delta\). Every scalar and regular mode remains present in this bound.

Already the quarter roots require a different signed mechanism at the desired radii. Their first-mode real-energy threshold is

\[
t\le\tan(\pi/16)<\frac15<e^{-\pi/2}.
\tag{19}
\]

These comparisons also admit elementary strict certificates: \(\arctan(1/5)>74/375>11/56>\pi/16\), while the first four positive terms of the \(\operatorname{arctanh}\) series for \(\log5\) exceed \(8/5>\pi/2\).

For every target radius above \(e^{-\pi/2}\), take \(x=i\),
\(u=v=te^{3\pi i/8}\), \(p=q=te^{-3\pi i/8}\). These are balanced physical phases and the bracket in (16) is negative, so the first real mode energy is positive. This defeats a global nonpositive-energy proof, but does not establish a positive signed pressure.

## Why absolute activities do not settle the test

There is an explicit threshold obstruction to the existing absolute-occupation criterion, even at the positive scalar regulator. Take

\[
x=r_N,\qquad u=v=-t,\qquad p=t,\qquad q=r_Nt.
\]

Then

\[
h_1\longrightarrow-\frac{4t}{(1-t)^2},
\qquad
\frac{|g_1|}{1-r_N}=|h_1|.
\tag{20}
\]

The ratio exceeds one whenever \(t>3-2\sqrt2\). This threshold is below \(1/5\), hence below every radius in the proposed regime. The actual real activity is negative, so this is not deconfinement; it is a failure of replacing the signed source by its absolute occupation weights.

At \(t=1/4\), there is a second exact example at the negative scalar root:

\[
x=-1,\quad u=v=i/4,\quad p=q=1/4,
\quad K_1=5/3-8i/9,
\quad h_1=-2/3+8i/9,
\]
\[
\frac{|g_1|}{1-\operatorname{Re}x}=|h_1|=10/9>1.
\tag{21}
\]

This failure persists in an open physical phase neighborhood, although the exact antipodal signed pressure is subquadratic. Shrinking arithmetic root patches therefore cannot by themselves repair (12) on the whole transverse torus at this radius.

There is favorable real-part information that a new representation could retain. For every \(t<\sin(\pi/8)\),

\[
|\arg K_m|\le4\arcsin(t^m)<\pi/2,
\qquad \operatorname{Re}K_m>0
\]

uniformly in all phases. At \(t=1/4\), a concrete bound is

\[
\operatorname{Re}K_m\ge
\left(\frac35\right)^2\cos(4\arcsin(1/4))
=\frac{153}{800}.
\tag{22}
\]

The source therefore has \(\operatorname{Re}h_m<1\) uniformly, even where \(|h_m|>1\). A root-graded or accretive trace estimate that genuinely uses this sign could be relevant. No such complete uniform theorem follows merely from (22); the earlier simultaneous positive-normal-metric construction is obstructed.

## Actual signed obstruction and remaining gap

The existing original coefficient lower bounds do rule out (2) when \(t\) is sufficiently close to one. This is an actual signed obstruction, independent of a modulus saddle. For any valid high-density onset parameter \(s_0\), [scalar-uniformity-lower.md](scalar-uniformity-lower.md) proves positive torus-sup pressure whenever

\[
-\log t<\frac\pi{2s_0}\sqrt{\frac{3s_0-1}{s_0+1}}.
\tag{23}
\]

The imported theorem only guarantees sufficiently large \(s_0\), without an explicit numerical endpoint. It cannot be extrapolated to \(s\downarrow1\), which would be needed to obstruct every \(t>e^{-\pi/2}\). Thus it neither establishes nor excludes the test at \(t=1/4\).

The present root and Diophantine statements do not yet satisfy the full-transverse hypotheses of (8), (11), or (13) at a target radius. Qualitative fixed-root and fixed-Diophantine bounds are insufficient: the companion cover note constructs analytic moving peaks that obey those qualitative bounds and the same coarse scalar growth scale but retain positive uniform pressure.

The continuation is now specific. Prove an actual signed good-set estimate satisfying (10), or a complete finite-head/root cover at one fixed radius above \(e^{-\pi/2}\). The logarithmic cutoff makes the remaining arithmetic catalog finite; the analytic disk fills sufficiently small exceptional sets. Neither substitutes for signed control of the low modes and their root neighborhoods. No counterexample or uniform zero-pressure theorem is claimed at this stage.
