# Sharp source cost of a native wavefront cycle

Date: 2026-10-23. A legal, repeatable determinant-shift word attains the full source constant \(\pi^2/2\) at the anisotropic native corner. Its paired forward/reverse word attains \(\pi^2\). Thus the strict improvement required by the corner criterion cannot follow from a bound on every individual complete word, from positive path majorization, or from a diagonal shape gauge applied to that majorization. The initial thermal weight does not remove this obstruction. Cancellation in a complete creation coefficient or in the signed physical packet remains available. The derivation awaits independent review.

This strengthens the positive but subthreshold constant in [the repeated whole-block word](ward-native-repeated-column-word.md). The new word processes a fixed row offset across all blocks before advancing to the next offset.

## Legal wavefront word

Use the ordinary native \(P\)-basis edge and its balanced version from [the creation shuffle](ward-native-creation-shuffle.md):

\[
M_{\mu+\mathbf1_i,\mu}
=\prod_{j<i}F(\mu_j-\mu_i,i-j),
\qquad
F(a,d)=\frac{(1-h^au^{d-1})(1-h^{a-1}u^{d+1})}
{(1-h^au^d)(1-h^{a-1}u^d)}.
\tag{1}
\]

Take integers \(K,L\ge1\), set \(N=KL\), and let \(\nu\) have \(K\) consecutive blocks of height \(L\), with lengths \(K-1,K-2,\ldots,0\). Number blocks from the top by \(b=0,\ldots,K-1\), and row offsets inside each block by \(k=0,\ldots,L-1\).

For each \(k\), in increasing order, add one box to row \(bL+k+1\) for every block \(b\), processing those blocks from bottom to top. This is legal. Within a block, every previously processed row is longer by one; a row immediately above the block has original length at least one greater, whether or not it has already been processed. No lower-row addition can violate the remaining partition inequalities.

Every row is increased once, so the endpoint is \(\nu+(1^N)\). The same word can repeat indefinitely because all row differences return to their original values.

At the instant row \(i=bL+k+1\) is added, its difference from any upper row at distance \(d\) is exactly

\[
\mu_{i-d}-\mu_i=\left\lceil\frac dL\right\rceil,
\qquad 1\le d<i.
\tag{2}
\]

Indeed, in every upper block the first \(k\) rows have already been raised, while the remaining rows have not. Their two difference values agree precisely with the two values of the ceiling in (2). Earlier rows in the active block give difference one.

Define

\[
c_m(h,u)=\prod_{d=1}^{m}F\!\left(\left\lceil\frac dL\right\rceil,d\right),
\qquad c_0=1.
\tag{3}
\]

The ordinary edge at row \(i\) is \(c_{i-1}\). The balanced edge has the exact form

\[
\widetilde M_{\mu+\mathbf1_i,\mu}
=\sqrt{c_{i-1}c_{N-i}}.
\tag{4}
\]

For the lower factor, every lower block has already processed its offset \(k\), so its first \(k+1\) rows have been raised; this gives \(\mu_i-\mu_{i+d}+1=\lceil d/L\rceil\). All square roots have analytic constant term one. Multiplying (4) over the complete word therefore yields the same exact weight as in ordinary coordinates:

\[
\boxed{
\mathcal V_{K,L}(h,u)=\prod_{m=0}^{KL-1}c_m(h,u).
}
\tag{5}
\]

Alternatively, the finite Gram coefficient is invariant under determinant translation, so the complete balancing factor is one. After \(T\) repetitions the balanced word has weight \(\mathcal V_{K,L}^{\,T}\) and source degree \(r=TN\).

## Complete block product

Put

\[
H=e^{-\beta},\qquad U=e^{-\delta},\qquad
h=-H,\qquad u=Ue^{i\pi/L},\qquad
x=hu^L=HU^L=e^{-s},\qquad s=\beta+L\delta.
\tag{6}
\]

Telescoping (3) on a complete distance block gives

\[
c_{bL}=\prod_{a=0}^{b-1}T_a,
\qquad
T_a=\frac{(1+Hx^a)(1+U^Lu x^a)}
{(1-x^{a+1})(1-ux^a)}.
\tag{7}
\]

The infinite product exists at every fixed strict pair of radii:

