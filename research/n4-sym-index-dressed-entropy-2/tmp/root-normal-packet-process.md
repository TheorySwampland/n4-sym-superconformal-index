# Closed-packet process and joint normal jet

Date: 2026-10-28. Tenth analytic batch. Status: an exact positive marked process, an evaluated inverse-free determinant for the complete scalar contacts, and an exact joint filtration through the required order-\(N\) normal range. The retained signed residual integrals are not evaluated at the gravitational entropy. The derivations await independent review.

The complete unit entry and [ninth continuation](../output/ninth-continuation.md) were reread. No AGENTS2 instruction, unpinned old-unit material, numerical scan, or independent review is used. The global string identity is inherited at old-unit commit `fa83ee2114784bf15feb4deebdc192b9a7d71d37`; the preceding [signed completion](finite-density-signed-complement.md) supplies its balanced-center normalization.

The main new contact formula is as follows. For a residual composition with lengths \(B_1,\ldots,B_j\), none divisible by five, and total residual rank \(r\), set

\[
C_{ab}=\frac1{1-x^{(B_a+B_b)/2}z_a/z_b},\qquad
C^+_{ab}=\frac1{1-x^5x^{(B_a+B_b)/2}z_a/z_b}.
\tag{1}
\]

If all closed strings have total length \(5K\), their complete scalar contact integration satisfies

\[
\boxed{
(\det C)\,\Phi^{\rm sc}_{K,B}(z)
=X^{-Kr}\frac{[y^K]\{Z_Q(y)\det(C-yC^+)\}}{z_K},
\quad X=x^5,
\quad Q=X^{-1},
}
\tag{2}
\]
\[
Z_Q(y)=\prod_{n\ge1}(1-yQ^n)^{-1},
\qquad z_K=[y^K]Z_Q(y)=\frac{Q^K}{(Q;Q)_K}.
\]

The actual joint current uses the right side of (2), with no division by \(\det C\). Every closed-string length and contact is included. Inserting the complete regular source remains an exact heat operation, specified below.

After complete center integration and scalar normalization, the joint term with \(a\) closed paths attached to residual vertices and \(b\) regular-source insertions involving closed strings is divisible by

\[
\boxed{(1-x^5)^{a+b}.}
\tag{3}
\]

Thus every normal jet through order \(k\), including \(k\asymp N\), retains exactly the finite range \(a+b\le k\). The higher joint terms have zero contribution to those jets; they are not bounded by a discarded unsigned tail.

## Physical source and balanced contour

Keep the four independent variables \((x,u,v,p)\), with \(q=xuv/p\), and

\[
f_m=x^m+g_m,\quad g_m=(1-x^m)h_m,
\quad h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\quad G=\sum_mg_m/m.
\tag{4}
\]

Use \(x=\zeta e^\delta\), \(\zeta=e^{-2\pi i/5}\), initially with real \(\delta>0\), and \(N\delta<c\) for a fixed sufficiently small analytic margin. A string of length \(L\) is balanced as

\[
\{x^{a-(L-1)/2}z:0\le a<L\},\qquad |z|=1.
\]

The simultaneous deformation from the original string centers crosses no scalar pole: during the deformation its denominator modulus is \(|x|^{(1-t/2)L_a+(t/2)L_b}>1\). The complete physical source remains inside its original analytic annulus. The exact SU factor is always \((1-x)e^{-G}\), outside the new packet markers. Scalar normalization is \(D_N=(x;x)_N/(1-x)\); at algebraic rank zero this convention gives \(D_0=(1-x)^{-1}\) and \(P_0=e^{-G}\).

For a closed length \(L=5k\) and residual length \(B\), the scalar pair factor on this contour is

\[
F_{L,B}(z)=x^{-L(B-1)}
\frac{(1-x^{(B-L)/2}z)(1-x^{(B-L)/2}/z)}
{(1-x^{(L+B)/2}z)(1-x^{(L+B)/2}/z)}.
\tag{5}
\]

For real \(\delta>0\), it obeys \(|F_{L,B}|\le1\). The preceding completion retained these contacts in a positive measure \(\mu_{K,X}\) on all closed-string partitions and centers, with normalization

