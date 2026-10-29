# Complete scalar complement and coherent normal amplitude

Date: 2026-10-28. Fourteenth analytic batch, starting at `937bbcf`. Status: a signed asymptotic for the entire scalar packet after three original charge extractions, an exact ordinary zero rate for the whole unit-root principal part in the original four-charge norm, and a finite all-field comparison on the complete unstable region. The assigned outside-band scalar-packet array inherits the new complete original upper ceiling from the two-radius theorem. Its signed rate remains unknown. The universal entropy equality remains unresolved. New derivations await independent review.

The full [entry](../ENTRY.md), [coordination](../tmp/fourteenth-coordination.md), and specified question were read. The Markdown style skill is applied. The route's two companion records are [the coherent convolution](scalar-convolution-cancellation.md) and [the finite-wall comparison](scalar-coherent-residual.md). No numerical scan, unchanged-proof rerun, shared-report edit, or commit was performed.

## Result

Put

\[
n=N^2,\qquad b=\frac{544}{3375},\qquad
\alpha_\star=(1,b,b,0),\qquad
S_\star=\frac{8\pi\sqrt2}{75}.
\tag{1}
\]

The coherent result is a uniform signed asymptotic. For every fixed interval \(0<b_-<b_+<1/2\), every integer \(b_-n\le L\le b_+n\), and \(r_N=1-N^{-12}\),

\[
\boxed{
[u^Lv^Lp^0]I_N(r_N,u,v,p)
=-2(N-1)\tau(L)(1-r_N)
\prod_{j=2}^N(1-r_N^j)^{-1}
\bigl(1+O(N^{-1})\bigr).
}
\tag{2}
\]

Here \(\tau(L)\) is the number of positive divisors of \(L\). The entire higher-source remainder is included in the uniform relative error. Every scalar-polynomial layer and gauge contribution is summed before (2). Because \(2L<n\), the entire auxiliary outer current is identically absent after these three transverse extractions. Thus (2) also evaluates the whole scalar determinant-pole packet at the specified transverse charges. It is eventually negative and has exact ordinary raw quadratic rate zero.

Let \(p_N^{(1)}(a)\) be the original scalar Taylor coefficient of the **whole** \(x=1\) principal part of the transverse coefficient function. For every fixed \(\kappa>0\), its complete four-charge norm obeys

\[
\boxed{
\lim_{N\to\infty}\frac1n
\log\|p_N^{(1)}\|_{\kappa,\alpha_\star}=0,
\qquad
\|d_N\|_{\kappa,\alpha}^2
=\sum_{a\in\mathbb Z^4}|d_N(a)|^2
e^{-2\kappa|a-n\alpha|^2/n}.
}
\tag{3}
\]

Its ordinary local-window rate is likewise zero through all integer ranks, before the window shrinks. The upper deletion of this entire principal part was already available in [four-charge localization](four-charge-localization.md). The new part is an ordinary lower rate for the complete coefficient polynomial, without a nonvanishing assumption on an individual coefficient. The proof also gives a direct upper estimate for all normal jets and all four-charge tails.

The assigned outside-band scalar packet is a different current. Its complete coefficient array \(s_N^{\mathrm{out}}\) inherits the improved original bound proved in [strong-phase-pressure.md](strong-phase-pressure.md):

\[
\boxed{
s_+(s^{\mathrm{out}};\alpha_\star)<\frac{183}{250},
\qquad
\limsup_N\frac1n\log\bigl(1+\|s_N^{\mathrm{out}}\|_{\kappa,\alpha_\star}\bigr)
<\frac{733}{1000},\quad\kappa\ge4096.
}
\tag{4}
\]

This is a transfer of one complete original improvement through an exact coefficient identity, proved below. It is not a new independent original ceiling. It still lies above \(S_\star\). Neither (2) nor (3) is assigned to this physical phase mask.

## Exact assigned current

Keep the original balanced source and SU subtraction:

