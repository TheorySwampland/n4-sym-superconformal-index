# Independent flavor Ward defect and finite-closure obstruction

Batch 64, starting from `74733d0`. Restoring the independent flavor changes the actual annular Ward identity before any coefficient estimate is attempted. The missing term is an explicit bulk current at the same number of components. It vanishes on \(u=p^2\), but its first independent-flavor derivative already lies outside every finite module on which a power of the \(q\)-difference operator vanishes.

This gives a finite conceptual endpoint for the [positive independent-flavor chain coefficient](macdonald-independent-flavor-chain-pressure-63.md): a full argument cannot extend the old component-merging Ward tree by retaining only its scalar charge inverses and finitely many copies of its normal kernel. The conclusion concerns that specific closure mechanism. It is not a theorem against another signed grouping, and it gives no index lower bound.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the exact [specialized annular identity](macdonald-q-annular-current-49.md), the [finite original-label Ward operator](macdonald-ward-filter-operator-53.md), the [elliptic finite-kernel recursion](macdonald-giant-chain-elliptic-recursion-61.md), and the full independent-flavor defect of batch 63. The complementary charged-operator investigation was coordinated with the marked-determinant route. No child, numerical calculation, old rerun, or independent review was used.

## Exact density cocycle

Use the physical variables

\[
tuz=pq,
\qquad 0<|p|,|q|<1,
\qquad \Gamma(x)=\Gamma_e(x;p,q).
\tag{1}
\]

The complete unordered-pair density of the original index is

\[
W(v)=
\frac{\prod_{a\in\{t,u,z\}}\Gamma(av)\Gamma(a/v)}
{\Gamma(v)\Gamma(v^{-1})}.
\tag{2}
\]

All diagonal scalar factors and the original Weyl normalization can be restored outside the gauge period. They are independent of \(v\). Write \(\theta_p(x)=\theta(x;p)\). The elementary relation \(\Gamma(qx)=\theta_p(x)\Gamma(x)\) gives

\[
\boxed{
R(v):=\frac{W(qv)}{W(v)}
=\frac{\theta_p((qv)^{-1})}{\theta_p(v)}
\prod_{a\in\{t,u,z\}}
\frac{\theta_p(av)}{\theta_p(a/(qv))}.
}
\tag{3}
\]

This is the cocycle of the actual density, with the actual physical nome. It is not a source multiplier evaluated at an isolated pole. Since \(\theta_p(px)=-x^{-1}\theta_p(x)\), balancing in (1) gives

\[
\boxed{R(pv)=R(v).}
\tag{4}
\]

Indeed, one chiral quotient in (3) acquires \(pq/a^2\), and the vector quotient acquires \((pq)^{-1}\). Their product is \((pq)^2/(tuz)^2=1\).

The function in (3) is generically nonconstant. For example, at \(v=t/q\) its denominator contains \(\theta_p(1)\), while the other factors are units at generic independent parameters. This is a genuine pole. On the terminating slice \(u=p^2\), \(z=q/(pt)\), the complete paired density instead reduces to the individually \(q\)-elliptic theta weight, and

\[
R(v)\big|_{u=p^2}=1.
\tag{5}
\]

Thus balancing makes the cocycle \(p\)-elliptic; it does not make the generic density \(q\)-periodic.

## Actual annular identity and bulk current

Let \(\mathcal W_N(Z)=\prod_{i<j}W(Z_i/Z_j)\), and distinguish \(Y=Z_i\). For a finite original Laurent insertion define

\[
(T_iF)(Z)=F(Z_1,\ldots,qZ_i,\ldots,Z_N),
\qquad
R_i(Z)=\frac{\mathcal W_N(T_iZ)}{\mathcal W_N(Z)}
=\prod_{j\ne i}R(Z_i/Z_j).
\tag{6}
\]

Write \(\mathcal J[F]\) for the actual physical period, including any fixed scalar normalization. Let \(\mathcal S_i[F]\) be the complete signed residue sum obtained by moving this original circle to its \(q\)-multiple, with all remaining cycles inherited. At generic defining parameters, only finitely many gamma poles lie in that compact annulus. Every one is retained, including factors that cancel only after specialization. Coincident poles are treated by their complete residues.

