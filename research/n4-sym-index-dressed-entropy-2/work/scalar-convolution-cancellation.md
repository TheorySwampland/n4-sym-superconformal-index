# Coherent scalar convolution at the Casimir boundary

Date: 2026-10-28. Fourteenth analytic batch, after commit `937bbcf`. Status: a uniform signed asymptotic after all three transverse charge extractions, with the entire higher-source remainder controlled; and an exact ordinary zero rate for the complete unit-root principal part in the original four-charge norm. The nonunit-root and polynomial complement remains unevaluated at the target. The unit entry and fourteenth coordination were read. No numerical scan, isolated scalar residue, independent review, shared-report edit, or commit was performed.

## Result

Let

\[
n=N^2,\qquad
b=\frac{544}{3375},\qquad
\alpha_\star=(1,b,b,0),\qquad
\delta_N=N^{-12},\qquad r_N=1-\delta_N,
\]
\[
Z_N^{\rm SU}(x)=\prod_{j=2}^N(1-x^j)^{-1},
\qquad
\mathcal F_{N,L}(x)=[u^Lv^Lp^0]I_N(x,u,v,p).
\tag{1}
\]

Write \(\tau(L)\) for the number of positive divisors of \(L\). For every fixed \(0<b_-<b_+<1/2\), uniformly over the integers \(b_-n\le L\le b_+n\),

\[
\boxed{
\mathcal F_{N,L}(r_N)
=-2(N-1)\tau(L)\delta_N Z_N^{\rm SU}(r_N)
\left(1+O(N^{-1})\right).}
\tag{2}
\]

This is the coherent sum of every scalar-polynomial layer and every gauge contribution, after the complete three transverse coefficients have been extracted. It is eventually negative. In particular,

\[
\boxed{
\frac1n\log|\mathcal F_{N,L}(r_N)|\longrightarrow0.}
\tag{3}
\]

Since \(2L<n\), the entire auxiliary outer current is exactly absent after this transverse extraction. Thus (2) is also an asymptotic for the complete retained scalar determinant-pole packet at these three charges, including its frozen derivative background and every repeated pole.

There is a separate original four-charge conclusion. Let \(p_N^{(1)}(A,B,C,D)\) be the scalar Taylor coefficient of the **entire** \(x=1\) principal part of \([u^Bv^Cp^D]I_N\). At the target \(\alpha_\star\), its ordinary full Gaussian norm has the exact rate

\[
\boxed{
\lim_{N\to\infty}\frac1n
\log\|p_N^{(1)}\|_{\kappa,\alpha_\star}=0
\qquad\text{for every fixed }\kappa>0.}
\tag{4}
\]

Its ordinary local-window rate is likewise zero through every integer rank. The zero upper bound for this whole principal part was already inherited in [four-charge-localization.md](four-charge-localization.md). The new lower statement below uses the exact leading normal coefficient and a finite difference of the **whole** principal-part coefficient polynomial. It does not infer a lower bound from a normal maximum or from one isolated coefficient.

Neither (2) nor (4) evaluates the original target coefficient. Formula (2) still sums all scalar charges with weight \(r_N^A\). Formula (4) evaluates a complete component whose whole nonunit-root and polynomial complement remains. No intersection with the previously assigned phase band is assumed.

## Full coefficient and scalar normalization

Keep the complete balanced source

\[
q=xuv/p,\qquad
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,
\]
\[
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad
\chi_m(U)=|\operatorname{Tr}U^m|^2-1.
\tag{5}
\]

For a transverse charge \(\beta=(B,C,D)\), put

\[
H=B+C+D,\qquad \ell=\min(B,C),
\]
\[
P_{N;\beta}(U;x)
=[u^Bv^Cp^D]
\exp\!\left[\sum_{m\ge1}\frac{g_m}{m}\chi_m(U)\right].
\tag{6}
\]

The [sharp scalar convolution](scalar-pole-completion.md) proves that (6) is a polynomial of degree at most \(H+\ell\), and that it vanishes outside

\[
B,C\ge0,\qquad D\ge-\min(B,C).
\tag{7}
\]

In particular, supported transverse charges have \(H\ge0\). The complete original coefficient function is

\[
\mathcal F_{N;\beta}(x)
=\int_{U(N)}(1-x)\det(1-xW)^{-1}
P_{N;\beta}(U;x)\,dU,
\qquad W=\mathbb C^N\otimes(\mathbb C^N)^*.
\tag{8}
\]

