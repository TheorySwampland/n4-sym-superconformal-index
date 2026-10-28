# A growing standard sector with complete uniform control

Date: 2026-10-28. Tenth analytic batch. Status: an evaluated full Hong–Liu family with growing label, and an exact character formula for every standard label. The entry and ninth continuation were reread in full. The full standard sum remains unbounded; the derivation awaits independent review.

The horizontal family $(m,n,r)=(N,1,0)$ has a nonzero complete amplitude of zero quadratic rate along the slow physical regulator, through every integer rank. Its full gamma numerator, every Jacobian eigenmode, and the original SU factor are retained. The result is uniform in the supporting phase and, more strongly, in every balanced physical phase at the stated radii. Hence this growing-label family is exponentially smaller than the positive-rate basic supporting residue. No dominance claim for all standard or nonstandard contributions follows.

## Standard group and its character

For a general Hong–Liu label $N=mn$, $0\le r<n$, let

\[
H_{m,n,r}=\left\{\frac jm+\frac{k}{n}\left(\tau+\frac rm\right):
0\le j<m,\ 0\le k<n\right\}
\subset E_\tau.
\tag{1}
\]

Its generators $a=1/m$ and $b=(\tau+r/m)/n$ satisfy

\[
ma=0,\qquad nb=ra.
\tag{2}
\]

Thus reducing the second coordinate modulo $n$ carries $r$ into the first coordinate. The product characters $e^{2\pi i(Bj/m+Ck/n)}$ do not respect this carry in general. The complete character set is instead

\[
\boxed{
\chi_{B,C}(j,k)
=\exp\left[2\pi i\left(\frac{Bj}{m}
+\left(\frac Cn+\frac{Br}{mn}\right)k\right)\right],
\quad 0\le B<m,\quad 0\le C<n.}
\tag{3}
\]

Indeed $\chi(b)^n=\chi(a)^r$. The $mn$ pairs give all distinct characters, including the trivial one $(0,0)$. This description works when both labels grow with rank and when $r\notin m\mathbb Z$.

For the standard theta kernel

