# Uniform standard residue at the small-charge supporting point

Date: 2026-10-28. Ninth analytic batch. Status: one complete isolated Bethe contribution, including its Jacobian and all product factors; no full-index pressure bound. The entry and current report were reread in full. The derivation awaits independent review.

At the eighteenth-root candidate, the center-and-Weyl grouped basic Bethe residue has the exact quadratic rate

\[
0.0270078920178706<P_0<0.0270078920178707.
\]

This exceeds both $0.027$ and the particular rational target's gravitational allowance, but is below the sharp allowance $\Delta(\log4)$. A nearby explicitly defined supporting point gives a basic residue with rate exactly $\Delta(\log4)$. Both statements are uniform for every positive scalar regulator $\delta_N\to0$, including $\delta_N=1/\log(N+e)$; the entire regulator-dependent action is retained in the relative asymptotic.

Here $\Delta$ is the exact fixed gravitational tolerance proved in [scalar-pressure-tolerance.md](../work/scalar-pressure-tolerance.md), not a pressure inferred from this residue.

These are statements about specified standard residues. They give no lower bound for the complete index, whose other contributions can cancel them.

## Candidate and balance

Put $L=\log4$, $r=e^{-\delta}$, and

\[
x=r e^{2\pi i/18},\qquad
u=v=\frac14e^{2\pi i19/72},\qquad
p=q=\frac14\sqrt r\,e^{-2\pi i5/24}.
\tag{1}
\]

The electric phase sum is

\[
\frac1{18}+2\frac{19}{72}=\frac7{12}
=2\left(-\frac5{24}\right)+1,
\]

and $|xuv|=r/16=|pq|$. Thus $xuv=pq$ exactly. For every $\delta>0$, all five fugacities lie in the original strict chamber.

In additive convention,

\[
\tau_\delta=-\frac5{24}+
\frac{i(L+\delta/2)}{2\pi},\qquad
\Delta_1(\delta)=\frac1{18}+\frac{i\delta}{2\pi},
\]
\[
\Delta_2=\Delta_3=\frac{19}{72}+\frac{iL}{2\pi},
\qquad \sum_a\Delta_a=2\tau_\delta+1.
\tag{2}
\]

The pinned [scalar-onset phase formula](../../n4-sym-index-dressed-entropy/work/plateau-approach.md), equation (14), has

\[
\operatorname{Re}\Delta_1=\frac{s-1}{3s-1},\quad
\operatorname{Re}\Delta_2=\frac{2s-1}{2(3s-1)},\quad
\operatorname{Re}\tau=-\frac1{2(3s-1)}.
\]

At $s=17/15$ these give precisely the phases in (2). Its exact onset decay would be $5\pi/(8\sqrt2)$; (1) instead uses the nearby fixed decay $L$. The phase identification does not identify the two decay values.

## Uniform modular box

Define

\[
Q_\delta=e^{-2\pi i/\tau_\delta},\qquad
X_{a,\delta}=e^{-2\pi i\Delta_a(\delta)/\tau_\delta},\qquad
Y_{a,\delta}=Q_\delta/X_{a,\delta}.
\tag{3}
\]

Balancing gives $X_1X_2X_3=Q$ and $Y_a=X_bX_c$. Let

\[
A=\frac5{24},\qquad B_\delta=\frac{L+\delta/2}{2\pi},
\qquad D_\delta=A^2+B_\delta^2.
\]

The exact decay exponents are

\[
-\log|X_1|=\frac{L/18+17\delta/72}{D_\delta},
\qquad
-\log|X_2|=-\log|X_3|
=\frac{17L/36+19\delta/144}{D_\delta}.
\tag{4}
\]

On $0\le\delta\le1/100$, use only $4/3<L<7/5$ and $\pi>3$. Then

\[
D_\delta\le D_*:=\frac{25}{576}+\left(\frac{281}{1200}\right)^2,
\qquad
\frac{2/27}{D_*}>\frac34,
\qquad \frac{17/27}{D_*}>5.
\]

Finite positive Taylor sums give $e^{3/4}>2$ and $e^5>100$. Consequently

\[
\boxed{
|X_1|<\frac12,\quad |X_2|=|X_3|<\frac1{100},\quad
|Q|<\frac1{20000},\quad
|Y_1|<\frac1{10000},\quad |Y_2|=|Y_3|<\frac1{200}.}
\tag{5}
\]