Every source mode and the original SU subtraction occur in (8). Expanding its scalar determinant gives precisely the coherent convolution \(\sum_jQ_jh_{A-j}[W]\); no layer is separated in the estimates below.

Use the exact scalar normalization

\[
Z_N^{U}(r)
=\int_{U(N)}\det(1-rW)^{-1}dU
=\prod_{j=1}^N(1-r^j)^{-1},\qquad0<r<1.
\tag{9}
\]

The character Cauchy identity proves (9): its degree-\(k\) gauge integral counts partitions of \(k\) of length at most \(N\). Define the probability measure

\[
d\nu_{N,r}(U)
=Z_N^{U}(r)^{-1}\det(1-rW)^{-1}dU.
\tag{10}
\]

Then

\[
\boxed{
\mathcal F_{N;\beta}(r)
=Z_N^{\rm SU}(r)\,
\mathbb E_{\nu_{N,r}}P_{N;\beta}(U;r).}
\tag{11}
\]

The normalized numerator

\[
\mathcal B_{N;\beta}(x)
=\prod_{j=2}^N(1-x^j)\,\mathcal F_{N;\beta}(x)
\tag{12}
\]

is an actual polynomial. The complete scalar-harmonic degree theorem, recorded in [long-row-character-asymptotic.md](long-row-character-asymptotic.md), gives

\[
\deg\mathcal B_{N;\beta}\le NH+\ell\le(N+1)H.
\tag{13}
\]

Only this established upper degree bound is used. In particular, no homogeneous scalar recurrence is presumed to begin at \(A=O(N^2)\); its possible numerator degree is \(O(NH)\).

## A uniform scalar measure limit

Let \(\delta=1-r\), and write the eigenangles as \(\phi_1,\ldots,\phi_N\). After the Weyl formula, the probability measure (10) has density proportional to

\[
V_r(\phi)
=\prod_{i<j}\left(
1-\frac{\delta^2}{|1-r e^{i(\phi_i-\phi_j)}|^2}
\right)
\tag{14}
\]

relative to the flat probability measure on \(\mathbb T^N\). Indeed,

\[
\frac{|1-e^{i\theta}|^2}{|1-r e^{i\theta}|^2}
=r^{-1}\left(1-\frac{\delta^2}{|1-r e^{i\theta}|^2}\right),
\]

and the common factors cancel on normalization. Each factor of (14) lies in \([0,1]\). Consequently,

\[
1-\int V_r\le
\frac{N(N-1)}2\frac{\delta}{1+r}
=:\varepsilon_{N,r},
\tag{15}
\]

because the integral of one omitted factor is
\(\delta^2/(1-r^2)=\delta/(1+r)\). If \(\varepsilon_{N,r}<1\), then

\[
\int_{\mathbb T^N}
\left|\frac{V_r}{\int V_r}-1\right|
\le\frac{2\varepsilon_{N,r}}{1-\varepsilon_{N,r}}.
\tag{16}
\]

Under the flat measure, \(\mathbb E\chi_m=N-1\) for every \(m\ge1\). Since \(|\chi_m|\le n\), (16) gives the uniform, all-mode estimate

\[
\boxed{
\mathbb E_{\nu_{N,r}}\chi_m
=N-1+O(N^4\delta),\qquad m\ge1,}
\tag{17}
\]

whenever \(N^2\delta\) is bounded by a sufficiently small constant. There is no frequency cutoff in this measure estimate.

## The complete source remainder

Fix any supported transverse grade \(H\), and use the legal physical radii

\[
|u|=|v|=|p|=t_H:=e^{-1/(H+1)},\qquad
|q|=r t_H.
\tag{18}
\]

These radii are used to estimate an already specified coefficient; every independent transverse phase is retained. No auxiliary scalar-pole contour is moved to these radii: its identification with the original coefficient was completed on the original admissible torus before this estimate. With \(s=t_H^m\), the complete regular source obeys

\[
|h_m|\le\frac{4s+2s^2}{(1-s)^2}
\le\frac{6s}{(1-s)^2},
\qquad
|1-r^m|\le m\delta.
\tag{19}
\]

Let

\[
\mathscr S(U;X)=\sum_{m\ge1}\frac{g_m}{m}\chi_m(U).
\]

Since

\[
\frac{e^{-m\sigma}}{(1-e^{-m\sigma})^2}
=\frac1{4\sinh^2(m\sigma/2)}
\le\frac1{m^2\sigma^2},
\]

equation (19), with \(\sigma=1/(H+1)\), proves the full series bound

