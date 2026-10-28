# Global analytic phase cover at the benchmark

Date: 2026-10-28. Status: a proved analytic reduction of the exact signed coefficient integral, awaiting independent review. The universal entropy equality remains unresolved. No numerical scan, saddle selection, or common-moment optimization is used.

## Result

Write the physical fugacities as \((x,u,v,p)\), with \(q=xuv/p\), and put \(n=N^2\), \(r_N=e^{-\tau/n}\), \(\tau>0\). At the benchmark

\[
\alpha_*=(5,3,3,0),\qquad S_* =\pi\sqrt{15}/2,
\]

all possible contributions at the proposed exponential rate are confined to an explicit fixed region of the four-dimensional phase torus. Use the radius \(|u|=|v|=|p|=1/2\) outside the scalar antipodal arc and the radius \(2/5\) inside it; the exact justification for this mixed contour appears below. On the first radius, write

\[
X=e^{i\theta},\quad U=e^{ia},\quad V=e^{ib},\quad P=e^{ic},
\qquad Q=XUV/P,
\]
\[
\mathcal E_1(X,U,V,P)
=\operatorname{Re}\left[
(X-1)\frac{(2-U)(2-V)}{(2-P)(2-Q)}\right].
\tag{1}
\]

This is the scalar-boundary value of the first Haar-shifted mode energy, with the physical balance relation retained. The surviving region is

\[
\boxed{
\mathcal R=\left\{
\operatorname{dist}(\theta,\pi+2\pi\mathbb Z)>\frac1{100},
\quad \mathcal E_1>\frac32
\right\}.}
\tag{2}
\]

It automatically satisfies \(\operatorname{dist}(\theta,2\pi\mathbb Z)>1/6\). Thus it is separated from both real scalar phases, with every transverse phase still treated explicitly.

Let \(d_N^{\mathrm{rem}}(a)\) be the exact Cauchy integral restricted to (2) on the mixed contour, and put \(d_N^{\mathrm{exc}}=c_N-d_N^{\mathrm{rem}}\). The discarded array satisfies

\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_N\frac1n
\log\left(1+\sum_{a\in W_{N,\epsilon}(\alpha_*)}
|d_N^{\mathrm{exc}}(a)|\right)
\le E_*<S_*,}
\tag{3}
\]
\[
E_*=
\max\left\{
6\log2+\frac32+T_0,
\quad 6\log(5/2)+\frac9{20}
\right\},
\qquad
T_0=\frac{68}{225}+\frac{2080}{35721}<\frac38.
\tag{4}
\]

Consequently the original assertion at \(\alpha_*\) holds if and only if both local rates of the remaining array in (2) equal \(S_*\). No lower bound for either array is assumed. The same implication holds in an open charge neighborhood of \(\alpha_*\), by the strict gap and the established continuity of the gravitational comparison.

Equation (2) is a global cover statement: a sector with small or nonpositive first-mode energy cannot attain the proposed rate through higher modes alone. It does not assert that any retained sector contributes without cancellation.

## Quotient geometry

The following elementary bound is useful beyond this particular contour. For \(0<s\le1/\sqrt2\), suppose

\[
|u|,|v|,|p|,|q|\le s,
\qquad K=\frac{(1-u)(1-v)}{(1-p)(1-q)}.
\]

Then

\[
\boxed{|K|-\operatorname{Re}K
\le \Psi(s):=\frac{8s^2(1+s^2)}{(1-s^2)^2}.}
\tag{5}
\]

To prove this, first characterize the quotient domain

\[
\mathcal Q_s=
\left\{\frac{1-u}{1-p}:|u|,|p|\le s\right\}
=\{z:|1-z|\le s(1+|z|)\}.
\tag{6}
\]

Necessity follows from \(1-z=u-zp\). Conversely, for a nonzero \(z\) satisfying the right inequality, take

\[
u=\frac{1-z}{1+|z|},\qquad
p=-\frac{|z|}{z}\frac{1-z}{1+|z|}.
\]

Both moduli are at most \(s\), and \(u-zp=1-z\). The domain does not contain zero because \(s<1\).

In principal logarithmic polar coordinates \(z=e^{L+i\varphi}\), (6) is

