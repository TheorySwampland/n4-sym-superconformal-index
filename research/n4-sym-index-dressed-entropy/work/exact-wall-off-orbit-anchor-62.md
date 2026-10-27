# Exact-wall off-orbit anchor

Batch 62. Baseline: `8d73475`.

Moving the common auxiliary anchor off the physical torsion orbit gives an exact two-coset terminal state space. The anchor-period law and a common additive kernel source give a finite seed-count filtration. In particular, the highest common kernel degree cancels inside the complete seedless torsion block. Anchor differentiation relates the total seeded block to an explicit marked insertion in the seedless block.

The remaining elliptic integration constant is not determined by these identities. It is already nontrivial in the complete rank-two formula. All kernel-pole branches are retained below; no index pressure bound or full neutral-sector cancellation is asserted.

## Anchor and complete period

Keep the full physical wall pair \(W\), Cartan factor \(C\), and

\[
 R=p^{100},\qquad
 G=\{\pm p^k:0\le k<100\}\bmod R^{\mathbb Z},
 \qquad W(Rz)=W(z)=W(1/z).
 \tag{1}
\]

Let \(z_N=1\), \(n=N-1\), and \(F_N=\prod_{i<j}W(z_i/z_j)\). Use the original nested circles \(C_i\) and full-period annuli

\[
 |z_i|=P^{\epsilon_i},\qquad
 \mathcal B_i=\{P^{100+\epsilon_i}<|z_i|<P^{\epsilon_i}\},
 \quad 0<\epsilon_1<\cdots<\epsilon_n<1,
 \quad P=|p|.
 \tag{2}
\]

Choose a common anchor \(b\notin G\) inside every annulus. For example,

\[
 b=i p^2
 \tag{3}
\]

is admissible: its modulus is \(P^2\), and the only points of \(G\) with that modulus are \(\pm p^2\). The identities below hold for generic \(b\) in an open chamber, not only for this example.

With \(X_i=\Phi_R(z_i/b)\), the complete unnormalized period is

\[
 Z_N=
 \oint_{\prod_i\partial\mathcal B_i}
 F_N(z)\prod_{i=1}^nX_i\frac{dz_i}{2\pi iz_i},
 \qquad
 \mathcal I_{SU(N)}=\frac{C^{N-1}}{N!}Z_N.
 \tag{4}
\]

The [finite signed recursion](exact-wall-signed-period-recursion-60.md) applies with this anchor. Its kernel poles must be added to the full physical pole set; they are not removed by moving \(b\).

## Exact two-coset closure

Every terminal coordinate belongs to

\[
 \boxed{G\ \cup\ bG.}
 \tag{5}
\]

A physical moving pole multiplies another coordinate by an element of \(G\). A fixed physical root starts in \(G\), and a genuine kernel-pole seed starts at \(b\). Subsequent contractions preserve the corresponding coset. Derivatives increase pole orders but do not change their locations. In a surviving coordinate description, the only fixed pole classes are therefore \(G\cup bG\), and the only moving classes are \(z_i/z_j\in G\). No additional power \(b^2G\) is generated.

The actual annular representative is still retained. Write \(|b|=P^\beta\). For a fixed \(bG\) point represented by \(b\eta p^k\), choose the unique integer \(\ell\) satisfying

\[
 \epsilon_i<\beta+k+100\ell<100+\epsilon_i,
 \qquad z_i=b\eta p^kR^\ell.
 \tag{6}
\]

For (3), \(\ell=0\) for \(0\le k\le98\) and \(\ell=-1\) for \(k=99\). The physical \(G\) and moving-pole representatives follow the original radius ordering. Every factor \(R^\ell\) changes a kernel by the corresponding integer and is kept in the residue evaluation. Parameter continuation fixes these labels; it does not silently reselect a contour.

Because \(b\notin G\), a cross-coset ratio is never a physical zero or pole. Thus the local homogeneous rational divisor separates into a \(G\) arrangement and a \(bG\) arrangement. Their complete physical interaction is a nonzero regular factor and must still be retained. Kernel poles occur only in the \(bG\) coset, at the actual anchor class.

## Transported anchor-period law

Use the lifted description of a terminal residue path from batch 60: before its contractions it is a residue of

\[
 F_N(z)Q_\gamma(X_1,\ldots,X_n),
 \qquad \deg Q_\gamma\le n,
 \tag{7}
\]

with the inherited local flag and representative labels. Let \(A\) denote its \(G\)-site particles, including the fixed root, and \(B\) its \(bG\)-site particles. Higher derivative residues are included by the lifted form (7).

