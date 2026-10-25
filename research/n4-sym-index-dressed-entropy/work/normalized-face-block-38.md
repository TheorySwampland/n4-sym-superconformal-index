# Normalized face block and mesoscopic entropy

Date: 2026-10-25. Batch 38. An exact block of \(N\) adjacent scalar coefficients has a positive partition representation after taking the absolute value of each already-signed coefficient, provided the angular charge is below \(N(N+1)/2\). This gives an all-rank coefficient-window theorem at exponential scale \(N\), with an explicit variational rate. The argument is elementary and uses no local central limit theorem.

**Scope:** the theorem concerns the scalar-normalized one-scalar/angular face of the index. It does not establish a coefficient theorem for the unnormalized SU(\(N\)) index, and it does not address an interior point of the four-charge domain in the [specified question](../input/81-n4-sym-index-dressed-entropy.md). The scalar normalization can change coefficient signs and cancellations. The theorem is a sign-controlled mesoscopic benchmark for a possible block method, not a proof or counterexample to the requested \(N^2\)-entropy equality.

## Exact face

The exact SU(\(N\)) face formula recorded in [exact sign frustration](exact-sign-frustration-30.md) is

\[
F_N(t,p)=\mathcal I_N(t,0,0,p)
=H_N(t)R_N(t,p),
\qquad
H_N(t)=\prod_{d=2}^{N}(1-t^d)^{-1},
\]

\[
R_N(t,p)=\frac{(tp;p)_\infty}{(t^Np;p)_\infty},
\qquad
(z;p)_k=\prod_{n=0}^{k-1}(1-zp^n).
\tag{1}
\]

Write

\[
d_N(M,K)=[t^Mp^K]R_N(t,p),
\qquad M,K\in\mathbb Z_{\ge0}.
\tag{2}
\]

The two Euler expansions give the exact signed identity

\[
R_N(t,p)=
\sum_{j,k\ge0}
\frac{(-1)^jt^{j+Nk}p^{j(j+1)/2+k}}
{(p;p)_j(p;p)_k}.
\tag{3}
\]

All formal coefficient extractions below are finite. In particular, at angular charge \(K\), a term in (3) can contribute only if \(j(j+1)/2+k\le K\).

The product also obeys the exact difference equation

\[
\boxed{
(1-tp)R_N(pt,p)
=\prod_{j=1}^{N}(1-t^Np^j)R_N(t,p).
}
\tag{4}
\]

Indeed, shifting \(t\) to \(pt\) removes the first numerator factor and shifts the denominator product by \(N\) factors. The useful consequence developed here is the finite branch structure in (3), rather than a constant-coefficient recurrence in angular charge.

## First angular band

Write a scalar degree uniquely as

\[
M=Nb+r,
\qquad b\ge0,
\qquad 0\le r<N.
\]

The equation \(j+Nk=M\) in (3) forces

\[
j=r+N\ell,
\qquad k=b-\ell,
\qquad 0\le\ell\le b.
\tag{5}
\]

The smallest angular degree of this branch is

\[
E_\ell=
\frac{(r+N\ell)(r+N\ell+1)}2+b-\ell.
\tag{6}
\]

For every \(N\ge2\), \(E_\ell>E_0\) when \(\ell\ge1\). More explicitly,

\[
E_\ell-E_0
=\ell\left(Nr+\frac{N(N\ell+1)}2-1\right)>0.
\]

Thus the first nonzero angular coefficient in the scalar row \(M=Nb+r\) is exactly

\[
\boxed{
K_{\min}=b+\frac{r(r+1)}2,
\qquad
d_N(M,K_{\min})=(-1)^r.
}
\tag{7}
\]

If \(b\ge1\) and \(\ell\ge1\), then

\[
E_\ell\ge\frac{N(N+1)}2+b-1
\ge\frac{N(N+1)}2.
\]

If \(b=0\), there is no such branch. Consequently, throughout the uniform first band

\[
0\le K<\frac{N(N+1)}2,
\]

only the branch \(\ell=0\) contributes, and

\[
\boxed{
d_N(Nb+r,K)
=(-1)^r[p^{K-b-r(r+1)/2}]
\frac1{(p;p)_r(p;p)_b}.
}
\tag{8}
\]

The coefficient on the right is nonnegative. If \(b+r>0\), it is strictly positive whenever the extracted exponent is nonnegative, because its denominator includes \(1-p\). Thus (8) supplies exact signed nonvanishing on its allowed part of the band, without a positivity assumption about the original index.

The congruence dependence in (7) is macroscopic in angular charge: if \(r/N\to\rho\), then \(K_{\min}/N^2\to\rho^2/2\), even when \(M/N^2\) has a fixed positive limit. A scalar block of width \(N\) traverses every such residue.

## Positive block identity

For every \(N\ge2\), \(b\ge0\), and \(0\le K<N(N+1)/2\),

