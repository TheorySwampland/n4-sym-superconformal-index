# Bethe current closure with the original gauge cycle

Date: 2026-10-20. The full physical index has an exact twisted period-current identity that retains the original gauge \(A\)-cycle in every required complementary term. On a single-period polyannulus, a common-denominator construction absorbs every physical pair pole into the generalized Bethe denominator, including dense and confluent intersections. The basic grid has its original isolated residue weight after an explicit \(N^2\) Jacobian conversion.

These results organize the global signed problem; they do not evaluate the complementary current. In particular, twisting the Bethe equations does not authorize discarding the proper-face terms when the twist is removed. Common zero sets of the cleared equations remain, and generic finiteness away from those sets does not assign their contour coefficients. The deductions below await independent review.

## Full physical quotient

Set

$$
\beta=\frac{\pi}{\sqrt{15}},\qquad
p=e^{-\beta-i\pi/5},\qquad
t=e^{2\pi i/5-\delta},\qquad
v=pe^{4\pi i/5+\delta/2},
\qquad \delta=\frac{\beta}{N^2}.
\tag{1}
$$

Thus \(tv^2=p^2\). Let \(\Gamma(x)=\Gamma_e(x;p,p)\), \(\theta(x)=\theta(x;p)\), and retain the full unordered-pair kernel

$$
W(x)=
\frac{\Gamma(tx)\Gamma(t/x)
      \Gamma(vx)^2\Gamma(v/x)^2}
{\Gamma(x)\Gamma(1/x)}.
\tag{2}
$$

No auxiliary first-mode field or Fourier truncation is introduced. Put \(d=N-1\), fix the quotient coordinate \(z_N=1\), and define

$$
\mathcal W(\mathbf z)=\prod_{1\le i<j\le N}W(z_i/z_j),
\qquad
\mathcal I_1=(p;p)_\infty^2\Gamma(t)\Gamma(v)^2.
$$

With the usual normalized logarithmic differentials, the original index is

$$
\boxed{
\mathcal I_N=
\frac{\mathcal I_1^{\,d}}{N!}
\int_{\mathcal A}\mathcal W(\mathbf z)
\prod_{i=1}^d\frac{dz_i}{2\pi i z_i},
\qquad \mathcal A=\mathbb T^d.
}
\tag{3}
$$

The common \(U(1)\) coordinate factors out. Equivalently, the determinant-one torus maps to these quotient coordinates with covering degree \(N\), which cancels the determinant of its logarithmic coordinate map. This is the same quotient normalization used in [the one-period contour identity](finite-beta-monodromy.md).

The exact elliptic transport is

$$
W(px)=\mathcal R(x)W(x),\qquad
\mathcal R(x)=
-x\frac{\theta(tx)\theta(vx)^2}
{\theta(t/x)\theta(v/x)^2},
$$
$$
\mathcal R(px)=\mathcal R(x),\qquad
\mathcal R(x^{-1})=\mathcal R(x)^{-1}.
\tag{4}
$$

Define \(T_i\) by replacing \(z_i\) with \(pz_i\), and set

$$
A_i(\mathbf z)=\prod_{j\ne i}\mathcal R(z_i/z_j),
\qquad 1\le i\le N.
\tag{5}
$$

Then

$$
T_i\mathcal W=A_i\mathcal W,\qquad
T_jA_i=A_i,\qquad
\prod_{i=1}^N A_i=1.
\tag{6}
$$

The \(d\) shifts commute. In particular, this uses the full balanced physical source, rather than a scalar approximation.

## Exact twist and cap identity

Introduce independent complex parameters \(\boldsymbol\kappa=(\kappa_1,\ldots,\kappa_d)\) and the meromorphic form

$$
\Psi_{\boldsymbol\kappa}(\mathbf z)
=\frac{\mathcal W(\mathbf z)}
{\prod_{i=1}^d(1-\kappa_i A_i(\mathbf z))}
\prod_{i=1}^d\frac{dz_i}{2\pi i z_i}.
\tag{7}
$$

Because of (6),

$$
\boxed{
\prod_{i=1}^d(1-\kappa_iT_i)\Psi_{\boldsymbol\kappa}
=\mathcal W(\mathbf z)
\prod_{i=1}^d\frac{dz_i}{2\pi i z_i}.
}
\tag{8}
$$

