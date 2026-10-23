# Complete normal pressure at the rotated scalar flavor

Date: 2026-10-23. At \(u=iU\), the antipodal odd-mode source has strictly negative real part. The complete antipodal normal-circle theorem therefore extends to the rotated domain without the additional small-source condition used on the real flavor slice. Under the stated small-nome box, the cubic and quartic full-normal bounds also extend, by direct Fourier algebra. These are bounds for the actual completed closed components, with all normal orders, original filters, and Laurent weights.

The rotated projected potentials have a uniform strict gap below the antipodal potential for every \(d\ge3\) in that box. This last comparison is not by itself a bound for every growing-order residue. The previous real-flavor good-root criterion cannot be copied unchanged, because the rotated nonresonant source contains an additional sine term.

## Physical domain and exact coefficient

Fix \(a\ge1\), and take

\[
0<p,q<1,\qquad u=iU,\qquad U>1,\qquad
pU<1,\qquad qU<p^{2a}.
\tag{1}
\]

Keep the original balancing relation \(w=pq/(tu)\), the common annulus after canceling the forced cyclotomic pair, and the exclusion of other simultaneous physical divisors. The radial separation proving the common annulus depends on \(|u|=U\), so it also applies at this quarter-turn.

For a primitive \(d\)-th root \(\omega\), put

\[
t=p^{-a}\lambda,\qquad
\lambda=\omega(1-h)^{1/d},\qquad
m=\lfloor N/d\rfloor,\qquad
J_{N,d,\omega}[B](h)=h^m\mathcal I_N^{\rm cl}(h;B).
\tag{2}
\]

The physical regular factor has the exact expansion from [higher normal pressure](double-scalar-higher-normal-pressure-33.md),

\[
\log U(z;\lambda)
=2a\log u+2\log\lambda+
\sum_{n\ge1}\frac{v_n(\lambda)}n(z^n+z^{-n}),
\tag{3}
\]

\[
v_n(\lambda)
=(1-\lambda^n)\alpha_n+
(1-\lambda^{-n})\beta_n+
\lambda^{-n}A_n-\lambda^nB_n.
\tag{4}
\]

These are the complete gamma and theta coefficients, analytically continued in \(u\). To display their rotated real parts, define

\[
x=p^n,\quad y=q^n,\quad V=U^n,\quad
s=i^n,\quad D=(1-x)(1-y),
\tag{5}
\]

\[
R=\frac{x+y-xy}{D},\qquad
T=\frac{xy}{D},\qquad
E=\frac{1-x-y}{D},
\qquad
P=\frac{\sum_{j=1}^a p^{jn}}{1-q^n},\qquad
Q=\frac{\sum_{j=1}^a(q/p^j)^n}{1-q^n}.
\tag{6}
\]

Then, without discarding any physical factor,

\[
\alpha_n=R(sV-1),\qquad
\beta_n=T+\frac{E}{sV},\qquad
A_n=P\left(1-\frac1{sV}\right),\qquad
B_n=Q(sV-1).
\tag{7}
\]

All five real quantities in (6) are positive when \(p+q<1\); the antipodal calculation below does not require positivity of \(E\).

## Strict antipodal odd-mode sign

Take \(d=2\), \(\omega=-1\), and odd \(n\). Then \(s=\pm i\), so

\[
\operatorname{Re}(\alpha_n+\beta_n)=T-R,\qquad
\operatorname{Re}(A_n-B_n)=P+Q.
\]

Equation (4) therefore gives the exact identity

\[
\boxed{
\operatorname{Re}v_n(-1)
=-\frac{2[x+y-2xy]}{(1-x)(1-y)}
-\frac{\sum_{j=1}^a p^{jn}+\sum_{j=1}^a(q/p^j)^n}{1-q^n}
<0
\qquad(n\ {\rm odd}).
}
\tag{8}
\]

The strict inequality uses \(0<x,y<1\). In particular, the upper condition
\(\operatorname{Re}v_n<1\) in [the complete antipodal Toeplitz bound](double-scalar-complete-antipodal-residue-bound-31.md) is automatic. Common annular decay permits a fixed complex neighborhood of each generic point in (1) on which all odd coefficients remain below a common constant \(\eta<1\).

The even part is the whole rotated polygon potential

\[
2a\log u+2\log(-1)+
2\sum_{2\mid n}\frac{v_n(-1)}n\cos(n\phi)
=\frac12\log K_2(e^{2i\phi}).
\tag{9}
\]

The kernel \(K_2\) is the positive strictly attractive kernel in [rotated contact projection](scalar-rotated-contact-projection-33.md). Its real maximum is at coincident polygon anchors and persists on a small fixed complex neighborhood. Thus every input of the antipodal proof is available: the same one-sided Hall identity, positive Toeplitz absorption, whole even potential, original filter estimate, and exact scalar weight.

