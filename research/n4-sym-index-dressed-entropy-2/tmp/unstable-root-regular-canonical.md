# Two-mode pressure on an unstable fifth-root domain

Date: 2026-10-28. Twelfth analytic batch. Status: an evaluated full-source upper rate for the actual canonical regular factor at the original marker \(\lambda=1\), including the excluded maximizing phase and a genuinely unstable transverse neighborhood. The latter neighborhood has a complete selected-root coefficient error strictly below gravity. **The maximizing phase still has no subgravity bound or signed asymptotic, and the complementary phase, root, and polynomial currents remain.** New derivations await independent review.

The complete [entry](../ENTRY.md) and [eleventh continuation](../output/eleventh-continuation.md) were reread. The [joint root-normal theorem](../work/root-normal-resummation.md) supplies the complete canonical factorization and common normal disk. The established [regular-factor theorem](root-regular-canonical-pressure.md) supplies its physical normalization and the all-mode tail comparison; its stable-domain proof is not independently reviewed here. Old-unit inputs retain the pin `fa83ee2114784bf15feb4deebdc192b9a7d71d37`; no additional old-unit content was read. No agent was delegated, parameter scan performed, shared report edited, or commit made. The Markdown style skill was applied.

## Complete target and changed estimate

Keep the four original fugacities and every physical mode:
\[
q=xuv/p,\qquad f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{1}
\]
Put \(\zeta=e^{2\pi i/5}\), \(h=x^5-1\), and \(G=\sum_mg_m/m\). The actual complete canonical factorization at the original marker is
\[
\sum_{n=0}^N a^nJ_n(x)
=\exp\!\left[\frac{A_1(a)}h\right]
\mathscr R_{N,1}(a,h)\pmod{a^{N+1}},
\qquad A_1(a)=\frac15\operatorname{Li}_2(-a^5).
\tag{2}
\]
The regular factor in (2) retains the full signed Gaussian average, all string lengths, and both crossings of the Hardy projection. The target below is its actual coefficient \([a^n]\mathscr R_{N,1}\), uniformly for \(n\le N\), followed by the entire selected-root principal part. No orbital bulk, dual row trace, auxiliary-marker endpoint, or restricted Gaussian field is substituted for this target. Canonical extraction precedes Gaussian averaging in its defining identity.

The eleventh sufficient condition \(\operatorname{Re}f_1<1\) fails at the maximizing phase. Simply removing the unstable excess by \(|\operatorname{Tr}U|\le N\) would cost \((\operatorname{Re}f_1-1)N^2\). The new estimate keeps the negative second activity and uses a constraint between the first two moments of the **same** gauge configuration. This yields a strictly smaller allowance even when \(\operatorname{Re}f_1>5/2\). It does not assert zero pressure in that unstable domain.

## Two-mode estimate with the complete higher bath

Fix a compact transverse set with
\[
|u|,|v|,|p|,|q_0|\le t\le9/20,\qquad
q_0=\zeta uv/p,\qquad |p|\ge p_{\min}>0.
\tag{3}
\]
Suppose at the frozen root
\[
\operatorname{Re}f_1(\zeta)\le1+A,\qquad
\operatorname{Re}f_2(\zeta)\le1-2B,
\qquad 0<A\le4B,
\tag{4}
\]
where \(A,B>0\) are fixed. Define
\[
\boxed{\mathcal C(A,B)=\frac A2+\frac{A^2}{16B}.}
\tag{5}
\]
No upper bound below one is imposed on the first activity.

For a probability measure on the unit circle, rotate its first moment to \(r\ge0\). Since \(\mathbb E[\cos^2\theta]\ge(\mathbb E\cos\theta)^2=r^2\),
\[
\operatorname{Re}\mu_2=2\mathbb E\cos^2\theta-1\ge2r^2-1,
\qquad
|\mu_2|\ge(2|\mu_1|^2-1)_+.
\tag{6}
\]
Thus, with \(y=|\mu_1|^2\in[0,1]\),
\[
A|\mu_1|^2-B|\mu_2|^2
\le Ay-B(2y-1)_+^2
\le\mathcal C(A,B).
\tag{7}
\]
The maximum occurs at \(y=1/2+A/(8B)\). This is the exact maximum of the displayed two-mode problem: the two-point measure at \(\pm\arccos\sqrt y\) attains it. Remaining physical modes can improve this bound; none is replaced in the original observable.

