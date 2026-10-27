# Colored cluster with one long-chain spectator

Date: 2026-10-27. Batch 55, starting from ba62baa. After a colored contact joins two even forward chains, the completed interaction with a third even chain has only generic simple poles. Every possible pole on the inherited unit contour cancels. Its actual remaining period therefore has an exact separating-circle formula with all inside contacts retained, uniformly for all three chain lengths and all allowed first colored contacts.

This gives the inherited-cycle input for the companion [shifted-cluster norm bound](macdonald-shifted-cluster-neutral-bound-55.md). It treats a specified actual flag family with its spectator present. It does not replace other capture histories by a fresh contour or prove a general component-number theorem.

The [entry](../ENTRY.md) and current batch-54 contact notes were read in full. The style-markdown skill is used. No numerical calculation, additional worker, old rerun, or independent review was used.

## Actual first colored flag

Use

\[
u=p^2,\qquad \tau=pt=-s,\qquad
s=(1-h)^{1/2},\qquad q=-sz,
\]

\[
k,l,m\in2\mathbb N,\qquad k\ge l,\qquad
1\le a\le l,\qquad N=k+l+m.
\tag{1}
\]

Start with the three labeled forward chains

\[
(\tau^iX)_{0\le i<k},\qquad
(\tau^jY)_{0\le j<l},\qquad
(\tau^rZ)_{0\le r<m}.
\tag{2}
\]

Take the completed colored contact \(X/Y=\tau^a/p\) from the [two-chain formula](macdonald-two-chain-inherited-contact-54.md). Let \(R_a=r_a^{k,l}\) denote its exact scalar residue (equations (14)--(15) there), and let \(G_k,G_l,G_m\) be the exact internal chain factors. The remaining relative coordinate is \(w=Y/Z\).

The full spectator bath is

\[
\boxed{
\mathcal K_a(w)
=B_{k,m}(\tau^a w/p)B_{l,m}(w).
}
\tag{3}
\]

No spectator factor is replaced by its wall value. If \(F_a(w)\) is the finite original-label Laurent insertion after the specified flag, including its exact Ward-history operator when present, then the actual captured currents, apart from the original \(\varepsilon/N!\), are

\[
\boxed{
\mathcal J_a^U[F]
=G_kG_lG_mR_a\,\Psi_a[F_a],
\qquad
\mathcal J_a^{SU}[F]=c^{-1}\mathcal J_a^U[F],
}
\tag{4}
\]

\[
\Psi_a[F_a]
=\operatorname{CT}_{w,\mathrm{inherited}}
\mathcal K_a(w)F_a(w),
\qquad
c=\frac{(q;q)_\infty^2\theta(p;q)}
{\theta(\tau/p;q)\theta(\tau;q)}.
\tag{5}
\]

The complete abelian inverse is applied once before any source or normal extraction.

## Exact cancellation table

Write \(I_{[u,v]}(n)\) for the integer-interval indicator, and \(\delta_r(n)\) for the indicator of \(n=r\). Use \(\theta(x)=\theta(x;q)\). Direct substitution into the exact two-chain endpoint formula gives

\[
\boxed{
\mathcal K_a(w)
=t^{-2m(k+l)}
\prod_{\substack{b\in\{1,0,-1,-2\}\\n\in\mathbb Z}}
\theta(p^b\tau^nw)^{E_b(n)},
}
\tag{6}
\]

with the following finite exponent table:

\[
\begin{aligned}
E_1(n)={}&I_{[l-m,l-1]}(n)-I_{[-m,-1]}(n),\\
E_0(n)={}&I_{[a+k-m,a+k-1]}(n)-I_{[a-m,a-1]}(n)\\
&+\delta_0(n)+\delta_{l-m}(n)-\delta_{-m}(n)-\delta_l(n),\\
E_{-1}(n)={}&I_{[1-m,0]}(n)-I_{[l+1-m,l]}(n)\\
&+\delta_a(n)+\delta_{a+k-m}(n)
-\delta_{a-m}(n)-\delta_{a+k}(n),\\
E_{-2}(n)={}&I_{[a+1-m,a]}(n)-I_{[a+k+1-m,a+k]}(n).
\end{aligned}
\tag{7}
\]

This table includes every cancellation, including \(k<m\), \(l<m\), and coincident interval endpoints. Its support has \(|n|\le N\) and
\(\sum_{b,n}|E_b(n)|\le8m+8=O(N)\).

Every exponent obeys

\[
\boxed{E_b(n)\ge-1.}
\tag{8}
\]

