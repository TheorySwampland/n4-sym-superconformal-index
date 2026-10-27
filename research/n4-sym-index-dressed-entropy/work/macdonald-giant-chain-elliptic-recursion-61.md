# Complete elliptic recursion for a connected chain current

Batch 61, starting from e96fd06. The scalar connected-block current left by batch 60 has a finite exact residue recursion with no residual inner-face or closing-period integral. It uses the full finite normal parameter and the complete source. Every physical pole is included through its inherited representative in a \(q\)-annulus; auxiliary kernel poles are included as well. No all-pole indicator is substituted for the physical side data.

The reason is the exact identity \(B_{k,l}(qv)=B_{k,l}(v)\). Connected graph weights built from \(\widehat B_{ij}-1\) are therefore elliptic in every original chain anchor. After a residue, the state need not remain elliptic: it is a polynomial of growing degree in logarithmic theta kernels, with elliptic coefficients. A finite Newton primitive closes the annulus for every such state. At a block of \(s\) chains and physical length \(n\), the kernel degree is at most \(s-1\), the number of unexpanded geometric paths is \(\exp(O(s\log(n+s)))\), and a sufficient regular local Taylor order is \(O(ns)\).

This removes the period and inherited-side closure defect from the exact large-block representation. It does not bound the final signed state at quadratic exponential scale. The actual root-contour data have become explicit finite residue data, with growing multiplicities and cancellations.

The [entry](../ENTRY.md) was read in full. The style-markdown skill is used. The starting large-block operators and original Ward reduction are those of [batch 60](macdonald-connected-component-assembly-60.md), and their complete integrand is retained through the [finite-parameter determinant](macdonald-chain-determinant-transfer-60.md). The companion [anchor-period and pole-support derivation](macdonald-anchor-period-pole-support-61.md) proves the exact shift, orbit, winding, and jet laws used here. The finite primitive is adapted from the independently established [exact-wall signed-period recursion](exact-wall-signed-period-recursion-60.md). Its application here uses generic \(p,\tau,q\); no commensurability or fixed torsion group is assumed. No numerical calculation, old rerun, or independent review was used.

## Exact scalar target

Let \(B\) be a fixed block of \(s\ge2\) original even forward chains, with lengths \(k_i\), total length \(n=\sum_{i\in B}k_i\), and

\[
\tau=-e^\nu,\qquad q=-e^\nu z,\qquad
h=1-e^{2\nu}.
\tag{1}
\]

Use the complete normalized pair baths

\[
\widehat B_{ij}=p^{-2k_i k_j}B_{k_i,k_j}(x_i/x_j),
\qquad D_{ij}=\widehat B_{ij}-1.
\]

Keep their connected sum unexpanded:

\[
U_B(\boldsymbol x)
=\sum_{\substack{H\text{ connected}\\V(H)=B}}
\prod_{e\in E(H)}D_e.
\tag{2}
\]

It may equivalently be stored by the signed subset determinant formula of batch 60. Every subset keeps its own occupancy dressing and spectral scalar. No fixed-kernel principal-minor interpretation is used.

The actual scalar connected operator is

\[
\boxed{
k_B(h,p,z)
=h^{1-s}\operatorname{CT}_{\Gamma_B^0}U_B.
}
\tag{3}
\]

The rank valuation from batch 58 says that the period in (3) is divisible by \(h^{s-1}\); hence \(k_B\) is normal-holomorphic as a complete current. A singleton has \(k_{\{i\}}=1\).

The original period in (3) is the one used in the full partition identity. Its contour is first taken in the original defining chamber and then continued with its original labels. For terminal Ward histories whose components are the ordinary forward chains, the transformed carrier is the common scalar \(\Phi_{\mathfrak h,F_0}(h,z)\) from batch 60. It is multiplied back after (3), before any normal or source extraction. Thus (3) is the actual scalar target from that reduction; an arbitrary non-neutral insertion is not silently replaced by \(1\).

## Full finite-parameter ellipticity

The exact pair formula is

