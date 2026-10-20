# The global physical Koszul trace

Date: 2026-10-20. For the actual balanced equal-nome family of the current-closure calculation,

$$
p=q=e^{-\beta-i\pi/5},\qquad
\beta=\frac{\pi}{\sqrt{15}},\qquad
\delta_N=\frac{\beta}{N^2},\qquad
t=e^{2\pi i/5-\delta_N},\qquad
v=pe^{4\pi i/5+\delta_N/2},\qquad tv^2=p^2,
$$

the original compact gauge period equals the canonical special-fiber Koszul trace for every \(N\ge2\), using the source-regularity theorems for this family. The source can be glued globally after clearing the resolved Bethe denominators and keeping the lower-degree seam terms. At a zero or infinite Bethe multiplier, one cleared Koszul entry is invertible; this contracts the entire local complex, including a mixed stratum where another multiplier is identically one. No extension to arbitrary independent flavors or unequal nomes is claimed.

With the normalization of [the seam comparison](finite-beta-koszul-seam-comparison.md), the result is

$$
\boxed{
\mathcal I_N=(-1)^{N-1}\frac{\mathcal I_1^{N-1}}{N!}\,
\mathfrak T_N,
\qquad
\mathcal E_N=0.
}
\tag{1}
$$

Here \(\mathfrak T_N\) is the proper Dolbeault--Koszul trace defined in [source descent](finite-beta-koszul-source-descent.md). A continuous fiber is included through that definition; (1) is not a sum over only its ordinary isolated points. This is a new deduction from the source-regularity theorems and the explicit construction below, and awaits independent review. It establishes a finite-rank physical localization identity. It does not give a large-rank bound on the resulting signed trace or settle the entropy question.

## Cleared complex

Put \(d=N-1\), and keep the full physical elliptic-gamma source

$$
\Omega=\prod_{i<j}W(z_i/z_j)
\bigwedge_{i=1}^d d\log z_i,\qquad z_N=1.
\tag{2}
$$

Its exact period identity is

$$
T_i^*\Omega=A_i\Omega,\qquad T_i^*A_j=A_j.
\tag{3}
$$

Resolve the meromorphic map \(A:E^d\dashrightarrow(\mathbb P^1)^d\) by a smooth compact \(X\), with quotient map \(\pi:X\to E^d\) and resolved map \(F\). For each target coordinate let

$$
M_i=F_i^*\mathcal O_{\mathbb P^1}(1).
\tag{4}
$$

To avoid using the same symbol for a map and an equation, write the resolved map as \(F\) and its homogeneous coordinate sections as

$$
A_i=\frac{B_i}{C_i},
\qquad
B_i,C_i\in H^0(X,M_i).
\tag{5}
$$

The pair \((B_i,C_i)\) has no common zero. Define the cleared untwisted equation

$$
P_i=C_i-B_i\in H^0(X,M_i).
\tag{6}
$$

The two-term complex

$$
Q_i=\left[\mathcal O_X
\xrightarrow{\ P_i\ }M_i\right]
\tag{7}
$$

has degrees \(-1,0\). Denote its degree-\(-1\) generator by \(\varepsilon_i\); thus \(\delta\varepsilon_i=P_i\). Form

$$
\mathscr C=K_X\otimes\bigotimes_{i=1}^d Q_i.
\tag{8}
$$

Equivalently, this is
\(K_X\otimes(\bigotimes_iM_i)\otimes K(P)\).
Its degree-\(-d\) term is exactly \(K_X\), with no remaining line factor. On its Dolbeault resolution use

$$
D=\bar\partial+(-1)^q\delta
\tag{9}
$$

on Dolbeault degree \(q\).

The simultaneous zero set of all \(P_i\) is

$$
Z=F^{-1}(\mathbf1).
\tag{10}
$$

If \(A_i=0\), then \(P_i=C_i\ne0\). If \(A_i=\infty\), then \(P_i=-B_i\ne0\). Thus \(\mathscr C\) is acyclic outside \(Z\), including every mixed zero/infinity stratum. This is a statement about the full complex; a particular meromorphic quotient \(\Omega/\prod_i(1-A_i)\) may still have a pole there.

## Holomorphic coefficient at every seam

The needed regularity is proved in [homogeneous seam regularity](finite-beta-homogeneous-seam-regularity.md). In a physical representative in the closed common period cell,

$$
H=\Omega\prod_iC_i
\tag{11}
$$

is holomorphic on the resolution. This follows directly from the previous divisorial estimates:

$$
\nu(H)=\nu(\Omega)+\sum_i\nu(A_i)^-\ge0.
\tag{12}
$$

The inequality is independent of the twist. It is obtained from finite-target regularity when every multiplier is a unit, and from the physical-cell valuation argument otherwise. Introducing a generic twist was one way to establish the right side of (12); no generic twist remains in (11).

At a seam indexed by \(S\subseteq[d]\), let \(\Omega_0\) be the lower representative. All the period vertices

$$
H_m=A^m H_0,\qquad m\in\{0,1\}^{S},
\tag{13}
$$

