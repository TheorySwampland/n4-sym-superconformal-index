# High-trace obstruction for the first-harmonic graph

Date: 2026-10-27. Batch 64. The exploration entry was read in full. One explicit smooth measure has certified complete-source energy greater than \(3/4\) on the same global graph used in the [low-trace sector theorem](one-nome-low-trace-sector-63.md). The exterior total variation on that graph consequently has lower quadratic-rank rate greater than \(3/4\). The slow vector source is retained through its torus Green function, including every translated contact. This is not a lower bound on the signed physical index.

## Witness and complete energy

Use the exact displayed-decimal physical phase of the low-trace theorem:

\[
\ell=\frac1{17},\qquad \alpha=0.3209109977740863,
\qquad \beta_1=\beta_2=\beta_3=-1.6732632256093569,
\]
\[
p=e^{-\ell+i\alpha},\qquad x_j=e^{-1+i\beta_j},\qquad
q=e^{-50/17+i(\beta_1+\beta_2+\beta_3-\alpha)}.
\tag{1}
\]

These decimals specify the point exactly. They do not enclose an exact chemical-potential root. Fix

\[
d\mu(t)=\frac{e^{2\cos t}}{2\pi I_0(2)}\,dt,
\qquad v_k=\int e^{ikt}d\mu(t)=\frac{I_{|k|}(2)}{I_0(2)},
\]
\[
r=v_1,\qquad a=\frac25,\qquad b=ar,
\qquad \gamma(t)=t+ib\sin t,
\qquad M_\mu=\frac{e^2}{2\pi I_0(2)}.
\tag{2}
\]

Here \(M_\mu\) bounds the density with respect to ordinary Lebesgue measure \(dt\). The witness has \(r\simeq0.697775>2/5\) and \(b\simeq0.279110\). It is therefore outside the previously certified sector.

Let \(G_p\) have periods \(2\pi\) and \(\alpha+i\ell\), zero average, and normalization
\(-\Delta G_p=2\pi(\delta_0-1/(2\pi\ell))\). Write

\[
Q(G)=\iint G(\gamma(t)-\gamma(s))d\mu(t)d\mu(s),
\]
\[
g_m=-\frac{q^m}{1-q^m}
+\frac{\sum_jx_j^m-\sum_{j<k}(x_jx_k)^m}
{(1-p^m)(1-q^m)},\qquad |g_m|\le130e^{-m}.
\]
\[
A_m=\int e^{im\gamma(t)}d\mu(t),\qquad
B_m=\int e^{-im\gamma(t)}d\mu(t)=A_m.
\]

The exact hybrid identity from the low-trace theorem is

\[
\mathscr E(\mu)=
\frac12 E_{\mathrm H}(\gamma,\mu)
-\frac12 Q(G_p)
+\frac{b^2(1-v_2)}{4\ell}
+\frac{\ell}{24}
+\operatorname{Re}\sum_{m\ge1}\frac{g_m}{m}A_m^2.
\tag{3}
\]

The normalization is the complete pair energy
\(\mathscr E=\frac12\iint\log|K(\gamma(t)-\gamma(s))|d\mu(t)d\mu(s)\), with the complete pair kernel \(K\) of the low-trace theorem. In particular, no slowly convergent vector logarithm is discarded or used outside its annulus of convergence.

The Haar shape increment is nonnegative pointwise, because

\[
\frac{|1-e^{i(d+iy)}|\,|1-e^{-i(d+iy)}|}
{|1-e^{id}|^2}
=1+\frac{\sinh^2(y/2)}{\sin^2(d/2)}\ge1.
\]

Consequently

\[
\frac12E_{\mathrm H}(\gamma,\mu)
\ge-\frac12\sum_{k\ge1}\frac{v_k^2}{k}.
\tag{4}
\]

The fast means have a closed expression:

\[
A_m=
\left(\frac{1-i mb/2}{\sqrt{1+(mb/2)^2}}\right)^m
\frac{I_m(\sqrt{4+m^2b^2})}{I_0(2)}.
\tag{5}
\]

