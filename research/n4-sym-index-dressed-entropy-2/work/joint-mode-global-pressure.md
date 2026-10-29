# Complete joint-mode pressure bound

Date: 2026-10-28. Fourteenth analytic batch, starting from `937bbcf`. Status: a complete original four-charge Gaussian ceiling below \(741/1000\) at \(\alpha=(1,544/3375,544/3375,0)\), improving the inherited ceiling below \(81/100\). The estimate retains the negative second activity, its relation to the first moment on the **same gauge configuration**, every physical phase, every higher mode, and the original SU subtraction. It holds through all integer ranks, with the complete Gaussian lattice tail. The resulting ceiling remains above gravity; no entropy equality or counterexample follows. The new derivation awaits independent review.

The unit entry and fourteenth coordination were reread. The quotient geometry from [phase-cover.md](phase-cover.md) and the complete slow-radius smoothing from [singlet-degree-continuation.md](singlet-degree-continuation.md) are inputs. The new fixed first/second-mode inequality is proved below by exact rational algebra; its short [certificate program](joint-mode-global-certificate.py) and [exact output](joint-mode-global-certificate.json) contain no phase samples or parameter search. The Markdown style skill is applied. No unchanged proof was rerun and no report or commit was edited.

## Complete result

Put

\[
t=\frac16,\qquad \beta=\log6,\qquad
\mathcal T_3=\frac{4479072}{76184115875}<\frac1{16000},
\qquad C_{\rm joint}=\frac4{25}+\mathcal T_3.
\tag{1}
\]

For the complete original coefficient array \(c_N\), at either \(\alpha_B=(1,B,B,0)\),

\[
\boxed{
\limsup_{N\to\infty}\frac1{N^2}
\log(1+\|c_N\|_{\kappa,\alpha_B})
\le U_{B,\kappa}^{\rm joint}
:=C_{\rm joint}+2B\log6+\frac{3\log^26}{4\kappa}.}
\tag{2}
\]

The norm is the original four-charge Gaussian norm, with no charge projection or phase mask. The corresponding original shrinking-window upper rate is at most \(C_{\rm joint}+2B\log6\).

For every \(\kappa\ge4096\), exact rational bounds give

\[
\boxed{
U_{544/3375,\kappa}^{\rm joint}
<\frac{22761137}{30720000}
=\frac{741}{1000}-\frac{2383}{30720000}
<\frac34,}
\tag{3}
\]
\[
\boxed{
U_{1035/21296,\kappa}^{\rm joint}
<\frac{914857613}{2725888000}<\frac{337}{1000}.}
\tag{4}
\]

These are complete upper bounds, not evaluated signed pressures. In particular, the main bound is strictly below the inherited \(81/100\) ceiling on the same original observable.

## One scalar phase and two gauge moments

Always impose \(q=xuv/p\) and retain

