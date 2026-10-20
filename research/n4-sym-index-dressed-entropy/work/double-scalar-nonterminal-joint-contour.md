# Joint contour for a nonterminal inverse block

Date: 2026-10-20. In the root-only two-layer current, remaining central-phase slots can move outward and remaining positive-phase slots can move inward by a fixed temperature-scale amount. Their complete endpoint connectors are compatible with the subsequent enlargement of the positive and central capture contours. This gives an actual joint contour identity for the two-phase component, with every scalar denominator uniformly clear on the final product boundary.

The negative-phase component requires its own provider cancellation analysis. After the existing positive and central captures, its upper provider pool has degree \(m+b-j\), where \(b\) counts original roots with both positive colors. This degree can vanish. A remaining positive-phase free provider adds two candidates, so the absence of an old upper pool does not permit deleting new free-pair tubes.

The starting current and its capacity \(j\le m\) are [base central inverse](double-scalar-base-central-inverse.md). The signed estimate on the two-phase contour is [nonterminal two-phase bound](double-scalar-nonterminal-two-phase-bound.md). An alternative exact treatment of all remaining free circles is [inward provider completion](double-scalar-inward-provider-completion.md). The present note supplies geometry and actual provider incidence, rather than a norm for captured layers.

## Starting current

Use the full scalar pair

$$
Q(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-uz)(1-t/z)(1-u/z)}.
\tag{1}
$$

Let the original roots be \(v_i=e^{2\pi i\xi_i}\), with \(\xi_i\in[-L_0,L_0]\), on their original real trace. The original roots are the only fixed scalar seed. Put

$$
|t|=|u|=e^\delta,\qquad
\frac{\arg s}{2\pi}=\frac13+\epsilon_s,\quad
|\epsilon_s|\le E=O(\beta),\qquad
0<\epsilon<\delta/2,
\qquad p=C_{\delta-\epsilon}.
\tag{2}
$$

Here \(C_a\) denotes the positive circle of logarithmic radius \(a\). Retain \(m\) positive variables \(X\) on the whole original-root primitive \(\rho\), \(j\) central variables \(Y\) on its complete inverse pool

$$
I_X=\{x_a/t,x_a/u:1\le a\le m\},
\tag{3}
$$

and \(l\) free variables on \(p\). The normalized current has coefficient

$$
\frac{(-1)^j}{m!\,j!\,l!}\rho_X^m I_X(Y)^j p_Z^l.
\tag{4}
$$

All products act on the same full physical density, including every pair among \(V,X,Y,Z\), the original \(N\)-slot source, and its collective insertion. Initially, \(I_X\) is the narrow central annular current of the base theorem. Its radial width is smaller than \(\epsilon/4\), and the positive primitive loops are narrower still.

## Two-phase path with its endpoint connector

Choose \(h,\tau\asymp\beta\), with small fixed constants and \(\delta\ll h\). Set

$$
W_0=L_0+5E+5\tau,\qquad
W_+=L_0+7E+8\tau,\qquad H=6h.
\tag{5}
$$

All widths are assumed to lie inside the existing small phase neighborhoods and the physical source domain. In particular, same-phase pairs cannot meet a scalar phase. These constants do not depend on \(m,j,l\).

Let \(\alpha_0\) be the arc of \(p\) with \(|\theta|<W_0\), and let \(\alpha_+\) be its arc with \(|\theta-1/3|<W_+\). Select the component with \(l_0\) central and \(l_+\) positive free slots, where \(l_0+l_+=l\). The actual coefficient is

$$
\frac{(-1)^j}{m!\,j!\,l_0!\,l_+!}
\rho^m I_X^j\alpha_0^{l_0}\alpha_+^{l_+}.
\tag{6}
$$

This is a specified component of the full free circle. Its complementary arcs remain in that full current.

For an arc \(\alpha\) with angular endpoints \(a,b\), move its radius from \(\delta-\epsilon\) to a target \(R\). Write \(c_a,c_b\) for the radial endpoint paths from the initial point to the target point. The completed transported path is

$$
\widetilde\alpha_R=\alpha_R+c_a-c_b.
\tag{7}
$$

It has exactly the original endpoints. In a pole-free rectangle, the oriented Cauchy identity is \(\alpha=\widetilde\alpha_R\). Thus the connector signs in (7) are fixed, and taking products retains every connector intersection.

Move the central free arcs to logarithmic radius \(+H\), and the positive free arcs to radius \(-H\):

$$
\alpha_0\longmapsto\widetilde\alpha_{0,+H},
\qquad
\alpha_+\longmapsto\widetilde\alpha_{+,-H}.
\tag{8}
$$