Indeed, expand
\(2\cos t-mb\sin t=(1+i mb/2)e^{it}+(1-i mb/2)e^{-it}\)
and take its \(-m\)-th Fourier coefficient. Since \(2b<1\), the complete fast-source tail after mode \(M\) is bounded in absolute value by

\[
T_{\mathrm f}(M)=
\frac{130z^{M+1}}{(M+1)(1-z)},\qquad z=e^{-1+2b}<1.
\tag{6}
\]

## Contact-safe heat comparison

For \(u>0\), define

\[
\nu_{mn}=\frac{2\pi n-m\alpha}{\ell},\qquad
\lambda_{mn}=m^2+\nu_{mn}^2,
\]
\[
G_{p,u}(x+iy)=
\sum_{(m,n)\ne(0,0)}
\frac{e^{-u\lambda_{mn}}}{\ell\lambda_{mn}}
e^{i(mx+\nu_{mn}y)}.
\tag{7}
\]

The full theta heat kernel has the two equal representations

\[
\Theta_s(z)=\sum_{m,n\in\mathbb Z}
e^{-s\lambda_{mn}}e^{i(m\operatorname{Re}z+\nu_{mn}\operatorname{Im}z)}
\]
\[
=\frac{\ell}{2s}\sum_{k,j\in\mathbb Z}
\exp\left[-\frac{(\operatorname{Re}z-2\pi j-k\alpha)^2
+(\operatorname{Im}z-k\ell)^2}{4s}\right].
\tag{8}
\]

Set \(K_b=\lceil2b/\ell\rceil\). For each fixed second parameter, the real Gaussian integral against the first density is bounded by
\(2M_\mu\sqrt{\pi s}\). Also

\[
\sum_{k\in\mathbb Z}
e^{-\operatorname{dist}(k\ell,[-2b,2b])^2/(4s)}
\le 2K_b+1+\frac{2\sqrt{\pi s}}{\ell}.
\]

Thus

\[
Q(\Theta_s)\le
\frac{\ell M_\mu\sqrt\pi(2K_b+1)}{\sqrt s}
+2\pi M_\mu.
\]

Integrating
\(G_p-G_{p,u}=\ell^{-1}\int_0^u(\Theta_s-1)ds\)
gives the upper comparison needed for an energy lower bound:

\[
\boxed{\quad
Q(G_p)\le Q(G_{p,u})+B_u,\qquad
B_u=2\sqrt\pi M_\mu(2K_b+1)\sqrt u
+\frac{(2\pi M_\mu-1)u}{\ell}.
\quad}
\tag{9}
\]

Dropping the term \(-u/\ell\) is also valid. The estimate uses no separation or transversality assumption on translated vector contacts. The bound near \(s=0\) is integrable, which also proves finiteness of the full Green energy for this smooth graph measure. Ordinary diagonal contacts and all translated contacts are included.

## Finite spectral ellipse

The heat energy is a sum of nonnegative squares:

\[
Q(G_{p,u})=\sum_{(m,n)\ne(0,0)}
\frac{e^{-u\lambda_{mn}}}{\ell\lambda_{mn}}|V_{mn}|^2,
\]
\[
V_{mn}=\int e^{i(mt+\nu_{mn}b\sin t)}d\mu(t)
=\sum_{k\in\mathbb Z}v_kJ_{k-m}(\nu_{mn}b),\qquad |V_{mn}|\le1.
\tag{10}
\]

Retain every nonzero mode in the ellipse \(\lambda_{mn}\le\Lambda\). For any shifted one-dimensional Gaussian,
\(\sum_{n\in\mathbb Z}e^{-c(n-\xi)^2}\le1+\sqrt{\pi/c}\).
Applying this first in \(n\), then in \(m\), proves

\[
\sum_{m,n}e^{-t\lambda_{mn}}
\le \left(1+\sqrt{\frac\pi t}\right)
\left(1+\frac{\ell}{2\sqrt{\pi t}}\right).
\]