Continue \(b\mapsto Rb\), transporting every \(bG\) center by \(z_i\mapsto Rz_i\). The full pair and logarithmic measure are unchanged. A \(bG\)-site kernel is unchanged because both its numerator and anchor move. A \(G\)-site kernel increases by one. Therefore the exact branch law is

\[
 \boxed{
 T_b\mathcal R_\gamma[Q]
 =\mathcal R_\gamma[Q(X_A+1,X_B)],
 \qquad T_b:b\mapsto Rb.
 }
 \tag{8}
\]

This coordinate-change proof includes every kernel jet and moving pole representative. It is a meromorphic continuation law, rather than an assertion that all transported centers remain inside the original annuli.

A terminal forest may have several components seeded by genuine kernel-pole residues. Let \(s\) be that number, not the number of particles in \(bG\). Each such component consumes at least one kernel factor at its seed. These consumed factors belong to \(bG\), so they cannot contribute a \(G\)-kernel shift in (8). Thus a complete sector with \(s\) seeded components obeys

\[
 (T_b-1)^{n-s+1}B_s(b)=0.
 \tag{9}
\]

Equivalently it has a unique polynomial form

\[
 B_s(b)=\sum_{r=0}^{n-s}E_{s,r}(b)Y(b)^r,
 \qquad Y(b)=\Phi_R(1/b),\quad T_bY=Y+1,
 \tag{10}
\]

where every coefficient is elliptic in \(b\). Cross-coset physical factors and all their jets are elliptic in \(b\). Kernels at \(G\) sites differ from \(Y\) by elliptic functions, whereas kernels and jets at transported \(bG\) sites are independent of \(b\). This proves (10) directly. Its uniqueness follows by applying arbitrary integer powers of \(T_b\).

## Common-source seed filtration

A separate constant source gives identities at fixed anchor and with the actual incidence unchanged. Replace every auxiliary kernel by \(X_i+u\). Since

\[
 (1-T_i)(X_i+u)=1,
\]

the complete original boundary integral still equals \(Z_N\) for every \(u\). Apply the full recursion with the same replacement in its finite-difference primitives. Group the terminal terms by their number \(s\) of kernel-seeded components, and call these complete sums \(B_s(u;b)\). Then

\[
 \boxed{
 Z_N=\sum_{s=0}^{n}B_s(u;b),
 \qquad \deg_u B_s\le n-s.
 }
 \tag{11}
\]

The degree bound has a local residue meaning. In each seeded component, at least one kernel factor must supply a pole; its constant source \(u\) cannot do so. Distinct seeded trees consume distinct lifted kernel marks. At most \(n\) marks are present in (7).

Consequently,

\[
 \boxed{
 \sum_{s=0}^{n-r}[u^r]B_s(u;b)=0
 \quad(1\le r\le n),
 \qquad
 [u^n]B_0(u;b)=0.
 }
 \tag{12}
\]

The final identity is an internal cancellation of the complete seedless \(G\) sector. It can also be seen before taking residues: replacing all kernels by their constant source leaves the annular boundary integral of the elliptic \(F_N\), which is zero already in one variable. The seeded sectors cannot carry that highest degree.

The lower identities in (12) mix the seedless and seeded sectors. They do not set the seeded block to zero. They also leave the elliptic degree-zero data in (10) undetermined.

## Exact anchor-derivative balance

Differentiate a terminal branch at fixed logarithmic offsets around its moving centers. The correct derivative is \(D_b+\sum_{i\in B}D_i\), where \(D_b=b\partial_b\) and \(D_i=z_i\partial_{z_i}\). Transport cancels the anchor derivative of every \(bG\)-site kernel. Internal physical forces in the transported set cancel pairwise. Define the remaining cross force

\[
 L(z)=z\partial_z\log W(z),
 \qquad
 \Xi_B(z)=\sum_{i\in B}\sum_{j\in A}L(z_i/z_j).
 \tag{13}
\]

The complete transported derivative is

\[
 \boxed{
 D_b\mathcal R_\gamma[Q]
 =\operatorname{Res}_{\gamma,b}
 F_N\left[
 \Xi_B Q-
 \sum_{i\in A\setminus\{N\}}
 D\Phi_R(z_i/b)\,\partial_{X_i}Q
 \right]\prod_{i<N}\frac{dz_i}{z_i}.
 }
 \tag{14}
\]

All local derivative jets are included by differentiating the lifted residue before contraction. Both insertions in (14) are regular at the terminal centers when \(b\notin G\): cross-coset ratios avoid the physical divisor, and \(G\)-site kernels avoid the anchor divisor. The formula therefore preserves the local pole arrangement.

Let \(S(u;b)=\sum_{s\ge1}B_s(u;b)\) be the **complete** seeded block. For the seedless block \(B_0\), the force term in (14) is absent. Define \(\mathcal K_0(u;b)\) to be its complete kernel-gradient insertion, namely the sum of the second term of (14) without its minus sign. The exact full balance is

