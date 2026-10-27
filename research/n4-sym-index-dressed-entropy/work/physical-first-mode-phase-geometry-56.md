# Exact first-mode geometry on the physical phase torus

Date: 2026-10-27. Batch 56, baseline `cedfce7`. The exploration entry and completed batch-55 cycle were read before this derivation. This note gives an exact description of the remaining first-mode exceptional set on the original four-phase torus, an interval-ready positivity polynomial, and a uniform polynomial bound on its complete stable complement, for every scale \(1\le c\le13/10\). The scale \(c=1\) has a positive gravitational coefficient target, localized below to the strict exceptional set. No numerical phase cover or old certificate is run. The result is a phase-geometry reduction and necessary condition, not a coefficient-entropy conclusion.

## Balanced phase

Fix a scale \(c\in[1,13/10]\) and set

\[
P=e^{-c/17},\quad X=e^{-c},\quad Q=P^{50},\quad R=X^3=PQ,
\]
\[
p=Pe^{i\alpha},\qquad x_j=Xe^{i\beta_j},\qquad
z=x_1x_2x_3=Re^{i\sigma},\qquad q=z/p=Qe^{i(\sigma-\alpha)}.
\tag{1}
\]

Only \(\alpha,\beta_1,\beta_2,\beta_3\) are independent. Put

\[
A=\prod_{j=1}^3(1-x_j),\quad D=(1-p)(1-q),\quad
f_1=1-A/D,
\]
\[
C=\operatorname{Re}[A(1+\bar z)],\qquad
T=\operatorname{Im}[A(1-\bar z)],\qquad
B=PA+(z/P)\bar A.
\tag{2}
\]

Since \(|\arg A|\le3\arcsin X\), the estimates

\[
3\arcsin X+\arcsin R<\frac{\pi}{2},
\qquad 3\arcsin X+\arcsin Q<\frac{\pi}{2}
\tag{3}
\]

give \(C>0\) and strict stability at both \(\alpha=0,\pi\), uniformly in scale and all chiral phases. These inequalities follow already from \(X<3/8\), \(R<1/16\), \(Q<1/16\), and \(\arcsin(3/8)<\pi/8\). All factors are nonzero.

Expanding only the balanced denominator gives the exact real numerator

\[
\boxed{\displaystyle
F(\alpha,\beta)=\operatorname{Re}(A\bar D)
=C-\operatorname{Re}(Be^{-i\alpha}),\qquad
\operatorname{Re}(1-f_1)=F/|D|^2.
}
\tag{4}
\]

Thus the first-mode exceptional set is exactly \(\mathcal E=\{F\le0\}\). Formula (4) keeps the induced \(q\) phase throughout.

## Exact interval in the \(p\) phase

For fixed chiral phases, \(\mathcal E\) is empty if \(|B|<C\), a point if \(|B|=C\), and otherwise one closed circular arc centered at \(\arg B\), with half-width \(\arccos(C/|B|)<\pi/2\). Neither \(0\) nor \(\pi\) belongs to the arc. In particular

\[
C-\operatorname{Re}B=F(0,\beta)>0,\qquad
C+\operatorname{Re}B=F(\pi,\beta)>0.
\tag{5}
\]

There is also a quadratic description without angular branch ambiguity. For the principal phase \(-\pi<\alpha<\pi\), let \(v=\tan(\alpha/2)\). Then

\[
\boxed{\displaystyle
(1+v^2)F=(C+\operatorname{Re}B)v^2
-2\operatorname{Im}B\,v+C-\operatorname{Re}B.
}
\tag{6}
\]

Set \(\kappa^2=(1-P^2)(1-Q^2)\). Direct expansion yields

\[
\boxed{\displaystyle
\Delta=|B|^2-C^2=T^2-\kappa^2|A|^2.
}
\tag{7}
\]

If \(\Delta\ge0\), the exact exceptional interval is

\[
\boxed{\displaystyle
\alpha\in[2\arctan v_-,2\arctan v_+],\qquad
v_\pm=\frac{\operatorname{Im}B\pm\sqrt\Delta}{C+\operatorname{Re}B}.
}
\tag{8}
\]

The roots have the same nonzero sign by (5). Hence each nonempty fiber lies wholly in one principal half-circle. Simultaneous complex conjugation maps the positive and negative sectors to one another; permutations of the three chiral phases preserve each sector. These symmetries do not assert connectedness of either full four-dimensional sector.

For a direct three-phase test, let \(S_1=\sum_je^{i\beta_j}\) and \(S_2=\sum_{i<j}e^{i(\beta_i+\beta_j)}\). Then