\[
(1-s^2)\cosh L-\cos\varphi\le s^2,
\qquad |\varphi|\le2\arcsin s\le\pi/2.
\tag{7}
\]

The left side is convex in \((L,\varphi)\) on this strip. The midpoint of two such logarithms therefore belongs to the same domain. Factoring \(K\) into two quotients shows that a square root \(w\) of \(K\) belongs to \(\mathcal Q_s\); the sum of the two quotient arguments has modulus at most \(\pi\), so no additional branch choice changes this conclusion.

Every \(z\in\mathcal Q_s\) satisfies

\[
|\operatorname{Im}z|
\le\frac{2s\sqrt{1+s^2}}{1-s^2}.
\tag{8}
\]

Indeed, write \(z=(1-u)a\), \(a=(1-p)^{-1}\). The latter inverse lies in the disk

\[
a=\frac{1+s\omega}{1-s^2},\qquad |\omega|\le1.
\]

If \(\omega=A+iB\), then

\[
|\operatorname{Im}z|
\le |\operatorname{Im}a|+s|a|
=\frac{s}{1-s^2}\bigl(|B|+|1+s\omega|\bigr),
\]
\[
\begin{aligned}
\bigl(|B|+|1+s\omega|\bigr)^2
&\le2\bigl(B^2+1+2sA+s^2(A^2+B^2)\bigr)\\
&\le4+2s^2+4sA-2A^2\\
&=4(1+s^2)-2(A-s)^2.
\end{aligned}
\]

This proves (8). Finally \(K=w^2\) gives

\[
|K|-\operatorname{Re}K=2(\operatorname{Im}w)^2,
\]

which proves (5). The bound uses one actual quotient domain; it does not choose a different physical phase for each mode.

## Higher-mode control

The exact mode factorization is

\[
f_m-1=(x^m-1)K_m,
\qquad
K_m=\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{9}
\]

For every \(|x|\le1\),

\[
[\operatorname{Re}(f_m-1)]_+
\le |K_m|-\operatorname{Re}K_m.
\tag{10}
\]

On the physical torus with \(|u|=|v|=|p|=1/2\) and \(|q|=r_N/2\), all four arguments of \(K_m\) have modulus at most \(2^{-m}\). Applying (5) gives

\[
\sum_{m\ge2}\frac{[\operatorname{Re}(f_m-1)]_+}{m}
\le T_0<\frac38,
\tag{11}
\]

uniformly in rank and all four physical phases. For completeness, the \(m=2\) term is at most

\[
\frac12\Psi(1/4)=\frac{68}{225}.
\]

For \(m\ge3\), the factor \(8(1+s^2)/(1-s^2)^2\) is increasing in \(s\), so

\[
\sum_{m\ge3}\frac{\Psi(2^{-m})}{m}
\le\frac{33280}{3969}
\sum_{m\ge3}\frac{4^{-m}}m
\le\frac{33280}{3969}\frac1{144}
=\frac{2080}{35721}.
\]

The last term is less than \(3/50\), and hence

\[
T_0<\frac{68}{225}+\frac3{50}
=\frac{163}{450}<\frac38.
\]

This retains the whole scalar tail and the whole regular source. It is an upper bound for actual phase sectors, not an equality between a truncated and a signed integral.

## Complete index estimate

The finite-rank Haar estimate from [real-phase-exclusion.md](real-phase-exclusion.md), with its additive error term, gives uniformly in all phases

\[
\log|\mathcal I_N|
\le n\sum_{m\ge1}\frac{[\operatorname{Re}(f_m-1)]_+}{m}
+O_{t,\tau}(N\log(N+1)).
\tag{12}
\]

To recall why it applies even at the approaching scalar radius, smooth the Weyl Vandermonde by \(r_N\). The resulting energy uses \([\operatorname{Re}f_m-r_N^m]_+\). Since \(f_m=x^m+g_m\), \(\operatorname{Re}x^m\le r_N^m\), and \(|g_m|\le2D(t)t^m\),

\[
[\operatorname{Re}f_m-r_N^m]_+
\le[\operatorname{Re}(f_m-1)]_+
+\min\{1-r_N^m,2D(t)t^m\},
\qquad D(t)=\frac6{(1-t)^2}.
\tag{13}
\]

