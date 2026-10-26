# Neutral bound for two long captured chains

Date: 2026-10-27. Batch 54, starting from `c04434d`. Two even forward second-color chains of arbitrary lengths \(k,l\ge2\), with \(k+l=N\), have an actual completed neutral-current bound uniform when both lengths grow. The remaining relative-center period and every crossing residue are retained. Its \(h^2\)-regularized joint coefficient norm through cubic nome/source windows and \(O(N)\) normal jets is \(\exp(O(N^{3/2}+N\log N))\), including the original filter after its charge-dependent Ward-history operator and the complete special-unitary quotient.

The result concerns this two-component capture geometry. It does not assign a norm to arbitrary neutral forests or infer such a norm from an unmarked scalar period. The first lower polar coefficient includes crossing terms; they are part of the estimate, rather than discarded after the wall bath becomes constant.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. The actual contour identity and exact contact formulas are proved in the companion [inherited-contact note](macdonald-two-chain-inherited-contact-54.md). The other inputs are the [paired-chain cancellation](macdonald-paired-chain-cubic-band-52.md) and the [assembled Ward-filter bound](macdonald-compact-fourier-filter-bound-53.md). No numerical calculation or unchanged check is rerun.

## Actual remaining period

Relabel the two blocks so that \(k\ge l\), and set

\[
Z_i=\tau^iX\quad(0\le i<k),
\qquad
W_j=\tau^jY\quad(0\le j<l),
\qquad v=X/Y,
\]

\[
\tau=pt=-s,\qquad s=(1-h)^{1/2},\qquad q=-sz,
\qquad \theta(a)=\theta(a;q),\quad Q=(q;q)_\infty.
\tag{1}
\]

Let \(G_d=c^dC_d\) be the exact scalar coefficient of a length-\(d\) forward chain, with \(c\) the complete abelian current. The complete cross bath telescopes to

\[
\boxed{
\begin{aligned}
B_{k,l}(v)=t^{-2kl}
&\frac{\theta(v)\theta(\tau^{k-l}v)}
{\theta(\tau^{-l}v)\theta(\tau^kv)}\\
&\times\prod_{b=1}^{l}
\frac{\theta(p\tau^{k-b}v)}{\theta(p\tau^{-b}v)}
\frac{\theta(\tau^{1-b}v/p)}{\theta(\tau^{k+1-b}v/p)}.
\end{aligned}
}
\tag{2}
\]

This is the full product \(\prod_{i,j}w(\tau^{i-j}v)\), before any wall or source specialization. Its \(kl\) original pair factors have reduced to \(4l+4\) theta factors. For a finite original-label Laurent insertion, including one acted on by a Ward-history operator, write \(F(v)\) for its restriction to these two chains.

The companion note establishes the inherited physical formula

\[
\boxed{
\Psi_F:=\operatorname{CT}_{v,\mathrm{phys}}B_{k,l}(v)F(v)
=\operatorname{CT}_{|v|=R}B_{k,l}(v)F(v)
+r_0F(\tau^l)+\sum_{a=1}^{l}r_aF(\tau^a/p).
}
\tag{3}
\]

Here \(R\) separates all positive nome translates of the surviving poles from their zero translates. The last \(l+1\) terms are exactly the inside crossings from the defining chamber; none is omitted. Up to the inherited incidence and \(1/N!\), the actual captured currents are

\[
\mathcal J_{k,l}^U[F]=G_kG_l\Psi_F,
\qquad
\mathcal J_{k,l}^{SU}[F]=c^{-1}G_kG_l\Psi_F.
\tag{4}
\]

The complete abelian inverse in (4) is multiplied before all source and normal extractions.

## Common coefficient contour

For coefficient windows \(P,D\), put

\[
M=N+\sqrt{P+D+1},\qquad
|p|=e^{-\beta/M},\quad |z|=e^{-\gamma/M},\quad
|h|\le\rho:=\frac{\eta}{NM},
\quad R=e^{-\gamma/(4M)},
\tag{5}
\]