\[
Z_K^{\rm pack}(x)
=\frac{X^{-2K^2}}{(X;X)_K}
=\frac{(-1)^KX^{-(5K^2+K)/2}}{(Q;Q)_K}.
\tag{6}
\]

Equivalently, with \(b_j=j(j-1)/2\), the fine-rank normalization is

\[
\boxed{Z_K^{\rm pack}(x)=x^{-b_{5K}}\frac{X^{b_K}}{(X;X)_K}
=(-1)^Kx^{-b_{5K}}z_K.}
\tag{7}
\]

This includes the common sign of the complete closed-string family.

## Positive marked determinantal process

The measure \(\mu_{K,X}\) has a useful exact grand representation. On
\(\mathbb Z_{\ge1}\times\mathbb T\), with counting measure and normalized circle measure, define for \(0<y<Q^{-1}\)

\[
L_y((k,z),(\ell,w))
=\sum_{n\ge1}(yQ^n)^{(k+\ell)/2}z^{-n}w^n.
\tag{8}
\]

This is positive and trace class. The vectors
\(v_n(k,z)=(yQ^n)^{k/2}z^{-n}\) are mutually orthogonal, with squared norm
\(a_n/(1-a_n)\), \(a_n=yQ^n\). Therefore

\[
\det(I+L_y)=\prod_{n\ge1}(1-a_n)^{-1}=Z_Q(y).
\tag{9}
\]

The coefficient of total mark \(\sum k=K\) in its positive L-ensemble is exactly \(\mu_{K,X}\). This follows directly from the balanced negative Gram kernel and the common sign \((-1)^K\); no grand-rank Gaussian average is taken. Its correlation kernel is

\[
\mathcal K_y((k,z),(\ell,w))
=\sum_{n\ge1}(1-a_n)a_n^{(k+\ell)/2}z^{-n}w^n.
\tag{10}
\]

For a bounded multiplicative weight \(V_k(z)\), its complete canonical expectation is

\[
\mathbb E_{\mu_{K,X}}\prod_iV_{k_i}(z_i)
=\frac{[y^K]\det(I+M_VL_y)}{z_K}.
\tag{11}
\]

Formula (11) may first be used near \(y=0\) and then coefficientwise. The coefficient is taken before any auxiliary source integration.

## Exact length law

Let \(J\) be the number of closed strings and \(D=K-J\) their coarse excess length. Marking each point by \(w^{k-1}\) gives

\[
Z_Q(y;w)=\prod_{n\ge1}
\frac{1+(1-w)yQ^n}{1-wyQ^n}.
\]

Its functional equation

\[
(1-wyQ)Z_Q(y;w)
=(1+(1-w)yQ)Z_Q(Qy;w)
\]

determines every coefficient and proves

\[
\boxed{
\mathbb E_{\mu_{K,X}}w^D
=\prod_{j=0}^{K-1}\bigl[Q^j+(1-Q^j)w\bigr].
}
\tag{12}
\]

Thus \(D\) has the law of a sum of independent Bernoulli variables with parameters \(1-Q^j\). This is a statement about the mark marginal, not independence of the center positions.

Put

\[
\lambda=\sum_{j=0}^{K-1}(1-Q^j)
\le\frac{5\delta K(K-1)}2.
\tag{13}
\]

Then

\[
\mathbb E e^{tD}\le e^{\lambda(e^t-1)},\qquad
\mathbb E\sum_i k_i^2\le K+\lambda^2+2\lambda.
\tag{14}
\]

The second inequality uses \(\sum_i k_i^2\le K+D^2+D\). At \(\delta=\tau/N^2\), fixed \(\tau\), and \(K/N\to\kappa\), one has
\(D\Rightarrow\mathrm{Poisson}(5\tau\kappa^2/2)\). The exact formulas (12)–(14), rather than this limiting description, are used below. They also retain every long string when \(\tau\) grows.

## Completed contact determinant