\[
q=xuv/p,\qquad f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad \chi_m(U)=|\operatorname{Tr}U^m|^2-1.
\tag{5}
\]

The inherited [complete scalar-pole construction](singlet-boundary-asymptotic.md) gives

\[
I_N=S_N^{\mathrm{sc}}+O_N.
\tag{6}
\]

The auxiliary marker acts only on the finite alphabet \((1-p)(1-q)f\); its derivative-bearing background remains frozen at the physical endpoint. The scalar packet contains every repeated and confluent scalar determinant pole and the full gauge integral. The outer current contains the entire assigned auxiliary outer circle.

The [controlled phase band](scalar-pole-asymptotic.md) lives on the one physical torus

\[
|x|=\rho_N=e^{-1/\log(N+e)},\qquad
|u|=|v|=|p|=\frac14,\qquad q=xuv/p,
\tag{7}
\]

and is

\[
\mathcal P=\left\{
\operatorname{dist}(\arg x,2\pi\mathbb Z)\le\frac1{2000},\quad
\operatorname{dist}(\arg u+\arg v,2\pi\mathbb Z)\le\frac1{2000}
\right\}.
\tag{8}
\]

Write \(s_N^{\mathrm{in}}\) and \(s_N^{\mathrm{out}}\) for the full original four-charge Cauchy arrays of \(S_N^{\mathrm{sc}}\) restricted to \(\mathcal P\) and its complement **on (7)**. Then

\[
\boxed{c_N=s_N^{\mathrm{in}}+s_N^{\mathrm{out}}+o_N.}
\tag{9}
\]

The established inside-band upper rate is strictly below \(S_\star-1/40\), both locally and for every fixed \(\kappa\ge4096\). The full outer array vanishes in sufficiently small target windows and has an exponentially negative ordinary Gaussian upper rate at those strengths. These controls include all complementary pole and gauge contributions assigned in (6).

After a **complete** transverse extraction, there is also the exact identity

\[
[u^Bv^Cp^D]S_N^{\mathrm{sc}}(x)
=[u^Bv^Cp^D]I_N(x)
\quad\text{if }H:=B+C+D<n.
\tag{10}
\]

It follows from the outer support condition. The sharp finite convolution in [scalar-pole-completion.md](scalar-pole-completion.md) therefore remains available in that range:

\[
[x^Au^Bv^Cp^D]S_N^{\mathrm{sc}}
=\int_{U(N)}\sum_{j=0}^{H+\min(B,C)+1}
Q_j(U)\,h_{A-j}[U\otimes U^{-1}]\,dU,
\tag{11}
\]

where

\[
\sum_jQ_j(U)x^j
=(1-x)[u^Bv^Cp^D]
\exp\!\left[\sum_{m\ge1}\frac{g_m}{m}\chi_m(U)\right].
\]

Equation (10) permits a scalar contour change of the complete transverse coefficient function. It does not permit carrying the transverse phase restriction (8) through that extraction or radius change.

## Complete coherent scalar amplitude

The new signed asymptotic uses a positive scalar measure only to keep the scalar convolution coherent. For \(0<r<1\), define

\[
d\nu_{N,r}(U)
=\frac{\det(1-r,U\otimes U^{-1})^{-1}}{Z_N^U(r)}\,dU,
\qquad
Z_N^U(r)=\prod_{j=1}^N(1-r^j)^{-1}.
\tag{12}
\]

For the complete regular-source coefficient polynomial \(P_{N;B,C,D}(U;r)\), the exact identity is

\[
\mathcal F_{N;B,C,D}(r)
:=[u^Bv^Cp^D]I_N(r,u,v,p)
=Z_N^{\mathrm{SU}}(r)\,
\mathbb E_{\nu_{N,r}}P_{N;B,C,D}(U;r).
\tag{13}
\]

The Weyl density of \(\nu_{N,r}\), after normalization, is the flat eigenangle density multiplied by

