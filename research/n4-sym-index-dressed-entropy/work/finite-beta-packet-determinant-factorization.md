# Exact determinant factorization on a continuous packet curve

Date: 2026-10-20. Every nonzero Fourier block of an actual three-packet Bethe family has the same exact dependence on the continuous fiber value:

$$
\boxed{
\det M_s(\lambda)=c_sF(\lambda),\qquad
F(\lambda)=\frac{(\lambda+1)^2}{\lambda},\qquad
c_s=\frac14\det M_s(1).
}
\tag{1}
$$

This holds for both the horizontal and vertical families, before taking a large-rank limit. In particular, it includes horizontal ranks divisible by five, where a naive small-nome multiplier limit is constant. The result uses the actual balanced degree-three multiplier and the full Bethe derivative. It is not a statement about a truncated scalar model.

Consequently the product of the \(k-1\) nonzero blocks is \(C_\perp F^{k-1}\). The actual packet source is \(K F^k\), so its quotient by the transverse determinant restricts to a constant times \(F\), exactly on the complete meromorphic ordered-fiber curve. A nonzero \(C_\perp\) excludes further transverse determinant zeros away from \(\lambda=-1\). The collision at \(\lambda=-1\), the resolved source at \(\lambda=0,\infty\), the first normal jet, and the compact proper trace still require their own treatment. The new deductions below await independent review.

## Common packet setup

Use the full pair multiplier

$$
R(x)=-x\frac{\theta(a^2x;p)}{\theta(a^2/x;p)}
\left[\frac{\theta((p/a)x;p)}
{\theta((p/a)/x;p)}\right]^2,
\qquad
D(x)=x\partial_x\log R(x).
\tag{2}
$$

It is elliptic on \(E_p=\mathbb C^*/p^{\mathbb Z}\), and

$$
R(x^{-1})=R(x)^{-1},\qquad
D(px)=D(x^{-1})=D(x).
\tag{3}
$$

Let \(H=\langle h\rangle\) be a cyclic subgroup of order \(k\), with \(h^k\in p^{\mathbb Z}\). The two physical choices are

$$
h=e^{2\pi i/k}
\quad\text{or}\quad
h=p^{1/k}.
\tag{4}
$$

Define the quotient multiplier

$$
R_H(x)=\prod_{\ell=0}^{k-1}R(xh^\ell).
\tag{5}
$$

Assume the four divisor classes \(a,a^{-2},a^{-1},a^2\) are distinct on \(E_p/H\). Then

$$
(R_H)=2[a]+[a^{-2}]-2[a^{-1}]-[a^2],
\qquad R_H(1)=-1.
\tag{6}
$$

Thus \(R_H\) is a degree-three elliptic map on the quotient. This hypothesis holds for the actual balanced regulator at \(N=3k\). For the horizontal subgroup, a nonzero power of \(a\) with bounded exponent cannot belong to \(H\), because \(|a|<1\) whereas \(|h|=1\). For the vertical subgroup, \(a^r=h^\ell\) would imply \(\ell=r/(18k)\), which is not integral for \(0<|r|\le6\).

The three packets are

$$
z_{b,\ell}=q_bh^\ell,\qquad 1\le b\le3,\quad0\le\ell<k.
\tag{7}
$$

Their Bethe equations reduce exactly to the three-particle equations for \(R_H\). On the continuous branch the oriented center ratios form a complete fiber:

$$
r_1=q_1/q_2,\qquad r_2=q_2/q_3,\qquad r_3=q_3/q_1,
$$
$$
R_H(r_1)=R_H(r_2)=R_H(r_3)=\lambda,\qquad
r_1r_2r_3=1
\quad\text{on }E_p/H.
\tag{8}
$$

All statements below concern this actual ordered-fiber curve and its meromorphic normalization. A labeling and a choice of lifts are local coordinates for the calculation, rather than additional global assumptions.

## Full Fourier block

Put \(\omega=e^{2\pi i/k}\), and define

$$
F_s(x)=\sum_{\ell=0}^{k-1}
D(xh^\ell)\omega^{-s\ell},
\qquad
U_s=F_0(1)-F_s(1).
\tag{9}
$$

The logarithmic Bethe Laplacian on the packet mode
\(u_{b,\ell}=\omega^{s\ell}v_b\) is the full block

$$
(M_s)_{bb}=U_s+\sum_{c\ne b}F_0(q_b/q_c),
\qquad
(M_s)_{bc}=-F_s(q_b/q_c)\quad(b\ne c).
\tag{10}
$$

The normalization here includes all \(k\)-particle sums. Thus the vertical block called \(mM_s\) in [the soft-spectrum calculation](finite-beta-vertical-packet-soft-spectrum.md), with \(m=k\), is the \(M_s\) of (10). There is no factor of \(k\) omitted in (1).

The zero mode \(M_0\) has row sum zero. On (8), it has rank at most one, identically. To see this directly, choose local lifts with product one and differentiate (8):

