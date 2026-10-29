# Fixed prefix boundary-energy gap

Date: 2026-10-28. Bounded continuation of the fifteenth batch. **At the legal fixed graph size \(\varepsilon=1/10\), a strictly positive physical profile has complete source action minus the coupled-boundary Dirichlet lower bound greater than \(299/10000>27/1000\).** Thus that boundary-energy relaxation alone cannot prove the requested fixed-step cap. The calculation does not bound the full interior charge energy from above, and is not an obstruction to the actual fixed contour or a lower bound for its signed current.

No old result was rerun or edited. This is one explicit profile and one fixed graph size, with exact rational interval arithmetic and complete analytic tails. No parameter scan is used. The exact center-sewing result remains separate.

## Physical profile

Take the native boundary values
\[
x=i,\qquad u=v=it,\qquad
p=q=te^{-i\pi/4},\qquad t=\frac14,
\qquad \varepsilon=\frac1{10},
\]
\[
z(\theta)=e^{i\theta+\varepsilon\sin\theta}.
\tag{1}
\]
They are the limits of the original strict-radius family. The scalar contour theorem permits this fixed size for \(100\delta<\varepsilon\); the original rank and SU prefactors have vanishing quadratic logarithms as \(\delta\to0\).

Set \(b=3/5,\ c=7/100\). On \(-\pi/4\le\phi\le\pi/4\), define the four-periodic background
\[
a(\phi)=2b\cos\phi-2c\cos2\phi+s,
\qquad
s=1-\frac4\pi(\sqrt2\,b-c)>0.
\]
Extend \(a\) with period \(\pi/2\), and put
\[
d\rho(\theta)=\frac{a(\theta)+2b\cos\theta+2c\cos2\theta}{2\pi}\,d\theta.
\tag{2}
\]
The background has mean one, so this is normalized. It is strictly positive: on a folded quarter interval, the four numerator values are
\[
4b\cos\phi+s,\qquad s,
\]
\[
(\cos\phi-\sin\phi)
 [2b-4c(\cos\phi+\sin\phi)]+s,
\]
\[
(\cos\phi+\sin\phi)
 [2b-4c(\cos\phi-\sin\phi)]+s.
\tag{3}
\]
Here \(\cos\phi\ge|\sin\phi|\), \(2b>4\sqrt2\,c\), and \(s>0\).

Its exact real Fourier moments are
\[
p_0=1,\quad p_1=b,\quad p_2=c,
\]
\[
p_{4j}=\frac4\pi(-1)^{j+1}
\left[\frac{\sqrt2\,b}{16j^2-1}
-\frac{c}{4j^2-1}\right]\quad(j\ge1),
\qquad p_{-m}=p_m,
\tag{4}
\]
and every other \(p_m\) vanishes. The profile is even. Hence the graph moments satisfy
\[
T_m=\int z(\theta)^m\,d\rho(\theta)
=\int z(\theta)^{-m}\,d\rho(\theta).
\tag{5}
\]
This is a genuine all-singleton profile in the complete prefix gas. Paired quantiles realize it through all integer ranks, with the original higher moments retained.

## Entire source and retained saddle

Use the complete physical regular letters
\[
g_m=(1-i^m)\left[
1-\frac{(1-(it)^m)^2}
{(1-(te^{-i\pi/4})^m)^2}\right].
\tag{6}
\]
On (5), the full signed saddle exponent per \(N^2\) is
\[
\mathcal A(\rho)
=\operatorname{Re}\sum_{m\ge1}\frac{g_mT_m^2}{m}.
\tag{7}
\]
In particular its first term is the actual
\(g_1(P_1+P_{-1})^2/4\), rather than a neutral replacement: \(P_1=P_{-1}\) for this even profile. The certificate gives
\[
T_1\in
[0.600750312565112,\ 0.600750312565113]
+i[0.046557572231455,\ 0.046557572231456].
\tag{8}
\]
Since \(\operatorname{Re}g_1>0\), the branch with
\(\operatorname{Re}\sqrt{g_1}>0\) has
\(\operatorname{Re}\sqrt{g_1}>|\operatorname{Im}\sqrt{g_1}|\).
Equation (8) therefore makes the actual saddle indicator
\(\operatorname{Re}(\sqrt{g_1}(P_1+P_{-1}))>0\) nonzero. The polynomial factor \(\sqrt\pi w\) has no quadratic cost.

The coupled-boundary lower bound from the full scalar energy, with both exterior/interior regions and the harmonic minimum in the annulus retained, is
\[
\mathcal E_{\mathrm{bdry}}(\rho)
=\sum_{m\ge1}\frac{1-\cos(m\pi/2)}{m}
\left[
(1-\tanh(m\varepsilon))(\operatorname{Re}T_m)^2
+(\coth(m\varepsilon)-1)(\operatorname{Im}T_m)^2
\right].
\tag{9}
\]
This is the complete boundary-mode series, not just its first and second terms. It follows from the exact coupled annular inequality in [large-singleton-resummation.md](large-singleton-resummation.md).