\[
\begin{aligned}
B_{k,l}(v)
={}&t^{-2kl}
\frac{\theta(v)\theta(\tau^{k-l}v)}
{\theta(\tau^{-l}v)\theta(\tau^kv)}\\
&\times\prod_{a=1}^{l}
\frac{\theta(p\tau^{k-a}v)}{\theta(p\tau^{-a}v)}
\prod_{a=1}^{l}
\frac{\theta(\tau^{1-a}v/p)}{\theta(\tau^{k+1-a}v/p)},
\qquad \tau=pt,
\end{aligned}
\tag{4}
\]

with theta nome \(q\). Orient the longer chain first when counting denominator occurrences. The complete bath is symmetric under exchange of the two chains and inversion of \(v\).

Under \(v\mapsto qv\), use \(\theta(qx)=-x^{-1}\theta(x)\). The endpoint argument products agree, so their quotient has multiplier one. The first color product has multiplier \(\tau^{-kl}\), and the second has multiplier \(\tau^{kl}\). Consequently

\[
\boxed{
B_{k,l}(qv)=B_{k,l}(v),\qquad
U_B(\ldots,qx_i,\ldots)=U_B(\boldsymbol x).
}
\tag{5}
\]

This holds before the wall, with the full source, for every positive chain length. Evenness is needed for (3), not for ellipticity. Internal factors \(G_{k_i}\), the complete abelian inverse, and the terminal Ward scalar are independent of the anchors.

The finite-parameter determinant of batch 60 has the same complete shift law, but its occupancy-dependent entries need not be separately periodic. Equation (5) avoids assigning a false independent shift law to those entries.

## Root and contour convention

Because \(U_B\) depends only on ratios, the common-root integral is one. Choose original chain \(s\) as the fixed common root. The unimodular change of angular variables \(x_i\mapsto x_i/x_s\) gives

\[
\operatorname{CT}_{\Gamma_B^0}U_B
=\oint_{\mathcal C}U_B(x_1,\ldots,x_{s-1},1)
\prod_{i=1}^{s-1}\frac{dx_i}{2\pi i x_i}.
\tag{6}
\]

The circles \(C_i=\{|x_i|=R_i\}\) have the original ratio radii. They are not reset to unit circles. In a strong defining chamber they may be chosen generically close to one, with

\[
|q|R_{\max}<R_{\min}.
\tag{7}
\]

Choose a generic auxiliary point \(b\) in their common annulus, avoiding pole boundaries and the finitely many parameter coincidences used below. Set

\[
\mathcal A_i=\{|q|R_i<|x_i|<R_i\},
\qquad
\chi_i=\Phi_q(x_i/b),\qquad
\Phi_q(v)=v\partial_v\log\theta(v;q).
\tag{8}
\]

Then

\[
T_i\chi_i=\chi_i-1,\qquad
T_i:x_i\mapsto qx_i.
\tag{9}
\]

The auxiliary point contributes poles, which must be retained. The final result is independent of \(b\), because it equals the original period. That independence does not permit dropping individual auxiliary-pole residues.

## Finite primitive on the actual annulus

For a meromorphic state \(P\), put \(\Delta_i=T_i-1\). If \(\Delta_i^{d+1}P=0\), define

\[
\boxed{
\mathfrak B_{i,d}[P]
=\sum_{a=0}^{d}\binom{\chi_i}{a+1}\Delta_i^aP.
}
\tag{10}
\]

Pascal's identity gives

\[
(1-T_i)\mathfrak B_{i,d}[P]
=P-\binom{\chi_i-1}{d+1}\Delta_i^{d+1}P=P.
\tag{11}
\]

Changing variables \(x_i\mapsto qx_i\) on the inner boundary therefore gives

\[
\boxed{
\oint_{C_i}P\,\frac{dx_i}{2\pi i x_i}
=\sum_{\rho\in\mathcal A_i}
\operatorname{Res}_{x_i=\rho}
\left[\mathfrak B_{i,d}[P]\frac{dx_i}{x_i}\right].
}
\tag{12}
\]

The sum contains every pole of the complete primitive in that annulus, including kernel poles. A coincident pole is one complete residue. The signs and normalization in (12) are those of the positively oriented annular boundary.

Initially \(P=U_B\) is elliptic, so \(d=0\) and the primitive is \(\chi_iU_B\). Later states generally require the full sum (10). Repeatedly using only \(\chi_iP\) would leave an inner-face correction.

## Closed state after contraction