$$
\frac{d\log r_i}{d\log\lambda}
=\frac1{F_0(r_i)},\qquad
\sum_{i=1}^3\frac1{F_0(r_i)}=0.
\tag{11}
$$

Multiplying by the three denominators gives

$$
F_0(r_1)F_0(r_2)+
F_0(r_2)F_0(r_3)+
F_0(r_3)F_0(r_1)=0.
\tag{12}
$$

These are precisely the principal cofactors of the three-vertex Laplacian. Since it already has the translation kernel, (12) implies

$$
\boxed{\operatorname{rank}M_0\le1\quad\text{on the entire meromorphic curve}.}
\tag{13}
$$

The argument initially uses ordinary points; the identity extends meromorphically to the rest of the normalization.

## Descent to the fiber value

Each determinant in (10) is a rational function of \(\lambda\). The descent has three concrete steps.

First,

$$
F_s(hx)=\omega^sF_s(x).
\tag{14}
$$

Changing a center lift \(q_b\) by an element of \(H\) therefore conjugates \(M_s\) by a diagonal matrix. Changing a lift by an original elliptic period also leaves its determinant unchanged. Hence the determinant is a function of the effective center configuration.

Second, particle relabeling conjugates the block by a permutation matrix. Inversion of all centers exchanges the character \(s\) with \(k-s\), and

$$
F_s(x^{-1})=F_{k-s}(x),\qquad
U_s=U_{k-s},\qquad
M_{k-s}=M_s^{\,T}.
\tag{15}
$$

It follows that inversion also leaves \(\det M_s\) unchanged. Cyclic permutations of the three oriented ratios in (8) come from particle relabeling; an edge transposition comes from particle relabeling followed by inversion. Thus \(\det M_s\) is invariant under every permutation of the full degree-three fiber. It descends to its fiber parameter \(\lambda\), including at ramification points.

Third, inversion sends that fiber parameter to \(\lambda^{-1}\). Consequently the descended rational function \(d_s\) satisfies

$$
\boxed{d_s(\lambda)=d_s(\lambda^{-1}).}
\tag{16}
$$

The only possible poles are at \(\lambda=0,\infty\). Indeed, the poles of \(D\) are exactly the zeros and poles of \(R\). The distinct orbit condition in (6) prevents their cancellation in the product (5). A singular sampled term \(D(r_ih^\ell)\) therefore implies that \(R_H(r_i)\) is zero or infinite. The internal terms \(D(h^\ell)\) are finite and independent of \(\lambda\). No other fiber value can supply a pole of (10).

## Rank-one pole cancellation

The pole order at \(\lambda=0\) is at most one. This is the step that turns a local spectral observation into a complete-curve identity.

At any point above zero, choose the three edge lifts so that their limits are

$$
(r_1,r_2,r_3)\longrightarrow(a,a,a^{-2}),
\qquad r_1r_2r_3=1
\tag{17}
$$

as an ordinary multiplicative equality. This is possible because their product is in \(H\), hence locally constant, and its value at the displayed limit is one.

Use a local parameter \(w\) on the ordered normalization. The double and simple zero orders in (6) imply

$$
\lambda=cw^2+O(w^3),\qquad c\ne0,
$$
$$
\log(r_1/a)=O(w),\qquad
\log(r_2/a)=O(w),\qquad
\log(r_3a^2)=O(w^2),
\tag{18}
$$

with nonzero leading coefficients in the corresponding inverse branches. Only the sampled term with index \(\ell=0\) is singular at each of these edge limits. For every character, its Fourier weight is one. Therefore

$$
F_0(r_i)-F_s(r_i)
\quad\text{is holomorphic in }w,
\tag{19}
$$

and the same statement holds for the inverse edge ratios. All other sampled terms stay regular by (6).

Compare (10) at a nonzero mode with its zero mode. The diagonal difference is the constant \(U_s\), and every off-diagonal difference is of the form (19). Hence

$$
\boxed{M_s=M_0+K_s,\qquad K_s\ \text{holomorphic in }w.}
\tag{20}
$$

The entries of \(M_0\) have poles of order at most two in \(w\), because the strongest logarithmic derivative is the one at the simple inverse branch \(r_3-a^{-2}=O(w^2)\). At the same time \(M_0\) has rank at most one by (13). The determinant expansion is therefore exactly

$$
\det(K_s+M_0)
=\det K_s+\operatorname{tr}
\bigl(\operatorname{adj}(K_s)M_0\bigr).
\tag{21}
$$

All terms containing two or three columns from \(M_0\) vanish. Equations (20)–(21) give

$$
\det M_s=O(w^{-2})=O(\lambda^{-1}).
\tag{22}
$$

This argument retains the full polar matrix rather than estimating its entries separately. An entrywise product bound would allow false higher poles.

The same proof at the inverse base, or the reciprocity (16), gives at most a simple pole at infinity. Consequently