\[
C+iT=A+z\bar A
=(1-X^2)\{1+X^2+X^4-X(1+X^2)S_1+X^2S_2\},
\]
\[
|A|^2=\prod_{j=1}^3(1+X^2-2X\cos\beta_j).
\tag{9}
\]

Equations (7) and (9) characterize exactly which chiral triples admit any exceptional \(p\) phase.

## Global reduction in the chiral phase

The [fixed-product argument theorem](physical-first-mode-chiral-argument-56.md) proves that, at fixed \(\sigma\), the complete range of \(\phi=\arg A\) is the interval whose endpoints occur among the three equal-phase configurations

\[
\beta_1=\beta_2=\beta_3=\chi_k,\qquad
\chi_k=(\sigma+2\pi k)/3,\quad k=0,1,2.
\tag{10}
\]

This is an extremum theorem on the full two-dimensional fixed-product torus: stationary points have equal cosines, and every mixed-sign stationary point is a saddle. It is not a restriction of the physical problem to a sampled equal-flavor slice.

Writing

\[
\frac{T}{|A|}=\sin\phi+R\sin(\sigma-\phi)
=|1-z|\sin\{\phi+\arg(1-\bar z)\},
\tag{11}
\]

the last expression is strictly increasing over the whole accessible argument interval by (3). Consequently the projection of \(\mathcal E\) to the chiral product phase is tested exactly by the three candidates (10). At a candidate, put \(\rho=\cos\chi_k\) and \(a=9X^2(1-X^2)^2\); the test is

\[
\boxed{\displaystyle
a\rho^2-2\kappa^2X\rho+\kappa^2(1+X^2)-a\le0.
}
\tag{12}
\]

The child theorem also gives the exact projection to \((\alpha,\sigma)\) by testing the endpoint arguments against \(\arg D\). Uniformly for \(1\le c\le13/10\), every \(\sigma\) admits a strict exception for some balanced physical phases. Thus there is no total-chiral-phase interval on which all four-phase exceptions can be discarded. This existence statement does not determine the full index on the exceptional set.

## Positivity polynomial

For an interval implementation, use \(u_j=\tan(\beta_j/2)\), \(v=\tan(\alpha/2)\), and the elementary symmetric functions \(e_r=e_r(u_1,u_2,u_3)\). With \(a_0=1-X\), \(b_0=1+X\), define

\[
N_0=a_0^3-a_0b_0^2e_2,\quad
N_1=-a_0^2b_0e_1+b_0^3e_3,\qquad
D_0=1-e_2,\quad D_1=-e_1+e_3.
\tag{13}
\]

These are the real and imaginary parts of \(\prod_j(a_0-ib_0u_j)\) and \(\prod_j(1-iu_j)\). The exact polynomial

\[
\begin{split}
\mathcal P(u,v)={}&
(1+P)\{(1+Q)N_0D_0+(1-Q)N_1D_1\}\,v^2\\
&+2\{(P+Q)N_0D_1-(P-Q)N_1D_0\}\,v\\
&+(1-P)\{(1-Q)N_0D_0+(1+Q)N_1D_1\}
\end{split}
\tag{14}
\]

satisfies

\[
\boxed{\displaystyle
\mathcal P=(1+v^2)\prod_{j=1}^3(1+u_j^2)\,F.
}
\tag{15}
\]

It has degree at most two in each of the four tangent variables. Thus its sign is exactly the physical sign, with no independently enlarged \(q\)-phase box. One can use interval arithmetic or a Bernstein polynomial lower bound on any finite chart box.

To cover the phase \(\pi\) without a missing face, homogenize each variable \(u_j=s_j/c_j\), \(v=s_0/c_0\): multiply (14) by \(\prod_{\ell=0}^3c_\ell^2\). The resulting polynomial is homogeneous of degree two in each projective pair \((c_\ell,s_\ell)\), and equals \(F\prod_{\ell=0}^3(c_\ell^2+s_\ell^2)\). The usual two affine charts of each real projective circle therefore cover the complete original phase torus. This is an exact analytic cover interface; no finite box list is claimed here.

## Complete stable complement

The exact complement and its boundary are given by \(F\ge0\), equivalently \(\operatorname{Re}f_1\le1\). The [uniform higher-mode sector bound](one-nome-torus-higher-mode-sector-56.md) gives \(\operatorname{Re}f_m\le59/60\) and \(|f_m|\le15P^m\le15(19/20)^m\) for every \(m\ge2\), uniformly on the original balanced phase torus and scale interval. For all \(m\ge1\), the common bound \(|f_m|\le150(19/20)^m\) also controls the scalar normalization.