In particular every $X_a,Y_a$ remains strictly inside the same modular strip, including at $\delta=0$. The brackets are

\[
[\Delta_a]_{\tau_\delta}=\Delta_a-1,
\qquad [\Delta_a]'_{\tau_\delta}=\Delta_a,
\tag{6}
\]

which is the second chamber in the exact standard-residue formula. The scalar boundary is not a boundary of this modular chamber.

## Full basic contribution

Let $\mathcal B_N(\delta)$ denote the grouped isolated contribution of

\[
u_j=\bar u+\frac{j\tau_\delta}{N},\qquad j=0,\ldots,N-1,
\]

with the determinant-one constraint and its standard center and Weyl multiplicity. Define the exact abelian factor

\[
\mathcal I_1(\delta)
=(p;p)_\infty^2\prod_{a=1}^3
\Gamma_e(e^{2\pi i\Delta_a(\delta)};p,p),
\qquad p=e^{2\pi i\tau_\delta}.
\tag{7}
\]

It is holomorphic and nonzero on a neighborhood of the regulator interval. Gamma poles have argument modulus at least one; the only endpoint electric argument of modulus one is $e^{2\pi i/18}\ne1$. Gamma zeros have argument modulus at most $|p|^2\le1/16$, below every electric modulus in (2). Thus $\mathcal I_1$ and its inverse are uniformly bounded.

Set

\[
\mathcal S(\delta)
=-\frac{\pi i\,\Delta_1(\delta)\Delta_2^2}{\tau_\delta^2},
\]
\[
\mathcal C(\delta)
=-\frac{e^{-\pi i/12}}{\tau_\delta\mathcal I_1(\delta)}
\prod_{k\ge1}
\left[\frac{1-Q_\delta^k}
{(1-X_{1,\delta}^k)(1-X_{2,\delta}^k)(1-X_{3,\delta}^k)}\right]^2.
\tag{8}
\]

The product is normally convergent and nonzero on this compact modular box. In particular $\mathcal C$ is bounded above and away from zero. The complete result is

\[
\boxed{
\mathcal B_N(\delta)
=N\mathcal C(\delta)e^{N^2\mathcal S(\delta)}
\left[1+O(N^2 2^{-N})\right],
\qquad 0\le\delta\le\frac1{100}.}
\tag{9}
\]