Rotate each balanced closed center by \((-1)^k\), so its kernel is the positive one in (8). The residual Cauchy matrix is \(C\) in (1). Before integration, the full scalar determinant is a block determinant coupling those residual vectors to the closed Gram vectors.

The Fredholm minor identity gives

\[
\det(I+L_y)\det\bigl(C-B_y(I+L_y)^{-1}A_y\bigr).
\tag{15}
\]

The closed row signs are included in \(A_y\). In the spectral basis \(v_n\), the residual Schur complement is

\[
-\sum_{n\ge1}(1-yQ^n)
x^{-n(B_a+B_b)/2}z_a^{-n}z_b^n
=C_{ab}-yC^+_{ab}.
\tag{16}
\]

Equations (15)–(16) follow first with finite Fourier cutoffs and then by trace-class convergence. The final determinant has no inverse of \(C\), so coincident residual centers cause no division by a vanishing residual determinant.

Restoring \(x^{-b_N}\), relative to \(x^{-b_r}x^{-b_{5K}}\), supplies \(x^{-5Kr}=X^{-Kr}\). This proves (2) with the exact fine-rank normalization.

Define the complete mixed row determinant

\[
\mathfrak D_a(C,C^+)
=\sum_{\substack{S\subseteq\{1,\ldots,j\}\\|S|=a}}
\det C[S\leftarrow C^+],
\]

where the rows in \(S\) are replaced. Then (2) is the finite evaluated sum

\[
\boxed{
(\det C)\Phi^{\rm sc}_{K,B}
=X^{-Kr}\sum_{a=0}^{\min(K,j)}
(-1)^a Q^{-a}(Q^{K-a+1};Q)_a
\mathfrak D_a(C,C^+).
}
\tag{17}
\]

Every coefficient in (17) is exact, and its normal order at \(X=1\) is \(a\). No fixed contact cutoff is imposed. Algebraically, selecting row \(b\) from \(C^+\) is equivalent to increasing that residual length by five and replacing its balanced center by \(x^{5/2}z_b\). These center shifts are retained in (17); they are not silently moved back to the unit circle. The complete source on the original residual strings also remains present, so this row identity alone does not identify a mixed determinant with an original index at higher rank.

For one residual singleton and \(K=1\), (17) gives

\[
\Phi^{\rm sc}_{1,(1)}
=X^{-1}\frac{2-X-x}{1-Xx},
\]

which is exactly the circle average of the balanced length-five contact (5).

## Complete regular source as a heat operation

Let \(A_{\pm m}\) be the closed-string power sums and \(B_{\pm m}\) the residual power sums. Their complete regular-source difference is

\[
\Delta R
=\sum_{m\ge1}\frac{g_m}{m}
\bigl(A_mB_{-m}+A_{-m}B_m+A_mA_{-m}\bigr).
\tag{18}
\]

Introduce independent source times \(s_m,t_m\) into (11) by multiplying \(V_k(z)\) by the exact one-string exponential generating \(A_m,A_{-m}\). Denote that canonical functional by \(\mathcal C_{K,B}(s,t)\). The full conditional packet functional is exactly

\[
\boxed{
\Phi_{K,B}
=\left.
\exp\!\left[
\sum_{m\ge1}\frac{g_m}{m}
\left(B_{-m}\partial_{s_m}
+B_m\partial_{t_m}
+\partial_{s_m}\partial_{t_m}\right)
\right]\mathcal C_{K,B}(s,t)
\right|_{s=t=0}.
}
\tag{19}
\]

At a finite mode cutoff this is the elementary Gaussian/heat identity. The rank coefficient is extracted first. Geometric source decay and the bounded finite-rank string annulus then restore every physical mode by dominated convergence. Equation (19), rather than the bath-free value (17), is used for the exact normal-jet statement below. No Gaussian-averaged infinite grand-rank series is asserted.

## Conditional bath estimate at \(\delta=\tau/N^2\)

The marked process gives a sharper full-source estimate than a pointwise bound. For real nonnegative weights \(b_k\) and \(m\ne0\), its canonical variance obeys