For clarity, the complete higher-mode comparison needed below is uniform throughout (3). The physical bound
\[
|h_m|\le\frac{4t^m+2t^{2m}}{(1-t^m)^2}
\tag{8}
\]
gives
\[
\operatorname{Re}f_m(\zeta)\le3/4
\quad(m\ge3,\ 5\nmid m),\qquad
|h_m|<1/10\quad(5\mid m).
\tag{9}
\]
The resonant activities are exactly one at the root and retain their radial factor \(1-x^m\). Write
\[
x=\zeta e^{-\delta+i\eta},\qquad
N^{-3}\le\delta\le c/N,\qquad |\eta|\le c/N,
\qquad \rho=e^{-\delta/2}.
\tag{10}
\]
For all sufficiently large \(N\),
\[
\begin{aligned}
\operatorname{Re}f_1(x)&\le\rho+A+O_t(\delta+|\eta|),\\
\operatorname{Re}f_2(x)&\le\rho^2-2B+O_t(\delta+|\eta|),\\
\operatorname{Re}f_m(x)&\le\rho^m+C_t m|\eta|t^m,\qquad m\ge3.
\end{aligned}
\tag{11}
\]
Here and below the constants are uniform on the chosen compact transverse set.

There is no omitted cutoff remainder in (11). For \(m\le\lceil8\log N/|\log t|\rceil\), the nonresonant gap in (9) survives the small displacement. The resonant radial estimate is
\[
\operatorname{Re}f_m(e^{-\delta}\zeta)
\le e^{-m\delta}+\tfrac1{10}(1-e^{-m\delta})
\le e^{-m\delta/2}.
\]
For larger \(m\), the entire regular source is \(O_t(t^m)\), which is absorbed by \(e^{-m\delta/2}-e^{-m\delta}\). The complete phase derivative of \(g_m\), including the dependence of \(q\) on \(x\), is bounded by \(C_tmt^m\). These observations give the last line of (11) through every mode.

For any actual rank \(n\le N\), apply (7) to \(\mu_m=n^{-1}\operatorname{Tr}U^m\) in the original full Haar integral. Retaining the original SU singlet subtraction gives
\[
\begin{aligned}
|I_n(x,u,v,p)|
&\le\exp\!\left[\mathcal C(A,B)n^2+O_t(n^2/N)
+\sum_{m\ge1}\frac{|f_m|}{m}\right]
\int_{U(n)}\exp\!\left[\sum_{m\ge1}\frac{\rho^m}{m}
|\operatorname{Tr}U^m|^2\right]dU\\
&=\exp\!\left[\mathcal C(A,B)n^2+O_t(n^2/N+\log N)\right]
\prod_{j=1}^n(1-\rho^j)^{-1}.
\end{aligned}
\tag{12}
\]
The normalized U and SU integrals agree because the full integrand is invariant under the central phase. The scalar product is at most \(e^{O(N\log N)}\) on (10). Consequently
\[
\boxed{
\log(1+|I_n|)\le\mathcal C(A,B)n^2+O_{t,A,B,c}(N\log N),
\qquad n\le N.
}
\tag{13}
\]
This is an upper estimate of the complete signed integral, using its modulus only after every physical source mode has been restored. The scalar reference integral is exact. Negative higher activities are retained in (11) or harmlessly bounded from above; they are not deleted from the observable.

## Propagation to the complete normal layer

Let \(\varepsilon=\log(x/\zeta)\) and \(P_n=D_nI_n\), with \(D_n=\prod_{j=2}^n(1-x^j)\), and the established conventions at rank zero and one. The joint root-normal theorem makes every \(P_n\), \(n\le N\), holomorphic on a common disk \(|\varepsilon|\le2c_0/N\), with a complete rough bound \(\log(1+|P_n|)\le C_tN^2+O(N\log N)\).

