# Rank dependence of the completed nome tail

Date: 2026-10-22. The equal-nome completion in [the mixed chamber](double-scalar-nome-summed-mixed-chamber.md) has an explicit rank-dependent transport bound. It gives a uniform Gaussian tail after a computable depth. For an explicit class of fixed interior scalars, a sufficient depth is \(C N^8\).

This controls the distant tail of the complete physical current. It does not estimate the first \(O(N^8)\) layers or supply the missing two-exterior-scalar bound. Nomes and the interior scalar are fixed throughout; no uniform Cardy limit is asserted.

## Parameter and result

Fix \(p=q=s\), \(0<|s|<1\), and generic \(u\) with
\[
|s|^2<|u|<1,\qquad \gamma=-\log|u|>0.
\]
Use a fixed flat metric on \(\mathbb E_s=\mathbb C^*/s^{\mathbb Z}\). Let

$$
\Delta_N=\min_{1\le b\le 2N^2}
\operatorname{dist}_{\mathbb E_s}(u^b,1),
\qquad
\eta_N=c_s\min\{N^{-4},\,N^{-2}\Delta_N\}.
\tag{1}
$$

Assume \(\Delta_N>0\); a non-torsion class of \(u\) satisfies this at every finite rank. Reduce the fixed constant \(c_s>0\) when necessary below.

There are physical scalar circles \(|\tau|=R_N\), in one fixed compact subannulus of \(|s|^2/|u|<|\tau|<1\), and compatible scalar contours enclosing every pole class, such that

$$
\boxed{
\log\left|I_N(s^{-a}\tau,u;s,s)\right|
\le
-\frac{\gamma(N^2-1)}2 a(a+1)
+B_N(a+1),
\qquad
B_N=C_{s,u}\frac{N^6}{\eta_N}.
}
\tag{2}
$$

The same bound, with a changed \(C_{s,u}\), includes scalar weights \(t^{-Q_N}\) whenever \(|Q_N|\le C_QN^2\). All root-pole crossings, coalesced nome multiplicities, normal jets, and original trace data remain in the continued physical current.

If \(\mathcal R_{N,a}\) denotes the sum of the absolute values of all scalar residues in the \(a\)-th shell, then, for

$$
A\ge A_N:=C_{s,u,C_Q}\frac{N^4}{\gamma\eta_N},
$$

$$
\boxed{
\sum_{a\ge A}\mathcal R_{N,a}
\le C_{s,u,C_Q}
\exp\!\left[-\frac{\gamma(N^2-1)}8A^2\right].
}
\tag{3}
$$

The threshold is deliberately generous. The finite-radius scalar residue theorem and the exact outward sum are those of the preceding note; (3) now makes their distant tail uniform in rank.

## Scalar separation

In additive notation write the classes of \(t,u\) as \(T,U\in\mathbb E_s\). The enlarged root arrangement has equations

$$
x_i-x_j\in\{0,\ \pm T,\ \pm U,\ \pm(T+U)\}.
\tag{4}
$$

Its scalar discriminant is contained in

$$
AT+BU=0,\qquad |A|,|B|\le N,\quad (A,B)\ne(0,0).
\tag{5}
$$

For \(A\ne0\), each equation has \(A^2\) solutions. Thus the number \(m_N\) of distinct scalar discriminant points is at most \(C N^4\).

Two distinct points \(T,T'\) satisfying equations with coefficients \((A,B)\) and \((A',B')\) obey

$$
AA'(T-T')=(A B'-A'B)U.
\tag{6}
$$

If the coefficient on the right is nonzero, its magnitude is at most \(2N^2\), and multiplication on the torus gives

