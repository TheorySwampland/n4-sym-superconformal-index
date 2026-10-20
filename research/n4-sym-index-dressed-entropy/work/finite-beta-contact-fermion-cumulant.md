# Fermionic cumulant across contact components

Date: 2026-10-20. Geometric contact components of the coupled cycle are not independent components of the scalar determinant. Two nearby bulk eigenvalues can have no contact edge and still have an order-one exchange cancellation. This remains true with the complete physical regular source. An exact cycle-and-bond formula identifies the signed connected quantity that would need estimation.

Two different absolute expansions fail. Summing the absolute value of each connected Mayer graph has zero grand-fugacity radius, even in the scalar model whose Fredholm determinant is entire. On the physical macroscopic source scale, this graph sum incurs a quadratic cost at least $\frac12\log2$. Summing scalar cycles first avoids that graph-counting loss, but an absolute expansion of the resulting cycles still cannot converge at $s=e^{-N\sigma}$ when $\operatorname{Re}\sigma<2\operatorname{Re}c$ by a fixed margin. The latter obstruction also occurs as an undecorated subfamily of the exact full-source expansion.

These statements concern particular absolute expansions. They do not exclude a determinant-resummed expansion of contact corrections or estimate the signed physical pressure. The derivation uses the exact Cauchy form of [scalar-cycle.md](scalar-cycle.md) and the complete regular pair function in [finite-beta-coupled-regular-source.md](finite-beta-coupled-regular-source.md). It has not received an independent review.

## Exact pair normalization

Fix a reference rank $N$ and retain

$$
q=q_N=\zeta e^{-\beta/N^2},
\qquad
\zeta=e^{2\pi i/5},
\qquad
\Phi_N(z)=Nc(z+z^{-1}).
\tag{1}
$$

The reference rank fixes the source and regulator; $n$ below is an independent canonical rank. Let

$$
k_\delta(x)=K_\delta^{>1}(x)
=\exp\left(\sum_{m\ge2}\frac{g_m(\delta)}m x^m\right)
\tag{2}
$$

in its convergence annulus, with the exact meromorphic continuation given by the physical pair product in the source note. Put

$$
d=1-q,\qquad
B_{ij}=\frac{d}{1-qz_i/z_j},
\qquad
R_q(x)=1-\frac{d^2}{(1-qx)(1-q/x)}.
\tag{3}
$$

In particular $B_{ii}=1$. The Cauchy determinant gives

$$
\det B
=\prod_{i<j}R_q(z_i/z_j),
\qquad
R_q(x)
=\frac{q(1-x)(1-x^{-1})}{(1-qx)(1-q/x)}.
\tag{4}
$$

The factor $q$ in (4) is retained. Define

$$
Q_{ij}=k_\delta(z_i/z_j)k_\delta(z_j/z_i),
\qquad
P_{ij}=R_q(z_i/z_j)Q_{ij},
\qquad
f_{ij}=P_{ij}-1,
\tag{5}
$$

and the one-particle measure

$$
d\omega_N(z)
=\frac{k_\delta(1)}{d}e^{\Phi_N(z)}
\frac{dz}{2\pi iz}.
\tag{6}
$$

Then the complete conditional coefficient, including every physical regular mode $m\ge2$, has the exact form

$$
q^{n(n-1)/2}\mathcal H^{\rm full}_{n,N}
=\frac1{n!}\int
\prod_{i=1}^n d\omega_N(z_i)\,
\rho_n(\mathbf z),
\qquad
\rho_n=\det B\prod_{i<j}Q_{ij}
=\prod_{i<j}(1+f_{ij}).
\tag{7}
$$

Equation (7) can be used on the original circle. Pointwise identities below also hold on a deformed cycle wherever the factors are defined. The diagonal regular factors are included in (6). No replacement of the physical coefficients by their moduli occurs in (2) or (7).

The factor $q^{n(n-1)/2}$ distinguishes the fermionic grand coefficient from the unmodified physical canonical integral. At $n=N$, its modulus has logarithm $O(1)$, but its phase is part of every exact signed identity.

