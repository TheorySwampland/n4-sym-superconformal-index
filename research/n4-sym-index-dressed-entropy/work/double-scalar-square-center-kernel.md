# Growing square center kernel

Date: 2026-10-20. The complete interaction between two captured square alphabets has an exact sixteen-factor boundary product. For any number of squares, it exhibits pairwise double poles at center ratios $t/u$ and $u/t$. These poles remain if only the original external corners are kept in the exceptional scalar kernel. Thus a growing square stratum cannot be treated as that smaller kernel times a holomorphic annular source of fixed width. Retaining all four physical slots per square keeps these poles in the full scalar kernel and leaves the original source holomorphic; the nontrivial captured cycle must then also be retained. This is an algebraic current interface, not a norm or a noncancellation theorem for the complete index. The deduction awaits independent review.

The local square period and its actual closed-circle realization are [double-scalar-mixed-square-capture.md](double-scalar-mixed-square-capture.md) and [double-scalar-closed-square-current.md](double-scalar-closed-square-current.md). The original-trace construction is [double-scalar-trace-square-period.md](double-scalar-trace-square-period.md). The calculation below applies to arbitrarily many square components and keeps every pair factor between distinct components.

## Complete square interaction

Use the exact scalar reference pair kernel
$$
Q(z)=\frac{(1-z)(1-z^{-1})(1-tu z)(1-tu/z)}{(1-tz)(1-t/z)(1-uz)(1-u/z)}.
\tag{1}
$$
For generic distinct scalars, put
$$
\mathcal A=\{1,t,u,tu\},\qquad
\mathcal B(z;t,u)=\prod_{a\in\mathcal A}\prod_{b\in\mathcal A}Q(za/b).
\tag{2}
$$
The alphabet includes both original external corners $1,tu$ and both captured core slots $t,u$. Its members are physical slots, so the two coinciding contents at $t=u$ still have their original multiplicity. Equation (2) is the full interaction between two square components whose base-root ratio is $z$.

Set
$$
\sigma_{-1}=\sigma_0=1,\qquad \sigma_1=\sigma_2=-1.
$$
Then the exact rational identity is
$$
\boxed{
\mathcal B(z;t,u)
=\prod_{a,b\in\{-1,0,1,2\}}
\left[(1-zt^au^b)(1-z^{-1}t^au^b)\right]^{\sigma_a\sigma_b}.
}
\tag{3}
$$

To prove it, write $Q(z)=q(z)q(z^{-1})$, where
$$
q(z)=\frac{(1-z)(1-tu z)}{(1-tz)(1-uz)}.
$$
The content-ratio multiplicity polynomial of $\mathcal A$ is
$$
(2+T+T^{-1})(2+U+U^{-1}).
$$
The divisor polynomial of $q$ is $(1-T)(1-U)$. Their product factors as
$$
\begin{aligned}
&(1-T)(2+T+T^{-1})(1-U)(2+U+U^{-1})\\
&\qquad=(T^{-1}+1-T-T^2)(U^{-1}+1-U-U^2).
\end{aligned}
$$
This gives (3), with no discarded monomial or scalar factor. The content-ratio multiset is invariant under inversion, so the second half of (3) follows with the same multiplicities.

For $k$ square components with base roots $c_1,\ldots,c_k$, every interaction between different components is therefore exactly
$$
\boxed{
\mathscr B_k(c;t,u)
=\prod_{1\le\alpha<\beta\le k}
\mathcal B(c_\alpha/c_\beta;t,u).
}
\tag{4}
$$
In a separated local product-wall chart, taking the three normal residues of each square multiplies (4) by the $k$ internal square activities and evaluates the unchanged source on the full alphabet $\bigcup_\alpha c_\alpha\mathcal A$. Any spectator interactions are retained as well. This follows because every factor between different squares is holomorphic on that separated normal chart and can be evaluated after the local residues. It does not replace the full current by independent scalar activities at a collision between components.

## Necessary exceptional alphabet