\[
\boxed{
\sum_{r=0}^{N-1}|d_N(Nb+r,K)|
=[p^{K-b}]\frac{(-p;p)_\infty}{(p;p)_b}.
}
\tag{9}
\]

To prove (9), sum (8) after removing its known sign. Euler's distinct-part identity is

\[
\sum_{r\ge0}\frac{p^{r(r+1)/2}}{(p;p)_r}
=\prod_{n\ge1}(1+p^n)=(-p;p)_\infty.
\tag{10}
\]

Every omitted term with \(r\ge N\) has degree at least \(N(N+1)/2>K-b\). The finite sum over \(0\le r<N\) therefore agrees with (10) for the coefficient in question. This proves the claimed identity after each signed coefficient has been replaced by its absolute value.

The scalar block has width \(N=o(N^2)\). It is therefore contained in any fixed \(N^2\)-scale scalar window centered at the block, for all sufficiently large ranks. The identity holds for both parities of \(N\).

There is also a separate parity observation outside the first band. If \(N\) is even, every term of (3) at fixed scalar degree \(M\) has sign \((-1)^M\), so

\[
R_N(-t,p)=\prod_{n\ge1}\frac{1+tp^n}{1-t^Np^n}
\]

has nonnegative coefficients at every angular degree. For odd \(N\), the branches in (5) alternate in sign. The all-rank identity (9) avoids that parity distinction by working below the first additional branch.

## Mesoscopic window theorem

Fix \(a>0\) and \(0<v<1/2\). Define

\[
\mathcal E_{N,\epsilon}(a,v)
=\frac1N\log\left(
1+\sum_{\substack{M,K\ge0\\
|M/N^2-a|<\epsilon\\
|K/N^2-v|<\epsilon}}
|d_N(M,K)|\right).
\tag{11}
\]

The normalizing factor here is \(N^{-1}\), not the \(N^{-2}\) of the main research question. Put

\[
\begin{aligned}
\phi_a(\beta)
&=\int_0^\infty\log(1+e^{-\beta x})\,dx
-\int_0^a\log(1-e^{-\beta x})\,dx\\
&=\frac{\pi^2}{12\beta}
+\frac{\pi^2/6-\operatorname{Li}_2(e^{-\beta a})}{\beta},
\qquad \beta>0.
\end{aligned}
\tag{12}
\]

Then

\[
\boxed{
\begin{aligned}
\lim_{\epsilon\downarrow0}\liminf_{N\to\infty}
\mathcal E_{N,\epsilon}(a,v)
&=\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}
\mathcal E_{N,\epsilon}(a,v)\\
&=\mathcal S(a,v)
:=\inf_{\beta>0}\{\beta v+\phi_a(\beta)\}.
\end{aligned}
}
\tag{13}
\]

The infimum is attained at the unique positive solution of

\[
\boxed{
v=\frac{\pi^2}{12\beta^2}
+\int_0^a\frac{x}{e^{\beta x}-1}\,dx.
}
\tag{14}
\]

