# A higher antipodal pole in the two-row physical stratum

Date: 2026-10-23. At every even rank \(N=2m\), the actual positive Young stratum consisting of two horizontal rows of length \(m\) has a generically nonzero antipodal pole of order \(N-1\) at \(t_0=-p^{-a}\). Its original-root period, complete gamma source, factorial, and original diffuse filter are retained. For \(N\ge4\), this order is larger than the order \(N/2\) of the closed original-root cyclotomic component.

The result extends the \(N=4,D=2\) calculation in [the even-depth pinch](double-scalar-even-nome-depth-pinch.md). It prevents the maximal all-two-cycle argument within the closed source from identifying the highest coefficient of an arbitrary same-wall assembly. The new family is a genuine captured-row contribution; it is not an artificial remainder. The note also classifies its leading antipodal anchor contact among all two-anchor Young shapes. It does not establish the complete contour incidence or cancellation with other deficit sectors.

## Physical stratum and hypothesis

Fix \(a\ge1\), \(N=2m\), and

\[
t_0=-p^{-a},\qquad
h=1-p^{2a}t^2,\qquad
t=t_0(1-h)^{1/2}.
\tag{1}
\]

Take \(0<p,q<1\), retain \(w=pq/(tu)\), and exclude the additional physical divisor coincidences. The choice \(u=iU\), \(U>1\), is allowed. A sufficient generic condition for the pole classification at each fixed rank is multiplicative independence of the positive moduli \(p,q,U\), together with the stated regularity of the other physical factors. The small-nome region \(pU<1\), \(qU<p^{2a}\) is compatible with these conditions.

Let

\[
\Gamma(z)=\Gamma_e(z;p,q),\qquad
\varkappa=(p;p)_\infty(q;q)_\infty.
\]

The complete horizontal-row activity from [successive nome layer](double-scalar-nome-layer-row.md) is

\[
\mathfrak A_m(t,u)=
\varkappa
\frac{\displaystyle
\prod_{e=1}^m\Gamma(t^e)
\prod_{b=0}^{m-1}\Gamma(ut^{-b})}
{\displaystyle
\prod_{b=1}^{m-1}\Gamma(t^{-b})
\prod_{e=1}^m\Gamma(ut^e)}.
\tag{2}
\]

For two such rows with anchor ratio \(z=v_1/v_2\), the full cross factor telescopes exactly to

\[
\boxed{
\mathfrak R_{m,m}(z;t,u)=
\prod_{\epsilon=\pm1}
\frac{\displaystyle
\prod_{e=1}^m\Gamma(t^e z^\epsilon)
\prod_{b=0}^{m-1}\Gamma(ut^{-b}z^\epsilon)}
{\displaystyle
\prod_{b=0}^{m-1}\Gamma(t^{-b}z^\epsilon)
\prod_{e=1}^m\Gamma(ut^e z^\epsilon)}.
}
\tag{3}
\]

This is the literal product of every original pair interaction between the two row alphabets. The two-anchor stratum has deficit \(D=N-2\), with original Weyl normalization

\[
\mathcal T_{2m}(h;B)=
\frac{\mathfrak A_m(t,u)^2}{2}
\int_{\mathbb T^2}
\mathfrak R_{m,m}(v_1/v_2;t,u)\,
B_N(Z)\,d\mu(v_1)d\mu(v_2),
\tag{4}
\]

where

\[
Z=\{v_1,tv_1,\ldots,t^{m-1}v_1\}
\sqcup
\{v_2,tv_2,\ldots,t^{m-1}v_2\}.
\tag{5}
\]

The factor \(1/2\) is the original \(1/2!\) for two identical rows, not a product of scalar residue Jacobians. Equation (4) uses the normalized full \(U\)-root period convention. Any original abelian division is retained once outside the formula.

## Internal normal coefficient

Put \(f=\lfloor m/2\rfloor\). For \(L\ge0\), define the finite nonzero gamma pole coefficient

\[
r_L=\lim_{x\to p^{-L}}(1-p^Lx)\Gamma(x)
=\frac1{\varkappa\prod_{j=1}^{L}\theta(p^{-j};q)}.
\tag{6}
\]

Only even positive powers \(t^{2s}\) in (2) have a forced pole at (1). Since
\(1-p^{2as}t^{2s}=1-(1-h)^s=sh+O(h^2)\),
the exact leading internal coefficient is

