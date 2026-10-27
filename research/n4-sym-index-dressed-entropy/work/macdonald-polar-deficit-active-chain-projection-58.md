# Exact active-chain projection at fixed polar deficit

Batch 58, starting from `4d1f018`. A prescribed polar layer of the actual even-chain current has an exact finite expansion on a bounded number of active chains, even when the original chain population is macroscopic. The expansion is performed in the original defining period, before any contour deformation. Every inactive center becomes a flat constant-term projector on the complete original Ward-transformed carrier. Its normal dependence, original rank, threshold, and source dependence remain present.

If the original chains have lengths \(k_i=2\ell_i\), total length \(N\), and population \(c\), put \(\delta_0=N/2-c\). At the layer \(h^{-N/2+d}\), only signed interaction graphs and scalar marks of total cost at most \(t=d-\delta_0\) contribute. Their active support has at most \(2t\) chains and total physical length at most \(4d-2\delta_0\). This is an exact projection theorem for this component family; it does not identify that family with all neutral geometries of the full index.

The [entry](../ENTRY.md) and the report's current batch-57 section were read. The style-markdown skill is used. The contour input is the [actual inherited recursion](macdonald-inherited-nested-separator-recursion-57.md), including its complete forest tubes, original side labels, and absence of nonzero nome captures. No numerical calculation, old rerun, or independent review was used.

## Normalized original period

Use the original normal coordinate and full source,

\[
\tau=pt=-s,\qquad s=(1-h)^{1/2},\qquad q=-sz.
\tag{1}
\]

Let \(C_i\) be the original labels in chain \(i\), with letters

\[
Z_{i,a}=\tau^a x_i,\qquad 0\le a<k_i,
\qquad k_i=2\ell_i,\qquad \sum_i k_i=N.
\tag{2}
\]

Write \(F_h(\boldsymbol x)\) for the restriction of the entire original finite carrier after its exact history-dependent Ward operator. It is a finite Laurent polynomial in the anchors, with normal-holomorphic scalar coefficients at generic physical fugacities. In particular, the Ward multipliers \((1-q^a)^{-1}\), with the established negative-charge rewrite, are holomorphic here. Their dependence on all original labels is retained.

The actual captured current, before its original incidence and Weyl normalization are attached, is

\[
\mathcal J^U_{\boldsymbol k}[F]
=\left(\prod_{i=1}^cG_{k_i}\right)
\operatorname{CT}_{\Gamma^0}
\left[\prod_{i<j}B_{k_i,k_j}(x_i/x_j)\,F_h(\boldsymbol x)\right],
\qquad
\mathcal J^{SU}_{\boldsymbol k}=c_{\rm ab}^{-1}\mathcal J^U_{\boldsymbol k}.
\tag{3}
\]

Here \(\Gamma^0\) is the original nearby root torus in the defining chamber, followed by its inherited continuation. The complete abelian current \(c_{\rm ab}\) is divided out once. Its inverse is normal-holomorphic at generic fugacities and is kept until the final extraction.

The exact two-chain formula and internal scalar give

\[
B_{k_i,k_j}\big|_{h=0}=p^{2k_i k_j},
\qquad
g_{k_i}:=\left.hG_{k_i}\right|_{h=0}
=\frac{(-1)^{\ell_i+1}}{\ell_i}p^{k_i^2}.
\tag{4}
\]

Define the normal units and their differences by

\[
\widehat B_{ij}=p^{-2k_i k_j}B_{k_i,k_j},
\qquad D_{ij}=\widehat B_{ij}-1,
\qquad A_i=\frac{hG_{k_i}}{g_{k_i}}-1.
\tag{5}
\]

Thus \(A_i=O(h)\), while \(D_{ij}=O(h)\) as a meromorphic function away from its wall divisors. The latter pointwise statement alone is insufficient to estimate an inherited period; the contact argument below establishes the corresponding current valuation.

The scalar wall factor combines exactly:

\[
\left(\prod_i g_{k_i}\right)
\left(\prod_{i<j}p^{2k_i k_j}\right)
=p^{N^2}\gamma_{\boldsymbol k},
\qquad
\gamma_{\boldsymbol k}=\prod_i\frac{(-1)^{\ell_i+1}}{\ell_i}.
\tag{6}
\]