For \(S\subseteq\{1,\ldots,d\}\), define the signed current

$$
\mathcal C_S
=\sum_{T\subseteq S}(-1)^{|T|}(T_T)_*\mathcal A,
\qquad T_T=\prod_{i\in T}T_i,
\tag{9}
$$

and let

$$
J_S(\boldsymbol\kappa)=
\int_{\mathcal C_S}\Psi_{\boldsymbol\kappa}.
\tag{10}
$$

Thus \(\mathcal C_\varnothing=\mathcal A\). For \(S\ne\varnothing\), each coordinate in \(S\) carries the positively oriented annular boundary \(\mathbb T-p\mathbb T\), while every coordinate outside \(S\) still carries its original \(A\)-circle. In particular, \(\mathcal C_{[d]}\) is the full product of annular boundaries.

For sufficiently small \(\boldsymbol\kappa\), every integral in (10) is an ordinary nonsingular contour integral. Indeed, \(\mathcal W\) and \(A_i\) are finite on all \(2^d\) translated corner tori, and the \(A_i\) have the same values after pullback to \(\mathcal A\). The original positive regulator separates the scalar and doubled-flavor poles from these corner tori.

Using

$$
1-\kappa_iT_i=\kappa_i(1-T_i)+(1-\kappa_i)
$$

in (8) gives the exact completion

$$
\boxed{
\mathcal I_N=
\frac{\mathcal I_1^{\,d}}{N!}
\sum_{S\subseteq[d]}
\left(\prod_{i\in S}\kappa_i\right)
\left(\prod_{j\notin S}(1-\kappa_j)\right)
J_S(\boldsymbol\kappa).
}
\tag{11}
$$

One can check the identity before any contour transport. Pulling each term in (9) back to the original torus gives

$$
J_S(\boldsymbol\kappa)
=
\int_{\mathcal A}
\mathcal W
\frac{\prod_{i\in S}(1-A_i)}
{\prod_{i=1}^d(1-\kappa_iA_i)}
\prod_{i=1}^d\frac{dz_i}{2\pi i z_i}.
\tag{12}
$$

The finite sum in (11) cancels the denominator pointwise. Thus no independent choice of a period segment, lift sign, or cap has replaced the original cycle.

Equation (11) is initially an identity of analytic germs at \(\boldsymbol\kappa=0\). It also holds after a common continuation of its currents, with every crossed auxiliary divisor included by residue transport. If a chosen continuation meets a nonisolated set, the combined current is retained; the formula does not define separate singular terms by an unproved limiting prescription.

In particular, the substitution \(\boldsymbol\kappa=\mathbf1\) cannot be justified by coefficients alone. Along \(\kappa_i=1-s\eta_i\), a proper-\(S\) coefficient vanishes like \(s^{d-|S|}\), but \(J_S\) can be singular in the same limit. Discarding these terms requires bounds on the actual transported currents. Even when a fixed-rank prescription makes the cap limit vanish, a balanced large-\(N\) estimate still requires uniform control.

This is the precise correction to a proposed argument that first twists the Bethe equations, replaces the torus by only the full annular current, and then removes the twist. The exact finite identity contains all the terms in (11).

## Absorption of every physical pole

Consider the open one-period polyannulus

$$
\mathfrak P=
\{\,|p|<|z_i|<1,\quad 1\le i\le d\,\},
\qquad z_N=1.
\tag{13}
$$

All pair ratios satisfy \(|p|<|z_i/z_j|<|p|^{-1}\). At the regulator (1), the only physical poles of (2) in this ratio band are

$$
x=t^{\pm1}\quad\text{of order one},\qquad
x=v^{\pm1}\quad\text{of order two}.
\tag{14}
$$

The next inward descendants \(tp,vp\) lie below the band, and the next reciprocal descendants lie above it. The equal angular nomes create higher orders in those excluded descendant towers, but no additional pole in (14). The vector factors contribute zeros.

Use the following unreduced theta numerator and denominator:

$$
\begin{aligned}
B_i(\mathbf z)
&=(-1)^{N-1}
\prod_{j\ne i}\frac{z_i}{z_j}\,
\theta(tz_i/z_j)\theta(vz_i/z_j)^2,\\
C_i(\mathbf z)
&=\prod_{j\ne i}
\theta(tz_j/z_i)\theta(vz_j/z_i)^2.
\end{aligned}
\tag{15}
$$