On the diameter \(\varepsilon=-N^{-3}+iy\), \(|y|\le c_0/N\), equation (13) and \(|D_n|\le2^{n-1}\) give the improved bound \(\mathcal C(A,B)n^2+O(N\log N)\). In the right halfdisk centered at \(-N^{-3}\), the harmonic measure of its curved boundary is \(O_T(N^{-1})\) on \(|\varepsilon|\le T/N^2\). The two-constants principle therefore multiplies the rough quadratic allowance by only \(O_T(N^{-1})\). Points to the left of the diameter obey (13) directly. Thus
\[
\boxed{
\sup_{\substack{n\le N\\|\log(x/\zeta)|\le T/N^2}}
\left[\log(1+|P_n|)-\mathcal C(A,B)n^2\right]
=O_{t,A,B,T}(N\log N).
}
\tag{14}
\]
Every fixed \(T\) is allowed. This step concerns the original pole-cleared current; no separate dual infinite product is presumed holomorphic across the scalar boundary.

On \(|h|=T/N^2\), the full normalization
\[
P_n=(x;x)_n e^{-G}x^{-n(n-1)/2}J_n
\tag{15}
\]
changes the bound by only \(O_T(N\log N)\). In particular, resonant factors obey \(|1-x^{5j}|\ge j|h|/2\), and every nonresonant factor stays separated from zero. In (2), take the scalar activity circle \(|a|=N^{-1/5}\). Since \(A_1\) begins at degree five, \(|A_1/h|=O_T(N)\). Multiplication by its inverse exponential and extraction of degree at most \(N\) add only \(O_T(N\log N)\). Maximum modulus for the root-regular coefficients then gives
\[
\boxed{
\sup_{\substack{n\le N\\|h|\le T/N^2}}
\log\left(1+|[a^n]\mathscr R_{N,1}(a,h)|\right)
\le\mathcal C(A,B)N^2+O_{t,A,B,T}(N\log N).
}
\tag{16}
\]
This is the promised unstable bound for the actual regular factor. It uses the completed canonical identity at \(\lambda=1\); it neither exchanges canonical extraction with an untruncated Gaussian determinant nor asserts the same cap on an auxiliary \(\lambda\)-disk.

## A strongly unstable benchmark neighborhood below gravity

Set
\[
\beta=\frac\pi{\sqrt{15}},\qquad t_*=e^{-\beta},\qquad
p_0=t_*e^{-i\pi/3},\qquad u_0=v_0=\zeta^2p_0.
\tag{17}
\]
At the root \(q_0=p_0\), so every transverse radius equals the original benchmark radius. The three phases are subsequently varied independently. For the center calculation, put
\[
c=\cos(\pi/5)=\frac{1+\sqrt5}{4},\quad
C=\cos(2\pi/5)=\frac{\sqrt5-1}{4},\quad
s=\sin(\pi/5),\quad S=\sin(2\pi/5),\quad D=1-C.
\]
Let \(\mathfrak a=\operatorname{Re}f_1-1\), \(\mathfrak b=(1-\operatorname{Re}f_2)/2\), and \(r=t_*^2\). Direct multiplication of the **complete** physical letters gives
\[
\boxed{
\mathfrak a=
\frac{(1-t_*^2)\{[D+\sqrt3(2s+S)]t_*-D(1+t_*^2)\}}
{(1-t_*+t_*^2)^2},
}
\tag{18}
\]
\[
\boxed{
\mathfrak b=
\frac{(1-r^2)\{(1+c)(1+r^2)+[1+c+\sqrt3(2S-s)]r\}}
{2(1+r+r^2)^2}.
}
\tag{19}
\]
The following rational inequalities suffice:
\[
\frac{111}{250}<t_*<\frac49,\qquad
\frac{31}{20}<\mathfrak a<\frac{19}{12},\qquad
\mathfrak b>\frac{21}{25}.
\tag{20}
\]
These are algebraic interval bounds in (18)–(19), with an elementary exponential bound for \(t_*\); a reproducible certificate is specified below.

