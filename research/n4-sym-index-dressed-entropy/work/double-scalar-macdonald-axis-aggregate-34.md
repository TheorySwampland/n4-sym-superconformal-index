# Exact aggregate cancellation on the Macdonald axis

Date: 2026-10-23. On the physical boundary obtained by first setting the second nome \(q=0\) and then setting the remaining scalar \(u=0\), the complete analytically continued \(U(N)\) index is an explicit Macdonald constant term. At \(t_0=-p^{-a}\), its antipodal pole is simple for even rank and absent for odd rank. Thus the actual aggregate cancels every higher normal pole present in a closed fixed-root component or a captured stratum.

The result uses the original physical kernel, transported contour, and normalization. The scalar \(U(1)\) factor is divided out exactly once for \(SU(N)\). Original central and diffuse filters have a finite exact Macdonald-moment representation; their separate pole orders are not identified with the unfiltered simple pole. This is a physical boundary aggregate, not a claim for nonzero \(u\) or \(q\).

## Physical boundary and exact normalization

Use the balanced chart \(t=x_1\), \(u=x_2\), \(p=y\), \(q=tux_3/p\). Setting \(x_3=0\), equivalently \(q=0\), gives the Macdonald face

\[
f_0(t,u;p)=\frac{t+u-tu-p}{1-p}.
\tag{1}
\]

The further physical specialization \(u=0\) has letter

\[
f_{\mathrm{ax}}(t;p)=\frac{t-p}{1-p}.
\tag{2}
\]

The order of specialization is part of the statement. The original elliptic-gamma quotient has the regular limit

\[
\Gamma_e(x;p,0)=\frac1{(x;p)_\infty},
\qquad
\mathfrak c(t,0)=\frac{(p;p)_\infty}{(t;p)_\infty}.
\tag{3}
\]

For \(|p|,|t|<1\), the physical \(U(N)\) integral is therefore

\[
I_N^{U}(t;p)
=\frac{\mathfrak c(t,0)^N}{N!}
\operatorname{CT}_{Z}
\prod_{i\ne j}
\frac{(z_i/z_j;p)_\infty}
{(t z_i/z_j;p)_\infty}.
\tag{4}
\]