Let \(g_m=\max(\operatorname{Re}f_m,0)\). The CUE trace-moment comparison gives

\[
\mathbb E_{\mu_N}\exp\left(\sum_{m\ge1}\frac{h_m}{m}|P_m|^2\right)
\le\prod_{m\ge1}(1-h_m)^{-1},\qquad 0\le h_m<1.
\tag{16}
\]

Indeed, expanding the exponential uses
\(\mathbb E\prod_m|P_m|^{2k_m}\le\prod_m m^{k_m}k_m!\), which follows by restricting the orthogonal symmetric-group character sum to partitions of length at most \(N\).

On the entire closed set \(F\ge0\), replace \(g_1\) by \(1-N^{-2}\) and use \(|P_1|^2\le N^2\). Thus

\[
|Z_N|\le eN^2\prod_{m\ge2}(1-g_m)^{-1}\le C_1N^2.
\tag{17}
\]

The last product is uniformly finite by the higher-mode gap and common source decay. The physical scalar normalization \(\exp(-\sum_mf_m/m)\) is uniformly bounded on the same compact phase torus. Therefore the actual traceless-adjoint \(SU(N)\) index obeys

\[
\boxed{\displaystyle
\sup_{F\ge0}|\mathcal I_N|\le C_2N^2,\qquad
\limsup_{N\to\infty}N^{-2}\log\sup_{F\ge0}|\mathcal I_N|\le0.
}
\tag{18}
\]

The trace insertion is invariant under a common eigenvalue phase, so the CUE comparison applies to this \(SU(N)\) integral with its exact rank-independent physical normalization. On any set \(F\ge\varepsilon>0\), one instead has the uniform first-mode gap \(\varepsilon/[(1+P)^2(1+Q)^2]\) and an \(O(1)\) bound. A positive gap is not claimed uniformly on the whole open complement approaching \(F=0\).

The stable-bath representation and its scope are developed further in [the phase-torus bath note](one-nome-phase-torus-stable-bath-56.md). The closed boundary is included in (18); a uniform confined-product asymptotic there is not inferred. The exceptional set still requires a signed estimate.

## Coefficient target at scale one

The [gravitational threshold theorem and certificate](one-nome-gravitational-threshold-56.md) give the sharp scale \(c_*=1.058749915057841\ldots\). The gravitational comparison at scale \(c=13/10\) has zero Legendre pressure, but this does not extend to the whole scale interval. At \(c=1\), the strict regular core

\[
q_1=q_2=q_3=1,\qquad j_2=\frac15,\qquad j_1=\frac{183}{37},
\qquad A_{\rm BH}=\frac{79}{185},
\]

with physical dressing \(r=(1/100,\ldots,1/100)\), gives the interior quotient point

\[
\alpha_*=\left(\frac{61}{50},\frac{61}{50},\frac{61}{50},\frac{878}{185}\right)
\]

and the strict positive margin

\[
\boxed{\displaystyle
\eta=2\pi\sqrt{\frac{79}{185}}-\frac{2440}{629}-\frac3{50}>0.
}
\tag{19}
\]

Here the original four-coordinate chemical weight is \(\beta=(1,1,1,1/17)\), and the gravitational entropy at \(\alpha_*\) is at least the displayed core entropy. Cauchy's coefficient inequality on the full physical torus gives

\[
|c_N(a)|e^{-\beta\cdot a}
\le\sup_{\alpha,\beta_1,\beta_2,\beta_3}|\mathcal I_N|.
\tag{20}
\]

A fixed coefficient window contains only polynomially many lattice points. Therefore the original universal window-entropy claim, if true at \(\alpha_*\), implies a full phase-norm lower exponent at least \(\eta\). Bound (18) removes the entire closed stable part from any positive exponent, and consequently the same necessary lower bound must hold on the strict exceptional set:

\[
\boxed{\displaystyle
\liminf_{N\to\infty}N^{-2}\log\sup_{F<0}|\mathcal I_N|
\ge\eta>0
\quad\text{if the stated window-entropy equality holds at }\alpha_*.
}
\tag{21}
\]

Equation (21) is a conditional localization of the original coefficient target. The [gravitational threshold theorem](one-nome-gravitational-threshold-56.md), equation (22), strengthens it to a necessary lower bound for the actual \(L^2\) norm on the exceptional set and certifies \(\eta=0.166718975222941\ldots>4/25\), preserving the original coefficient windows and order of limits. No unconditional signed lower bound on this exceptional set is proved here, and no phase norm is replaced by an independent-\(q\) or equal-flavor norm.