\[
\boxed{
|\mathscr S|\le K_{N,H}(\delta)
:=10\delta n(H+1)^2.}
\tag{20}
\]

All source modes occur in this estimate. The Cauchy weight for (18) is \(t_H^{-H}<e\), including when \(D<0\). Therefore the whole higher-source remainder satisfies

\[
\boxed{
\left|[u^Bv^Cp^D]
\bigl(e^{\mathscr S}-1-\mathscr S\bigr)\right|
\le\frac e2K_{N,H}(\delta)^2e^{K_{N,H}(\delta)}.}
\tag{21}
\]

This bounds the complete sum of every source order at least two, uniformly over the gauge cycle. It is not a finite source-order approximation with an unevaluated tail.

For the balanced coefficient \((B,C,D)=(L,L,0)\), the entire linear source term has the exact form

\[
\boxed{
[u^Lv^Lp^0]\mathscr S
=-\sum_{m\mid L}
\frac{r^{L-m}(1-r^{2m})}{m}\,\chi_m(U).}
\tag{22}
\]

To see this, only \(m\mid L\) can contribute. In the geometric expansion of \(h_m\), the two possibilities are the numerator terms \(1\) and \(u^mv^m\); their coefficient is \(-r^L-r^{L-m}\). Multiplication by \((1-r^m)/m\) gives (22). Both terms and every allowed divisor are retained.

For every divisor \(m\mid L\),

\[
\frac{r^{L-m}(1-r^{2m})}{2m\delta}
=\frac1{2m}\sum_{j=0}^{2m-1}r^{L-m+j}
\in[r^{2L-1},1].
\tag{23}
\]

Combining (17), (22), and (23) gives

\[
\mathbb E_{\nu_{N,r}}[u^Lv^Lp^0]\mathscr S
=-2\delta(N-1)\tau(L)
\bigl(1+O(L\delta+N^3\delta)\bigr).
\tag{24}
\]

For \(L=O(n)\) and \(\delta=\delta_N=N^{-12}\), equation (20) gives \(K_{N,2L}=O(N^{-6})\). The entire error in (21) is \(O(N^{-12})\), while the magnitude of (24) is at least a constant times \(N^{-11}\). Thus its relative error is \(O(N^{-1})\), uniformly on the stated macroscopic interval for \(L\). Equation (11) now proves (2).

Moreover,

\[
Z_N^{\rm SU}(r_N)
=\frac{\delta_N^{-(N-1)}}{N!}
\left(1+O(N^2\delta_N)\right),
\]

so (2) also reads

\[
\mathcal F_{N,L}(r_N)
=-\frac{2(N-1)\tau(L)}{N!}
\delta_N^{-(N-2)}\left(1+O(N^{-1})\right).
\tag{25}
\]

Its logarithm is \(11N\log N+N+O(\log N)\), uniformly in \(L\) on that interval. This proves (3). This asymptotic is for the complete coherent amplitude; it does not identify any individual original scalar coefficient with the right side of (25).

## Exact normal coefficient of the full unit-root packet

At each fixed \(N\) and \(L>0\), the regular polynomial satisfies

\[
P_{N;L,L,0}(U;1)=0,
\qquad
\left.\partial_xP_{N;L,L,0}(U;x)\right|_{x=1}
=2\sum_{m\mid L}\chi_m(U).
\tag{26}
\]

The first equality follows from \(g_m(1)=0\). Every source order at least two has a double zero at one, so differentiating the exact linear term (22) proves the second equality.

The fixed-rank measure limit (16) is flat. Since (26) is a polynomial identity uniform on the compact gauge torus, equation (11) yields the exact normalized numerator data

\[
\boxed{
\mathcal B_{N;L,L,0}(1)=0,
\qquad
\mathcal B'_{N;L,L,0}(1)
=2(N-1)\tau(L).}
\tag{27}
\]

No derivative of the limiting measure is needed: the factor being averaged already vanishes at one.

Write the complete principal part as

\[
\operatorname{PP}_{x=1}\mathcal F_{N,L}(x)
=\sum_{s=1}^{N-2}a_{N,L,s}(1-x)^{-s},\qquad N\ge3.
\tag{28}
\]

Because

\[
\prod_{j=2}^N(1-x^j)
=(1-x)^{N-1}d_N(x),\qquad d_N(1)=N!,
\]

equation (27) gives the nonzero highest normal coefficient

\[
\boxed{a_{N,L,N-2}=-\frac{2(N-1)\tau(L)}{N!}.}
\tag{29}
\]

Every lower normal coefficient in (28) remains. In particular, (29) alone is not asserted to dominate the coefficient at \(A\asymp n\).

