# Rank-two minimal solution

Date: 2026-10-23. Batch 34. The signed Pearson recurrence together with the previously proved Hermite decay selects the complete physical moment sequence uniquely on a nonempty open parameter region. The proof uses a positive quadratic form after a half-step contour shift. It also gives an explicit bound for the inverse and for errors caused by recurrence residuals, uniformly over all source orders. This is a pointwise analytic result; joint Taylor-coefficient positivity is not asserted.

## Complete functional

Use the notation and exact recurrence from [the Pearson note](ward-native-rank-two-pearson-recurrence-33.md). In this note the parameters are real and satisfy
\[
0<q,u<\sqrt h<1,\qquad p=qu.
\tag{1}
\]
Let \(z=e^{i\theta}\), \(y=z+z^{-1}\), and write
\[
W_0(z)=(z,z^{-1};h)_\infty,
\qquad
r(z)=\frac{(pz,p/z;h)_\infty}
{(qz,q/z,uz,u/z;h)_\infty},
\qquad W=W_0r.
\]
The probability measure \(\mu_h\) has unit-circle density
\((h;h)_\infty W_0/2\), with angular integration normalized by \(d\theta/(2\pi)\). The full functional is
\[
\mathcal L(f)=D\int f\,r\,d\mu_h,
\qquad
D=\frac{(qu;h)_\infty^2}{(q;h)_\infty^2(u;h)_\infty^2}.
\tag{2}
\]
In particular every scalar and determinant layer remains present. Set
\[
P_k(y)=H_{2k}(w+w^{-1}),\quad z=w^2,\quad
n_k=(h;h)_{2k},\quad m_k=\mathcal L(P_k).
\]
The bilinear Hermite norm is
\(\int P_jP_k\,d\mu_h=n_k\delta_{jk}\).

## Positive centered form

The exact Pearson operator is
\[
\mathscr D f=A(z)(f(hz)-f(z))
+A(z^{-1})(f(z/h)-f(z)),
\]
\[
A(z)=\frac{(1-qz)(1-uz)(1-p/(hz))}{1-z}.
\tag{3}
\]
For a symmetric Laurent polynomial \(f\), let \(f^*\) denote coefficient conjugation; on the unit circle this is the ordinary conjugate because \(f(z)=f(z^{-1})\). Detailed balance and a half-step contour shift give the exact identity
\[
\boxed{
\mathcal L(f^*\mathscr Df)
=\frac{D(h;h)_\infty}{2}
\int_{|z|=1}K(z)
\left|f(\sqrt h z)-f(z/\sqrt h)\right|^2
\frac{d\theta}{2\pi},
}
\tag{4}
\]
where
\[
K(z)=
\frac{(\sqrt h z,\sqrt h/z,pz/\sqrt h,p/(\sqrt h z);h)_\infty}
{(q\sqrt h z,q\sqrt h/z,u\sqrt h z,u\sqrt h/z;h)_\infty}.
\tag{5}
\]
Every factor occurs with its complex conjugate, so \(K>0\) on the unit circle in (1).

For completeness, detailed balance first gives
\[
\mathcal L(f\mathscr Df)
=-\frac{D(h;h)_\infty}{2}
\operatorname{CT}_z W(z)A(z)(f(hz)-f(z))^2
\]
for real-coefficient \(f\). On replacing \(z\) by \(z/\sqrt h\), product cancellation gives
\(W(z/\sqrt h)A(z/\sqrt h)=K(z)\). On the unit circle,
\(f(z/\sqrt h)=\overline{f(\sqrt h z)}\), so the negative square becomes the absolute square in (4). Polarization gives the complex sesquilinear identity. The relevant contour shifts cross no poles: after cancellation the inward poles in the detailed-balance step lie at \(qh^{j+1},uh^{j+1}\), and the outward poles in the half-step shift lie beyond \(1/\sqrt h\).

## Explicit gap and inverse

Put
\[
K_0(z)=(\sqrt h z,\sqrt h/z;h)_\infty,
\qquad \kappa(z)=K(z)/K_0(z).
\]
The base form, obtained from \(q=u=0\), is diagonal in the folded Hermite basis:
\[
\mathcal E_0(f,f)=\sum_{k\ge1}\lambda_k n_k|c_k|^2,
\qquad
f=\sum_{k\ge0}c_kP_k,
\qquad \lambda_k=h^{-k}-1.
\tag{6}
\]
It follows that
\(\mathcal E_0(f,f)\ge\lambda_1\operatorname{Var}_{\mu_h}(f)\).

The following explicit constants are finite and strictly positive in (1):
\[
r_*:=\frac{(-p;h)_\infty^2}
{(q;h)_\infty^2(u;h)_\infty^2},
\qquad
\kappa_*:=\frac{(p/\sqrt h;h)_\infty^2}
{(-q\sqrt h;h)_\infty^2(-u\sqrt h;h)_\infty^2}.
\tag{7}
\]
They satisfy \(r(z)\le r_*\) and \(\kappa(z)\ge\kappa_*\). Thus the complete form \(\mathcal E(f,f)=\mathcal L(f^*\mathscr Df)\) satisfies
\[
\boxed{
\mathcal E(f,f)\ge
\lambda_*\left(\mathcal L(|f|^2)
-\frac{|\mathcal L(f)|^2}{m_0}\right),
\qquad
\lambda_*=(h^{-1}-1)\frac{\kappa_*}{r_*}>0.
}
\tag{8}
\]
Indeed \(\mathcal E\ge D\kappa_*\mathcal E_0\), while
\(\operatorname{Var}_{\mathcal L}(f)\le Dr_*\operatorname{Var}_{\mu_h}(f)\). The full scalar cancels only in the ratio defining the gap; it has not been omitted from either form or functional.