The right side of (14) decreases continuously and strictly from infinity to zero. It equals \(-\phi_a'(\beta)\). Thus (14) identifies the unique minimum in (13), and \(0<\mathcal S(a,v)<\infty\).

### Canonical product

For an integer \(b\ge0\), define the positive series

\[
G_b(p)=\frac{(-p;p)_\infty}{(p;p)_b},
\qquad
A_b(K)=[p^{K-b}]G_b(p).
\tag{15}
\]

Let \(b_N/N\to a>0\) and \(p_N=e^{-\beta/N}\). Elementary Riemann sums give

\[
\frac1N\log\bigl(p_N^{b_N}G_{b_N}(p_N)\bigr)
\longrightarrow\phi_a(\beta).
\tag{16}
\]

The factor \(p_N^{b_N}\) contributes \(o(N)\) to the logarithm. The numerator sum has an exponentially decaying tail. In the denominator sum, the logarithmic singularity at zero is integrable; integral comparison for the decreasing function \(-\log(1-e^{-\beta x})\) controls its first mesh interval. These facts prove (16), also uniformly when \(b_N/N\) ranges in a fixed compact positive interval.

### Window lower bound

Take \(b_N\) to be the nearest nonnegative integer to \(aN\). The entire scalar block \(Nb_N\le M<Nb_N+N\) lies in the scalar window in (11) for large \(N\). Choose \(\epsilon>0\) small enough that \(v+\epsilon<1/2\). Equation (9) then applies throughout the angular window.

Use \(p_N=e^{-\beta/N}\), where \(\beta\) is the solution of (14). Introduce mutually independent random variables:

* For every \(n\ge1\), let \(B_{n,N}\) be Bernoulli with probability \(p_N^n/(1+p_N^n)\) of being one.
* For \(1\le n\le b_N\), let \(Y_{n,N}\) be geometric on \(\mathbb Z_{\ge0}\), with \(\mathbb P(Y_{n,N}=k)=(1-p_N^n)p_N^{nk}\).

Set

\[
T_N=b_N+\sum_{n\ge1}nB_{n,N}
+\sum_{n=1}^{b_N}nY_{n,N}.
\tag{17}
\]

The infinite Bernoulli sum is almost surely finite for each \(N\), since its expected number of occupied modes is finite. Its tilted coefficient law is exactly

\[
\mathbb P(T_N=K)
=\frac{A_{b_N}(K)p_N^K}
{p_N^{b_N}G_{b_N}(p_N)}.
\tag{18}
\]

The mean has the limit

\[
\frac{\mathbb E T_N}{N^2}
\longrightarrow
\int_0^\infty\frac{x}{e^{\beta x}+1}\,dx
+\int_0^a\frac{x}{e^{\beta x}-1}\,dx=v.
\tag{19}
\]

Moreover,

\[
\begin{aligned}
\operatorname{Var}T_N
={}&\sum_{n\ge1}
\frac{n^2p_N^n}{(1+p_N^n)^2}
+\sum_{n=1}^{b_N}
\frac{n^2p_N^n}{(1-p_N^n)^2}
=O_{a,\beta}(N^3).
\end{aligned}
\tag{20}
\]

For (20), divide by \(N^3\) and use Riemann sums again. The geometric variance integrand \(x^2e^{\beta x}/(e^{\beta x}-1)^2\) has the finite limit \(\beta^{-2}\) at zero, and the Bernoulli variance integrand has an exponential tail. Chebyshev's inequality and (19) therefore imply

\[
\mathbb P\bigl(|T_N/N^2-v|<\epsilon\bigr)\longrightarrow1.
\tag{21}
\]

Combining (18), (21), and (16), and using \(p_N^{-K}\ge e^{\beta N(v-\epsilon)}\) inside the angular window, gives

\[
\liminf_{N\to\infty}\frac1N
\log\sum_{|K/N^2-v|<\epsilon}A_{b_N}(K)
\ge\beta(v-\epsilon)+\phi_a(\beta).
\tag{22}
\]

The block identity makes this a lower bound for (11). Sending \(\epsilon\) to zero proves the lower half of (13). No estimate on an individual partition coefficient and no local central limit theorem is used.

### Window upper bound

Every scalar row in (11) belongs to a block whose index obeys

\[
b/N\in[a-\epsilon-O(N^{-1}),a+\epsilon+O(N^{-1})].
\]

Enlarging to all these complete blocks increases the absolute coefficient sum. For \(v+\epsilon<1/2\), (9) applies to every included angular charge. For any fixed \(\beta>0\), positivity in (15) gives

\[
\sum_{|K/N^2-v|<\epsilon}A_b(K)
\le e^{\beta N(v+\epsilon)}p_N^bG_b(p_N).
\tag{23}
\]

There are only \(O_\epsilon(N)\) relevant blocks. The products \(G_b(p_N)\) increase with \(b\), and \(p_N^b\le1\). Equation (16) therefore yields

\[
\limsup_{N\to\infty}\mathcal E_{N,\epsilon}(a,v)
\le\beta(v+\epsilon)+\phi_{a+\epsilon}(\beta),
\tag{24}
\]

with an immaterial enlargement of \(\epsilon\) if a block meets the window boundary. Continuity in \(a\), followed by \(\epsilon\downarrow0\) and minimization over \(\beta\), proves the upper half of (13). The added one in (11) does not change the limit because the rate in (13) is positive.

## Research consequence

The first-band identity shows that exact signing need not prevent a positive local block description: its charge resolution is \(N\), which is negligible relative to the target's \(N^2\) windows, and it works through all integer ranks. It also identifies precisely where this description first fails: additional branches in (5) appear at angular charge approximately \(N^2/2\), and their signs alternate for odd rank.

The result does not survive multiplication by \(H_N\) without a further argument. That multiplication convolves different scalar residues, while the signs in (8) depend on those residues. Its inverse is

\[
H_N(t)^{-1}=\prod_{d=2}^{N}(1-t^d),
\]

whose degree is \(N(N+1)/2-1=O(N^2)\) and whose absolute coefficient norm is at most \(2^{N-1}\). Both its charge span and its possible cancellation matter at the mesoscopic scale proved here. Consequently, (13) is not an entropy formula for \(F_N\), and the scalar-normalized boundary sector supplies no interior four-charge lower bound.

The concrete next extension is to determine whether a comparable \(o(N^2)\)-wide block identity exists after the \(H_N\) convolution, or after introducing one genuinely transverse physical charge. The exact formulas above provide a test case that distinguishes such a sign-preserving identity from an unsigned majorant or a canonical pressure computation.

As a finite algebra check, direct multiplication of the numerator and denominator products in (1), truncated in both charges, verified (9) for \(2\le N\le6\), \(0\le b\le4\), and every \(0\le K<N(N+1)/2\), giving 275 exact integer comparisons. This check used product multiplication independently of the Euler-branch derivation. The theorem and its all-rank scope rest on the proofs above.