Changing variables on the inner circle gives the exact Stokes identity

\[
\boxed{
\mathcal J[F]-\mathcal J[R_iT_iF]
=\mathcal S_i[F].
}
\tag{7}
\]

It is first an identity in the defining chamber, then an identity of the transported meromorphic currents. Generic independent flavor does not leave only the four specialized theta representatives. No new root torus is substituted after the residues.

On the finite original Laurent carrier, keep the usual zero-charge projector \(E_i\) and scalar inverse

\[
D_i Z^{\boldsymbol k}=
\begin{cases}
(1-q^{k_i})^{-1}Z^{\boldsymbol k},&k_i\ne0,\\
0,&k_i=0,
\end{cases}
\qquad (1-T_i)D_i=1-E_i.
\tag{8}
\]

Applying (7) to \(D_iF\) gives

\[
\boxed{
\mathcal J[F]
=\mathcal J[E_iF]+\mathcal S_i[D_iF]
+\mathcal J[\mathcal B_iF],
\qquad
\mathcal B_i=(R_i-1)T_iD_i.
}
\tag{9}
\]

The last term has the same rank and the same number of components as the left side. It is absent precisely in the specialized identity used by the previous terminating tree. Its meromorphic multiplier also leaves the finite Laurent carrier space: a charged monomial is multiplied by the nonconstant meromorphic function \(R_i-1\).

The same density ratio for a common shift of an already specified component is the product of (3) over its crossing pairs. Its internal pair factors are unchanged. Thus the problem persists at a fused step; it is not an artifact of choosing a singleton first. Repeated bulk steps are not counted by the old argument that every nonneutral step merges two components.

The complete \(SU\) quotient is gauge-independent. It multiplies every term in (7)--(9) once and cannot remove \(R_i\) or \(\mathcal B_i\).

## First independent-flavor tangent

A particularly sharp obstruction keeps the nome fixed. Set

\[
u=p^2e^\eta,
\qquad z=\frac{q}{pt}e^{-\eta},
\qquad \tau=pt,
\tag{10}
\]

while holding \(p,t,q\) fixed. This is the physical flavor direction \(u\partial_u-z\partial_z\), which is part of the independent-flavor problem. It is not the derivative at fixed \(z\).

Let

\[
\Phi_p(x)=x\partial_x\log\theta_p(x),
\qquad
A(v)=\left.\partial_\eta\log W(v)\right|_{\eta=0}.
\tag{11}
\]

Logarithmic differentiation is meromorphic and needs no global logarithm. Since the specialized density is \(q\)-periodic, differentiating (3) yields

\[
\boxed{
(T_q-1)A(v)=L(v),
\qquad
L(v)=\Phi_p(v)+\Phi_p(qv)
-\Phi_p(qv/\tau)-\Phi_p(\tau v),
}
\tag{12}
\]

where \(T_qA(v)=A(qv)\). To derive the displayed form, first differentiate the two varying chiral factors:

\[
L(v)=\Phi_p(p^2v)-\Phi_p(p^2/(qv))
-\Phi_p(qv/\tau)+\Phi_p(1/(\tau v)).
\tag{13}
\]

The identities \(\Phi_p(px)=\Phi_p(x)-1\) and \(\Phi_p(x^{-1})=1-\Phi_p(x)\) turn (13) into (12), including all constants.

Let \(\mathcal J_1\) and \(\mathcal S_{i,1}\) denote derivatives of the complete currents in this fixed-\(q\) direction. With \(L_i=\sum_{j\ne i}L(Z_i/Z_j)\), the first derivative of (9) is

\[
\boxed{
\mathcal J_1[F]
=\mathcal J_1[E_iF]
+\mathcal S_{i,1}[D_iF]
+\mathcal J_0[L_iT_iD_iF].
}
\tag{14}
\]