In particular, the physical nome translation is still \(p^{N^2}\).

## Finite signed graph identity

Let \(G\) range over simple graphs on the labeled set \([c]\); isolated vertices are omitted from its support \(V(G)\). Write

\[
D_G=\prod_{\{i,j\}\in E(G)}D_{ij},
\qquad
\rho(G)=|V(G)|-\kappa(G),
\qquad \rho(\varnothing)=0,
\tag{7}
\]

where \(\kappa(G)\) counts its nontrivial connected components. Before taking any period,

\[
\prod_i(1+A_i)\prod_{i<j}(1+D_{ij})
=\sum_{S\subseteq[c]}\sum_G A_S D_G,
\qquad A_S=\prod_{i\in S}A_i.
\tag{8}
\]

This is a finite identity at each \(N\). A graph factor is the complete signed product of the differences in (5); replacing those differences by an absolute bath destroys the identity.

For \(T\subseteq[c]\), let

\[
P_{T^c}F_h
=\prod_{i\notin T}\operatorname{CT}_{x_i}F_h,
\tag{9}
\]

where the constant terms are flat Laurent coefficient projectors. For a term \((S,G)\), take \(T=S\cup V(G)\). All factors outside \(F_h\) are then independent of the inactive anchors. Fubini on the original defining torus gives the exact term

\[
\mathscr T_{S,G}[F]
=A_S\operatorname{CT}_{\Gamma^0_T}
\left[D_G\,P_{T^c}F_h\right].
\tag{10}
\]

The inactive torus can be changed to unit radii because it extracts a finite Laurent coefficient and has no remaining gauge denominator. The active torus keeps its original inherited prescription. Continuing the finite identity from that chamber yields

\[
\boxed{
\mathcal J^{\mathsf G}_{\boldsymbol k}[F]
=h^{-c}p^{N^2}\gamma_{\boldsymbol k}\,
Q_{\mathsf G}(h,p,z)
\sum_{S\subseteq[c]}\sum_G\mathscr T_{S,G}[F],
\qquad
Q_U=1,\quad Q_{SU}=c_{\rm ab}^{-1}.
}
\tag{11}
\]

No spectator contour is removed after an uncontrolled selection of residue flags. Its removal in (10) precedes every deformation and follows directly from (8).

## Current valuation of a signed graph

The key fact is

\[
\boxed{
\operatorname{CT}_{\Gamma^0_T}
\left[D_G\,H_h\right]
=O\bigl(h^{\rho(G)}\bigr)
}
\tag{12}
\]

for every normal-holomorphic finite Laurent carrier \(H_h\). The statement includes all inherited contacts and full source dependence.

Apply the batch-57 actual recursion to this graph period. The poles of \(D_{ij}=\widehat B_{ij}-1\) are among the poles of the original bath \(B_{k_i,k_j}\). Removing edges adds no pole location, and subtracting one can only cancel poles. Thus the same original-factor envelope and nested separators apply. Each actual contact has a witness edge of \(G\) joining two current components. A terminal contact flag determines a forest \(\mathcal F\subseteq G\), of rank \(r\), followed by the separated surviving root periods.

The complete contact is represented by the original-factor forest tube, with all dependent divisors retained. Earlier capture loops are smaller than later ones, as in batch 57. This realizes the actual ordered residue, including every confluent derivative, without expanding it into derivative terms.

For completeness, individual even-chain pairs already have the local balance needed on this tube. For \(k\ge l\), their exact formula is

\[
\begin{aligned}
B_{k,l}(v)
={}&t^{-2kl}
\frac{\theta(v)\theta(\tau^{k-l}v)}
{\theta(\tau^{-l}v)\theta(\tau^k v)}\\
&\times\prod_{b=1}^{l}
\frac{\theta(p\tau^{k-b}v)}{\theta(p\tau^{-b}v)}
\prod_{b=1}^{l}
\frac{\theta(\tau^{1-b}v/p)}{\theta(\tau^{k+1-b}v/p)}.
\end{aligned}
\tag{13}
\]

All theta functions have nome \(q=-sz\). In each displayed ratio, the numerator and denominator slopes differ by an even integer. Consequently their zero counts agree at every \(p\)-height and parity. Replacing \(v\) by a forest monomial times its logarithmic tube displacement shifts the classes together and preserves this balance separately for this pair.