## Two and three components

For disjoint sets of labels $A,B$, the density factorization is

$$
\rho_{A\cup B}
=\rho_A\rho_B
\prod_{i\in A,\,j\in B}P_{ij}.
\tag{8}
$$

Thus the connected contribution between these two labeled blocks is

$$
\rho_{A\cup B}-\rho_A\rho_B
=\rho_A\rho_B
\left(\prod_{i\in A,\,j\in B}P_{ij}-1\right).
\tag{9}
$$

A geometric absence of contact edges does not set the last factor to zero.

For two singleton blocks, put

$$
E_{12}=B_{12}B_{21}
=\frac{d^2}{(1-qz_1/z_2)(1-qz_2/z_1)}.
$$

The exact connected factor is

$$
\boxed{
U_2=f_{12}
=-E_{12}+(Q_{12}-1)(1-E_{12}).
}
\tag{10}
$$

The first term is the signed fermion exchange. The regular source multiplies the already canceled two-particle determinant in the second term.

For three singleton blocks,

$$
U_3
=P_{12}P_{13}P_{23}-P_{12}-P_{13}-P_{23}+2.
\tag{11}
$$

In the scalar case $Q_{ij}=1$, the determinant identity reduces this to the two oriented three-cycles:

$$
U_3^{\rm sc}
=B_{12}B_{23}B_{31}
+B_{13}B_{32}B_{21}.
\tag{12}
$$

For the complete source the exact correction is

$$
U_3-U_3^{\rm sc}
=R_{12}R_{13}R_{23}
(Q_{12}Q_{13}Q_{23}-1)
-\sum_{i<j}R_{ij}(Q_{ij}-1),
\tag{13}
$$

where $R_{ij}=R_q(z_i/z_j)$. Equations (10) and (13) retain the cancellations before any absolute value is taken.

## Connected cycle and regular bond

Define the labeled connected function by the finite partition formula

$$
U_n(\mathbf z)
=\sum_{\pi\in\mathcal P([n])}
(-1)^{|\pi|-1}(|\pi|-1)!
\prod_{A\in\pi}\rho_A(\mathbf z_A).
\tag{14}
$$

Equivalently,

$$
U_n=\sum_{\substack{G\text{ connected}\\\text{on }[n]}}
\prod_{\{i,j\}\in E(G)}f_{ij}.
\tag{15}
$$

Both formulas are finite identities at fixed $n$. They do not assume convergence of an infinite grand series.

There is a more useful formula that sums the scalar determinant first. Set $h_{ij}=Q_{ij}-1$. For a permutation $\sigma$, regard its directed cycles as undirected connections when testing connectivity. Expanding the determinant and then the regular pair product gives

$$
\boxed{
U_n
=
\sum_{\sigma\in S_n}
\ \sum_{\substack{G\subseteq\binom{[n]}2\\
(\sigma,G)\text{ connected}}}
(-1)^{n-c(\sigma)}
\prod_{i=1}^nB_{i,\sigma(i)}
\prod_{\{i,j\}\in E(G)}h_{ij}.
}
\tag{16}
$$

Here $c(\sigma)$ is the number of permutation cycles, including fixed points. The union of the permutation edges and the regular bonds must connect all labels. To prove (16), first expand $\rho_n$ without the connectivity restriction. Every resulting term factors over the connected components of that union. Möbius inversion in (14) retains exactly the terms with one component.

In the scalar case, $h=0$, so only one permutation cycle survives:

$$
U_n^{\rm sc}
=(-1)^{n-1}
\sum_{\sigma\text{ an }n\text{-cycle}}
\prod_iB_{i,\sigma(i)}.
\tag{17}
$$

For the complete source, regular bonds can connect different scalar cycles. Replacing the higher-mode factor by a product of independent one-cycle weights would omit those terms. Formula (16) is an exact full-source replacement for such an independence assumption.

## Collision without a contact edge