## All normal jets and all transverse tails

For completeness, the following direct estimate connects the new numerator calculation to the entire unit-root packet. Its zero upper-rate conclusion is consistent with the inherited deletion theorem; it is not presented as a new deletion of the original carrier.

Fix any supported \(\beta\) of grade \(H\), and put

\[
K=(N+1)H,\qquad
\Delta_H=\frac1{20n(H+1)^2},\qquad
\eta_H=\frac{\Delta_H}{2(K+1)^2}.
\tag{30}
\]

For \(1-\Delta_H\le r<1\), equation (20) is at most \(1/2\). The positive probability measure (10), Cauchy extraction, and \(t_H^{-H}<e\) show

\[
|\mathcal B_{N;\beta}(r)|\le2.
\tag{31}
\]

For \(H=0\), the numerator is one, so the same bound holds. Polynomiality extends (31) to the closed real interval ending at one.

A short Chebyshev estimate extends this real control without moving the original gauge contour. Map that interval to \([-1,1]\) by

\[
z=1+\frac{2(x-1)}{\Delta_H}.
\]

The Chebyshev coefficients of a degree-\(K\) polynomial bounded by two on \([-1,1]\) have modulus at most four. On \(|x-1|\le\eta_H\), one has \(|z-1|\le(K+1)^{-2}\), and

\[
|T_j(z)|\le e^3,\qquad0\le j\le K.
\]

Indeed, both roots \(z\pm\sqrt{z^2-1}\) have modulus at most \(1+3\sqrt{|z-1|}\); use the elementary formula for \(T_j\). Thus

\[
\boxed{
|\mathcal B_{N;\beta}(x)|\le4e^3(K+1)
\qquad (|x-1|\le\eta_H).}
\tag{32}
\]

This step applies to the actual finite polynomial (12). It does not identify the exterior fixed-gauge integral with the analytic continuation of the original coefficient.

Since \(\eta_H\le1/(40n)\), the circle \(|x-1|=\eta_H\) encloses no other root of \(\prod_{j=2}^N(1-x^j)\). On that circle,

\[
|1-x^j|\ge\frac j2\eta_H,\qquad2\le j\le N,
\]

and consequently

\[
\left|\prod_{j=2}^N(1-x^j)\right|
\ge\frac{N!}{2^{N-1}}\eta_H^{N-1}.
\tag{33}
\]

For \(A\ge0\), the Taylor coefficient of the whole principal part is the single contour integral

\[
p_N^{(1)}(A,\beta)
=-\frac1{2\pi i}\oint_{|x-1|=\eta_H}
\mathcal F_{N;\beta}(x)x^{-A-1}\,dx.
\tag{34}
\]

Every normal jet is included in (34). Equations (32)–(33) give

\[
\boxed{
|p_N^{(1)}(A,\beta)|
\le\frac{4e^3(K+1)2^{N-1}}{N!}
\eta_H^{-(N-2)}e^{2(A+1)\eta_H}.}
\tag{35}
\]

Unsupported transverse charges and negative scalar charges are assigned coefficient zero. Since

\[
\eta_H^{-1}
\le160N^4(H+1)^4,
\]

there is an absolute constant \(C\) such that, for all supported charges,

\[
\log|p_N^{(1)}(A,B,C,D)|
\le C N\log(N+e)+4N\log(H+1)+\frac{A+1}{20n}.
\tag{36}
\]

The inequality is understood automatically when the coefficient is zero. Using
\(\log(H+1)\le\log(n+1)+H/n\), enlarge \(C\) and write

\[
\log|p_N^{(1)}(a)|
\le C N\log(N+e)+\lambda_N\cdot a,
\qquad
\lambda_N=\left(\frac1{20n},\frac4N,\frac4N,\frac4N\right).
\tag{37}
\]

The harmless constant \(1/(20n)\) has been absorbed. Formula (37) controls every transverse grade, including arbitrarily remote charges; no charge prefix is imposed.

In the original norm

\[
\|p_N^{(1)}\|_{\kappa,\alpha}^2
=\sum_{a\in\mathbb Z^4}|p_N^{(1)}(a)|^2
e^{-2\kappa|a-n\alpha|^2/n},
\tag{38}
\]

Gaussian square completion gives

\[
\log\|p_N^{(1)}\|_{\kappa,\alpha}
\le C N\log(N+e)
+n\lambda_N\cdot\alpha
+\frac{n|\lambda_N|^2}{4\kappa}+O_\kappa(\log(N+e)).
\tag{39}
\]