After \(r\) eliminations, with surviving variable set \(S\), the state has the form

\[
\boxed{
\Psi_r(\boldsymbol x_S)
=\sum_{|\alpha|\le r}
E_{r,\alpha}(\boldsymbol x_S)
\prod_{i\in S}\chi_i^{\alpha_i},
\qquad |S|=s-1-r.
}
\tag{13}
\]

Each coefficient is meromorphic and separately \(q\)-elliptic in the surviving anchors. Parameter poles are allowed. Only divisors generated by the original pair factors and kernel factors occur; no inversion of an unrelated meromorphic function is performed.

First apply (10) with \(d=r\). Each difference lowers the kernel degree by at least one, and its binomial multiplier raises it by \(a+1\). The primitive consequently has total degree at most \(r+1\).

At a moving pole \(x_i=q^\ell g x_j\), an elliptic coefficient and its logarithmic derivatives remain elliptic in \(x_j\), since shifting \(x_j\) shifts both substituted arguments by \(q\). Kernel evaluations obey

\[
\begin{aligned}
\Phi_q(q^\ell g x_j/b)
&=\chi_j+
\bigl[\Phi_q(gx_j/b)-\Phi_q(x_j/b)\bigr]-\ell,\\
(x\partial_x)^a\Phi_q(x/b)
&\text{ is \(q\)-elliptic for }a\ge1.
\end{aligned}
\tag{14}
\]

The bracket is elliptic. Fixed-site residues substitute constants. Complete confluent differentiation reduces kernel powers or changes their elliptic coefficients, without increasing total kernel degree. This proves (13) inductively.

There are at most

\[
\binom{|S|+r}{r}=\binom{s-1}{r}
\tag{15}
\]

kernel monomials at stage \(r\). This counts only the polynomial module, not the derivative and residue data inside its coefficients.

## Finite orbit support without commensurability

The original denominator occurrences in (4) have pole constraints

\[
x_i/x_j=q^m p^\epsilon\tau^a,
\qquad \epsilon\in\{-1,0,1\},
\tag{16}
\]

with the original endpoint and colored slopes. Every contraction has a witness in this original denominator pool, or in an original kernel pole \(x_i=bq^m\).

Moving contractions form a forest on the original chain labels. A fixed capture attaches a component to a seed \(1\) or \(b\). A simple path contains each original chain at most once. The interval structure in (4) gives

\[
|B_{\rm path}|\le s-1,\qquad
|A_{\rm path}|\le n.
\tag{17}
\]

For an oriented pole edge \(x_i/x_j\), a positive exponent is bounded by the arriving chain length and a negative exponent by the departing chain length. Summing either sign along a simple path charges each relevant chain length at most once.

Thus transported anchors have the form

\[
\boxed{
x_i=q^{W_i}p^{B_i}\tau^{A_i}a_i,
\qquad a_i\in\{1,b\}.
}
\tag{18}
\]

A newly exposed moving pole is witnessed by an original edge connecting two disjoint component paths, so it has the same type of bound. Joining two already fixed components creates a parameter divisor, not a new moving anchor. Parameter ratios can have \(b\)-powers \(0,1,-1\), but no moving seed \(b^2\) appears.

The group generated by \(p,\tau\) may be infinite. A block of fixed rank nevertheless uses only finitely many classes. A convenient safe catalogue, also covering differences of stored potentials and original denominator offsets, is

\[
\mathcal G_{n,s}
=\{p^B\tau^A:|B|\le2s+1,\ |A|\le3n\}.
\tag{19}
\]

Moving and fixed candidates belong to \(q\)-orbits of

\[
g x_j,\qquad g,\qquad bg,\qquad g\in\mathcal G_{n,s}.
\tag{20}
\]

Entries that are regular contribute zero. Derivatives increase multiplicity, not this class of locations. The finite catalogue is a support bound for generated states; it is not claimed to be a multiplicative group.

## Representative and side data

For each actual candidate \(\zeta\), select the unique integer \(\ell\) satisfying

\[
|q|R_i<|q|^\ell|\zeta|<R_i,
\qquad \rho=q^\ell\zeta.
\tag{21}
\]

Generic radii exclude boundary equality. The label records its original divisor witness, spectator or fixed seed, and \(\ell\). Coincident witnesses are grouped into one complete pole.

