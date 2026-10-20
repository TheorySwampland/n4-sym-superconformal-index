# Uniform vertical packet constant and first normal jet

Continuation: [the resolved atlas](finite-beta-vertical-packet-resolved-atlas.md) and [compact packet trace bound](finite-beta-packet-compact-trace-bound.md) now include the extreme fibers, bases, complete collision class, and compact period. The present note supplies the regular-locus input to that stronger group bound.

Date: 2026-10-20. For the actual vertical three-packet family \(N=3m\), the exact determinant factorization from [the packet determinant calculation](finite-beta-packet-determinant-factorization.md) upgrades the local multiplier-one result to an exact restriction formula on the ordinary continuous curve:

$$
\boxed{
\Delta_m(\lambda)=C_mF(\lambda)^{m-1},\qquad
S_m|_C=B_mF(\lambda),\qquad
F(\lambda)=\frac{(\lambda+1)^2}{\lambda},\quad
B_m=\frac{mK_m}{C_m}.
}
\tag{1}
$$

Here \(S_m\) is the actual source after eliminating the nonzero packet modes, and \(K_m\) is the full gamma-source constant of [the vertical spectrum calculation](finite-beta-vertical-packet-soft-spectrum.md). This note computes \(C_m\), with its complex phase, and proves a first-normal-jet bound uniform on every fixed compact \(K\subset\mathbb C^*\setminus\{-1\}\). Both the reduced source and its actual first normal jet have quadratic upper rate \(-3\beta/8\) there.

The estimate does not reach \(\lambda\) that approaches zero or infinity exponentially with \(m\), and it does not resolve the coincident-packet locus \(\lambda=-1\). These regions remain part of the proper group; they have not been discarded from a complete trace. The new deductions await independent review.

## Convention and exact input

Retain

$$
N=3m,\qquad
\beta=\frac{\pi}{\sqrt{15}},\qquad
\tau=-\frac1{10}+\frac{i}{2\sqrt{15}},\qquad
p=e^{2\pi i\tau},\qquad
q=e^{2\pi i\tau/m},\qquad
\delta=\frac{\beta}{9m^2}.
\tag{2}
$$

The multiplier and source use all physical flavors:

$$
a=e^{-4\pi i/5-\delta/2},\qquad
t=a^2,\qquad v=p/a,\qquad
R(x)=W(px)/W(x).
\tag{3}
$$

Let

$$
Q=e^{-2\pi i/\tau},\qquad
\log Q=-2\pi i/\tau,\qquad
\Lambda=-\log|Q|=\frac{5\pi\sqrt{15}}2.
\tag{4}
$$

All powers of \(Q\) use the displayed logarithm. The dimensionless \(3\times3\) block in [the vertical spectrum note](finite-beta-vertical-packet-soft-spectrum.md) is \(M_s\), so the actual Fourier block is \(L_s=mM_s\). The exact companion factorization reads

$$
\det L_s(\lambda)=c_{m,s}F(\lambda),\qquad
C_m=\prod_{s=1}^{m-1}c_{m,s},\qquad
\Delta_m=\prod_{s=1}^{m-1}\det L_s.
\tag{5}
$$

Its proof uses rational descent in \(\lambda\), the bound of one on the pole order at each of zero and infinity, and the double zero at \(-1\). It concerns the restriction to the continuous curve, not the normal derivative of a determinant off that curve.

The independent exact source identity is

$$
\mathcal W_N|_C=K_mF(\lambda)^m,\qquad
S_m=\frac{m\mathcal W_N}{\Delta_m}.
\tag{6}
$$

Equations (5)–(6) give (1). It remains essential to compute the normal jet from the off-curve expression in (6).

## Complex determinant constant

For \(c>0\), define

$$
\eta_c=e^{\delta c/(2\tau)},\qquad
U_c=\eta_cQ^{c/10},\qquad
H_c=\eta_c^{-5},\qquad
\varepsilon_m=U_m.
\tag{7}
$$

The endpoint factor is

$$
\mathfrak a(U,H)
=\frac{(1-U^2)^3(1-HU^2)^2}{1-H^2U^{10}},
\qquad
\mathfrak a_s=\mathfrak a(U_s,H_s).
\tag{8}
$$

Uniformly for \(1\le s<m\),

$$
\boxed{
c_{m,s}
=\frac{m^3}{\tau^3}\varepsilon_m^2
\mathfrak a_s\mathfrak a_{m-s}
\left[1+O(|\varepsilon_m|)\right].
}
\tag{9}
$$

The implicit constant is independent of the mode. In particular, these constants are nonzero for all sufficiently large \(m\).