The finite-variable Macdonald norm formula already used in [the exact facet insertion](slab.md#macdonald-insertion), specialized to the empty partition, gives

\[
\frac1{N!}\operatorname{CT}\Delta_{p,t}
=\prod_{j=1}^{N}
\frac{(t;p)_\infty(pt^{j-1};p)_\infty}
{(p;p)_\infty(t^j;p)_\infty}.
\tag{5}
\]

Multiplying the actual Cartan factor in (4) proves

\[
\boxed{
I_N^{U}(t;p)
=\prod_{j=1}^{N}
\frac{(pt^{j-1};p)_\infty}{(t^j;p)_\infty}
=\frac{(p;p)_\infty}
{\displaystyle\prod_{j=1}^{N-1}(1-t^j)\,(t^N;p)_\infty}.
}
\tag{6}
\]

The second equality telescopes
\((pt^j;p)_\infty=(t^j;p)_\infty/(1-t^j)\).
Equivalently, (6) is
\((p;p)_\infty/[(t;t)_N(pt^N;p)_\infty]\), exactly the empty-insertion prefactor in the existing facet formula. In particular \(I_1^U=\mathfrak c(t,0)\), fixing the abelian normalization.

Equation (6) holds on the original inside contour. Both sides admit meromorphic continuation in \(t\); equality therefore gives the complete transported physical index. Continuing only a fixed unit-root contour and omitting its crossed residues would not justify (6).

## Exact antipodal pole

Fix \(0<p<1\), an integer \(a\ge1\), and the normal coordinate

\[
t_0=-p^{-a},\qquad
t=t_0(1-h)^{1/2},\qquad
h=1-p^{2a}t^2.
\tag{7}
\]

Every finite factor \(1-t_0^j\), \(1\le j<N\), is nonzero because \(|t_0|>1\).
If \(N\) is odd, \(t_0^N<0\), so no factor of \((t_0^N;p)_\infty\) vanishes either. Hence the actual aggregate is regular at the antipodal wall for odd rank.

If \(N=2m\), then \(t_0^N=p^{-aN}\). Exactly one factor of the remaining infinite product vanishes:

\[
1-p^{aN}t^N
=1-(1-h)^m
=mh+O(h^2).
\tag{8}
\]

There are no other zero factors, so the actual pole is simple. Its complete highest coefficient is

\[
\begin{aligned}
\mathcal A_{N,a}^{U}(p)
&:=\lim_{h\to0}hI_N^U(t;p)\\
&=\frac1{\displaystyle
m\prod_{j=1}^{N-1}(1-(-p^{-a})^j)
\prod_{\ell=1}^{aN}(1-p^{-\ell})}.
\end{aligned}
\tag{9}
\]

The \((p;p)_\infty\) factor cancels the positive-index tail of the product in (6). Factoring the finite negative powers gives the explicit equivalent form

\[
\boxed{
\mathcal A_{N,a}^{U}(p)
=\frac{(-1)^{m-1}\,
p^{a(a+1)N^2/2}}
{m\,(p;p)_{aN}\,(-p^a;-p^a)_{N-1}},
\qquad N=2m.
}
\tag{10}
\]

Every denominator in (10) is nonzero for \(0<p<1\), so the simple aggregate pole actually occurs. Thus

\[
\boxed{
\operatorname{ord}_{t=-p^{-a}} I_N^{U,\mathrm{ac}}
=
\begin{cases}
1,&N\text{ even},\\
0,&N\text{ odd},
\end{cases}
}
\tag{11}
\]

where order zero denotes holomorphy rather than a nonzero residue.

For an actual scalar Laurent charge \(k\), no normal coefficient is omitted:

\[
\boxed{
\operatorname*{Res}_{t=t_0}
t^{-k}I_N^{U,\mathrm{ac}}(t;p)\frac{dt}{t}
=-\frac{t_0^{-k}}2\,\mathcal A_{N,a}^{U}(p)
\qquad(N\text{ even}).
}
\tag{12}
\]

The normal polynomial after removing \(t_0^{-k}\) has degree zero. The degree \(N/2-1\) of the closed all-two-cycle residue is absent from this exact aggregate.

## Original abelian division

The physical \(SU(N)\) index is obtained by dividing once by

\[
I_1^U(t;p)=\frac{(p;p)_\infty}{(t;p)_\infty}.
\]

Consequently

\[
\boxed{
I_N^{SU}(t;p)
=\frac{(t;p)_\infty}
{\displaystyle\prod_{j=1}^{N-1}(1-t^j)\,(t^N;p)_\infty},
\qquad
\mathcal A_{N,a}^{SU}
=\frac{(t_0;p)_\infty}{(p;p)_\infty}
\mathcal A_{N,a}^{U}.
}
\tag{13}
\]

At the negative point \(t_0\), this abelian multiplier is finite and nonzero. It changes neither the aggregate pole order nor its quadratic-rank rate. The common-rotation-invariant original filters are compatible with the same single division.

## Exact cancellation of the physical higher pole

Let \(\mathcal C_N^{\mathrm{ac}}\) denote the root cycle obtained by transporting the original inside contour, and let \(\mathcal T_N\) be the closed fixed-root torus defining the local cyclotomic component. At nonzero sufficiently small \(h\), both are cycles for the same physical meromorphic form. Their actual difference is a relative residue cycle, with the crossed-pole incidences inherited from the transport. Thus

\[
I_N^{U,\mathrm{ac}}(h)
=I_N^{\mathrm{cl}}(h)
+\int_{\mathcal C_N^{\mathrm{ac}}-\mathcal T_N}
\Omega_N(h).
\tag{14}
\]

This is an equality of the original physical contour integrals. The last term is not an independently chosen analytic function or source.

For even rank, the explicit product (6) now fixes every higher principal-part coefficient of that contour difference:

\[
\boxed{
[h^{-j}]
\int_{\mathcal C_N^{\mathrm{ac}}-\mathcal T_N}\Omega_N(h)
=-[h^{-j}]I_N^{\mathrm{cl}}(h)
\qquad(j\ge2).
}
\tag{15}
\]

For odd rank the same identity holds for every \(j\ge1\).
In particular, at \(N=2m\ge4\), the entire nonzero closed coefficient \(H_N=[h^{-m}]I_N^{\mathrm{cl}}\) is canceled by the actual transported contour difference. This is an all-rank same-wall cancellation identity on the physical axis.

Likewise, any completed captured-stratum expansion of (14) must sum all its \(h^{-j}\), \(j\ge2\), contributions to zero. The [two-horizontal-row stratum](double-scalar-two-row-antipodal-top-33.md) still has a nonzero order-\(N-1\) coefficient on this very axis: its \(u\)-dependent gamma ratios become one, and the remaining regular arguments are negative powers of \(p\) with a minus sign or positive powers of \(p\) strictly inside the unit interval, so its displayed activity and regular coefficient remain finite and nonzero after the forced poles are removed. It therefore cannot determine the global order on this boundary. Formula (15) does not assign the cancellation to one selected deficit or radial color; it fixes the complete sum with its physical incidence.

At rank two, the explicit aggregate (9) agrees with the finite sum over all radial nome splits in [the aggregate identity](double-scalar-antipodal-aggregate-33.md). For example, at \(a=1\), \(u=q=0\), that earlier sum gives \(\widehat H_2/H_2=2\), rather than one.

## Quadratic rate and the closed coefficient

The two finite products in the denominator of (10) converge to nonzero limits as even \(N\to\infty\), at fixed \(p,a\). Therefore

\[
\boxed{
\lim_{\substack{N\to\infty\\2\mid N}}
\frac1{N^2}\log|\mathcal A_{N,a}^{U}|
=\frac{a(a+1)}2\log p.
}
\tag{16}
\]

The same limit holds for \(SU(N)\). It is strictly negative.

The closed all-two-cycle coefficient has a different rate even on this specialization. Set \(P=p^2\). The exact folded physical kernel is

\[
\begin{aligned}
K_{\mathrm{ax}}(z)
&=\frac{\Gamma_e(P^{-a}z;P,0)
\Gamma_e(P^{-a}/z;P,0)}
{\Gamma_e(z;P,0)\Gamma_e(1/z;P,0)}\\
&=\frac{p^{2a(a+1)}}
{\displaystyle\prod_{j=1}^a
(1-p^{2j}z)(1-p^{2j}/z)}.
\end{aligned}
\tag{17}
\]

It is positive on the unit circle, and its full logarithmic Fourier coefficients are strictly positive. Hence its unique maximum is at \(z=1\). The usual integrated polygon estimate, obtained by restricting every anchor to an interval of width \(m^{-1/2}\), gives the closed coefficient rate

\[
\boxed{
s_{\mathrm{cl,ax}}
=\frac14\log K_{\mathrm{ax}}(1)
=\frac{a(a+1)}2\log p
-\frac12\sum_{j=1}^a\log(1-p^{2j}).
}
\tag{18}
\]

The polygon activity and factorial affect this logarithm only by \(O(N\log N)\). Since every logarithm in the last sum is negative, the closed rate exceeds the aggregate simple-pole rate by

\[
s_{\mathrm{cl,ax}}-s_{\mathrm{agg,ax}}
=-\frac12\sum_{j=1}^a\log(1-p^{2j})>0.
\tag{19}
\]

Both rates are computed from the physical kernel. The cancellation in (15) therefore removes a genuine quadratic-rank closed-component contribution as well as its higher pole order.

## Original filter as a finite exact moment sum

The unfiltered simple-pole result must not be transferred separately to a central or diffuse insertion. The original filter can instead be retained exactly through the finite-variable Macdonald moment formula.

Write \(P_\kappa(Z;p,t)\) for the Macdonald basis, \(Q_\kappa=b_\kappa P_\kappa\), and define

\[
p_1(Z)^s=\sum_{\substack{\kappa\vdash s\\\ell(\kappa)\le N}}
a_{s}^{\kappa}(p,t)\,P_\kappa(Z;p,t).
\tag{20}
\]

The finite norm ratio is

\[
R_{N,\kappa}(p,t)
=\prod_{i=1}^{\ell(\kappa)}
\frac{(t^{N-i+1};p)_{\kappa_i}}
{(pt^{N-i};p)_{\kappa_i}}.
\tag{21}
\]

Specializing the exact insertion formula in the facet note to the empty background partition gives

\[
I_N^{U,\mathrm{ac}}[(p_1p_{-1})^s]
=I_N^{U,\mathrm{ac}}[1]\,
\sum_{\substack{\kappa\vdash s\\\ell(\kappa)\le N}}
(a_s^\kappa)^2\,\frac{R_{N,\kappa}}{b_\kappa}.
\tag{22}
\]

The square is algebraic, not an absolute value. This meromorphic identity is first established in the inside domain and then continued with its original contour.

For the original filter \(B_N(Q_N)\), \(Q_N=1-p_1p_{-1}/N^2\), define the unchanged polynomial coefficients by

\[
B_N(1-x)=\sum_{s=0}^{K_N}\beta_{N,s}x^s.
\]

Its complete aggregate is the finite exact expression

\[
\boxed{
I_N^{U,\mathrm{ac}}[B_N]
=I_N^{U,\mathrm{ac}}[1]
\sum_{s=0}^{K_N}\frac{\beta_{N,s}}{N^{2s}}
\sum_{\substack{\kappa\vdash s\\\ell(\kappa)\le N}}
(a_s^\kappa)^2\frac{R_{N,\kappa}}{b_\kappa}.
}
\tag{23}
\]

The original degree, threshold, and rank normalization remain intact. At any fixed rank, (23) contains no omitted partition tail: only partitions of the finite degrees \(s\le K_N\) occur. Possible poles of its rational moment factor are not discarded. Because \(C_{K_N}+D_{K_N}=1\) exactly, the two moment polynomials sum to one and recover (6), including every cancellation of their combined normal principal parts. Dividing (23) once by \(I_1^U\) gives the corresponding \(SU(N)\) expression.

## Scope for the next aggregate

Equations (6), (10), (14), and (15) supply an exact all-rank aggregate representation and cancellation identity on the physical \(q=u=0\) axis. They retain the incidence through analytic continuation of the original contour; (23) retains the original filters. The result does not require the individual radial-colored or Young-stratum periods to have bounded pole order.

For nonzero \(u\) on the \(q=0\) Macdonald face, the empty-partition product is replaced by the full thermal partition trace. Its further same-wall cancellation and continuation are separate. Neither (11) nor the finite signed moment formula proves a pole-order or pressure theorem at the rotated \(u=iU\), or at nonzero second nome.