The residue derivative includes all moving divisors and their completed contact derivatives. The last period is a necessary term even at first flavor order. It is not supplied by differentiating only the scalar factors \((1-q^K)^{-1}\), which are constant along (10).

This bulk operator is not identically invisible to actual finite insertions. At rank two and generic parameters, \(W_0(v)L(v)\) is analytic in a neighborhood of the defining relative circle, but is a nonconstant meromorphic function: at \(v=\tau/q\), \(W_0\) has its translated simple \(\tau\)-pole and \(L\) has a simple pole, producing a genuine double pole. Its Laurent expansion around the defining circle therefore has a nonzero nonconstant coefficient. A corresponding nonzero-charge Laurent monomial detects a nonzero value of the last period in (14), since \(T_iD_i\) multiplies that monomial by a nonzero scalar. This establishes failure as an operator identity on the finite carrier space; it does not assert that a particular prescribed filter has a nonzero bulk value.

## No finite difference nilpotence at the normal wall

Now impose the normal wall \(\tau=-1\), keeping generic \(p,q\). Assume \(p,q\) are multiplicatively independent and \(-1\notin p^{\mathbb Z}q^{\mathbb Z}\). Then

\[
L(v)=\Phi_p(v)+\Phi_p(qv)
-\Phi_p(-qv)-\Phi_p(-v).
\tag{15}
\]

For every integer \(d\ge0\), expand

\[
(T_q-1)^dL(v)
=\sum_{j=0}^d(-1)^{d-j}\binom dj L(q^jv).
\tag{16}
\]

At \(v_*=-q^{-d-1}\), the last summand has the pole of \(-\Phi_p(-q^{d+1}v)\). None of its other three terms, and none of the summands with \(j<d\), has a pole at this point modulo \(p^{\mathbb Z}\). The stated multiplicative independence excludes every possible coincidence. The simple pole of \(\Phi_p\) at one has nonzero residue, and the coefficient of this last summand is one. Therefore

\[
\boxed{
(T_q-1)^dL\ne0\quad(d\ge0),
\qquad
(T_q-1)^mA\ne0\quad(m\ge1).
}
\tag{17}
\]

In particular, the first independent-flavor jet cannot be expressed as a finite polynomial in a kernel \(\chi\) satisfying \(\chi(qv)=\chi(v)-1\), with \(q\)-elliptic coefficients. Every such polynomial is annihilated by a finite power of \(T_q-1\). The finite-kernel closure previously obtained for the specialized normal jets consequently does not extend by treating one flavor derivative as one additional kernel degree.

Equation (17) is a statement about the full meromorphic source. It does not rule out finite identities after a specified coefficient truncation, nor a different basis with a useful completed summation. Such a completion would require an additional argument; it is not provided by normal-jet nilpotence.

## Covariant translation and precise remaining task

There is still an exact commuting translation structure. On meromorphic insertions set

\[
\mathbb T_i=R_iT_i
=M_{\mathcal W_N}^{-1}T_iM_{\mathcal W_N},
\tag{18}
\]

where \(M_{\mathcal W_N}\) denotes multiplication by the complete density. The \(\mathbb T_i\) commute because the original coordinate translations commute. Their cocycles satisfy

\[
R_i(Z)R_j(T_iZ)=R_j(Z)R_i(T_jZ).
\tag{19}
\]

This exact density conjugation retains all signs. It does not furnish the old charge-diagonal inverse on the finite Laurent space. Formally conjugating that inverse or its zero projector would require applying it to \(\mathcal W_NF\), with its full infinite mode content and all its poles.

Thus a valid independent-flavor assembly must either retain and control the bulk current in (9), or supply a completed inverse or grouping for (18) that accounts for it. At first flavor order it must reproduce the explicit last term in (14). A component-merging tree that omits this term is not the actual Ward assembly, and a finite unipotent-kernel extension is excluded by (17).

These statements leave the specialized even, odd, and backward-chain bounds unchanged. They neither cancel the positive chain coefficient of batch 63 nor promote it to the full index. They identify a necessary missing current and a concrete failure of the old finite closure, rather than another nonsharp norm estimate.
