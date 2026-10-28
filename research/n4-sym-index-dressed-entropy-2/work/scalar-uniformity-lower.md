# Signed obstruction to uniform scalar-boundary pressure

Date: 2026-10-28. Fifth analytic batch. The full entry and current report were reread. The new deductions below are elementary consequences of recorded original-coefficient lower bounds; those lower bounds are imported at their stated evidence status and are not independently re-established. The universal entropy proposition remains unresolved.

## Result and scope

Let

\[
M_{N,\tau}(t)=
\sup_{\theta\in\mathbb T^4}
\left|I_N\left(e^{-\tau/N^2+i\theta_1},
te^{i\theta_2},te^{i\theta_3},te^{i\theta_4}\right)\right|,
\qquad 0<t<1,\quad\tau>0,
\tag{1}
\]

with the original balance relation \(q=xuv/p\). This is the supremum of the complete signed gauge integral, not the integral of the modulus of its gauge integrand.

The inherited high-density coefficient theorem gives a strict positive quadratic lower pressure for (1) whenever \(t\) is sufficiently close to one. More explicitly, choose any \(s_0>1\) beyond the inherited sufficiently-large threshold. Then

\[
\boxed{
-\log t<R(s_0):=
\frac\pi{2s_0}\sqrt{\frac{3s_0-1}{s_0+1}}
\quad\Longrightarrow\quad
\liminf_{N\to\infty}\frac1{N^2}\log M_{N,\tau}(t)>0.}
\tag{2}
\]

This is an actual signed obstruction, through every sufficiently large integer rank and for every fixed \(\tau>0\). The source does not supply an explicit numerical high-density threshold. Consequently (2) does not presently exclude uniform zero pressure at every \(t>e^{-\pi/2}\), nor specifically at \(t=1/4\).

At the latter fixed radius, however, a uniform zero-pressure upper bound would produce a concrete interior counterexample to the entropy proposition. The exact charge is

\[
\boxed{\alpha=\left(1,\frac{33}{125},\frac{33}{125},0\right),
\qquad \widehat s_{\mathrm{dress}}(\alpha)
=\frac{\pi\sqrt{143}}{50}.}
\tag{3}
\]

Its Cauchy upper rate under that proposed bound would be \((66/125)\log4\), strictly smaller by more than \(203/25000\). This is a conditional counterexample target, not a proved coefficient asymptotic at (3).

## Pinned input

The following old-unit statements were read at commit
\(\texttt{fa83ee2114784bf15feb4deebdc192b9a7d71d37}\), as required by the current input authority:

* [Quantitative core coefficient](../../n4-sym-index-dressed-entropy/work/quantitative-core-coefficient.md), equations (3), (21), and (22), supplies an actual original signed coefficient within bounded lattice distance of the scalar-onset charge, with lower magnitude \(c_sN^{-3}e^{(N^2-1)S(s)}\), for every sufficiently large rank and every sufficiently large fixed \(s\).
* [Scalar-dressed region](../../n4-sym-index-dressed-entropy/work/scalar-dressed-region.md), equations (3)–(4), supplies the original coefficient-window equality at every fixed positive first-electric displacement from those sufficiently high-density onsets, together with an open four-dimensional neighborhood.
* [Dressing geometry](../../n4-sym-index-dressed-entropy/work/geometry.md), equations (9)–(11), gives the exact geometric plateau for every \(s>1\). Unlike the index theorem, this geometric formula has no high-density restriction.

The [flavor-singlet result](flavor-asymptotic.md) imports the same small-temperature ordinary-core contour input. Its finite Weyl difference gives original-coefficient lower bounds at the same limiting charges; it does not extend the proved temperature range.

All inherited analytic coefficient theorems retain their recorded status, including that their new derivations await independent review. No formal saddle alone is used as a lower bound here.

## Cauchy transfer to the complete signed supremum

Put \(n=N^2\), \(\beta=-\log t\), and

\[
H(a)=a_2+a_3+a_4,
\qquad H(\alpha)=\alpha_2+\alpha_3+\alpha_4.
\]

The original four-dimensional Cauchy formula on the legal torus (1) gives, for every lattice coefficient,

\[
|c_N(a)|
\le M_{N,\tau}(t)
\exp\left(\frac{\tau a_1}{n}+\beta H(a)\right).
\tag{4}
\]

In particular, if an actual coefficient sequence satisfies \(a_N/n\to\alpha\) and

\[
\liminf_N\frac1n\log|c_N(a_N)|\ge S,
\]