Set \(\nu=\log s\). Every theta factor reaching the even zero-height wall has the form \(\theta(e^{\nu L})=\nu L\,U\), where \(U\) is a holomorphic unit. The complete tube avoids \(L=0\), including dependent divisors. The equal zero counts in (13) cancel every power of \(\nu\) inside each \(\widehat B_{ij}\). Therefore each internal-component factor \(\widehat B_{ij}\), and also its difference \(D_{ij}\), is \(O(1)\) on the complete scaled tube. The \(r\) logarithmic integration measures supply \(\nu^r\), hence \(h^r\) times a holomorphic unit.

If an edge of \(G\) joins distinct surviving forest components, their separated root ratio avoids the wall divisor. On a fixed generic terminal root torus and its tube neighborhood, \(\widehat B_{ij}\) is normal-holomorphic with value one at \(h=0\). Thus each such edge supplies an additional explicit factor \(h\). Let \(e_{\rm cross}\) be the number of these edges, counted before any contraction simplifies parallel edges. The complete terminal functional is therefore

\[
O\bigl(h^{r+e_{\rm cross}}\bigr).
\tag{14}
\]

This proof keeps the differences on the tube; subtraction does not require a separate balance assertion for a rationally combined numerator. It also avoids a derivative expansion that could obscure the explicit factors of \(h\).

Contracting the forest \(\mathcal F\) gives a graph with \(e_{\rm cross}\) nonloop edges, possibly parallel. Graphic rank obeys

\[
\rho(G)=r+\rho(G/\mathcal F)
\le r+e_{\rm cross}.
\tag{15}
\]

Equations (14)--(15) prove (12) for every actual terminal flag and hence for their finite signed sum. The argument can first be made at generic fixed \(p\) and sufficiently small \(z\), with fixed separated terminal root radii near \(h=0\). Meromorphic continuation then proves the coefficient identity for the inherited physical germ. It does not redefine a root cycle at the wall.

Multiplication by the scalar marks now gives

\[
\boxed{
\mathscr T_{S,G}[F]
=h^{w(S,G)}\mathscr R_{S,G}[F],
\qquad
w(S,G)=|S|+\rho(G),
}
\tag{16}
\]

where \(\mathscr R_{S,G}\) is normal-holomorphic. Its scalar fugacity poles and its complete signed contact data are retained.

## Exact polar-layer truncation

Put

\[
\delta_0=\frac N2-c=\sum_i(\ell_i-1),
\qquad t=d-\delta_0.
\tag{17}
\]

If \(t<0\), the layer \([h^{-N/2+d}]\mathcal J^{\mathsf G}_{\boldsymbol k}\) vanishes. If \(t\ge0\), (11) and (16) give

\[
\boxed{
\begin{aligned}
[h^{-N/2+d}]\mathcal J^{\mathsf G}_{\boldsymbol k}[F]
={}&p^{N^2}\gamma_{\boldsymbol k}
[h^t]\Bigl[Q_{\mathsf G}(h,p,z)\\
&\times\sum_{\substack{S\subseteq[c],\ G\\|S|+\rho(G)\le t}}
A_S\operatorname{CT}_{\Gamma^0_T}
\left[D_G\,P_{T^c}F_h\right]\Bigr],
\qquad T=S\cup V(G).
\end{aligned}
}
\tag{18}
\]

All omitted terms vanish at the requested normal order. Equation (18) is valid with the original normal coordinate \(h\); the auxiliary \(\nu\) only proved its valuation. In the normalized form (16), a term requires at most \(t-w(S,G)\) further normal derivatives, including derivatives of the full carrier and the abelian inverse.

Every nontrivial connected component on \(v\ge2\) vertices has rank \(v-1\ge v/2\). Hence

\[
|V(G)|\le2\rho(G),
\qquad
|T|\le |S|+2\rho(G)\le2t.
\tag{19}
\]

The physical length of those active chains obeys

\[
\begin{aligned}
N_T:=\sum_{i\in T}k_i
&=2|T|+2\sum_{i\in T}(\ell_i-1)\\
&\le4t+2\delta_0
=4d-2\delta_0
\le4d.
\end{aligned}
\tag{20}
\]