where fixed constants satisfy \(\gamma\gg\beta\gg\eta>0\). Write \(\nu=\log s\), so \(|\nu|\le C\eta/(NM)\). Every exponent of \(\tau\) appearing below has absolute value at most \(2N\). The separating-circle inequalities of the companion note hold uniformly on (5).

We use the elementary logarithmic derivative bound

\[
\left|a\partial_a\log\theta(a;q)\right|
\le CM\log(M+2).
\tag{6}
\]

It applies to each nonvanishing argument path below. Its zero-source term is bounded by \(CM\), since \(|1-a|\ge b/M\), and the source-positive derivative is bounded by
\(C\sum_{n\ge1}e^{-bn/M}/(1-e^{-bn/M})\le CM\log(M+2)\).
For arguments near \(1\), the same source-positive estimate applies after the factor \(1-a\) is removed.

On the base circle, all denominator arguments in (2) lie between \(|q|\) and \(1\), with logarithmic margins \(b/M\). Pair numerator and denominator arguments of the same parity at \(h=0\). Every pair in the two products differs by \(k\nu\), and the four endpoint factors have total logarithmic displacement \(O(l|\nu|)\). The entire displacement is \(O(N^2|\nu|)\). Since \(B_{k,l}|_{h=0}=p^{2kl}\), (6) gives

\[
\boxed{
\sup_{(5),\,|v|=R}|B_{k,l}(v)|
\le\exp\!\left(CN\log(M+2)\right).
}
\tag{7}
\]

The scalar \(t^{-2kl}=p^{2kl}\tau^{-2kl}\) has bounded extra normal cost because \(N^2|\nu|\le CN/M\). Thus (7) estimates the actual paired quotient, rather than \(O(N)\) independent source Euler products.

## Complete colored contact

At \(v_a=\tau^a/p\), \(1\le a\le l\), the exact simple logarithmic residue is

\[
r_a=-\frac{t^{-2kl}}{Q^2}\,Z_a U_a V_a,
\tag{8}
\]

\[
Z_a=
\frac{\theta(\tau^a/p)\theta(\tau^{k-l+a}/p)}
{\theta(\tau^{a-l}/p)\theta(\tau^{k+a}/p)},
\]

\[
U_a=
\frac{\prod_{b=1}^{l}\theta(\tau^{k+a-b})}
{\prod_{\substack{1\le b\le l\\b\ne a}}\theta(\tau^{a-b})},
\qquad
V_a=\prod_{b=1}^{l}
\frac{\theta(\tau^{a+1-b}/p^2)}
{\theta(\tau^{k+a+1-b}/p^2)}.
\tag{9}
\]

The potentially confluent normal factors are all in \(U_a\). Their exact reorganization is

\[
\boxed{
\frac{U_a}{Q^2}
=\frac{\theta(\tau^k)}{Q^2}
\prod_{b\ne a}
\frac{\theta(\tau^{k+a-b})}{\theta(\tau^{a-b})}.
}
\tag{10}
\]

In every ratio, the two integer exponents have the same parity because \(k\) is even. Put \(u=a-b\ne0\). If \(u\) is even, remove the common normal zero before estimating:

\[
\left|\frac{1-s^{k+u}}{1-s^u}\right|
\le C\frac{k+|u|}{|u|}\le CN.
\tag{11}
\]

Both numerator and denominator vanish simply at \(h=0\), and their quotient is holomorphic on (5). This follows from
\((1-e^{r\nu})/(r\nu)= -1+O(|r\nu|)\), uniformly for the nonzero integers involved. If \(u\) is odd, the zero-source ratio is \((1+s^{k+u})/(1+s^u)\), uniformly bounded. Therefore all zero-source ratios in (10) cost at most \(\exp(CN\log(N+2))\).

Let

