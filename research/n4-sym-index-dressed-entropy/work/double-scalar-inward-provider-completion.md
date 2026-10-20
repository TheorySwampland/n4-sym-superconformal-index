# Inward provider completion

Date: 2026-10-20. The root-only nonterminal current \(\rho_X^m I_X(Y)^j p_Z^l\) has an exact finite inward reduction. Its first wall merges new central captures into the old inverse pool. The next wall has actual pole degree \(2r-m+2j\), including the shared square that survives one wheel zero. Subsequent walls are supplied only by the most recently captured negative layer. Every nonempty step consumes free labels. A step with no capture clears the remaining common-circle block for motion to a fixed broad inward radius.

This gives captured-layer periods coupled to a genuinely broad remaining circle, with exponentially bounded coefficient mass and the original factorials. It is not a norm estimate for the captured-layer periods. All pair kernels, original marks, source values, and completed face currents remain present.

The starting two-layer current and its central capacity are [base central inverse](double-scalar-base-central-inverse.md). The already controlled two-layer terminal component is [terminal inverse signed bound](double-scalar-terminal-inverse-signed-bound.md).

## Initial nonterminal current

Let \(V=(v_1,\ldots,v_r)\), \(|v_i|=1\), be the original scalar seed, and use

$$
Q(z)=
\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}
{(1-tz)(1-uz)(1-t/z)(1-u/z)},
\qquad
R_s=\operatorname*{Res}_{z=s}Q(z)\frac{dz}{z}.
\tag{1}
$$

The inverse scalar residue is \(-R_s\). Assume

$$
|t|=|u|=e^\delta,\qquad
0<\epsilon<\delta/2,\qquad
p=C_{\delta-\epsilon},\qquad
b=C_{-\delta/2},
\tag{2}
$$

where \(C_a\) is the positive circle of logarithmic radius \(a\). Scalar phases are unrestricted by the radial construction.

Let \(X\) be the \(m\) positive primitive slots, \(Y\) the \(j\) central inverse slots, and \(Z\) the \(l\) remaining common-circle slots. The complete positive primitive \(\rho\) encloses all \(t v_i,u v_i\). For fixed \(X\), the complete central pool is

$$
I_X=\text{positive loops around }
\{x_a/t,x_a/u:1\le a\le m\}.
\tag{3}
$$

Set \(k=m+j+l\), and write the full density as

$$
\Omega_k(U;V)
=
\prod_{a<c}Q(u_a/u_c)
\prod_{a,i}Q(u_a/v_i)
F(V;U)\,d\mu(U),
\qquad
d\mu(z)=\frac{dz}{2\pi iz}.
\tag{4}
$$

The source is symmetric in the auxiliary labels and holomorphic on the deformations below. It may be Banach-valued. It retains the original regular physical source and any supplied signed-core operation. The original-root kernel, raw Fourier factor, and old marked-prefactor currents remain external parameters.

Define the normalized operation

$$
\mathcal N_{m,j,l}(C)[F]
=
\frac1{m!j!l!}
\left\langle
\rho_X^m I_X(Y)^j C_Z^l,\Omega_k
\right\rangle.
\tag{5}
$$

The original two-layer identity supplies an additional coefficient \((-1)^j\) when (5) is used there. The identities in this note concern (5) itself; that external sign is retained.

The fixed scalar seed in this theorem consists only of \(V\). A previously captured extra seed can supply poles on any displayed sweep. It must be included in the pool inventory before extending the theorem.

## Central inward wall

Choose a narrow fixed central annulus

$$
\Gamma_0=C_{h_0}-C_{-h_0},
\qquad
0<h_0<\frac14\min(\epsilon,\delta).
\tag{6}
$$

Take the positive primitive loops sufficiently thin that \(I_X\) is represented by \(\Gamma_0\). All central-to-central scalar walls lie outside this annulus. In particular, the images of a \(Y\)-boundary point have levels \(\pm\delta\pm h_0\), outside the entire sweep from \(p\) to \(b\).