The error is uniform in $\delta$, and the isolated Jacobian is nonzero for every sufficiently large integer $N$. Equation (9) is the second-chamber specialization of [Mamroud, equation (3.12) and Appendix B.2](https://arxiv.org/html/2212.11925v3), with the uniformity proved next. It uses the same exact normalization as the pinned [basic-sector note](../../n4-sym-index-dressed-entropy/work/finite-beta-basic-bethe-sector.md).

## Jacobian and product control

For every positive integer $k$, write

\[
a_k(\delta)=\sum_{a=1}^3\frac{Y_{a,\delta}^k-X_{a,\delta}^k}{1-Q_\delta^k}.
\tag{10}
\]

The complete discrete Fourier eigenvalues give the exact aliases

\[
d_N=1-2\sum_{\ell\ge1}a_{\ell N},\qquad
b_{j,N}=\sum_{k\ge0}a_{j+kN}+\sum_{k\ge1}a_{kN-j},
\quad 1\le j<N,
\]
\[
\mathcal D_N=\prod_{j=1}^{N-1}
\left(1+\frac{b_{j,N}}{d_N}\right),\qquad
H_N=N^N\left(-\frac{d_N}{\tau_\delta}\right)^{N-1}\mathcal D_N.
\tag{11}
\]

Every Fourier mode is present. Equation (5) gives $|a_k|\le C2^{-k}$ uniformly, but this alone is not used to assert that the first eigenfactor is close to one. Instead balancing gives the exact factorization

\[
1+a_k=
\frac{(1-X_1^k)(1-X_2^k)(1-X_3^k)}{1-Q^k},
\]
\[
\boxed{|1+a_k|\ge
\frac{(1/2)(99/100)^2}{1+1/20000}>\frac{49}{100}.}
\tag{12}
\]

Thus the limiting eigenfactors stay uniformly away from zero even though $|X_1|$ is approximately $0.433$ at the endpoint.

The alias tails imply

\[
d_N=1+O(2^{-N}),\qquad
b_{j,N}=a_j+a_{N-j}+O(2^{-N-j}+2^{-2N+j}).
\]

Uniformly in $j$,

\[
1+b_{j,N}/d_N
=(1+a_j)(1+a_{N-j})+O(2^{-N}).
\tag{13}
\]

Divide by the nonzero product using (12), multiply the $N-1$ factors, and bound the tail after $N$ in the normally convergent infinite product. This proves

\[
\boxed{\mathcal D_N=
\prod_{k\ge1}(1+a_k)^2
\left[1+O(N2^{-N})\right].}
\tag{14}
\]

It proves uniform eventual isolation and bounds the full determinant above and away from zero after its elementary $N^N(-1/\tau_\delta)^{N-1}$ normalization.

For the remaining product factors, use the exact modular identities underlying Mamroud's equations (3.1) and (3.3), before taking the large-rank limit. Their logarithmic errors are normally convergent series in $Q^{N\ell}$, $X_a^{N\ell}$, and $Y_a^{N\ell}$. The theta logarithm contributes a geometric logarithm series, and the function $\psi$ contributes a dilogarithm series together with one linear argument factor. The parameter factors $\tau_\delta^{-1}$ and $\Delta_a/\tau_\delta$ stay in a compact set. All these complete remainders are consequently bounded by a fixed multiple of

\[
\sum_{\ell\ge1}
\frac{1+N\ell+N^2\ell^2}{\ell(1-2^{-N\ell})^2}\,2^{-N\ell}
=O(N^2 2^{-N}).
\tag{15}
\]

The same bound includes the power $d_N^{N-1}$. Combining (14)–(15), with the exact abelian factor (7), proves the relative asymptotic (9). No large-$N$ determinant is set equal to its limiting value without an error estimate.

## Arbitrary inward rate

Because (9) is uniform on a fixed interval including zero, every positive sequence $\delta_N\to0$ satisfies

\[
\mathcal B_N(\delta_N)
=N\mathcal C(\delta_N)
\exp[N^2\mathcal S(\delta_N)]
[1+O(N^2 2^{-N})],
\]
\[
\boxed{\lim_{N\to\infty}N^{-2}\log|\mathcal B_N(\delta_N)|
=\operatorname{Re}\mathcal S(0).}
\tag{16}
\]

There is no condition such as $N\delta_N\to\infty$ or $N^2\delta_N=O(1)$ for this isolated sector. In particular (16) applies at $\delta_N=1/\log(N+e)$. At such a slow rate, the action $\mathcal S(\delta_N)$ must remain in the exponential of the relative formula; replacing it by $\mathcal S(0)$ generally incurs an unbounded subquadratic exponent.

## Certified pressure comparison

At $\delta=0$, write $h=1/18$, $c=17/36$, and $\tau_0=-5/24+iL/(2\pi)$. Then $\Delta_2=\tau_0+c$, so

\[
P_0:=\operatorname{Re}\mathcal S(0)
=\operatorname{Re}\left[-\pi i h\left(1+\frac c{\tau_0}\right)^2\right]
\]
\[
\boxed{P_0=
\frac{136L\pi^2(95\pi^2-432L^2)}
{27(25\pi^2+144L^2)^2}.}
\tag{17}
\]

For the current rational target,

\[
\Gamma_*=\frac{8\pi\sqrt2}{75}-\frac{1088}{3375}L.
\]

The exact [arithmetic certificate](supporting-standard-certificate.py) gives

\[
\begin{aligned}
0.0270072867669839&<\Gamma_*<0.0270072867669840,\\
0.0270078920178706&<P_0<0.0270078920178707,\\
0.0270126062091537&<\Delta(L)<0.0270126062091538.
\end{aligned}
\tag{18}
\]

All endpoints in (18) are exact rationals. The certificate uses alternating Machin bounds for $\pi$, the positive atanh series for $\log4$, rational interval arithmetic, and integer-square-root enclosures. It also proves

\[
\boxed{P_0>\frac{27}{1000},\qquad
P_0-\Gamma_*>0.0000006052508866,\qquad
\Delta(L)-P_0>0.0000047141912830.}
\tag{19}
\]

This is a single prescribed-point calculation and a finite exact certificate, not a phase scan.

## Exact optimizing point

The difference from the sharp allowance can be removed within the same uniformly controlled modular box. Let

\[
s_L=\frac{-1+\sqrt{4+3\pi^2/L^2}}3,
\qquad \frac{17}{15}<s_L<\frac{57}{50}.
\tag{20}
\]

For $s\in[17/15,57/50]$, define

\[
h_s=\frac{s-1}{3s-1},\quad
c_s=\frac{s}{3s-1},\quad
\tau_{s,\delta}=-\frac1{2(3s-1)}+
\frac{i(L+\delta/2)}{2\pi},
\]
\[
\Delta_{1,s}=h_s+\frac{i\delta}{2\pi},\qquad
\Delta_{2,s}=\Delta_{3,s}
=\frac{2s-1}{2(3s-1)}+\frac{iL}{2\pi}.
\tag{21}
\]

These are again legal for $\delta>0$, with $|u|=|v|=1/4$, $|p|=|q|=\sqrt r/4$, and exact balance. At $s=17/15$ they reproduce (2).

The uniform proof is unchanged on the full rectangle $s\in[17/15,57/50]$, $0\le\delta\le1/100$. Indeed $h_s\ge1/18$, $c_s\ge57/121$, and $|\operatorname{Re}\tau_{s,\delta}|\le5/24$. Thus the first modular decay is still greater than $3/4$, and the second is bounded below by $(76/121)/D_*>5$. Equations (5), (12), and every subsequent determinant and product estimate retain the same constants.

At $s=s_L$, the identity

\[
\frac{L^2}{\pi^2}=\frac1{(s_L+1)(3s_L-1)}
\]

gives, by direct substitution into the cubic,

\[
\boxed{
\operatorname{Re}\mathcal S_{s_L}(0)
=\frac L2(s_L-1)^2(s_L+1)
=\Delta(L).}
\tag{22}
\]

For example, if $d=3s_L-1$, then $|\tau_{s_L,0}|^2=s_L/[d^2(s_L+1)]$; this reduces the real part to the first expression in (22). Therefore the same complete basic contribution, at the explicit optimized phase, obeys

\[
\boxed{
\lim_{N\to\infty}N^{-2}
\log|\mathcal B_{N,s_L}(\delta_N)|=\Delta(\log4)
}
\tag{23}
\]

for every positive $\delta_N\to0$, with the uniform relative formula (9) and the parameters (21).

## Other fixed cyclic label

For completeness, the same complete Fourier-product argument applies to every fixed $m=1$ label $r\in\mathbb Z$. Put $w_\delta=\tau_\delta+r$ and use the primed representatives $\Delta_1(\delta)$ and $\Delta_2+r=\Delta_3+r$. At $\delta=0$ their transformed moduli lie strictly between $|e^{-2\pi i/w_0}|$ and one, so each fixed $r$ has its own compact regulator interval and geometric decay constant $\rho_r<1$. The exact product factorization replaces (12) by a positive constant depending on $r$; the alias and product proof is otherwise identical.

Its limiting rate is

\[
P_r=-h c L\,
\frac{x_r^2+c x_r+L^2/(4\pi^2)}
{(x_r^2+L^2/(4\pi^2))^2},
\qquad x_r=r-\frac5{24}.
\tag{24}
\]

For every fixed $r\ne0$, one has $x_r(x_r+c)>0$, hence $P_r<0$. Thus any fixed finite collection of those shifted cyclic residues is exponentially smaller than the basic residue. Constants are not uniform for $r$ growing with rank, and this statement controls neither $m>1$ standard families nor nonstandard or continuous components.

## Remaining complete sum

The uniform nonzero residue does not identify the full index with that residue. If a completed physical value at one of these fugacities had upper rate $p<P_0$, then writing the exact difference $E_N=I_N-\mathcal B_N$ would force

\[
E_N/\mathcal B_N=-1+
O\!\left(e^{-[P_0-p-o(1)]N^2}\right).
\tag{25}
\]

At the optimizing point the same statement holds with $P_0=\Delta(L)$. Equation (25) describes the required coherent cancellation; it neither rules it out nor proves a lower rate for $I_N$. A putative signed pressure bound below the gravitational allowance therefore still requires control of the completed complementary current.

Everything here is on $p=q$. A contribution to that specialization does not extract the independent spin-difference charge of the original four-charge problem. No coefficient-window equality or counterexample follows from (9), (19), or (23).