Keep \(X\) and \(Y\) on their narrow original capture contours during this step. The entire product prism is pole-free:

* A central free point moves above the inverse-positive pool \(X/t,X/u\), which lies near radius zero. Its original-root and central-to-central scalar poles have the wrong phase.
 A positive free point moves below the original and central forward pools, which lie near radius \(+\delta\). Its interaction with another positive point has no scalar pole.
 For a central free point \(z_0\) and a positive free point \(z_+\), the only light scalar orientation is \(z_+=s z_0\). Throughout the product homotopy, including independently varying homotopy parameters,
  \[
  \log|z_+|-\log|z_0|\le0<\delta.
  \]
  Hence no free-pair scalar divisor is crossed.

The wheel wall may cross this first prism. It is a zero of the complete kernel (1), not a pole. The exact deformation therefore retains the full kernel before using any factorization that exposes a reciprocal wheel multiplier.

## Enlargement of the capture contour

After (8), enlarge the two capture domains to

$$
\begin{aligned}
D_+&=\{|\theta-1/3|<L_0+E+\tau,\quad |\varrho|<h\},\\
D_0&=\{|\theta|<L_0+3E+2\tau,\quad |\varrho|<3h\},
\end{aligned}
\qquad
\Gamma_+=\partial D_+,\quad \Gamma_0=\partial D_0.
\tag{9}
$$

All four sides are retained, with positive complex orientation. As in the terminal construction,

$$
t^{-1}\overline D_+,\quad
u^{-1}\overline D_+,\quad
tu\,\overline D_+\Subset D_0.
\tag{10}
$$

The two new free-slot paths introduce no additional provider into this enlargement. A central free roof at \(+6h\) puts its forward positive poles outside \(D_+\). A positive free roof at \(-6h\) puts its inverse central poles below \(D_0\). The corresponding wheel images are separated as well.

The endpoint connectors have fixed angular margins. A central connector has angular deviation \(W_0\), whereas the inverse and wheel images of \(D_+\) have deviation at most \(L_0+3E+\tau\). A positive connector has deviation \(W_+\), whereas the scalar and wheel images of \(D_0\) have deviation at most \(L_0+5E+2\tau\). The differences in (5) leave a fixed multiple of \(\tau\).

For a central connector and a positive connector, the same-sign endpoint angular separation from a scalar or wheel wall is at least a fixed multiple of \(\tau\), because \(W_+-W_0=2E+3\tau\). Opposite-sign endpoints have the larger sum of the two widths. If either point is on its roof, the radial gap from the other completed path supplies the fixed clearance instead. Same-phase connector pairs retain the heavy scalar phase gap.

Consequently the exact joint identity is

$$
\boxed{
\begin{aligned}
&\left\langle
\rho^m I_X^j\alpha_0^{l_0}\alpha_+^{l_+},\Omega
\right\rangle\\
&\qquad=
\left\langle
\Gamma_+^m\Gamma_0^j
\widetilde\alpha_{0,+6h}^{\,l_0}
\widetilde\alpha_{+,-6h}^{\,l_+},\Omega
\right\rangle.
\end{aligned}}
\tag{11}
$$

The density and the coefficient (6) are unchanged. Every true light scalar wall on the final product boundary has clearance \(c\beta\); the wheel walls needed by the signed-core interface have the same clearance. No \(D\delta\) chain of radial increments is used. The fixed choice of \(h/\beta\) can be made small enough that every displayed point stays inside the original source tube.

The far positive slots in (11) number \(m+l_+\). The \(l_0\) central slots are not thereby forced far. Thus the geometry does not justify an action proportional to \(m+j+l_0+l_+\) without a further positive-fraction hypothesis or a separate signed absorption argument.

## Actual upper negative pool

There is a useful exact cancellation before analyzing a negative free arc. First take the generic positive and old central captures using the legal fixed narrow contours. Write

$$
E_i\subseteq\{t,u\},\qquad
J_i\subseteq E_i,\qquad
m=\sum_i|E_i|,\quad j=\sum_i|J_i|,
\quad
b=\#\{i:E_i=\{t,u\}\}.
\tag{12}
$$

The physical captured alphabets are

$$
X_E=\{s v_i:s\in E_i\},\qquad
Y_J=\{(s/o(s))v_i:s\in J_i\},
\qquad o(t)=u,\quad o(u)=t.
\tag{13}
$$

For a new negative-phase variable \(z\), the seed-dependent factor is exactly