\[
\prod_{i<j}\left(1-
\frac{(1-r)^2}{|1-r e^{i(\phi_i-\phi_j)}|^2}\right).
\tag{14}
\]

Its total variation from the flat measure is \(O(N^2(1-r))\). Therefore, uniformly in **every** positive mode,

\[
\mathbb E_{\nu_{N,r}}\chi_m=N-1+O(N^4(1-r)).
\tag{15}
\]

For a supported transverse grade \(H\), use the legal radii \(|u|=|v|=|p|=e^{-1/(H+1)}\) only to estimate its already specified coefficient. The full regular-source exponent \(\mathscr S=\sum_m g_m\chi_m/m\) satisfies

\[
|\mathscr S|\le K_{N,H}:=10(1-r)n(H+1)^2,
\]
\[
\left|[u^Bv^Cp^D](e^{\mathscr S}-1-\mathscr S)\right|
\le\frac e2 K_{N,H}^2e^{K_{N,H}}.
\tag{16}
\]

This is a bound for the entire higher-source sum. There is no retained source cutoff. At \((B,C,D)=(L,L,0)\), the exact linear coefficient is

\[
[u^Lv^Lp^0]\mathscr S
=-\sum_{m\mid L}\frac{r^{L-m}(1-r^{2m})}{m}\,\chi_m(U).
\tag{17}
\]

All allowed divisors and both contributing numerator terms occur. At \(1-r=N^{-12}\) and \(L\asymp n\), (16) is \(O(N^{-12})\), while the expectation of (17) is

\[
-2(1-r)(N-1)\tau(L)\bigl(1+O(N^{-9})\bigr),
\tag{18}
\]

with magnitude at least a constant times \(N^{-11}\). Equations (13), (16), and (18) prove (2), including its sign and relative error. The companion gives the complete estimates and their uniform constants.

The logarithm of the magnitude in (2) is

\[
11N\log N+N+O(\log N)=o(N^2).
\tag{19}
\]

This evaluates a complete signed transverse coefficient function, with every scalar degree still present. It does not identify its value with any individual scalar coefficient at \(A\asymp n\).

## Whole unit-root principal part

The scalar-normalized numerator

\[
\mathcal B_{N;B,C,D}(x)
=D_N(x)\mathcal F_{N;B,C,D}(x),\qquad
D_N(x)=\prod_{j=2}^N(1-x^j),
\tag{20}
\]

is a polynomial of degree at most \(NH+\min(B,C)\). The established harmonic-degree theorem supplies this bound; no scalar recurrence is presumed to stabilize at \(A=O(N^2)\).

At \(L>0\), exact differentiation of (17), followed by the fixed-rank flat limit of (14), gives

\[
\boxed{
\mathcal B_{N;L,L,0}(1)=0,\qquad
\mathcal B'_{N;L,L,0}(1)=2(N-1)\tau(L).
}
\tag{21}
\]

The highest pole of the whole unit-root principal part consequently has order \(N-2\) and coefficient

\[
\operatorname{PP}_{x=1}\mathcal F_{N;L,L,0}
=\sum_{s=1}^{N-2}a_{N,L,s}(1-x)^{-s},\qquad
a_{N,L,N-2}=-\frac{2(N-1)\tau(L)}{N!}.
\tag{22}
\]

All lower normal coefficients stay in this expression. Its scalar Taylor coefficient is a polynomial of exact degree \(d=N-3\):

\[
p_{N,L}^{(1)}(A)
=\sum_{s=1}^{N-2}a_{N,L,s}\binom{A+s-1}{s-1}.
\tag{23}
\]

For any nonnegative integer \(A_0\) and positive integer step \(h\), the full finite difference is

\[
\boxed{
\Delta_h^{N-3}p_{N,L}^{(1)}(A_0)
=-\frac{2(N-1)\tau(L)}{N!}h^{N-3}.
}
\tag{24}
\]

