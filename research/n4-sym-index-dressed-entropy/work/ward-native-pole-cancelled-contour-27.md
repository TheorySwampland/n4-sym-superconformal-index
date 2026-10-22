# Pole-cancelled holonomy Ward kernel

Date: 2026-10-23. A one-period holonomy shift of the complete native bath becomes residue-free after multiplication by an explicit rational factor. The resulting marked Ward identity retains the original thermal parameter and every source mark. Its forward-minus-backward resolvent is an ordinary polynomial source with a rank-linear generating bound, because all apparent \(qu\)-collision poles cancel in that complete combination. The quadratic first-mode identity retains a zero-mode functional and one rational marked functional; a closed recurrence or unrestricted signed source bound is not established. The derivation awaits independent review.

## Complete holonomy kernel

Use independent strict native parameters \(|q|,|u|,|h|<1\), initially with \(h\ne0\), and put \(p=qu\). The fully contracted Haar formula from [the complete thermal packet](ward-native-accretive-thermal-packet.md) has

\[
f_m=1-\frac{(1-q^m)(1-u^m)}{1-h^m}.
\]

Define

\[
B(x)=\frac{(x;h)_\infty(px;h)_\infty}
{(qx;h)_\infty(ux;h)_\infty},
\qquad W(x)=B(x)B(x^{-1}),
\qquad
\Delta_N(Z)=\prod_{i<j}W(z_i/z_j).
\tag{1}
\]

For an insertion \(F\), write the unnormalized equal-circle functional as

\[
\mathscr I_N[F]=\frac1{N!}
\operatorname{CT}_{|z_1|=\cdots=|z_N|=1}
\Delta_N(Z)F(Z).
\tag{2}
\]

The scalar normalization of the actual marked packet is explicit:

\[
\mathcal S_N[F]
=\frac{\Xi(q,h,u)^N}{(h;h)_\infty}\mathscr I_N[F],
\qquad
\Xi(q,h,u)=\frac{(p;h)_\infty(h;h)_\infty}
{(q;h)_\infty(u;h)_\infty}.
\tag{3}
\]

In particular \(\mathcal S_N[(p_1p_{-1})^r]=\mathcal S_{N,r}\). Equation (3) includes the diagonal Fourier terms, the finite Macdonald normalization, and the complete bath contraction. No thermal radius is changed.

## One-period contour shift

Set

\[
A(x)=\frac{(1-qx)(1-ux)}{(1-x)(1-px)},
\qquad
a_i(Z)=\prod_{j\ne i}A(z_j/z_i),
\qquad a_i^-(Z)=a_i(Z^{-1}).
\tag{4}
\]

The product identity \(B(hx)=A(x)B(x)\) gives

\[
\frac{W(hx)}{W(x)}
=\frac{A(x)}{A(1/(hx))}.
\tag{5}
\]

Consequently, if \(T_iZ=(z_1,\ldots,hz_i,\ldots,z_N)\),

\[
\Delta_N(T_iZ)a_i(T_iZ)
=\Delta_N(Z)a_i^-(Z).
\tag{6}
\]

Take any Laurent polynomial insertion \(F\). Substituting \(z_i=h x_i\) in \(\mathscr I_N[a_i(Z)F(T_i^{-1}Z)]\) produces the right side of (6), integrated on \(|x_i|=|h|^{-1}\). It may be returned to \(|x_i|=1\) without crossing a pole of the complete integrand:

* The possible bath poles in \(1<|x_i|<|h|^{-1}\) are \(x_i=z_j/q\) and \(x_i=z_j/u\). Their higher \(h\)-translates lie outside that annulus. The numerator of \(a_i^-\) cancels these two pole families.
* The additional denominators of \(a_i^-\) lie at \(x_i=z_j\) and \(x_i=z_j/p\). The first is canceled by a double collision zero of \(W\); the second by its zero from \((p x_i/z_j;h)_\infty\).
* A Laurent insertion has no poles in this closed annulus except those already excluded at zero, which is never crossed.

The argument may first be made at generic parameters and distinct remaining eigenvalues. The canceled products and the resulting integral then extend across coincident intermediate presentations. It proves the exact marked identity

\[
\boxed{
\mathscr I_N\!\left[a_i(Z)F(T_i^{-1}Z)\right]
=\mathscr I_N\!\left[a_i^-(Z)F(Z)\right].
}
\tag{7}
\]

The same proof applies to \(F=e^{s p_1+t p_{-1}}\), which is holomorphic on \((\mathbb C^*)^N\), and to arbitrary finite coherent mode sources. Thus (7) retains all source marks. For a Laurent polynomial it is also a coefficientwise identity at \(h=0\) after multiplication by the finite power of \(h\) needed to remove the explicit shift factors.

## Complete orientation cancellation

For \(k\in\mathbb Z\), put

\[
S_k(Z)=\sum_i z_i^k a_i(Z),
\qquad
S_k^-(Z)=\sum_i z_i^k a_i^-(Z).
\tag{8}
\]

The zero-mode equality is

\[
\boxed{S_0=S_0^-.}
\tag{9}
\]

This common function is generally not constant. One proof of (9) uses \(A(x)=A(1/(px))\). The diagonal poles in each sum cancel in pairs. At \(z_i=pz_j\), the residue of the \(i\) term on the forward side equals that of the \(j\) term on the backward side, including every other factor by the displayed symmetry of \(A\). Thus their difference has no poles. Taking one variable to infinity reduces its constant to the same difference at rank \(N-1\), starting from zero at rank one.

More generally define the finite source resolvent

