# Anchor periodicity and finite pole-class support

Batch 61, starting from `e96fd06`. The complete finite-parameter forward-chain bath is exactly elliptic in each original anchor. Complete component residues preserve this periodicity. Every later pole is still a restriction of an original denominator or an auxiliary primitive-kernel pole, so its class modulo \(q\) has bounded \(p\)-height and \(\tau\)-slope after at most \(c-1\) contractions.

With one original root fixed at one and one auxiliary kernel site \(b\), the fixed-site classes are exactly of the forms \(p^B\tau^A\) and \(bp^B\tau^A\), modulo \(q\). No power \(b^2\) is generated. In a sufficiently small-\(q\) defining chamber, every annulus representative uses either zero or one extra \(q\)-shift, so accumulated anchor windings are bounded by the number of contractions. These representatives are then retained under continuation.

The [entry](../ENTRY.md) was read in full. The style-markdown skill is used. The starting algebra is the [full chain determinant and pair formula](macdonald-chain-determinant-transfer-60.md). The primitive mechanism is developed separately from the [signed period recursion](exact-wall-signed-period-recursion-60.md); this note establishes its exact shift and support input. No numerical calculation, old rerun, or independent review was used.

## Exact finite-parameter anchor law

Use \(\theta(x)=\theta(x;q)\), with

\[
\theta(qx)=-x^{-1}\theta(x).
\tag{1}
\]

For chains of lengths \(k,l\), the complete bath is

\[
\begin{aligned}
B_{k,l}(v)
={}&t^{-2kl}
\frac{\theta(v)\theta(\tau^{k-l}v)}
{\theta(\tau^{-l}v)\theta(\tau^kv)}\\
&\times\prod_{a=1}^{l}
\frac{\theta(p\tau^{k-a}v)}{\theta(p\tau^{-a}v)}
\prod_{a=1}^{l}
\frac{\theta(\tau^{1-a}v/p)}{\theta(\tau^{k+1-a}v/p)}.
\end{aligned}
\tag{2}
\]

Under \(v\mapsto qv\), the endpoint quotient has multiplier one because the numerator and denominator argument products agree. The first color product has multiplier \(\tau^{-kl}\); the second has multiplier \(\tau^{kl}\). Therefore

\[
\boxed{B_{k,l}(qv)=B_{k,l}(v).}
\tag{3}
\]

This holds for arbitrary positive forward-chain lengths, before the even-chain wall specialization. The normalized difference \(p^{-2kl}B_{k,l}-1\) obeys the same law. Each internal factor \(G_k\) is independent of the anchor. Thus the complete \(G/B\) integrand, every signed graph product, and every connected graph sum are elliptic in each original anchor separately.

In particular, for the scalar connected kernel

\[
U_B(\boldsymbol X)
=\sum_{G\text{ connected on }B}
\prod_{\{i,j\}\in E(G)}
\left(p^{-2k_i k_j}B_{k_i,k_j}(X_i/X_j)-1\right),
\tag{4}
\]

one has \(U_B(\ldots,qX_i,\ldots)=U_B(\boldsymbol X)\). A scalar carrier independent of the chain anchors can be retained outside this law. A charged finite Laurent carrier has its own explicit shift and should not be declared scalar.

## Complete component contraction

A partial contact forest expresses the original anchors in each component as

\[
X_i=p^{B_i}\tau^{A_i}q^{W_i}Y_{C(i)}.
\tag{5}
\]

Shifting a surviving root \(Y_C\mapsto qY_C\) shifts every original anchor in that component by \(q\). It leaves all internal contact ratios unchanged. The original bath is invariant by (3), and the logarithmic residue measures are invariant as well.

Consequently every complete contracted scalar current is elliptic in each surviving root. This remains true for multiple poles and dependent divisors: take the complete residue on its inherited cycle, or use the complete local contour before evaluation. Expanding a confluent derivative is unnecessary.

A representative is transported with the contraction. It is not selected again merely because a shifted anchor now has a different modulus relative to a unit circle.

## Original edge support

Orient an original pair with lengths \(k_i\ge k_j\). Its denominator occurrences in (2) have arguments \(p^b\tau^aX_i/X_j\), where

\[
|b|\le1,
\qquad -k_j\le a\le k_i.
\tag{6}
\]

There are at most \(2+2\min(k_i,k_j)\) such occurrences after cancellation. Reversing the orientation preserves the corresponding endpoint bounds. A selected pole has equation

\[
p^b\tau^aX_i/X_j=q^m.
\tag{7}
\]

Its \(\tau\)-potential increment therefore satisfies

\[
-k_i\le A_i-A_j=-a\le k_j.
\tag{8}
\]

Each genuine elimination joins two currently separate components, so its constraint can be witnessed by an original edge in a forest. Along a simple path, each departing or arriving chain is encountered at most once. Summing (8) on that path gives

\[
|A_i-A_j|\le\sum_{a\text{ on the path}}k_a\le N,
\qquad
|B_i-B_j|\le c-1.
\tag{9}
\]

The same argument applies to the path formed by adding a prospective witness edge between two current components. Thus every surviving-root pole class has a representative