Then \(A_i=B_i/C_i\). Define

$$
\mathcal P(\mathbf z)=\mathcal W(\mathbf z)\prod_{i=1}^dC_i(\mathbf z),
\qquad
F_i(\mathbf z;\boldsymbol\kappa)=C_i-\kappa_iB_i.
\tag{16}
$$

The key global statement is

$$
\boxed{
\mathcal P\ \text{is holomorphic on }\mathfrak P,\qquad
\Psi_{\boldsymbol\kappa}
=\frac{\mathcal P}{F_1\cdots F_d}
\prod_{i=1}^d\frac{dz_i}{2\pi i z_i}.
}
\tag{17}
$$

To prove it, orient a physical pole as \(z_i=a z_j\), with \(a=t\) or \(v\). Its inner-radius vertex \(i\) cannot be the fixed vertex \(N\). The factor \(C_i\) contains \(\theta(az_j/z_i)\), with multiplicity one for \(a=t\) and two for \(a=v\), exactly cancelling the gamma pole of \(\mathcal W\). This works simultaneously for every physical divisor. Locally, factor their defining equations from the normally convergent gamma products; the product \(\prod_iC_i\) contains the entire resulting pole product. Thus the cancellation holds at their intersections as well.

The proof neither assumes that the \(A_i\) have finite limits at an intersection nor divides out their common zero factors prematurely. It covers repeated-flavor confluence and any number of simultaneous physical edges at fixed \(N\). Ordinary physical capture residues are therefore absorbed into the single cleared expression (17), before any separate absolute bound or enumeration of capture histories.

The remaining singular set is contained in the union of the cleared Bethe divisors \(F_i=0\). Their common zero set includes points where \(B_i=C_i=0\). Such a point is not an ordinary solution of \(A_i=\kappa_i^{-1}\); it belongs to the generalized current and cannot be assigned a simple-root Jacobian by taking an arbitrary ratio limit. Equation (17) removes separate physical denominators, not this common-zero problem.

## A physical common zero set

The distinction already appears in the actual rank-three kernel. Put

$$
a=\frac pv,\qquad t=a^2,
\qquad z_0=1,\quad z_1=t,\quad z_2=a.
\tag{18}
$$

Both moving points lie strictly inside the annulus (13), at logarithmic distances \(\delta\) and \(\delta/2\) from its outer boundary. Use local coordinates

$$
z_1=t e^u,\qquad z_2=a e^w.
$$

The elliptic multiplier has a simple pole at \(t\) and a double zero at \(a\). For nonzero constants \(c_t,c_a\),

$$
\mathcal R(t e^u)=\frac{c_t}{u}[1+O(u)],
\qquad
\mathcal R(a e^w)=c_aw^2[1+O(w)].
\tag{19}
$$

Since \(t/a=a\), the two quotient Bethe multipliers have leading forms

$$
A_1=c_tc_a\,\frac{(u-w)^2}{u}[1+O(u,w)],
\qquad
A_2=\frac{w^2}{(u-w)^2}[1+O(u,w)].
\tag{20}
$$

At the same point \(\mathcal W\) has the actual simple scalar pole from \(z_1/z_0=t\), while its other two pair factors are finite and nonzero. After multiplication by the \(C_i\), the numerator in (17) is a nonzero analytic unit times \((u-w)^2\). The leading cleared equations, up to analytic units, are

$$
F_1=u-\kappa_1c_tc_a(u-w)^2+\text{higher terms},
$$
$$
F_2=(u-w)^2-\kappa_2w^2+\text{higher terms}.
\tag{21}
$$

For generic \(\kappa_2\ne1\), the common root at the origin has zero local Grothendieck residue: solving \(F_1=0\) gives \(u=O(w^2)\), and the remaining numerator and denominator both vanish to order two, leaving no one-variable residue. At \(\kappa_2=1\), that leading denominator order changes. The generic vanishing of this one base residue does not determine the limit of all neighboring twisted residues.

There is an exact reason for the degeneracy at \(\boldsymbol\kappa=\mathbf1\). On \(E=\mathbb C^*/p^{\mathbb Z}\), the divisor of \(\mathcal R\) is

$$
2[a]+[a^{-2}]-2[a^{-1}]-[a^2].
\tag{22}
$$