then

\[
\boxed{
\liminf_N\frac1n\log M_{N,\tau}(t)
\ge S-\beta H(\alpha).}
\tag{5}
\]

The scalar penalty \(\tau a_{N,1}/n\) is only bounded in the logarithm and therefore disappears after division by \(n\). No radius move to an unphysical contour is involved.

The same conclusion follows from an original local-window lower rate \(s_-(\alpha)\ge S>0\). At a fixed window width \(\epsilon\), sum (4) over the polynomially many lattice points in the window. The resulting upper bound for that coefficient sum is

\[
\operatorname{poly}_\epsilon(n)\,M_{N,\tau}(t)
\exp\left(n\beta[H(\alpha)+3\epsilon]+O_{\alpha,\epsilon,\tau}(1)\right).
\]

Taking the rank lower limit first and then shrinking the window proves (5) with \(S=s_-(\alpha)\). The vacuum coefficient is one, so the same Cauchy formula gives \(M_{N,\tau}(t)\ge1\); a zero may therefore be added to any supremum of lower bounds.

For any set \(\mathcal K\) of charges with established lower rates \(S(\alpha)\), the full consequence is

\[
\liminf_N\frac1n\log M_{N,\tau}(t)
\ge\max\left\{0,
\sup_{\alpha\in\mathcal K}
[S(\alpha)-\beta H(\alpha)]\right\}.
\tag{6}
\]

Since \(H(\alpha)>0\) throughout the specified interior domain, the strongest positivity threshold supplied solely by these coefficient inputs is

\[
\beta<\beta_{\mathcal K}:=
\sup_{\alpha\in\mathcal K}\frac{S(\alpha)}{H(\alpha)}.
\tag{7}
\]

The proof applies separately to each fixed charge before taking the supremum. It does not assume uniformity of the source theorem over an unbounded moving charge family.

## Explicit high-density obstruction

The symmetric onset and scalar-dressed family is

\[
a_0(s)=\frac{s^3}{2},\qquad
B(s)=\frac{s^3-s}{2},\qquad
\alpha(s,a_1)=(a_1,B(s),B(s),0),
\quad a_1\ge a_0(s),
\tag{8}
\]
\[
S(s)=\frac\pi2(s-1)\sqrt{(s+1)(3s-1)},
\qquad H(s)=s^3-s.
\tag{9}
\]

The geometric identities (8)–(9) hold for every \(s>1\). The original index lower bound is established only for sufficiently large fixed \(s\). At the onset, the pinned quantitative theorem gives the pointwise coefficient sequence needed for (5). Beyond the onset, the pinned dressed theorem gives the equivalent window input. Thus for any fixed valid \(s_0\),

\[
\boxed{
\liminf_N\frac1n\log M_{N,\tau}(t)
\ge\max\left\{0,\sup_{s\ge s_0}
[S(s)-\beta H(s)]\right\}.}
\tag{10}
\]

An arbitrary fixed positive amount of scalar dressing does not change this bound, because it changes neither \(S(s)\) nor \(H(s)\).

The entropy-to-transverse-charge ratio simplifies to

