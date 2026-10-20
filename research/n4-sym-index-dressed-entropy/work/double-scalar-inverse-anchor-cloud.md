# Inverse-anchor cloud

Date: 2026-10-20. Summing one inverse auxiliary over every original-root anchor removes its anchor-collision divisors exactly, with the unchanged physical source. For the actual three-root star this is a six-node inverse cloud. With a guarded negative contour and a common positive contour, the cloud is an ordinary contour period, so simultaneous root collisions and scalar-colour confluence are taken inside that period. The original-root Fourier trace is unchanged. The algebra does not construct the contour domains or establish their uniform norm; those geometric conditions are explicit hypotheses below. The deduction awaits independent review.

The positive-assignment completion for the three-axis star is in [double-scalar-three-axis-star.md](double-scalar-three-axis-star.md). Its twelve-term calculation fixes one inverse anchor. The present calculation completes the inverse anchor as well, for the regular positive-contour term.

## Full inverse source

Let the marked original roots be

$$
V=(v_1,\ldots,v_n),
\tag{1}
$$

and let \(X=(x_1,\ldots,x_m)\) be positive auxiliary variables retained on a common contour \(\Gamma_+\). For the star, \(n=3\) and \(m=2\). There is one inverse auxiliary \(q\). Use the full interaction

$$
Q(Z)=
\frac{(1-Z)(1-Z^{-1})(1-tuZ)(1-tu/Z)}
{(1-tZ)(1-uZ)(1-t/Z)(1-u/Z)},
\tag{2}
$$

and

$$
R_b=\operatorname*{Res}_{Z=b}Q(Z)\frac{dZ}{Z},
\qquad b\in\{t,u\}.
\tag{3}
$$

Since \(Q(Z)=Q(Z^{-1})\), its inverse scalar residue is

$$
\operatorname*{Res}_{Z=b^{-1}}Q(Z)\frac{dZ}{Z}=-R_b.
\tag{4}
$$

Separate only the factors independent of \(q\):

$$
P(V,X)=
\prod_{i<j}Q(v_i/v_j)
\prod_{a<c}Q(x_a/x_c)
\prod_{i,a}Q(x_a/v_i).
\tag{5}
$$

Keep all remaining source dependence in

$$
H(q;V,X)=
\prod_{a=1}^{m}Q(q/x_a)\,
F(V,q,X;\mathcal X).
\tag{6}
$$

Here \(F\) is the original physical source, including all other slots, fields and collective factors \(\mathcal X\). Nothing in the cancellation below replaces it by a smaller-rank source or assumes that it factors across roots. The \(q\)-dependent integrand is exactly

$$
G(q;V,X)=
\prod_{i=1}^{n}Q(q/v_i)\,H(q;V,X).
\tag{7}
$$

If \(v_i=e^{2\pi iy_i}\), the raw Fourier phase remains

$$
e^{-i\ell\sum_i y_i}.
\tag{8}
$$

The inverse and positive auxiliaries do not enter that trace.

## Complete inverse-anchor sum

At generic parameters, the residue at \(q=v_i/b\) is

$$
-R_b
\prod_{j\ne i}Q\!\left(\frac{v_i}{bv_j}\right)
H(v_i/b;V,X).
\tag{9}
$$

Thus the completed inverse cloud is

$$
\boxed{
S_-(V;X)=
-\sum_{i=1}^{n}\sum_{b=t,u}
R_b
\prod_{j\ne i}Q\!\left(\frac{v_i}{bv_j}\right)
H(v_i/b;V,X).
}
\tag{10}
$$

Every anchor has the same inherited coefficient. A Weyl factor, orientation factor or sector normalization common to this residue sum multiplies (10) unchanged. An arbitrary weighted collection of anchor histories need not have the cancellation below.

For two roots \(v,r\), with \(U=v/r\), equation (10) reads

$$
\boxed{
S_-^{(2)}=
-\sum_{b=t,u}R_b
\left[
Q(U/b)H(v/b;v,r,X)
+
Q(1/(bU))H(r/b;v,r,X)
\right].
}
\tag{11}
$$

The three-root star has the same expression with the third root included in the product in (10), and its own two inverse-anchor terms. In particular, retaining only the original middle-root inverse attachment would not give the cloud (10).