Consequently every generic fiber of this degree-three elliptic map has three preimages whose elliptic-group sum is zero. In additive group notation, if \(Q\ne P-Q\) and

$$
\mathcal R(Q)=\mathcal R(P-Q),
$$

the third preimage is \(-P\). Inversion in (4) then gives

$$
\mathcal R(P)\mathcal R(P-Q)=1.
\tag{23}
$$

Thus the off-diagonal coincidence relation produces an actual continuous rank-three Bethe branch. Configuration (18) is its limiting double-zero fiber. This is a physical common-zero mechanism at every positive balanced regulator; it does not arise from an arbitrary rational example.

There is a concrete singular twist limit at this same physical point. Divide out analytic units so that the local form in (17) is

$$
\frac{p_0(u,w)(u-w)^2}
{f_1(u,w;\kappa_1)f_2(u,w;\kappa_2)}
\frac{du\,dw}{(2\pi i)^2},
$$
$$
f_1=u-\kappa_1a_0(u,w)(u-w)^2,\qquad
f_2=(u-w)^2-\kappa_2b_0(u,w)w^2,
\tag{23a}
$$

where \(p_0(0,0)\ne0\), \(a_0(0,0)=c_tc_a=:c\ne0\), and \(b_0(0,0)=1\). The continuous branch at \(\kappa_1=\kappa_2=1\) forces

$$
\partial_w b_0(0,0)=-2c.
\tag{23b}
$$

Indeed, the root of \(f_1=0\) has \(u=cw^2+O(w^3)\), and \(f_2\) vanishes identically on that branch. Comparing its cubic coefficient proves (23b).

Now keep \(\kappa_2=1\) and take \(\kappa_1\ne1\), close to one. Solving the first equation gives

$$
u=\kappa_1cw^2+O(w^3),\qquad
f_2=2c(1-\kappa_1)w^3+O(w^4).
$$

The origin is an isolated common zero. Its normalized local residue is exactly

$$
\boxed{
\operatorname{Res}_{(0,0)}\Psi_{(\kappa_1,1)}
=\frac{p_0(0,0)}{2c(1-\kappa_1)}.
}
\tag{23c}
$$

Only the displayed leading coefficients enter the one-variable residue after eliminating \(u\). For \(\kappa_2\ne1\), the corresponding isolated base residue was zero. Thus a vanishing generic base-point residue cannot be assigned a separate continuous limit at the physical twist. Neighboring roots and the assigned current must be grouped. The coefficient in (23c) is nonzero for the actual physical kernel.

This also shows why (17) should be used as a grouped meromorphic current. The theta denominator product cancels the scalar pole exactly, but the resulting Bethe divisors still coalesce. The example proves a singularity of one local twisted residue; it does not identify which particular cap or neighboring residue cancels it in the global current.

## Basic residue and its normalization

At a regular common root \(A_i=\kappa_i^{-1}\), set

$$
D_{ij}=\frac{\partial\log A_i}{\partial\log z_j},
\qquad 1\le i,j\le d.
\tag{24}
$$

The local residue of (7), with the positive Grothendieck orientation, is

$$
\boxed{
\operatorname{Res}\Psi_{\boldsymbol\kappa}
=\frac{\mathcal W(\mathbf z_*)}{\det(-D(\mathbf z_*))}.
}
\tag{25}
$$

The factors \(C_i\) cancel from the numerator and Jacobian in (17), and \(\kappa_iA_i=1\) removes the explicit twist from that Jacobian.

For the basic folded grid \(z_i=p^{i/N}\), with the fixed vertex and labels chosen consistently, every \(A_i=1\). The nonzero basic Jacobian already established in [the basic-sector note](finite-beta-basic-bethe-sector.md) implies that this root has an analytic continuation for small \(\boldsymbol\kappa-\mathbf1\). Its local residue has a finite nonzero limit; the twist does not annihilate the basic grid.

The quotient Jacobian in (25) differs from the determinant-one convention by a definite factor. Let

$$
M=I+\mathbf1\mathbf1^{\mathsf T},\qquad \det M=N.
$$

If \(u_1,\ldots,u_d\) are determinant-one additive coordinates, the quotient logarithms have derivative matrix \(M\). The standard determinant-one BA operators satisfy

$$
\frac{Q_i}{Q_N}=\left(\frac{A_i}{A_N}\right)^{-1}.
$$