\[
\mathcal E(a;q)=\prod_{n\ge1}(1-aq^n)(1-a^{-1}q^n),
\qquad \mathcal E(1;q)=Q^2.
\]

The paired source-positive ratios in (10) have total logarithmic displacement at most \(kl|\nu|\). The source-positive version of (6) bounds them by \(\exp(CN\log(M+2))\). The extra factor satisfies

\[
\frac{\theta(\tau^k)}{Q^2}
=(1-s^k)\frac{\mathcal E(s^k;q)}{\mathcal E(1;q)},
\qquad
\left|\frac{\theta(\tau^k)}{Q^2}\right|
\le Ck|h|(M+2)^C.
\tag{12}
\]

Thus the completed \(U_a/Q^2\) is holomorphic and has one remaining factor of \(h\), uniformly in \(a,k,l\).

The \(p^{-2}\) arguments in \(V_a\) have modulus separated from \(1\) by \(b/M\) on the outside, while their positive-source products converge because \(\gamma\gg2\beta\). Pair the equal-parity numerator and denominator along their exponent shift \(k\nu\). Equation (6) again gives \(\exp(CN\log(M+2))\). The four \(p^{-1}\) endpoint arguments in \(Z_a\) have the same radial separation; their paired displacement is \(O(N|\nu|)\), with smaller cost. Combining these estimates yields

\[
\boxed{
r_a\text{ is holomorphic on the normal disk in (5)},
\qquad
|r_a|\le |h|\exp\!\left(CN\log(NM+2)\right).
}
\tag{13}
\]

No estimate of separate singular factors \(\theta(\tau^{a-b})^{-1}\) was made before the normal zero cancellation. Every completed colored contact in (3) remains present.

## Joining contact

The zero-color crossing at \(v=\tau^l\) joins the second chain to the first, in that order, into a single consecutive chain of length \(N\). With the ordinary logarithmic residue convention, the exact internal product identity is

\[
\boxed{G_kG_l r_0=G_N.}
\tag{14}
\]

It includes every internal pair factor and its residue Jacobian. The insertion at this contact is evaluated on that same concatenated original-label alphabet. Consequently its completed contribution to the regularized current is

\[
h^2G_kG_l r_0F(\tau^l)=h\,(hG_N)F(\tau^l).
\tag{15}
\]

The actual paired-chain theorem bounds (15) directly. There is no need to estimate an isolated pinching denominator at this crossing.

The separate ratio \(r_0\) has a removable normal germ after its single factor of \(h\) is extracted. Together with (13), this also shows that the completed bath period (3) is normal-holomorphic for a holomorphic finite carrier. At the wall it is

\[
\Psi_F(0,p,z)=p^{2kl}\operatorname{CT}_{v}F(0,v).
\tag{16}
\]

Equation (16) follows from the full contact formula: every contact vanishes at the wall. It does not erase their contributions to the next normal coefficient. The companion note gives the exact signed first-contact jet.

## Original filter after the Ward operator

Let \(F_0\) be the original central or diffuse filtered insertion with a normalized first-mode or adjoint mark, and let \(B=K+r=O(N^2)\). Keep a fixed actual history operator \(\mathcal O_{\mathfrak h}\) from batch 53, including all its charge tests and at most \(N-1\) inverse factors. Apply it to the original-label insertion before taking the chain residues, and use the resulting restriction as \(F\) in (3).

The fully assembled original gauge coefficients have norm at most \((2B+1)^{N-1}\). On (5), each inverse multiplier costs at most \(CM\). On the base circle, at \(v=\tau^l\), and at every \(v=\tau^a/p\), all original gauge-letter moduli differ from a common radius by \(\exp(O(1/M))\). This holds uniformly in the two long lengths: a factor \(\tau^i\) contributes only \(i\log|s|=O(1/M)\).

The exact Fourier evaluation bound of batch 53 therefore gives

\[
\boxed{
\sup\{|F(v)|:\ |v|=R\text{ or }v\text{ is a contact in (3)}\}
\le
\exp\!\left(CN\log(NM+2)+CB/M\right).
}
\tag{17}
\]