are holomorphic germs. For a divisorial valuation, choose \(m_i=1\) exactly when \(\nu(A_i)<0\). Since the resolved homogeneous pair has no common zero,
\(\nu(C_i)=\nu(A_i)^-\), in a local line frame. It follows that

$$
\boxed{
\Omega_0\prod_{j\notin S}C_j
=\frac{H_0}{\prod_{i\in S}C_i}
\quad\text{is holomorphic at the seam.}
}
\tag{14}
$$

The same conclusion holds with any fixed upper/lower choices in the complementary seam coordinates. Thus every coefficient used below extends holomorphically, including at the special mixed boundary.

These are statements about complex germs, not only about restrictions to a real face. The closed physical cell and its seam strata are compact after pullback to the fixed resolution. A finite collection of the holomorphic germ neighborhoods therefore supplies open neighborhoods in which the required coefficients remain holomorphic.

This last observation permits a harmless technical choice. The cut hypersurfaces may be perturbed by sufficiently small, rank-dependent amounts inside those neighborhoods, so their inverse images and intersections are transverse to the resolution strata. Such a choice is needed only at fixed rank; no uniform lower bound on the permitted perturbation is claimed. The original physical period is unchanged because the cuts can stay in its pole-free inward collar. This does not assert the original valuation theorem for arbitrary independent period cuts.

## Global polynomial descent

Cover each elliptic coordinate by the interior of its period cell and a small tube about its seam. On a seam tube choose a smooth function \(\rho_i\) that equals zero at the end adjoining the upper period representative and one at the end adjoining the lower representative. Its derivative vanishes near both ends.

On a product chart whose seam coordinates are \(S\), choose the lower representative \(\Omega_0\) for those coordinates and the physical interior representative for the others. Put

$$
G_i=B_i+\rho_iP_i
=(1-\rho_i)B_i+\rho_iC_i.
\tag{15}
$$

Define the total-degree-zero cocycle

$$
\boxed{
\mathcal B_S
=\Omega_0
\prod_{j\notin S}C_j
\prod_{i\in S}
\left[G_i+(\bar\partial\rho_i)\varepsilon_i\right].
}
\tag{16}
$$

The notation is a tensor product in (8). In one factor, \(G_i\) is in the degree-zero line \(M_i\), whereas \((\bar\partial\rho_i)\varepsilon_i\) is in the degree-\(-1\) copy of \(\mathcal O_X\) with Dolbeault degree one. Thus the two summands have the same total degree and the correct bundle type.

Every coefficient of (16) is smooth. Indeed, expanding the \(G_i\)'s expresses it as a smooth combination of the holomorphic coefficients in (14), with appropriate fixed vertex choices. Algebraically,

$$
\bar\partial G_i=P_i\bar\partial\rho_i,\qquad
D\!\left[(\bar\partial\rho_i)\varepsilon_i\right]
=-P_i\bar\partial\rho_i.
\tag{17}
$$

Consequently \(D\mathcal B_S=0\). This calculation can first be made away from the meromorphic source divisor; smooth extension of all the coefficients then proves the identity everywhere.

The formulas glue. At the lower end of a seam, \(\rho_i=1\), the factor in (16) is \(C_i\). At the upper end, \(\rho_i=0\), it is \(B_i\), and

$$
\Omega_0 B_i
=\Omega_{\mathrm{upper}}C_i
\tag{18}
$$

by (3). The derivative term vanishes at both ends. These identities apply independently in each coordinate; the period multipliers commute and are period invariant. They verify gluing on every overlap, including multiple seam intersections.

Hence (16) defines a global smooth \(D\)-closed cocycle

$$
\boxed{
[\mathcal B]\in\mathbb H^0(X,\mathscr C).
}
\tag{19}
$$

No scalar holomorphic trivialization of the original source line has been used. The lower Koszul terms are part of the global gluing.

## Agreement with the canonical special-fiber class

Choose a small finite-target polydisk \(U\) about \(\mathbf1\). Each \(C_i\) is nonzero on \(X_U\), so it provides a frame identifying \(Q_i|_{X_U}\) with

$$
\left[\mathcal O_{X_U}e_i
\xrightarrow{\ f_i=1-A_i\ }\mathcal O_{X_U}\right].
\tag{20}
$$

This identification preserves the highest term \(K_X\). The seam factor in (16) becomes

$$
h_{\mathrm{pol}}+(\bar\partial\rho_i)e_i,
\qquad
h_{\mathrm{pol}}=A_i+\rho_i(1-A_i).
\tag{21}
$$

The earlier logarithmic source descent, written with the same lower source representative, has factor

$$
h_{\log}-g_i h_{\log}(\bar\partial\rho_i)e_i,
\qquad
h_{\log}=A_i e^{-\rho_i\ell_i},
\quad
\ell_i=\log A_i,\quad g_i=\frac{\ell_i}{f_i}.
\tag{22}
$$

Both scalar functions equal \(A_i\) at \(\rho_i=0\) and one at \(\rho_i=1\). Their difference vanishes at \(A_i=1\), so