For an omitted mode, split the heat exponential into two equal factors and use \(\lambda_{mn}>\Lambda\). With \(t=u/2\), the omitted contribution obeys

\[
\boxed{\quad
T_{\mathrm G}(u,\Lambda)=
\frac{e^{-u\Lambda/2}}{\ell\Lambda}
\left(1+\sqrt{\frac{2\pi}{u}}\right)
\left(1+\frac{\ell}{\sqrt{2\pi u}}\right).
\quad}
\tag{11}
\]

This bounds the full infinite complement, with no separate unaccounted lattice direction. The ellipse lies inside the finite rectangle

\[
|m|\le\sqrt\Lambda,\qquad
|n|\le\frac{\sqrt{(\ell^2+\alpha^2)\Lambda}}{2\pi},
\tag{12}
\]

because \(2\pi n=\ell\nu_{mn}+\alpha m\). For the certificate choice
\(u=1/2500\), \(\Lambda=30000\), the larger rectangle
\(|m|\le174\), \(|n|\le10\) contains every retained mode. Opposite pairs can be combined exactly, since their squares and weights agree.

For an explicit moment truncation at \(|k|\le L\), let

\[
\epsilon_L=
\frac{2e^{1/(L+2)}}{I_0(2)(L+1)!\,[1-1/(L+2)]}.
\tag{13}
\]

The bound \(I_k(2)\le e^{1/(k+1)}/k!\) gives
\(\sum_{|k|>L}v_k\le\epsilon_L\). Therefore the mean in (10) differs from its finite sum by at most \(\epsilon_L\), uniformly over the entire ellipse. Its squared modulus is bounded above by the finite squared modulus plus \(2\epsilon_L+\epsilon_L^2\), using the exact bound \(|V_{mn}|\le1\). The same tail controls the omitted real-Haar energy:

\[
\sum_{k>H}\frac{v_k^2}{k}
\le\frac{\epsilon_H^2}{4(H+1)}.
\tag{14}
\]

Combining (3)--(14) gives a finite outward lower certificate. With \(\widehat V_{mn}\) the moment sum over \(|k|\le L\) and independent Haar cutoff \(H\), put

\[
\begin{aligned}
E_{\mathrm{lower}}={}&
-\frac12\left(\sum_{k=1}^H\frac{v_k^2}{k}
+\frac{\epsilon_H^2}{4(H+1)}\right)
+\frac{b^2(1-v_2)}{4\ell}+\frac{\ell}{24}\\
&+\operatorname{Re}\sum_{m=1}^M\frac{g_m}{m}A_m^2
-T_{\mathrm f}(M)\\
&-\frac12\left[
\sum_{0<\lambda_{mn}\le\Lambda}
\frac{e^{-u\lambda_{mn}}}{\ell\lambda_{mn}}
\left(|\widehat V_{mn}|^2+2\epsilon_L+\epsilon_L^2\right)
+T_{\mathrm G}(u,\Lambda)+B_u\right].
\end{aligned}
\tag{15}
\]

Then \(\mathscr E(\mu)\ge E_{\mathrm{lower}}\). All signs in (15) are chosen for a lower bound: the favorable Haar shape increment is omitted, the complete Green energy is bounded above, and the fast-source tail is subtracted.

## Obstruction scope

The [certificate script](one-nome-high-trace-certificate-64.py) evaluates (15) with 160-bit Arb arithmetic, using

\[
u=\frac1{2500},\qquad \Lambda=30000,\qquad
M=64,\qquad L=24,\qquad H=32,\qquad K_b=10.
\]

The full retained ellipse consists of 435 opposite-frequency pairs. The [outward data](one-nome-high-trace-certificate-64.json) give the following conservative decimal bounds:

| Quantity | Certified bound |
|---|---:|
| Retained heat Green energy, including moment error | \(<1.283655\) |
| Entire omitted spectral ellipse complement | \(<0.000385660\) |
| Contact-safe heat comparison error | \(<0.783324\) |
| Complete Green energy | \(<2.067364\) |
| Complete fast-source head | \(>1.82948944\) |
| Complete fast-source tail error | \(<1.894\times10^{-12}\) |
| Complete energy lower certificate | \(>0.76148618>3/4\) |

