# A coupled determinant family at a common auxiliary crossing

Date: 2026-10-22. Batch 24. Several actual squared-eigenfunction pencils at the same auxiliary flavor admit an exact coupled determinant construction when their nonzero squared spectral energies are distinct. Every regular member solves the full Bethe equation. The determinant has degree at most one in each of its parameters and preserves the original degree-\(N=3k\) theta line. Its mixed terms are essential.

This proves a conditional several-node construction, with a concrete common-flavor condition. It does not assert that the selected soft characters have simultaneous mass zeros. It also does not combine the two directions of one resonant spectral node into an independent pair of parameters. The full theta-divisibility scheme has a proper projective common-flavor model and a finite polynomial presentation, but the construction does not determine the physical nearby-cycle multiplicity or its source pairing. The new deductions await independent review.

## Common input

Work on the original elliptic curve, with original flavor step \(\eta\), and put

$$
f_h(z)=f(z+h\eta).
\tag{1}
$$

Let \(\rho\) be a degree-\(N\) theta root section in the fixed determinant line \(L\). Its zeros are simple, and its divisor is disjoint from its translates by \(\pm\eta,\pm2\eta\). It is an ordinary actual Bethe point:

$$
\rho_2\rho_{-1}^{,2}+\rho_{-2}\rho_1^{,2}
\quad\text{is divisible by }\rho.
\tag{2}
$$

Suppose that, at this same value of the original flavor, there are \(r\) sets of one-pair data \((R_i,E_i,\phi_i)\), satisfying

$$
\rho R_{i,1}+\rho_2R_{i,-1}=E_i\rho_1R_i,
\tag{3}
$$

$$
\phi_i-\phi_{i,1}
=\frac{R_iR_{i,-1}}{\rho\rho_1},
\qquad
\phi_i-\phi_{i,2}
=E_i\frac{R_i^2}{\rho\rho_2}.
\tag{4}
$$

Each \(\phi_i\) is meromorphic on the original curve, with poles only at the zeros of \(\rho\). These are exactly the data supplied, after restoring the full Bloch gauge and pulling back to a common cover, by [the exact theta-pencil theorem](finite-beta-wall-exact-theta-pencil.md) and [its squared-eigenfunction construction](finite-beta-volterra-squared-eigenfunction-pencil-23.md). One must use the original flavor step in (1); separate reduced characters are not assigned separate flavor parameters.

Assume

$$
E_i\ne0,
\qquad E_i^2\ne E_j^2\quad(i\ne j).
\tag{5}
$$

For the direct root argument below, assume also that for every zero of \(\rho\), at least one \(\phi_i\) has nonzero residue there. In particular it is enough that one of the actual constituent pencils is coprime with \(\rho\). The ordinary regions established in the exact theta-pencil theorem supply this condition. A special common-root case requires continuation of the complete identities, as in that theorem.

The full period condition on \(R_i\) is important. In a theta frame write

$$
\rho(z+\omega)=a_\omega(z)\rho(z),
\qquad
a_\omega(z)=e^{\alpha_\omega z+\beta_\omega}.
\tag{6}
$$

The eigen-section has automorphy

$$
R_i(z+\omega)
=a_\omega(z+\eta)\epsilon_i(\omega)R_i(z),
\qquad \epsilon_i(\omega)^2=1.
\tag{7}
$$

Thus \(R_i\) is a section of \(T_\eta^*L\) tensored with a possibly nontrivial two-torsion flat line. Condition (7) is the full-cover form of the square-character condition of the one-pair theorem. Its half-character signs are retained. On a reduced quotient, the corresponding squared flat character is generally nontrivial; on the original curve the actual pencil belongs to \(L\), giving (7).

## Coupled matrix

Define a symmetric matrix \(\Phi\) by

$$
\Phi_{ii}=-\frac{\phi_i}{E_i},
\tag{8}
$$