Consequently, for even ranks \(N=2m\), with

\[
\sigma_2^{\rm rot}
=\frac14\operatorname{Re}\log K_2(1),
\]

one has on such a complex neighborhood

\[
\boxed{
\sup_{|h|\le1/(16N^2)}
|J_{N,2,-1}[B](h)|
\le
\exp[\sigma_2^{\rm rot}N^2+O(N\log N)].
}
\tag{10}
\]

The insertion \(B\) is one or either original binomial filter with \(K_N=O(N^2)\). For \(|k|\le C N^2\), the actual residue obeys

\[
\boxed{
\left|\operatorname*{Res}_{t=-p^{-a}}
t^{-k}\mathcal I_N^{\rm cl}(t;B)\frac{dt}{t}\right|
\le |p^{-a}|^{-k}
\exp[\sigma_2^{\rm rot}N^2+O(N\log N)].
}
\tag{11}
\]

No extra small-nome inequality is needed for (8)–(11), beyond the common physical annulus and the stated isolated-domain hypotheses.

## Cubic and quartic nonresonant margin

Now impose the rotated small-source box

\[
\mathfrak b_U=
\frac{2[pq+pU+qU+U^{-1}]}{(1-p)(1-q)}<1,
\qquad
\eta=\frac{\mathfrak b_U}{2}<\frac12.
\tag{12}
\]

It implies

\[
U>2,\qquad p<\frac1{16},\qquad q<\frac{p^2}{2}.
\tag{13}
\]

Indeed, \(pU+U^{-1}<1/2\), and its left side is at least \(2\sqrt p\). Define

\[
\delta=\frac{p(1+U^{-1})}{(1-p)(1-q)}<\frac18.
\tag{14}
\]

For use in the exact case split, put

\[
c_n^+=R(V-1)+T+\frac EV,\qquad
c_n^-=-R(V+1)+T-\frac EV,\qquad
\delta_n=\frac PV+QV.
\tag{15}
\]

Under (12),

\[
0<c_n^+\le\eta,\qquad
c_n^-<0,\qquad
0<\delta_n\le\delta,\qquad
RV+\frac EV+\delta_n\le\eta+\delta<\frac58.
\tag{16}
\]

For the bound on \(\delta_n\), use \(qU/p^j<p^j\) and sum the geometric series in \(p^n\). The remaining inequalities follow directly from (6), \(p+q<1\), and the same physical coefficient bound used for the positive real flavor \(U\).

For \(d=4\), the two primitive roots have the following complete nonresonant real coefficients:

| Mode | \(\omega=i\) | \(\omega=-i\) |
|---|---:|---:|
| \(n\) odd | \(c_n^++\delta_n\) | \(c_n^--\delta_n\) |
| \(n\equiv2\pmod4\) | \(2c_n^--(A_n-B_n)\) | \(2c_n^--(A_n-B_n)\) |

In the second row \(A_n-B_n\) is real and positive. Therefore odd modes at \(i\) have real coefficient below \(5/8\), and every other displayed case has negative real coefficient. Since \(1-\operatorname{Re}\omega^n\) equals one or two,

\[
\operatorname{Re}v_n(\omega)
\le\frac58(1-\operatorname{Re}\omega^n)
\qquad(d=4,\ d\nmid n).
\tag{17}
\]

For \(d=3\), every nonresonant phase has cosine \(-1/2\). If \(n\equiv0\pmod4\), the real-flavor formula gives a ratio
\(\operatorname{Re}v_n/(1-\operatorname{Re}\omega^n)\le c_n^+\le\eta\).
If \(n\equiv2\pmod4\), that coefficient is negative. If \(n\) is odd, the first two terms in

\[
\operatorname{Re}v_n(\omega)
=\frac32(T-R)-\frac12(P+Q)
+\sin(\arg\omega^n)\sin(\pi n/2)
\left(RV+\frac EV+\delta_n\right)
\tag{18}
\]

are negative. The last term has modulus at most
\(\frac{\sqrt3}{2}(\eta+\delta)\).
After division by \(3/2\), its ratio is at most
\((\eta+\delta)/\sqrt3<5/8\).
Thus (17) also holds for \(d=3\).

The margin persists on fixed complex parameter neighborhoods for \(d=3,4\). The whole divisible-mode potential has a strict real maximum, as shown next. Therefore the sharp inside Haar bound and analytic-interpolation lemma of higher normal pressure apply unchanged in their logical form:

\[
\boxed{
\sup_{|h|\le cN^{-L-1}}|J_{N,d,\omega}[B](h)|
\le
\exp[\sigma_d^{\rm rot}N^2+O(N^2/\log N)],
\qquad d=3,4.
}
\tag{19}
\]

Their actual scalar Laurent residues have the same upper bound multiplied by \(|p^{-a}|^{-k}\), uniformly for \(|k|\le C N^2\). Every required normal order and either original filter remain included.

## Rotated projected potential for every order

Let \(b_r=A_r-B_r\), with \(u=iU\), and write

\[
x_j=p^j,\qquad y_j=\frac{qU}{p^j}<x_j,\qquad v=U^{-1}.
\]

The exact real coefficient is

\[
\boxed{
\operatorname{Re}b_r
=\sum_{j=1}^a
\frac{x_j^r+v^ry_j^r-
\cos(\pi r/2)(y_j^r+v^rx_j^r)}
{1-q^r}>0.
}
\tag{20}
\]

For \(r\equiv0\pmod4\), the numerator is
\((1-v^r)(x_j^r-y_j^r)\).
For \(r\equiv2\pmod4\), it is
\((1+v^r)(x_j^r+y_j^r)\).
For odd \(r\), it is \(x_j^r+v^ry_j^r\).
Each is strictly positive. Therefore for every fixed \(d\),

\[
\frac1d\operatorname{Re}\log K_d(e^{id\phi})
\le\frac1d\operatorname{Re}\log K_d(1)
=2\sigma_d^{\rm rot},
\tag{21}
\]

\[
\sigma_d^{\rm rot}
=a\log U+\sum_{n\ge1}\frac{\operatorname{Re}b_{dn}}{dn}.
\tag{22}
\]

The maximum is strict modulo the polygon symmetry. If \(d\equiv0\pmod4\), \(u^d=U^d\) and the polygon kernel is the positive real-flavor kernel. If \(d\equiv2\pmod4\), \(u^d=-U^d\) and it is the positive negative-flavor kernel. For odd \(d\), the kernel is generally complex; equation (21) is a real-potential statement and does not itself assert a nonzero highest signed asymptotic.

Under (12), the comparison to the antipodal pressure can be made uniform without assuming monotonicity in \(d\). Equation (20) gives

\[
0<\operatorname{Re}b_r
\le\frac{4p^r}{(1-q^r)(1-p^r)}.
\]

Consequently, for every \(d\ge3\),

\[
0<\sigma_d^{\rm rot}-a\log U
\le
\frac{4p^d}{d(1-q^d)(1-p^d)^2}
\le2p^3\le\frac{p^2}{8}.
\tag{23}
\]

Here the bound by \(2p^3\) uses \(p<1/16\), \(q<1/2\), and \((1-q^3)(1-p^3)^2>2/3\).

The \(r=2,j=1\) term in the antipodal series gives
\(\sigma_2^{\rm rot}-a\log U\ge p^2/2\).
Thus

\[
\boxed{
\sigma_2^{\rm rot}-\sigma_d^{\rm rot}
\ge\frac{3p^2}{8}
\qquad(d\ge3).
}
\tag{24}
\]

For \(d=4\), even without (12), its projected series is a proper subset of the positive even-index terms of the antipodal series, so \(\sigma_4^{\rm rot}<\sigma_2^{\rm rot}\) already follows from (20)–(22).

## What transfers and what remains

The [coarse full disk](double-scalar-cyclotomic-coarse-disk-33.md) transfers uniformly to the rotated domain because its source bound uses a common annulus and modulus bounds. The abstract polynomial-continuation lemma also transfers. Equations (8), (17), and (21) supply the additional sharp inputs for the antipodal, cubic, and quartic complete residues.

The real-flavor uniform good-root condition does not transfer unchanged. For a general root phase \(\psi=\arg\omega^n\), the rotated source contains

\[
\begin{aligned}
\operatorname{Re}v_n(\omega)
={}&(1-\cos\psi)\operatorname{Re}(\alpha_n+\beta_n)
+\cos\psi\,\operatorname{Re}(A_n-B_n)\\
&+\sin\psi\,\operatorname{Im}(\alpha_n-\beta_n+A_n+B_n).
\end{aligned}
\tag{25}
\]

The last term was absent at real \(u\). A growing-order theorem would require a verified uniform nonresonant margin for (25), or another signed estimate. The uniform projected-potential gap (24) alone does not provide it.

All results here concern the completed closed physical components. They do not determine the aggregate antipodal highest coefficient after captured-state strata and other contour incidences are added. In particular, the rotated full-normal upper bound does not remove the same-wall aggregation premise in the projected-contact entropy argument.