At generic $t,u$, equation (3) has a double pole at each of
$$
z=t/u,\qquad z=u/t.
\tag{5}
$$
For example, at $z=t/u$, the factors with exponents $(a,b)=(-1,1)$ in the $z$ half and $(1,-1)$ in the $z^{-1}$ half each occur in the denominator. No numerator factor vanishes there for multiplicatively generic scalars. The two original external corners alone instead have cross-kernel
$$
\mathcal E(z;t,u)=Q(z)^2Q(ztu)Q(z/(tu)).
\tag{6}
$$
This function is finite and nonzero at $z=t/u,u/t$ under the same generic exclusions. Hence
$$
\mathcal B/\mathcal E
$$
has genuine double poles at both sites.

Consequently, factoring the full scalar kernel of only the $2k$ original external corners leaves a meromorphic multiplier with these pairwise poles for every pair of components. As $t/u\to1$, the poles approach the center diagonal. No fixed-width annular neighborhood of the unit center torus can support a holomorphic multiplier uniformly in the color separation. With equal scalar moduli they can lie directly on the real center-ratio circle; with unequal moduli arbitrarily near equality they lie arbitrarily near it.

The internal square activity is independent of $z$ and is generically nonzero. The physical regular factor is an exponential and is nonzero wherever it is holomorphic. Thus those factors do not cancel (5) in the local residue density. A subsequent signed integration or a sum over further capture strata can cancel a density; no statement here excludes that possibility.

Keeping all $4k$ physical slots in the exceptional kernel changes the conclusion. The poles in (5) then already belong to that full kernel. The source remains the original holomorphic source evaluated on the original physical alphabet. The square integrations must be represented by their closed Leray cycles or by an equivalent completed residue current, including the appropriate continuation when components collide. Equations (3)–(6) therefore identify which physical slots must remain in the kernel; they do not obstruct this larger-kernel construction.

## Coalescing center scale

The color-confluent cross-kernel itself has a simple exact specialization. Set $t=u=q$, with $q\ne0$ and $q^j\ne1$ for $1\le j\le4$. Then
$$
\mathcal B(z;q,q)
=\prod_{j=-2}^4\left[(1-q^jz)(1-q^j/z)\right]^{e_j},
\tag{7}
$$
where
$$
(e_{-2},e_{-1},e_0,e_1,e_2,e_3,e_4)
=(1,2,-1,-4,-1,2,1).
$$
These are the coefficients of $(q^{-1}+1-q-q^2)^2$. In particular,
$$
\boxed{
\lim_{z\to1}(z-1)^2\mathcal B(z;q,q)
=-\frac{(1-q^3)^4(1-q^4)^2}{q^8(1-q)^4}
=:\mathcal L(q)\ne0.
}
\tag{8}
$$
For distinct fixed numbers $s_1,\ldots,s_k$ and $c_\alpha=e^{\epsilon s_\alpha}$, this gives the growing-rank collision law
$$
\mathscr B_k(c;q,q)
\sim
\mathcal L(q)^{k(k-1)/2}\,
\epsilon^{-k(k-1)}
\prod_{\alpha<\beta}(s_\alpha-s_\beta)^{-2}.
\tag{9}
$$
Equation (9) is a statement about the full cross-kernel, not about the color-confluent square activity. The latter requires the three composite walls to be grouped and cannot be specialized term by term. Also, $\mathcal L(q)$ vanishes at the exact cubic root, which is excluded in (8); generic exterior $q$ arbitrarily close to that root still gives a nonzero coefficient. These distinctions prevent using (9) as a lower bound for the completed physical current.

## Source width and cycle

Every square has content depth two. If the square centers lie in a common radial band and $|\log|t||,|\log|u||\le\delta$, the spread of the logarithmic moduli of its contents is at most $2\delta$. Taking arbitrarily many such squares does not increase that depth. Therefore, if $2\delta$ fits inside a fixed spare part of the physical source annulus of width proportional to $\beta$, the full $4k$-slot source has an extrinsic coordinatewise physical-slot neighborhood of width $c\beta$ independent of $k$. Its norm may grow with $k$ and the total rank; only the width is asserted.

This statement does not give uniform clearance for the Leray circles. Their radii may have to shrink near collisions of square components, and the real trace must be preserved by a trace-tangent parametrization. A closed cycle with shrinking clearance is not an ordinary fixed-width multiplier norm. The growing-deficit problem must retain the full exceptional kernel and control these completed captured cycles, or prove a larger regrouping that removes their polar strata. The scalar factorization above supplies the exact pairwise factors that such a construction must include.
