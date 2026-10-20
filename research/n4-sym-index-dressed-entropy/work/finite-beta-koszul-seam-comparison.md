# A precise seam comparison for the Koszul trace

Subsequent result: [the global physical Koszul trace](finite-beta-global-koszul-trace.md) proves that the remainder \(\mathcal E_N\) defined here vanishes for the actual balanced equal-nome family, by gluing the cleared source complex across the mixed boundary. The derivation below is retained with its original intermediate scope.

Date: 2026-10-20. The explicit source descent in [the Koszul note](finite-beta-koszul-source-descent.md) has the correct physical seam coefficient: concentrating the smooth period coordinate at its cut makes each integrated seam factor exactly the original source in the lower period representative. The highest seam intersection is the original gauge cycle.

A compactly supported Koszul representative gives an exact comparison between that gauge period and the canonical proper trace. The remaining term is an explicit integral over a target collar together with the part of the gauge cycle outside that collar. This construction fixes the normalization and retains the missing current; it does not prove that the remaining term vanishes. The deductions await independent review.

## Convention

Use the unnormalized top form \(\Omega\), the resolved map \(F:X_U\to U\), and

$$
f_i=1-A_i,\qquad
\ell_i=\log A_i,\qquad
g_i=\ell_i/f_i,\qquad
De_i=f_i
\tag{1}
$$

from the source-descent note. Its closed cocycle is

$$
\alpha_\rho
=e^{-\sum_i\rho_i\ell_i}\Omega
\exp\!\left[-\sum_i g_i(\bar\partial\rho_i)e_i\right].
\tag{2}
$$

The canonical proper trace is denoted \(\mathfrak T_N\), with target frame \(\bigwedge_i d\log A_i\). Thus at a simple finite fiber it is the sum of the complete source divided by the logarithmic Bethe Jacobian.

Let \(\mathcal A\) be the original angular gauge cycle, moved inward by small generic amounts if needed. Such a move crosses no physical pole. It is useful to choose these amounts generically so the lifted real seam intersections are transverse to the strata of the fixed resolution. They can remain inside the pole-free inward collar of the original unit circles.

For \(d=N-1\), set

$$
c_N=\frac{\mathcal I_1^d}{N!},
\qquad
\mathcal I_N
=\frac{c_N}{(2\pi i)^d}\int_{\mathcal A}\Omega.
\tag{3}
$$

The quotient normalization is the one in [the current-closure note](finite-beta-bethe-current-closure.md).

## Sharp seam

On each period coordinate, let \(t_i\) increase by one under \(z_i\mapsto pz_i\). A fundamental interval is \(0<t_i<1\). Choose a smooth \(\rho_{i,\varepsilon}\) that is zero away from a strip of width \(\varepsilon\) near its upper boundary, rises from zero to one in that strip, and extends by

$$
\rho_{i,\varepsilon}(t_i+1)
=\rho_{i,\varepsilon}(t_i)+1.
\tag{4}
$$

This is an allowed smooth period coordinate. Near a seam, let \(\Omega_-\) denote the lower representative. At its upper representative,

$$
\Omega_+=A_i\Omega_-.
\tag{5}
$$

On a finite-target chart the coefficients are smooth and bounded. In the limit \(\varepsilon\to0\), integration in the transverse seam coordinate freezes \(A_i\) and \(\Omega_+\) at their seam values. The coefficient from the \(i\)-th factor of (2) is then exactly

$$
\begin{aligned}
-g_i\Omega_+\int_0^1e^{-r\ell_i}\,dr
&=-\frac{\ell_i}{1-A_i}
A_i\Omega_-\frac{1-A_i^{-1}}{\ell_i}\\
&=\Omega_-.
\end{aligned}
\tag{6}
$$

The identity extends to \(A_i=1\) by continuity. No estimate of a small period character is used.

The same calculation applies simultaneously to a set \(S\) of seams. The source at their upper vertex is \(A_S\Omega_-\), and the independent seam factors cancel \(A_S\). Reordering the Dolbeault forms and the Koszul generators gives the standard sign \((-1)^{|S|(|S|-1)/2}\). For the highest component this sign also cancels the sign needed to put the complex volume orientation into coordinate-by-coordinate order.

Consequently, if \(b\) is a smooth compactly supported function in \(X_U\), the highest Koszul coefficient satisfies

$$
\boxed{
\lim_{\varepsilon\to0}
\int_{X_U}b\,(\alpha_{\rho_\varepsilon})_{\mathrm{top}}
=\int_{\mathcal A}b\,\Omega.
}
\tag{7}
$$

Here “top” means the coefficient of \(e_1\cdots e_d\), of Dolbeault degree \(d\), identified with an ordinary \((d,d)\)-form using the stated orientation. The right side automatically includes only the part of \(\mathcal A\) in the support of \(b\). Transversality ensures that the seam limits and their products are well-defined. Equivalently, (7) can be interpreted through the displayed smooth approximations.

Equation (7) is a local comparison in the finite-target region. The support condition on \(b\) cannot be discarded without controlling the other target strata.

## Compact localization

Choose \(\chi_U\in C_c^\infty(U)\) equal to one near \(\mathbf1\), and put \(\chi=F^*\chi_U\). Its support in \(X_U\) is compact because \(F\) is proper. On \(X_U\setminus F^{-1}(\mathbf1)\), define

$$
\sigma=\frac{\sum_i\overline{f_i}e_i}{\sum_i|f_i|^2},
\qquad
H=\sigma(1+\bar\partial\sigma)^{-1}.
\tag{8}
$$

The inverse is a finite exterior-algebra series. Since

