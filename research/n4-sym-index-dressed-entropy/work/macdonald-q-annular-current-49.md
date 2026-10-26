# Annular current exchange and carrier translation

Date: 2026-10-27. Batch 49, starting from `2c8e695`. The complete specialized theta weight is periodic in each gauge variable under multiplication by the physical nome \(q\). Cauchy–Stokes on one actual gauge annulus therefore expresses a finite insertion difference as the full sum of four explicit captured pole families, with inherited lower-dimensional cycles. This is a concrete identity of the physical current. Its backward term is the open-chain residue computed in the [companion exchange note](macdonald-backward-edge-stokes-exchange-49.md).

The forward and backward representatives have the same fused gauge bath but different finite insertions. That difference need not vanish for the original filter. It is nevertheless a cheap monomial translation in a finite joint coefficient norm, provided the shifted bandwidth is retained. Neither this carrier fact nor the annular identity bounds the complete fused bath or proves that the net long-source correction vanishes.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The exact physical current is that of the [batch-47 theta specialization](macdonald-direct-specialized-source-reduction-47.md); the physical circuit orientation is fixed by the [batch-48 winding theorem](macdonald-backward-circuit-winding-48.md). No numerical calculation or old computation is rerun.

## Individually elliptic gauge weight

At \(u=p^2\), \(z=q/(pt)\), define

\[
w(v)=
\frac{\theta(v;q)\theta(v^{-1};q)
\theta(pv;q)\theta(p/v;q)}
{\theta(tv;q)\theta(t/v;q)
\theta(ptv;q)\theta(pt/v;q)},
\qquad
W_N(Z)=\prod_{i<j}w(Z_i/Z_j).
\tag{1}
\]

The complete actual unitary index is

\[
\mathcal I_N^U[F]=\frac{c^N}{N!}
\operatorname{CT}_{\rm phys}F(Z)W_N(Z),
\qquad
c=\frac{(q;q)_\infty^2\theta(p;q)}
{\theta(t;q)\theta(pt;q)}.
\tag{2}
\]

The theta identities imply

\[
\boxed{w(qv)=w(v),\qquad w(v^{-1})=w(v).}
\tag{3}
\]

For example, multiplying \(v\) by \(q\) changes each paired numerator product by \(1/(qv^2)\); the paired denominator product changes by the same factor. Thus \(W_N\) is \(q\)-periodic in each individual coordinate. The finite insertion is not assumed periodic.

Start in the genuine physical chamber

\[
0<|p|,|t|<1,\qquad 0<|q|<|pt|.
\tag{4}
\]

The outer gauge cycle is the ordinary torus. All computations below can first use slightly separated radii and generic parameters so that individual poles are simple, then take the completed limit. Only the complete residue sums are continued when collisions occur.

## Full fundamental-annulus identity

