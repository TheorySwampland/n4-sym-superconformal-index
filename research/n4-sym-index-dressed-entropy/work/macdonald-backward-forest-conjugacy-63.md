# Backward forest conjugacy and macroscopic coefficient bound

Batch 63, starting from 8597c34. On the terminating slice \(u=p^2\), every forest of disjoint even backward chains has the same exact anchor functional as a forward-chain forest, after simultaneous inversion of all surviving roots and a specified change of the original carrier. The chain lengths and their population are arbitrary. The resulting actual current has the batch-62 subquadratic bound through every prescribed \(O(N)\) normal packet and cubic source/nome window. All powers of the physical transverse source \(z\) are retained; this is not an independent-\(u\) theorem.

The result includes \(\Theta(N)\) backward components and chains with \(O(N)\) winding. It is an identity of specified inherited currents. It does not identify an arbitrary mixture of forward, backward, first-color, or confluent captures with this family.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the [complete annular hierarchy](macdonald-component-annular-hierarchy-50.md), the [actual full backward chain](macdonald-paired-chain-cubic-band-52.md#backward-winding-chain), the [original Ward carrier](macdonald-ward-filter-operator-53.md), its [assembled Fourier bound](macdonald-compact-fourier-filter-bound-53.md), and the closed [even forward-chain theorem](macdonald-full-even-chain-macroscopic-bound-62.md). No numerical calculation, old rerun, or independent review was performed.

## Actual suffix capture

Keep

\[
u=p^2,\qquad \tau=pt=-s,\qquad q=\tau z,
\qquad h=1-s^2,
\qquad k_i\in2\mathbb N,\quad \sum_{i=1}^c k_i=N.
\tag{1}
\]

The complete unordered pair weight is

\[
w(v)=\frac{\theta(v;q)\theta(v^{-1};q)
\theta(pv;q)\theta(p/v;q)}
{\theta(tv;q)\theta(t/v;q)
\theta(\tau v;q)\theta(\tau/v;q)},
\qquad w(qv)=w(v)=w(v^{-1}).
\tag{2}
\]

For each specified block of original labels, take the backward chain

\[
Z_{i,a}=z^aX_i=(q/\tau)^aX_i,
\qquad 0\le a<k_i.
\tag{3}
\]

There is a useful actual order of captures for (3). First attach the last label to the preceding label at ratio \(z\). Then move that entire two-label component and attach its root to the next preceding label at ratio \(z\). Continue toward the original first label. This is a suffix-first order of component captures in the complete hierarchy; each moving component carries its whole already captured bath and insertion.

In the defining chamber \(0<|q|<|\tau|<|p|<1\), the pole \(z=q/\tau\) lies strictly in the moving root's fundamental annulus. Its separation from both boundaries persists for generic sufficiently nearby original root radii. At the step attaching a suffix of length \(\ell\) to its predecessor, the relevant complete internal product is

\[
\prod_{r=0}^{\ell-1}w(z^r v),
\qquad v=Z_{i,k_i-\ell}/Z_{i,k_i-\ell-1}.
\tag{4}
\]

At \(v=z\), only \(w(v)\) has the designated simple pole; the factors \(w(z^d)=w(\tau^d)\), \(2\le d\le\ell\), are units at generic parameters. External coincidences are avoided by the original generic root radii and then retained by meromorphic continuation. Thus the specified branch is an ordinary complete residue term of the actual annular identity. Other poles crossed by that identity remain in other branches.

Only the current suffix root is moved in each component annulus. It is unnecessary to require all numbers \(z^a\) to lie in one original single-label annulus simultaneously. In particular, \(q\) can be chosen uniformly small enough for the usual pole-free annular neighborhood of the final root torus. The selected residues leave each original first label on its original root circle. After all disjoint internal flags, the remaining cycle is exactly that inherited product of near-unit root circles.

## Internal coefficient and complete bath

Let \(G_k\) be the forward internal coefficient, including the full abelian factor for its \(k\) original labels and excluding the original Weyl and flag-incidence factors. Nome translation has logarithmic Jacobian one, while inversion has Jacobian minus one. Hence

\[
\operatorname{Res}_{v=q/\tau}w(v)\frac{dv}{v}
=-\operatorname{Res}_{v=\tau}w(v)\frac{dv}{v}.
\tag{5}
\]

Every nonadjacent internal pair obeys \(w(z^d)=w(\tau^d)\). The complete backward coefficient is therefore

\[
\boxed{G_k^-=(-1)^{k-1}G_k.}
\tag{6}
\]

Define the forward and backward cross baths before taking any root period:

\[
\begin{aligned}
B^+_{k,l}(v)&=\prod_{a=0}^{k-1}\prod_{b=0}^{l-1}
w(\tau^{a-b}v),\\
B^-_{k,l}(v)&=\prod_{a=0}^{k-1}\prod_{b=0}^{l-1}
w(z^{a-b}v).
\end{aligned}
\tag{7}
\]

Both root orientations in (2) are essential. They give the exact meromorphic identity

\[
\boxed{B^-_{k,l}(v)=B^+_{k,l}(v^{-1}).}
\tag{8}
\]

This holds for unequal lengths as well. No root-independent scalar or missing nome monomial occurs in (8).

## Simultaneous root inversion

Let \(F_{\mathfrak h}(Z)\) be the original finite filter and mark after its actual original-label Ward operator, with every scalar inverse kept. Put

\[
\widetilde F_{\mathfrak h}(Y)
=F_{\mathfrak h}\bigl((z^aY_i^{-1})_{i,a}\bigr).
\tag{9}
\]

The roots are simultaneously changed by \(X_i=Y_i^{-1}\). A positively oriented \(X_i\)-circle becomes a negatively oriented \(Y_i\)-circle; the minus sign of \(dX_i/X_i=-dY_i/Y_i\) cancels that orientation reversal. The resulting positive root radii are the reciprocals of the original ones.

At the common small-\(q\) defining point, the full forward bath has an annular neighborhood of the unit-ratio torus with no pole. Both the original generic root radii and their reciprocals lie in that neighborhood. Their root periods consequently represent the same defining class. This initial deformation is made before continuation or subsequent colored contacts. It does not reset a cycle that has already acquired a fixed-pole side or a contact boundary.

For \(Q_U=1\), \(Q_{SU}=c_{\rm ab}^{-1}\), the exact actual-current identity is

\[
\boxed{
\mathcal J_{\boldsymbol k,\mathfrak h}^{G,-}
=(-1)^{N-c}Q_G\left(\prod_iG_{k_i}\right)
\operatorname{CT}_{\Gamma^0}
\left[
\prod_{i<j}B^+_{k_i,k_j}(Y_i/Y_j)
\,\widetilde F_{\mathfrak h}(Y)
\right].
}
\tag{10}
\]

Here \(\Gamma^0\) is the defining forward root class used by the batch-62 theorem. Both sides of (10) are then continued from this same identity. Its sign is the product of actual internal logarithmic residues; the original geometric incidence remains a separate factor.

## Retained carrier and source shift

The original assembled filter belongs to the finite space

\[
\sum_{i,a}\kappa_{i,a}=0,\qquad
\sum_{i,a}|\kappa_{i,a}|\le2B,
\qquad B\le AN^2,
\tag{11}
\]

and its gauge coefficient norm is at most \((2B+1)^{N-1}\). The exact history operator introduces at most \(N-1\) factors \((1-q^K)^{-1}\) in their prescribed nonzero charge sectors and one joint zero projector. Negative charge is rewritten as \(-q^{|K|}/(1-q^{|K|})\); no negative source series is introduced by the inverse itself.

For each monomial the substitution (9) is the integer map

\[
\prod_{i,a}Z_{i,a}^{\kappa_{i,a}}
\longmapsto
z^{b(\kappa)}\prod_iY_i^{-K_i(\kappa)},
\quad
b(\kappa)=\sum_{i,a}a\kappa_{i,a},
\quad K_i=\sum_a\kappa_{i,a}.
\tag{12}
\]

It cannot increase an unweighted finite coefficient norm. With \(k_*=\max_i k_i\), positivity and negativity of the total charge in (11) each sum to at most \(B\), so

\[
\boxed{|b(\kappa)|\le(k_*-1)B\le NB.}
\tag{13}
\]

The substituted letters \(z^aY_i^{-1}\) have no normal dependence of their own: \(q/\tau=z\) exactly. Normal derivatives of the Ward multipliers still use the full \(q=-sz\), and remain part of the common normal budget.

For an output band \(0\le d\le D\), all negative translations in (13) are retained by using

\[
D_{\rm eff}=D+(k_*-1)B.
\tag{14}
\]

Under the stated hypotheses this is still \(O_A(N^3)\). Each Ward inverse costs at most \(D_{\rm eff}+1\) in that retained source band. The full carrier cost, including \(O(N)\) normal coefficients of its retained \(q\)-powers, is therefore \(\exp(O_A(N\log(N+2)))\). The source translation is performed on the assembled original coefficients. Neither the original threshold nor its original rank is changed.

## Macroscopic bound

The forward anchor estimate accepts a finite Laurent carrier with a prescribed polynomial bandwidth and its already assembled coefficient cost; it does not require that carrier to be a raw forward-chain filter. Apply it to (9), with the enlarged source band (14), then restore the same normalized internal factors and the single complete abelian inverse in (10).

Uniformly for all even profiles, all \(c\le N/2\), \(J\le AN\), \(P,D\le AN^3\), and \(B\le AN^2\), this proves

\[
\boxed{
\sum_{j=0}^{J}\sum_{|a|\le P}\sum_{d=0}^{D}
\left|[h^jp^az^d]\,
h^c\mathcal J_{\boldsymbol k,\mathfrak h}^{G,-}\right|
\le
\exp\!\left(C_A[N^{3/2}+N\log(N+2)]\right).
}
\tag{15}
\]

For \(G=U\), the \(N^{3/2}\) contribution of the one abelian inverse is absent. Original incidence, Weyl normalization, and the \(\exp(O(N\log N))\) number of permitted histories and label choices preserve this scale. The same finite-jet bound controls the original rank-\(N\) polar projection after multiplication by \(h^{N/2-c}\).

The geometric identities (3)--(14) also hold for arbitrary positive lengths. Therefore the companion [growing odd-core estimate](macdonald-growing-odd-chain-core-bound-63.md) transfers to the all-backward family. If there are \(e\) even chains and \(o\) odd chains, set \(\kappa=e+\lfloor o/2\rfloor\). With \(L\) a fixed polynomial in the retained data, the transferred bound is

\[
\boxed{
\log\!\left(1+
\|h^\kappa\mathcal J_{\boldsymbol k,\mathfrak h}^{G,-}\|_{J;P,D}\right)
\le C\left[(N+J+o^2)\log L
+(o+\delta_G)\sqrt{D_{\rm eff}+1}\right],
\quad \delta_U=0,\ \delta_{SU}=1.
}
\tag{16}
\]

In particular \(o=o(\sqrt N)\) and the original cubic windows still give a subquadratic bound, with an unrestricted even-chain population.

The full backward family is thus controlled with its actual winding and original carrier, including macroscopic population. A mixed orientation forest generally has different shifts on different roots; (8) does not turn it into (10) by one global inversion. Its inherited contacts, arbitrary first-color geometry, confluent jets, and independent flavor variation remain separate. The [independent-flavor calculation](macdonald-independent-flavor-chain-pressure-63.md) gives an explicit reason that the last extension cannot be made by a bound on each chain separately.
