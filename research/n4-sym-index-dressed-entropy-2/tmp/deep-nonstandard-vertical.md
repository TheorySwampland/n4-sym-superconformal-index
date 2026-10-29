# Complete vertical normal product in a deep quotient cusp

Date: 2026-10-28. Fifteenth analytic batch. Status: a new uniform vertical-character estimate, awaiting independent review. The exact nonstandard block and its physical triple-pole anchor are inputs. No standard determinant theorem is reproved and no parameter scan is used.

This note retains every nontrivial vertical character of a transformed subgroup \(H_{M,g,r'}\), \(Mg=m\), in the three-coset rank-\(3m\) family. A common refinement of the existing tiny real phase interval gives a subquadratic inverse cost for their complete product throughout \(Y>m/\log^8m\). The argument uses the smaller character-kernel quotient of each vertical block; applying the original degree-\(48m\) bound independently would lose the needed rate.

## Actual block and its additional period

Let \(B_{H,\chi}(\alpha)\) be the complete \(3\times3\) block of the punctured grid \(S=[2]^{-1}H\setminus H\), with the exact normalization of [the isogeny normal theorem](nonstandard-isogeny-normal.md). Write

\[
f_\chi(\alpha)=\det B_{H,\chi}(\alpha),\qquad
K_\chi=\ker\chi,\qquad d_\chi=\operatorname{ord}\chi.
\tag{1}
\]

The function \(f_\chi\) is invariant under every translation \(\alpha\mapsto\alpha+h_0\), \(h_0\in K_\chi\). Write the balanced kernel with completed theta logarithmic derivatives; their completion terms cancel, so reindexing introduces no period constant. Shift the index in each of its four terms by \(\pm h_0\) or \(\pm2h_0\). Untwisted sums are unchanged; twisted sums acquire only powers of \(\chi(h_0)=1\). The same argument applies to the common diagonal intra-coset eigenvalue. Thus the actual matrix, and not only its determinant divisor, descends to

\[
E_\tau/K_\chi.
\tag{2}
\]

Its degree on that quotient is at most \(48d_\chi\): the original possible pole set \([2]^{-1}([2]^{-1}H)\) has \(16m\) points with order at most three, and translation by \(K_\chi\), of size \(m/d_\chi\), acts freely.

Choose reduced coordinates

\[
\mathbb Z+\tau\mathbb Z+K_\chi
=\omega_\chi(\mathbb Z+\sigma_\chi\mathbb Z),\qquad
Y_\chi=\operatorname{Im}\sigma_\chi\ge\sqrt3/2.
\tag{3}
\]

Since the original curve stays in a fixed compact set and \(|K_\chi|=m/d_\chi\),

\[
Y_\chi\le C m/d_\chi,\qquad
|\omega_\chi|^2Y_\chi=\frac{\operatorname{Im}\tau}{m/d_\chi},
\qquad |\omega_\chi|\le C.
\tag{4}
\]

For the first inequality, a nonzero point of the enlarged period lattice has denominator at most \(m/d_\chi\) in the original lattice, hence length at least \(c/(m/d_\chi)\); compare its squared length with the covolume. No compactness of the quotient shape is assumed.

## Quantitative divisor anchor on the smaller quotient

The established physical-flavor anchor gives a point \(h_0\in H\) with

\[
|\chi(h_0)-1|\ge\sqrt3,\qquad
f_\chi(\alpha)
=\frac{r_\chi(h_0)^3}{(\alpha-h_0)^3}
+O((\alpha-h_0)^{-2}),
\qquad |r_\chi(h_0)|\ge\frac9{4\pi}.
\tag{5}
\]

In the reduced coordinate \(z=\alpha/\omega_\chi\), normalize

\[
\widetilde f_\chi(z)=\omega_\chi^3f_\chi(\omega_\chi z).
\]

Its triple-pole coefficient at \(h_0/\omega_\chi\) is exactly \(r_\chi(h_0)^3\), bounded away from zero independently of \(m,\chi\), and the shape. The possible pole points on this quotient belong to a finite group of order \(16d_\chi\); their mutual flat separation is at least \(c/d_\chi\).

The elliptic Green divisor identity with this pole coefficient gives the explicit lower bound

\[
\operatorname{dist}(\alpha,Z_\chi)\ge\eta
\quad\Longrightarrow\quad
\boxed{
\log|f_\chi(\alpha)|
\ge-C\left[
m+d_\chi\log(m+e)+d_\chi\log(1/\eta)
\right].
}
\tag{6}
\]

Here \(Z_\chi\) is the full zero divisor on the original torus, including all lifts from (2), and \(0<\eta<1/2\). The constant is absolute.

For completeness, the Green identity on a reduced torus bounds a function of divisor degree \(D\), with a specified nonzero pole coefficient and pole separation \(c/d_\chi\), from below by
\[
-CD\{Y_\chi+\log(d_\chi+e)+\log(1/\eta_{\rm quot})\}.
\]
The unknown zero positions in the constant term only use the universal lower Green bound; the other pole terms use their stated separation. Here \(D\le48d_\chi\), \(d_\chi Y_\chi\le Cm\) by (4), and \(\eta_{\rm quot}\ge\eta/|\omega_\chi|\). Returning from \(\widetilde f_\chi\) to \(f_\chi\) changes the lower bound by at most a constant because \(|\omega_\chi|\le C\). This proves (6) without an unquantified analytic prefactor.

## Every vertical character

For \(H_{M,g,r'}\), the vertical characters are

\[
\chi_{0,\nu}(j,k)=e^{2\pi i\nu k/g},\qquad
1\le\nu<g.
\tag{7}
\]

Their true carry is retained; it vanishes in this character formula because the horizontal index is zero. Their orders are

\[
d_\nu=\frac g{\gcd(g,\nu)},\qquad
\sum_{\nu=1}^{g-1}d_\nu\le g^2.
\tag{8}
\]

Multiplying (6) over every such character therefore gives

\[
\boxed{
\log\left|\prod_{\nu=1}^{g-1}f_{\chi_{0,\nu}}(\alpha)\right|
\ge-C\left[
mg+g^2\log(m+e)+g^2\log(1/\eta)
\right],
}
\tag{9}
\]

provided \(\alpha\) avoids their full zero divisors by distance \(\eta\). If \(g=1\), the product is empty and equals one. This includes modes whose winding or leading cusp coefficient vanishes.

## Common phase refinement

Let the existing common phase interval have size \(\rho_m\), with

\[
\log(1/\rho_m)=O\left(\frac m{\log^4m}+\log^C m\right).
\tag{10}
\]

The normal compact/transition theorem at cutoff \(m/\log^8m\) supplies such an interval. It can be any fixed-proportion subinterval of the one already retained by the standard and compact normal selections.

In the remaining very deep family,

\[
Y=\frac{m\,\operatorname{Im}\tau}{g^2|c\tau+d|^2}>
\frac m{\log^8m},
\]

so

\[
g\le C\log^4m.
\tag{11}
\]

There are at most \(m(1+\log m)\) subgroup labels. Using the conservative original zero degree \(48m\) for counting lifts, all their vertical zero divisors have total degree at most
\[
C m^2(1+\log m)\log^4m.
\]
Remove disks of radius
\[
\eta_m=\frac{\rho_m}{C[1+m^2(1+\log m)\log^4m]}
\tag{12}
\]
around these zeros, with the constant large enough to remove an arbitrarily small fixed fraction of the real interval. This choice may be intersected with the other proved exclusions; it does not choose an independent physical phase for each label.

At every retained real phase, (9)–(12) give

\[
\boxed{
\max_{H:\,Y>m/\log^8m}
\log^+\left|
\prod_{\nu=1}^{g-1}\det B_{H,\chi_{0,\nu}}
\right|^{-1}
\le C m\log^4m+O(\log^C m)=o(m^2).
}
\tag{13}
\]

More generally the sufficient condition is
\[
mg+g^2\log(1/\rho_m)=o(m^2)
\]
uniformly over the selected shapes. This explicit condition should be retained if a later normal-jet construction requires a smaller phase interval than (10).

## Scope

Equation (13) completes the entire vertical part of the nonzero-character normal product in the very deep family. The proof neither uses a standard determinant comparison nor assumes the punctured block is a principal minor. It keeps the actual triple-pole coefficient and all zero divisors on the character-kernel quotient.

The horizontal bulk and endpoint product, including its genuine quadratic cusp loss, must still be combined with the signed source action. The zero-character continuous current, first normal jet, physical cap assignment, and original incidence are outside this vertical estimate.
