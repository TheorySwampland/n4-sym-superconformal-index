# First-trace localization at the retained fifth root

Date: 2026-10-28. Status: evaluated analytic upper bound for two actual gauge sectors; the original entropy proposition remains unresolved. The derivation awaits independent review.

At the retained fifth-root center, the complete signed integral can contribute at the proposed benchmark pressure only through
\[
 \frac23<\frac{|\operatorname{Tr}U|}{N}<\frac{49}{50}.
\]
Both complementary gauge sectors have strictly smaller upper rates. The statement holds on an explicit fixed four-phase box, retaining every higher physical source mode and the \(SU(N)\) normalization. Its original coefficient contribution has certified upper rate below \(6.083035\), while the fixed comparison is \(6.083668\ldots\).

The same estimates give a completely evaluated piecewise quadratic bound for the conditional first-mode linear-field function. They do not determine the signed pressure in the remaining intermediate trace sector.

## Physical family and imported remainder

The unit [entry](../ENTRY.md) and [current report](../output/report.md) were reread in full. Put
\[
 n=N^2,\quad \beta=\frac{\pi}{\sqrt{15}},\quad
 \zeta=e^{-2\pi i/5},\quad
 \delta_N=\frac{\beta}{n},\quad
 p_*=e^{-\beta+i\pi/5}.
\]
Use four independent phase offsets:
\[
 x=\zeta e^{-\delta_N+i\vartheta_x},\qquad
 u=\zeta^2p_*e^{\delta_N/2+i\vartheta_u},\qquad
 v=\zeta^2p_*e^{\delta_N/2+i\vartheta_v},\qquad
 p=p_*e^{i\vartheta_p},
\]
\[
 q=xuv/p
   =p_*e^{i(\vartheta_x+\vartheta_u+\vartheta_v-\vartheta_p)}.
 \tag{1}
\]
Thus the physical balance relation is exact, including the regulator. The fixed phase box and radius cap are
\[
 |\vartheta_x|,|\vartheta_u|,|\vartheta_v|,|\vartheta_p|
 \le\eta:=10^{-8},\qquad t:=\frac9{20}.
 \tag{2}
\]
For \(N\ge100000\), \(\delta_N\le\delta_c:=10^{-10}\), and all four transverse moduli are below \(t\).

Write the full letter as
\[
 f_m=x^m+g_m,\qquad
 g_m=(1-x^m)h_m,\qquad
 h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
 \tag{3}
\]
The exact original \(SU(N)\) integral is
\[
 I_N=(1-x)e^{-\sum_{m\ge1}g_m/m}
       \int_{U(N)}
       \exp\left(\sum_{m\ge1}\frac{f_m}{m}
                         |\operatorname{Tr}U^m|^2\right)dU.
 \tag{4}
\]
A gauge event depending only on \(|\operatorname{Tr}U|\) preserves the central-phase invariance underlying (4).

The all-mode input is the old unit's [finite-beta-stable-remainder.md](../../n4-sym-index-dressed-entropy/work/finite-beta-stable-remainder.md), pinned at commit fa83ee2 and used with its recorded evidence status. Our center is its complex conjugate, so its real and absolute bounds apply unchanged. At zero phase offset, with \(r=e^{-\delta}\), it proves
\[
 \operatorname{Re}(f_m-r^m)\le0
       \quad(m\ge2,\ 5\nmid m),
 \qquad
 \sum_{5\mid m}\frac{[\operatorname{Re}(f_m-r^m)]_+}{m}
       \le0.611\,\delta^2
 \tag{5}
\]
for the complete mode sequence and \(0<\delta\le\beta/100\). The earlier certificate is not rerun or independently reviewed here.

## Uniform evaluated coefficient bound

Let \(A_m(\delta,\vartheta)=\operatorname{Re}(f_m-r^m)\). The new [finite certificate](unstable-fock-certificate.py), with its saved [output](unstable-fock-certificate.json), proves at the boundary center
\[
 A_1(0,0)<2.7352,\quad
 A_2(0,0)<-2.4601,\quad
 A_3(0,0)<-1.4974,\quad
 A_4(0,0)<-0.7339.
 \tag{6}
\]
Every decimal used as a bound in this note is an exact rational.

The following allowances extend (6) to (1)–(2):
\[
 |h_m(\delta,\vartheta)-h_m(\delta,0)|
 \le244m t^m\eta,\qquad
 |g_m(\delta,\vartheta)-g_m(\delta,0)|
 \le508m t^m\eta.
 \tag{7}
\]
For the first inequality, the numerator-factor changes cost at most \(4mt^m\eta\); the denominator change costs at most \(10mt^m\eta\), since the dependent phase of \(q\) changes by at most \(4\eta\). Both denominator moduli are at least \((1-t)^2\), and
\[
 \frac4{(1-t)^2}+
       \frac{10(1+t)^2}{(1-t)^4}<244.
\]
Also \(|h_m|\le20t^m\), so multiplication by \(1-x^m\) proves the second estimate.

