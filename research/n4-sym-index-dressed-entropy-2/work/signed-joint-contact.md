# Signed quartet contact current

Date: 2026-10-28. Ninth analytic batch. Status: exact assigned matching current, evaluated full-source amplitude, and a negative upper rate for its complete original Gaussian annulus. The other contact currents and deformed bulk remain unevaluated. The full entry and current report were reread. No numerical search or independent review was performed.

Two successive scalar-contact matching jumps produce a genuine interior quartet-center integral. At \(N=4K\), its scalar center parameter is \(X=x^4\). On the exact quarter-root radius \(x=ir_N\), \(X=r_N^4\) is positive, and the complete fused source is uniformly contractive. This gives a nonzero signed amplitude, with every source mode and the original \(SU(N)\) factor retained.

More strongly, on \(|\arg x-\pi/2|\le\delta_N/4\), the contribution of this entire matching current from the original Gaussian annulus \(N/200<W_0<10N\) has raw upper rate at most

\[
-\frac9{1\,280\,000}<-\frac1{160\,000}.
\tag{1}
\]

This bound is uniform over all transverse phases at \(t\le1/4\), including the unstable family specified below. It is an evaluation of one assigned contact component. It does not bound the sum of all other contacts or the full index.

## Original parameter and Gaussian source

Use

\[
x=r_Ne^{i(\pi/2+\eta)},\qquad
r_N=e^{-\delta_N},\qquad
\delta_N=\frac1{\log(N+e)},
\qquad |\eta|\le\delta_N/4,
\]
\[
|u|=|v|=|p|=t\le\frac14,\qquad q=xuv/p,
\]
\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{2}
\]

The requested unstable exact-root family is

\[
u=v=it,\qquad p=te^{-i\pi/4},\qquad
q=r_Nte^{-i\pi/4},\qquad \eta=0.
\tag{3}
\]

The theorem is uniform over the larger phase set in (2).

At fixed Gaussian fields, write the original asymmetric one-body weight as

\[
w(z)=\exp\left[
\sum_{m\ge1}\sqrt{h_m/m}
\left((1-x^m)Z_m z^m+\overline{Z_m}z^{-m}\right)
\right].
\tag{4}
\]

The \(Z_m\) are the original independent standard complex Gaussians. The scalar Cauchy determinant gives the fixed-rank joint integral

\[
I_N=(1-x)e^{-G}x^{-E_N}\frac1{N!}
\int_{\mathbb T^N}
\det\left[\frac1{1-xz_i/z_j}\right]
\mathbb E\prod_i w(z_i)\,d\mu(z),
\qquad E_N=\frac{N(N-1)}2.
\tag{5}
\]

For a bounded radial mask \(\chi=\chi((|Z_m|)_m)\), insert \(\chi\) inside the expectation in (5). All contour statements below first hold at a finite mode cutoff and fixed rank. The complete source then follows from the geometric bounds proved below. No grand-rank Gaussian average is interchanged with canonical extraction.

## Maximal matching jump

The following local jump fixes the incidence and normalization of the selected current. Split \(2M\) labeled variables into two groups of size \(M\), keep the first group on the unit circle, and move the second group inward across radius \(|x|\), without crossing a regular-source singularity.

At that wall, only the outer-row/inner-column block of the Cauchy matrix has a boundary-value jump. With normalized angular measure, its jump is the periodic delta kernel imposing

\[
z_j^{\mathrm{inner}}=x z_i^{\mathrm{outer}}.
\tag{6}
\]

This follows directly by subtracting the two Fourier expansions of \(1/(1-xz_i/z_j)\) on the two sides of the wall. The difference is the full periodic delta series.

Expand the determinant multilinearly in this jump block. Its term containing \(M\) jump entries is unambiguous: it uses each outer row and each inner column once. These are precisely the \(M!\) disjoint perfect matchings. After (6), the remaining reverse block is

\[
\left[\frac1{1-x^2z_i/z_j}\right]_{i,j=1}^M.
\]

The determinant permutation sign is \((-1)^M\). The two matching signs cancel after the matched inner rows are relabeled. Consequently the maximal matching term is exactly

\[
\boxed{
(-1)^M M!
\int_{\mathbb T^M}
\det\left[\frac1{1-x^2z_i/z_j}\right]
\prod_i w(z_i)w(xz_i)\,d\mu(z).
}
\tag{7}
\]