\[
\begin{aligned}
\mathfrak a_m
:={}&\lim_{h\to0}h^f\mathfrak A_m(t,u)\\
={}&\varkappa
\left(\prod_{s=1}^{f}\frac{r_{2as}}s\right)
\left(\prod_{\substack{1\le e\le m\\e\ {\rm odd}}}
\Gamma(-p^{-ae})\right)
\frac{\displaystyle\prod_{b=0}^{m-1}\Gamma(ut_0^{-b})}
{\displaystyle
\prod_{b=1}^{m-1}\Gamma(t_0^{-b})
\prod_{e=1}^{m}\Gamma(ut_0^e)}.
\end{aligned}
\tag{7}
\]

It is generically finite and nonzero, including at the rotated scalar. Thus the two row activities supply pole order \(2f\).

## Complete antipodal anchor pinch

Let \(\mathcal O_m=\{e:1\le e\le m,\ e\text{ odd}\}\) and \(k=|\mathcal O_m|=\lceil m/2\rceil\). At \(z=-\zeta\), precisely the odd positive exponents in each orientation of (3) hit a forced gamma pole. Therefore

\[
\boxed{
\mathfrak R_{m,m}(-\zeta;t,u)=
\frac{G_m(\zeta,h)}
{\displaystyle\prod_{e\in\mathcal O_m}
(1-(1-h)^{e/2}\zeta)
(1-(1-h)^{e/2}/\zeta)},
}
\tag{8}
\]

where \(G_m\) is holomorphic near \((\zeta,h)=(1,0)\). Its complete physical value is

\[
\begin{aligned}
g_m:=G_m(1,0)
={}&
\left(\prod_{e\in\mathcal O_m}r_{ae}^{\,2}\right)
\left(\prod_{\substack{1\le e\le m\\e\ {\rm even}}}
\Gamma(-p^{-ae})^2\right)\\
&\times
\frac{\displaystyle
\prod_{b=0}^{m-1}\Gamma(-ut_0^{-b})^2}
{\displaystyle
\prod_{b=0}^{m-1}\Gamma(-t_0^{-b})^2
\prod_{e=1}^m\Gamma(-ut_0^e)^2}.
\end{aligned}
\tag{9}
\]

Every factor comes from the full two-row kernel; no extra regular exponential source is multiplied onto it. The genericity hypothesis makes \(g_m\ne0\).

For \(h>0\), put \(\zeta=e^{ix}\) and scale \(x=hy\). The denominator in (8) has the exact leading scaling

\[
\prod_{e\in\mathcal O_m}
|1-(1-h)^{e/2}e^{ihy}|^2
=h^{2k}
\prod_{e\in\mathcal O_m}
\left[(e/2)^2+y^2\right](1+o(1))
\tag{10}
\]

on compact \(y\)-sets. A fixed small angular neighborhood has the standard integrable majorant
\(C h^{-2k}\prod_e[(e/2)^2+(x/h)^2]^{-1}\).
The rescaled integral therefore converges, with the positive finite constant

\[
\boxed{
J_m=\frac1{2\pi}\int_{\mathbb R}
\prod_{e\in\mathcal O_m}
\frac1{(e/2)^2+y^2}\,dy>0.
}
\tag{11}
\]

It follows as an original-root current that

\[
h^{2k-1}\mathfrak R_{m,m}(z;t,u)
\longrightarrow g_mJ_m\,\delta_{-1}(z)
\tag{12}
\]

in an antipodal neighborhood.

For this equal-row family, the rest of the full ratio circle is lower order. At \(z=1\), the even positive exponents produce \(f\) factors in each orientation, while the two denominator \(\Gamma(z^\epsilon)\) factors retain the quadratic vector zero. Its local ratio integral has order at most
\(\max(0,2f-3)\).
After multiplying the two activities, the diagonal contribution has order at most
\(\max(2f,4f-3)<2m-1\).
Away from \(z=\pm1\), the cross factor is regular at the wall. The genericity hypothesis excludes any other forced unit-radius pole. Thus (12) supplies the leading coefficient of the complete original-root period of this stratum.

## Nonzero higher pole and original filter

On the support \(v_2=-v_1\), the alphabet (5) consists of exact pairs

\[
\{t^jv_1,-t^jv_1\},\qquad0\le j<m.
\]

Hence both first moments vanish:

\[
p_1(Z)=p_{-1}(Z)=0,\qquad Q_N(Z)=1.
\tag{13}
\]

The original diffuse binomial filter is therefore exactly one in the leading contact, while the central filter is zero. Its degree and threshold have not changed. In particular, this companion cannot be discarded merely by assigning the known antipodal highest contact to the diffuse sector.

Since \(2f+2k-1=2m-1=N-1\), equations (4), (7), and (12) prove

\[
\boxed{
\lim_{h\downarrow0}h^{N-1}\mathcal T_N(h;1)
=
\lim_{h\downarrow0}h^{N-1}\mathcal T_N(h;D_{K_N}(Q_N))
=\frac{\mathfrak a_m^{\,2}g_mJ_m}{2}\ne0.
}
\tag{14}
\]