To derive (9), rewrite the exact positive and negative Fourier coefficients as \(\tau^{-1}d(U_c,H_c)\) and \(\tau^{-1}e(U_c,H_c)\), where

$$
d(U,H)=
\frac{U^2+2HU^4-2HU^6-H^2U^8}{1-H^2U^{10}},
$$
$$
e(U,H)=
\frac{-2U-HU^3+HU^7+2H^2U^9}{1-H^2U^{10}}.
\tag{10}
$$

At \(\lambda=1\), use the exact alias block of the earlier note. Set

$$
U=U_s,\quad V=U_{m-s},\quad
H=H_s,\quad J=H_{m-s},
\qquad UV=\varepsilon_m,\quad HJ=H_m.
\tag{11}
$$

Every positive-index alias is a normally convergent function of either \((U\varepsilon_m^\ell,H H_m^\ell)\) or \((V\varepsilon_m^\ell,J H_m^\ell)\). The zero-index row aliases have the same property with \((\varepsilon_m^\ell,H_m^\ell)\). Consequently the block is analytic in a fixed small bidisk in \(U,V\), with \(H,J\) in a fixed neighborhood of one.

The determinant is divisible by \(U^2V^2\). At \(V=0\), the first two packet rows and columns agree after the Fourier phase change; the coefficient linear in \(V\) also vanishes because the first row aliases have opposite signs, while the common diagonal correction starts at \(U^2V^2\). The same argument applies at \(U=0\).

The endpoint coefficient, retaining the aliases at both \(m-s\) and \(m+s\), is

$$
\left.\frac{\tau^3\det M_s}{4U^2V^2}\right|_{V=0}
=k^2(d-d^2+e^2)+8ek+12+4d
=\mathfrak a(U,H),
\qquad k=U+U^{-1}.
\tag{12}
$$

The last equality is a rational identity after substituting (10). At \(H=1\), it reduces to \((1-U^2)^5/(1-U^{10})\), the endpoint coefficient already obtained at zero regulator.

Thus the analytic function

$$
\frac{\tau^3\det M_s}{4U^2V^2}
-\mathfrak a(U,H)\mathfrak a(V,J)
\tag{13}
$$

vanishes on both coordinate axes. It is divisible by \(UV\), with a uniform bound on a smaller bidisk. The actual values satisfy \(|U_s|,|U_{m-s}|<\rho<1\) for a fixed small \(\rho\), and \(\mathfrak a\) is bounded above and away from zero there. Evaluating (13) and dividing by \(F(1)=4\) proves (9). This argument treats all modes together rather than extrapolating a fixed-mode limit.

The product constant can be written explicitly. Define the nonzero convergent product

$$
\mathcal A_\infty
=\prod_{s=1}^{\infty}\frac{(1-Q^{s/5})^5}{1-Q^s}.
\tag{14}
$$

In the original variables,

$$
\mathfrak a_s
=
\frac{(1-\eta_s^2Q^{s/5})^3
(1-\eta_s^{-3}Q^{s/5})^2}{1-Q^s}.
\tag{15}
$$

The first derivative of \(\log\mathfrak a_s\) with respect to \(\delta\) vanishes at zero regulator: the two numerator multiplicities give \(3\cdot2+2\cdot(-3)=0\). The second derivatives are bounded by a constant times \(s^2|Q|^{s/5}\) in a common neighborhood. Therefore

$$
\prod_{s=1}^{m-1}\mathfrak a_s
=\mathcal A_\infty
\left[1+O(\delta^2)+O(|Q|^{m/5})\right].
\tag{16}
$$

Multiplying (9) gives the actual complex asymptotic

$$
\boxed{
C_m=
\left(\frac{m^3}{\tau^3}\right)^{m-1}
Q^{m(m-1)/5}
\exp\!\left(\frac{\delta m(m-1)}{\tau}\right)
\mathcal A_\infty^2
\left[1+O(m^{-4})\right].
}
\tag{17}
$$

Before substituting \(\delta=\beta/(9m^2)\), the relative remainder is \(O(\delta^2+m|\varepsilon_m|+|Q|^{m/5})\). The regulator factor in (17) tends to \(\exp[\beta/(9\tau)]\); it is not an unspecified phase. In particular,

$$
\lim_{m\to\infty}\frac{\log|C_m|}{9m^2}=-\frac56\beta,
\qquad
\lim_{m\to\infty}\frac{\log|B_m|}{9m^2}=-\frac38\beta.
\tag{18}
$$

The second equality uses the full-source rate \(\log|K_m|/(9m^2)\to-29\beta/24\) proved in the earlier note.