$$
d_s(\lambda)=\alpha_s(\lambda+\lambda^{-1})+\beta_s.
\tag{23}
$$

## Actual collision at minus one

The fiber over \(\lambda=-1\) contains the identity. At an ordinary such fiber its other two points are inverse to each other. Choose centers so that the first two packets coincide, with the third at the corresponding ratio \(r\). The zero-mode weights then obey

$$
2F_0(1)+F_0(r)=0.
\tag{24}
$$

For example, (24) follows directly from (11) applied to the three inverse points \(1,r,r^{-1}\).

In every nonzero block the vector \((1,-1,0)\), antisymmetric between the coincident packets, is an eigenvector. Its eigenvalue is

$$
U_s+F_0(1)+F_0(r)+F_s(1)
=2F_0(1)+F_0(r)=0.
\tag{25}
$$

Thus \(d_s(-1)=0\) exactly, for each character. Substituting in (23) gives \(\beta_s=2\alpha_s\), proving

$$
d_s(\lambda)=
\alpha_s(\lambda+2+\lambda^{-1})
=\alpha_sF(\lambda).
\tag{26}
$$

Since \(F(1)=4\), \(\alpha_s=c_s\) as stated in (1).

The ordinary-fiber argument above suffices on the open parameter set where that fiber has three distinct inverse points. Equation (26) is a meromorphic identity in the nome and balanced flavor parameter, so it extends across special fiber ramification wherever the packet data are defined. No unproved nonramification claim at a particular physical rank is needed.

There is an important possible degeneracy: \(c_s\) may vanish. In that case the entire block determinant vanishes along the curve, not merely at an extra isolated value of \(\lambda\). Equation (1) does not establish \(c_s\ne0\). The vertical large-rank spectrum supplies that additional fact for its actual sequence; horizontal nonvanishing is a separate spectral question.

## Global source restriction

Put

$$
C_\perp=\prod_{s=1}^{k-1}c_s.
$$

The exact product identity is

$$
\boxed{
\Delta=\prod_{s=1}^{k-1}\det M_s
=C_\perp F(\lambda)^{k-1}.
}
\tag{27}
$$

For horizontal packets, [exact source multiplication](finite-beta-horizontal-packet-inheritance.md) gives

$$
\mathcal W_N|_C
 =C_k^3C_*^kF(\lambda)^k.
$$

When \(C_\perp\ne0\), the coefficient of the reduced two-form in effective-center coordinates therefore restricts to

$$
\boxed{
S_k^{\mathrm{hor}}|_C
=\frac{C_k^3C_*^k}{kC_\perp}\,F(\lambda).
}
\tag{28}
$$

For vertical packets, the exact fusion formula gives
\(\mathcal W_N|_C=K_kF(\lambda)^k\), and the different cofactor normalization gives

$$
\boxed{
S_k^{\mathrm{vert}}|_C
=\frac{kK_k}{C_\perp}\,F(\lambda).
}
\tag{29}
$$

These are exact meromorphic restrictions, including exponentially small and large values of \(\lambda\). In particular, no new determinant factor needs to be guessed in a small-nome neck or a \(\lambda=0,\infty\) scaling region. They improve on a fixed compact-annulus estimate of the determinant's dependence on \(\lambda\).

For the vertical physical sequence, the established nonzero spectrum at \(\lambda=1\) and its quadratic rate imply that \(C_\perp\ne0\) for all sufficiently large \(k\). The coefficient multiplying \(F\) in (29) has quadratic rate \(-3\beta/8\), because the value of \(F\) at one is a fixed nonzero constant. The complete-curve factorization does not, by itself, turn that coefficient rate into a rate for the component's signed trace.

## Proper grouping and remaining data

When \(C_\perp\ne0\), the only transverse determinant zero on the finite nonzero fiber-value plane is the double zero of each block at \(\lambda=-1\). It is the actual coincident-packet locus (25). The cancellation of its \(F^{k-1}\) factor against the source restriction explains why (28)–(29) have a regular zero there. It does not justify applying the ordinary inverse-function theorem at the collision, or replacing the full local proper group by that restricted quotient.

Likewise, the simple pole of \(F\) at zero or infinity is a statement about the coefficient in the chosen packet coordinates. The physical source and its proper pairing must be evaluated in the resolved base charts. Their canonical differential, normal equation, and source descent cannot be discarded by treating \(F\) as an ordinary scalar integrand on the sphere.

Finally, (27) determines only the restriction of the transverse determinant to the curve. It does not identify its first derivative normal to that curve. The first normal jet in [the packet trace formula](finite-beta-packet-normal-trace.md) retains the actual off-curve logarithmic derivative unless it cancels in a specified source comparison. The full source character is still the \(k\)-th effective character for horizontal packets and the single effective character for vertical packets.

The advance here is the exact global spectral factorization, including its poles and its unavoidable collision zero. It reduces all rank dependence of the restricted determinant to the constants \(c_s\), while keeping the collision and the remaining normal and period data inside the proper trace problem.