This coefficient is a meromorphic nonzero function of the retained physical parameters. At \(m=2\), \(J_2=1\), and (14) is precisely the previously established two-horizontal-pair coefficient \(V_{2a}^2C_a/2\). At \(m=1\), it reduces to the elementary two-root antipodal contact.

The original determinant-one trace projection preserves the contact: its two anchor solutions have the same local density and their coarea normalization gives the original normalized period. An external original abelian scalar division, if used, is finite and nonzero at a generic point and is applied once. No attached slot acquires an independent Fourier mark.

## Antipodal classification within the two-anchor Young list

There is a useful local uniqueness statement that does not require treating an uncompleted center collision as regular.

Let \(\lambda,\mu\) be arbitrary positive Young shapes with \(|\lambda|+|\mu|=N\), and write their row lengths as \(\lambda_j,\mu_j\), with zero tails. The full cross character is

\[
-(1-t)(1-u)
\left[zB_\lambda B_\mu^*+z^{-1}B_\mu B_\lambda^*\right].
\tag{15}
\]

The coefficient of \(u^0\) in its \(z\)-orientation is exactly

\[
\boxed{
\sum_{j\ge1}
\sum_{b=\mu_{j+1}}^{\mu_j-1}
\left(t^{\lambda_j-b}-t^{-b}\right).
}
\tag{16}
\]

At the antipodal anchor ratio, the only forced poles have positive odd exponents in the first term. The second term has exponent at most zero and supplies no forced pole at \(z=-1\). Let \(P_{\lambda\mu}\) count these positive odd exponents. Each drop interval has length \(\mu_j-\mu_{j+1}\), so

\[
P_{\lambda\mu}
\le\sum_j\left\lceil
\frac{\mu_j-\mu_{j+1}}2\right\rceil.
\tag{17}
\]

The exact pure-nome internal order is

\[
h_\lambda=
\sum_j\left\lfloor
\frac{\lambda_j-\lambda_{j+1}}2\right\rfloor,
\tag{18}
\]

and similarly for \(\mu\). Combining (17) and its reverse orientation with (18) proves

\[
h_\lambda+h_\mu+
P_{\lambda\mu}+P_{\mu\lambda}
\le\lambda_1+\mu_1.
\tag{19}
\]

A local one-dimensional paired pinch reduces the total denominator order by one after integration. If all moving poles are on one side, its order can only be smaller; a regular contribution has order at most \(h_\lambda+h_\mu\). Consequently the antipodal neighborhood has pole order at most

\[
\max\!\left(
h_\lambda+h_\mu,\,
\lambda_1+\mu_1-1
\right).
\tag{20}
\]

For \(N\ge4\), order \(N-1\) requires
\(\lambda_1+\mu_1=N\), so both diagrams must be horizontal rows. Write their lengths \(L\ge H\), with \(L+H=N\). Because \(N\) is even, they have the same parity. Direct counting gives antipodal order

\[
\frac N2+H-1
=N-1-\frac{L-H}{2}.
\tag{21}
\]

Thus the equal pair \(L=H=m\) is the unique two-anchor Young shape that can contribute order \(N-1\) at the antipodal anchor locus. The completed two-anchor current has the nonzero local distribution (14) there.

This statement concerns the antipodal anchor neighborhood. Other shapes may have static center poles at \(z=1\) before their Young terms are grouped. The full original center grouping and its inherited cycle must be retained before making a global fixed-deficit pole-order assertion. No claim that (14) is the highest coefficient of the complete index is made from local uniqueness alone.

## Consequence for the aggregate question

The closed original-root current has at most \(m=N/2\) resonant two-cycles and its known highest coefficient is \(H_N\). The captured stratum above instead uses \(N-2\) auxiliary captures, two internal row activities, and a higher multiplicity antipodal contact of its two remaining original anchors. These are different actual strata with the same scalar wall.

For \(N\ge4\), its pole order \(N-1\) exceeds \(m\). Therefore the following cannot be inferred from maximal two-cycle counting inside the closed source: that every same-wall companion has pole order below \(m\), that the full aggregate is cleared by \(h^m\), or that its highest coefficient is \(H_N\). A completed contour identity would have to cancel or retain the explicit coefficient (14), together with its lower normal coefficients, before any of those assertions could be used.

The exact incidence of this positive Young stratum in a proposed continuation remains inherited from that continuation. The present calculation does not assign it a new incidence, nor show that its contribution survives a larger sum over deficits, other captured-state families, or an exterior boundary. It gives a concrete physical term that the required aggregate identity must include.