There is no additional power of \(x\) in (7): the residue of the singular entry times \(dz_j/z_j\) is one.

All partial-matching terms are kept as the complementary grouped contact current. They can be defined by subtracting (7) from the complete boundary-value jump, so no product of singular partial residues is assigned an unsupported value. In the maximal term itself, every singular jump entry has been used and the remaining reverse block is analytic because \(|x^2|<1\).

The complete binary current, including its confluent contact continuation, is recorded in [binary-radius-current.md](binary-radius-current.md). Equation (7) selects a specified coefficient of that wall-crossing current; it does not identify the old exterior constant term with an interior integral.

## Two-stage quartet current

Let \(N=4K\). First apply (7) with \(M=2K\). On that assigned contact current, split the \(2K\) remaining centers into two equal labeled groups and apply the same matching jump with scalar parameter \(x^2\). The new pole is at relative center ratio \(x^2\), and the new center parameter is

\[
X=x^4.
\]

The one-body weight becomes

\[
w_4(z)=w(z)w(xz)w(x^2z)w(x^3z).
\tag{8}
\]

The two stages have matching multiplicity \((2K)!K!\) and total sign \((-1)^K\). Both remaining center circles are interior unit circles; this orientation is part of the construction.

One may choose inward radii in fixed bands around \(r_N^{3/2}\) and \(r_N^{5/2}\), respectively. For all sufficiently large ranks, \(r_N^8>t\), so the complete Gaussian source is analytic on every gauge annulus used. The radius choices may be smooth bounded functions of the original Gaussian radii within these bands. Thus the deformation can genuinely couple gauge and Gaussian variables, while its assigned contact current remains (8). The contour identity holds at each fixed field and then under the original Gaussian integral.

Define \(\mathfrak Q_{4K}[\chi]\) to be this two-stage maximal matching current with the original radial mask. Put

\[
A_K=\frac{(2K)!(K!)^2}{(4K)!},
\qquad
S_4(z)=1+z+z^2+z^3,
\]
\[
g_m^{[4]}=g_mS_4(x^m)S_4(x^{-m}),
\qquad
H_m=h_mS_4(x^{-m}).
\tag{9}
\]

The exact relation

\[
g_m^{[4]}=(1-X^m)H_m
\tag{10}
\]

retains the complete original source. Converting the interior \(K\)-center Cauchy determinant into its normalized unitary integral gives

\[
\boxed{
\begin{aligned}
\mathfrak Q_{4K}[\chi]
={}&A_K(-1)^K(1-x)e^{-G}x^{-6K^2}\\
&\times\int_{U(K)}
e^{\sum_m X^m|P_m|^2/m}
\mathbb E\!\left[
\chi\,
e^{\sum_m\sqrt{h_m/m}
\{(1-x^m)S_4(x^m)Z_mP_m
+S_4(x^{-m})\overline{Z_m}P_{-m}\}}
\right]dU.
\end{aligned}
}
\tag{11}
\]

The exponent \(6K^2\) follows from
\(x^{-E_{4K}}X^{E_K}=x^{-6K^2}\).
The external factor remains the single original \((1-x)e^{-G}\). There is no independently inserted \(SU(K)\) singlet subtraction.

For \(\chi=1\), the Gaussian average in (11) is exactly
\(\exp[\sum_m g_m^{[4]}|P_m|^2/m]\).
For a general radial mask, the signed Gaussian-angle identity in [integrated-canonical-exterior.md](integrated-canonical-exterior.md) replaces the two linear coefficients by the balanced pair \(\sqrt{g_m^{[4]}/m}\) without changing the masked average. The original radii \(|Z_m|\), and hence \(W_0\), are unchanged. No samplewise equality or absolute-integral equality is asserted.

A direct scalar check is useful. The equal-chain product telescopes to

\[
\prod_{a,b=0}^{L-1}P_x(x^{a-b}z)
=x^{-L(L-1)}P_{x^L}(z),
\]

and the ordered internal chain residue is

\[
R_L(x)=(-1)^{L-1}
x^{-L(L-1)/2}\frac{(1-x)^L}{1-x^L}.
\tag{12}
\]

At \(L=4\), these give the same power \(x^{-6K^2}\) as the determinant construction. They also show why an exterior center constant term cannot be substituted for (11).

## Uniform contractive fused source

The complete physical source obeys

\[
|h_m|\le
\frac{4t^m+2t^{2m}}{(1-t^m)^2}
\le8t^m.
\tag{13}
\]