The absolute sum of its difference weights is \(2^{N-3}\). Choose \(L\) nearest \(bn\), take \(h\asymp\sqrt N\), and place the whole \(N-2\) point progression inside \(|A-n|\le N^{3/2}\). At least one of its **complete** coefficients then has logarithmic magnitude at least

\[
-\frac12N\log N-O(N).
\tag{25}
\]

Its four-charge Gaussian penalty is only \(O_\kappa(N)\). This proves the ordinary lower half of (3), retaining every lower normal jet and every integer rank. It does not require one chosen coefficient to remain nonzero.

For the upper half, the companion controls the actual finite polynomial (20) on a shrinking real interval by (13) and (16), then extends that control to a complex disc by a finite-degree Chebyshev estimate. One contour enclosing only \(x=1\) retains all normal jets. It gives, for every supported original charge \(a=(A,B,C,D)\),

\[
\log|p_N^{(1)}(a)|
\le C N\log(N+e)+4N\log(H+1)+\frac{A+1}{20n}.
\tag{26}
\]

Unsupported charges are zero. Since \(\log(H+1)\le\log(n+1)+H/n\), complete four-dimensional Gaussian square completion bounds the full norm by \(e^{O_{\kappa,\alpha}(N\log N)}\). Every remote charge tail is included. Equations (25)–(26) prove (3) and the corresponding ordinary local-window limit.

This supplies a precise complete component with zero rate. In the exact decomposition

\[
\mathcal F_{N;\beta}
=\operatorname{PP}_{x=1}\mathcal F_{N;\beta}
+\mathcal R_{N;\beta}^{(1)},\qquad
c_N=p_N^{(1)}+r_N^{(1)},
\tag{27}
\]

the remainder includes every nonunit scalar root and the whole polynomial part. At positive entropy, removing the unit-root array preserves the original equality test. That preservation is not an evaluation of \(r_N^{(1)}\).

## Finite all-field comparison on the unstable region

The second companion controls the complete signed residual

\[
U_N=I_N-\frac{\mathcal A}{D_N},\qquad
\mathcal A=e^{-\sum_mg_m/m}\prod_m(1-h_m)^{-1}.
\tag{28}
\]

The exact reference in (28) has zero original local and fixed-strength complete Gaussian pressure. The full residual therefore retains the original coefficient pressure. Its finite-wall representation is canonical before any Gaussian integration.

The earlier complete creation displacement led to a divergent Gaussian norm in unstable modes. A field-dependent partial displacement controls the entire radial Gaussian integral. At a strict physical tuple, for \(\gamma_m=e^{i\phi_m}\) with \(\mu_m=\cos\phi_m>0\), put

\[
\mathcal B_m
=\frac{|g_m|+\operatorname{Re}(\gamma_mg_m)}{|1-x^m|^2},
\qquad
\mathcal C_m=|1-x^m|\sqrt{2\mathcal B_m/m}.
\tag{29}
\]

The optimized displacement exponent at field radius \(r\) is

\[
F_{N,m}(r)=\min_{0\le t\le1}
\{t^2\mathcal B_mr^2+N(1-t)\mathcal C_mr\}.
\tag{30}
\]

It is quadratic up to \(r=N\mathcal C_m/(2\mathcal B_m)\) and linear minus a constant afterwards. Thus

\[
J_{N,m}=2\int_0^\infty
r\,e^{-\mu_mr^2+F_{N,m}(r)}\,dr<\infty
\tag{31}
\]

for every field parameter, including the entire unstable region. No high-field piece is omitted. The original full current obeys

\[
|I_N|\le
|(1-x)e^{-\sum_mg_m/m}|\,
\prod_{j=1}^N(1-|x|^j)^{-1}\prod_{m\ge1}J_{N,m}.
\tag{32}
\]

Its exact one-mode comparison pressure and its phase optimum are

\[
\mathcal R_m(\phi)
=\frac{[|g_m|+\operatorname{Re}(e^{i\phi}g_m)
-\cos\phi\,|1-x^m|^2]_+}{2m\cos\phi},
\]
\[
\boxed{
\inf_{|\phi|<\pi/2}\mathcal R_m(\phi)
=\frac{[\operatorname{Re}(f_m-1)+(1-|x|^{2m})/2]_+}{m}.
}
\tag{33}
\]