\[
c_\infty
=\prod_{a\ge0}T_a
=\frac{(-H;x)_\infty(-U^Lu;x)_\infty}
{(x;x)_\infty(u;x)_\infty}.
\tag{8}
\]

A partial distance block costs only four factors. For \(0\le k<L\), direct telescoping gives

\[
\boxed{
c_{bL+k}=c_{bL}\,
\frac{1+Hx^b}{1+Hx^bu^k}
\frac{1-x^bu^{k+1}}{1-x^bu}.
}
\tag{9}
\]

The first two monomials have magnitude at most \(H\), and the last two at most \(U\). Consequently the logarithmic modulus of the quotient in (9) is bounded in absolute value by

\[
2\log\frac2{1-H}+2\log\frac2{1-U}.
\tag{10}
\]

In particular, no assumption about the relative size of \(\beta\) and the phase \(\pi/L\) is needed for this partial-block estimate.

## Infinite-product limit

Take the prescribed type of corner

\[
\beta=\frac c\theta,\qquad
\delta=\frac12\theta^{-\kappa},\qquad
c>0,\quad\kappa>1,
\qquad
L=\left\lfloor\sqrt{\frac\beta\delta}\right\rfloor.
\tag{11}
\]

Then \(L\to\infty\), \(L\delta=o(\beta)\), and \(s/\beta\to1\). Expanding the logarithm of (8), with the analytic logarithm at each factor, gives the exact real series

\[
\log|c_\infty|
=\sum_{n\ge1}
\frac{
(-1)^{n+1}\bigl(H^n+U^{Ln}\operatorname{Re}u^n\bigr)
+x^n+\operatorname{Re}u^n
}{n(1-x^n)}.
\tag{12}
\]

For every fixed \(n\), the numerator tends to \(2(-1)^{n+1}+2\), and \(\beta/(1-x^n)\to1/n\). On \(n\beta\le1\), the absolute value of the summand after multiplication by \(\beta\) is at most a constant times \(n^{-2}\). On \(n\beta>1\), the full tail is bounded by

\[
O\!\left(\beta\sum_{n>1/\beta}\frac{H^n+U^n}{n}\right)
=O\!\left(\beta+\beta\log\frac\beta\delta\right)=o(1).
\tag{13}
\]

Thus dominated convergence on the first range followed by (13) proves

\[
\boxed{
\beta\log|c_\infty|
\longrightarrow4\sum_{n\text{ odd}}\frac1{n^2}
=\frac{\pi^2}{2}.
}
\tag{14}
\]

This argument permits \(\pi/L\) to exceed \(\beta\). Only \(L\to\infty\) and \(L\delta=o(\beta)\) are used.

## Finite rank and complete word

Choose

\[
K=\left\lceil\beta^{-1}\log(1/\beta)\right\rceil,
\qquad N=KL,
\tag{15}
\]

for sufficiently small \(\beta\). Put \(e_a=\log|T_a|\). From (7),

\[
\left|
\frac1K\sum_{b=0}^{K-1}\log|c_{bL}|-\log|c_\infty|
\right|
\le\frac1K\sum_{a\ge0}(a+1)|e_a|.
\tag{16}
\]

The term \(e_0\) is \(O(\log\theta)\). For \(a\ge1\), each monomial in \(T_a\) has magnitude at most \(e^{-sa}\), so

\[
|e_a|\le4[-\log(1-e^{-sa})].
\]

The elementary geometric sums give the explicit bound

\[
\begin{aligned}
\sum_{a\ge1}(a+1)[-\log(1-e^{-sa})]
&=\sum_{n\ge1}\frac1n
\left[\frac{e^{-sn}}{(1-e^{-sn})^2}
+\frac1{e^{sn}-1}\right]\\
&\le\frac{\zeta(3)}{s^2}+\frac{\zeta(2)}s.
\end{aligned}
\tag{17}
\]

Multiplying (16) by \(\beta\), its error is therefore \(O((K\beta)^{-1})+o(1)=o(1)\). Averaging (9) over the remaining offsets costs only \(O(\beta\log\theta)=o(1)\) by (10). Combining (5), (14), and (16) proves

