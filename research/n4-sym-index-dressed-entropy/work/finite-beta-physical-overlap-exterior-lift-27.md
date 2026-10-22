# Exterior lift of the physical period overlap

Date: 2026-10-23. Batch 27. The actual degree-minus-one physical period overlap has an explicit exterior lift into the bundle presenting the intrinsic splitting operator. Theta interpolation constructs that lift without inverting marked multiplication. An elliptic Cauchy determinant cancels its root-collision denominators and gives a pointwise bound for the chosen lift, not merely for the minimal quotient lift.

The remaining factor is an explicit physical chiral numerator. Its regularity on the finite-target resolution does not establish ordinary normal-jet bounds at contact. This note proves a local holomorphic lift on an ordinary chiral-regular coefficient chart and a pointwise estimate with that source factor retained. It does not infer a bounded input on the complete pencil thickening. The deductions await independent review.

## Actual degree-minus-one datum

Keep the original rank \(N\), \(d=N-1\), and the fixed unitary theta convention of [the canonical-frame note](finite-beta-pencil-canonical-frame-24.md). Write

$$
V_j=H^0(E,M^j),\quad \deg M=N,
\qquad W=V_3/\mathbb Ce_*,
\qquad \mathcal Q=\mathcal C_*(-3).
\tag{1}
$$

The ambient exterior presentation used by [the intrinsic splitting theorem](finite-beta-pencil-intrinsic-splitting-26.md) is

$$
\mathcal F_1=\mathcal S\otimes\mathcal C_*^\vee
\simeq\mathcal O(2N-6)\otimes\bigwedge^{N-2}\mathcal Q,
\qquad
\mathcal O(2N-6)\otimes\bigwedge^{N-2}W\twoheadrightarrow\mathcal F_1.
\tag{2}
$$

Work first with simple ordered roots \(D=(q)=z_1+\cdots+z_N\). The actual independent physical equations are \(f_i=1-A_i\), \(i<N\), with

$$
f_N=\sum_{j<N}h_jf_j,
\qquad h_j=-\prod_{r\le j}A_r^{-1}.
\tag{3}
$$

For a smooth period coordinate, the physical degree-minus-one term before target transport is

$$
-e^{-\sum_j\rho_j\log A_j}\Omega
\sum_{i<N}\frac{\log A_i}{1-A_i}
(\bar\partial\rho_i)e_i.
\tag{4}
$$

This is the actual component of the exponential cocycle in [physical Koszul descent](finite-beta-koszul-source-descent.md). The quotient \(\log A_i/(1-A_i)\) is regular at \(A_i=1\); no estimate in this note replaces it by its on-shell value in a normal neighborhood.

There is also a holomorphic Čech version. For an integer period shift \(n\), define the Laurent polynomial

$$
S_m(a)=\frac{1-a^m}{1-a},\qquad
p_i^{(n)}(A)=S_{n_i}(A_i)\prod_{j>i}A_j^{n_j}.
\tag{5}
$$

The telescoping identity

$$
1-A^n=\sum_{i<N}f_i p_i^{(n)}(A)
\tag{6}
$$

shows that \(-\Omega\sum_i p_i^{(n)}e_i\) is a primitive for the physical source difference \((A^n-1)\Omega\). If the shifts per root are bounded and the targets lie in a fixed small polydisk about one, its coefficients have norm at most \(e^{CN}\). Normalized target Taylor coefficients through order \(O(N)\) obey the same scale by Cauchy on a slightly larger fixed target polydisk. This statement concerns target coordinates, not ordinary coefficient jets at contact.

It suffices to lift each actual source generator \(\Omega e_i\); equations (4) and (5) then supply its precise period weights.

## Holomorphic interpolation with a pole compensator

Choose a fixed nontrivial unitary flat line \(P_a\) on the original torus. Its Kronecker kernel \(K_a(x-z)\) is a meromorphic section with one simple pole at \(x=z\), normalized to have residue one. Fix sections

$$
s\in H^0(E,M^2\otimes P_a^{-1}),
\qquad
t\in H^0(E,M^3\otimes P_a^{-1}),
\tag{7}
$$

nonzero at the roots under consideration. On local fiber trivializations define

$$
\boxed{
\Sigma_z(q;x)=K_a(x-z)
\left[
q(x)\frac{s(x)}{s(z)}
-q(z)\frac{t(x)}{t(z)}
\right].
}
\tag{8}
$$

The two terms have the same fiber character. Their residues at \(x=z\) agree, so their difference is a holomorphic section in \(x\). Thus (8) is a holomorphic family in both \(q\) and \(z\), on the open set where \(s(z)t(z)\ne0\). No root equation is needed for that assertion.

