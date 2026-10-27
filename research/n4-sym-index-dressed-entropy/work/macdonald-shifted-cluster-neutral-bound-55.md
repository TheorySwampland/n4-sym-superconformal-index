# Shifted-cluster neutral bound with a long spectator

Date: 2026-10-27. Batch 55, starting from `ba62baa`. A colored contact between two even forward chains, together with one further even chain of arbitrary length, has an actual completed neutral-current bound. The colored \(p\)-height shift, the inherited remaining period, every second contact, the original Ward-transformed filter, normal jets, and the full special-unitary quotient are retained. Cubic joint coefficient windows and \(O(N)\) normal jets have norm \(\exp(O(N^{3/2}+N\log N))\), uniformly in all three lengths and in the first colored contact.

A reusable local estimate also follows: a wall-balanced one-variable theta quotient has an \(O(h)\) complete contact functional, including a higher-order pole, when its integer slopes and theta count are \(O(N)\) and its \(p\)-height is bounded. A moving logarithmic residue circle proves this without expanding confluent derivatives of the filter. The lemma does not choose an inherited contour; that information is supplied separately for the actual family studied here.

The [entry](../ENTRY.md) was reread in full. The style-markdown skill is used. Inputs are the [two-chain completed bound](macdonald-two-chain-neutral-bound-54.md), the [Ward-filter estimate](macdonald-compact-fourier-filter-bound-53.md), and the companion [shifted spectator contact formula](macdonald-colored-cluster-spectator-contact-55.md). No numerical calculation, independent review, or unchanged check is rerun.

## Actual colored cluster

Take even lengths \(k\ge l\ge2\), \(m\ge2\), with

\[
N=k+l+m,\qquad u=p^2,
\qquad \tau=pt=-s,\quad s=(1-h)^{1/2},\quad q=-sz.
\tag{1}
\]

The first two chains have anchors \(X,Y\). Fix their actual colored contact
\(X/Y=\tau^a/p\), \(1\le a\le l\), and leave the third chain with anchor \(Z\). Put \(w=Y/Z\). The complete remaining bath is

\[
\boxed{
K_a(w)=B_{k,m}(\tau^a w/p)B_{l,m}(w).
}
\tag{2}
\]

It is not replaced by \(B_{k+l,m}\). Let \(r_a^{k,l}\) be the completed first colored residue from batch 54 and \(G_d=c^dC_d\) the actual internal chain scalar. For the restricted original-label insertion \(F\), the currents, up to their inherited incidence and \(1/N!\), are

\[
\boxed{
\mathcal J_a^U[F]
=G_kG_lG_m r_a^{k,l}\Psi_a[F],
\qquad
\mathcal J_a^{SU}[F]=c^{-1}\mathcal J_a^U[F].
}
\tag{3}
\]

Here \(\Psi_a\) is the actual inherited \(w\)-period. The companion note proves its exact separator-plus-contact formula.

After combining all equal theta factors, (2) has the form

\[
\boxed{
K_a(w)=t^{-2m(k+l)}
\prod_{b,n}\theta(p^b\tau^n w;q)^{E_b(n)},
\qquad b\in\{1,0,-1,-2\}.
}
\tag{4}
\]

The explicit integer-interval table gives

\[
\sum_{b,n}|E_b(n)|\le C N,
\qquad |n|\le C N,
\qquad E_b(n)\ge-1,
\qquad E_b(0)\ge0.
\tag{5}
\]

The completed generic poles are therefore simple, and no zero-slope pole remains. Since all three lengths are even, the stronger wall balance is exact at every height and parity:

\[
\boxed{
\sum_{n\equiv\epsilon\!\!\pmod2}E_b(n)=0,
\qquad b\in\{1,0,-1,-2\},\quad\epsilon=0,1.
}
\tag{6}
\]

In particular \(K_a(0,w)=p^{2m(k+l)}\), but the proof below retains its full normal dependence.

## A local complete-contact estimate

Consider more generally

\[
K(h,w)=A(h,p,z)
\prod_{b,n}\theta(p^b\tau^n w;q)^{E_b(n)},
\tag{7}
\]

where the integer exponent array has finite support, \(|b|\le H\) for a fixed \(H\), \(|n|\le C_0N\), \(\sum|E_b(n)|\le C_0N\), and satisfies (6). Negative exponents may now have any multiplicity. The scalar \(A\) is independent of \(w\), normal-holomorphic, and is estimated separately. The actual kernel (4) has \(|A|\le C\) on the contours below.

Use

\[
M=N+\sqrt{P+D+1},\quad
|p|=e^{-\beta/M},\quad |z|=e^{-\gamma/M},\quad
|h|\le\rho:=\frac{\eta}{NM},
\qquad \gamma\gg H\beta\gg\eta>0,
\tag{8}
\]

and let \(\nu=\log s\), so \(|\nu|\le C\eta/(NM)\). For a surviving zero-nome pole \((b_0,n_0)\), put

\[
w_0=p^{-b_0}\tau^{-n_0},\qquad
w=w_0e^{\nu u},\qquad |u|=\tfrac14.
\tag{9}
\]