$$
\operatorname{dist}(T,T')
\ge \frac{\Delta_N}{N^2}.
\tag{7}
$$

If that coefficient is zero, a nonzero \(T-T'\) is a torsion point of order at most \(N^2\), so its distance is at least \(c_sN^{-2}\). Identical points are grouped. Consequently disjoint pole circles of radius \(c_s\min\{N^{-2},\Delta_N/N^2\}\) exist, and their boundaries stay at least \(c_s\eta_N\) from the discriminant.

One can also choose \(R_N\) in a fixed physical radial interval so that its entire image circle is at distance at least \(c_sN^{-4}\) from (5): remove the finitely many projected radial values and choose the midpoint of a largest remaining interval.

A scalar step from \(\tau\) to \(s^{-1}\tau\) can be chosen with length bounded independently of \(N\) and clearance \(c_s\eta_N\). Start with a fixed torus generator and detour around the union of radius-\(c_s\eta_N\) disks about the discriminant. Their total radii are \(O(m_N\eta_N)=O(1)\), with a sufficiently small constant. The detours have bounded total length and preserve the desired lift. The same construction joins a fixed physical base point to any of the selected scalar contour points.

Along these paths, every nonzero circuit value \(AT+BU\) with \(|A|,|B|\le N\) has distance at least \(c_s\eta_N\) from zero. For \(A\ne0\), this follows from clearance from its finite preimage under multiplication by \(A\). For \(A=0\), it follows from (1).

## Explicit ambient transport

Set

$$
\delta_N=\frac{c_s\eta_N}{N}.
\tag{8}
$$

At a root configuration \(x\), draw an edge for every labeled equation in (4) whose distance is less than \(2\delta_N\). A simple graph cycle has at most \(N\) edges. Its summed displacement is within \(2N\delta_N\) of zero, so the preceding separation implies that its scalar coefficients sum identically to zero. In particular, its velocity labels are consistent.

For any subgraph \(G\) of this nearby graph, choose component velocities satisfying

$$
V_i^G-V_j^G=a_e\dot T,
\qquad a_e\in\{-1,0,1\},
\qquad
\max_i|V_i^G|\le C N|\dot T|.
\tag{9}
$$

Choose zero component mean, or set the velocity of the distinguished ratio anchor to zero. Consistency of every circuit proves existence. A spanning tree gives the stated bound.

Let \(\chi_e\) be a smooth edge cutoff, equal to one at distances at most \(\delta_N\), zero at distances at least \(2\delta_N\), and with derivative bounded by \(C/\delta_N\). Average (9) with the product Bernoulli weights

$$
w_G(x)=\prod_{e\in G}\chi_e(x)
\prod_{e\notin G}(1-\chi_e(x)),
\qquad
V(x)=\sum_G w_G(x)V^G.
\tag{10}
$$

Graphs with nonzero weight have only nearby edges, so their assigned velocities are consistent. On an actual divisor \(e\), \(\chi_e=1\), hence every contributing graph contains \(e\). Therefore \(V_i-V_j=a_e\dot T\) there, exactly as required to transport that moving divisor.

The exponentially many graph weights do not cause an exponential derivative loss. The total variation of the derivative of a product Bernoulli distribution satisfies

$$
\sum_G|d w_G|\le2\sum_e|d\chi_e|.
\tag{11}
$$

There are \(O(N^2)\) labeled edges. In the root sup norm,

$$
\|V\|_\infty\le C N|\dot T|,
\qquad
\operatorname{Lip}_x V
\le C\frac{N^3|\dot T|}{\delta_N}
\le C\frac{N^4|\dot T|}{\eta_N}.
\tag{12}
$$

For the bounded-length scalar step, its ambient flow \(H_N\) consequently obeys

$$
\boxed{
\log\operatorname{Lip}(H_N^{\pm1})
\le L_N:=C\frac{N^4}{\eta_N},
\qquad
\text{root deck displacement}\le C N.
}
\tag{13}
$$

The flow is periodic in the root torus coordinates and lifts equivariantly to the abelian root cover. It moves every actual pole sheet because it moves the enlarged arrangement. No residue is discarded by choosing this isotopy.

## Quantitative compact replacement

The following graph-arrangement construction makes the compact cellular step quantitative. It is useful to state the geometric bounds before applying them.

For the arrangement (4) with nonzero circuit gap at least \(c_s\eta_N\), one can choose a compact deformation retract \(K_N\) of its complement with

$$
\rho_N:=\eta_N(CN)^{-CN},
\qquad
\operatorname{dist}(K_N,D)\ge\rho_N,
\tag{14}
$$

and a deck-equivariant retraction \(r_N\) for which

$$
\operatorname{Lip}
\left(r_N\big|_{\{\operatorname{dist}(x,D)\ge\varepsilon\}}\right)
\le
\left(\frac{CN}{\rho_N\varepsilon}\right)^{CN},
\qquad 0<\varepsilon\le\rho_N.
\tag{15}
$$

Its homotopy moves each lifted coordinate by at most \(CN\). A compatible finite cellular model can be chosen with at most

$$
\left(\frac{CN}{\rho_N}\right)^{CN}
\tag{16}
$$

cells.

Here is a construction with the stated allowances. An intersection stratum is specified by a labeled forest: root positions in each connected component are determined by one free coordinate and its edge displacements. There are at most \((CN^2)^N\) such descriptions. Solving the forest constraints or correcting their errors costs at most \(CN\), by summing along paths of length at most \(N\). Thus the normal frames and their projections have condition numbers bounded by a polynomial in \(N\).

Two strata either meet or are separated by a nonzero circuit value, hence by at least \(c_s\eta_N/(CN)\). If tubes about two intersecting strata overlap, the forest error estimate puts their overlap within \(CN\) times their radii of their common deeper stratum.

Choose tube radii decreasing by a factor \((CN)^C\) from deeper strata to shallower ones, starting below \(c_s\eta_N/(CN)^C\). Remove the deeper tube interiors first. At each remaining codimension, collars of incomparable strata are then disjoint outside the already treated deeper collars. Radial expansion in the normal coordinates pushes the complement onto the exterior of these tubes. Central sheets through a stratum are preserved by this expansion; the radius hierarchy prevents encounters with other sheets. Collar cutoffs can be chosen to preserve the already treated deeper boundaries.

There are at most \(N-1\) successive depths, and a point meets at most one collar at each depth. Each radial expansion on an \(\varepsilon\)-clear set has a Lipschitz bound polynomial in \(CN\), the inverse collar radius, and \(\varepsilon^{-1}\). Multiplying at most \(N-1\) such bounds gives (14)–(15), after increasing the absolute constant in the exponent. Local normal displacements also give the stated deck bound. A grid triangulation in the forest tangent and normal charts, followed by compatible collar subdivisions, gives (16). Thus none of these estimates multiplies a Lipschitz loss once for every one of the exponentially many strata.

Apply (15) after the flow (13). Since \(H_N\) and its inverse are \(e^{L_N}\)-Lipschitz, the image of \(K_N\) has clearance at least \(\rho_Ne^{-L_N}\). The map

$$
h_N=r_N\circ H_N:K_N\longrightarrow K_N
\tag{17}
$$

represents the original scalar-step transport on homology, and

$$
\log\operatorname{Lip}(h_N)
\le CN\left[L_N+\log\frac{CN}{\rho_N}\right].
\tag{18}
$$

Its iterates stay in the same compact root set. Their \(N-1\)-dimensional chain mass grows by at most the corresponding Lipschitz factor to the power \(N-1\) at each step.

Equivalently, subdivide the finite cellular model finely enough for a cellular approximation to (17), and lift it to the abelian cover. The resulting matrix \(M_N\) has finite Laurent-polynomial entries and satisfies

$$
\boxed{
\log\|M_N\|_{\ell^1}\le C\frac{N^6}{\eta_N},
\qquad
\max|\text{deck exponent in }M_N|\le CN.
}
\tag{19}
$$

To see the coefficient estimate directly, a subdivision scale inversely proportional to \(\operatorname{Lip}(h_N)\) introduces at most \((CN\,\operatorname{Lip}(h_N)/\rho_N)^{CN}\) pieces per input cell. Its logarithm is bounded by (19), using (14) and (18). The approximation changes the deck displacement by at most a fixed amount. This is an upper bound for a concrete chain realization, not an inference from the dimension of homology.

## Full-density cost on that chain

Retain exactly the functions \(F_N,E_N,J\) of the preceding note. Their identities are

$$
F_N(s^{-a}\tau,u;Z)
=u^{(N^2-1)a(a+1)/2}E_N(\tau,u;Z)^aF_N(\tau,u;Z),
$$

$$
K_{\tau,u}(s^kz)=J_{\tau,u}(z)^kK_{\tau,u}(z),
\qquad
E_N(\tau,u;s^{k_i}z_i)=E_N(\tau,u;Z).
\tag{20}
$$

All theta and gamma arguments on a fixed fundamental root cell range in a fixed compact annulus, depending only on \(s,u\). Their relevant pole and zero orders there are bounded independently of \(N\). Clearance \(\rho_N\) therefore gives

$$
\log\sup|F_N|+\log^+\sup|E_N|
\le C N^2\left(1+\log\frac1{\rho_N}\right),
$$

$$
\log\sup\max\{|J|,|J|^{-1}\}
\le C\left(1+\log\frac1{\rho_N}\right).
\tag{21}
$$

After \(a\) steps, (19) gives \(|k_i|\le CN(a+1)\). The multiplier from all root pairs in (20) consequently costs at most

$$
C N^3(a+1)\left(1+\log\frac1{\rho_N}\right)
\tag{22}
$$

in the logarithm. The theta insertion, base density, initial compact replacement, and cell volume fit the same allowance or a smaller one. Since

$$
\log\frac1{\rho_N}\le CN\log(CN)+\log\frac1{\eta_N},
$$

the chain cost (19) dominates these terms. This proves (2). It also explains why controlling only the number of cells would be insufficient: the root multiplier \(J^{k_i-k_j}\) has been included explicitly.

The initial physical torus can be displaced off the added vector sheets with polynomial clearance. Choose its small radial displacements successively, excluding at most \(CN\) forbidden intervals at each choice; width \(cN^{-2}\) suffices in a fixed physical pole-free strip. Applying the same compact replacement costs at most the \(a+1\) allowance in (2). Connecting to another normalized scalar contour uses one more bounded-length path of the type already estimated.

## Uniform tail and an explicit interior scalar

There are at most \(CN^4\) pole classes in a scalar shell. Apply (2) on the separated pole circles supplied by (7). Their contour integrals bound each complete scalar residue, including every normal derivative. For charges \(|Q_N|\le C_QN^2\), the scalar weight adds only \(O_{s,u,C_Q}(N^2(a+1))\), absorbed into \(B_N(a+1)\).

For \(a\ge C B_N/(\gamma N^2)\), the negative quadratic term dominates the entire positive allowance and the polynomial number of poles. Summing the resulting Gaussian proves (3).

For an explicit rank-independent choice, write

$$
s=e^{2\pi i\sigma},\qquad
u=e^{2\pi i(\omega+\rho\sigma)},\qquad 0<\rho<2,
\tag{23}
$$

where \(\omega\) is a badly approximable real number. For example, one may take \(\omega=(\sqrt5-1)/2\) and \(\rho=1/2\). Then \(|u|=|s|^\rho\) is in the required physical interval. In flat torus coordinates,

$$
\operatorname{dist}_{\mathbb E_s}(u^b,1)
\ge c_s\|b\omega\|_{\mathbb R/\mathbb Z}
\ge \frac{c_{s,\omega}}b.
\tag{24}
$$

Consequently

$$
\Delta_N\ge cN^{-2},\qquad
\eta_N\ge cN^{-4},\qquad
B_N\le C N^{10},\qquad
\boxed{A_N\le C N^8}.
\tag{25}
$$

All constants in (25) are fixed once \(s,u\) and the charge bound are fixed. The result concerns the full continued \(SU(N)\) period with its original \(1/N!\), its original \(U(1)\) division, and its original determinant constraint. Pairing the two filters before transport leaves the literal full gamma density; no distant attached source is replaced by a new local source.

This establishes a quantitative uniform tail in the equal-nome mixed chamber. Improving the \(N^8\) threshold, controlling the layers below it, and allowing both scalar radii to be exterior remain separate tasks.
