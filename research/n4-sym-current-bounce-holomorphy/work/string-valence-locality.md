# Spatial locality after summing vertex valence

The bounded-field vertex norm has a quantitative spatial tail. At fixed valence \(n\), its Hilbert-valued kernel has a Gaussian tail with variance \(O(\alpha'n)\) in each relative input position. Summing a convergent background series changes this into exponential locality on the string-length scale, with decay rate proportional to \(\sqrt{\log(1/(Ab))}\), where \(b\) bounds the background and \(A\) is the vertex growth constant.

This proves that two bounded extensions of the same chart data give vertex outputs differing by an exponentially small amount sufficiently far from the extension region. The statement is established for free matter times the stated moduli measure, and conditionally for a complete vertex satisfying the explicit local measure bound below. It does not construct a curved background, bound massless propagation, or assert a spatial range independent of valence.

## Relative-position covariance

Use the hyperbolic coordinate margin \(q=e^{-s_L}\), oscillator parameter \(u=qe^t<1\), and

\[
\kappa_u=\frac{1+u^2}{1-u^2}
\]

from [the position-kernel theorem](string-position-kernel.md). Let the output have label zero and use independent momenta \(p_i\), \(1\leq i\leq n-1\), with \(p_0=-\sum_i p_i\). The target dimension is \(d=10\).

For the closed bosonic multiplier \(e^{-p^TAp/2}\), turning on only \(p_i=v\), \(p_0=-v\), gives the exact diagonal block

\[
\boxed{A_{ii}=\alpha'\bigl(\mathcal R_{i0}+2s_L\bigr)I_d.}
\tag{1}
\]

Indeed the closed charge-energy term is \(\alpha'|v|^2\mathcal R_{i0}/2\), and the target stub contributes \(\alpha's_L|v|^2\) to \(p^TAp/2\). The prescribed-circle pair-energy theorem in [the complex-source calculation](string-complex-source.md) gives \(\mathcal R_{i0}\leq C_Ln\). Thus, after increasing a fixed constant,

\[
A_{ii}\leq a_L\alpha'n I_d.
\tag{2}
\]

No bound on the largest eigenvalue of the full relative-coordinate covariance is needed here.

The exact Hilbert norm of the bosonic position kernel, divided by its total variation, is a centered Gaussian density with covariance

\[
\Sigma=A^{1/2}(I+TH^{-1}T^T)A^{1/2}
\leq\kappa_u A.
\tag{3}
\]

The free fermion tensor is independent of target momentum, so it multiplies the total variation without changing this density. Consequently every marginal relative position \(Y_i\) has covariance

\[
\Sigma_{ii}\leq a\alpha'n I_d,
\qquad a=\kappa_u a_L.
\tag{4}
\]

Finite matter states at additional zero-target-momentum ports do not invalidate this argument. Restricting their momenta to zero preserves the joint charged-energy inequality. If the original coordinate maps are unchanged, the original target quadratic form \(A\), including (1), is unchanged. Contracting the extra oscillator states bounds the resulting kernel pointwise by their norm product times the uncontracted Gaussian Hilbert norm. If the construction also changes the original maps, (2) must instead be checked for those maps; a uniform pair-energy bound on a total of \(O(n)\) ports suffices. These are the same geometric and oscillator margins required by the extra-port norm construction, not an assumption of uniform locality for arbitrary insertion prescriptions.

## Fixed-valence tail

Let \(G\) be a centered Gaussian in \(\mathbb R^d\) with covariance bounded by \(\sigma^2I_d\). Its exponential moment satisfies

\[
\mathbb E\exp\left(\frac{|G|^2}{4\sigma^2}\right)
=\det\left(I-\frac{\operatorname{Cov}(G)}{2\sigma^2}\right)^{-1/2}
\leq2^{d/2}.
\tag{5}
\]

Markov's inequality, (4), and the union bound therefore give

\[
\Pr\left(\max_{1\leq i<n}|Y_i|>R\right)
\leq2^{d/2}(n-1)
\exp\left[-\frac{R^2}{4a\alpha'n}\right].
\tag{6}
\]

Writing \(M_n=\int\|K_n(y)\|dy\) and \(c=1/(4a)\), the exact Gaussian envelope proves

\[
\boxed{
\int_{\max_i|y_i|>R}\|K_n(y)\|dy
\leq2^{d/2}nM_n
e^{-cR^2/(\alpha'n)}.}
\tag{7}
\]

In particular \(M_n\leq C^n\) for the free-matter kernel, with the fixed insertion-state costs absorbed in \(C\). The result is uniform in the oscillator cutoff and passes to the Hilbert-valued limit by the established kernel convergence. Taking \(R\to\infty\) at fixed \(n\) is Gaussian; taking \(n\to\infty\) at fixed \(R\) gives no uniform spatial-range claim.

## Local measure hypothesis

To use (7) after worldsheet integration, the required input is a pointwise kernel majorant, not merely an integrated total-variation estimate. Let \(\sigma\) denote the worldsheet and insertion data. Suppose the complete or specified partial vertex obeys

\[
\|K_n(y;\sigma)\|
\leq m_n(\sigma)\,g_{\Sigma(\sigma)}(y),
\qquad
\Sigma_{ii}(\sigma)\leq a\alpha'nI_d,
\tag{8}
\]

where \(g_\Sigma\) is a probability Gaussian, and suppose its absolute scalar/ghost/integration majorant satisfies

\[
\int m_n(\sigma)\,d|\mu_n|(\sigma)
\leq n!A^n.
\tag{9}
\]

Then the integrated kernel satisfies

\[
\int_{\max_i|y_i|>R}\|\mathcal K_n(y)\|dy
\leq 2^{d/2}n\,n!A^n e^{-cR^2/(\alpha'n)}.
\tag{10}
\]

For free matter times Weil–Petersson volume, (8) follows above and (9) is the existing factorial volume estimate. Fixed zero-momentum matter insertion ports are covered as described after (4). For a complete Type-II vertex, a momentum-independent scalar/ghost majorant can be included in \(d|\mu_n|\); its required bound and globally valid integration prescription must still be supplied. An arbitrary target-momentum-dependent ghost factor cannot silently be included as a scalar multiplier in (8). A bound on \(\int\|\mathcal K_n\|\) alone would not imply (10).

## Difference between bounded extensions

Fix an output position \(x\). Let \(B,\widetilde B\) be two bounded backgrounds, with

\[
\|B\|_\infty,\|\widetilde B\|_\infty\leq b,
\qquad
B(y)=\widetilde B(y)\quad\text{for }|y-x|\leq R.
\tag{11}
\]

Take a fixed number \(r\geq1\) of distinguished nonbackground ports, one of which is the output anchor. Let \(\mathcal N_r\) be the product of the norms of their bounded input profiles and any fixed output polarization. The series inherited from an action with coefficient \(1/n!\) has terms

\[
\mathcal F_r(B)=
\sum_{k\geq0}\frac1{k!}
\mathcal V_{k+r}(v_1,\ldots,v_r,B^k),
\qquad n=k+r.
\tag{12}
\]

The notation includes the anchored output convention. The \(k=0\) term has no background-extension difference. Set \(\rho=Ab<1\), and let \(n_0\geq r+1\) also respect the minimum allowed vertex valence.

The tensor products in a difference term agree whenever all background arguments lie inside the ball in (11). Elsewhere their difference has norm at most \(2b^k\mathcal N_r\). This uses the triangle inequality on the complete tensor products; an extra factor \(k\) from telescoping is unnecessary. Equation (10) and \(n!/k!\leq n^r\) give

\[
\boxed{
\|\mathcal F_r(B)(x)-\mathcal F_r(\widetilde B)(x)\|
\leq 2^{1+d/2}A^r\mathcal N_r
\sum_{n\geq n_0}n^{r+1}\rho^{n-r}
e^{-cR^2/(\alpha'n)}.}
\tag{13}
\]

This proves convergence and local extension control under the same strict background-radius condition as the global bounded-field series. There is no additional factorial from the spatial tail.

## Exact discrete saddle bound

For integers \(m\geq0\), \(n_0\geq1\), define

\[
S_m(s,\tau;n_0)=
\sum_{n\geq n_0}n^m e^{-sn-\tau^2/n},
\qquad s>0,\quad \tau\geq0.
\tag{14}
\]

Here \(\tau\) is a positive auxiliary distance parameter, not thermal time. Put

\[
N_* =\max\left(n_0,\frac\tau{\sqrt s}\right),
\qquad
\Phi=sN_*+\frac{\tau^2}{N_*}.
\tag{15}
\]

Then the following bound holds uniformly in \(s,\tau\), including a saddle below the minimum valence:

\[
\boxed{
S_m\leq e^{-\Phi}\left[
(2N_*)^m\left(1+\sqrt{\frac{2\pi N_*}{s}}\right)
+\frac{8^{m+1}m!}{s^{m+1}}
\right].}
\tag{16}
\]

For the proof, write \(\phi(n)=sn+\tau^2/n\). If \(N_*=\tau/\sqrt s\), the identity

\[
\phi(n)-\Phi=\frac{s(n-N_*)^2}{n}
\]

is exact. If \(N_*=n_0\), the same expression is a lower bound for every \(n\geq n_0\), since \(\tau^2\leq sN_*^2\). For \(n\leq2N_*\), bound \(n^m\leq(2N_*)^m\) and sum the Gaussian lattice majorant with variance \(N_*/s\). For \(n>2N_*\), the exponent difference is at least \(sn/4\). Finally,

\[
\sum_{n\geq1}n^m e^{-sn/4}
\leq\int_1^\infty x^m e^{-sx/8}dx
\leq\frac{8^{m+1}m!}{s^{m+1}}.
\]

The first inequality follows by integrating on each interval \([n,n+1]\). This proves (16) without exchanging a discrete saddle with an integral approximation.

For (13), take

\[
s=\log\frac1{Ab},
\qquad \tau=\frac{\sqrt c\,R}{\sqrt{\alpha'}},
\qquad m=r+1.
\tag{17}
\]

Its sum is \(e^{rs}S_{r+1}\). In the interior-saddle regime \(\tau\geq n_0\sqrt s\), the resulting exponential is

\[
\boxed{
\exp\left[
-\frac{2\sqrt c\,R}{\sqrt{\alpha'}}
\sqrt{\log\frac1{Ab}}
+r\log\frac1{Ab}
\right],}
\tag{18}
\]

times the explicit polynomial/rational prefactor in (16). If the saddle is below \(n_0\), the exponent instead is

\[
-s(n_0-r)-\frac{cR^2}{\alpha'n_0}.
\tag{19}
\]

Thus the bound remains well behaved as \(b\to0\): the apparent factor \(e^{rs}\) in (18) must not be used after leaving its interior-saddle regime.

A single weaker form valid in both regimes follows from \(n-r\geq n/(r+1)\) for \(n\geq r+1\):

\[
\Phi-rs\geq
2\tau\sqrt{\frac{s}{r+1}}.
\tag{20}
\]

Together with (13) and (16), this gives the requested tail

\[
\boxed{
\text{controlled prefactor}\ \times
\exp\left[-\frac{2\sqrt c}{\sqrt{r+1}}
\frac{R}{\sqrt{\alpha'}}
\sqrt{\log\frac1{Ab}}\right].}
\tag{21}
\]

At fixed \(s>0\), the auxiliary positive sum has the asymptotic

\[
S_m(s,\tau;n_0)
\sim\sqrt\pi
\left(\frac\tau{\sqrt s}\right)^{m+1/2}
s^{-1/2}e^{-2\tau\sqrt s}
\quad(\tau\to\infty).
\tag{22}
\]

One derives this by Laplace's method at \(n=\tau/\sqrt s\); the lattice error is bounded by a constant times the maximum summand and is smaller by \(O(\sqrt{s/N_*})\). Thus exponential locality is the sharp decay scale of this valence majorant. It is not a lower bound on an actual signed physical vertex or a proof that its exact spatial tail is non-Gaussian.

## Scope for a local background construction

Equations (13)–(21) quantify the effect of choosing different bounded extensions outside a chart. On a region a distance \(R\) from that change, the complete valence sum has exponentially small sensitivity whenever (8)–(9) hold and \(Ab<1\). The proof retains both the growing covariance at fixed valence and the suppression of large valence from the background norm.

An arbitrary global quadratic metric remains outside the bounded module. Admitting a bounded extension of its local profile does not identify that extension with the actual curved metric, its gauge transition, or its physical current. Those geometric steps remain separate. Propagators are also absent from this theorem; a massless inverse may have long-range effects even when every elementary vertex satisfies (21).

The new result is an explicit locality estimate for the valence-summed elementary vertex, with a controlled endpoint regime and fixed added zero-momentum matter insertions. It supplies a quantitative extension-error input to a local construction without asserting that the curved RR background or the common bounce neighborhood has been obtained.

The discrete bound was numerically checked with `uv run --no-project python` at five parameter choices covering zero distance, a small convergence margin, an interior saddle, and an endpoint saddle. Each sum lay below (16); the proof above supplies the uniform statement. No separate independent review was performed.