The complete regular pair function is uniformly analytic and bounded near $x=1$ for sufficiently small nonnegative $\delta$. Also $k_\delta(1)$ is nonzero there: its defining Fourier series is absolutely convergent on the unit circle. Since $\zeta\ne1$, equation (4) implies

$$
P_{ij}=O(|z_i/z_j-1|^2),
\qquad
f_{ij}=-1+O(|z_i/z_j-1|^2),
\tag{18}
$$

with constants uniform along the balanced regulator.

At exact coincidence, every $\rho_A$ with $|A|\ge2$ vanishes. The only surviving partition in (14) is therefore the singleton partition:

$$
\boxed{
U_n(z,\ldots,z)=(-1)^{n-1}(n-1)!.
}
\tag{19}
$$

The complete physical regular source does not change this identity. In (17), it is also the signed count of the $(n-1)!$ oriented fermion cycles.

This collision is unrelated to the scalar and regular contact phases in [finite-beta-contact-local-cycle.md](finite-beta-contact-local-cycle.md), whose smallest nonzero phase is $\pi/5$. If all angles lie in a sufficiently short interval and $S/C_N$ is small, its contact graph is empty. On any fixed Lipschitz product profile, the ratios of eigenvalues in that interval still approach one, so (18) applies. The coupled cycle then leaves each vertex on the product profile, while all pairs retain the exchange interaction in (10).

Even the matrix expansion around its diagonal is unsuitable uniformly on this region. Write $B=I+E$ with $E_{ii}=0$. Near a common point, $|E_{ij}|=1+o(1)$ for $i\ne j$, so the nonnegative matrix $|E|$ has spectral radius at least $(n-1)(1-o(1))$, by its minimum row sum. A loop expansion controlled by this absolute matrix cannot have a uniform smallness constant.

The contact graph localizes where contour heights change. It does not localize all statistical interactions of the density.

## Absolute Mayer graph obstruction

Let

$$
\mathcal G_n(\mathbf z)
=\sum_{G\text{ connected}}
\prod_{\{i,j\}\in E(G)}|f_{ij}|.
\tag{20}
$$

If every pair satisfies $|f_{ij}|\ge r>0$, select one fixed spanning tree and sum only graphs containing it. This gives

$$
\boxed{
\mathcal G_n
\ge r^{n-1}(1+r)^{\binom n2-n+1}.
}
\tag{21}
$$

No tree-counting estimate is used: the tree edges are mandatory, and every other edge is optional.

For any fixed source and regulator, a small interval $J$ around a coincident configuration has $|f_{ij}|\ge r$ for all pairs. If $\nu$ is the normalized positive measure obtained from $|d\omega|$ on the unit circle, then

$$
\int\mathcal G_n\,d\nu^{\otimes n}
\ge
\nu(J)^n r^{n-1}(1+r)^{\binom n2-n+1}.
\tag{22}
$$

Consequently the graph-by-graph absolute grand series

$$
\sum_{n\ge1}\frac{|s|^n}{n!}
\int\mathcal G_n\,d\nu^{\otimes n}
\tag{23}
$$

has zero radius for every such fixed parameter choice. This already occurs with $Q_{ij}=1$, when the scalar Fredholm determinant itself is entire. Thus (23) is an obstruction to taking absolute values before the connected graph cancellations, not an obstruction to the underlying determinant.

There is a uniform quadratic version on the actual macroscopic field scale. Suppose $c=c_N$ remains in a compact subset of $\operatorname{Re}c>0$. On the original circle,

$$
d\nu_N(\theta)
=\frac{e^{2N\operatorname{Re}c_N\cos\theta}}
{I_0(2N\operatorname{Re}c_N)}
\frac{d\theta}{2\pi}.
\tag{24}
$$

The constant diagonal scalar and regular factors cancel in this normalization. Put $J_N=[-N^{-1/4},N^{-1/4}]$. An elementary Gaussian concentration bound gives

$$
\nu_N(J_N)^N=1-o(1).
$$

On $J_N^N$, equation (18) gives $|f_{ij}|\ge1-CN^{-1/2}$. Substituting this in (21) proves

