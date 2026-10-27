# Exact-wall original period and residue decomposition

Date: 2026-10-27. Batch 58. This note retains the complete source and original cycle at

\[
 \sigma=\frac{-33+4i\sqrt{17}}{2722},\qquad
 p=\exp\!\left(-\frac{4\pi\sqrt{17}}{1361}
              -\frac{33\pi i}{1361}\right),\qquad
 q=-p^{50},\qquad x_1=x_2=x_3=-p^{17}.
 \tag{1}
\]

Thus \(c=68\sqrt{17}\pi/1361\) and \(|p|=e^{-c/17}\). The formal gravitational wall action has real part \(16352\pi\sqrt{17}/23137\), approximately \(9.15457454\). No identification of that number with the actual index pressure is made here.

The [wall theta identity](exact-wall-theta-interaction-58.md) supplies the exact pair weight, its divisor, and its shift law. The new results here are an original-cycle prescription, an invariant/anti-invariant period decomposition, an exact constant-term residue formula, and a proof that the invariant function cannot simply be discarded. No numerical calculation is used.

## Complete normalization

Let \(R=q^2=p^{100}\), and set

\[
 W(z)=
 \frac{[\theta(z;p)\theta(1/z;q)]^4}
 {\left[\prod_{r=0}^{33}
       \theta(p^rz;q)\theta(p^r/z;q)\right]^3}.
 \tag{2}
\]

The full Cartan factor also reduces:

\[
 \boxed{\displaystyle
 C=(p;p)_\infty(q;q)_\infty\Gamma(-p^{17};p,q)^3
 =\frac{(p;p)_\infty^4}
 {(q;q)_\infty^2\prod_{r=1}^{33}\theta(p^r;q)^3}.
 }
 \tag{3}
\]

Indeed reflection gives \(\Gamma(-p^{17})=\Gamma(p^{34})^{-1}\), while
\(\Gamma(p)=(q;q)_\infty/(p;p)_\infty\) and
\(\Gamma(p^{34})=\Gamma(p)\prod_{r=1}^{33}\theta(p^r;q)\).
The value of \(\Gamma(p)\) follows by taking \(z\to1\) in
\(\Gamma(pz)=\theta(z;q)\Gamma(z)\), using
\(\lim_{z\to1}(1-z)\Gamma(z)=[(p;p)_\infty(q;q)_\infty]^{-1}\).
Every factor in (3) is nonzero at (1).

Fix \(z_N=1\), put \(n=N-1\), and write

\[
 F_N(z_1,\ldots,z_n)=\prod_{1\le i<j\le N}W(z_i/z_j).
 \qquad
 \mathcal I_{SU(N)}
 =\frac{C^{N-1}}{N!}
 \oint_{\mathbb T^n}F_N(z)\prod_{i=1}^n\frac{dz_i}{2\pi iz_i}.
 \tag{4}
\]

Fixing one eigenvalue removes the common phase integral; it does not discard a physical root factor or change the singlet-removal normalization.

## Original-cycle prescription

Write \(P=|p|\). Choose

\[
 \epsilon_N=0<\epsilon_1<\cdots<\epsilon_n<1,
 \qquad r_i=P^{\epsilon_i},\qquad C_i=\{|z_i|=r_i\}.
 \tag{5}
\]

The original torus in (4) deforms to \(\mathcal C=\prod_i C_i\) without crossing a pole: all ratio moduli stay between \(P\) and \(P^{-1}\), whereas the nearest poles of \(W\) have moduli \(P^{17}\) and \(P^{-17}\). Zeros at coincident eigenvalues do not obstruct this deformation.

Retain these distinct radii in every subsequent term. For \(a_i\in\{0,1\}\), all product circles
\(\prod_i q^{a_i}C_i\) avoid poles. A possible pole would require
\[
 50(a_i-a_j)+\epsilon_i-\epsilon_j
 \in\mathbb Z,
 \tag{6}
\]
which is impossible for distinct \(i,j\), with \(a_N=0\) and \(r_N=1\). The same reasoning applies to the fixed eigenvalue.

This regulator is essential. If all radii were set to one first, the \(q\)-translated circle would pass through the central double pole \(z_i=qz_j\). The separate translated integrals are therefore not ordinary integrals on a common undeformed unit torus.

Let

\[
 \mathcal A_i=\{|q|r_i<|z_i|<r_i\},\qquad
 \partial\mathcal A_i=C_i-qC_i,
 \tag{7}
\]

where both individual circles are positively oriented. For fixed spectators on their prescribed circles, the poles of the original \(F_N\) inside this half-period annulus are exactly