\[
\boxed{
Y_C=p^B\tau^Aq^W Y_D,
\qquad |B|\le c-1,\quad |A|\le N.
}
\tag{10}
\]

The integer \(W\) is a representative label, not another independent color. Modulo \(q\), there are at most \((2c-1)(2N+1)\) bare monomials for an ordered pair of surviving roots. Generic noncommensurability ensures that distinct bounded pairs \((B,A)\) do not accidentally give the same \(q\)-orbit; if they do coincide, they are grouped as one complete pole.

An original edge whose endpoints are already in the same component becomes a parameter-only divisor. Its closed path has \(|B|\le c\), \(|A|\le N\). Such factors are retained. An identically dependent divisor is not deleted from the complete residue, and a nontrivial parameter divisor is handled meromorphically.

## Derivative and multiplicity support

After a complete residue, all remaining denominator zero loci are restrictions of original theta factors. Locally factor the selected coincident pole before taking its Laurent coefficient. Derivatives can raise the orders of other restricted factors, but create no new zero locus. Logarithmic gauge derivatives and normal derivatives have the same property.

For a block of \(s\) chains, retain the original denominator pool

\[
M_B=\sum_{i<j\in B}\bigl(2+2\min(k_i,k_j)\bigr)
\le(s-1)(N_B+s).
\tag{11}
\]

Every graph in (4) can be put over this common denominator before any contact. Subtraction and connected assembly change its numerator, not its candidate pole pool. Normal or gauge jets increase multiplicities within this finite pool.

For a concrete finite presentation, each derivative raises total denominator order by at most one. A complete residue removes the selected pole factors and transfers at most their order minus one into derivatives of the remaining factors. Thus an order-\(J\) jet, a primitive of degree \(d\), and an explicit normal division by \(h^\kappa\) require at most a total pole-order budget \(M_B+d+J+\kappa\). This conservative bound is sufficient for support closure; no derivative expansion is needed in the actual current.

There is also a local Taylor budget before normal-jet extraction. If \(r\) variables are eliminated from an original kernel times a primitive polynomial of degree \(d\le r\), at most \(M_B+d\) vanishing denominator occurrences occur at the full intersection. The residue condition requires total regular Taylor degree at most

\[
M_B+d-r\le M_B.
\tag{12}
\]

Numerator zeros can lower this number. Affine factors that do not vanish at the intersection remain in the regular Taylor part. The bound concerns the complete local expansion and does not split a multiple residue into factorially many terms.

## Auxiliary fixed site

Fix one common original root at one. For each remaining original anchor, use the logarithmic theta derivative

\[
\chi_i=\mathcal E_q(X_i/b),
\qquad
\mathcal E_q(x)=x\partial_x\log\theta(x;q).
\tag{13}
\]

Here \(b\ne0\) is a fixed generic auxiliary parameter. Equation (1) gives the exact affine shift

\[
\boxed{\mathcal E_q(qx)=\mathcal E_q(x)-1.}
\tag{14}
\]

The only new original pole orbits are \(X_i=bq^{\mathbb Z}\), one per unfixed original anchor. A primitive polynomial in the \(\chi_i\) can increase their orders but not their locations. Thus the candidate pool consists of the \(M_B\) original denominator occurrences and at most \(s-1\) auxiliary kernel pole orbits.

A pair contact transports a fixed seed by a monomial of the form in (10). A kernel contact attaches an unfixed component to the seed \(b\). Hence the fixed-site classes are

\[
\boxed{
p^B\tau^Aq^{\mathbb Z}
\quad\text{or}\quad
bp^B\tau^Aq^{\mathbb Z},
\qquad |B|\le c-1,\quad |A|\le N.
}
\tag{15}
\]

A component has at most one independent fixed seed. Joining two already fixed components would produce a parameter-only restriction, not a new moving anchor. The ratio of their seeds has \(b\)-exponent zero or \(\pm1\). Consequently no moving class with \(b^2\), or with any larger power, is generated. Multiple branches may attach to the same seed; this does not multiply that seed along a path.

## Actual annulus representative

For an active circle \(|x|=R\), a pole orbit \(\zeta q^{\mathbb Z}\) has exactly one representative in the open annulus

\[
|q|R<|x|<R,
\tag{16}
\]

provided no pole is on either boundary. Its exponent is the unique integer \(m\) satisfying

\[
\frac{\log(R/|\zeta|)}{\log|q|}<m
<\frac{\log(R/|\zeta|)}{\log|q|}+1.
\tag{17}
\]

This determines the actual representative in the defining chamber. Its geometric incidence, and the complete residue when several factors coincide there, are retained under continuation. The exponent is not recomputed after the parameters move.

Let \(\Lambda\) bound every bare monomial \(p^B\tau^A\) allowed by (10) and (15), above and below. Let \(R_{\min},R_{\max}\) bound the moduli of every surviving original circle and the fixed seeds \(1,b\). Choose the defining source small enough that

\[
\boxed{|q|\Lambda R_{\max}<R_{\min}.}
\tag{18}
\]

Then every bare pole \(\zeta\) satisfies

\[
|q|R<|\zeta|<R/|q|.
\]