\[
f_m(X)=1-\frac{(1-x^m)(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{5}
\]

First derive a finite-mode envelope on the scalar boundary \(x=e^{i\theta}\), with \(|u|=|v|=|p|=|q|=t\). This is an envelope for mode coefficients only; no original index integral is evaluated on that boundary. Set

\[
e_m=\operatorname{Re}(f_m-1),\qquad
s=|\sin(\theta/2)|,\quad c=\sqrt{1-s^2},\quad v=sc.
\tag{6}
\]

For a unitary matrix, write \(z_m=N^{-1}\operatorname{Tr}U^m\). Its first two moments obey the exact finite-rank inequality

\[
\boxed{|z_2|\ge(2|z_1|^2-1)_+.}
\tag{7}
\]

Indeed, for its empirical probability measure on the unit circle,
\(|z_2-z_1^2|\le1-|z_1|^2\), by applying the triangle inequality to the centered square. No limiting density or support assumption is used.

For \(a\ge0\), \(d>0\), the complete first/second-mode real energy is bounded by

\[
ay-d|z_2|^2\le ay-d(2y-1)_+^2,
\qquad y=|z_1|^2\in[0,1].
\]

The exact maximum on this interval is

\[
\boxed{
M(a,d)=
\begin{cases}
a/2+a^2/(16d),&a\le4d,\\
a-d,&a\ge4d.
\end{cases}}
\tag{8}
\]

If \(d\le0\), the bound \(ay-d|z_2|^2\le a-d\) instead uses both \(y\le1\) and \(|z_2|^2\le1\). This latter case is retained in the small-angle estimate below.

## Scalar-dependent physical envelope

Write

\[
K_1=\frac{(1-u)(1-v)}{(1-p)(1-q)},\qquad f_1-1=(x-1)K_1.
\]

The quotient-root theorem in [phase-cover.md](phase-cover.md), equations (6)–(8), supplies a square root \(w=a+ib\) of \(K_1\) in

\[
\mathcal Q_t=\{w:|1-w|\le t(1+|w|)\}.
\]

For \(t\le1/2\), it obeys

\[
a_-:=\frac{1-t}{1+t}\le a\le a_+:=\frac{1+t}{1-t},
\qquad |b|\le B_t:=\frac{2t\sqrt{1+t^2}}{1-t^2}.
\tag{9}
\]

For the lower real bound, the quotient condition gives
\(2a\ge(1-t^2)(1+|w|^2)-2t^2|w|\). Its right side is increasing for \(|w|\ge a_-\) when \(t\le1/2\), and equals \(2a_-\) at the lower endpoint. The upper bound follows from \(|w|\le a_+\). The bound on \(|b|\) is the inherited quotient-domain estimate.

The scalar phase now stays explicit. Up to the harmless sign of \(\sin(\theta/2)\),

\[
e_1=2\{b^2-(as+bc)^2\}.
\]

Choosing the sign that maximizes this expression and then increasing \(|b|\) to \(B_t\) gives

\[
\boxed{
e_1\le A_t(s):=
\max_{a\in[a_-,a_+]}2\{B_t^2-(as-B_tc)^2\}.}
\tag{10}
\]

The maximizing real coordinate is \(a=\operatorname{clip}(B_tc/s,[a_-,a_+])\) for \(s>0\), with \(A_t(0)=0\). In particular \(A_t(s)\le2B_t^2=\Psi(t)\), but (10) is much smaller at sufficiently small scalar angle.

For the second mode, let \(K_2=(1-u^2)(1-v^2)/((1-p^2)(1-q^2))\). Direct expansion gives

\[
|1-K_2|\le h_2(t):=\frac{4t^2+2t^4}{(1-t^2)^2}.
\]

Since the **same** scalar phase has \(|1-x^2|=4v\),

\[
\boxed{
e_2\le-8v^2+4h_2(t)v=-2d_t(s),\qquad
d_t(s)=4s^2(1-s^2)-2h_2(t)s\sqrt{1-s^2}.}
\tag{11}
\]

The two activities in (10)–(11) are not maximized at independently chosen scalar phases. Equations (7)–(11) hold for every actual physical phase configuration and every gauge matrix. Their upper comparison does not require saturating either quotient bound simultaneously.

## Exact global head certificate at one fixed radius

At \(t=1/6\), the constants are

\[
a_-=\frac57,\quad a_+=\frac75,\quad
B_t=\frac{2\sqrt{37}}{35},\quad
\Psi(t)=\frac{296}{1225},\quad h_2=\frac{146}{1225}.
\tag{12}
\]

The claim needed for the complete original integral is

\[
\boxed{
e_1|z_1|^2+\frac{e_2}{2}|z_2|^2\le\frac4{25}
\quad\text{for every scalar phase, transverse phase, and unitary matrix}.}
\tag{13}
\]

Here is a finite exact proof covering the full scalar interval \(0\le s\le1\). Define

\[
A=\frac{1947}{1000}>\frac{8\sqrt{37}}{25},\qquad
D=\frac{4506}{1225},\qquad h=\frac{146}{1225},
\]
\[
L=\frac7{50},\quad R=\frac6{25},\qquad
a(s)=s\left(A-Ds-\frac A2s^2\right),
\]
\[
d(s)=s(4s-4s^3-2h+hs^2).
\tag{14}
\]

For \(0\le s\le R\), the maximizer in (10) is \(a_+\). The exact endpoint check is

\[
B_t^2-(a_+^2+B_t^2)R^2=\frac{736}{765625}>0.
\]

Using \(\sqrt{1-s^2}\le1-s^2/2\), equations (10)–(11) imply

\[
e_1\le a(s),\qquad e_2\le-2d(s),\qquad a(s)\ge0
\quad(0\le s\le R).
\tag{15}
\]

The rationalization in (14) is certified by
\(A^2-64\cdot37/625=2009/10^6>0\).

### Small scalar angle

For \(0\le s\le L\),

\[
\frac{a(s)-4d(s)}s
\ge A+8h-(D+16)L-(A/2+4h)L^2
=\frac{28682973}{245000000}>0.
\tag{16}
\]

At \(s=0\), use the continuous limiting value. If \(d(s)\le0\), the complete head is at most \(a(s)-d(s)\) by \(|z_1|,|z_2|\le1\). If \(d(s)>0\), equations (8) and (16) give the same upper bound. Thus neither sign of the second activity is omitted.

Put \(M=D+4-4L^2>0\). Dropping the negative cubic and bounding the quartic by \(4L^2s^2\) gives

\[
a(s)-d(s)\le(A+2h)s-Ms^2
\le\frac{(A+2h)^2}{4M}<\frac4{25}.
\tag{17}
\]

The last strict inequality is the exact rational identity

\[
\frac{16M}{25}-(A+2h)^2
=\frac{42328987}{480200000}>0.
\tag{18}
\]

### Intermediate small scalar angle

For \(L\le s\le R\),

\[
\frac{d(s)}s\ge4L-4R^3-2h
=\frac{203914}{765625}>0.
\]

The unconstrained quadratic maximum in (8) is an upper bound even when its vertex lies beyond \(y=1\). It is therefore enough to prove

\[
P(s):=\frac{16d(s)(4/25-a(s)/2)-a(s)^2}{s}>0.
\tag{19}
\]

This is a degree-six rational polynomial. In the Bernstein basis on \([L,R]\),

\[
P(L+(R-L)z)=\sum_{j=0}^6 b_j\binom6jz^j(1-z)^{6-j},
\quad 0\le z\le1,
\]
\[
b_j=\frac{n_j}{18007500000000000000},
\tag{20}
\]

where the exact integer numerators are

| \(j\) | \(n_j\) |
| --- | --- |
| 0 | 476311011242102022 |
| 1 | 814387479789136197 |
| 2 | 1055792579183233672 |
| 3 | 1308139133684274072 |
| 4 | 1678827918795958272 |
| 5 | 2270729014532030272 |
| 6 | 3177302189042499072 |

Every \(b_j>1/50\). The nonnegative Bernstein weights sum to one, so (19) follows on the **entire interval**. The certificate expands this one polynomial exactly; it is not a phase-grid test. Equations (8), (15), and (19) prove (13) throughout this interval.

### Remaining non-antipodal angle

For \(R\le s\le4/5\), one has \(v=s\sqrt{1-s^2}\ge23/100\). The function \(4v^2-2hv\) is increasing on that range, so

\[
d_t(s)\ge\frac{3841}{24500}=:d_0>0.
\]

Use \(e_1\le\Psi(t)=296/1225<4d_0\) and (8). The entire head is at most

\[
\frac{\Psi(t)}2+\frac{\Psi(t)^2}{16d_0}
=\frac{677988}{4705225}<\frac3{20}<\frac4{25}.
\tag{21}
\]

### Antipodal angle

For \(s\ge4/5\), \(c\le3/5\), and \(a_->2B_t\), since
\(a_-^2-4B_t^2=33/1225>0\). Hence
\(a_-s-B_tc\ge B_t\), and (10) gives \(e_1\le0\). Retaining the full second activity but taking its positive upper comparison gives

\[
e_1|z_1|^2+\frac{e_2}{2}|z_2|^2
\le\frac12\Psi(1/36)
=\frac{5188}{1677025}<\frac1{250}<\frac4{25}.
\tag{22}
\]

The four intervals exhaust every scalar phase. This proves the global head inequality (13).

## Entire higher-mode tail

For every \(m\ge3\), retain the original mode and use its positive upper comparison from the quotient theorem:

\[
\frac{e_m|z_m|^2}{m}\le\frac{[e_m]_+}{m}
\le\frac{\Psi(t^m)}m,
\qquad \Psi(s)=\frac{8s^2(1+s^2)}{(1-s^2)^2}.
\]

Monotonicity of the prefactor and \(1/m\le1/3\) give

\[
\sum_{m\ge3}\frac{\Psi(t^m)}m
\le\frac{8t^6(1+t^6)}{3(1-t^2)(1-t^6)^2}
=\mathcal T_3<\frac1{16000}
\quad(t=1/6).
\tag{23}
\]

This is the whole infinite physical tail. There is no fixed cutoff in the source or in the gauge moment sequence.

## Complete original integral at a strict slow radius

Now use the actual original Cauchy tori

\[
x=r_Ne^{i\theta_x},\qquad r_N=e^{-\delta_N},\qquad
\delta_N=\frac1{\log(N+e)},
\]
\[
|u|=|v|=|p|=t=1/6,\qquad q=xuv/p,
\tag{24}
\]

with every physical phase unrestricted. Every radius is strict at each rank. The exact original SU factor is

\[
E(X)=e^{-\sum_m f_m/m}
=(1-x)\exp\left[-\sum_{m\ge1}\frac{g_m}{m}\right],
\qquad f_m=x^m+g_m.
\tag{25}
\]

It is uniformly bounded on (24), since \(|g_m|\le2D_t t^m\), \(D_t=6/(1-t)^2\). It has not been replaced by one or by a different U normalization.

The first two mode coefficients differ from their boundary values by \(O(\delta_N)\), uniformly in all phases. For an explicit check, hold \(u,v,p\) fixed, set \(k_m=(uv/p)^m\), and view \(f_m\) as a function of \(z=x^m\). Then

\[
\left|\frac{\partial f_m}{\partial z}\right|
\le\left(\frac{1+t^m}{1-t^m}\right)^3,
\qquad |r_N^m-1|\le m\delta_N.
\tag{26}
\]

This preserves the changing physical \(q\) exactly. Thus (13) survives with an additive \(O(\delta_N)\) in the real energy.

Smooth the Weyl Vandermonde by \(r_N\), as in the complete slow-radius argument of [singlet-degree-continuation.md](singlet-degree-continuation.md). The first two smoothed energies are

\[
(\operatorname{Re}f_1-r_N)|z_1|^2
+\frac{\operatorname{Re}f_2-r_N^2}{2}|z_2|^2.
\]

Compared with the expression in (13), their additional positive error is at most \(2\delta_N\). In particular the negative second activity is retained before this error is added.

For the entire remaining tail, the exact estimate is

\[
[\operatorname{Re}f_m-r_N^m]_+
\le[\operatorname{Re}(f_m-1)]_+
+\min\{1-r_N^m,2D_t t^m\}.
\tag{27}
\]

The full sum of the final terms divided by \(m\) is \(o(1)\): split at
\(L_N=\lceil\log(1/\delta_N)/|\log t|\rceil\) to obtain \(O(\delta_NL_N)+O(\delta_N/L_N)\). This split estimates the infinite tail and does not delete it. The Weyl smoothing prefactor contributes \(\delta_N/2+o(1)\) in units of \(N^2\), including its scalar diagonal factor. The original SU factor is controlled by (25).

Consequently the **complete original signed integral**, uniformly on the full physical torus (24), satisfies

\[
\boxed{
\sup_{\rm all\ physical\ phases}|I_N(X)|
\le\exp[N^2\{C_{\rm joint}+\eta_N\}],
\qquad\eta_N\longrightarrow0.}
\tag{28}
\]

There is no discarded scalar arc, transverse phase, gauge configuration, or auxiliary return in (28). No signed lower bound is inferred from this modulus estimate.

## Original local and Gaussian transfer

Let \(n=N^2\), \(\lambda_N=(\delta_N,\beta,\beta,\beta)\), and let \(a\in\mathbb Z^4\) be any original charge. The complete Cauchy estimate is

\[
|c_N(a)|\le
\exp[n(C_{\rm joint}+\eta_N)+\lambda_N\cdot a].
\tag{29}
\]

In the original shrinking window about \(n\alpha_B\), take all integer ranks first and then shrink the window. Equation (29) gives

\[
\boxed{s_+(c;\alpha_B)\le C_{\rm joint}+2B\log6.}
\tag{30}
\]

For the full Gaussian norm,

\[
\|c_N\|_{\kappa,\alpha_B}^2
=\sum_{a\in\mathbb Z^4}|c_N(a)|^2
e^{-2\kappa|a-n\alpha_B|_2^2/n},
\]

complete the square in all four coordinates in (29). The entire discrete Gaussian has only polynomial growth, and

\[
\lambda_N\cdot\alpha_B\longrightarrow2B\beta,
\qquad |\lambda_N|_2^2\longrightarrow3\beta^2.
\]

This proves (2), retaining every charge tail and the spin-difference coordinate. The proof works at every fixed \(\kappa>0\); (3)–(4) use the specified uniform range \(\kappa\ge4096\).

The numerical constants in (3) are certified without a logarithm approximation. A finite exponential sum gives

\[
e^{9/5}>\sum_{k=0}^6\frac{(9/5)^k}{k!}
=\frac{7542629}{1250000}>6,
\qquad \log6<9/5.
\tag{31}
\]

With \(2B=1088/3375\), equations (1), (2), and (31) give

\[
U_{B,\kappa}^{\rm joint}
<\frac4{25}+\frac1{16000}
+\frac{1088}{3375}\frac95+\frac{243}{409600}
=\frac{22761137}{30720000}.
\tag{32}
\]

The analogous exact substitution \(2B=1035/10648\) proves (4). The saved rational certificate includes every inequality used in (14)–(23) and (31)–(32).

## Gravity comparison and remaining problem

The new ceiling does not reach gravity. At the main target the external radial cost alone already exceeds the gravitational value:

\[
\frac{1088}{3375}\log6
>\frac{544}{1125}
>\frac{352}{735}
>\frac{8\pi\sqrt2}{75}=S_\star.
\tag{33}
\]

Here \(\log6>3/2\), and the last bound follows from \(\pi<22/7\), \(\sqrt2<10/7\); the middle gap is exactly \(256/55125\). At the smaller target, even \(4/25>S_{1035/21296}\). Thus this particular global certificate cannot prove either equality test by an upper bound alone.

The gain is nevertheless on the complete original array: retaining the negative second activity and the same-gauge moment constraint improves the main all-rank full Gaussian ceiling from below \(81/100\) to below \(741/1000\). The complete strongly unstable current remains, now subject to this stronger original cap. Its signed rate and the universal entropy proposition remain unresolved.