## Exact collision sign

Fix two root indices \(i\ne j\), set \(U=v_i/v_j\), and consider the collision

$$
U=\frac bc,
\qquad
q_*=\frac{v_i}{b}=\frac{v_j}{c},
\qquad b,c\in\{t,u\}.
\tag{12}
$$

Initially keep every other pole distinct. In the term anchored at \((i,b)\), the remaining interaction with root \(j\) is

$$
Q(U/b).
\tag{13}
$$

Its logarithmic \(U\)-residue is \(-R_c\), because its argument reaches \(1/c\). Multiplying by the captured inverse residue \(-R_b\) gives

$$
(-R_b)(-R_c)=+R_bR_c.
\tag{14}
$$

In the term anchored at \((j,c)\), the corresponding factor is

$$
Q(1/(cU)).
\tag{15}
$$

Its argument reaches \(1/b\), but is inverse in \(U\), so its logarithmic \(U\)-residue is \(+R_b\). Its coefficient is consequently

$$
(-R_c)(+R_b)=-R_bR_c.
\tag{16}
$$

The remaining multiplier is identical in the two terms:

$$
\mathcal H_*=
\prod_{k\ne i,j}Q(q_*/v_k)\,
H(q_*;V,X).
\tag{17}
$$

Therefore

$$
\boxed{
\operatorname*{Res}_{U=b/c}
\left[
\text{term }(i,b)+\text{term }(j,c)
\right]\frac{dU}{U}=0.
}
\tag{18}
$$

In particular, the divisors \(v_i/v_j=u/t\) and \(v_i/v_j=t/u\) cancel. The same argument covers equal-colour anchor collisions \(v_i=v_j\); it does not rely on first using the original-root zero in \(P(V,X)\).

The sources match because \(q\) is evaluated at the same physical point \(q_*\), with every original root and every positive auxiliary still present. No permutation or symmetry of the original-root arguments is needed for this match. The cancellation holds pointwise for \(X\) on its positive contour, and hence survives its integration.

At generic parameters the indicated anchor divisors are simple. Their zero residues make them removable. At multiple intersections, pairwise residue cancellation alone is not used as an extension theorem; the common contour gives the joint continuation.

## Common-contour identity

Assume a negative domain \(D_-\) has boundary \(\Gamma_-\) enclosing precisely the inverse-root cloud

$$
K_-=\{v_i/t,v_i/u:1\le i\le n\}
\tag{19}
$$

among the \(q\)-poles of (7). In particular, its boundary avoids every pole, and the poles \(q=tx_a,ux_a\) generated by positive auxiliaries on \(\Gamma_+\) lie outside \(D_-\). The other scalar images of original roots and positive auxiliaries are also excluded. These are conditions on the chosen contour pair; they are not consequences of the residue algebra.

Then

$$
\boxed{
S_-(V;X)=
\int_{\Gamma_-}
G(q;V,X)\frac{dq}{2\pi iq}.
}
\tag{20}
$$

With the original positive normalization, the regular local contribution is

$$
\boxed{
\frac{e^{-i\ell\sum_i y_i}}{m!}
\int_{\Gamma_+^m}
P(V,X)
\left[
\int_{\Gamma_-}
G(q;V,X)\frac{dq}{2\pi iq}
\right]
\prod_{a=1}^{m}\frac{dx_a}{2\pi ix_a}.
}
\tag{21}
$$

The compact contours and their mutual clearance permit either integration order. Equation (21) retains the complete original source and the original-root trace. No inverse-node contribution acquires an auxiliary Fourier weight.

One sufficient geometric design is an inner negative cloud domain and a positive domain containing both the forward-root cloud and the images \(D_-/t,D_-/u\) with a margin. A point \(x\in\partial D_+\) then has \(tx,ux\notin D_-\). Establishing all required margins, the permitted deformations, and their dependence on the physical sector is separate from (20).

On such fixed guarded contours, all inverse-anchor collisions and the scalar limit \(t=u\) occur inside the contour. The period is holomorphic in those parameters as long as no boundary pole is crossed. In particular, the individual colour poles of \(R_t,R_u\) are never estimated separately.

For an explicit finite-jet form, put