For \(h\ne0\), this is a positively oriented small logarithmic circle around the complete pole at \(w_0\). Other poles in the same wall class have nonzero even-integer offsets in \(u\). The other \(p\)-height classes are separated by a radial gap \(b/M\), and nonzero nome translates are separated by the choice of \(\gamma\). Thus (9) captures the whole pole at \(w_0\), with its multiplicity, and no other one.

Under (9), every theta argument is

\[
p^{b-b_0}(-1)^{n-n_0}
e^{(n-n_0+u)\nu}.
\tag{10}
\]

The factors whose wall argument is one have \(b=b_0\) and \(n\equiv n_0\pmod2\). Their zero-source factors are

\[
1-e^{(n-n_0+u)\nu}
=-\nu(n-n_0+u)\,V_{n-n_0+u}(\nu),
\]

\[
V_r(\nu)=\frac{e^{r\nu}-1}{r\nu},
\qquad V_r(0)=1.
\tag{11}
\]

Equation (6) cancels every power of \(\nu\) in the whole integrand (7), including those of a higher-order captured pole. On \(|u|=1/4\), the integer offsets give

\[
\tfrac14\le |n-n_0+u|\le C N,
\]

and the factors \(V_r\) and their inverses are uniformly bounded. The normalized zero-source quotient therefore costs at most \(\exp(CN\log(N+2))\).

For the remaining factors, pair numerator and denominator occurrences in the same wall class. Their logarithmic argument displacement is at most \(CN^2|\nu|\). The full theta logarithmic derivative, away from its zero-source divisor, and its source-positive version near the extracted divisor obey

\[
\left|a\partial_a\log\theta(a;q)\right|
\le CM\log(M+2).
\tag{12}
\]

For source-positive products this follows from
\(\sum_{j\ge1}e^{-cj/M}/(1-e^{-cj/M})\le CM\log(M+2)\).
At nonzero \(p\)-height the zero-source factor is separated from zero by \(b/M\); at odd zero height it stays near \(2\). At the extracted even class, its common source-positive reference is \((q;q)_\infty^2\), which cancels by (6). Thus

\[
\sup_{|u|=1/4}
|K(h,w_0e^{\nu u})|
\le |A|\exp\!\left(CN\log(NM+2)\right).
\tag{13}
\]

For any finite Laurent carrier \(F\) holomorphic in the normal parameter, the complete contact functional is

\[
\boxed{
\operatorname{Res}_{w=w_0}K(h,w)F(h,w)\frac{dw}{w}
=\frac{\nu}{2\pi i}
\oint_{|u|=1/4}
K(h,w_0e^{\nu u})F(h,w_0e^{\nu u})\,du.
}
\tag{14}
\]

After the exact cancellation (11), the integrand on the right extends holomorphically to \(\nu=0\), uniformly on the \(u\)-circle. Since \(\nu/h\) is holomorphic and nonzero at zero, (14) proves

\[
\boxed{
\mathscr R_{b_0,n_0}[F]/h\text{ is normal-holomorphic},
\qquad
|\mathscr R_{b_0,n_0}[F]|
\le C|h|\,|A|\,e^{CN\log(NM+2)}
\sup_{|u|=1/4}|F(h,w_0e^{\nu u})|.
}
\tag{15}
\]

This estimate retains the complete residue, including all carrier and bath derivatives at a multiple pole. It does not expand those derivatives or assign them a separate norm. It is a local contact theorem; it does not determine which contacts occur in a physical period or replace its inherited cycle.

## Base period and actual second contacts

For the actual kernel (4), choose the separator

\[
|w|=R=e^{-\gamma/(4M)},
\tag{16}
\]

increasing the fixed \(\gamma\) if needed. All denominator arguments lie between \(|q|\) and \(1\) with logarithmic margins \(b/M\). Balance (6) pairs all numerator and denominator factors at the wall. The total argument displacement is \(O(N^2|\nu|)\), so

\[
\boxed{
\sup_{(8),\,|w|=R}|K_a(w)|
\le\exp\!\left(CN\log(M+2)\right).
}
\tag{17}
\]

The scalar \(t^{-2m(k+l)}=p^{2m(k+l)}\tau^{-2m(k+l)}\) has bounded normal cost since \(M\ge N\).

The actual inherited formula in the companion note is

\[
\boxed{
\Psi_a[F]
=\operatorname{CT}_{|w|=R}K_a(w)F(w)
+\sum_{\substack{E_b(n)=-1\\n<0}}
\mathscr R_{b,n}[F].
}
\tag{18}
\]

The strengthened defining chamber \(|\tau|<|p|^2<1\) makes these precisely the inside contacts. The interval cancellations establishing (5) remove the possible fixed pole on the inherited unit circle. The separator domain continues (18) to the coefficient contours, with every contact retained.

There are \(O(N)\) contacts in (18). Equation (15) applies to each completed term and proves that it is \(O(h)\); its possible normal coalescence with the other terms is already included. Thus the remaining period is normal-holomorphic, and

\[
\Psi_a[F](0,p,z)
=p^{2m(k+l)}\operatorname{CT}_w F(0,w).
\tag{19}
\]