\[
\boxed{
\frac\beta N\log|\mathcal V_{K,L}(h,u)|
\longrightarrow\frac{\pi^2}{2}.
}
\tag{18}
\]

The rank grows only as \(N=O(\theta^{(\kappa+1)/2}\log\theta)\), and hence \(\beta\log N\to0\). The chosen parameter point lies on the physical native torus: with \((h,u)=(t_{\rm orig}u_{\rm orig}w,t_{\rm orig})\), take \(t_{\rm orig}=u\), \(u_{\rm orig}=U\), and \(w=h/(uU)\). Their moduli are \(U,U,e^{2\delta-\beta}\).

## Word and gauge obstruction

Suppose every complete legal word of degree \(r\), with arbitrary endpoints, obeyed

\[
\|\operatorname{wt}(\sigma)\|_{H,U}
\le A_{\theta,N}\,N^{ar}B_\theta^r,
\tag{19}
\]

where \(a\) is fixed and \(A_{\theta,N}<\infty\) is independent of \(r\). Fix \(\theta\), hence \(N\), before letting the repetition count \(T\) tend to infinity. Evaluation on the parameter torus and (5) imply

\[
|\mathcal V_{K,L}|^T
\le A_{\theta,N}N^{aTN}B_\theta^{TN}.
\]

Thus \(N^aB_\theta\ge|\mathcal V_{K,L}|^{1/N}\), and (18) proves

\[
\boxed{
\liminf_{\theta\to\infty}\beta\log B_\theta
\ge\frac{\pi^2}{2}.
}
\tag{20}
\]

An arbitrary fixed-rank prefactor cannot absorb this persistent source cost. The same obstruction applies to an individual row-normalized inversion product: the canonical row coefficient and its reciprocal have only a source-independent fixed-rank cost, as proved in the creation-shuffle note.

There is a gauge-invariant operator interpretation. Reduce every partition by subtracting its smallest part. The selected determinant word then becomes a closed \(N\)-step cycle on the resulting boundary shapes. Any finite nonzero diagonal shape gauge multiplies the edge factors by successive ratios whose product around this cycle is one. The coefficient-majorant transfer therefore retains a cycle product at least \(|\mathcal V_{K,L}|\); any bounded positive weighted \(\ell^p\) realization has spectral radius at least \(|\mathcal V_{K,L}|^{1/N}\). The result does not depend on a bound for the gauge condition number. For gauges on full partitions with uniformly bounded endpoint ratios, the same conclusion follows by repetition.

The corresponding one-step norm obstruction also holds for the actual complex boundary symbol \(L(1)=B+T^\dagger\) from [the layer decomposition](corner-native-layer-source-packet.md), before coefficient majorization. Each selected edge is a distinct matrix entry: the two layer blocks change boundary degree by \(1\) and \(1-N\), respectively. Under any diagonal similarity, the product of these selected entries remains \(\mathcal V_{K,L}\). Their largest modulus is therefore at least \(|\mathcal V_{K,L}|^{1/N}\), and each induced weighted \(\ell^p\) operator norm dominates every entry in its normalized coordinates. This excludes a strict-constant single-step norm bound obtained by a diagonal shape gauge. It does not lower-bound the spectral radius of the actual complex symbol, whose powers may cancel, or exclude a non-diagonal norm.

## Paired path and thermal bath

Take the selected creation word repeated \(T\) times and its exact reverse as an annihilation word. The finite Gram ratio between its endpoints is one, so its normally ordered paired weight is exactly

\[
\mathcal V_{K,L}^{\,2T}.
\tag{21}
\]

This is a legal selected history in \(A_N^{TN}M_N^{TN}\), not an alternating edge bounce. Every diagonal gauge, including a degree gauge or an unbounded shape gauge for which the relevant operators exist, cancels around this full closed history.

For example, let a positive paired-path envelope sum

\[
\mathcal E_{N,r}(Q;H,U)
=\sum_{\nu}Q^{|\nu|}
\sum_{\substack{\sigma,\tau:\text{ legal creation words}\\
\text{same initial and final partition},\ |\sigma|=|\tau|=r}}
\|\operatorname{wt}(\sigma)\|_{H,U}
\|\operatorname{wt}(\tau)\|_{H,U},
\tag{22}
\]

using balanced weights. It contains the lower bound

