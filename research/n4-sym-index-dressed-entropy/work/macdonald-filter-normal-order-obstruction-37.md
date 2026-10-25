# Original filter inside the completed source current

Date: 2026-10-25. Batch 37. The prescribed central and diffuse filters have an exact differential action on the complete source trace. Moving that action outside the signed current and estimating it as an independent occupation multiplier has a sharp obstruction: at transverse degree zero, its norm on a homogeneous occupation space of degree \(K_N\asymp N^2\) grows as \(\exp\{K_N\log N+O(N^2)\}\) on admissible complex first-nome phases at radius \(e^{-\beta/N}\). The rank normalization and original threshold are retained. This is an obstruction to the proposed separate operator estimate, not a lower bound for a filtered physical residue.

The [entry](../ENTRY.md) and [original question](../input/81-n4-sym-index-dressed-entropy.md) were read in full. The style-markdown skill is used. The exact source trace is from [the complete-source operator](macdonald-complete-source-nilpotent-trace-35.md); the original filter convention is fixed in [the source-radius note](antipodal-source-radius-obstruction-35.md#original-filter). The companion [complete-current regrouping](macdonald-source-operator-regrouping-37.md) keeps the filter inside each physical moment and is compatible with the obstruction below. These deductions await independent review.

## Exact filter action

Write \(X_1=p_1(Z)p_1(Z^{-1})\) and \(\chi_1=(1-p)/(1-t)\). Temporarily regard the Adams components \(B_n\) as independent variables. The complete auxiliary \(U(N)\) source is

\[
E(B;Z)=\exp\!\left(\sum_{n\ge1}\frac{B_nX_n}{n\chi_n}\right),
\qquad \chi_n=\frac{1-p^n}{1-t^n}.
\tag{1}
\]

For the unchanged filter polynomial \(F_N(Q)\), with \(Q=1-X_1/N^2\), the exact identity is

\[
\boxed{
F_N(Q)E(B;Z)
=F_N\!\left(1-\frac{\chi_1}{N^2}\partial_{B_1}\right)E(B;Z).
}
\tag{2}
\]

The derivative is taken before imposing the physical virtual alphabet. At each scalar coefficient both sides are finite sums of finite gauge insertions. Thus (2) passes through the original physical integral, its meromorphic continuation, multiplication by the universal scalar clearing factor, and extraction of every normal Laurent coefficient. It includes actual contour incidence without choosing a separate residue decomposition.

Write \(F_N(1-x)=\sum_{s=0}^{K_N}\beta_sx^s\). On an occupation monomial \(B_1^M\), relative to that monomial, the normal-ordered filter multiplier is

\[
\boxed{
\mathscr F_{N,M}(B_1)
=\sum_{s=0}^{\min(K_N,M)}\beta_s(M)_s
\left(\frac{\chi_1}{N^2B_1}\right)^s,
\qquad (M)_s=\frac{M!}{(M-s)!}.
}
\tag{3}
\]

For a partition \(\lambda\), set \(M=m_1(\lambda)\). Formula (3) multiplies its source occupation term, although the inverse powers of \(B_1\) encode the degree-lowering action of (2). It must not be replaced by \(F_N(1-M\chi_1/(N^2B_1))\): falling factorials, rather than powers, are exact.

At \(z=0\), the physical source has \(B_n=u^n\). The filter may move a term of homogeneous degree \(d\) to scalar degree \(d-s\), \(s\le K_N\). This is one reason to keep the filter inside the moments in the companion formulation, where the physical source degree remains separated from the filter degree.

## Exact binomial coefficient and sign

Keep the original fixed threshold \(0<\tau<1\), put \(J=\lfloor\tau K\rfloor\), and take the original complementary pair

\[
C_K(Q)=\sum_{j=0}^{J}\binom KjQ^j(1-Q)^{K-j},
\qquad D_K(Q)=1-C_K(Q).
\tag{4}
\]

If the prescribed convention uses another integer rounding, retain that integer \(J\); the proof only needs \(0\le J<K\). Set \(L=K-J\). Expansion in \(x=1-Q\) gives exactly

\[
\boxed{
C_K(1-x)=\sum_{s=L}^K
(-1)^{s-L}\binom Ks\binom{s-1}{L-1}x^s.
}
\tag{5}
\]

For example, expanding the right binomial tail in (4) gives the coefficient
\(\binom Ks\sum_{r=L}^s(-1)^{s-r}\binom sr\); the finite alternating-binomial identity reduces it to (5). In particular the coefficient of \(x^K\) is \((-1)^J\binom{K-1}J\).

Suppose the ratio in (3) is negative real, say \(\chi_1/(N^2B_1)=-r\), \(r>0\), and take \(M=K\). Every nonzero summand then has the same sign \((-1)^L\). Consequently

\[
\boxed{
|\mathscr C_{N,K}|
=\sum_{s=L}^K\binom Ks\binom{s-1}{L-1}(K)_s r^s
\ge \binom{K-1}J K!r^K.
}
\tag{6}
\]

No cancellation estimate is used in (6). Since \(\mathscr D_{N,K}=1-\mathscr C_{N,K}\), both complementary multipliers have the same leading logarithmic growth whenever the last expression tends to infinity.

There is also a uniform upper bound. Taking absolute coefficients in each original binomial term of (4), and using \((K)_s\le K^s\), gives

\[
|\mathscr C_{N,K}|\le
\sum_{j=0}^J\binom Kj(1+Kr)^j(Kr)^{K-j}
\le(1+2Kr)^K.
\tag{7}
\]

The threshold has not been changed in the lower bound, and enlarging the finite sum is used only in the upper bound.

## Entropy-scale nome phase

Fix \(a\ge1\) and \(\beta>0\). Put

\[
\rho_N=e^{-\beta/(N+1)},\qquad
\zeta=e^{\pi i/a},\qquad
p_N=\rho_N\zeta,\qquad
t_0=-p_N^{-a}=\rho_N^{-a}.
\tag{8}
\]

The point lies on the same coefficient-norm nome circle used for the adapted chart \(u=p^av\), \(|v|=\rho_N\). It is not a new coefficient chamber. At \(h=0\),

\[
\chi_1(p_N,t_0)
=\frac{1-\rho_N\zeta}{1-\rho_N^{-a}},
\qquad
|\chi_1|=\frac{|1-\zeta|}{a\beta}N(1+o(1)).
\tag{9}
\]

Choose the phase of \(v\), with its modulus unchanged, so that

\[
u_N=-\rho_N^{a+1}\frac{\chi_1}{|\chi_1|}.
\tag{10}
\]

Then at transverse degree zero, \(B_1=u_N\) and

\[
\frac{\chi_1}{N^2B_1}=-r_N,
\qquad
r_N=\frac{|1-\zeta|}{a\beta}\frac{1+o(1)}N.
\tag{11}
\]

Let \(K=K_N\) with \(K_N/N^2\to\kappa>0\). Stirling's elementary estimate in (6), together with (7), proves

\[
\boxed{
\log|\mathscr C_{N,K_N}|=K_N\log N+O_{a,\beta,\kappa,\tau}(N^2),
\qquad
\log|\mathscr D_{N,K_N}|=K_N\log N+O(N^2).
}
\tag{12}
\]

In particular, the ratio of either logarithm to \(N^2\log N\) tends to \(\kappa\). The occupation partition \(\lambda=(1^{K_N})\) realizes (12). Multiplication by its ordinary thermal weight \(u^{K_N}\) changes the logarithm only by \(O(N)\). The obstruction therefore survives either an unweighted multiplier norm or the standard thermal weighting.

Every absolute Laurent coefficient norm dominating evaluation on the full \((p,v)\)-torus is at least the magnitude in (12). A bound checked only at positive real \(p\) would miss it: there \(\chi_1=O(1/N)\), while (9) is \(\Theta(N)\). Thus the small positive-real factor cannot establish a coefficient estimate in the original first-nome grading.

## Why the completed current can still cancel it

The occupation diagonal of the complete cleared current at \(\lambda=(1^K)\) contains precisely the reciprocal normalization

\[
k_{N,(1^K)}
=\frac{h^m\mathcal M_N^U[X_1^K]}{K!\chi_1^K}.
\tag{13}
\]

The highest derivative term in (2) cancels that normalization **exactly**:

\[
\left[\beta_KK!\left(\frac{\chi_1}{N^2u}\right)^K\right]
u^Kk_{N,(1^K)}
=\frac{\beta_K}{N^{2K}}h^m\mathcal M_N^U[X_1^K].
\tag{14}
\]

Thus (12) does not give a lower bound for the actual filtered coefficient. It proves that a separate subquadratic bound for the filter multiplier is false, even before transverse corrections. The compensating current factors and the other occupation terms must remain available before applying norms. The marked-moment version of the companion note does so; pulling the filter out with a separate operator norm does not.

The complement identity is exact before every continuation and normal extraction:

\[
\mathscr C_{N,M}+\mathscr D_{N,M}=1.
\tag{15}
\]

Hence the two enormous multipliers in (12) cancel already as an operator identity. This is a second explicit cancellation obligation, independent of the canonical ramified source-pole cancellation. Neither obligation is resolved by the finite paired-source alphabet estimate alone.

## Original group and coefficient scope

For the physical \(SU(N)\) source, differentiation gives \(X_1-1\). Therefore the exact direct analogue of (2) is

\[
F_N(Q)E^{SU}(B;Z)
=F_N\!\left(1-\frac{1+\chi_1\partial_{B_1}}{N^2}\right)E^{SU}(B;Z).
\tag{16}
\]

Equivalently, apply the auxiliary \(U(N)\) identity (2) and divide by the complete physical abelian index exactly once, initially in \(|t|,|u|,|z|,|p|,|tuz/p|<1\), before meromorphic continuation and coefficient extraction. The abelian factor itself depends on \(B_1\), so differentiation of a quotient cannot discard it. No isolated exterior \(U(N)\) residue is used here to infer an \(SU(N)\) coefficient lower bound.

The obstruction (12) concerns the auxiliary normal-ordered operator used in that exact representation. The completed filtered current, the original near-face coefficient estimate, and the main entropy proposition remain unresolved. The new restriction is concrete: the original filter must be absorbed into the signed current, or estimated together with its reciprocal occupation normalization and cancellations.

## Finite algebra check

The [script](macdonald-filter-normal-order-obstruction-37.py), run with \(\texttt{uv run}\), verifies (5), the common sign in (6), and the normalization cancellation in (14) using exact rational arithmetic for every \(1\le K\le16\) and \(0\le J<K\). The [data](macdonald-filter-normal-order-obstruction-37.json) also evaluate the positive sum in (6) for \(K=N^2\), \(J=\lfloor K/3\rfloor\), and \(8\le N\le256\), using the rational phase choice \(a=1\), \(p=-N/(N+1)\), \(u=(N/(N+1))^2\). This rational radial sequence has the same asymptotic scale as (8). These finite checks support the algebra; the inequalities and asymptotic argument above supply the result.