Suppose \(\delta_N\le1/160\), as holds eventually. Put \(T=t e^{3\delta_N}\); then \(T\le4/15\).

If \(4\nmid m\), cancellation of the four exact root phases gives

\[
|S_4(x^{-m})|
\le6m(\delta_N+|\eta|)e^{3m\delta_N}
\le\frac{15}{2}\delta_Nm e^{3m\delta_N}.
\]

Hence

\[
|H_m|\le60\delta_NmT^m
\qquad(4\nmid m).
\tag{14}
\]

If \(4\mid m\), use the direct bound
\(|S_4(x^{-m})|\le4e^{3m\delta_N}\), which gives

\[
|H_m|\le32T^m
\qquad(4\mid m).
\tag{15}
\]

Equations (14)–(15) imply the two uniform estimates

\[
\boxed{
|H_m|\le(2/3)^m,\qquad
\sup_m|H_m|\le\frac15.
}
\tag{16}
\]

For example, the largest resonant bound is
\(32(4/15)^4<1/5\); the nonresonant bound is at most \(1/10\).
These estimates hold over every transverse phase, not only (3).

## Nonzero full-source amplitude at the exact root

Now set \(\eta=0\), so \(X=r_N^4\in(0,1)\). The positive Hall–Littlewood rank operator \(C_K(X)\) from [extensive-trace.md](extensive-trace.md) is a contraction. Its exact complete-source formula gives

\[
(X;X)_K
\int_{U(K)}
e^{\sum_m[X^m+g_m^{[4]}]|P_m|^2/m}\,dU
=\operatorname{Tr}(C_K(X)T_H),
\tag{17}
\]

where \(T_Hp_\nu=(\prod_mH_m^{\nu_m})p_\nu\).
The absolute trace is dominated by
\(\prod_m(1-|H_m|)^{-1}\), uniformly bounded by (16).

For source degree at most \(K/2\), the rank multipliers differ from one by at most
\(KX^{K/2}/(1-X)\). The full degree tail is exponentially small by
\(|H_m|\le(2/3)^m\). Since \(K\delta_N\to\infty\),

\[
\operatorname{Tr}(C_K(X)T_H)
=\prod_{m\ge1}(1-H_m)^{-1}
+O(e^{-cN/\log(N+e)}),
\tag{18}
\]

uniformly over all transverse phases. The leading product is uniformly nonzero.

At \(x=ir_N\), the rank-dependent phase cancels exactly:

\[
(-1)^Kx^{-6K^2}=r_N^{-6K^2},
\]

because \(K^2\equiv K\pmod2\). Therefore the complete assigned current has the evaluated amplitude

\[
\boxed{
\mathfrak Q_{4K}[1]
=A_K(1-x)e^{-G}
\frac{r_N^{-6K^2}}{(r_N^4;r_N^4)_K}
\left[
\prod_{m\ge1}(1-H_m)^{-1}
+O(e^{-cN/\log(N+e)})
\right].
}
\tag{19}
\]

This is eventually nonzero, uniformly in the transverse phases. Its quadratic logarithmic rate is zero: \(\log A_K=O(N\log N)\), the scalar product has logarithm \(O(1/\delta_N)\), and
\(6\delta_NK^2/N^2=3\delta_N/8\to0\).

On the particular family (3), the boundary source has

\[
H_m\longrightarrow0\quad(4\nmid m),
\]
\[
H_{4j}\longrightarrow
\begin{cases}
16t^{4j}/(1+t^{4j})^2,&j\text{ odd},\\
0,&j\text{ even}.
\end{cases}
\tag{20}
\]

Thus its limiting source product in (19) is a finite nonzero positive real product. All rank-dependent phase cancellation has been performed before taking moduli.

## Complete original annulus on the quarter-root arc

The original radial event is

\[
\chi_{\mathrm{ann}}
=\mathbf1_{\{\epsilon N<W_0<10N\}},
\qquad
W_0=\sum_m\sqrt{|h_m|/m}\,|Z_m|,
\qquad \epsilon=\frac1{200}.
\tag{21}
\]

It is retained through both contact jumps at fixed fields. No gauge-moment indicator is moved through those jumps.

Put \(Y=r_N^4\). For \(|\eta|\le\delta_N/4\),

\[
\operatorname{Re}X^m\le Y^m,\qquad
\frac{|1-X^m|}{1-Y^m}\le\frac54.
\tag{22}
\]