At the basic root, their logarithmic Jacobian is therefore

$$
\boxed{
H_{\mathrm{SU}}=\det(-MDM)
=(-1)^dN^2\det D.
}
\tag{26}
$$

Hence (25) equals \(N^2\mathcal W/H_{\mathrm{SU}}\). In the quotient fundamental cell the basic grid has \((N-1)!\) distinct labelings. Multiplying their local weight by the exact prefactor in (3) gives

$$
\boxed{
\frac{\mathcal I_1^{\,d}}{N!}(N-1)!
\frac{N^2\mathcal W}{H_{\mathrm{SU}}}
=
N\mathcal I_1^{\,d}\frac{\mathcal W}{H_{\mathrm{SU}}}
=\mathcal B_N.
}
\tag{27}
$$

This is precisely the existing isolated basic-sector weight, with its phase and multiplicity unchanged. The calculation fixes the local normalization, not the entire global current decomposition. Local components must keep the incidence induced by contour transport; (27) is not a proof that the complementary signed current cannot cancel this contribution.

## Size of a generic twisted fiber

There is a finite complexity bound for ordinary twisted roots, separate from any cancellation estimate. The map

$$
\mathbf z\longmapsto(A_1,\ldots,A_d)
$$

is dominant because its Jacobian is nonzero at the basic grid. After resolving its meromorphic indeterminacy on \(E^d\), a generic target therefore has a finite fiber. The ordinary roots, counted with multiplicity, satisfy

$$
\boxed{
\#\{\text{generic ordinary twisted roots}\}
\le 3^{N-1}N^{N-2}.
}
\tag{28}
$$

Here is the intersection calculation. The polar class of \(A_i\) is

$$
D_i^{\mathrm{pol}}
=3\sum_{j\ne i}[\{z_i/z_j=\text{a fixed point of }E\}],
\tag{29}
$$

with \(z_N=1\). These line bundles are generated by global sections. Isolated common roots persist under a generic perturbation of the defining sections, so their number is bounded by the mixed intersection of (29), including possible excess base intersections in that upper bound.

For real formal variables \(s_i\), the corresponding polarization matrix is

$$
3\sum_{i=1}^d s_i
\sum_{j\ne i}(e_i-e_j)(e_i-e_j)^{\mathsf T},
\qquad e_N=0.
\tag{30}
$$

The mixed intersection is the coefficient of \(s_1\cdots s_d\) in its determinant. The matrix-tree expansion gives one term for every labeled spanning tree on \(N\) vertices, with edge weight \(s_i+s_j\) for \(i,j<N\) and \(s_i\) for an edge to the fixed vertex. In a tree there is exactly one way to choose one variable from each edge and obtain every \(s_i\) once: assign each edge to its child when the tree is rooted at \(N\). The coefficient is therefore \(3^d\) times the number \(N^{N-2}\) of labeled trees, proving (28).

The logarithm of this bound is \(O(N\log N)\). It does not bound residue magnitudes, common-zero currents, or the proper-face terms in (11), and it supplies no noncancellation theorem.

## What has and has not been closed

The usual Bethe contour construction is described in [Benini–Milan, Section 3.2](https://arxiv.org/html/1811.04107). The more recent [Cabo-Bizet–Li treatment, Sections 2.3–2.4](https://arxiv.org/html/2411.12018), discusses generalized contours and localization from continuous branches, with its explicit continuous-branch analysis carried out for rank three. Those constructions motivate the current language but do not supply the uniform all-rank estimate needed here.

The exact statements established in this note are:

* Equation (11) completes the original \(A\)-torus by signed period and cap currents at finite rank, retaining every physical mode.
* Equation (17) absorbs all physical pole intersections in a single meromorphic numerator and cleared Bethe denominator.
* Equation (27) preserves the actual basic isolated residue normalization.
* Equation (28) bounds the number of generic ordinary twisted roots, without replacing a common-zero current by that count.

A complete global evaluation still has to localize the assigned currents, including common zero sets, and take their grouped \(\boldsymbol\kappa\to\mathbf1\) limit. It must either prove that the proper-face terms vanish in the chosen prescription or retain their limits. For the balanced large-\(N\) problem, these operations must then be estimated uniformly together with the complementary Bethe contributions. The identities above preserve the original cycle and the basic weight, but they do not yet sum the dense physical current into a controlled signed pressure.