\[
\boxed{
\mathbb E_{\mu_{K,X}}
\left|\sum_i b_{k_i}z_i^m\right|^2
\le\mathbb E_{\mu_{K,X}}\sum_i b_{k_i}^2.
}
\tag{20}
\]

To prove (20), differentiate the Fredholm multiplicative-functional identity twice, or equivalently use the determinantal covariance formula with (10). The diagonal term is the right side. For \(m>0\), the cross term at levels \(n,n+m\), multiplied by \(Z_Q(y)\), is

\[
Z_Q(y)(1-yQ^n)(1-yQ^{n+m})
\left(\sum_{k\ge1}b_k y^kQ^{k(n+m/2)}\right)^2.
\]

Its coefficients are nonnegative: the two displayed linear factors cancel two distinct factors of \(Z_Q\). Canonical extraction therefore subtracts a nonnegative term. Negative \(m\) gives the same conclusion. Weights growing with \(k\) can first be truncated at \(K\), which does not change the required canonical coefficient.

After the closed-center rotation, the exact power-sum amplitude of a mark \(k\) is

\[
a_{k,m}(\delta)
=\frac{\sinh(5km\delta/2)}
{\sinh(m\delta/2-\pi i m/5)}.
\tag{21}
\]

Its phase is independent of \(k\). Thus (20) applies to its positive real numerator. If \(5\nmid m\),
\(|a_{k,m}|\le Cmk\delta e^{5km\delta/2}\); if \(5\mid m\),
\(|a_{k,m}|\le5k e^{5km\delta/2}\). Equations (14), (18), and the complete geometric mode envelope imply, uniformly in every residual composition and center,

\[
\boxed{
\mathbb E|\Delta R|
\le C_t\delta\left[
r\sqrt{K+\lambda^2+2\lambda}
+K+\lambda^2+2\lambda
\right].
}
\tag{22}
\]

The positive and negative closed power sums have the same common complex factor in (21), so the expectation of their absolute product is precisely the variance controlled above. Resonant source modes use their retained factor \(g_m=O(m\delta\rho^m)\); nonresonant modes use the first bound following (21). Every mode is summed.

The pointwise complete-source estimate remains \(|\Delta R|\le C_t\delta N^2\). Since the scalar contact product is contractive,

\[
\left|\Phi_{K,B}-\Phi^{\rm sc}_{K,B}\right|
\le e^{C_t\delta N^2}\mathbb E|\Delta R|.
\tag{23}
\]

For every fixed bounded \(\tau\ge0\), \(\delta=\tau/N^2\) consequently gives

\[
\boxed{
\Phi_{K,B}=\Phi^{\rm sc}_{K,B}+O_{t,\tau}(N^{-1/2}),
}
\tag{24}
\]

uniformly for all \(K,r\) with \(r+5K=N\). This genuinely widens the conditional packet comparison from an exponentially thin sequence to the normal scale \(N^{-2}\). It does not give an entropy-negligible error after an arbitrary residual signed integral. The exact heat operation (19) remains in the joint current and is not replaced by (24) for coefficient asymptotics.

For growing \(\tau\), (22)–(23) remain explicit while their right sides need not tend to zero. At \(\tau=O(N)\), the complete packet source itself still has at most \(e^{O(N)}\) pointwise growth. No nonvanishing or relative signed estimate is inferred from that bound.

## Joint incidence and source filtration

Put \(\varepsilon=1-x^5\). Before integrating any residual center, expand the scalar determinant into permutation cycles. A component containing residual vertices contains maximal paths of closed vertices between successive residual vertices. Let \(a\) be the total number of nonempty such paths. Let \(b\) be the Taylor order in a marker multiplying \(\Delta R\) once per insertion, without Adams substitution.

The source difference has the exact analytic factorization

\[
\Delta R=\varepsilon\,\mathcal A_N,
\tag{25}
\]

on the common complex string annulus near \(x=\zeta\). For nonresonant modes each closed power sum is divisible by \(1-x^5\); for resonant modes \(g_m\) has that factor. These statements use the complete geometric sums for every closed length, with independent transverse fugacities. The quotient has analytic norm \(O_t(N^2)\) on a sufficiently small normal disk of width \(c/N\).