The second contacts contribute to its next normal coefficient and remain in the full estimate. Equation (19) is not used as a replacement for the continued period.

## Original Ward-filter carrier

Let \(F_0\) be the original central or diffuse filter with a normalized first-mode or adjoint mark. Keep its original threshold, and put \(B=K+r=O(N^2)\). Apply the exact batch-53 history operator \(\mathcal O_{\mathfrak h}\) on the original labels before taking any of the chain or colored residues.

Its original assembled gauge coefficients have norm at most \((2B+1)^{N-1}\). At most \(N-1\) scalar inverse factors occur, each bounded by \(CM\) on (8), and the joint zero-charge projector has norm one.

On the base circle (16), at every second contact, and on every moving logarithmic circle (9), all original gauge letters have radial spread \(O(1/M)\). Their \(p\)-heights are bounded by a fixed constant, including both colored shifts, and their powers of \(\tau\) are \(O(N)\). The moving circle changes their log radii by only \(O(1/(NM))\). Consequently the full transformed carrier obeys

\[
\boxed{
\sup|\mathcal O_{\mathfrak h}F_0|
\le\exp\!\left(CN\log(NM+2)+CB/M\right)
}
\tag{20}
\]

at every location used in (14), (16), and (18). This controls the actual history-dependent filter inside each contact integral. It does not substitute the original filter's wall value after the inverse operators have changed it. For a higher-order contact covered by the local lemma, no separate gauge-derivative bound is needed.

## Completed neutral-current estimate

The first colored contact from batch 54 has \(r_a^{k,l}/h\) holomorphic and bounded by \(\exp(CN\log(NM+2))\). The paired-chain theorem bounds each \(hG_d\) on (8). Hence the internal regularization is exactly

\[
\boxed{
h^2G_kG_lG_m r_a^{k,l}
=(hG_k)(hG_l)(hG_m)\frac{r_a^{k,l}}h,
}
\tag{21}
\]

and is normal-holomorphic with the same subquadratic contour cost. Combine (15), (17), (18), (20), and (21). Summing \(O(N)\) completed second contacts adds only a polynomial. Multiplying by the complete \(c^{-1}\) for \(SU\) adds a fixed Euler-product cost \(\exp(CM)\). Therefore

\[
\boxed{
\sup_{(8)}
\left|h^2\mathcal J_a^G[\mathcal O_{\mathfrak h}F_0]\right|
\le\exp\!\left(CM+CN\log(NM+2)+CB/M\right),
\quad G=U,SU.
}
\tag{22}
\]

The companion note identifies the coefficient contours with the physical Laurent/source expansion of the complete inherited expression. Source and nome extraction through \(P,D\) costs at most \(\exp((\beta P+\gamma D)/M)\le e^{CM}\). Normal coefficients through \(J\) cost at most \((J+1)(NM/\eta)^J\). Thus, for fixed \(A\), \(P,D\le AN^3\), \(J\le AN\), and \(K,r\le AN^2\),

\[
\boxed{
\sum_{j=0}^{J}\sum_{|d|\le P}\sum_{e=0}^{D}
\left|
[h^jp^dz^e]\,
h^2\mathcal J_a^G[\mathcal O_{\mathfrak h}F_0]
\right|
\le\exp\!\left(C_A N^{3/2}+C_A N\log N\right),
\quad G=U,SU.
}
\tag{23}
\]

Constants are uniform over all even \(k\ge l\), all even \(m\), and \(1\le a\le l\). In particular both parts of the shifted cluster and its spectator may be macroscopic. The actual incidence and original \(1/N!\) may be included. Summing the \(\exp(O(N\log N))\) actual Ward histories ending in these specified geometries preserves the bound.

The family has at most a double normal pole; its second-contact contribution has at most a simple one. The cubic-window estimate uses the smaller polynomial normal radius in (8). Its finite normal projection can be evaluated on the original \(c_0/N^2\) disk from (23), but the whole cubic-window germ is not assigned that larger-disk bound.

In the original rank-\(N\) polar projection, put \(m_N=N/2\). This family's contribution is obtained from the same unaltered normal coordinate by
\[
\operatorname{pr}_{<m_N}(h^{m_N}\mathcal J_a^G)
=h^{m_N-2}\left(
[h^0](h^2\mathcal J_a^G)
+h\,[h^1](h^2\mathcal J_a^G)
\right).
\tag{24}
\]
Both coefficients, with the original history-transformed filter and full source, are covered by (23). The second includes the completed second-contact terms.

## Reusable scope and remaining forest problem

The local argument (9)--(15) controls a complete one-variable confluent contact without discarding derivatives of the original filter. For the present geometry, the exact interval table and inherited-contour formula supply all the additional information needed to turn it into an actual neutral-current bound.

A general forest can have growing \(p\)-height, more remaining centers, and a multivariate contact cycle. The local estimate does not construct that cycle, count its pieces, or select its physical contact sum. The new result therefore covers the balanced shifted two-row cluster with one long spectator, not an arbitrary forest or a growing component-number band. It advances the contact completion beyond the separated pure-chain base torus while leaving the full-current conclusion open.