$$
\boxed{
\Phi_{ij}
=\frac{E_jR_iR_{j,-1}-E_iR_{i,-1}R_j}
{(E_i^2-E_j^2)\rho\rho_1},\qquad i\ne j.
}
\tag{9}
$$

Set \(\mathcal E=\operatorname{diag}(E_i)\) and let \(R\) denote the column with entries \(R_i\). The complete matrix identities are

$$
\boxed{
\Phi_2-\Phi=\frac{RR^{\mathsf T}}{\rho\rho_2},
\qquad
\mathcal E\Phi_1-\Phi\mathcal E
=\frac{R R_{-1}^{\mathsf T}}{\rho\rho_1}.
}
\tag{10}
$$

The diagonal entries follow from (4). For an off-diagonal entry, equation (3) gives

$$
\Phi_{ij,1}
=\frac{E_iR_iR_{j,-1}-E_jR_{i,-1}R_j}
{(E_i^2-E_j^2)\rho\rho_1}.
\tag{11}
$$

Multiplying (11) by \(E_i\), subtracting \(E_j\) times (9), proves the second identity in (10). Shifting (11) once more and substituting (3) proves the first. Symmetry follows immediately on exchanging \(i,j\) in (9). These calculations establish the required determinant identities directly; no completeness theorem for Darboux transformations is used.

## Pole and period preservation

The apparent poles of (9) at zeros of \(\rho_1\) cancel. At such a point, (3) shifted by \(-\eta\) gives

$$
R_{i,-1}=\frac{\rho_{-1}}{E_i\rho}R_i,
\tag{12}
$$

so the numerator in (9) vanishes. All actual poles of \(\Phi\) therefore lie at the simple zeros of \(\rho\).

At a zero \(z_a\) of \(\rho\), equation (3) gives

$$
R_{i,-1}(z_a)
=E_i\frac{\rho_1(z_a)}{\rho_2(z_a)}R_i(z_a).
\tag{13}
$$

Using (4), (8), and (9), every matrix entry has residue