At a root \(z_i\), write \(\sigma_i=\Sigma_{z_i}(q)\). Then

$$
\sigma_i(x)=q(x)K_a(x-z_i)\frac{s(x)}{s(z_i)},
\qquad
\sigma_i(z_j)=\kappa_i\delta_{ij},
\quad \kappa_i=\nabla q(z_i).
\tag{9}
$$

Put \(\ell_i=\sigma_i/\kappa_i\) at a simple divisor. The section \(\ell_i\), with its evaluation fiber factor understood, interpolates one in row \(i\) and zero in every other root row. The compensator in (8) does not alter \(\ell_i\); its role is to justify holomorphic divided differences when roots collide and when coefficient and root variables are varied independently.

Let \(B_i=B_q(z_i)\). The sections

$$
c_j=B_j\ell_j+B_Nh_j\ell_N\in V_3,
\qquad j<N,
\tag{10}
$$

have exactly the root values of the full target columns \(P_j\) in [the complementary-minor theorem](finite-beta-contact-complementary-minor-25.md). Since

$$
V_3/(qV_2)\simeq H^0(M^3|_D),
\tag{11}
$$

their classes modulo \(qV_2+\mathbb Ce_*\) are the actual marked target change from \(f_j\) to \(\sigma_*\). Project \(c_j\) to \(W\) by the fixed orthogonal projection. This projection has norm at most one and is independent of \(q\).

If \(J_{\rm root}\) is the actual root-to-coefficient Jacobian, define, with the Koszul orientation sign,

$$
\boxed{
\widetilde b_i
=(-1)^{i-1}\frac{\Omega}{J_{\rm root}}
\bigwedge_{\substack{j<N\\j\ne i}}\operatorname{pr}_W(c_j).
}
\tag{12}
$$

Here \(\Omega/J_{\rm root}\) denotes its coefficient in the coefficient canonical frame. Equation (12) belongs to the presenting bundle on the left of (2), and its image is the actual complementary transport of \(\Omega e_i\). Indeed, the identity \(\det C\,\bigwedge^1C^{-T}\) is precisely the wedge of all target columns except the selected column. This argument remains valid where that target matrix loses rank, by its polynomial interpretation.

This construction has no inverse marked multiplication map, quotient-frame determinant, or angle to the mark. The only temporary inverse derivatives are the interpolation factors \(\kappa_i^{-1}\), canceled next.

## Collision cancellation in the chosen lift

Expand the wedge in (12). Since two copies of \(\ell_N\) wedge to zero, each summand selects a set \(K\) of \(N-2\) root labels. Its omitted pair \(J=K^c\) is either \(\{i,N\}\) or \(\{i,j_0\}\) for one \(j_0\ne i,N\). Its coefficient is

$$
\pm u_J\prod_{k\in K}B_k,
\qquad u_J=1\ \text{or}\ h_{j_0}.
\tag{13}
$$

Write \(\Delta_D\), \(\Delta_K\), and \(\Delta_J\) for the holomorphic prime-form Vandermonde sections, with compatible local frames. The exact product of the derivatives \(\kappa_k\) consists of two copies of every selected-selected prime form and one copy of every selected-omitted prime form. The exact source Jacobian identity supplies one full root Vandermonde after the physical vector factor is combined with \(J_{\rm root}^{-1}\). Thus the potentially singular expression reduces locally to

$$
\frac{\Delta_D}{\prod_{k\in K}\kappa_k}
\bigwedge_{k\in K}\sigma_k
=\mathfrak u(q,D)\,
\Delta_J\,
\frac{\bigwedge_{k\in K}\sigma_k}{\Delta_K},
\tag{14}
$$

where \(\mathfrak u\) records the explicit nonvanishing root-product and fiber normalization. It is not silently discarded in the norm estimate below. In particular the factor \((s_{\rm root}/\kappa)^N\) in the source construction's equation (22) remains part of the source Jacobian; the interpolation section \(s\) of (7) is a different object.

Use the same family (8) for roots in a collision cluster. The exterior numerator in the last quotient of (14) is alternating in those roots, so it is holomorphically divisible by their Vandermonde. The compensator makes this a division of a holomorphic family before restricting to the root-incidence locus. The complete quotient therefore has a holomorphic extension through root collision.

Consequently (12) defines an actual holomorphic exterior lift on an ordinary chiral-regular coefficient chart after the finite root trace, with the inherited Weyl normalization. Before that trace it is a holomorphic expression on the ordered root cover. The normalized finite average does not introduce a new factorial in a supremum estimate. None of these statements extends the finite-target contact region to an unrestricted coefficient neighborhood of a chiral pole.

## Choosing a bounded interpolation section