\[
 \boxed{
 D_bB_0(u;b)=-\mathcal K_0(u;b),
 \qquad D_bS(u;b)=\mathcal K_0(u;b).
 }
 \tag{15}
\]

Thus the seeded block is related to an explicit lower-undifferentiated-kernel insertion in the \(G\) block, with all kernel poles retained. Integrating (15) still needs an elliptic integration constant. Repeated differentiation can raise periodic kernel-jet orders; (15) is a marked-state relation, not a closed scalar rank recurrence.

Global eigenvalue translation does not remove this constant. Scaling every eigenvalue by \(b^{-1}\) sends the distinguished pair \((\text{root},\text{anchor})=(1,b)\) to \((b^{-1},1)\). It changes which coordinate is fixed and which coordinate lacks an auxiliary kernel. Even when the two cosets are interchanged, the root and seed roles are not exchanged within the same inherited expansion. The transported law (14) keeps precisely those distinctions.

## Complete rank-two obstruction

At rank two, with every one of the 67 physical pole levels retained, the exact formula is

\[
 Z_2=W(b)+
 \sum_{k=17}^{83}
 \operatorname{Res}_{z=-p^k}
 W(z)\Phi_R(z/b)\frac{dz}{z}.
 \tag{16}
\]

The entire seeded block is \(B_1=W(b)\), finite and nonzero for \(b\notin G\). The entire seedless block is \(B_0=Z_2-W(b)\). Adding \(u\) contributes \(u\sum\operatorname{Res}W(z)dz/z=0\), so the top source degree cancels exactly as in (12).

Both blocks are nevertheless nonconstant elliptic functions of \(b\). Their derivatives cancel, while their sum retains the unknown constant \(Z_2\). The physical factor is \(C/2\). This full-source example proves that neither the seed filtration nor anchor-period lowering can discard the seeded block or determine the remaining constant by itself.

## Neutral seedless specialization

For a terminal state lying entirely in \(G\), suppose its full occupation is divisor-neutral. The [neutral linear-jet theorem](exact-wall-principal-part-projection-61.md) gives

\[
 F_N^{\mathrm{local}}=c_{\mathrm{loc}}H(t)\,[1+O(t^2)],
 \qquad \deg H=-N,
 \qquad t_N=0.
 \tag{17}
\]

Since the anchor is off \(G\), every kernel is holomorphic at this state. Write the actual representative of particle \(j\) as \(R^{k_j}g_j\). For a lifted polynomial \(Q_\gamma\), its exact linear insertion is

\[
 K_{1,\gamma}(t)=
 \sum_{i<N}
 D\Phi_R(g_i/b)\,
 \left.\partial_{X_i}Q_\gamma\right|_{X_j=\Phi_R(g_j/b)-k_j}t_i.
 \tag{18}
\]

The full local residue is exactly \(c_{\mathrm{loc}}\operatorname{Res}H K_{1,\gamma}\prod_{i<N}dt_i\). In particular it has degree at most \(N-2\) in the undifferentiated kernel values or in the common source \(u\). This one-degree cancellation holds for each such neutral branch, not only after summing the complete seedless sector.

The coefficients in (18) still depend on the inherited Bernoulli marks and flag. The complete unweighted collision identity for a common linear insertion therefore cannot be applied to all these branches as if their \(K_1\) were identical.

The [lifted-kernel norm](exact-wall-lifted-kernel-norm-62.md) bounds these actual coefficients by \(\exp[O(N\log N)]\), including the carried integers \(k_j\). This leaves the marked homogeneous rational residue functional as the remaining quadratic-scale quantity in the neutral seedless sector.

For mixed \(G\) and \(bG\) states, the cross interaction is regular but its individual transverse derivatives need not vanish. Neutrality of one occupation makes its collective spectator product constant; it does not by itself remove every cross derivative of the other particles. Equation (14) retains that cross force. Moreover the \(bG\) kernel poles remain and can permit higher physical jets, exactly as in the anchor-pole limitation of batch 61.

## Scope

Equations (5)--(15) give the complete two-coset closure, its all-jet transported period and derivative laws, and a genuine highest-degree signed cancellation with a seed-count hierarchy. Equation (18) adds the exact neutral seedless specialization. Equation (16) isolates the surviving elliptic integration constant using the full physical pair and all pole branches.

The total seeded block is constrained by (12) and (15), but has not been evaluated or canceled. The marked rational residue norm, the elliptic degree-zero data, and the full large-rank pressure remain unresolved. No isolated positive-pressure family, omitted kernel seed, or numerical rank experiment is used.