This is uniform in the total population \(c\). In particular it applies to \(c=N/2\) dimers, where \(\delta_0=0\), and to any mixture of longer even chains whose excess is permitted by the requested deficit.

The marks \(A_i\) are scalar, so marking a center is a bookkeeping choice for a uniform active-block representation; it introduces no gauge interaction. Factoring their complete product outside the graph expansion gives an equivalent identity with fewer active anchors. The explicit marked version records the same normal-order budget for both kinds of factors.

## The spectator projector retains the original filter

Write the already assembled original-label Ward carrier as

\[
\mathcal O_{\mathfrak h}F_0(Z)
=\sum_{\boldsymbol a}f_{\boldsymbol a}(q)Z^{\boldsymbol a},
\qquad
\kappa_i(\boldsymbol a)=\sum_{a=0}^{k_i-1}a_{i,a}.
\tag{21}
\]

After the chain restriction (2), (9) is exactly

\[
\boxed{
P_{T^c}F_h
=\sum_{\substack{\boldsymbol a\\\kappa_i(\boldsymbol a)=0\ (i\notin T)}}
f_{\boldsymbol a}(-sz)
\tau^{\sum_{i,a}a\,a_{i,a}}
\prod_{i\in T}x_i^{\kappa_i(\boldsymbol a)}.
}
\tag{22}
\]

Thus inactive anchors disappear, but the original-label coefficients, internal chain heights, and full normal dependence remain. In particular, a spectator of zero total anchor charge can still contribute normal derivatives through its internal power of \(\tau\).

Equivalently, the spectator projector is the product of original-label zero-charge projectors \(E_{C_i}\), followed by chain restriction. Those projectors commute with every original-label Ward multiplier and zero-charge decision. They have norm at most one in the assembled gauge Fourier \(\ell^1\) norm. The projection therefore preserves the batch-53 bound on the full original filter without a monomialwise binomial estimate.

No replacement of the original rank \(N\), degree, threshold, mark, or Ward history by the active length \(N_T\) occurs in (22). The resulting carrier is a projected rank-\(N\) carrier acting on an active current. It need not be a filter naturally defined at rank \(N_T\), and its normal jets need not equal derivatives of a raw paired-alphabet wall value.

For example, at \(t=0\) only the empty graph and empty scalar subset occur, and the answer involves \(P_{[c]}(F_h|_{h=0})\), with every center projected. At \(t=1\), besides the scalar and carrier jets, the only graph contributions are single pairs \(D_{ij}\), whose leading current acts on \(P_{\{i,j\}^c}(F_h|_{h=0})\). This exhibits the two-active-chain bound while retaining the global original-label filter. Here \(F_h|_{h=0}\) means the wall value after the entire Ward operator and chain restriction; it is not the raw original polynomial \(F_0\) from (21).

## Finite assembly and scope

A crude count of all retained labeled pairs \((S,G)\) follows by selecting their active set:

\[
\#\{(S,G):|S|+\rho(G)\le t\}
\le
\sum_{v=0}^{\min(c,2t)}
\binom cv\,2^v\,2^{\binom v2}.
\tag{23}
\]

For \(t\ge1\), its logarithm is \(O(t\log(c+1)+t^2)\). This intentionally overcounts: many displayed graphs fail the rank restriction. It already replaces an untruncated population-size graph count by a deficit-size count.

Each retained active graph inherits exactly the original generic radius ordering. The batch-57 recursion applies with missing edges, with all actual complete poles grouped. Zero-slope contacts keep their original side indicator, and the same nested-separator invariant excludes every nonzero nome capture. Dense cycles are retained inside the complete residue form; they are not discarded when a spanning forest witnesses its constraints.

Finite source windows, nome coefficient windows, and the full \(SU\) scalar extraction may be applied to (18) afterward. The identity itself imposes no degree or window restriction. The companion [finite-jet bound](macdonald-polar-deficit-finite-jet-bound-58.md) estimates the active graph current together with the projected original carrier and the normal order requested in (18), using the [root-flow band lemma](macdonald-finite-jet-root-flow-band-58.md). The projection theorem here establishes its exact inherited decomposition and active-size input.

This advances the even-chain component family at its macroscopic-population end. It neither supplies a physical decomposition into even chains for every terminal geometry nor proves a bound for the complete physical index.