$$
D\sigma=1+\bar\partial\sigma,\qquad
D(\bar\partial\sigma)=0,
\tag{9}
$$

one has \(DH=1\). The explicit compact representative is

$$
\boxed{
\widehat\alpha_{\chi,\rho}
=\chi\alpha_\rho+(\bar\partial\chi)H\alpha_\rho.
}
\tag{10}
$$

The second term is smooth because \(\bar\partial\chi\) is supported away from the special fiber. The sign in (10) is fixed by

$$
D\!\left((\bar\partial\chi)H\alpha_\rho\right)
=-(\bar\partial\chi)\alpha_\rho,
\tag{11}
$$

so \(D\widehat\alpha_{\chi,\rho}=0\). Near the special fiber, \(\widehat\alpha=\alpha\); away from it the Koszul complex is contractible by (8). Hence (10) represents the same localized class as \(\alpha\), with compact support.

Proper pushforward commutes with this construction. On the target, the Koszul sequence is the regular coordinate sequence \(1-A_i\). The local residue normalization therefore gives

$$
\boxed{
\frac1{(2\pi i)^d}
\int_{X_U}
(\widehat\alpha_{\chi,\rho})_{\mathrm{top}}
=(-1)^d\mathfrak T_N.
}
\tag{12}
$$

The factor \((-1)^d\) comes from using \(1-A_i\) in the Koszul differential and \(d\log A_i\) in the trace frame. It is fixed by the local model \(f_i=u_i\). A product cutoff in that model gives the compact cocycle

$$
du_1\wedge\cdots\wedge du_d
\prod_i\left[
\chi_i+\frac{\bar\partial\chi_i}{u_i}e_i
\right].
\tag{13}
$$

Each one-variable top integral is \(2\pi i\), so (12) agrees with the ordinary Grothendieck residue. Proper pushforward and the target Koszul resolution give the same formula for a positive-dimensional source fiber; no flatness of \(F\) is used.

The integral in (12) is independent of \(\rho\) and of the cutoff. For example, the difference of two compact representatives of the same localized class is \(D\)-exact with compact support. Its highest coefficient is \(\bar\partial\)-exact, and its integral vanishes.

## Exact physical remainder

Apply (7) with \(b=\chi\) to (10)--(12). Define

$$
\begin{aligned}
\mathcal E_N(\chi)
={}&\frac1{(2\pi i)^d}
\int_{\mathcal A}(1-\chi)\Omega\\
&-\frac1{(2\pi i)^d}
\lim_{\varepsilon\to0}
\int_{X_U}
\left[
(\bar\partial\chi)H\alpha_{\rho_\varepsilon}
\right]_{\mathrm{top}}.
\end{aligned}
\tag{14}
$$

This is an explicit current expression: the second term is supported over the compact target collar where \(\chi_U\) changes. It contains all seam degrees of (2), rather than only the highest seam intersection. Its limit exists by subtracting (7) from the cutoff-independent integral (12), or directly by the transverse seam construction.

The exact comparison is

$$
\boxed{
\mathcal I_N
=c_N\left[(-1)^d\mathfrak T_N+\mathcal E_N(\chi)\right].
}
\tag{15}
$$

Although (14) uses a cutoff, its value does not depend on that cutoff. Equation (15) supplies neither a vanishing theorem nor a useful size bound for \(\mathcal E_N\). In particular, the first integral in (14) is not small merely because the collar is small. It must be compared with the transgression term, with their complex phases retained.

At rank two, the independently established physical three-sheet formula implies \(\mathcal E_2=0\). At general rank, setting \(\mathcal E_N=0\) is precisely the comparison that remains to be proved. The basic-sector incidence cannot be inferred by dropping (14).

## Polar boundary and mixed seam

There is a useful algebraic form of the seam coefficient. With \(f_i=1-A_i\), put

$$
\Psi=\frac{\Omega}{\prod_i f_i}.
\tag{16}
$$

If \(\Delta_i=1-T_i\) denotes the lower-minus-upper period difference, then the exact automorphy gives

$$
\boxed{
\Delta_S\Psi
=\frac{\Omega}{\prod_{i\notin S}f_i}.
}
\tag{17}
$$

Thus deleting denominator factors along a seam is an alternating sum of actual physical vertices of the closed period cell. When the cuts obey the common physical annulus hypothesis of [infinite-target regularity](finite-beta-infinite-target-regularity.md), that theorem proves, for a generic twisted target, that all such vertices have no extra pole along the polar target boundary. Their finite alternating sums inherit that regularity. This observation removes a false apparent pole introduced by inspecting only one quotient in (17). The algebraic identity remains valid for independently perturbed cuts, but the quoted polar-boundary theorem is not asserted for arbitrary such cuts. Equations (7)--(15) require only the finite-target collar and do not use that additional theorem.

It still does not justify an untwisted global extension of (7). On a divisor above a polar target coordinate, another multiplier can remain finite and be identically one. Then the corresponding untwisted Bethe divisor contains that boundary divisor. Generic transversality in the twist parameters does not apply after setting the physical twist to one. These mixed components must remain in a global Čech or Koszul comparison, or be removed by a separate argument.

The [actual rank-three character/cap identity](finite-beta-relative-character-cap.md) already exhibits a nonzero finite correction associated with changing a scalar cut. Its compensation is exact only after the corresponding capture current is retained. The remainder (14) provides a place for such terms without assigning an individual continuous or singular sheet an arbitrary standalone limit.

The established result is therefore the sharp physical seam normalization (7), the canonical compact trace formula (12), and the explicit residual current (14). A global proof that this current cancels, or a bound uniform in rank for its physically assigned grouping, remains open.