The sum of the added terms, multiplied by \(n/m\), is \(O(\log N)\), by splitting at \(\lceil\log n/|\log t|\rceil\). The Weyl prefactor and the full SU singlet subtraction have logarithm \(O(N\log(N+1))\). This proves (12) without a large-rank saddle assertion.

The boundary energy in (1) approximates the actual first mode uniformly. With the phase variables fixed, put

\[
F(r)=(rX-1)\frac{(1-u)(1-v)}{(1-p)(1-rq_0)},
\qquad q_0=\tfrac12Q.
\]

Then

\[
F'(r)=\frac{(1-u)(1-v)}{1-p}
\frac{X-q_0}{(1-rq_0)^2},
\qquad |F'(r)|\le27
\quad(0\le r\le1).
\tag{14}
\]

Consequently

\[
\bigl|\operatorname{Re}(f_1-1)-\mathcal E_1\bigr|
\le27(1-r_N)\le\frac{27\tau}{n}.
\]

Combining (11)–(14) proves the global sector bound

\[
\boxed{
\log|\mathcal I_N|
\le n\left([\mathcal E_1]_++T_0\right)
+O_\tau(N\log(N+1)).}
\tag{15}
\]

Thus the entire four-dimensional region \(\mathcal E_1\le3/2\) has raw upper pressure at most \(3/2+T_0<15/8\).

## Physical phase restriction

The surviving inequality can be written without a quotient. Put

\[
\mathcal P(X,U,V,P)
=2\operatorname{Re}\left[
(X-1)(2-U)(2-V)(2-\overline P)(2-\overline Q)
\right]
-3|(2-P)(2-Q)|^2,
\quad Q=XUV\overline P.
\tag{16}
\]

All denominator factors in (1) are nonzero. Therefore

\[
\mathcal E_1>3/2\quad\Longleftrightarrow\quad\mathcal P>0.
\tag{17}
\]

This gives an explicit finite real-algebraic inequality on the circle variables, with no optimized phase parameters. Together with the scalar arc restriction, it defines finitely many semialgebraic phase components. It is invariant under complex conjugation and under interchange of \(U,V\). Neither the number of components nor their individual signed pressures is needed for (3).

The full unit scalar arc is excluded immediately:

\[
\mathcal E_1
\le |X-1|\,|K_1|
\le18|\sin(\theta/2)|
\le9|\theta|.
\tag{18}
\]

Hence \(|\theta|\le1/6\) implies \(\mathcal E_1\le3/2\), regardless of the transverse phases.

Physical balance gives a second, less immediate full-transverse exclusion on this same \(t=1/2\) torus. At \(X=-1\),

\[
\boxed{\mathcal E_1\le4/3.}
\tag{19}
\]

Here is a direct proof. Write \(u=\tfrac12e^{i(S+D)}\), \(v=\tfrac12e^{i(S-D)}\), \(p=\tfrac12e^{i(S+\pi/2+E)}\), \(q=\tfrac12e^{i(S+\pi/2-E)}\). This parametrization preserves \(pq=-uv\). Set \(T=S+\pi/2\), \(z=|\cos T|\), \(y=|\sin T|=\sqrt{1-z^2}\). Maximizing the numerator over \(\cos D\), and absorbing the sign of \(\cos T\) into a variable \(e\in[-1,1]\), gives

\[
\mathcal E_1\le\frac32\frac{\mathcal N}{\mathcal D},
\qquad
\mathcal N=y+ez-\frac54,
\quad
\mathcal D=\left(\frac54z-e\right)^2+\frac9{16}y^2>0.
\tag{20}
\]

We claim \(\mathcal D-(9/8)\mathcal N\ge0\). Its exact expression is

\[
e^2-\frac{29}{8}ez+z^2-\frac98y+\frac{63}{32}.
\]

For \(0\le z\le16/29\), minimize in \(e\) at \(e=29z/16\); the result is

\[
\frac9{256}(5y+1)(13y-9)>0,
\]

because \(y\ge\sqrt{585}/29>9/13\). For \(z\ge16/29\), the minimum occurs at \(e=1\), and equals

\[
z^2-\frac{29}{8}z-\frac98y+\frac{95}{32}.
\]

On \(16/29\le z\le7/8\), use \(4z+3y\le5\) to bound this below by

\[
(z-7/8)(z-5/4)\ge0.
\]