These labels are selected in the defining chamber and retained under meromorphic continuation. In particular, a later difference operator sending \(x_j\) to \(qx_j\) sends the recorded \(q^\ell g x_j\) to \(q^{\ell+1}g x_j\). It is not refolded to another annular representative. This convention preserves the integer term in (14), and hence the correct unipotent state law.

There is a bounded-winding defining chamber. Let \(\Lambda\) bound the moduli and inverse moduli of the bare classes in (19), and include \(1,b\) in \(R_{\min},R_{\max}\). Impose

\[
|q|\Lambda R_{\max}<R_{\min}.
\tag{22}
\]

Each bare candidate lies between \(|q|R_i\) and \(R_i/|q|\). Its annular representative is either \(\zeta\) or \(q\zeta\), with the choice fixed by its actual side. The catalogue includes kernel candidates.

Each new contraction then adds zero or one to the transported component winding. At most \(s-1\) eliminations give

\[
0\le W_i\le s-1.
\tag{23}
\]

Equation (5) moves these integer shifts out of the pair kernel algebraically, while \(\Phi_q(q^{W_i}v)=\Phi_q(v)-W_i\) records them in the kernel polynomial. This exact rewrite retains the selected residue label; it does not discard a winding contribution.

The source expansion permits sufficiently small \(q\) for (22) in an initial generic chamber. Continue the resulting identity with its labels. No uniform bound on newly recomputed winding integers at arbitrary noncommensurate parameter values is asserted.

## Finite scalar recursion

Choose an elimination order and set

\[
\Psi_0=U_B(x_1,\ldots,x_{s-1},1).
\]

At stage \(r\), let \(i\) be the next root and \(\mathscr P_i(r)\) the complete pole collection of its primitive in the inherited annulus, with the recorded labels. Define

\[
\boxed{
\Psi_{r+1}
=\sum_{\rho\in\mathscr P_i(r)}
\operatorname{Res}_{x_i=\rho}
\left[
\sum_{a=0}^{r}\binom{\chi_i}{a+1}
\Delta_i^a\Psi_r\,\frac{dx_i}{x_i}
\right].
}
\tag{24}
\]

By (12)--(14), integrating \(\Psi_r\) over its remaining original circles gives the original period (6). Thus

\[
\boxed{
\operatorname{CT}_{\Gamma_B^0}U_B=\Psi_{s-1},
\qquad k_B=h^{1-s}\Psi_{s-1}.
}
\tag{25}
\]

The final state is scalar. No boundary integral, spectator period, or unspecified cyclic trace remains. All signs and cancellations occur within (24).

Apply the normalization \(h^{1-s}\) to the completed scalar. The known current valuation proves its holomorphy. Individual branches are not assigned that valuation or divided by it before their required signed completion.

The same recursion applies to the complete pair product or any subset moment in the determinant formula. Applying it directly to unexpanded \(U_B\) retains giant connected cancellation in one state, without first taking a graph or Möbius absolute norm.

## Geometric and Taylor cost

A common original gauge denominator has at most

\[
\boxed{
M_B=\sum_{\{i,j\}\subset B}\bigl(2+2\min(k_i,k_j)\bigr)
\le(s-1)(n+s)\le\tfrac32n(s-1)
}
\tag{26}
\]

theta occurrences, using \(k_i\ge2\). Connected differences add no pole to this common denominator.

A lifted history can be represented, before its previous contractions, as an iterated residue of the original \(U_B\) times a polynomial in the original \(\chi_i\) of degree at most \(r\). A shift of a surviving root lifts to simultaneous \(q\)-shifts of its contracted original component. The original \(U_B\) is invariant, while each kernel shifts by an integer. Differences lower polynomial degree before the next primitive raises it by one. This proves the lifted assertion inductively, including every complete derivative residue.

Every pole of such a history comes from the \(M_B\) original denominator occurrences or at most \(s-1\) original kernel poles. Each has one annular representative. Leaving polynomial and derivative operations inside complete transitions, the number of geometric slot paths is bounded by

\[
(M_B+s)^{s-1}
=\exp(O(s\log(n+s))).
\tag{27}
\]

The larger catalogue (19)--(20) gives the same exponential scale. Neither count expands confluent derivative terms.