For \(b=1,-2\), this is immediate from the difference of two interval indicators. For \(b=0\), the negative endpoints \(-m,l\) lie outside its negative interval \([a-m,a-1]\). For \(b=-1\), the negative endpoints \(a-m,a+k\) lie outside \([l+1-m,l]\), using \(a\le l\le k\). Thus neither endpoint creates a double denominator. The completed generic poles are all simple, even if several original pair factors meet there.

At \(n=0\), the exact values are

\[
\begin{aligned}
E_1(0)&=\mathbf1_{m\ge l},\\
E_0(0)&=1+\mathbf1_{m=l}
+\mathbf1_{m\ge a+k}-\mathbf1_{m\ge a},\\
E_{-1}(0)&=1-\mathbf1_{m\ge l+1}
+\mathbf1_{m=a+k}-\mathbf1_{m=a},\\
E_{-2}(0)&=\mathbf1_{m\ge a+1}
-\mathbf1_{m\ge a+k+1}.
\end{aligned}
\tag{9}
\]

All four are nonnegative. In the third line, a negative last term occurs only when \(m=a\le l\), where it cancels the initial \(1\). Therefore

\[
\boxed{E_b(0)\ge0\quad\text{for every height }b.}
\tag{10}
\]

In particular the apparent \(\theta(w)^{-1}\) pole from the shifted first bath is canceled by the complete product. The cases \(a\le m\), \(m=l\), or other endpoint coincidences need no indentation around \(w=1\). The stronger statement (10) also removes all other \(n=0\) pole representatives.

## Inherited remaining contour

Let

\[
\mathscr S=\{(b,n):E_b(n)=-1\},
\qquad
A_{b,n}=p^{-b}\tau^{-n}.
\tag{11}
\]