\[
\mathcal E_{N,TN}\ge Q^{|\nu|}|\mathcal V_{K,L}|^{2T}.
\tag{23}
\]

Consequently, a bound \(\mathcal E_{N,r}\le A_{\theta,N}(N^2B_\theta^2)^r\) forces precisely (20), even after the initial partition bath is included. Multiplying each initial term by the separate coefficient norm of its density \(D_{N,\nu}\) cannot improve the envelope, because that density has constant term one and hence norm at least one.

The bath cost is negligible even for one cycle at the physical radius \(Q=e^{-\delta}\). Here

\[
|\nu|=\frac{LK(K-1)}2,
\qquad
\frac\beta N\log\left(Q^{|\nu|}|\mathcal V_{K,L}|^2\right)
=\frac{2\beta}N\log|\mathcal V_{K,L}|
-\frac{\beta\delta(K-1)}2
\longrightarrow\pi^2.
\tag{24}
\]

Thus paying a diagonal weight from the initial thermal density does not create a strict paired source constant below \(\pi^2\). A change of determinant-layer radius similarly rescales creation and annihilation reciprocally, and leaves (21) unchanged.

## Exact cancellation at the repeated endpoint

The same endpoint provides positive evidence for grouping the complete creation coefficient. Fix \(N\), an initial partition \(\nu\), and strict native radii, before varying \(T\). Determinant translation and the normalized finite pairing give

\[
\begin{aligned}
\bigl(M_N^{TN}\bigr)_{\nu+(T^N),\nu}
&=\frac{\langle p_1^{TN}P_\nu,P_{\nu+(T^N)}\rangle_{N;h,u}}
{g_{N,\nu+(T^N)}}\\
&=\frac{
\operatorname{CT}_z\!left[
p_1(z)^{TN}\det(z)^{-T}
P_\nu(z)P_\nu(z^{-1})\Delta_N(z;h,u)
\right]}
{g_{N,\nu}\operatorname{CT}_z\Delta_N(z;h,u)},
\end{aligned}
\tag{25}
\]

where

\[
\Delta_N(z;h,u)
=\prod_{i\ne j}\frac{(z_i/z_j;h)_\infty}
{(uz_i/z_j;h)_\infty}.
\]

All factors and the normalization are those of [the finite native pairing](ward-hall-thermal-source.md). On the unit integration torus, \(|p_1(z)|\le N\) and \(|\det(z)|=1\). The remaining integrand is continuous and integrable for fixed strict native parameters, and the Gram and vacuum normalizations do not vanish. Thus the absolute value of (25) is at most \(C_{h,u,N,\nu}N^{TN}\), with no dependence of the constant on \(T\).

This also gives a joint coefficient-norm statement. Choose any enlarged strict radii \(H<H'<1\) and \(U<U'<1\). The same integral bound is uniform on the corresponding compact parameter bidisk: the finite polynomial \(P_\nu\), the inverse Gram factor, and the vacuum normalization are holomorphic there, while the Pochhammer denominator is uniformly nonzero on the integration torus. Cauchy estimation and summation of the two geometric series yield

\[
\boxed{
\left\|\bigl(M_N^{TN}\bigr)_{\nu+(T^N),\nu}\right\|_{H,U}
\le C_{N,\nu,H,U}\,N^{TN}
\qquad(T\ge0).
}
\tag{26}
\]

The balanced coefficient is identical, because the endpoint Gram ratio is one. No rank bound is asserted for \(C_{N,\nu,H,U}\).

For the wavefront initial partition at sufficiently small \(\beta\), (18) and \(\beta\log N\to0\) imply \(|\mathcal V_{K,L}|>N^N\). The selected repeated word then grows strictly faster in \(T\) than the complete endpoint coefficient allowed by (26). Exponential cancellation among the legal creation words is therefore proved for this family, even in the same joint coefficient norm used for the obstruction.

The negative conclusion is confined to individual words and positive envelopes that retain them separately. The physical packet additionally sums endpoints and bath partitions with its signed analytic density. Equations (18)–(24) do not lower-bound that signed quantity. Equation (26) shows why grouping can evade the obstruction, but its unrestricted fixed-rank constant does not supply the required uniform rank-pressure estimate.