The full original phase derivatives at these radii obey
\[
\begin{array}{c|ccc}
 &\arg u&\arg v&\arg p\\ \hline
|\partial f_1|&16&16&23\\
|\partial f_2|&4&4&5
\end{array}
\tag{21}
\]
where the displayed entries are strict upper bounds. For example,
\[
|\partial_{\arg u}f_m|,|\partial_{\arg v}f_m|
\le\frac{4mt_*^m(1+t_*^m)}{(1-t_*^m)^3},\qquad
|\partial_{\arg p}f_m|
\le\frac{4mt_*^m(1+t_*^m)^2}{(1-t_*^m)^3}.
\]
The dependence \(q=\zeta uv/p\) is included in these derivatives.

Define the closed independent phase cube
\[
\boxed{
|u|=|v|=|p|=t_*,\qquad
|\arg(u/u_0)|_{\mathbb T},\ |\arg(v/v_0)|_{\mathbb T},\
|\arg(p/p_0)|_{\mathbb T}\le1/5000.
}
\tag{22}
\]
Equations (20)–(21) prove throughout it
\[
\frac32<\operatorname{Re}f_1-1<\frac85,
\qquad \operatorname{Re}f_2<-\frac23.
\tag{23}
\]
In particular the first real activity is greater than \(5/2\), uniformly: this is a genuinely unstable domain. With \(A=8/5\), \(B=5/6\), equations (5), (14), and (16) give the evaluated raw cap
\[
\boxed{\mathcal C(8/5,5/6)=\frac{124}{125}<\frac{3\beta}{2}.}
\tag{24}
\]
All inequalities have strict margins, so the result also holds on a small open neighborhood of the stated compact cube. No claim is made that the signed rate equals this upper cap.

## An improved cap at the excluded maximizing phase

The original maximizing phase is
\[
p_*=t_*e^{-i\pi/5},\qquad u_*=v_*=\zeta^2p_*,\qquad q_*=p_*.
\tag{25}
\]
At its center, the exact formulas simplify to
\[
\mathfrak a_*=\frac{(1-t_*^2)[2(1+c)t_*-D(1+t_*^2)]}
{(1-2ct_*+t_*^2)^2},
\]
\[
\mathfrak b_*=\frac{(1-r^2)[(1+c)(1+r^2)+2Dr]}
{2(1-2Cr+r^2)^2}.
\tag{26}
\]
Both expressions increase with \(t_*\) on \((111/250,4/9)\). For the first, its numerator derivative is positive for \(t_*<1/\sqrt3\), while its denominator decreases. For the second, its numerator derivative in \(r\) is
\[
2D(1-3r^2)-4(1+c)r^3>0,
\]
and its denominator decreases because \(r<C\). Rational endpoint evaluation gives
\[
\mathfrak a_*<\frac{3421}{1250},\qquad
\mathfrak b_*>\frac{1537}{1250}.
\tag{27}
\]
Using (21), the independent phase cube of width \(10^{-6}\) around (25) therefore satisfies (4) with
\[
A=\frac{2737}{1000},\qquad B=\frac{1229}{1000}.
\]
Consequently the complete canonical regular factor and the complete selected-root normal function have cap
\[
\boxed{
\mathcal C(A,B)=\frac{34401353}{19664000}<\frac74.
}
\tag{28}
\]
At the center, the exact two-mode expression is approximately \(1.74769\), whereas the first-mode excess alone is approximately \(2.73515\). The rigorous allowance in (28), rather than these decimal orientations, is used in the theorem.

This is a quantitative improvement at the previously excluded phase, but \(7/4>3\beta/2\). It therefore does not resolve the maximizing-phase gravitational comparison. The known diffuse modulus obstruction is consistent with this result: a two-mode upper estimate of the modulus need not achieve the signed gravitational rate.

## Entire principal part and original coefficient error