The full translated lattice Gaussian contributes only the last logarithm. For fixed \(\kappa>0\) and fixed \(\alpha\), the right side is \(O_{\kappa,\alpha}(N\log N)\). Hence the entire unit-root principal part has ordinary upper quadratic rate at most zero. This proves the upper half of (4), with all normal jets and all four-charge tails controlled together.

## Lower rate of the complete principal part

At \((B,C,D)=(L,L,0)\), equation (28) gives

\[
p_{N,L}^{(1)}(A)
=\sum_{s=1}^{N-2}a_{N,L,s}
\binom{A+s-1}{s-1},\qquad A\ge0.
\tag{40}
\]

This is a polynomial in \(A\) of exact degree \(d=N-3\), with leading coefficient
\(a_{N,L,N-2}/d!\). Its lower normal jets can cancel the leading term at many individual charges. A finite difference retains those cancellations and still detects the whole polynomial:

\[
\boxed{
\Delta_h^d p_{N,L}^{(1)}(A_0)
=-\frac{2(N-1)\tau(L)}{N!}\,h^d,}
\tag{41}
\]

for every positive integer step \(h\) and every nonnegative integer \(A_0\). Since the absolute sum of the finite-difference coefficients is \(2^d\),

\[
\max_{0\le j\le d}
|p_{N,L}^{(1)}(A_0+jh)|
\ge\frac{2(N-1)\tau(L)}{N!}
\left(\frac h2\right)^{N-3}.
\tag{42}
\]

Choose \(L_N\) to be an integer nearest \(bn\). Choose all \(N-2\) scalar charges in (42) inside

\[
|A-n|\le N^{3/2},
\]

with an integer step \(h\asymp\sqrt N\). Such a choice is possible through every sufficiently large rank. Equation (42) then gives at least one charge \(A_N\) in that interval with

\[
\log|p_N^{(1)}(A_N,L_N,L_N,0)|
\ge-\frac12N\log N-O(N).
\tag{43}
\]

The original four-charge Gaussian penalty at this charge is only \(O_\kappa(N)\), since
\((A_N-n)^2/n\le N\) and \(L_N-bn=O(1)\). Thus

\[
\log\|p_N^{(1)}\|_{\kappa,\alpha_\star}
\ge-\frac12N\log N-O_\kappa(N).
\tag{44}
\]

Combining (39) and (44) proves (4). These same charge points lie in every fixed positive original target window for all sufficiently large \(N\). Equation (36) bounds the full window from above by \(e^{O_\epsilon(N\log N)}\), including its polynomial number of charges. Therefore the ordinary logarithm of the absolute window sum, divided by \(n\), also tends to zero before the window shrinks.

This lower argument uses the exact highest normal coefficient only to compute a finite difference of the **full** principal part. It neither drops lower jets nor claims dominance or nonvanishing at the exact center coefficient.

## Exact remaining carrier

For each transverse charge, keep the complete rational coefficient decomposition

\[
\mathcal F_{N;\beta}
=\operatorname{PP}_{x=1}\mathcal F_{N;\beta}
+\mathcal R_{N;\beta}^{(1)}.
\tag{45}
\]

The remainder includes every other scalar root and the entire polynomial part of the rational function. Its coefficient array satisfies the exact identity

\[
c_N=p_N^{(1)}+r_N^{(1)}.
\tag{46}
\]

At the small target, \(H<n\) throughout sufficiently small fixed windows, so the complete scalar determinant-pole coefficient has the same decomposition. The ordinary zero norm in (4) preserves the original positive-entropy equality test under (46), at each fixed Gaussian strength and in both prescribed local limits. The full remainder has not been evaluated.

This coefficient projection is distinct from a restriction of the physical scalar angle. The unit-root principal part need not be confined to the known phase band, and the remainder in (45) is not identified with its assigned outside-band phase current. Any intersection would require its own complete contour identity.

The coherent result here is (2): it controls the sum of all scalar layers and its whole higher-source complement after three canonical charge extractions. The fourth canonical extraction at \(A\asymp N^2\), or an equivalent estimate of the complete remainder in (45), remains missing. This derivation does not improve the inherited original upper ceiling. The separate [two-radius theorem](strong-phase-pressure.md) now gives a complete Gaussian cap below \(733/1000\); its transfer to the assigned scalar complement is recorded in [the parent](scalar-complement-pressure.md). That cap remains above the gravitational target \(8\pi\sqrt2/75\), and the universal entropy equality remains unresolved.