Its representative in (16) is therefore precisely

\[
\zeta\quad\text{if }|\zeta|<R,
\qquad
q\zeta\quad\text{if }|\zeta|>R.
\tag{19}
\]

The second choice is a genuine annulus representative, not an all-pole convention. A zero-slope class uses the original radius ordering to decide between the two choices.

With surviving roots left on their inherited original circles, each contraction adds only \(m=0\) or \(m=1\) to the winding of the transported component. Starting from zero winding gives

\[
\boxed{0\le W_i\le c-1}
\tag{20}
\]

for every original anchor after at most \(c-1\) eliminations. The scalar kernel is individually elliptic, so these powers can be transported algebraically into the primitive state:

\[
U_B(\ldots,q^{W_i}X_i,\ldots)=U_B(\boldsymbol X),
\qquad
\mathcal E_q(q^{W_i}X_i/b)=\chi_i-W_i.
\tag{21}
\]

This is an equality of the retained branch, not a deformation or reset of its cycle. A primitive of bounded degree remains of the same degree. Outside a chamber such as (18), generic noncommensurability alone does not uniformly bound the representative integer in (17), especially as \(|q|\to1\). The finite class bound (10) still holds, while the actual representative must be retained as separate inherited data.

## Complete annulus identity

For a single-valued meromorphic state \(H\), the actual annulus residue theorem is

\[
\boxed{
\oint_{\Gamma}(H(x)-H(qx))\frac{dx}{2\pi ix}
=\sum_{\zeta\in\mathcal A(\Gamma,q\Gamma)}
\operatorname{Res}_{x=\zeta}H(x)\frac{dx}{x}.
}
\tag{22}
\]

The right side uses exactly the representatives in that annulus, grouped into complete poles. If \(H=U_BF\), ellipticity permits the left side to be written as \(\operatorname{CT}_\Gamma U_B(1-T_q)F\). For \(F=1\), it states that the annular sum of residues is zero; it does not by itself recover the scalar period.

For a primitive polynomial in (13), the shift in (22) is the finite substitution \(\chi_i\mapsto\chi_i-1\), or simultaneous subtraction on the original labels in the shifted component. The finite Newton primitive can therefore be applied without introducing multivalued logarithms. Its recursion and inner-face closure are separate from the pole-class argument here. Both use the same inherited representatives and complete residues.

## Normal-jet shift law

Use the physical normal parameter

\[
q=q_0e^\nu,\qquad q_0=-z,
\qquad \tau=-e^\nu,
\qquad h=1-e^{2\nu}.
\tag{23}
\]

Let a normal-holomorphic scalar elliptic current have expansion
\(K(\nu,x)=\sum_{j\ge0}\nu^jK_j(x)\), and let \(D_x=x\partial_x\). Its exact periodicity implies

\[
K(\nu,q_0x)=K(\nu,e^{-\nu}x).
\]

Thus

\[
\boxed{
K_j(q_0x)
=\sum_{a=0}^{j}\frac{(-1)^a}{a!}D_x^aK_{j-a}(x).
}
\tag{24}
\]

The finite family \(\{D_x^aK_j:a+j\le J\}\) is invariant under this triangular shift. For several surviving roots, replace \(D_x\) by the corresponding root derivative and include multi-derivatives with \(j+|\alpha|\le J\). No new pole location is introduced.

In the original \(h\)-coordinate the same law is

\[
K(h,q_0x)=(1-h)^{-D_x/2}K(h,x),
\]

so if \(K(h,x)=\sum_jh^j\widetilde K_j(x)\),

\[
\boxed{
\widetilde K_j(q_0x)
=\sum_{a=0}^{j}\frac{(D_x/2)_a}{a!}\widetilde K_{j-a}(x).
}
\tag{25}
\]

The rising factorial in (25) is a polynomial in the logarithmic derivative. A scalar normal regularization or division commutes with the anchor shift.

More generally, let \(V\) be the vector of an elliptic kernel times primitive monomials of degree at most \(d\), and let its exact \(q\)-shift be the constant unipotent matrix \(U\) induced by (14). Then

\[
V_j(q_0x)
=U\sum_{a=0}^{j}\frac{(-1)^a}{a!}D_x^aV_{j-a}(x).
\tag{26}
\]

Gauge derivatives commute with this constant matrix action. The joint state closes after adjoining only the same primitive-degree range and finitely many derivatives and normal jets. This is the precise finite shift-unipotent extension required after normal extraction.

At the wall, the bounded pole classes specialize to

\[
(-1)^A p^Bq_0^{\mathbb Z},
\qquad
b(-1)^A p^Bq_0^{\mathbb Z}.
\tag{27}
\]

Different \(\tau\)-slopes of the same parity can coalesce there. Their slopes and multiplicities remain in the normal-jet data; replacing them by one simple pole would lose the required confluent terms.

The [complete connected-current recursion](macdonald-giant-chain-elliptic-recursion-61.md) uses these laws to evaluate every remaining period by finite signed transitions, with no residual inner face. The results here establish its finite algebraic support and actual representative control. They do not supply a macroscopic coefficient norm for the resulting signed residues or primitive states.