Along the centered regulator family, \(p=q=p_*\) is constant and \(u=v=\zeta^2p_*e^{\delta/2}\). Direct differentiation gives \(|g'_m(\delta)|\le30mt^m\). Consequently
\[
 |A_m(\delta,\vartheta)-A_m(0,0)|
 \le m\eta(1+508t^m)
       +m\delta_c(2+30t^m).
 \tag{8}
\]
The rational certificate checks that (6) plus (8) implies
\[
 \boxed{
 A_1\le a:=\frac{342}{125}=2.736,\quad
 \frac{A_2}{2}\le-\frac{123}{100},\quad
 \frac{A_3}{3}\le-\frac{499}{1000},\quad
 \frac{A_4}{4}\le-\frac{183}{1000}.}
 \tag{9}
\]

The complete remaining positive source has a small uniform allowance. Split its estimate at \(M=32\), while retaining every mode in the integral. For \(5\le m\le32\), use (5) and (7). For \(m>32\), use
\[
 [A_m(\delta,\vartheta)]_+\le |g_m|
 \le\frac{12t^m}{(1-t^m)^2}.
\]
It follows that
\[
 \sum_{m\ge5}\frac{[A_m(\delta,\vartheta)]_+}{m}
 \le0.611\,\delta_c^2+
 \eta\left(28+\frac{508t^5}{1-t}\right)
 +\frac{12t^{33}}{33(1-t)^3}
 <e:=10^{-6}.
 \tag{10}
\]
The number 32 is a proof split for continuity; (10) includes the entire infinite tail.

## Exact gauge-sector estimate

For the eigenvalue probability measure
\[
 \rho_N=\frac1N\sum_{j=1}^N\delta_{\theta_j},
 \qquad \rho_m=\frac{\operatorname{Tr}U^m}{N},
\]
the finite-rank smoothed Vandermonde inequality is
\[
 \log|\Delta|^2
 \le-N^2\sum_{m\ge1}\frac{r^m|\rho_m|^2}{m}
       -N\log(1-r)+\delta\binom N2.
 \tag{11}
\]
It follows by applying \(|1-e^{iy}|^2\le r^{-1}|1-re^{iy}|^2\) to every unordered pair. Define
\[
 \mathcal B_N=
 \frac1{N!}
 \exp\left[-N\log(1-e^{-\delta_N})
                         +\delta_N\binom N2\right],
 \qquad
 C_t=2\exp\left(\frac{12t}{(1-t)^3}\right).
 \tag{12}
\]
Here \(\log\mathcal B_N=O(N\log(N+1))\), and \(C_t\) bounds the full singlet factor in (4).

Combining (9)–(11) bounds the modulus of the complete Weyl integrand, including Haar normalization and the \(SU(N)\) factor, by
\[
 C_t\mathcal B_N
 \exp\left\{n\left[
 a|\rho_1|^2-\frac{123}{100}|\rho_2|^2
 -\frac{499}{1000}|\rho_3|^2
 -\frac{183}{1000}|\rho_4|^2+e\right]\right\}.
 \tag{13}
\]
Thus each bound below applies to the actual signed integral on the stated event.

If \(X=|\rho_1|\le2/3\), dropping the negative terms gives rate at most
\[
 a(2/3)^2+e=\frac{152}{125}+10^{-6}=1.216001.
 \tag{14}
\]

For the high-trace sector, rotate the measure so that \(\rho_1=X\ge0\). The elementary inequality \(1-\cos(my)\le m^2(1-\cos y)\) gives
\[
 \operatorname{Re}\rho_m\ge m^2X-(m^2-1).
 \tag{15}
\]
For \(X\ge49/50\), the right sides for \(m=2,3,4\) are positive. Set
\[
 V(X)=aX^2-\frac{123}{100}(4X-3)^2
       -\frac{499}{1000}(9X-8)^2
       -\frac{183}{1000}(16X-15)^2.
 \tag{16}
\]
The exact rational checks are
\[
 V''=-\frac{104211}{500}<0,\quad
 V'(49/50)=-\frac{375939}{25000}<0,\quad
 V(49/50)=\frac{2916089}{2500000}=1.1664356.
 \tag{17}
\]
Therefore (13) has rate at most \(1.1664366\) throughout \(X\ge49/50\).

Let \(I_N^{\mathrm{out}}\) be the original signed integral restricted to
\[
 |\operatorname{Tr}U|\le2N/3
 \quad\text{or}\quad
 |\operatorname{Tr}U|\ge49N/50.
\]
Equations (13)–(17) prove, uniformly on the fixed phase box,
\[
 |I_N^{\mathrm{out}}|
 \le C_t\mathcal B_N
       \exp\{n(152/125+10^{-6})\}.
 \tag{18}
\]
The common upper pressure cap \(q_*:=12161/10000=1.2161\) is therefore valid. The certificate proves
\[
 \boxed{
 q_*<P_*:=\frac{3\beta}{2},\qquad P_*-q_*>0.0006.}
 \tag{19}
\]
At the exact phase center, (5) permits \(e\to0\) in the rank limit, yielding the slightly sharper low-sector cap \(152/125\). The fixed box estimate is used below.

## Original coefficient transfer

The actual four-variable Cauchy torus has moduli
\[
 |x|=e^{-\delta_N},\quad
 |u|=|v|=e^{-\beta+\delta_N/2},\quad |p|=e^{-\beta},
\]
with dependent modulus \(|q|=e^{-\beta}\). Every rank uses a legal torus.

Let \(d_N(a)\) be its coefficient integral restricted to the phase box (2) and the gauge event in (18), after completing the signed gauge integral. For \(a=(a_1,a_2,a_3,a_4)\), the inverse monomial weight is
\[
 \exp\left[
 \beta(a_2+a_3+a_4)
 +\delta_N\left(a_1-\frac{a_2+a_3}{2}\right)\right].
 \tag{20}
\]
The second exponent is bounded on every fixed intensive-charge window and has zero quadratic rate. A fixed window has only polynomially many lattice points.

At \(\alpha_*=(5,3,3,0)\), this proves
\[
 \boxed{
 \lim_{\epsilon\downarrow0}\limsup_N
 \frac1{N^2}\log\left(1+
       \sum_{a\in W_{N,\epsilon}(\alpha_*)}|d_N(a)|\right)
 \le6\beta+q_*<\frac{\pi\sqrt{15}}2.}
 \tag{21}
\]
The certified constants are
\[
 6\beta+q_*=6.083034411168334\ldots,\qquad
 \frac{\pi\sqrt{15}}2=6.083668013960417\ldots.
\]

The exact array \(c_N-d_N\) keeps the entire complementary phase region. Within (2), it retains only \(2/3<|\operatorname{Tr}U|/N<49/50\). Since the discarded upper rate is strictly below the target, the added-one triangle inequalities imply that both original rates equal the proposed entropy if and only if both rates of this remaining array do. This equivalence assumes no preexisting positive lower bound.

The intermediate gauge sector remains substantial and its signed rate is unevaluated.

## Evaluated conditional first-field bound

The same estimates control the complete physical conditional function
\[
 \mathcal L_N(a,b)=
 \int_{U(N)}e^{a\operatorname{Tr}U+b\operatorname{Tr}U^{-1}}
 \exp\left[
 \sum_{m\ge1}\frac{x^m}{m}|\operatorname{Tr}U^m|^2+
 \sum_{m\ge2}\frac{g_m}{m}|\operatorname{Tr}U^m|^2
 \right]dU.
 \tag{22}
\]
Only the first regular source is absent. This statement fixes the actual higher-mode couplings; it does not assert their independently enlarged coupling norm from the old remainder theorem.

Throughout the phase box, \(r-\operatorname{Re}x\ge\kappa:=69/100\). Put \(L=|a+\overline b|/N\), and
\[
 K(X)=\kappa X^2+
 \frac{123}{100}(4X-3)_+^2+
 \frac{499}{1000}(9X-8)_+^2+
 \frac{183}{1000}(16X-15)_+^2.
 \tag{23}
\]
Equation (15), with positive parts when needed, proves
\[
 |\mathcal L_N(a,b)|
 \le\mathcal B_N\exp\{n[e+\Phi(L)]\},
 \qquad \Phi(L)=\max_{0\le X\le1}\{LX-K(X)\}.
 \tag{24}
\]

The maximization is evaluated explicitly. On each interval in the table,
\[
 \Phi(L)=\frac{(L+B)^2}{4A}-C.
 \tag{25}
\]

| Field interval | \(A\) | \(B\) | \(C\) |
| --- | ---: | ---: | ---: |
| \(0\le L\le207/200\) | \(0.69\) | \(0\) | \(0\) |
| \(207/200\le L\le502/75\) | \(20.37\) | \(29.52\) | \(11.07\) |
| \(502/75\le L\le100827/8000\) | \(60.789\) | \(101.376\) | \(43.006\) |
| \(100827/8000\le L\le13029/500\) | \(107.637\) | \(189.216\) | \(84.181\) |

For \(L\ge13029/500\),
\[
 \Phi(L)=L-\frac{1301}{500}.
 \tag{26}
\]
On the intervals in \(X\) bounded by \(3/4,8/9,15/16,1\), expand \(K(X)=AX^2-BX+C\). Its derivative is continuous and strictly increasing, so the maximizer is \((L+B)/(2A)\) in the corresponding interval, followed by the endpoint \(X=1\). The certificate checks every table entry and endpoint exactly.

This is a bound for the macroscopic complex-field conditional function with its full physical higher-mode bath. It does not determine cancellations in the remaining complex Laplace average.

## Certificate and boundary

Run the new finite certificate from the repository root with
~~~sh
uv run research/n4-sym-index-dressed-entropy-2/work/unstable-fock-certificate.py --output research/n4-sym-index-dressed-entropy-2/work/unstable-fock-certificate.json
~~~
The saved output is PASS at 256-bit Arb precision. Transcendental checks concern only the four physical boundary coefficients and the benchmark constants. Perturbation allowances, tail bounds, sector polynomials, and the conditional table use rational arithmetic. The imported complete higher-mode theorem supplies (5).

No numerical optimization, finite-rank sampling, or separate independent review was performed. Two actual gauge sectors on a fixed phase region have a certified entropy gap; the intermediate signed assembly remains unresolved.