On \(7/8\le z\le1\), use \(12z+5y\le13\) to bound it below by

\[
(z-1/20)(z-7/8)\ge0.
\]

This proves the claim, and (19) follows from (20). Along the physical scalar phase, with \(u,v,p\) fixed,

\[
\frac{d}{d\theta}\bigl[(X-1)K_1\bigr]
=iK_1\frac{X-q}{1-q},
\qquad
\left|\frac{d\mathcal E_1}{d\theta}\right|\le27.
\tag{21}
\]

Therefore even without a mixed contour, the entire scalar arc

\[
\operatorname{dist}(\theta,\pi+2\pi\mathbb Z)\le\frac1{162}
\]

lies in \(\mathcal E_1\le3/2\). This extends the real-corner box result to a full three-dimensional transverse torus.

The surviving region is nonempty. For example, take

\[
x=-i,\quad u=v=-\frac i2,
\quad p=q=\frac12e^{i\pi/4}.
\]

Physical balance holds, and direct substitution gives

\[
\mathcal E_1=
\frac{12\sqrt2-3}{33-20\sqrt2}>\frac32.
\tag{22}
\]

The inequality follows from \(\sqrt2>5/4\), and the denominator is positive. This point and its conjugate have open retained neighborhoods. No claim about their signed asymptotics is implied.

## Mixed contour

A phase-dependent transverse radius is legitimate here when the complete transverse torus is taken first. For every fixed \(|x|=r_N\), define the transverse coefficient by

\[
C_{N,a_2,a_3,a_4}(x)
=\frac1{(2\pi i)^3}
\int_{|u|=|v|=|p|=t}
\mathcal I_N(x,u,v,p)
u^{-a_2}v^{-a_3}p^{-a_4}
\frac{du}{u}\frac{dv}{v}\frac{dp}{p}.
\tag{23}
\]

For every \(0<t<1\), the physical chamber is respected: \(|q|=r_Nt<1\). Changing the three radii together stays in that chamber, so the complete integral (23) is independent of \(t\). In the outer scalar Cauchy integral, one may therefore choose a different radius \(t(\theta)\) at every scalar phase, even piecewise constantly. This is an equality of the complete inner coefficients; there is no omitted radial sidewall.

The construction does not justify independently changing the radius of a restricted transverse phase patch. Such a patch is used only after the complete mixed representation has been fixed.

The [full antipodal-arc estimate](inserted-head.md) proves at \(t=2/5\), with every transverse phase included,

\[
\limsup_N\frac1n\log\sup_{\operatorname{dist}(\theta,\pi+2\pi\mathbb Z)\le1/100}
|\mathcal I_N|<\frac9{20}.
\tag{24}
\]

It applies to the full exact source and all ranks. Choose \(t(\theta)=2/5\) on this arc and \(t(\theta)=1/2\) elsewhere. Equation (24) discards the whole antipodal fiber, while (15) discards \(\mathcal E_1\le3/2\) on its complement. Their remaining union is exactly (2). This widens the direct antipodal exclusion \(1/162\) to \(1/100\).

## Coefficient transfer

Put \(H(\alpha)=\alpha_2+\alpha_3+\alpha_4\). On a patch with transverse radius \(t=e^{-\beta}\), the inverse monomial weight has modulus

\[
\exp\left\{\tau a_1/n+\beta(a_2+a_3+a_4)\right\}.
\]

The scalar factor has bounded logarithm on every fixed intensive window, and a window contains only polynomially many lattice points. Equations (15), (23), and (24), followed by the triangle inequality, give

\[
\lim_{\epsilon\downarrow0}\limsup_N\frac1n
\log\left(1+\sum_{a\in W_{N,\epsilon}(\alpha)}
|d_N^{\mathrm{exc}}(a)|\right)
\le\max\{0,E(\alpha)\},
\tag{25}
\]
\[
E(\alpha)=
\max\left\{
(\log2)H(\alpha)+\frac32+T_0,
\quad (\log(5/2))H(\alpha)+\frac9{20}
\right\}.
\]

At the benchmark, this is (3)–(4). The separation needs only elementary rational bounds:

\[
6\log2+\frac32+T_0
<\frac{21}{5}+\frac{15}{8}
=\frac{243}{40},
\]
\[
6\log(5/2)+\frac9{20}
<\frac{11}{2}+\frac9{20}
=\frac{119}{20},
\]
\[
S_*>
\frac12\frac{157}{50}\frac{387}{100}
=\frac{60759}{10000}
>\frac{243}{40}.
\tag{26}
\]

Here \(\log2<7/10\), \(\log(5/2)<11/12\), \(\pi>157/50\), and \(\sqrt{15}>387/100\). The second logarithmic inequality is explicitly certified in the antipodal note by a finite exponential Taylor sum.

Let \(s_\pm^{\mathrm{rem}}\) denote the original local-rate definitions with \(c_N\) replaced by \(d_N^{\mathrm{rem}}\). The exact decomposition and its two triangle inequalities imply the clipped identity

\[
\boxed{
\max\{E_*,s_\pm(\alpha_*)\}
=\max\{E_*,s_\pm^{\mathrm{rem}}(\alpha_*)\}.}
\tag{27}
\]

Indeed, the two added-one window sums differ by at most the discarded absolute sum. If one rate is strictly above the error ceiling, the other has the same upper or lower rate; below that ceiling the clipped identity is automatic. This proves the decision equivalence stated after (4), including the lower rank limit and all integer ranks.

Completing the square also controls the entire four-charge Gaussian norm of the discarded array:

\[
\limsup_N\frac1n\log\|d_N^{\mathrm{exc}}\|_{\kappa,\alpha}
\le\max\left\{
(\log2)H(\alpha)+\frac32+T_0+\frac{3(\log2)^2}{4\kappa},
\quad
(\log(5/2))H(\alpha)+\frac9{20}
+\frac{3(\log(5/2))^2}{4\kappa}
\right\}.
\tag{28}
\]

No support assumption on the restricted arrays is needed. For sufficiently large fixed \(\kappa\), the benchmark bound remains strictly below \(S_*\), and the exact Gaussian formulation in [four-charge-localization.md](four-charge-localization.md) may be restricted to the same remaining array at its target pressure.

## Finite analytic refinement

The first-mode cover is the simplest member of an analytic hierarchy. For any fixed \(t<1\), choose \(J\) so that \(t^{J+1}\le1/\sqrt2\), and define the boundary head

\[
H_{J,t}(\boldsymbol\varphi)
=\sum_{m=1}^{J}\frac{[\mathcal E_{m,t}(\boldsymbol\varphi)]_+}{m},
\qquad
\mathcal E_{m,t}=
\operatorname{Re}[(X^m-1)K_m]\big|_{r=1}.
\]

The complete remaining positive tail is uniformly bounded by

\[
T_J(t)=\sum_{m>J}\frac{\Psi(t^m)}m
\le
\frac{8(1+t^{2J+2})}{(1-t^{2J+2})^2}
\frac{t^{2J+2}}{(J+1)(1-t^2)}.
\tag{29}
\]

For fixed \(J,t\), the regulated head differs from its boundary value by \(O_{J,t,\tau}(1/n)\). Thus a phase set with \(H_{J,t}\le c\) has raw upper pressure at most \(c+T_J(t)\), and its coefficient contribution has upper rate at most

\[
(-\log t)H(\alpha)+c+T_J(t).
\tag{30}
\]

Whenever this is strictly below the proposed entropy, that complete phase set can be removed by the same argument. For rational \(t,c\), each fixed sign choice for the head energies makes its inequality a finite real-algebraic condition after clearing positive denominators. These finitely many sign regions provide an explicit analytic partition, with an exponentially small error as \(J\) grows. No scan is needed to define or certify the partition.

The logarithmic cutoff in [signed-phase.md](signed-phase.md) remains relevant inside every retained region: at finite rank, every positive mode occurs below \(O(\log N)\), and a high unstable mode must occupy its prescribed scalar root neighborhood. Equation (29) adds a rank-independent pressure budget for all such modes. Neither statement permits deleting their signed contribution from the retained integral. It is precisely the signed integral on the retained nonreal phase components, with all these modes present, that remains to be controlled.

The phase cover does not circumvent the pinned common-moment obstruction by optimizing the same failed estimator. It uses small upper bounds only on regions that can actually be removed from the Cauchy cycle. Its explicit nonempty remainder still contains the possible large-modulus contributions and their unresolved cancellation.