At the final fixed values (18), use local logarithmic coordinates. Each original theta denominator has at most a simple zero on a linear local divisor. Each undifferentiated logarithmic kernel has at most a simple pole. The local denominator degree is at most

\[
M_B+(s-1).
\tag{28}
\]

An \((s-1)\)-variable logarithmic residue selects homogeneous degree \(-(s-1)\). After removing those linear pole factors, regular Taylor coefficients through total degree

\[
\boxed{M_B}
\tag{29}
\]

therefore suffice. Numerator zeros can reduce the budget. This is the local gauge Taylor order of a complete lifted path at generic finite parameters, not the number of sequential derivative terms.

Scalar data may be taken from theta and logarithmic-theta jets at the finitely many arguments \(b^\epsilon p^B\tau^A\), \(\epsilon\in\{-1,0,1\}\), with rank-bounded exponents, together with the internal and abelian factors. Known shift laws account for \(W_i\). At parameter collisions use complete meromorphic continuation or confluent residues. The data set grows with \(n,s\); there is no rank-independent finite transfer matrix.

## Normal jet and complete source

The recursion is an identity of full finite-parameter currents with \(q=-e^\nu z\). Extract coefficients from the completed (25), and then from its product with the original scalar factors and Ward carrier. This retains normal/source coupling and cancellation at coalescing pole classes.

The jets themselves have an exact triangular law. Put \(q_0=-z\), \(D_i=x_i\partial_{x_i}\), and \(T_{i,0}:x_i\mapsto q_0x_i\). For an elliptic kernel \(F_\nu=\sum_{j\ge0}\nu^jF_j\),

\[
\boxed{
T_{i,0}F_\nu=e^{-\nu D_i}F_\nu,\qquad
F_j(q_0x_i)=
\sum_{a=0}^{j}\frac{(-1)^a}{a!}D_i^aF_{j-a}(x_i).
}
\tag{30}
\]

In the original normal coordinate the right operator is \((1-h)^{-D_i/2}\). Thus the normal jet does not hold the theta nome fixed.

For a state of kernel degree at most \(r\), truncated through normal order \(J\), a sufficient fixed-nome nilpotence bound is

\[
(T_{i,0}-1)^{J+r+1}\Psi_r
=0\pmod{h^{J+1}}.
\tag{31}
\]

Indeed \(T_{i,0}=e^{-\nu D_i}T_i\). The dilation difference raises normal order; \(T_i-1\) lowers kernel degree. Euler differentiation does not increase kernel degree. Every product of \(J+r+1\) differences therefore vanishes in this finite filtration. If the state has a Laurent pole of order \(L\) in \(h\), apply this assertion to \(h^L\Psi_r\) through the required shifted order.

Equation (31) provides a finite primitive for a retained jet state. It does not authorize replacing the inherited family by a newly chosen wall cycle. Formula (24), with its original representatives, remains the definition.

To recover \(k_B\) through normal order \(J\), the completed scalar \(\Psi_{s-1}\) is needed through order \(J+s-1\). Expanding parameter-singular branches before their cancellations can require larger intermediate regular-unit jets. No uniform bound on those expanded coefficients follows from (29) or (31).

## Remaining signed-state estimate

Insert (25) into the exact large-block decomposition of batch 60. Every giant connected block is now a finite signed scalar state. The complete \(SU\) factor, internal chain units, original Ward scalar, global nome translation, and original normal projection remain in the final coefficient convolution.

The earlier side and closing-period terms have not been bounded away. They have been evaluated by (24), including the growing Newton corrections and auxiliary-pole residues.

For \(s=\Theta(N)\), however, \(M_B=O(N^2)\). The elliptic coefficient weights and their higher residues can have quadratic exponential size. The path count, kernel count, and bounded defining-chamber winding labels do not control those weights or establish nonvanishing.

The remaining task is quantitative: control the already-signed states \(h^{1-s}\Psi_{s-1}\), and their full large-block coefficient convolution, at the rate needed by the physical reconstruction. A useful norm or cancellation identity must act on the complete transition (24), or on its determinant representation, with the original source and normal extraction retained. No subquadratic giant-block bound, sharp four-charge rate, or universal entropy conclusion is claimed.