$$
\boxed{
\operatorname{res}_{z_a}\Phi_{ij}
=-\frac{R_i(z_a)R_j(z_a)}{\rho'(z_a)\rho_2(z_a)}.
}
\tag{14}
$$

Thus the residue matrix has rank at most one. Every principal minor \(\det\Phi_I\) has at most a simple pole at \(z_a\): in the determinant expansion of a regular matrix plus a rank-one polar matrix, at most one column can come from the polar part. Consequently

$$
\rho\det\Phi_I
\quad\text{is holomorphic for every subset }I.
\tag{15}
$$

For a period \(\omega\), put \(S_\omega=\operatorname{diag}(\epsilon_i(\omega))\). Equations (6)--(9) give

$$
\Phi(z+\omega)=S_\omega\Phi(z)S_\omega,
\qquad S_\omega^2=I.
\tag{16}
$$

The diagonal entries are elliptic, consistently with (8). Since a diagonal parameter matrix commutes with \(S_\omega\), the determinant below is elliptic even when the off-diagonal entries themselves are sections of nontrivial two-torsion lines. This is the period cancellation needed on the original curve.

## Exact determinant family

For \(T=\operatorname{diag}(t_1,\ldots,t_r)\), set

$$
\boxed{
Q(t;z)=\rho(z)\det(I+T\Phi(z))
=\sum_{I\subset\{1,\ldots,r\}}
\left(\prod_{i\in I}t_i\right)\rho(z)\det\Phi_I(z).
}
\tag{17}
$$

Equations (15)--(16) prove that \(Q(t)\) is a holomorphic section of the original line \(L\), of degree \(N\). It is multiaffine in the parameters and has total parameter degree at most \(r\). On its \(i\)-th parameter axis,

$$
Q(t_i)=\rho-\frac{t_i}{E_i}\rho\phi_i,
\tag{18}
$$

which is the actual one-pair pencil with a nonzero rescaling of its parameter.

Here is a direct proof of the full Bethe equation. First take all \(t_i\ne0\), and put

$$
\Omega=T^{-1}+\Phi,
\qquad \widehat Q=\rho\det\Omega.
\tag{19}
$$

The scalar factor \(\prod_i t_i\) relating \(\widehat Q\) and \(Q\) is irrelevant to divisibility. Since \(T^{-1}\) commutes with \(\mathcal E\), identities (10) also hold for \(\Omega\).

Let \(z\) be a root of \(\widehat Q\) with \(\rho(z)\ne0\). Write

$$
u=R(z),\qquad v=R_{-1}(z),\qquad w=R_{-2}(z),
\qquad A=\operatorname{adj}\Omega(z).
\tag{20}
$$

The rank-one determinant lemma and (10) give

$$
\begin{aligned}
\widehat Q_2&=\frac{u^{\mathsf T}Au}{\rho},&
\widehat Q_{-2}&=-\frac{w^{\mathsf T}Aw}{\rho},\\
\widehat Q_1&=\frac{v^{\mathsf T}\mathcal E^{-1}Au}{\rho},&
\widehat Q_{-1}&=-\frac{w^{\mathsf T}A\mathcal E^{-1}v}{\rho}.
\end{aligned}
\tag{21}
$$

For example,

$$
\mathcal E\Omega_1
=\Omega\mathcal E+\frac{uv^{\mathsf T}}{\rho\rho_1},
\tag{22}
$$

and taking determinants at \(\det\Omega=0\), then using
\(\operatorname{adj}(\Omega\mathcal E)=\det(\mathcal E)\mathcal E^{-1}A\), gives the third equation in (21). Shifting (22) backwards gives the fourth.

If \(\operatorname{rank}\Omega=r-1\), symmetry gives \(A=\kappa qq^{\mathsf T}\). The four expressions in (21) then factor as

$$
\begin{aligned}
\widehat Q_2&=\frac\kappa\rho(q^{\mathsf T}u)^2,&
\widehat Q_{-2}&=-\frac\kappa\rho(q^{\mathsf T}w)^2,\\
\widehat Q_1&=\frac\kappa\rho(q^{\mathsf T}\mathcal E^{-1}v)(q^{\mathsf T}u),&
\widehat Q_{-1}&=-\frac\kappa\rho(q^{\mathsf T}w)(q^{\mathsf T}\mathcal E^{-1}v).
\end{aligned}
\tag{23}
$$

They imply

$$
\widehat Q_2\widehat Q_{-1}^{,2}
+\widehat Q_{-2}\widehat Q_1^{,2}=0.
\tag{24}
$$

If the rank is lower, \(A=0\), and (24) still holds. For sufficiently small generic parameters, the root section stays ordinary and all roots move off the seed divisor by the nonzero-residue hypothesis. Thus (24) applies to every root and proves section divisibility. Holomorphy then extends the complete identity to every parameter for which \(Q(t)\) is nonzero, including the theta-divisibility closure of its degenerate members:

$$
\boxed{
Q_2Q_{-1}^{,2}+Q_{-2}Q_1^{,2}=Q\,\mathcal T_t.
}
\tag{25}
$$

This proves all mixed parameter coefficients at once. In particular the \(t_it_j\) coefficient is

$$
\rho\bigl(\Phi_{ii}\Phi_{jj}-\Phi_{ij}^{,2}\bigr),
\tag{26}
$$

and generally differs from the product of the two diagonal contributions.

## Common character and compactification

Suppose the initial squared-eigenfunction directions have distinct nonzero characters \(n_i\) of the same original cyclic group \(C_k\). Under its generator, choose the half-character multipliers \(\xi_i\) with

$$
\xi_i^2=e^{2\pi i n_i/k}.
\tag{27}
$$

After removing the common theta automorphy, \(\Phi_{ij}\) transforms by \(\xi_i\xi_j\). Consequently the coefficient indexed by \(I\) in (17) has the single common character

$$
\sum_{i\in I}n_i\pmod k.
\tag{28}
$$

The determinant family is equivariant for the one action on its parameters with weights \(n_i\). It is not a product of independent cyclic quotients. Coinciding subset sums in (28) are retained, along with every mixed coefficient.

The tangent sections \(\rho\Phi_{ii}\) have distinct nonzero characters and are therefore linearly independent modulo the seed line. Hence the map (17) has rank \(r\) at the origin and its image has dimension \(r\). In particular these hypotheses imply \(r\le N-1\).

Homogenizing each parameter gives the rational map

$$
\begin{aligned}
(\mathbb P^1)^r&\dashrightarrow\mathbb P H^0(E,L),\\
([s_i:t_i])&\longmapsto
\left[
\sum_I\rho\det\Phi_I
\prod_{i\in I}t_i\prod_{j\notin I}s_j
\right].
\end{aligned}
\tag{29}
$$

It is a linear subsystem of \(\mathcal O(1,\ldots,1)\). The closure of its graph is projective and gives a proper compactification of the actual determinant family. Equivalently, use the blowup of its base ideal and then normalize if needed. The finite theta identities extend to this graph closure.

There can be a base locus where all coefficient sections in the bracket vanish simultaneously. Nothing proved here identifies that base ideal with a monomial ideal. Therefore the compactification is not asserted to be the unmodified product \((\mathbb P^1)^r\), or a toric variety. The existing [common cyclic quotient theorem](finite-beta-wall-common-cyclic-quotient.md) remains the relevant statement for the full retained-coordinate quotient; it is compatible with (28), but does not remove the base ideal in (29).

Since the image has dimension \(r\), its projective degree satisfies

$$
\deg(\text{image})\le r!.
\tag{30}
$$

Indeed the degree of a generically finite map times its image degree is bounded by the top intersection of \(c_1(\mathcal O(1,\ldots,1))\), which is \(r!\); base contributions can only decrease the number of moving intersection points. This bound concerns the geometric image, not its critical-scheme multiplicity.

## Finite common-flavor presentation

There is also a proper projective model of the actual theta-divisibility equation as the original flavor varies. Fix \(L\), its theta frame, and a small original-flavor disk \(\Delta\). Write \(q\in H^0(E,L)\) for an arbitrary nonzero root section and

$$
\mathcal F_\nu(q)=q_{2,\nu}q_{-1,\nu}^{,2}
+q_{-2,\nu}q_{1,\nu}^{,2}\in H^0(E,L^3).
\tag{31}
$$

The shifts in each cubic term sum to zero, so the displayed line is exactly \(L^3\). Its coefficients are homogeneous cubics in the \(N\) theta coefficients of \(q\), and holomorphic in the common original flavor \(\nu\).

Multiplication by \(q\) is an injective map

$$
M(q):H^0(E,L^2)\longrightarrow H^0(E,L^3),
\tag{32}
$$

represented by a \(3N\)-by-\(2N\) matrix linear in the coefficients of \(q\). The condition \(q\mid\mathcal F_\nu(q)\) is exactly

$$
\operatorname{rank}[M(q)\mid\mathcal F_\nu(q)]=2N.
\tag{33}
$$

Because \(M(q)\) has rank \(2N\) everywhere on projective section space, this is equivalent, as a scheme, to the vanishing of all augmented \((2N+1)\)-minors. Each nontrivial minor has degree

$$
d_0=2N+3
\tag{34}
$$

in \(q\): it uses \(2N\) linear multiplication columns and the one cubic column. Locally, an invertible multiplication minor reduces these equations to the ordinary divisibility remainder, so this presentation does not introduce an extra determinantal thickening.

It follows that

$$
\mathfrak X\subset\mathbb P H^0(E,L)\times\Delta
\tag{35}
$$

cut out by these minors is proper over \(\Delta\). On its ordinary locus it is the actual Bethe scheme with the fixed determinant characteristic. Its central fiber contains (29), while its fibers at nearby values use the same original flavor for every character. The construction includes its collision and chiral theta-divisibility boundary; it does not identify their physical source classes.

Substituting the fixed central determinant section (17) into (33) gives equations of multidegree at most \((d_0,\ldots,d_0)\) in its parameters and total degree at most

$$
\boxed{d_0r=(2N+3)r=O(kr).}
\tag{36}
$$

This is a finite polynomial degree bound for the intersection of the central determinant parametrization with the actual nearby-flavor equation. The full proper family (35) is needed if nearby roots leave that central parametrization. In particular, (36) is not a proof that the determinant family itself deforms flatly over \(\Delta\).

A coarse ordinary multiplicity bound is available without mistaking (36) for a source-jet bound. On a \(c\)-dimensional affine linear slice of theta coefficient space where a critical point becomes isolated, generic \(c\) linear combinations of the degree-\(d_0\) minors have an isolated common zero containing the sliced critical scheme. Local Bézout therefore gives

$$
\operatorname{length}(\text{sliced critical scheme})\le d_0^c.
\tag{37}
$$

This applies on an ordinary chart, where theta coefficients and unordered simple roots are analytic coordinates and the divisibility remainder differs from the original Bethe targets by invertible changes. It is far weaker than a linear bound for the required source jet. For a positive-dimensional or nonisolated slice, (37) makes no length assertion.

Properness of (35) also does not show that a chosen central component occurs in the nearby fiber: a component may be vertical, and nearby-cycle multiplicities are additional data. Selecting the complete physical group, resolving its boundary source, and controlling the resulting normal functional remain necessary.

## Simultaneous crossing and resonance

The common-flavor hypothesis is a real restriction. Let \(c_n(\nu)\) be the actual scalar Fourier coefficient in

$$
\det M_n(\lambda,\nu)
=c_n(\nu)\frac{(\lambda+1)^2}{\lambda}.
\tag{38}
$$

At an ordinary fiber, differentiating each actual parameter axis in (17) implies

$$
\boxed{c_{n_1}(\nu_*)=\cdots=c_{n_r}(\nu_*)=0.}
\tag{39}
$$

The factorization in (38) is [the exact packet determinant theorem](finite-beta-packet-determinant-factorization.md). Thus several physical soft coefficients being small does not establish the hypothesis of this note. Separate simple auxiliary roots \(\nu_{*,i}\) cannot be substituted into one determinant.

In the deep simple-root region, the exact theta-pencil theorem gives an explicit test for the spectral data: each selected half-character must satisfy its equation \(\Delta_{D_i}(A(\nu),B_i(\nu);P)=0\), with its actual fixed \(P,Z_i,t_i\) and \(D_i^2=Z_i^{-1}\), at the same \(\nu\). Its root-identification theorem then identifies that zero with the corresponding actual mass root. No simultaneous solution of these different equations is established here. Independently varying their masses or Bloch labels would define a different unfolding from the actual balanced flavor variation.

There is a second restriction at equal squared energies. Symmetry and the second identity in (10) would force, when \(E_j=sE_i\) with \(s=\pm1\),

$$
R_iR_{j,-1}=sR_{i,-1}R_j.
\tag{40}
$$

This follows by comparing the \((i,j)\) and \((j,i)\) equations. The numerator of (9) must vanish identically; dividing by \(E_i^2-E_j^2\) is then unavailable. For two independent resonant solutions, (40) need not hold. A confluent determinant would require new generalized spectral data and a separate period and pole calculation.

In particular, one must not apply (17) automatically to both transpose directions of a single selected pair. The known nonzero radial quartic at a simple isolated pair is consistent with two critical axes meeting at the packet, and does not give a two-dimensional critical surface. The nonresonant several-node construction above leaves that one-pair normal geometry to its actual local analysis.

The new conclusion is therefore precise: whenever actual simultaneous squared-eigenfunction data with distinct squared energies exist, their one-direction pencils compose into an exact degree-preserving, commonly equivariant determinant family. A proper actual common-flavor theta-divisibility model and an \(O(kr)\) polynomial presentation are available. Simultaneous masslessness, resonant composition, flat nearby continuation, and the physical normal source multiplicity are not consequences of that construction.