The section \(s\) can be chosen with quantitative clearance at any prescribed divisor. The degree-\(2N\) Bergman density of \(M^2\otimes P_a^{-1}\) obeys

$$
cN\le B_{2N}(z)\le CN
\tag{15}
$$

uniformly on the fixed torus and in the flat characteristic. The upper bound is the submean estimate already used in the source calculation. The lower bound follows from the positive-line Bergman diagonal asymptotic; translation identifies all flat characteristics at a fixed degree, so its constants are uniform. A primary general result is [Ma–Marinescu, *Generalized Bergman kernels on symplectic manifolds*](https://arxiv.org/abs/math/0411559). The finitely many remaining small degrees are base-point free and are absorbed into the constant.

For a uniformly random unit vector \(s\) in this \(2N\)-dimensional Hilbert space, the evaluation small-ball estimate is

$$
\Pr\{\|s(z_i)\|\le\varepsilon\}
\le\frac{(2N-1)\varepsilon^2}{B_{2N}(z_i)}
\le C\varepsilon^2.
\tag{16}
$$

Indeed the squared coordinate of a uniform complex unit vector has distribution \(\operatorname{Beta}(1,2N-1)\). Taking \(\varepsilon=c_0/\sqrt N\) and a union bound over the \(N\) roots, with \(c_0\) small, proves existence of a fixed unit section satisfying

$$
\boxed{
\min_i\|s(z_i)\|\ge c_0N^{-1/2},
\qquad \|s\|_\infty\le C\sqrt N.
}
\tag{17}
$$

Repeated roots only reduce the number of constraints. The compensator section \(t\) may be chosen in the same way. Once selected, both sections are fixed on a sufficiently small coefficient chart. They are not varied antiholomorphically with \(q\).

## Elliptic Cauchy estimate for that lift

Let \(m=N-2\). The Frobenius elliptic Cauchy determinant, in compatible unitary prime-form metrics, has the form

$$
\left\|\det[K_a(x_l-z_j)]_{l,j=1}^{m}\right\|
=\kappa_E^m
\frac{\mathfrak e_E(a+\sum_lx_l-\sum_jz_j)}{\mathfrak e_E(a)}
\frac{\Delta_E(\mathbf x)\Delta_E(\mathbf z)}
{\prod_{l,j}\mathfrak e_E(x_l-z_j)}.
\tag{18}
$$

Its Abel factor is uniformly bounded for fixed nonzero \(a\). One derivation compares residues at \(x_1=z_j\) and then uses the elliptic character; an explicit primary statement and proof is [Prokofev–Zabrodin, *Elliptic Cauchy matrices*, equation (2.1)](https://arxiv.org/html/2305.02837v1#S2.SS1). The constant \(\kappa_E^m\) matches the residue-one convention and has logarithmic size \(O(N)\).

For unit \(q\), use its exact mean-zero product formula

$$
\|q(x)\|=c(q)\prod_{i=1}^{N}\mathfrak e_E(x-z_i).
\tag{19}
$$

In the determinant of the \(\sigma_k\), \(k\in K\), multiply (18) by \(\prod_lq(x_l)s(x_l)\) and divide by \(\prod_{k\in K}s(z_k)\). All selected-root factors cancel. After dividing by \(\Delta_E(K)\), the only root factors left at each integration variable are the two omitted roots:

$$
\frac{\left\|\det[\sigma_k(x_l)]_{l,\,k\in K}\right\|}{\Delta_E(K)}
\le C^m c(q)^m
\frac{\prod_l\|s(x_l)\|}{\prod_{k\in K}\|s(z_k)\|}
\Delta_E(\mathbf x)
\prod_{l,\,j\in J}\mathfrak e_E(x_l-z_j).
\tag{20}
$$

This estimates the specific holomorphic lift constructed above. No orthogonal section depending on \(\bar q\) is substituted.

The fixed-torus Green-energy bound in the canonical-frame note gives \(\Delta_E(\mathbf x)\le e^{Cm\log(m+1)}\). Each of the \(2m\) omitted-root prime norms is bounded by a fixed constant, and (17) bounds the section ratio by \((CN)^m\). Integrating the squared determinant and dividing by \(m!\), the usual exterior Gram formula yields

$$
\boxed{
\left\|\bigwedge_{k\in K}\sigma_k\right\|_2
\le e^{CN\log(N+1)}c(q)^{N-2}\Delta_E(K).
}
\tag{21}
$$

The full derivative product over \(K\) is

$$
\prod_{k\in K}\|\kappa_k\|
=(c(q)\kappa_E)^{N-2}
\Delta_E(K)^2
\prod_{k\in K,\,j\in J}\mathfrak e_E(z_k-z_j).
\tag{22}
$$

Since \(\Delta_E(D)=\Delta_E(K)\Delta_E(J)\prod_{K\times J}\mathfrak e_E\), equations (21)–(22) give the useful interpolation estimate

$$
\boxed{
\left\|\bigwedge_{k\in K}\ell_k\right\|_2
\le e^{CN\log(N+1)}\frac{\Delta_E(J)}{\Delta_E(D)}.
}
\tag{23}
$$

Formula (23) is initially stated at a simple divisor. Its use in the full source expression retains the collision cancellation (14), so it does not assert that the separate interpolation wedge remains bounded at collision.

## Explicit remaining physical weight

The unitary root Jacobian identity from the canonical-frame calculation is

$$
\left\|\frac{\Omega}{J_{\rm root}}\right\|
=J_{\rm center}|\mathcal W_{\rm flat}(D)|
\sqrt{C_N}\,\kappa_E^{1-N}
\frac{c(q)^{-N}}{\Delta_E(D)}.
\tag{24}
$$

Combining (12), (13), and (23)–(24), and absorbing only the fixed differential conversion, center normalization, and known Frobenius constant, proves

$$
\boxed{
\|\widetilde b_i(q)\|
\le e^{CN\log(N+1)}c(q)^{-N}
\frac{|\mathcal W(D)|}{\mathcal V_E(D)}
\sum_{J\in\mathscr J_i}
|u_J|\,\Delta_E(J)\prod_{k\notin J}\|B_k\|.
}
\tag{25}
$$

Here \(\mathcal V_E(D)=\Delta_E(D)^2\), and \(\mathscr J_i\) is the explicitly specified list of omitted pairs after (13). For a period cochain, sum the right side with the actual weights \(|p_i^{(n)}|\). For the Dolbeault component, include the actual coefficients of (4) in the base form metric.

On the actual two-character pencil, the whole-pencil potential bound gives \(c(q)^{-N}\le e^{CN(H+\log(N+1))}\). Thus the interpolation and frame factors in (25) are subquadratic when \(H=o(N)\). On a fixed finite-target polydisk, the \(h_j\) and bounded period-shift factors cost at most \(e^{CN}\). The balanced-shift Bergman estimate gives \(\max_k\|B_k\|\le CN^{3/2}\). These estimates leave the actual physical factor \(|\mathcal W|/\mathcal V_E\), or, more precisely, its products with all but two \(B\)-values in (25).

It is essential to retain those products near chiral contact. In the local holomorphic factorization, each summand has the physical form

$$
\mathcal H_\chi\left(\prod_{k\notin J}B_k\right)
\times\text{a collision-regular exterior coefficient}.
\tag{26}
$$

Finite-target circulation gives \(\sum b_k=3E_2\) and \(\max b_k\le E_2\), so

$$
\nu\!\left(\mathcal H_\chi\prod_{k\notin J}B_k\right)
\ge-E_2+3E_2-b_{j_1}-b_{j_2}\ge0.
\tag{27}
$$

This proves regularity on the finite-target resolution in degree one. It does not prove regularity of (26) in unrestricted ordinary coefficient directions: the equality of incoming and outgoing contact orders used in (27) is a finite-target condition. [The adapted-period contact calculation](finite-beta-adapted-period-contact-jet-27.md) tests that precise distinction on the actual period primitive.

## What the formula supplies to the jet problem

Equations (8) and (12) give a genuinely holomorphic local exterior lift before taking normal Taylor coefficients. Equations (17)–(25) estimate that chosen lift at the specified divisor. They do not replace it by a nonholomorphic orthogonal lift when discussing jets.

To obtain a bound in the complete presenting bundle \(\mathcal G_r\), two additional pieces of evidence are still required:

* A quantitatively large ordinary coefficient chart on which the fixed interpolation sections remain nonzero at the divisor and the physical source weight in (25) is controlled.
* A contact-compatible representative of the physical overlap whose ordinary normal coefficients are bounded, after the actual canonical trace and allowed Koszul boundary changes.

Pointwise nonvanishing in (17) supplies an open chart, but no radius sufficient for \(O(N)\) ordinary Cauchy jets is inferred from it. Qualitative contact regularity in (27) supplies the resolved finite-target extension, but no unrestricted normal bound is inferred from it. The ambient anchor ball already supplies these local analytic properties at the anchor; it does not supply them over the complete pencil.

The useful reduction is concrete: the exterior lift has no inverse marked multiplication, no inverse mark angle, and no uncanceled root-collision interpolation denominator. The remaining unknown is the actual source-weighted contact numerator and its ordinary coefficient neighborhood, together with the physical trace needed to pass to that neighborhood.