$$
u_i=\frac{h_{\mathrm{pol}}-h_{\log}}{f_i}
\tag{23}
$$

is smooth in \(\rho_i\), holomorphic in \(A_i\), and zero at both ends of the tube. Direct calculation gives

$$
\boxed{
D(u_i e_i)
=
\left[h_{\mathrm{pol}}+(\bar\partial\rho_i)e_i\right]
-
\left[h_{\log}-g_i h_{\log}(\bar\partial\rho_i)e_i\right].
}
\tag{24}
$$

All other factors are \(D\)-closed. The telescoping product identity therefore gives a homotopy between the products in (21) and (22). Because \(u_i\) vanishes at the tube ends, this homotopy glues to zero off the corresponding seam charts.

Thus the restriction of (19) to the finite-target neighborhood is exactly the canonical class \([\alpha]\) of source descent:

$$
\boxed{[\mathcal B]|_{X_U}=[\alpha].}
\tag{25}
$$

The explicit homotopy matters when \(Z\) has positive dimension. Agreement of only the degree-zero source on the reduced fiber would not establish (25).

## Localization and trace

The complex is contractible off \(Z\). To make this explicit, choose Hermitian metrics on the line factors. The metric dual of the tuple \(P=(P_i)\), divided by its squared norm, gives a smooth Koszul contraction \(s\) with \(\delta s=1\) on \(X\setminus Z\). Set

$$
\mathcal H=s(1+\bar\partial s)^{-1}.
\tag{26}
$$

The finite exterior-algebra series satisfies
\(D\mathcal H+\mathcal H D=1\).
Take \(\chi\) supported in \(X_U\) and equal to one near \(Z\). Then

$$
\widehat{\mathcal B}
=\chi\mathcal B+(\bar\partial\chi)\mathcal H\mathcal B
\tag{27}
$$

is \(D\)-closed, supported in \(X_U\), and cohomologous to \(\mathcal B\). In fact,

$$
\mathcal B-\widehat{\mathcal B}
=D\!\left[(1-\chi)\mathcal H\mathcal B\right].
\tag{28}
$$

Projection to the degree-\(-d\) Koszul term sends a \(D\)-exact total-degree-zero cocycle to a \(\bar\partial\)-exact \((d,d)\)-form. Compactness of \(X\), (25), and the normalized local trace calculation in the seam-comparison note therefore give

$$
\boxed{
\frac1{(2\pi i)^d}
\int_X\mathcal B_{\mathrm{top}}
=
\frac1{(2\pi i)^d}
\int_{X_U}\widehat{\mathcal B}_{\mathrm{top}}
=(-1)^d\mathfrak T_N.
}
\tag{29}
$$

This argument includes the mixed infinity strata through the explicit contraction (26). It does not specialize a generic meromorphic-form regularity assertion at a singular target.

## Physical period and normalization

The highest component of (16) is supported where every coordinate belongs to a seam tube. Its coefficient is

$$
\mathcal B_{\mathrm{top}}
=(-1)^{d(d-1)/2}
\Omega_0\wedge
\bar\partial\rho_1\wedge\cdots\wedge\bar\partial\rho_d,
\tag{30}
$$

with the same Koszul and complex orientations as the seam-comparison note. Concentrate each transition in a tube of width tending to zero. The sign in (30) cancels the reordering sign for the product complex orientation, and each transverse transition has integral one. Hence

$$
\lim\int_X\mathcal B_{\mathrm{top}}
=\int_{\mathcal A}\Omega.
\tag{31}
$$

Each member of this smooth family has the same trace in (29), because its restriction is the canonical class (25). Therefore the limit gives the exact identity

$$
\frac1{(2\pi i)^d}\int_{\mathcal A}\Omega
=(-1)^d\mathfrak T_N.
\tag{32}
$$

Multiplying by \(c_N=\mathcal I_1^d/N!\) proves (1). At rank two, \(d=1\), this is the sign and normalization of the independently derived three-sheet physical trace.

Comparison with the explicit collar remainder in the earlier seam note now proves \(\mathcal E_N=0\). Its two displayed integrals cancel as a whole. Neither of them has been shown small separately.

## Interpretation

When the special fiber is finite, the canonical trace reduces to the complete sum of local Grothendieck residues, with the common sign and physical prefactor in (1). When a connected fiber group contains a continuous component, its higher Koszul cohomology remains part of the trace. The global identity does not authorize assigning separate ordinary inverse-Jacobian weights to singular points on that component.

The unweighted corner-homology obstruction remains valid: a product period corner is not proved homologous to a positive complete fiber in the finite-target complement. Instead, the physical source defines the global cocycle (16), and the full complex carries the boundary homotopies. The known rank-three scalar capture is compatible with this construction: it may be nonzero as an assigned partial term while belonging to the compensation required by the complete cocycle.

The remaining large-rank problem is a signed estimate of \(\mathfrak T_N\), including its proper continuous-fiber groups. The established generic degree bound already makes the number of ordinary inverse branches subexponential on the \(N^2\) scale. It does not bound their source norms or the higher trace terms. No such estimate is supplied by the localization identity alone.