\[
 z_i=-p^kz_j,\quad j\ne i,\qquad
 \begin{cases}
 k=17,\ldots,49,&\text{order }3,\\
 k=50,\ \epsilon_j<\epsilon_i,&\text{order }2.
 \end{cases}
 \tag{8}
\]

The fixed spectator \(j=N\) is included. The central pole is crossed precisely in the stated ordering. At generic spectator points these poles are distinct. When poles coalesce, take the sum of the enclosed residues before its limit; this is the continuation defined by the fixed boundary cycle, not a choice of separate multivariate residue weights.

## Exact shift decomposition

Define \(T_iF(z)=F(z_1,\ldots,qz_i,\ldots,z_n)\). The wall identity gives

\[
 W(Rz)=W(z),\qquad T_i^2F_N=F_N,\qquad T_iT_j=T_jT_i.
 \tag{9}
\]

For one variable let \(P_i^\pm=(1\pm T_i)/2\). Cauchy's theorem on (7) gives the exact identities

\[
 \oint_{C_i}P_i^-F_N\,\frac{dz_i}{2\pi iz_i}
 =
 \frac12\sum_{\mathcal A_i}
 \operatorname{Res}\!\left(F_N\,\frac{dz_i}{z_i}\right),
 \tag{10}
\]
\[
 \oint_{C_i}F_N\,\frac{dz_i}{2\pi iz_i}
 =
 \oint_{C_i}P_i^+F_N\,\frac{dz_i}{2\pi iz_i}
 +\frac12\sum_{\mathcal A_i}
 \operatorname{Res}\!\left(F_N\,\frac{dz_i}{z_i}\right).
 \tag{11}
\]

The residue locations and orders in (10)--(11) are (8). In particular the negative-sign sector is a complete crossed-pole contribution. The positive-sign sector is \(q\)-periodic and retains an elliptic \(A\)-period.

The full decomposition is the finite character expansion

\[
 F_\eta=2^{-n}\sum_{a\in\{0,1\}^n}
 (-1)^{\eta\cdot a}T_1^{a_1}\cdots T_n^{a_n}F_N,
 \qquad
 F_N=\sum_{\eta\in\{0,1\}^n}F_\eta,
 \qquad T_iF_\eta=(-1)^{\eta_i}F_\eta.
 \tag{12}
\]

For \(S=\{i:\eta_i=1\}\),

\[
 \boxed{\displaystyle
 \oint_{\mathcal C}F_\eta\prod_i\frac{dz_i}{2\pi iz_i}
 =
 2^{-|S|}
 \oint_{\left(\prod_{i\in S}\partial\mathcal A_i\right)
            \times\left(\prod_{i\notin S}C_i\right)}
 F_\eta\prod_i\frac{dz_i}{2\pi iz_i}.
 }
 \tag{13}
\]

Equation (13) is an identity of specified product boundary cycles. It can be evaluated by ordered residue integration; all incidences are inherited from those cycles. It does not replace a singular multivariate intersection by arbitrary local residue choices. The sole sector without a boundary factor is \(\eta=0\), whose function is \(q\)-periodic in every independent variable.

## The invariant function survives

Use the exact factorization

\[
 S(z)=\left[\frac{\theta(z;p)}{\theta(-z;p)}\right]^2,
 \qquad W(z)=S(z)H(z),\qquad H(qz)=H(z),\qquad S(qz)=S(z)^{-1}.
 \tag{14}
\]

Then the invariant sector is explicitly

\[
 \boxed{\displaystyle
 F_0(z)=
 \left[\prod_{i<j}H(z_i/z_j)\right]
 2^{-(N-1)}
 \sum_{\substack{a_i\in\{0,1\}\\a_N=0}}
 \prod_{i<j}
 S(z_i/z_j)^{(-1)^{a_i+a_j}}.
 }
 \tag{15}
\]

The degree-66 interaction \(H\) remains in every term. Formula (15) is a two-state arithmetic sum, not the integral of a free Cauchy determinant.

Moreover \(F_0\) is not identically zero for any \(N\ge2\). To see this, take
\(z_i=e^{\varepsilon u_i}\), with distinct real \(u_i\) and \(u_N=0\). Since