The recorded lower endpoint is approximately \(0.76148618094670383911702469285\). This is an outward complete-source lower bound, with all vector, source, moment, and spectral tails retained.

The certified value rules out a uniform complete-energy upper bound below \(0.306827\) for all probability measures on the fixed graph \(h(t)=a\operatorname{Im}(e^{it}\overline{\mu_1})\), with \(a=2/5\). It does not contradict the low-trace theorem, since the witness has \(|\mu_1|>2/5\).

It also gives a lower quadratic-rank rate for the absolute integral on the exterior of this same graph. Define

\[
h_j=\frac aN\sum_k\sin(\theta_j-\theta_k),\qquad
\zeta_j=\theta_j+ih_j,\qquad
\mathcal A_N=\left\{\left|\frac1N\sum_j e^{i\theta_j}\right|>\frac25\right\}.
\]
\[
\mathrm{TV}^{\mathrm{def}}_{N,>2/5}
=\frac{|\mathcal C|^{N-1}}{N!}
\int_{\mathcal A_N}\prod_{j<k}|K(\zeta_j-\zeta_k)|
\,|\det(I+iDh)|\prod_j\frac{d\theta_j}{2\pi}.
\]

Sample the original angles independently with law \(\mu\), and use the actual empirical first moment in this global deformation. That first moment converges to \(r\), so \(\mu^N(\mathcal A_N)\to1\). For each fixed pair, the deformed difference converges almost surely to \(\gamma(t)-\gamma(s)\).

Uniform integrability of the pair logarithm does not require avoiding vector contacts. The complete kernel is holomorphic without poles on a neighborhood of the compact pair tube \(|\operatorname{Im}z|\le4/5\), and has only finitely many zeros there modulo the real period. Factoring the zeros in a slightly larger tube gives an integrable lower bound of the form

\[
\log|K(d+iy)|\ge C+
\sum_\nu m_\nu\log\left|\sin\frac{d-\operatorname{Re}z_\nu}{2}\right|,
\qquad |y|\le4/5.
\tag{16}
\]

The inequality follows from
\(|\sin((d+iy-z_\nu)/2)|\ge|\sin((d-\operatorname{Re}z_\nu)/2)|\)
and the positive minimum of the remaining zero-free factor. The densities of angular differences are bounded, so (16) and the compact upper bound imply uniform integrability and convergence of the expected pair logarithm to \(2\mathscr E(\mu)\). Conditioning the sampling law on \(\mathcal A_N\) preserves that limit. The conditioned law remains exchangeable, so the expected sum over all pairs divided by \(N^2\) tends to \(\mathscr E(\mu)\).

The conditioned sampling density relative to Haar is
\(\mathbf1_{\mathcal A_N}\prod_j[e^{2\cos\theta_j}/I_0(2)]/\mu^N(\mathcal A_N)\).
Its relative entropy is \(O(N)\), since the one-particle density is bounded above and below and \(\mu^N(\mathcal A_N)\to1\). The global graph has real symmetric \(Dh\), whence
\(|\det(I+iDh)|\ge1\). The Cartan scalar contributes \(O(N)\) and the factorial contributes \(O(N\log N)\). Jensen's inequality therefore gives, for the exterior total variation \(\mathrm{TV}^{\mathrm{def}}_{N,>2/5}\),

\[
\liminf_{N\to\infty}\frac1{N^2}
\log\mathrm{TV}^{\mathrm{def}}_{N,>2/5}
\ge\mathscr E(\mu)\ge E_{\mathrm{lower}}>\frac34.
\tag{17}
\]

The center direction factors out because the integrand, deformation, and sector condition are invariant under common real translation; the same conclusion holds for the normalized SU cycle. Equation (17) is an obstruction to extending the absolute-value estimate on this particular graph at the exact phase (1). It is not a lower bound on the signed index, is not an all-phase statement, and does not exclude another deformation or cancellation argument.