The full pole families are \(A_{b,n}q^{\mathbb Z}\). For generic parameters they are distinct, and \(\#\mathscr S=O(N)\).

Strengthen the defining chamber to

\[
0<|\tau|<|p|^2<1,
\tag{12}
\]

and take \(|q|\) sufficiently small. Since \(-2\le b\le1\), every surviving representative satisfies

\[
\boxed{
|A_{b,n}|<1\ \Longleftrightarrow\ n<0,
\qquad
|A_{b,n}|>1\ \Longleftrightarrow\ n>0.
}
\tag{13}
\]

There is no \(n=0\) pole by (10). For example, if \(n\ge1\), then
\(|p^b\tau^n|\le|\tau|/|p|^2<1\), so the representative lies outside. The other sign follows similarly.

Construct the original three internal flags and the selected colored \(X/Y\) residue with generic nearby root radii. Before a possible coincidence with a spectator, this is the ordinary complete residue from batch 54. Its exact remaining form is \(R_a\mathcal K_a(w)F_a(w)\,dw/w\), by meromorphic continuation of that residue formula.

Equations (8)--(13) show that this completed form has no pole in an annulus around \(|w|=1\) in the defining chamber. The generic remaining root radius can therefore return to one without crossing a surviving pole. In particular, any intermediate collision at \(w=1\) has a removable complete residue form, as the exact exponent table demonstrates. This identifies the inherited unit contour of the specified flag; it is not an assumed fresh torus for a shifted kernel.

Now use the separating-circle domain

\[
\boxed{
|q|\max_{(b,n)\in\mathscr S}|A_{b,n}|
<\min_{(b,n)\in\mathscr S}|A_{b,n}|.
}
\tag{14}
\]

It contains a defining subchamber of (12). Its logarithmic modulus inequalities are linear, so the modulus domain is connected and logarithmically convex. Choose

\[
|q|\max|A_{b,n}|<R<\min|A_{b,n}|.
\tag{15}
\]

The circle \(|w|=R\) encloses every positive \(q\)-translate and excludes all zero and negative translates. In the defining chamber, deforming the inherited unit contour to it crosses precisely the representatives with \(n<0\). Thus the exact actual period is

\[
\boxed{
\Psi_a[F_a]
=\operatorname{CT}_{|w|=R}\mathcal K_a(w)F_a(w)
+\sum_{\substack{(b,n)\in\mathscr S\\n<0}}
\rho_{b,n}F_a(p^{-b}\tau^{-n}).
}
\tag{16}
\]

Every inside contact is retained. The base period is independent of \(R\) within (15), so this formula continues the inherited physical germ meromorphically throughout (14). The index condition \(n<0\) records the defining inside set; it is not reclassified by the unit-circle radii after continuation.

## Complete second residue and normal order

Let \(Q=(q;q)_\infty\). Since every generic completed pole is simple,

\[
\boxed{
\rho_{b,n}
=-\frac{t^{-2m(k+l)}}{Q^2}
\prod_{\substack{(b',n')\ne(b,n)}}
\theta\!\left(p^{b'-b}\tau^{n'-n}\right)^{E_{b'}(n')},
\qquad (b,n)\in\mathscr S.
}
\tag{17}
\]

Only nonzero exponents from (7) occur in the product. This is the residue after all cancellations, with no insertion derivative. Differences of heights can reach three, but remain bounded independently of every chain length.

The evenness of \(k,l,m\) gives the exact parity balances

\[
\boxed{
\sum_{n\equiv\epsilon\ (2)}E_b(n)=0,
\qquad b\in\{1,0,-1,-2\},\quad \epsilon=0,1.
}
\tag{18}
\]

Each interval difference has an even shift, and each endpoint group has equal positive and negative multiplicities in its parity class.

At the pole \((b,n)\), the theta factors in (17) that vanish at \(h=0\) are precisely those with \(b'=b\) and \(n'\equiv n\pmod2\), for generic \(p,z\). Their total signed multiplicity is
\(0-E_b(n)=1\). Every remaining difference \(n'-n\) in this group is a nonzero even integer. Factoring
\(\theta(\tau^{2r};q)=rh\,Q(0)^2+O(h^2)\)
therefore proves

\[
\boxed{\rho_{b,n}=h\,\widehat\rho_{b,n},}
\tag{19}
\]

with \(\widehat\rho_{b,n}\) holomorphic at zero. This includes all same-parity coalescences. No negative normal power is assigned to an individual denominator before completing its quotient.

The bath itself has wall value

\[
\mathcal K_a(w;0)=p^{2m(k+l)}.
\]

For a normal-holomorphic insertion, the complete inherited period consequently satisfies

\[
\boxed{
\Psi_a[F_a](0,p,z)
=p^{2m(k+l)}\operatorname{CT}_wF_a(w;0,p,z).
}
\tag{20}
\]

The first colored residue \(R_a\) is \(O(h)\), while each of \(G_k,G_l,G_m\) has a simple pole. Thus (4) has at most a double normal pole. Its second-contact terms in (16) have at most a simple pole. Those terms remain in the full normal and source estimate.

## Coefficient chamber and reconstructed insertion

On the common coefficient contours

\[
|p|=e^{-\beta/M},\qquad |z|=e^{-\gamma/M},
\qquad |h|\le\frac{\eta}{NM},
\qquad \gamma\gg\beta\gg\eta>0,
\tag{21}
\]

the representatives (11) have modulus \(e^{O((\beta+\eta)/M)}\). Taking \(R=e^{-\gamma/(4M)}\), with sufficient fixed separation of the constants, satisfies (15) for all lengths and \(a\). All base theta arguments have the requisite zero-source and positive-source margins.

The physical coefficient chamber is preserved by (16). At fixed \(z\)-degree, the base integrand has finite negative \(w\)-bandwidth from the finite carrier and source factors. Its zero-source geometric denominator expansions at \(w=0\) therefore require only finitely many terms for constant extraction, producing a finite Laurent polynomial in \(p\). The original Ward multipliers are holomorphic for \(|q|<1\) and add no gauge pole.

For a contact (17), first make the exact \(h\)-cancellation (19). Its remaining zero-source denominators with negative \(p\)-powers invert into monomials times \(1-p^d/\tau^e\), with \(1\le d\le3\), \(|e|=O(N)\). Positive \(p\)-powers have the analogous \(1-p^d\tau^e\) form. Their roots lie outside the common \(p\)-circle when \(\beta\gg\eta\). The positive-source products converge normally when \(\gamma\) also dominates the fixed height-three margin. The internal factors, first colored residue, and complete abelian quotient use their matched physical expansions from batches 52--54.

Hence Cauchy extraction from the entire right side of (16) computes the inherited physical Laurent/source coefficients. No source wall is substituted and no negative carrier band is discarded.

At the base circle and every contact, the original labeled gauge alphabet is

\[
(\tau^i(\tau^a/p)w)_{0\le i<k},
\qquad
(\tau^jw)_{0\le j<l},
\qquad
(\tau^r)_{0\le r<m},
\tag{22}
\]

up to a common scale. Its radial spread on (21) is \(O(1/M)\), since the \(p\)-heights are bounded and all \(\tau\)-exponents are \(O(N)\). The batch-53 assembled-filter estimate therefore applies to the exact Ward-transformed insertion at every term of (16). It is not replaced by the raw filter evaluated after capture.

The companion analytic note bounds this base quotient and the completed coefficients \(\rho_{b,n}/h\), then combines them with
\((hG_k)(hG_l)(hG_m)(R_a/h)\),
the full abelian quotient, and that insertion estimate. The resulting theorem covers this all-length colored-cluster-plus-spectator family. Other capture orders retain their own inherited cycles, and no general neutral-forest conclusion is inferred here.