$$
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\int\mathcal G_N\,d\nu_N^{\otimes N}
\ge\frac{\log2}{2}.
}
\tag{25}
$$

For completeness, the concentration estimate follows from
$\cos\theta\le1-\kappa\theta^2$ near zero and
$I_0(2N\operatorname{Re}c_N)\asymp
e^{2N\operatorname{Re}c_N}/\sqrt N$ uniformly. The mass outside $J_N$ is at most a polynomial in $N$ times $e^{-\kappa'\sqrt N}$. In (21), the loss from replacing $r$ by $1-CN^{-1/2}$ is $O(N^{3/2})$, which is subquadratic.

Equation (25) includes every physical regular mode through $f_{ij}$. It applies to the original-circle majorant; it is not a claim about the signed contribution of the deformed contact region. The pointwise obstruction (18) also applies on an unchanged product patch of the contact-local cycle.

## Absolute cycle obstruction

Summing scalar graphs into cycles changes the combinatorics from (21) to the factorial count in (17). It does not make all macroscopic activities small.

Take the terms in (16) with one $m$-cycle and no regular bonds. After absolute values and integration, their contribution to the grand connected majorant is

$$
\frac{|s|^m}{m}\,\mathcal L_{m,N},
$$

$$
\mathcal L_{m,N}
=|k_\delta(1)|^m
\int_{\mathbb T^m}
e^{\sum_i\operatorname{Re}\Phi_N(e^{i\theta_i})}
\prod_{i=1}^m
\frac{d\theta_i/(2\pi)}
{|1-qe^{i(\theta_i-\theta_{i+1})}|},
\qquad \theta_{m+1}=\theta_1.
\tag{26}
$$

The factors $d$ in (6) and the cycle entries cancel exactly. The denominator in (26) has modulus at most $2$. On
$|\theta_i|\le N^{-1/2}$, the source is bounded below by
$e^{2N\operatorname{Re}c_N-C}$ per particle. Since
$|k_\delta(1)|$ is bounded below by a positive constant, there is a uniform $b>0$ such that

$$
\boxed{
\mathcal L_{m,N}
\ge
\left[
b\,N^{-1/2}e^{2N\operatorname{Re}c_N}
\right]^m
\quad\text{for every }m\ge1.
}
\tag{27}
$$

It follows that the sum of the absolute one-cycle terms diverges whenever

$$
|s|\,bN^{-1/2}e^{2N\operatorname{Re}c_N}\ge1.
\tag{28}
$$

In particular, at $s=e^{-N\sigma}$ it diverges for all large $N$ if
$2\operatorname{Re}c_N-\operatorname{Re}\sigma$ has a fixed positive lower bound. The same terms are a subfamily of the full physical expansion (16), so adding regular bonds cannot repair its termwise absolute majorant. They can change the signed sum.

For the scalar determinant, the actual nearest-zero theorem in [finite-beta-grand-zero-scale.md](finite-beta-grand-zero-scale.md) places the signed logarithm's convergence boundary at the same exponential fugacity scale. Equation (27) needs no spectral theorem and makes the failure of the absolute cycle criterion explicit. No nearest-zero statement for the full-source grand function is inferred here.

## Consequence for contact expansion

The local contour construction remains useful: it localizes height corrections to geometric contact components. The integrand still couples these components. Equations (8)--(19) show that an independent-component approximation would remove essential fermionic exchanges even from an empty-contact configuration.

A viable contact expansion would therefore retain the entire bulk determinant, or an equivalent signed connected sum, before expanding its contact corrections. Relative determinant formulas then involve the inverse bulk operator, rather than only the size or volume of a contact component. Controlling that inverse and the regular intercycle bonds is a separate analytic task; neither polynomial pole clearance nor thin contact volume supplies it.

The conclusions above do not say that every cluster method fails. They identify two specific losses to avoid: the quadratic graph count created by taking absolute values before fermionic cancellation, and the exponentially large cycle activity created by the physical linear field.