\[
 S(e^v)=c\,v^2(1+O(v)),\qquad
 c=\left[\frac{\theta'(1;p)}{\theta(-1;p)}\right]^2\ne0,
 \qquad H(1)\ne0,
 \tag{16}
\]

a coloring with class sizes \(a,b\), \(a+b=N\), has power
\[
 \varepsilon^{N^2-N-4ab}.
 \tag{17}
\]

Balanced colorings minimize that exponent. Their squared-difference coefficients are strictly positive real numbers, multiplied by the same nonzero complex power of \(c\) and \(H(1)\). Their leading terms therefore cannot cancel. Consequently

\[
 F_0(e^{\varepsilon u_1},\ldots,e^{\varepsilon u_n})
 \sim
 \begin{cases}
 c_N(u,p)\varepsilon^{-N},&N\text{ even},\\
 c_N(u,p)\varepsilon^{1-N},&N\text{ odd},
 \end{cases}
 \qquad c_N(u,p)\ne0.
 \tag{18}
\]

In contrast, the original \(F_N\) has a zero of order \(N(N-1)\) at this collision. The character sectors cancel the poles introduced by the decomposition. This is another reason to retain the nested-cycle prescription in each separate term. Equation (18) proves that the invariant function cannot be dropped as a pointwise zero or a purely anti-invariant total difference; it does not prove that its integrated period is nonzero.

## Exact constant-term residue kernel

There is also a direct finite-rank residue formula that does not require solving Bethe equations. Choose \(a_i\) with
\(|R|r_i<|a_i|<r_i\), avoiding all boundary pole incidences, and define

\[
 \Phi_R(w)=w\frac{d}{dw}\log\theta(w;R),
 \qquad
 \Phi_R(Rw)=\Phi_R(w)-1.
 \tag{19}
\]

For example \(|a_i|=P^{\epsilon_i+1/2}\), with generic phases, is admissible. Let
\(\mathcal B_i=\{|R|r_i<|z_i|<r_i\}\). Since \(F_N\) is \(R\)-periodic in each variable, the product of all boundary differences gives

\[
 \boxed{\displaystyle
 \oint_{\mathcal C}F_N\prod_i\frac{dz_i}{2\pi iz_i}
 =
 \oint_{\prod_i\partial\mathcal B_i}
 F_N(z)\prod_i\Phi_R(z_i/a_i)
       \prod_i\frac{dz_i}{2\pi iz_i}.
 }
 \tag{20}
\]

This follows directly from
\((1-T_{R,i})[F_N\prod_j\Phi_R(z_j/a_j)]
=F_N\prod_{j\ne i}\Phi_R(z_j/a_j)\).
Thus (20) retains the original cycle and all its residue incidences.

In one variable, with generic fixed spectators, it is the explicit constant-term formula

\[
 \boxed{\displaystyle
 \oint_{C_i}F_N\,\frac{dz_i}{2\pi iz_i}
 =
 F_N\big|_{z_i=a_i}
 +\sum_{j\ne i}\sum_{k=17}^{83}
 \operatorname{Res}_{z_i=-p^kz_j}
 \left[
 F_N(z)\Phi_R(z_i/a_i)\frac{dz_i}{z_i}
 \right].
 }
 \tag{21}
\]

All 67 pole levels lie in \(\mathcal B_i\); they have order three except for the double pole at \(k=50\). A pole of order \(d\) in (21) is evaluated by the ordinary derivative

\[
 \frac1{(d-1)!}
 \left.
 \partial_{z_i}^{d-1}
 \left[(z_i+p^kz_j)^d
       F_N(z)\Phi_R(z_i/a_i)/z_i\right]
 \right|_{z_i=-p^kz_j}.
 \tag{22}
\]

For \(N=2\), with \(z_2=1\), equations (3) and (21) are an exact 68-term expression for the physical index: one value \(W(a_1)\) and 67 known-pole residues, all multiplied by \(C/2\). For arbitrary rank, (20) gives a complete residue-current representation on a finite affine pole arrangement. Pole collisions must be grouped with the inherited contour convention. Repeated evaluation creates higher derivatives and confluent intersections; the quadratic cluster pole orders in the companion note show why the fixed list of pole levels does not itself give a uniform large-rank bound.

## Scope

The \(q\)-shift decomposition computes every anti-invariant piece as a crossed-pole contribution and isolates the surviving invariant elliptic period. The \(q^2\) logarithmic-derivative kernel gives an exact constant-term statement for the entire original integral, with the complete Cartan factor and no discarded shifts.

The separate [exact modular wall factorization](exact-wall-modular-factorization-58.md) extracts the full gravitational scalar while retaining its transformed period on the actual cycle. The present formulas provide complementary original-coordinate period and residue descriptions; no estimate for either residual signed period is supplied by the scalar extraction alone.

Neither representation evaluates the remaining signed sum uniformly in rank, bounds its cancellation, or establishes nonzero pressure at (1). The positive-real-\(p\) confined control is a different point and is not substituted for the canonical wall. A pressure comparison with \(9.15457454\ldots\) still requires an estimate for these complete periods or residue sums.