\[
\mathcal F(u)=\sum_{a=1}^3\mathcal G(u,\Delta_a;\tau),\qquad
\mathcal G(u,\Delta;\tau)
=-\frac1{2\pi i}\left[
\frac{\theta_0'(u+\Delta;\tau)}{\theta_0(u+\Delta;\tau)}+
\frac{\theta_0'(-u+\Delta;\tau)}{\theta_0(-u+\Delta;\tau)}\right],
\]

put

\[
\widehat{\mathcal F}_\chi
=\frac1N\sum_{h\in H_{m,n,r}}\mathcal F(h)\chi(h)^{-1},
\qquad E_\chi=\widehat{\mathcal F}_1-1-\widehat{\mathcal F}_\chi.
\tag{4}
\]

The exact finite-group convolution diagonalization gives

\[
\boxed{H_N=N^N\prod_{\chi\ne1}E_\chi.}
\tag{5}
\]

The factor $N$ beyond the $N-1$ convolution eigenvalues is the determinant-one coordinate factor. This is the same standard Jacobian convention as [Mamroud, Appendix B.2](https://arxiv.org/html/2212.11925v3), now with the characters appropriate to (2). Since $\mathcal F$ is even, $E_\chi=E_{\chi^{-1}}$. Equation (5) is meromorphic; it does not license division by a zero eigenfactor or discard a degenerate standard configuration.

The complete grouped isolated residue, when all factors are regular and (5) is nonzero, is

\[
\mathcal B_H=N\,\mathcal I_1^{N-1}\frac{\mathcal W_H}{H_N},
\qquad
\mathcal W_H=\prod_{i<j}W(e^{2\pi i(u_i-u_j)}),
\tag{6}
\]

where $W$ is the full unordered elliptic-gamma pair kernel and $\mathcal I_1$ is the exact abelian factor. The center and Weyl multiplicity is already included in (6).

## Physical domain

Let $t=1/4$, $r_0=e^{-\delta}$, and impose the physical balance

\[
t_1t_2t_3=p^2,\qquad
|t_1|=r_0,\quad |t_2|=|t_3|=t,
\quad |p|=t\sqrt{r_0},\qquad p=q.
\tag{7}
\]

All phases consistent with this balance are permitted. Both the exact optimizing phase and the rational eighteenth-root phase of [supporting-standard.md](supporting-standard.md) lie here. Restrict $0<\delta\le1/100$, and put

\[
\rho=e^{-\delta/2},\qquad X_a=p/t_a.
\tag{8}
\]

Then

\[
X_1X_2X_3=p,\qquad
|X_2|=|X_3|=\rho,\qquad |X_1|=t/\rho<\frac13,
\quad |p|<\frac14.
\tag{9}
\]

Also $|p|<|t_a|<1$ for each $a$. The complete theta Fourier expansions below therefore converge absolutely at every positive regulator. No endpoint value at $\delta=0$ is substituted into them.

## Exact horizontal numerator

Take the genuine growing-label standard configuration

\[
\mathscr H_N^{\mathrm{hor}}=\{j/N:0\le j<N\},
\qquad (m,n,r)=(N,1,0).
\tag{10}
\]

Let $\omega=e^{2\pi i/N}$ and retain

\[
W(z)=\frac{\prod_{a=1}^3\Gamma_e(t_a z;p,p)\Gamma_e(t_a/z;p,p)}
{\Gamma_e(z;p,p)\Gamma_e(1/z;p,p)}.
\]

On the unit circle, the full gamma product equals the Vandermonde product times the absolutely convergent single-letter source. The grid power sums satisfy $\operatorname{Tr}U^k=N\mathbf1_{N\mid k}$, and its Vandermonde square is $N^N$. Thus

\[
\boxed{
\mathcal W_N^{\mathrm{hor}}
=N^N\left[
\frac{\mathcal I_1(p^N,t_1^N,t_2^N,t_3^N)}
{\mathcal I_1(p,t_1,t_2,t_3)}\right]^N.}
\tag{11}
\]

Equivalently, (11) follows from exact root-of-unity multiplication of the elliptic gamma products. It includes every Fourier mode and every vector and chiral factor.

Write $\mathcal I_1^{(N)}=\mathcal I_1(p^N,\mathbf t^N)$. The physical letter identity gives, uniformly in phase,

\[
\log\mathcal I_1^{(N)}
=\sum_{k\ge1}\frac{f_{Nk}}k
=O\!\left(\frac{\rho^{2N}}{1-\rho^{2N}}\right).
\tag{12}
\]

Here $|t_1|^N=\rho^{2N}$ and every other original letter modulus is at most $4^{-N}$. In particular, when $\rho^N\to0$,

\[
(\mathcal I_1^{(N)})^N=1+O(N\rho^{2N})
\tag{13}
\]

provided the displayed error tends to zero. The exponent $N$ in (11) has not been omitted.

## Complete original-nome Jacobian

Define

\[
a_k=\sum_{a=1}^3\frac{t_a^k-X_a^k}{1-p^k},\qquad k\ge1.
\tag{14}
\]

The complete theta kernel has the convergent expansion

\[
\mathcal F(u)=\sum_{k\ge1}a_k(e^{2\pi iku}+e^{-2\pi iku}).
\tag{15}
\]

Equation (9) implies $|a_k|\le8\rho^k$. For the horizontal characters, (4) therefore gives the exact aliases

\[
d_N=1-2\sum_{\ell\ge1}a_{\ell N},\qquad
b_{j,N}=\sum_{k\ge0}a_{j+kN}+\sum_{k\ge1}a_{kN-j},
\quad1\le j<N,
\]
\[
H_N^{\mathrm{hor}}=(-1)^{N-1}N^N d_N^{N-1}\mathcal D_N,
\qquad
\mathcal D_N=\prod_{j=1}^{N-1}\left(1+\frac{b_{j,N}}{d_N}\right).
\tag{16}
\]

Balancing is essential to the lower bound. Since $t_a=X_bX_c$,

\[
z_k:=1+a_k
=\frac{(1-X_1^k)(1-X_2^k)(1-X_3^k)}{1-p^k}.
\tag{17}
\]

It follows that

\[
|z_k|\ge\frac{8}{15}(1-\rho^k)^2
\ge\frac{\delta^2}{30}.
\tag{18}
\]

The last inequality uses $1-e^{-\delta/2}\ge\delta/4$ on the stated interval. Thus the approaching unit-modulus factors do not create an uncontrolled zero in the limiting eigenproduct.

For sufficiently small $\rho^N$ (for example $\rho^N\le1/128$), the exact aliases give

\[
d_N=1+O(\rho^N),\qquad
1+b_{j,N}/d_N=z_jz_{N-j}+O(\rho^N),
\tag{19}
\]

uniformly in every character and every allowed phase. Dividing by the product lower bound $\delta^4/900$ in (18) gives a relative error $O(\delta^{-4}\rho^N)$ per eigenfactor. The tail of the infinite product after $N$ costs $O(\delta^{-1}\rho^N)$. Hence, whenever $N\delta^{-4}\rho^N\to0$,

\[
\boxed{
\mathcal D_N=\mathcal D_\infty
\left[1+O(N\delta^{-4}\rho^N)\right],
\qquad
\mathcal D_\infty=
\prod_{k\ge1}
\left[\frac{(1-X_1^k)(1-X_2^k)(1-X_3^k)}{1-p^k}\right]^2.}
\tag{20}
\]

All implicit constants are independent of phase and regulator on the stated domain. Equation (20), together with $d_N^{N-1}=1+O(N\rho^N)$, proves eventual nonvanishing of the full finite-rank Jacobian.

## Evaluated growing-label amplitude

Substitute (11) and (16) into the exact normalization (6). Before any limit one obtains

\[
\mathcal B_N^{\mathrm{hor}}
=(-1)^{N-1}\frac{N}{\mathcal I_1}
\frac{(\mathcal I_1^{(N)})^N}{d_N^{N-1}\mathcal D_N}.
\tag{21}
\]

Equations (13) and (20) now prove the complete relative asymptotic

\[
\boxed{
\mathcal B_N^{\mathrm{hor}}
=(-1)^{N-1}\frac{N}{\mathcal I_1\mathcal D_\infty}
\left[1+O(N\delta^{-4}e^{-N\delta/2})\right].}
\tag{22}
\]

This includes the complex sign, the original SU abelian division, the full infinite product, and all finite Jacobian modes.

The prefactor is controlled in both directions. For $0<a<1$,

\[
\sum_{k\ge1}-\log(1-a^k)
=\sum_{j\ge1}\frac1{j(e^{j(-\log a)}-1)}
\le\frac{\pi^2}{6(-\log a)}.
\]

Using (9) in the exact product (20) therefore gives

\[
\boxed{|\log|\mathcal D_\infty||\le C+\frac{4\pi^2}{3\delta}.}
\tag{23}
\]

The original abelian factor has the exact scalar split

\[
\mathcal I_1=(1-t_1)^{-1}e^G,\qquad
G=\sum_{k\ge1}\frac{f_k-t_1^k}{k},\qquad |G|\le C_t.
\tag{24}
\]

The regular source is uniformly summable because the four transverse fugacities have moduli at most $t=1/4$. Consequently

\[
\frac{e^{-C_t}}2\le|\mathcal I_1|
\le\frac{e^{C_t}}{1-e^{-\delta}}.
\tag{25}
\]

These bounds also cover a scalar phase approaching one; no phase exclusion is needed.

Choose the actual slow regulator

\[
\delta_N=\frac1{\log(N+e)}.
\tag{26}
\]

Then the relative error in (22) is

\[
\exp\left[-\frac{N}{2\log(N+e)}+O(\log N)\right],
\]

and (23)–(25) imply, uniformly over all balanced phases,

\[
\boxed{\log|\mathcal B_N^{\mathrm{hor}}|=O(\log N),
\qquad
\lim_{N\to\infty}\frac1{N^2}\log|\mathcal B_N^{\mathrm{hor}}|=0.}
\tag{27}
\]

Both upper and lower logarithmic estimates are included. More generally, the proof applies whenever $\delta_N\to0$, $N\delta_N^{-4}e^{-N\delta_N/2}\to0$, and $\delta_N^{-1}=o(N^2)$, giving zero quadratic rate. The theorem is not uniform for an arbitrarily fast scalar approach.

At the exact supporting phase, [the basic contribution](supporting-standard.md) has rate $\Delta(\log4)>0$. Equations (22)–(27) show that the horizontal growing-label contribution cannot cancel that basic term at the quadratic scale.

## Remaining mixed label

The number of standard labels is only

\[
\sum_{n\mid N}n\le N(1+\log N).
\tag{28}
\]

Thus a uniform estimate for every grouped label would survive the label sum without quadratic loss. Equation (28) alone provides no such estimate, because the inverse product in (5) still requires lower bounds for every nontrivial character.

For mixed grids, root-of-unity multiplication reduces the complete numerator but leaves interactions between the distinct angular layers. The horizontal proof uses that every pair lies on the unit circle, where (15) and the physical letter expansion converge together. Those same original-nome Fourier series do not converge on every mixed-grid pair: scalar and transverse chiral strips can be crossed. Their winding and residue corrections must be retained before an alias estimate is used.

Equations (3)–(6) give the exact full-spectrum target for those remaining labels. This note does not prove a uniform inverse-Jacobian bound there, does not discard degenerate standard strata, and does not sum the full standard sector. Fixed-label negative cubic actions are insufficient to supply those missing estimates.

All conclusions still concern the $p=q$ slice. Neither the complete horizontal amplitude nor a future standard-only dominance theorem would by itself control nonstandard Bethe components, original-cycle incidence, or the independent spin-difference extraction of the original four-charge problem.