Distinguish \(Y=Z_N\) and write \(Z'=(Z_1,\ldots,Z_{N-1})\). Let

\[
(T_{q,N}F)(Z',Y)=F(Z',qY).
\]

For fixed generic \(Z'\) on its defining cycle, the annulus between the \(Y\)-circle and its \(q\)-multiple contains exactly the four pole representatives

\[
Y=aZ_j,\qquad
a\in\mathcal P:=\left\{t,pt,\frac qt,\frac q{pt}\right\},
\qquad 1\le j<N.
\tag{5}
\]

Higher theta translates are outside this fundamental annulus. The strict inequalities in (4) place all four displayed radii between \(|q|\) and one. The finite Laurent insertion has no additional pole in the annulus, which excludes the coordinate origin.

Using (3) on the inner contour, Cauchy–Stokes gives the exact identity

\[
\boxed{
\begin{aligned}
&\operatorname{CT}_{\rm phys}
\bigl(F-T_{q,N}F\bigr)W_N\\
&\quad=
\sum_{j=1}^{N-1}\sum_{a\in\mathcal P}
\operatorname{CT}^{(a,j)}_{\rm inh}
\operatorname{Res}_{Y=aZ_j}
\left[F(Z',Y)W_N(Z',Y)\frac{dY}{Y}\right].
\end{aligned}
}
\tag{6}
\]

Ordinary positively oriented residues are used. The outer-minus-inner annulus orientation supplies the plus sign on the right. The notation \(\operatorname{CT}_{\rm inh}^{(a,j)}\) retains the remaining cycle obtained from that residue of the original torus. It is not a newly selected compact cycle at an exterior parameter value.

Equation (6) first holds as an ordinary iterated contour identity on (4). Therefore its meromorphic continuation is an identity of the complete physical current, including continued spectator residues and confluent limits. Multiplying by \(c^N/N!\) restores the normalization (2). Applying the completed source residue on \(qt^\ell=1\) preserves (6); no one of its four families is dropped in that operation.

## Exact fused residue

Write \(Q=(q;q)_\infty\) and \(\theta(x)=\theta(x;q)\). Put

\[
\kappa_a=\operatorname{Res}_{v=a}w(v)\frac{dv}{v}.
\]

At generic parameters,

\[
\begin{aligned}
\kappa_t
&=-\frac{\theta(t)^2\theta(pt)\theta(p/t)}
{tQ^2\theta(t^2)\theta(pt^2)\theta(p)},\\
\kappa_{pt}
&=-\frac{\theta(t)\theta(pt)^2\theta(p^2t)}
{t^2Q^2\theta(p)\theta(pt^2)\theta(p^2t^2)},\\
\kappa_{q/t}&=-\kappa_t,
\qquad
\kappa_{q/(pt)}=-\kappa_{pt}.
\end{aligned}
\tag{7}
\]

The last line follows from both symmetries in (3), with inversion reversing the logarithmic residue. The first two formulas follow from \(\theta'(1;q)=-Q^2\) and \(\theta(x^{-1};q)=-x^{-1}\theta(x;q)\).

Consequently each right-hand term of (6) is the inherited period of the explicit fused form

\[
\boxed{
\kappa_a\,
F(Z',aZ_j)\,
W_{N-1}(Z')
\prod_{k\ne j}^{N-1}w(aZ_j/Z_k)
\prod_{k=1}^{N-1}\frac{dZ_k}{Z_k}.
}
\tag{8}
\]

This retains the full source-dependent gauge bath. It is generally not the ordinary rank-\(N-1\) index: the distinguished anchor \(Z_j\) still carries the extra interactions in (8), and its cycle is inherited.

The companion note evaluates the backward representative \(Y=ptX/q\), which is a \(q\)-translate of \(Y=ptX\). The complete paired residue coefficient at both representatives is \(\kappa_{pt}\). Periodicity gives the same fused bath at both points, so their residue-form difference is exactly

\[
\boxed{
\kappa_{pt}\,\mathcal W_{m fused}(X,Z')
\bigl[F(X,ptX/q,Z')-F(X,ptX,Z')\bigr],
}
\tag{9}
\]

with the logarithmic remaining measure understood. Their cycle comparison is the full Stokes relation, including the other poles crossed in the annulus; equation (9) alone does not identify two separately transported fibers. In the Frobenius expansion, this captured backward residue cancels the adjacent forward first-layer denominators and leaves their Kronecker numerators. Thus it is explicitly a lower-dimensional open-chain contribution, not an abstract support term.

## Literal filter difference

For a distinguished letter \(Y\), set

\[
A=\sum_{i\ne N}Z_i,\qquad
B=\sum_{i\ne N}Z_i^{-1},\qquad
X_1(Y)=AB+1+YB+Y^{-1}A.
\tag{10}
\]

For the unchanged original insertion \(F=f_N(X_1)\), the difference in (9), with \(\gamma=ptX\), is exactly

\[
f_N\!\left(AB+1+\frac\gamma q B+\frac q\gamma A\right)
-f_N\!\left(AB+1+\gamma B+\frac1\gamma A\right).
\tag{11}
\]

It is generally a nonzero finite Laurent polynomial. The original binomial degree, threshold, and all marks remain unchanged; no coefficientwise absolute replacement of the filter has been made. The identity shows why a blanket assertion that the backward boundary term vanishes for every insertion is unavailable.

Conversely, nonzero expression (11) does not prove that the final long-source rank formula has a nonzero correction. The other terms of (6), their inherited cycles, and their completed source residues can still cancel it. No individual boundary density is equated with \(R_{N,\ell}-\widetilde R_{N,\ell}\).

## Cheap finite carrier translation

Let \(P\) be a finite Laurent polynomial in \(q\), other fugacities, and the gauge letters. Equip it with the unweighted joint coefficient norm. The substitution

\[
T_{q^{-1},i}:Z_i\longmapsto q^{-1}Z_i
\]

maps the exponent lattice by
\((d,k_i)\mapsto(d-k_i,k_i)\), an invertible integer map. Therefore

\[
\boxed{
\|T_{q^{-1},i}P\|_1=\|P\|_1,
\qquad
\|(T_{q^{-1},i}-1)P\|_1\le2\|P\|_1.
}
\tag{12}
\]

Fusing one letter with a fugacity monomial times another letter is an integer exponent map that can identify monomials. Such identifications can only decrease this absolute coefficient norm. Thus the finite carrier in (9) costs at most a factor two before normal-variable weights are introduced. This transfers an existing carrier estimate; it does not make the original filter's unprocessed coefficient expansion small.

The bandwidth must be retained. If the distinguished gauge exponent lies in \([-K,K]\) and the original nome band is \([0,D]\), the shifted carrier can occupy \([-K,D+K]\). To extract an output window through degree \(D\) after multiplication by an analytic bath, bath coefficients through \(D+K\) may be needed. Projecting to the old window before the substitution would lose terms.

For the physical depth-one coordinates

\[
t=-p^{-1}s,\qquad h=1-s^2,\qquad q=-sz,
\]

the two fibers in (9) are particularly simple:

\[
Y_{m forward}=-sX,
\qquad Y_{m backward}=z^{-1}X.
\tag{13}
\]

On the normal Wiener radius \(\rho_h=c_0/N^2\), put
\(\Sigma=(1-\rho_h)^{-1/2}\). The norm of \(s^k\) is at most \(\Sigma^{|k|}\). Thus, for \(|k|\le K\), the single fiber difference has carrier cost at most

\[
1+\Sigma^K=e^{O(1)}
\quad\text{when }K=O(N^2).
\tag{14}
\]

The source bandwidth is enlarged by at most \(K\). If instead the exterior source wall is imposed first, with even \(\ell\), then

\[
q=p^\ell s^{-\ell},\qquad
Y_{m backward}=-p^{-\ell}s^{\ell+1}X.
\tag{15}
\]

A single pairing then shifts the nome band by at most \(\ell K=O(N^3)\) and has normal carrier cost at most

\[
\Sigma^K+\Sigma^{(\ell+1)K}=e^{O(N)}.
\tag{16}
\]

The unweighted Laurent exponent translation itself has no exponential cost. The larger band and the normal weights in (15) must nevertheless be retained when this carrier is multiplied by the actual bath.

Equations (12)–(16) do not bound the full source-dependent fused kernel in (8), denominators generated by subsequent captures, or the total effect of a long chain of translated captures. No arbitrary-rank normal-current estimate follows by assigning those remaining factors norm one.

## Exact remaining task

The identities above perform an actual backward-to-forward exchange with a finite insertion difference and all annular residue families retained. They avoid a fixed-degree current assumption and do not replace the inherited contour by a fresh torus. They also show that retaining the finite insertion difference need not itself cost quadratic entropy in a previously controlled carrier norm.

To conclude the long-source rank identity, one still needs to assemble the inherited fused currents in the complete source residue of (6), including repeated captures and overlapping attachments to the canonical block. The local chain-cut identity supplies a concrete operation for that assembly; the shift estimate supplies its finite-carrier cost. The full fused-bath norm and the net attached correction remain open. Pure companion confluence at the normal wall remains separate.