Moving the remaining common \(p\)-circle inward crosses only the central pool (3). The exact normalized identity is

$$
\boxed{
\mathcal N_{m,j,l}(p)[F]
=
\sum_{a=0}^{\min(l,m-j)}
\binom{j+a}{a}\,
\mathcal N_{m,j+a,l-a}(b)[F].
}
\tag{7}
$$

For \(j>m\), the initial current is already zero. For \(j\le m\), the identity before applying capacity has \(0\le a\le l\).

To prove (7), first cross a small common slab about level zero. Within the slab no free-to-free scalar wall occurs, so the circle relation is \(p=b+I_X\) at the completed product-current level. The full factors involving the old \(Y\)-slots remain holomorphic across this slab. Expanding gives

$$
\frac{I_X^j p^l}{j!l!}
=
\sum_{a=0}^l
\frac{I_X^{j+a}b^{l-a}}{j!a!(l-a)!}
=
\sum_{a=0}^l
\binom{j+a}{a}
\frac{I_X^{j+a}b^{l-a}}{(j+a)!(l-a)!}.
\tag{8}
$$

The actual central capacity \(j+a\le m\) removes the other terms. All inverse-residue signs are inside the positively oriented \(I_X\); there is no additional alternating sign in (7).

The common-circle motion is essential. A long sequential motion of one remaining variable at a time can cross mutual scalar tubes. Equation (8) is justified in the local common slab, followed by common-circle deformations through clear regions; it does not delete those tubes from a sequential deformation.

In particular,

$$
\boxed{
\mathcal N_{m,m,l}(p)=\mathcal N_{m,m,l}(b).
}
\tag{9}
$$

Saturation of the central pool clears this first inward return wall even when free labels remain.

## First negative pool

Fix a term of (7), rename its central count \(j\), and let \(n\) free labels remain on \(b\). Put

$$
q_1=C_{-\delta-\epsilon}.
\tag{10}
$$

The complete pool crossed from \(b\) to \(q_1\) is

$$
A_1(V,Y)
=\text{positive loops around }
\{v_i/t,v_i/u,\ y_b/t,y_b/u\}.
\tag{11}
$$

There is no positive-\(X\) pole on this wall. Its inverse images are near level zero, above \(b\), and its forward images are near \(2\delta\).

Choose \(h_1\) with \(h_0<h_1<\epsilon/4\). Then (11) has the fixed realization

$$
\Gamma_1=C_{-\delta+h_1}-C_{-\delta-h_1}.
\tag{12}
$$

It encloses all inverse images of \(V\) and \(Y\). For \(W_1\in\Gamma_1\), the possible central pole \(y=sW_1\) has radial level \(\pm h_1\), outside the old boundary at \(\pm h_0\). Thus positive and central residues can be evaluated first without changing the joint period. All new negative variables still interact with every old slot.

The exact next-wall identity is

$$
\boxed{
\frac1{n!}
\left\langle b^n,\Omega\right\rangle
=
\sum_{a=0}^n
\frac1{a!(n-a)!}
\left\langle
A_1(V,Y)^a q_1^{n-a},\Omega
\right\rangle.
}
\tag{13}
$$

This is outer circle equal to inner circle plus the complete pole current. The coefficients are positive; the residues in \(A_1\) carry their actual inverse signs.

The actual capacity of (11), after the positive and central operations, is

$$
\boxed{a\le 2r-m+2j.}
\tag{14}
$$

For its proof, take generic positive captures \(E_i\subseteq\{t,u\}\), with total size \(m\). The surviving central candidates are
\((s/o(s))v_i\), one for each \((i,s)\in E\), where \(o(t)=u\) and \(o(u)=t\). Let \(J\subseteq E\) be the chosen central subset, \(|J|=j\).

At an original negative node \(w=v_i/s\), the complete local pole order is

$$
1
-\mathbf 1_{\{(i,o(s))\in E\}}
+\mathbf 1_{\{(i,o(s))\in J\}}.
\tag{15}
$$