Both \(r\) and \(\kappa\) are also bounded above and below by positive constants. Consequently the completion of the polynomial form has the same form domain as (6), with equivalent norms. Its nullspace consists exactly of constants. On the subspace of \(L^2(\mathcal L)\) with zero \(\mathcal L\)-mean, the associated self-adjoint operator therefore has a bounded inverse \(G\) satisfying
\[
\|G\|_{L^2(\mathcal L)\to L^2(\mathcal L)}\le\lambda_*^{-1}.
\tag{9}
\]
Equivalently, a zero-mean forcing has a unique weak solution, obtained by the Riesz representation theorem on the completed form space. This is a controlled inverse of the complete Pearson problem. Its positivity as a quadratic-form operator does not mean that it preserves nonnegative Taylor coefficients or pointwise nonnegative functions.

## Selection of the decaying sequence

**Theorem.** Fix parameters satisfying (1). Suppose \((v_k)_{k\ge0}\) satisfies the exact four-term Pearson recurrence of the preceding note and
\[
\limsup_{k\to\infty}|v_k|^{1/k}<\sqrt h.
\tag{10}
\]
Then
\[
\boxed{v_k=(v_0/m_0)m_k\quad\text{for every }k\ge0.}
\tag{11}
\]
Thus the vacuum and the decay condition select one complete source sequence; no asymptotic branch expansion is assumed.

**Proof.** The Gaussian-binomial bounds used in the decay theorem show that
\[
F(z)=\sum_{k\ge0}\frac{v_k}{n_k}P_k(z+z^{-1})
\tag{12}
\]
converges on a symmetric annulus containing the two circles
\(|z|=\sqrt h\) and \(|z|=1/\sqrt h\). It represents the functional with moments \(v_k\) relative to \(\mu_h\). Since \(p<h\), the relative density
\[
R(z)=\frac{F(z)}{D r(z)}
\]
is analytic on such an annulus as well. It lies in the completed form domain: symmetric Laurent truncations converge both on the unit circle and on the half-shift circles.

The four-term recurrence is exactly the assertion that
\(\int F\mathscr DP_k\,d\mu_h=0\) for every \(k\ge1\); for \(k=0\) it holds because \(\mathscr D1=0\). Hence \(R\) is weakly in the nullspace of the adjoint Pearson operator. Identity (4), density of the polynomial form core, and (8) force \(R\) to be constant. Comparing its zeroth moment gives (11).

The physical moments satisfy (10), since the proved annular estimate gives rate at most \(\max(q,u)<\sqrt h\). This establishes existence and uniqueness of the selected sequence in the stated region.

If a candidate family \(v_k(q,h,u)\) is jointly holomorphic on the strict complex polydisk, obeys the recurrence there, has the same full vacuum, and satisfies (10) on the real open region (1), then it equals the physical family throughout that polydisk. This last assertion is analytic continuation from the real open region, applied successively in the three variables. It does not remove the need to establish the candidate's decay hypothesis somewhere.

## Uniform source residual bound

The same argument gives a quantitative estimate, rather than just uniqueness. Let a candidate sequence satisfy (10), and let \(\mathcal V\) be its functional represented by (12). Define
\[
d_j=\mathcal V(\mathscr DP_j),\qquad
\varepsilon^2=\sum_{j\ge1}\frac{|d_j|^2}{\lambda_jn_j}.
\tag{13}
\]
The sum is finite under (10). In terms of the four-term recurrence as printed in the Pearson note, \(d_j\) is its left-hand residual divided by \(h^{j+1}\). Then, simultaneously for every source order,
\[
\boxed{
\left|v_k-\frac{v_0}{m_0}m_k\right|
\le\frac{r_*\sqrt{n_k}}{\kappa_*\sqrt{h^{-1}-1}}\,\varepsilon.
}
\tag{14}
\]
The prefactor is uniform in \(k\), since \(n_k\le1\).

To prove (14), the residual functional has dual norm \(\varepsilon\) against the base energy (6). Using it on the candidate relative density minus its \(\mathcal L\)-mean gives
\[
\mathcal E(R,R)^{1/2}\le
\frac{\varepsilon}{\sqrt{D\kappa_*}}.
\]
Combine this estimate with (8) and
\(\mathcal L(P_k^2)\le Dr_*n_k\), then apply Cauchy--Schwarz. This gives (14), including the full vacuum normalization. Thus an approximate solution's complete-source error can be certified from its Pearson residual in an explicit weighted norm. No finite coefficient box is part of the theorem.

## Scope

The signed recurrence now has a rigorous physical-solution selection principle and a controlled inverse on an open strict-radius region. The result applies to the full moment sequence and preserves the central factor. It does not make the recurrence coefficients positive, establish joint Taylor-coefficient positivity, or provide a bound uniform in matrix rank. Those remain separate obstacles to the generic packet argument.