\[
\mathcal R(t;Z)
=\prod_{j=1}^N A(tz_j)
=\exp\left[\sum_{m\ge1}
\frac{(1-q^m)(1-u^m)}m\,t^mp_m(Z)\right].
\tag{10}
\]

Its partial fractions at \(t=z_i^{-1}\) and \(t=(pz_i)^{-1}\) give

\[
\boxed{
\mathcal R(t;Z)
=1+\frac{(1-q)(1-u)}{1-p}
\sum_i\left[
\frac{a_i(Z)}{1-tz_i}
-\frac{a_i^-(Z)}{1-ptz_i}
\right].
}
\tag{11}
\]

The constant term in \(t\) is consistent precisely because of (9). Let \(\mathsf M=(1-q)(1-u)\) denote a plethystic alphabet, so \(p_m[\mathsf M]=(1-q^m)(1-u^m)\). For \(k\ge1\), equation (11) yields the polynomial identity

\[
\boxed{
S_k-p^kS_k^-
=H_k(Z),
\qquad
H_k(Z)=\frac{1-p}{(1-q)(1-u)}h_k[\mathsf M Z].
}
\tag{12}
\]

Its inverted counterpart is

\[
S_{-k}^--p^kS_{-k}=H_k(Z^{-1}).
\tag{13}
\]

In particular \(H_1=(1-p)p_1\). The factors \((1-q)(1-u)\) divide \(h_k[\mathsf M Z]\) for \(k>0\), so (12) is polynomial even in the parameters. The \(p\)-collision poles of the two separate orientations disappear before any source estimate is applied.

## Quantitative polynomial source gain

Take the joint coefficient norm in \(q,u,z_1,\ldots,z_N\) at radii \(Q,U,1,\ldots,1\). From (10),

\[
\|[t^k]\mathcal R(t;Z)\|_{Q,U;1^N}
\le[t^k]\left[
\frac{(1+Qt)(1+Ut)}{(1-t)(1-QUt)}
\right]^N
\le\binom{4N+k-1}{k}.
\tag{14}
\]

Consequently,

\[
\boxed{
\|H_k\|_{Q,U;1^N}
\le\frac{1+QU}{(1-Q)(1-U)}
\binom{4N+k-1}{k},
\qquad k\ge1.
}
\tag{15}
\]

For any fixed \(0<s<1\), this also gives

\[
\sum_{k\ge1}s^k\|H_k\|_{Q,U;1^N}
\le\frac{1+QU}{(1-Q)(1-U)}
\bigl[(1-s)^{-4N}-1\bigr].
\tag{16}
\]

Thus the complete orientation difference has a polynomial parameter-gap cost and only a rank-linear logarithmic generating cost. This controls the finite polynomial side of (12), rather than the separate rational functions \(S_k,S_k^-\) or their thermal averages.

## Marked generator and first-mode action

Sum (7) over \(i\), and use (9). The complete signed bath is stationary for the rational difference operator

\[
\mathcal L_hF
=\sum_i a_i(Z)\bigl(F(T_i^{-1}Z)-F(Z)\bigr),
\qquad
\boxed{\mathscr I_N[\mathcal L_hF]=0.}
\tag{17}
\]

No positivity or Markov interpretation of \(\mathcal L_h\) is asserted. For the coherent first-mode source,

\[
\mathcal L_h e^{s p_1+t p_{-1}}
=e^{s p_1+t p_{-1}}
\sum_i a_i(Z)
\left[
e^{s(h^{-1}-1)z_i+t(h-1)z_i^{-1}}-1
\right].
\tag{18}
\]

Equivalently, with \(\alpha=h^{-1}-1\) and \(\gamma=h-1\),

\[
\mathcal L_h(p_1^r p_{-1}^s)
=\sum_{\substack{0\le a\le r,\ 0\le b\le s\\a+b>0}}
\binom ra\binom sb\alpha^a\gamma^b
p_1^{r-a}p_{-1}^{s-b}S_{a-b}.
\tag{19}
\]

This is the complete rational source action, including the zero-mode terms \(a=b\).

For \(F=p_1\), equation (17) gives \(\mathscr I_N[S_1]=0\), also forced by global degree. The first nontrivial neutral insertion is \(X=p_1p_{-1}\). Equations (17) and (19) give

\[
\mathscr I_N[p_{-1}S_1-hp_1S_{-1}]
=(1-h)\mathscr I_N[S_0].
\tag{20}
\]

The functional is invariant under \(Z\mapsto Z^{-1}\). Combining this with (13) at \(k=1\) turns (20) into

\[
\boxed{
(1-p)\mathscr I_N[X]
+(p-h)\mathscr I_N[p_1S_{-1}]
=(1-h)\mathscr I_N[S_0].
}
\tag{21}
\]

In the physical substitution \(h=quw\), the extra rational marked functional is multiplied by the explicit defect \(p-h=qu(1-w)\). At \(h=p\), this term disappears. Even there, (21) retains \(\mathscr I_N[S_0]\); the identity does not identify that zero-mode functional with the unmarked mass.

## Remaining closure

Equations (7), (12), and (17) are exact identities for the complete signed native bath, with all source marks and the original thermal parameter retained. Their contour proof cancels the crossed divisors rather than discarding a residue or an inner boundary contribution. The polynomial resolvent in (12) has the quantitative generating bound (16).

The remaining terms are explicit. Equation (19) generates rational \(S_k\) insertions, and (12) removes only one forward/backward combination of them. The first neutral identity already leaves the zero mode and one rational marked functional in (21). Controlling these complete signed functionals, or closing their hierarchy by an additional identity, is still required for an unrestricted source estimate. Replacing them by the total variation of the original bath would reintroduce the known quadratic rank loss outside the accretive chamber.