$$
D(q)=\prod_{i=1}^{n}(q-v_i/t)(q-v_i/u),
\qquad
A(q)=\frac{D(q)}q\,G(q).
\tag{22}
$$

Under the same guards, \(A\) is holomorphic in the negative domain. For distinct nodes,

$$
S_-=
\sum_{\zeta\in K_-}\frac{A(\zeta)}{D'(\zeta)}
=[v_1/t,v_1/u,\ldots,v_n/t,v_n/u]\,A.
\tag{23}
$$

Repeated-node divided differences give its confluent continuation. For the star this is a six-node divided difference, with normalized derivatives through order five if all nodes merge. The contour representation, rather than a coefficient-by-coefficient expansion of those derivatives, supplies the appropriate source norm.

The original pair factor \(\prod_{i<j}Q(v_i/v_j)\) remains outside the guarded auxiliary period. Hence the period restores the original quadratic root zeros at \(v_i=v_j\), away from other unguarded divisor crossings. It does not create an inverse-anchor pole there.

## Outgoing inverse captures on a wider contour

The guarded construction above excludes these captures. Their signs explain what must be retained if a wider negative contour is used instead.

For a positive auxiliary \(x_a\), an outgoing inverse pole is

$$
q=b x_a,\qquad b\in\{t,u\}.
\tag{24}
$$

Its logarithmic \(q\)-residue is \(+R_b\), in contrast to the inverse-root residue \(-R_b\). If \(x_a\) subsequently takes the root-positive node \(x_a=c v_i\), the remaining original-root factor is

$$
Q(q/v_i)=Q(bc).
\tag{25}
$$

For \(b\ne c\), this is \(Q(tu)=0\). Provided the other divisors are distinct, the mixed chain therefore vanishes; the result extends meromorphically. For \(b=c\), the surviving raw-to-positive-to-inverse chain has coefficient

$$
R_b^2Q(b^2)
\tag{26}
$$

before the remaining interactions and source are included.

There is a different capacity statement when \(q=b x_a\) has not been anchored to an original root. Another positive auxiliary can take

$$
x_d=q/c.
\tag{27}
$$

If \(c=b\), it repeats \(x_a\), and the positive-pair double zero kills the capture. If \(c\ne b\), the two positive nodes are distinct and the pair factor is \(Q(b/c)\), which is generically nonzero. An isolated outgoing history can therefore have two distinct positive nodes \(q/t,q/u\), with the second-capture coefficient

$$
-R_bR_cQ(b/c).
\tag{28}
$$

Three captures would repeat one of those two simple nodes and vanish. This is a capacity-two statement for an unanchored outgoing \(q\). The capacity-one rule for an inverse auxiliary already attached to an original root uses the additional wheel factor (25) and cannot be applied to the unanchored history.

If the entire outgoing \(q\)-cloud is summed over all positive anchors, its own anchor-collision divisors cancel as well. At

$$
U=x_a/x_d=c/b,
\qquad
q_*=b x_a=c x_d,
\tag{29}
$$

the term \(q=b x_a\) has a remaining factor \(Q(bU)\), whose logarithmic \(U\)-residue is \(+R_c\); its total coefficient is \(+R_bR_c\). The term \(q=c x_d\) has \(Q(c/U)\), with residue \(-R_b\), and total coefficient \(-R_bR_c\). All other factors and the full source agree at \(q_*\). Thus the apparent second-capture pole of one outgoing history is not a pole of the completed outgoing-anchor sum.

This observation does not identify a wider-contour current with the guarded period (21): every crossed outgoing cycle and its endpoint incidence must still be supplied. The inner negative construction avoids this additional reassembly.

## Scope

The inverse-cloud algebra proves exact source-preserving cancellation of the anchor divisors for two or three original roots, with the signs (14) and (16). Under a guarded pair of contours it identifies the completed cloud with the ordinary mixed period (21), including simultaneous collisions and colour confluence.

The result requires a common coefficient for the inverse anchors, a common physical source, and contour guards that exclude additional \(q\)-poles. It does not by itself prove that a proposed sector decomposition supplies those conditions, bound the full affine boundary incidence, or justify the final Fourier reconstruction. Those are geometric and sector-level tasks; none is replaced by an estimate of separate inverse-anchor residues.