This bound includes the charge-dependent inverse acting on the complete filter. It does not reuse a small forward-chain value of \(x\) after that operator has changed the insertion. The zero-charge projectors have norm one. Their parameter dependence and that of every inverse remain inside the subsequent normal/source extraction.

The contacts are ordinary simple poles at generic parameters. The normal coalescence of their theta factors has already been completed in (10)--(13). Thus (17) is applied to actual carrier values, without assuming a uniform derivative-order bound for arbitrary confluent forests.

## Joint coefficient bound

The paired-chain estimate on (5) gives

\[
|hG_k|\,|hG_l|
\le\exp\!\left(CN\log(NM+2)\right).
\tag{18}
\]

Combine (7), (13), (15), (17), and (18) in the full inherited formula (3). The at most \(l+1\le N+1\) contact terms add only a polynomial count. Multiplication by the complete \(c^{-1}\) for \(SU\) adds \(\exp(CM)\), as in batch 52. Hence

\[
\boxed{
\sup_{(5)}
\left|h^2\mathcal J_{k,l}^G[\mathcal O_{\mathfrak h}F_0]\right|
\le
\exp\!\left(CM+CN\log(NM+2)+CB/M\right),
\qquad G=U,SU.
}
\tag{19}
\]

The regularized expression is holomorphic on the indicated normal disk. The companion contour proof identifies these common contours with the continued physical Laurent/source coefficients; the complete product, including all contact sums, is formed before extraction.

Cauchy recovery through \(|p\text{-degree}|\le P\), \(0\le z\text{-degree}\le D\), costs at most \(\exp((\beta P+\gamma D)/M)\le e^{CM}\). Normal coefficients through \(J\) cost at most \((J+1)(NM/\eta)^J\). For fixed \(A\), \(P,D\le AN^3\), \(J\le AN\), and \(K,r\le AN^2\), it follows that

\[
\boxed{
\sum_{j=0}^{J}\sum_{|a|\le P}\sum_{b=0}^{D}
\left|
[h^jp^az^b]\,
h^2\mathcal J_{k,l}^G[\mathcal O_{\mathfrak h}F_0]
\right|
\le \exp\!\left(C_A N^{3/2}+C_A N\log N\right),
\quad G=U,SU.
}
\tag{20}
\]

The actual incidence and original \(1/N!\) can be included. Constants are uniform over every even split \(k+l=N\), including \(k,l\asymp N\). The \(\exp(O(N\log N))\) number of Ward histories ending in these specified terminal geometries can be summed without changing the subquadratic scale.

For quadratic windows, (5) has radius comparable to \(N^{-2}\); for cubic windows it has radius comparable to \(N^{-5/2}\). The full finite normal projection can also be evaluated on the original \(c_0/N^2\) disk using its coefficient bound. The theorem does not extend the entire cubic-window germ bound to that larger disk.

## Scope of the new neutral estimate

This is a genuine two-long-component period estimate. Its \(h^{-2}\) and \(h^{-1}\) terms contribute near the bottom of the full rank-\(N\) polar projection, and the latter receives the completed crossing contributions. The original filter, history-dependent charge inverses, full source, and complete \(SU\) quotient are all retained.

An arbitrary neutral forest can have different height profiles, additional remaining centers, and more complicated confluent packets. The proof uses the explicit two-chain boundary and the exact cancellation of its normal zeros. It establishes no corresponding bound for those other geometries, and it does not contradict possible positive pressure in another marked packet. The remaining full-current problem is the joint norm or sufficient signed cancellation of the terminal families not covered by this theorem.

The [component-band assessment](macdonald-balanced-chain-contact-next-step-54.md) records the exact spectator identity for a pure join, the shifted spectator product left by a colored crossing, and the proved base-torus budget. It isolates the additional contact-completion estimate needed before increasing the number of components.