Define the relaxed action
\[
\mathcal F_{\mathrm{bdry}}(\rho)
=\mathcal A(\rho)-\mathcal E_{\mathrm{bdry}}(\rho).
\tag{10}
\]
The true scalar Dirichlet energy is at least (9), so (10) is an upper relaxation of the actual real exponent. A positive lower bound for (10) is not a positive lower bound for that actual exponent.

## Exact finite certificate and complete tail

The certificate is [fixed-prefix-certificate.py](../tmp/fixed-prefix-certificate.py). It uses integers and outward-rounded rational intervals throughout. The interval for \(\pi\) comes from the alternating Machin formula, and the interval for \(\sqrt2\) is verified by integer squaring. No floating-point value is an input to the final certificate.

For \(m\le40\), the graph moment is evaluated by the finite Taylor formula
\[
T_m=
\sum_{j=0}^{50}
\frac{(m\varepsilon)^j}{j!(2i)^j}
\sum_{a=0}^{j}(-1)^a\binom ja p_{m+j-2a}
+\mathcal R_m,
\]
\[
|\mathcal R_m|
\le55\,\frac{(m\varepsilon)^{51}}{51!}.
\tag{11}
\]
The bound uses \(m\varepsilon\le4\), positivity and unit mass of (2), and the certified inequality \(e^4<55\).

Both infinite tails are bounded analytically. Write the density numerator in (2) as \(f\). It is continuous and piecewise twice differentiable. On each piece,
\[
|f'|\le4b+8c,\qquad |f''|\le4b+16c.
\]
There are four derivative jumps, each of magnitude
\(2\sqrt2\,b-8c\). Twice integrating by parts against
\(e^{m(i\theta+\varepsilon\sin\theta)}\), using
\(|i+\varepsilon\cos\theta|\ge1\), gives
\[
|T_m|\le\frac{6e^{m\varepsilon}}{m^2}.
\tag{12}
\]
For example, the integration-by-parts constant is bounded by
\[
(4b+16c)+3\varepsilon(4b+8c)
+(\varepsilon+3\varepsilon^2)
+\frac{4(2\sqrt2\,b-8c)}{2\pi}<6.
\]
Thus the entire omitted scalar boundary energy after \(M\) is at most
\[
\sum_{m>M}\mathcal E_{\mathrm{bdry},m}
\le
\frac{36}
{M^4[1-e^{-2(M+1)\varepsilon}]}.
\tag{13}
\]
The complete physical source tail uses \(|g_m|\le16t^m\) and
\(|T_m|\le e^{m\varepsilon}\):
\[
\left|\sum_{m>M}\frac{g_mT_m^2}{m}\right|
\le
\frac{16(te^{2\varepsilon})^{M+1}}
{(M+1)(1-te^{2\varepsilon})}.
\tag{14}
\]
In particular the all-mode calculation is not a first-mode or finite-head approximation.

At \(M=40\), the exact interval output is
\[
\mathcal A_{\le40}\in
[0.392656504371453,\ 0.392656504371454],
\]
\[
\mathcal E_{\mathrm{bdry},\le40}\in
[0.362741039363326,\ 0.362741039363327],
\]
\[
\mathcal E_{\mathrm{bdry},>40}
\le0.000014066363377,
\]
with the source tail below \(10^{-15}\). Including both complete tails gives
\[
\boxed{
\mathcal F_{\mathrm{bdry}}(\rho)
\in[0.029901398644750,\ 0.029915465008128],
\qquad
\mathcal F_{\mathrm{bdry}}(\rho)>
\frac{299}{10000}>\frac{27}{1000}.
}
\tag{15}
\]
The interval contains all moment truncation and transcendental-constant errors. The helper verifies the strict rational comparison in (15).

## Precise consequence and remaining gap

The density (2) is an allowed full physical profile in the \(L=1\) part of the complete fixed-step cycle, and its true saddle factor is active. An occupationwise uniform real-exponent estimate based only on (9) must include this profile. Thus that boundary-energy relaxation cannot alone establish a cap below \(27/1000\) at \(\varepsilon=1/10\); a coherent signed estimate is not excluded.

To reach that cap on this profile, the unretained interior charge energy beyond the harmonic annular minimum would have to supply more than
\[
\frac{299}{10000}-\frac{27}{1000}
=\frac{29}{10000}
\tag{16}
\]
at quadratic scale. The full scalar annular energy may indeed supply it. This calculation neither estimates that excess from above nor rules out a stronger fixed-graph argument.

No conclusion is drawn for other fixed amplitudes, for a signed occupation cancellation, or for the original native pressure. The bounded continuation ends with the certified obstruction to this specific complete boundary-energy relaxation; the actual fixed-step full-energy maximum remains unresolved.