$$
\prod_i Q(z/v_i)
\prod_{x\in X_E}Q(z/x)
\prod_{y\in Y_J}Q(z/y).
\tag{14}
$$

Its upper negative poles, at logarithmic radius \(2\delta\), are the complete multiset

$$
\boxed{
\mathcal U_{E,J}
=
\{s^2v_i:s\in E_i\setminus J_i\}
\ \cup\
\{tu\,v_i:E_i=\{t,u\}\}.
}
\tag{15}
$$

For generic nodes they are simple, and their total degree is

$$
\boxed{K=m+b-j.}
\tag{16}
$$

Here is the full zero count. At \(z=s^2v_i\), the positive child \(s v_i\) supplies one pole. If its wrong-color return \((s/o(s))v_i\) was captured, that central slot supplies the wheel zero \(z=tu(s/o(s))v_i=s^2v_i\), canceling the pole. At \(z=tu\,v_i\), there are \(|E_i|\) positive-child poles and one original-root wheel zero. A single positive child therefore leaves no pole there, while a positive fork leaves one. Central returns cancel the pure \(t^2\) and \(u^2\) nodes, rather than this shared mixed node.

In particular, at \(j=m\), the surviving upper pool has exactly one candidate per positive fork. It is empty when no original root carries both positive colors. Thus a blanket assertion that every negative component has an unavoidable old upper provider is false.

This statement concerns the complete factor (14). Other generic root alphabets do not alter its local order; accidental coincidences can reduce or merge candidates. The residue identity is first proved generically and then continued as the original grouped current. It does not license taking separate limits of singular provider activities.

## Completed outward negative current

Suppose first that all remaining free slots are in the negative phase. Choose their angular endpoints outside the entire cloud (15), with a fixed margin, and move their arcs from \(p\) outward to logarithmic radius \(H_-\asymp\beta\). Let \(\widetilde\alpha_-\) be the roof plus both endpoint connectors as in (7), and let \(O_{E,J}\) be the positively oriented complete pole contour around (15).

No negative-to-negative scalar pole occurs in the common phase domain. Original-root and central-slot inverse poles lie at radius \(-\delta\), below the initial path. The only intervening poles are (15). Therefore the exact normalized identity is

$$
\boxed{
\frac1{l!}\langle\alpha_-^l,\Omega_{E,J}\rangle
=
\sum_{a=0}^{\min(l,K)}
\frac{(-1)^a}{a!(l-a)!}
\left\langle
O_{E,J}^{\,a}\,
\widetilde\alpha_-^{\,l-a},
\Omega_{E,J}
\right\rangle.
}
\tag{17}
$$

The source \(\Omega_{E,J}\) is the original full source after the already specified captures, with every remaining mutual pair factor. The bound \(a\le K\) follows from the actual negative-pair double zero at a repeated generic node. The complete-contour identity supplies the continuation at confluence. In the saturated, no-fork case \(j=m,b=0\), (17) has no residue correction.

There is a necessary qualification when other free positive slots remain. If they are held on their original \(p\)-arcs while the negative arc moves, the pool must also contain

$$
\{t z_+,u z_+:z_+\text{ is a remaining positive free slot}\},
\tag{18}
$$

at radius \(2\delta-\epsilon\). These nodes are not anchored at original-root zeros. A generic positive free provider can support both inverse colors in the corresponding reversed operation, with nonzero fork coefficient \(R_tR_uQ(t/u)\). There is no automatic one-child cancellation. With \(l_+\) such providers, the generic upper-pool degree is at most \(K+2l_+\), before further cancellations.

Remaining central free slots held on their initial \(p\)-arcs have negative inverse nodes at radius \(-\epsilon\), below this outward sweep. If those central slots have already been moved, or if another captured seed is present, its actual new providers must be added. Equation (17) is not asserted for such a changed pool.

The extra nodes (18) explain why the disappearance of the old pool at \(j=m,b=0\) is not a global deletion of free-pair tubes. Their complete incidence must be retained when different free phases are moved jointly. The alternative inward recursion records all lower provider layers without making that deletion.

## Trace and scope

Every deformation above acts only on auxiliary coordinates. The original affine trace, original Fourier character, original-root endpoint faces, and old source parameters are unchanged. Restricting an original root to one of its faces commutes with the pointwise auxiliary identities. When auxiliary angular components are reassembled, common connector faces cancel for the same full density; no face is dropped before that reassembly.

Equation (11) is the exact fixed-width geometry for the central-positive free component. Equations (15)–(18) identify the genuine upper negative pool and its completed outward correction, including the cases where old providers cancel. They do not bound general captured multilayer currents or identify the full residual projector with the terminal block.