## Fixed compact region

Let \(K\subset\mathbb C^*\setminus\{-1\}\) be compact. Work on a finite cover by simply connected parameter neighborhoods with fixed logarithm and square-root branches. Put \(r=\sqrt\lambda\), and choose center lifts

$$
x_A=1,\qquad x_B=q^b,\qquad x_C=-q^c,
\qquad
z=e^{2\pi ib},\quad h=e^{2\pi ic}.
\tag{19}
$$

At \(\lambda=1\), take \(b=c=1/2\). The three oriented edge equations are

$$
R_H(q^b)=\lambda,\qquad
R_H(-q^{c-b})=\lambda,\qquad
R_H(-q^{-c})=\lambda.
\tag{20}
$$

The actual inverse branches have the uniform expansions

$$
z=-\lambda\,[1+O_K(\varepsilon_m^2)],
$$
$$
h=-r\left[1+\varepsilon_m(r-r^{-1})
+O_K(\varepsilon_m^2)\right],\qquad
\frac hz=r^{-1}\left[1+\varepsilon_m(r-r^{-1})
+O_K(\varepsilon_m^2)\right].
\tag{21}
$$

For completeness, integration of the exact zero-mode Fourier series gives, with \(Z=e^{2\pi i\zeta}\),

$$
R_H(q^\zeta)
=-Z\exp\!\left[
\varepsilon_m^2(Z-Z^{-1})+O_K(\varepsilon_m^4)
\right],
$$
$$
R_H(-q^\zeta)
=Z^{-2}\exp\!\left[
-2\varepsilon_m(Z-Z^{-1})
-\varepsilon_m^2(Z^2-Z^{-2})
+O_K(\varepsilon_m^3)
\right].
\tag{22}
$$

The implicit-function theorem applied on fixed \(Z\)-annuli gives (21), uniformly with its bounded scaled-coordinate derivatives. The Abel relation supplies the third inverse branch. It also shows that no branch value of the degree-three map remains in a fixed compact subset of \(\mathbb C^*\) as \(m\to\infty\). Winding around zero may permute the two negative inverse branches; the finite local cover keeps this monodromy.

The exact factorization (5), together with (9), yields

$$
\left|\det L_s(\lambda)\right|
\asymp_K m^3|\varepsilon_m|^2,
\qquad 1\le s<m,\quad \lambda\in K.
\tag{23}
$$

Thus the transverse elimination is valid throughout this ordinary compact region for all sufficiently large \(m\). There are no omitted determinant zeros in \(K\). The zero at \(\lambda=-1\) is retained in the exact factorization and lies outside the scope of this elimination chart.

From (1) and (18),

$$
\boxed{
\sup_{\lambda\in K}
\left|
\frac{\log|S_m(\lambda)|}{N^2}+\frac38\beta
\right|\longrightarrow0.
}
\tag{24}
$$

In fact, the tangential dependence is exactly \(F(\lambda)\), not merely its leading asymptotic. This statement alone still says nothing about the normal derivative.

## Actual first normal derivative

Use local logarithmic center coordinates

$$
P=\log x_B,\qquad T=\log x_C,
\qquad
f_1=1-A_B,\qquad f_2=1-A_C,
\qquad h_{\mathrm n}=f_1,\quad t_{\mathrm n}=T.
\tag{25}
$$

Write \(J_h=\partial_Pf_1\). On the branch, the effective logarithmic derivative is \(m/\tau+O_K(m|\varepsilon_m|^2)\) on the positive edge and \(-2m/\tau+O_K(m|\varepsilon_m|)\) on each negative edge. It follows that

$$
J_h=\frac m\tau[1+O_K(\varepsilon_m)],\qquad
|\partial_PJ_h|\le C_Km^2.
\tag{26}
$$

This chart therefore has a normal derivative of size \(m\), uniformly on \(K\). In the same scaled chart,

$$
f_2=h_{\mathrm n}
\bigl(\phi_0+h_{\mathrm n}\phi_1+O(h_{\mathrm n}^2)\bigr),
\qquad
\phi_0=-2+O_K(\varepsilon_m),\quad
\phi_1=-3+O_K(\varepsilon_m).
\tag{27}
$$

Indeed, the limiting multipliers in (22) give \(A_C=A_B^{-2}\). Hence \(1-A_C=1-(1-h_{\mathrm n})^{-2}=-2h_{\mathrm n}-3h_{\mathrm n}^2+\cdots\). The actual map and its derivatives converge uniformly in a fixed scaled normal neighborhood.

