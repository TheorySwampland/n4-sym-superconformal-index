# Signed residue completion with a finite source jet

Date: 2026-10-23. This note completes the first Macdonald contour integration with an arbitrary finite Laurent source. It retains the inner-contour contribution and replaces divergent individual towers by a convergent subtracted sum, a finite signed continuation, and one explicit theta-function term. The result is an exact signed identity at generic parameters; it does not yet imply a subquadratic all-rank coefficient norm. The derivation awaits independent review.

The starting kernel is that of [the preceding source obstruction](ward-native-residue-source-convergence-obstruction.md), obtained from the reduced-measure Macdonald integral in [*Residue sums for superconformal indices*, §3.2](https://arxiv.org/html/2511.10732v4). The construction below is a new deduction.

## Kernel factorization

Set \(d=N-1\), \(0<|q|<1\), \(t=ab\ne0\), and

\[
F(s)=\prod_{i=1}^{d}
\frac{(A_i s,q/(A_i s),tA_i s,t/(A_i s);q)_\infty}
{(aA_i s,a/(A_i s),bA_i s,b/(A_i s);q)_\infty}.
\tag{1}
\]

The \(A_i\) are the fixed spectator products. Define \(\theta_q(z)=(z,q/z;q)_\infty\) and

\[
\begin{aligned}
H(s)&=\prod_{i=1}^{d}
\frac{\theta_q(A_i s)\theta_q(t/(A_i s))}
{\theta_q(a/(A_i s))\theta_q(b/(A_i s))},\\
D(s)&=\prod_{i=1}^{d}
\frac{(qA_i s/a,qA_i s/b,tA_i s;q)_\infty}
{(qA_i s/t,aA_i s,bA_i s;q)_\infty}.
\end{aligned}
\tag{2}
\]

Cancellation of the displayed products proves

\[
F(s)=H(s)D(s),\qquad
H(qs)=q^dH(s),\qquad D(0)=1.
\tag{3}
\]

The function \(D\) is analytic and nonzero in a sufficiently small disk. If \(|A_i|=1\) and \(0<|a|,|b|<1\), it suffices to choose

\[
0<R<\min\{|a|,|b|,|t|/|q|\}.
\tag{4}
\]

Choose \(R\) so that neither bounding circle of

\[
\mathcal A_R=\{s:|q|R<|s|<R\}
\tag{5}
\]

contains a pole. For now, assume all poles are simple and their \(q\)-orbits are distinct. There are \(2d\) generic poles \(\zeta_\alpha\) of \(H\) in \(\mathcal A_R\), counting one representative of each denominator theta orbit. Put

\[
h_\alpha=\operatorname*{Res}_{s=\zeta_\alpha}H(s)\frac{ds}{s},
\qquad
B_m=\sum_\alpha h_\alpha\zeta_\alpha^m.
\tag{6}
\]

The logarithmic residue at \(\zeta_\alpha q^k\) is exactly \(q^{dk}h_\alpha\). No source factor or spectator has been discarded.

## Annular identity

For every integer \(m\), write

\[
M_m=\oint_{|s|=R}H(s)s^m\frac{ds}{2\pi i s}.
\tag{7}
\]

Subtracting the contour \(|s|=|q|R\), then substituting \(s=qw\) on it, gives

\[
(1-q^{d+m})M_m=B_m.
\tag{8}
\]

In particular,

\[
M_m=\frac{B_m}{1-q^{d+m}}\quad(m\ne-d),
\qquad B_{-d}=0.
\tag{9}
\]

Equation (9) applies equally when \(d+m<0\). It is a contour identity, not a use of a divergent geometric series. For \(j\ge1\), its negative-mode factor satisfies

\[
\frac{1}{1-q^{-j}}=-\frac{q^j}{1-q^j},
\qquad
\left|\frac{1}{1-q^{-j}}\right|
\le \frac{|q|^j}{1-|q|^j}.
\tag{10}
\]

Thus every nonresonant continuation denominator obeys

\[
\sup_{n\in\mathbb Z\setminus\{0\}}
\left|\frac{1}{1-q^n}\right|
\le\frac{1}{1-|q|}.
\tag{11}
\]

The continuation factors themselves have no rank or source-order cost.

## Resonant contour term

The exceptional mode \(m=-d\) is not determined by the annular residues alone. It can nevertheless be expressed through finitely many theta data. Define

\[
E(s)=s^{-d}H(s),\qquad
e_\alpha=\zeta_\alpha^{-d}h_\alpha,\qquad
L_q(z)=z\frac{\theta_q'(z)}{\theta_q(z)}.
\tag{12}
\]

Then \(E(qs)=E(s)\), \(\sum_\alpha e_\alpha=0\), and \(L_q(qz)=L_q(z)-1\). For any regular reference point \(s_0\), set

\[
C=E(s_0)-\sum_\alpha e_\alpha L_q(s_0/\zeta_\alpha).
\tag{13}
\]

The elliptic Mittag–Leffler decomposition is

\[
E(s)=C+\sum_\alpha e_\alpha L_q(s/\zeta_\alpha).
\tag{14}
\]

Indeed, the right side has the same simple poles and logarithmic residues as \(E\). Their difference is \(q\)-periodic and holomorphic on \(\mathbb C^\times\), hence a holomorphic function on the compact multiplicative torus, and therefore constant. Evaluation at \(s_0\) fixes that constant.

For \(1<|z|<|q|^{-1}\), the Laurent constant of \(L_q(z)\) is \(1\). Since every \(\zeta_\alpha\) lies in (5), each \(L_q(s/\zeta_\alpha)\) has contour mean \(1\) on \(|s|=R\). Consequently,

\[
M_{-d}=C+\sum_\alpha e_\alpha=C.
\tag{15}
\]

This explicitly retains and evaluates the resonant inner-contour contribution.

## Finite source subtraction

Let \(P(s)\) be any finite Laurent polynomial with lowest power at least \(-r\). This includes the complete paired source

\[
P(s)=W(s)^r,\qquad
W(s)=p_1(U)p_{-1}(U)=C_-s^{-1}+C_0+C_+s.
\tag{16}
\]

Expand only the analytic factor at zero:

\[
G(s)=D(s)P(s)=\sum_{m\ge-r}g_m s^m.
\tag{17}
\]

Define the finite source jet

\[
J(s)=
\begin{cases}
\displaystyle\sum_{m=-r}^{-d}g_m s^m,&r\ge d,\\[4pt]
0,&r<d.
\end{cases}
\tag{18}
\]

The coefficients in (18) require only the Taylor coefficients of \(D\) through order \(r-d\). Since

\[
G(s)-J(s)=O(s^{1-d})\qquad(s\to0),
\tag{19}
\]

the inner contour of \(H(s)(G(s)-J(s))\,ds/s\) tends to zero under repeated multiplication of its radius by \(|q|\). More explicitly, on the fixed circle \(|w|=R\),

\[
H(q^kw)\bigl(G(q^kw)-J(q^kw)\bigr)=O(|q|^k),
\tag{20}
\]

uniformly in \(w\), for each fixed source. Thus the residual tower sum is absolutely convergent:

\[
\mathcal T[P]
=\sum_\alpha h_\alpha\sum_{k=0}^{\infty}
q^{dk}\left[G(\zeta_\alpha q^k)-J(\zeta_\alpha q^k)\right].
\tag{21}
\]

It decays at least geometrically in \(k\). The original signed contour is exactly

\[
\boxed{
\begin{aligned}
\oint_{|s|=R}F(s)P(s)\frac{ds}{2\pi i s}
={}&\mathcal T[P]\\
&+\sum_{m=-r}^{-d-1}
\frac{g_mB_m}{1-q^{d+m}}
+g_{-d}C.
\end{aligned}}
\tag{22}
\]

An empty sum is zero, and \(g_{-d}=0\) when \(r<d\). Equation (22) follows by integrating \(H(G-J)\) using its vanishing inner contour, then integrating each term of \(HJ\) using (9) and (15). In particular, the \(r=d\) threshold introduces one resonant term; larger source powers introduce finitely many additional signed continuation terms.

An equivalent formula is

\[
\oint_{|s|=R}F(s)P(s)\frac{ds}{2\pi i s}
=g_{-d}C+
\sum_{\substack{m\ge-r\\m\ne-d}}
\frac{g_mB_m}{1-q^{d+m}},
\tag{23}
\]

where the positive tail converges because \(D\)'s Taylor series converges on a larger disk. Formula (22) exhibits the retained boundary more directly.

## Physical contour and scope

If \(R<1\), the original unit contour is restored by the finite annular correction

\[
\begin{aligned}
\oint_{|s|=1}F(s)P(s)\frac{ds}{2\pi i s}
={}&\sum_{\substack{p\text{ a pole of }F\\R<|p|<1}}
\operatorname*{Res}_{s=p}F(s)P(s)\frac{ds}{s}\\
&+\mathcal T[P]
+\sum_{m=-r}^{-d-1}\frac{g_mB_m}{1-q^{d+m}}
+g_{-d}C.
\end{aligned}
\tag{24}
\]

Only actual poles of \(F\) enter this correction. The apparent extra poles introduced by the factorization (2) are canceled in \(F=HD\).

The identities are initially proved at generic parameters. At a collision, all terms belonging to the colliding group must be combined before taking the meromorphic limit. Equality with the original contour controls that continuation wherever the original contour is regular; separate residue bounds need not remain finite.

This supplies an exact arbitrary-source completion of the first integration. It preserves the signed sum, every spectator, and the source jet at the accumulated origin. The missing large-rank estimate is now the size of the jointly combined theta data and source jet after subsequent spectator integrations. Neither the uniform denominator bound (11) nor the finite subtraction alone proves that estimate.

## Finite moment recurrence

There is also a finite recurrence that does not require moving into the Taylor disk of \(D\). Define degree-\(3d\) polynomials

\[
\begin{aligned}
U(s)&=\prod_i(1-qA_i s/t)(1-aA_i s)(1-bA_i s)
=\sum_{j=0}^{3d}u_js^j,\\
V(s)&=\prod_i(1-qA_i s/a)(1-qA_i s/b)(1-tA_i s)
=\sum_{j=0}^{3d}v_js^j.
\end{aligned}
\tag{25}
\]

The exact shift ratio is \(V(s)F(qs)=q^dU(s)F(s)\). Choose \(R_0\) so that both \(|s|=R_0\) and \(|s|=|q|R_0\) avoid poles, and let \(I_m=\oint_{|s|=R_0}F(s)s^m\,ds/(2\pi i s)\). Apply the annular contour identity to \(F(s)V(s/q)s^m\). It gives

\[
\boxed{
\sum_{j=0}^{3d}
\left(v_jq^{-j}-q^{d+m}u_j\right)I_{m+j}
=
\sum_{\substack{p\text{ a pole of }F\\|q|R_0<|p|<R_0}}
\operatorname*{Res}_{s=p}
F(s)V(s/q)s^m\frac{ds}{s}.}
\tag{26}
\]

This is an exact signed recurrence of finite width \(3d+1\), with a finite annular residue forcing. Its coefficient at \(I_m\) is \(1-q^{d+m}\); the resonance at \(m=-d\) is consistent with the contour term in (22). The recurrence by itself does not determine all moments without additional data. Formula (22) supplies an explicit completion rather than assigning a value to a divergent geometric series.

## Numerical check

A single \(N=2\), \(r=2\) check used \(q=0.2\), \(a=0.35\), \(b=0.45\), \(R=0.1\), \(P(s)=(2+s+s^{-1})^2\), and the two annular representatives \(0.07,0.09\). Thus both a negative-mode continuation and the resonance are present. With 65-digit arithmetic, 35 subtracted tower terms and 512-point contour quadrature, the inner formula (22) agreed within \(1.1\times10^{-22}\), and the restored physical formula (24) within \(1.7\times10^{-25}\). The negative-mode correction was \(1.289644090923386\), the resonant contribution was \(-7.321090826677851\), and the physical contour integral was \(2.615279929642967\). This is a check of the signed boundary bookkeeping; the proof is the contour derivation above.