The first term is the original-root inverse pole. The second is the wheel zero supplied by the opposite positive child. The third is the inverse pole supplied by that child's selected central return. Since \(J\subseteq E\), the order in (15) is either zero or one.

Each selected central return also supplies one new candidate

$$
w=\frac{s}{o(s)^2}v_i.
\tag{16}
$$

Consequently the negative pool at root \(i\) has total generic degree

$$
2-|E_i|+2|J_i|,
\qquad
\sum_i\bigl(2-|E_i|+2|J_i|\bigr)
=2r-m+2j.
\tag{17}
$$

Generic nodes are simple, and the full negative-pair double zero kills repeated choices. This proves (14). Extra numerator cancellations can only lower the capacity. The complete-current continuation extends the vanishing through collisions without estimating individual confluent residues.

The shared square is explicit in (15): if \(x=s v_i\) and \(y=(s/o(s))v_i\), then \(w=v_i/o(s)\) receives two poles and one wheel zero. It remains a simple pole. Discarding the wrong-color inverse image of \(Y\) would incorrectly remove this contribution.

## Layered provider recursion

The first negative wall can be iterated while keeping the entire coupled period. Choose narrow widths

$$
0<h_0<h_1<\cdots<h_{l+1}<\epsilon/4,
\tag{18}
$$

and set, for \(d\ge1\),

$$
q_d=C_{-d\delta-\epsilon},
\qquad
\Gamma_d=C_{-d\delta+h_d}-C_{-d\delta-h_d}.
\tag{19}
$$

The positive primitive loops are thinner than \(h_0/4\). Adjacent captured layers have distinct boundary widths, so their full scalar product boundary is clear. The widths may depend on \(l\); no norm is obtained by estimating their small separations.

If \(W_{d-1}\) is the nonempty layer captured at the preceding step, the only new wall pool for \(d\ge2\) is

$$
A_d(W_{d-1})
=\text{positive loops around }
\{w/t,w/u:w\in W_{d-1}\},
\tag{20}
$$

represented by \(\Gamma_d\). Earlier layers have their inverse images above this wall. Their forward images are also above it. Original-root, positive-\(X\), and central-\(Y\) poles have already been passed. Nevertheless, every interaction with those older slots remains in the integrand and can cancel or merge nodes of (20).

For \(n\) remaining free labels,

$$
\boxed{
\frac1{n!}
\left\langle q_{d-1}^n,\Omega\right\rangle
=
\sum_{a=0}^n
\frac1{a!(n-a)!}
\left\langle A_d^a q_d^{n-a},\Omega\right\rangle,
\qquad d\ge2.
}
\tag{21}
$$

The first step is (13). Each wall can be crossed inside a common slab of width less than \(\delta/2\), while the scalar images of a newly captured variable lie outside that slab. This supplies the same product-current justification as for (7).

For \(a_{d-1}\) providers in the previous layer, the generic raw capacity is

$$
a_d\le 2a_{d-1},\qquad d\ge2.
\tag{22}
$$

It follows by the complete simple-node count and the pair double zero, then by grouped continuation. The full older kernel can improve (22); it is not removed to obtain a matching rule. In particular, coincident children with a surviving shared-square pole remain in the current.

Every nonempty choice \(a_d>0\) removes \(a_d\) free labels. Therefore at most \(n\le l\) nonempty layers can occur.

## Broad remaining circle

The \(a=0\) term at a wall has a stronger endpoint property than a formal shell difference. There is no newly captured deepest layer. The new circle \(q_d\) is then below every first-layer scalar image of every existing seed slot.

Indeed, before wall \(d\), the deepest existing layer is at level \(-(d-1)\delta\), with width \(h_{d-1}\). Its lowest inverse image is at \(-d\delta-h_{d-1}\), above \(q_d\) because \(h_{d-1}<\epsilon\). All other seed images lie higher. For \(d=1\), the deepest seed is the central group together with the original roots.