Now retain a fixed scalar permutation term. Every nonempty closed path consumes at least one coarse unit, so pure closed cycles use at most \(K-a\) such units. They supply at most \(K-a\) scalar root poles. A cycle containing residual vertices is resonant only when the total residual slot length in that cycle is divisible by five. There are at most \(\lfloor r/5\rfloor\) such cycles. Thus the total pole order is at most

\[
K-a+\lfloor r/5\rfloor
=\lfloor N/5\rfloor-a.
\]

The original scalar normalization has order \(\lfloor N/5\rfloor\), and (25) adds \(b\) zeros. Therefore the **complete signed, scalar-normalized** incidence/source current satisfies

\[
\boxed{
\mathcal J_{N;a,b}(x,u,v,p)
\in(1-x^5)^{a+b}\mathcal O_{x=\zeta}.
}
\tag{26}
\]

This statement holds before summing any selected family of residual compositions, and survives their complete signed sum. The source insertion is the full \(\mathcal A_N^b/b!\); it has not been reduced to finitely many Adams modes. At \(b=0\), the degree-\(a\) term of (17) is exactly the resummed closed-path contribution.

For every integer \(k\ge0\), the exact remainder

\[
\sum_{a+b>k}\mathcal J_{N;a,b}
\]

has zero normal jets through order \(k\). In particular, with \(k=\lfloor N/5\rfloor-1\), it contributes nothing to the entire fifth-root principal part of the original index. The finite retained triangular family \(a+b\le k\) includes the full regular-source correction. This is an exact remainder statement, not a small-error assertion on one radial slice.

## Uniform complex domain after complete integration

A conditional contact function at fixed residual centers can have nearby complex contact poles. No uniform disk for that conditional function is assumed. Instead perform **all** center integrations in each incidence/source term before taking normal jets.

The weighted-cycle Laurent calculation supplies one denominator \(1-x^L\) for each permutation cycle, where \(L\) is its total fine slot length. On

\[
|\log(x/\zeta)|\le c/N,
\tag{27}
\]

with a sufficiently small fixed \(c\), nonresonant closures remain uniformly separated from zero. A resonant closure \(L=5h\) factors as

\[
1-x^{5h}=(1-x^5)\sum_{j=0}^{h-1}x^{5j},
\qquad
\left|\sum_{j=0}^{h-1}x^{5j}\right|\ge h/2.
\]

Scalar normalization clears all these poles, with the remaining order described in (26). The quotient of scalar factors has size \(e^{O(N\log N)}\). The scalar exponent of a source Laurent monomial is \(O(N\sum|n_i|)\); choosing \(c\) below the fixed gauge-annulus margin preserves its exponential Fourier decay. Hence the pole-cleared source sum converges normally on (27), including the residual integrations.

For \(a,b,k\le c_1N\), these estimates give a bound of the form

\[
\left|[\varepsilon^k]\mathcal J_{N;a,b}\right|
\le
e^{C_tN^2+O_{t,c_1}(N\log N)}.
\tag{28}
\]

Here \(C_tN^2\) is the unchanged complete residual-source allowance. The additional incidence combinatorics, the factor \((C_tN^2)^b/b!\), and the order-\(N\) Cauchy cost from the radius \(c/N\) contribute only \(O(N\log N)\). There is no \(N^3\) cost from an exponentially thin normal contour. Equation (28) is a uniform jet-range bound, not a sharp entropy estimate: it does not evaluate the surviving signed residual-source current.

## What remains

The completed scalar contacts now have the finite determinant (17), the complete regular source remains in the exact heat operation (19), and the triangular rule (26) retains precisely the joint orders needed for the full fifth-root principal part. The conditional bath estimate (24) is a separate evaluated average and is not used as an entropy error.

The original coefficient problem still requires the signed values of those retained residual integrals, their assembly with the polynomial contribution and other roots, and the four-charge window limits. No benchmark lower rate, new full-index equality density, or counterexample is claimed. The improvement is a controlled order-\(N\) normal formulation with an exact signed remainder, rather than another root-value approximation or a larger discarded family.