\[
R(s)=\frac{S(s)}{H(s)}
=\frac\pi{2s}\sqrt{\frac{3s-1}{s+1}},
\qquad
\frac{R'(s)}{R(s)}
=\frac{1-3s^2}{s(3s-1)(s+1)}<0.
\tag{11}
\]

Consequently \(R(s_0)\) is exactly the positivity threshold of the displayed family \(s\ge s_0\). This proves (2), and shows that taking the anchor to arbitrarily high density makes this particular threshold smaller:

\[
R(s)\sim\frac{\pi\sqrt3}{2s}\longrightarrow0.
\tag{12}
\]

The full optimized lower bound in (10) is also elementary. Define the anchor temperature

\[
\nu(s)=\frac\pi{\sqrt{(s+1)(3s-1)}}.
\]

Direct differentiation gives

\[
S'(s)=\nu(s)H'(s),\qquad H'(s)=3s^2-1>0,
\qquad R(s)=\nu(s)\frac{3s-1}{2s}.
\tag{13}
\]

For \(0<\beta\le\nu(s_0)\), the supremum in (10) is attained at

\[
s_\beta=\frac{-1+\sqrt{4+3\pi^2/\beta^2}}3\ge s_0,
\tag{14}
\]

and its value is

\[
P_0(s_\beta)
=S(s_\beta)-\beta H(s_\beta)
=\frac\pi2(s_\beta-1)^2
\sqrt{\frac{s_\beta+1}{3s_\beta-1}}>0.
\tag{15}
\]

For \(\beta>\nu(s_0)\), the maximizing displayed anchor is \(s_0\); its lower bound remains positive precisely until \(\beta=R(s_0)\). In particular, the actual signed torus supremum obeys the small-\(\beta\) lower asymptotic

\[
\liminf_{\beta\downarrow0}\beta^2
\left[\liminf_{N\to\infty}\frac1{N^2}
\log M_{N,\tau}(e^{-\beta})\right]
\ge\frac{\pi^3}{6\sqrt3}.
\tag{16}
\]

This coefficient-derived obstruction has no saddle-contribution assumption. It is compatible with cancellation inside the gauge integral and only says that its completed value must be large at some physical phase on the torus.

## Ordinary-core and flavor input

For the pinned ordinary-core tube, (6) also applies with

\[
\alpha(b)=-\nabla P(b),\qquad S(b)=P(b)+b\cdot\alpha(b),
\]

through its stated sufficiently small-temperature range. This gives any additional obstruction satisfying \(\beta<S(b)/H(\alpha(b))\). However, the tube and its temperature threshold are not specified by a numerical bound in that input. It cannot certify coverage of the entire interval \(0<\beta<\pi/2\) by inserting an unproved finite-temperature endpoint.

The rectangular flavor-singlet lower bound is a finite alternating Weyl difference of nearby original weight coefficients. Its magnitude therefore forces at least one of those finitely many original coefficients to have the same quadratic rate. The shifts are bounded and leave the limiting \(H\) unchanged. Applying (5) gives the same ordinary-core obstruction \(S_\nu-2\beta a_\nu\) at \((a_\nu,a_\nu,a_\nu,0)\). It does not provide a new low-charge family or remove the small-temperature restriction.

Thus (7) is the exact general threshold statement available from all the recorded lower inputs, while (11)–(15) evaluate it sharply for the explicit symmetric family. No certified numerical value for the endpoint of the full known-region threshold is asserted.

## Conditional finite-radius counterexample

Independently of any index lower bound, the exact geometric family satisfies

\[
\lim_{s\downarrow1}R(s)=\frac\pi2.
\tag{17}
\]

Therefore, for any fixed \(t>e^{-\pi/2}\), equivalently \(\beta<\pi/2\), one can choose a fixed \(s>1\) with \(R(s)>\beta\), and then any \(a_1>a_0(s)\). The charge (8) is in the interior domain and is strictly scalar-dressed. If one proved

\[
\limsup_N\frac1{N^2}\log M_{N,\tau}(t)\le0,
\tag{18}
\]

the original Cauchy upper bound would imply

\[
s_+(\alpha(s,a_1))\le\beta H(s)<S(s)
=\widehat s_{\mathrm{dress}}(\alpha(s,a_1)),
\tag{19}
\]

which is a genuine interior counterexample to the universal equality.

A concrete rational choice is

\[
t=\frac14,\qquad s=\frac65,\qquad
a_0=\frac{108}{125},\qquad B=\frac{33}{125},\qquad a_1=1.
\]

The exact maximizing core and its positive dressing are

\[
(q_1,q_2,q_3,j_1,j_2)
=\left(\frac{71}{100},\frac{11}{100},\frac{11}{100},
\frac{77}{500},\frac{77}{500}\right),
\qquad
r=\left(\frac{17}{125},0,0,0,0\right).
\tag{20}
\]

Its area variable is \(A=143/10000\), giving exactly (3). Moreover,

\[
S_*^{\mathrm{small}}=\frac{\pi\sqrt{143}}{50}
>\frac{18683}{25000},
\qquad
\frac{66}{125}\log4<\frac{462}{625}
=\frac{18480}{25000}.
\tag{21}
\]

The first inequality uses \(\pi>157/50\) and \(\sqrt{143}>119/10\); the second uses \(\log4<7/5\). Hence the gap in (19) exceeds \(203/25000\). The positive coordinates and zero spin difference place (3) strictly inside the specified domain, and \(a_1-a_0=17/125>0\) puts it strictly beyond scalar onset.

The index lower theorem has not been proved at \(s=6/5\). That missing lower theorem is irrelevant to the conditional implication (18)–(21), but it is essential when claiming an obstruction to the proposed zero-pressure upper bound itself. At present, the inherited lower bounds rigorously obstruct that upper bound near \(t=1\); they do not establish or exclude it at \(t=1/4\).