The companion proves completion of every physical mode on the slow scalar-radius sequence, with only \(e^{O((\log N)^2)}\) total prefactor. It optimizes every diagonal covariance-preserving rescaling and every field-dependent creation displacement **within its full Toeplitz-symbol norm bound**. The optimized boundary pressure is exactly

\[
\sum_{m\ge1}\frac{[\operatorname{Re}(f_m-1)]_+}{m}.
\tag{34}
\]

Hence the formerly divergent comparison is now finite on the complete current, but it retains the familiar real-energy loss. This calculation gives no signed improvement of that energy bound. Correlations among the Toeplitz symbol's Fourier phases were removed at a specific triangle step before (30); a future signed estimate must preserve information lost there or leave this comparison class.

## Transfer to the complete outside packet

The pointwise estimate (32) concerns the original full current and therefore (28). It does not directly bound the outside scalar packet pointwise: its assigned whole outer current need not be small there. The route to that array is the exact coefficient identity (9).

Write \(u_N\) and \(b_N\) for the coefficient arrays of \(U_N\) and \(\mathcal A/D_N\). Then

\[
\boxed{
s_N^{\mathrm{out}}
=c_N-s_N^{\mathrm{in}}-o_N
=u_N+b_N-s_N^{\mathrm{in}}-o_N.
}
\tag{35}
\]

Each array on the right is complete. The norm triangle inequality transfers any complete original upper bound to \(s_N^{\mathrm{out}}\), together with the known inside and outer error rates. Apply the new two-radius theorem to \(c_N\). Its exact constants are

\[
C_1=\frac{91}{432}+\frac1{5000},\quad\beta_1=\log5,
\qquad
C_2=\frac3{25}+\frac1{30000},\quad\beta_2=\log(20/3).
\tag{36}
\]

It bounds the complete original local rate by
\(\max_j(C_j+2b\beta_j)<183/250\), and its full Gaussian rate by

\[
\max_{j=1,2}\left(C_j+2b\beta_j+\frac{3\beta_j^2}{4\kappa}\right)
<\frac{733}{1000},\qquad\kappa\ge4096.
\tag{37}
\]

Both are larger than the inherited inside-band error ceiling, while the outer error is negligible. Equations (35)–(37) prove (4). No physical phase mask is transported between the two-radius theorem and the fixed torus (7); (35) is an identity of already completed coefficient arrays.

This is the strongest current complete upper bound for the assigned outside packet. The finite-wall result separately explains why the diagonal displacement comparison does not improve its signed pressure. The coherent normal asymptotic gives additional exact information about the full scalar packet, but does not decompose into the physical masks in (8).

## Remaining coefficient problem

The new signed formula (2) completes all three transverse extractions and controls its entire higher-source remainder. Formula (3) completes a component of the original four-charge norm, including a nonzero ordinary lower rate. Neither determines the fourth canonical extraction of the full current at \(A\asymp N^2\).

The degree of the full numerator (20) can be of order \(NH\), hence \(N^3\) at the target. The value and first normal derivative at one do not determine scalar coefficients in the target window. The nonunit-root and polynomial complement in (27) remains essential. Its cancellation with the unit-root contribution is kept in the exact identity, and it has no evaluated signed target rate.

The physical outside-band current in (9) is likewise retained in full. A unit-root principal-part projection is a coefficient operation rather than a restriction of the physical scalar angle. Its intersection with (8) is not assumed. The next useful advance must either control the fourth extraction of the complete coherent convolution, or estimate the complete complementary physical phase current with its assigned outer term. Another normal maximum or an isolated residue cannot supply that conclusion.

The outside-packet upper ceiling (4) remains above the fixed gravitational target. No new original equality region, positive original lower rate, or entropy counterexample follows.