The second inequality follows from
\(|e^{4im\eta}-1|Y^m\le4m|\eta|Y^m\) and
\(e^{4m\delta_N}-1\ge4m\delta_N\).

After the exact radial-mask balancing in (11), apply the positive scalar reference at \(Y\). Its coherent-state contraction is

\[
\mathbb E_{\mu_{K,Y}}
\exp\left[2\operatorname{Re}\sum_m b_mP_m/m\right]
\le
\exp\left[\sum_m\frac{|b_m|^2}{m(1-Y^m)}\right].
\tag{23}
\]

This is the positive finite-rank Hall–Littlewood contraction applied to the full exponential vector; it follows first at finite degree and then by monotone norm completion.

For the balanced fused field, the resulting Gaussian tilt is

\[
\lambda_m=
\frac{\kappa(g_m^{[4]})}{1-Y^m},
\qquad
\kappa(z)=\frac{|z|+\operatorname{Re}z}{2}.
\]

Equations (10), (16), and (22) give

\[
0\le\lambda_m\le\frac54|H_m|
\le\frac14,\qquad
\lambda_m\le\frac54(2/3)^m.
\tag{24}
\]

Thus the entire fixed-rank matching current has the bound

\[
\begin{aligned}
|\mathfrak Q_{4K}[\chi_{\mathrm{ann}}]|
\le{}&
A_K|1-x|e^{|G|}r_N^{-6K^2}
(Y;Y)_K^{-1}\\
&\times
\mathbb E\left[
\mathbf1_{\{W_0>\epsilon N\}}
e^{\sum_m\lambda_m|Z_m|^2}
\right].
\end{aligned}
\tag{25}
\]

Every high source mode is present. The Gaussian product normalizing this tilt is uniformly finite. Under the normalized tilted Gaussian measure, \(W_0\) has bounded mean and variance proxy at most

\[
A_{\mathrm{tilt}}
=\sum_m\frac{|h_m|}{m(1-\lambda_m)}
\le\frac43\sum_m\frac{|h_m|}{m}
\le\frac{32}{9}.
\tag{26}
\]

The complete weighted-Gaussian estimate used in [gaussian-connected-resummation.md](gaussian-connected-resummation.md) therefore gives

\[
\limsup_{K\to\infty}\frac1{(4K)^2}
\log\mathbb E\left[
\mathbf1_{\{W_0>\epsilon(4K)\}}
e^{\sum_m\lambda_m|Z_m|^2}
\right]
\le-\frac{9\epsilon^2}{32}.
\tag{27}
\]

All prefactors in (25) have zero quadratic rate. Equations (25)–(27) prove (1), uniformly over the full transverse torus and the stated quarter-root arc. The upper restriction \(W_0<10N\) was only enlarged, so no far Gaussian tail is omitted.

## Exact remainder and limitation

The first binary deformation equals its deformed bulk plus its complete grouped contact jump. Retain all its partial-matching terms. Deform only its assigned fully matched current a second time, and again retain the deformed bulk and every partial-matching term. This gives an exact decomposition

\[
I_{4K}[\chi]
=\mathfrak Q_{4K}[\chi]+\mathfrak R_{4K}[\chi]
\tag{28}
\]

for every original bounded radial mask. Here \(\mathfrak R_{4K}\) denotes precisely all terms not selected by the two maximal matching coefficients. It includes all remaining scalar contacts and both deformed bulk currents.

The assigned matching period is not the old exterior \(\lambda=(4^K)\) term. Its interior center orientation, matching multiplicity, scalar normalization, and source completion were derived in (6)–(11). The contact component is evaluated along the explicit rank subsequence \(N=4K\); no conclusion about other ranks or the full coefficient entropy follows from that subsequence alone.

Equation (1) removes this complete contact family from the original retained Gaussian annulus on the quarter-root arc with a negative raw error rate. Equation (19) also evaluates its full nonzero signed amplitude. The other contacts in (28) are still necessary. Neither the small Bessel action of an isolated binary center nor the confinement of the quartet component bounds their complete signed sum.

The hard original gauge-moment restriction from [joint-gaussian-remainder.md](joint-gaussian-remainder.md) is not transported through (28). One may keep its already bounded original-unitary contribution as a separate error while studying the full annulus contact decomposition. A bound below \(0.027\) for the remaining signed current at \(t=1/4\), or below \(0.003056\) at \(t=2/9\), is still missing.