The off-curve determinant derivative must be evaluated before restricting to the branch:

$$
\partial_P\log\Delta_m
=\sum_{s=1}^{m-1}
\operatorname{tr}\!\left(L_s^{-1}\partial_PL_s\right).
\tag{28}
$$

Every original pair ratio in (19), including its internal grid shifts, stays near one of the two original period circles. Those circles stay a positive distance from the chiral poles of \(D=x\partial_x\log R\) and its derivative. Thus

$$
\|L_s\|+\|\partial_PL_s\|\le C_Km.
\tag{29}
$$

The adjugate bound and (23) imply

$$
\|L_s^{-1}\|\le\frac{C_K}{m|\varepsilon_m|^2},
\qquad
|\partial_P\log\Delta_m|
\le C_Km|\varepsilon_m|^{-2}.
\tag{30}
$$

This bound keeps the exponentially small modes. Replacing their inverse matrices by a polynomial estimate would not be justified.

For the physical source, no chiral pole or zero approaches the two circles. The only small distances come from vector zeros on the positive circle. Since \(K\) avoids \(-1\), \(b\) stays a positive distance from the integer lattice in the local lift; every positive cross-packet ratio is at least \(c_K/m\) from a vector zero. The logarithmic derivative of one pair source is consequently \(O_K(m)\). There are \(O(m^2)\) cross pairs and the internal packet source is center-independent, giving the sufficient bound

$$
|\partial_P\log\mathcal W_N|\le C_Km^3.
\tag{31}
$$

Combining the actual expression \(S_m=m\mathcal W_N/\Delta_m\) with (26), (30), and (31) gives

$$
\boxed{
|\partial_{h_{\mathrm n}}\log S_m|
\le C_K\bigl(m^2+|\varepsilon_m|^{-2}\bigr).
}
\tag{32}
$$

In particular, the first normal logarithmic derivative is at most \(e^{O_K(m)}\), which is subquadratic in its logarithm. This is a bound on the actual normal derivative; it is not obtained by differentiating \(B_mF(\lambda)\).

Write the reduced source in the normal chart as

$$
\Omega_m^{\mathrm{red}}
=\omega_m(h_{\mathrm n},t_{\mathrm n})\,
dh_{\mathrm n}\wedge dt_{\mathrm n},\qquad
\omega_m=\omega_{m,0}+h_{\mathrm n}\omega_{m,1}
+O(h_{\mathrm n}^2).
\tag{33}
$$

The coordinate-change formulas are

$$
\omega_{m,0}=\frac{S_m}{J_h},\qquad
\frac{\omega_{m,1}}{\omega_{m,0}}
=\frac{\partial_P\log S_m}{J_h}
-\frac{\partial_PJ_h}{J_h^2}.
\tag{34}
$$

Therefore

$$
\left|\frac{\omega_{m,1}}{\omega_{m,0}}\right|
\le C_K\bigl(1+m^2+|\varepsilon_m|^{-2}\bigr),
\tag{35}
$$

and

$$
\boxed{
\limsup_{m\to\infty}\frac1{N^2}
\log\sup_{\lambda\in K}
\left(|\omega_{m,0}|+|\omega_{m,1}|\right)
\le-\frac38\beta.
}
\tag{36}
$$

For \(\omega_{m,0}\) alone the limit is equality. The first jet may have additional cancellations, so no lower bound is asserted for it.

## Scope of the compact estimate

Equations (24) and (36) hold for every fixed compact contour or compact annulus contained in \(\mathbb C^*\setminus\{-1\}\), after the finite branch cover just described. They retain the full gamma source, all nonzero Fourier modes, and the correct single effective period character of the vertical packet. The normal map coefficients remain bounded by (27). Fixed smooth period representatives on these local parameter neighborhoods introduce no quadratic growth.

The estimate has three distinct boundaries.

* At \(\lambda=-1\), two packets coincide and every nonzero Fourier determinant vanishes. Equation (1) gives a regular restricted coefficient after formal cancellation, but does not license elimination of the singular normal directions or determine their resolved trace.
* The fixed-compact estimates do not cover the critical-value regions at exponentially small or large \(\lambda\). The scalar factor \(F(\lambda)\) is explicit there, but the remaining normal and period data require their own analysis.
* A bound on these local coefficients is not a bound on the complete compact Serre pairing or on the signed sum of different proper groups.

The concrete advance is a uniform estimate for the ordinary finite-\(\lambda\) portion of the actual growing-rank family, including its first normal jet. The unresolved part is now concentrated in the singular packet group and the noncompact parameter regimes, rather than an unspecified soft determinant on the fixed compact region.