It follows that the remaining free common circle can move inward to a fixed broad radius without any further capture. For example, let the available logarithmic source width be \(a>0\), and assume

$$
(l+3)\delta+\epsilon<a/8.
\tag{23}
$$

The choice

$$
R=C_{-a/2}
\tag{24}
$$

lies below all seed images. The remaining equal-radius variables move together, so their mutual ratios stay on the unit circle. On a logarithmic neighborhood of \(R\) of half-width \(a/8\), all seed-to-free scalar denominators have a fixed radial margin of order \(a\).

Thus the remaining free block is an actual complete signed-circle functional, with its full mutual \(Q\)-kernel and its original factorial. The other factors form a holomorphic insertion on that fixed neighborhood. The equal-radius functional input in [annular signed block](double-scalar-annular-signed-block.md) may be applied in its proper Banach source norm. This does not estimate the separate captured-layer period or establish the required physical signed-core source bound for it.

If all free labels have been captured, no remaining circle is present and the branch stops immediately.

## Finite completed expression and coefficient

After the initial choice \(a\) in (7), put

$$
j'=j+a,\qquad n=l-a.
\tag{25}
$$

A final branch is specified by an ordered composition
\((a_1,\ldots,a_d)\) of some \(c\le n\), with every \(a_\nu\ge1\), or by the empty composition when \(c=0\). Its captured-layer factor is

$$
\rho_X^m I_X(Y)^{j'}
\prod_{\nu=1}^d A_{\nu,W_\nu}^{a_\nu},
\tag{26}
$$

where the subscript \(W_\nu\) denotes the integration labels, \(A_1\) depends on \((V,Y)\) as in (11), and each later \(A_\nu\) depends on \(W_{\nu-1}\) as in (20). All these symbols retain their provider dependence and full joint kernel.

If \(c<n\), the branch ends with the zero-capture choice at wall \(d+1\), followed by the broad free circle \(R^{n-c}\). If \(c=n\), every free label has been captured. The exact coefficient, including all normalizations but excluding the old external coefficient \((-1)^j\), is

$$
\boxed{
\binom{j+a}{a}
\frac1{m!\,j'!\,a_1!\cdots a_d!\,(n-c)!}.
}
\tag{27}
$$

The \((n-c)!\) factor is omitted only in notation when \(n-c=0\), since \(0!=1\). Equation (27) follows directly by repeated use of (13) and (21); no extra assignment factorial is introduced.

For fixed \(n\), the number of compositions of all \(0\le c\le n\), including the empty one, is

$$
1+\sum_{c=1}^n2^{c-1}=2^n.
\tag{28}
$$

View each branch as a contour operator normalized by its own displayed factorials. The total scalar coefficient mass after the initial central merging is bounded by

$$
\begin{aligned}
\sum_{a=0}^{\min(l,m-j)}
\binom{j+a}{a}\,2^{l-a}
&\le
2^l\sum_{a\ge0}\binom{j+a}{a}2^{-a}\\
&=2^{j+l+1}.
\end{aligned}
\tag{29}
$$

Capacity restrictions (14) and (22) can only reduce this count. This is exponential coefficient growth, not a bound for the norms of the contour operators.

## Preserved current and remaining norm

The reduction preserves the original physical slots and full source at every stage. A captured negative or central slot remains auxiliary. It is not added to the original Fourier trace, and no original-root coordinate is moved. Old marked prefactors, original-root endpoint faces, and external source parameters are carried through unchanged.

The annular boundaries and their provider-dependent versions represent complete closed auxiliary currents. If one works with phase subdivisions, the transition and endpoint faces needed to reconstruct those currents must accompany every deformation. The formulas do not replace a clipped pool by the whole displayed pool without its face completion.

The new output is a finite reduction to coupled captured-layer periods and a truly cleared broad common-circle block. It includes arbitrary \(l\), actual successive provider pools, their basic capacity bounds, and all shared-square branches. The norm of the general captured-layer period is still required. It does not follow from the exponential coefficient count or from the signed estimate for the remaining circle.