For any scalar charge \(L\), retain the entire selected-root functional
\[
\mathcal P_{N,\zeta}(L;u,v,p)
=-\operatorname{Res}_{x=\zeta}
\left[x^{-L-1}I_N(x,u,v,p)\,dx\right].
\tag{29}
\]
Its contour \(|h|=T/N^2\) includes every Laurent coefficient and every normal jet of the root. Applying (14) and the full scalar normalization gives
\[
\boxed{
|\mathcal P_{N,\zeta}(L;u,v,p)|
\le\exp\!\left[\mathcal C(A,B)N^2+O_{t,A,B,T}(N\log N)
+\frac{C_T|L|}{N^2}\right].
}
\tag{30}
\]
This holds through all integer ranks and for all scalar charge tails, not merely a finite jet order. Compact binomial filters supported in a quadratic scalar window obey the same upper rate.

Restrict the three transverse Cauchy phase integrals of (29) to the genuine unstable cube (22), keeping all four original Fourier marks. As in the established selected-root convention, use the resulting scalar Taylor array for \(L\ge0\) and set it to zero for \(L<0\). At the benchmark target \(\alpha_*=(5,3,3,0)\), the resulting complete local coefficient error has cap
\[
\boxed{
6\beta+\frac{124}{125}
<S_*-\frac{26}{125},
\qquad S_*=\frac{15\beta}{2}.
}
\tag{31}
\]
The strict gap follows from \(\beta>4/5\). The original rank limit is taken through all integers before the local window shrinks.

The all-charge estimate (30) also controls the complete four-charge Gaussian norm. Its extra quadratic rate is at most \(3\beta^2/(4\kappa)\); the scalar-charge term in (30) contributes no quadratic rate. Since \(\beta<5/6\), for \(\kappa\ge4\) the gap is greater than
\[
\frac{26}{125}-\frac{25}{192}
=\frac{1867}{24000}>\frac3{40}.
\tag{32}
\]
The entire selected-root principal part on (22), rather than an isolated root value or a source truncation, is therefore a completed error below gravity in both norms.

The phase complement, other roots, and polynomial contribution remain in the exact original coefficient decomposition. The cube around (25) has the evaluated cap (28), but no subgravity error claim. No full benchmark upper rate, coefficient lower rate, equality density, or counterexample follows.

## Exact rational certificate

The constants above were checked once using exact rational arithmetic, not a parameter scan. The elementary enclosures are
\[
\begin{aligned}
2236067/10^6&<\sqrt5<2236068/10^6,\\
1732050/10^6&<\sqrt3<1732051/10^6,\\
587785/10^6&<s<587786/10^6,\\
951056/10^6&<S<951057/10^6.
\end{aligned}
\tag{33}
\]
The sine bounds follow by squaring against \((10\mp2\sqrt5)/16\). The usual rational enclosure \(314159/10^5<\pi<3927/1250\), together with \(193649/50000<\sqrt{15}<387299/10^5\), gives
\[
811/1000<\beta<507/625.
\]
The alternating exponential polynomials of degrees thirteen and twelve respectively give
\[
\sum_{j=0}^{13}\frac{(-507/625)^j}{j!}>111/250,
\qquad
\sum_{j=0}^{12}\frac{(-811/1000)^j}{j!}<4/9,
\]
proving the radius bound in (20).

For (18), bound \(1-t^2\), its positive bracket, and its denominator using these endpoint intervals; the denominator \(1-t+t^2\) decreases on the interval. This directly gives \(31/20<\mathfrak a<19/12\). For (19), use the lower endpoint in each positive numerator term and the upper endpoint in the positive denominator, retaining the lower bound \(1-r_{\rm upper}^2\); the result exceeds \(21/25\). For (27), monotonicity reduces the calculation to the single appropriate radius endpoint before applying (33). These rational operations give the stated strict inequalities with no floating-point dependence.

The new result is an unstable rate gain for the same completed current. Its mechanism is the first–second moment constraint inside the original scalar-retaining Haar comparison, followed by the already available holomorphic normal propagation. A signed deformation or saddle theorem would still be needed to improve the excluded maximizing phase from (28) to the gravitational allowance.
