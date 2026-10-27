# Stable bath on the full physical phase torus

Date: 2026-10-27. Batch 56, following `cedfce7`. The exploration entry and the current full-cycle result were read in full. Uniformly for the physical modulus scale \(1\le\vartheta\le13/10\), every higher mode has a stability gap on the entire original four-phase torus, including the retargeted scale \(\vartheta=1\). The gap gives a uniform theorem for the complete actual bath and an exact first-trace representation of the physical index. It also bounds the closed first-mode stable region by \(CN^2\). It leaves the open region \(\operatorname{Re}f_1>1\) as a possible source of quadratic growth; no full-torus pressure conclusion is drawn. No phase scan, old numerical rerun, or independent review is used. The new deductions await separate review.

## Physical phase and higher-mode gap

Let

\[
 1\le\vartheta\le\frac{13}{10},\qquad
 P=e^{-\vartheta/17},\qquad Q=P^{50},\qquad X=e^{-\vartheta},
 \qquad PQ=X^3.
\tag{1}
\]

The four independent phases are \(\omega=(\alpha,\beta_1,\beta_2,\beta_3)\in\mathbb T^4\), with

\[
 p=Pe^{i\alpha},\qquad x_j=Xe^{i\beta_j},\qquad
 q=Qe^{i(\beta_1+\beta_2+\beta_3-\alpha)},\qquad
 f_m(\omega)=1-\frac{\prod_{j=1}^3(1-x_j^m)}{(1-p^m)(1-q^m)}.
\tag{2}
\]

Only the moduli retain the one-nome relation; the four physical phases are arbitrary and balancing is imposed exactly. The dependence on \(\vartheta\) is suppressed in symbols such as \(f_m(\omega)\) and \(B_\infty(\omega)\). Every uniform bound below is over both \([1,13/10]\) and the complete phase torus.

The [elementary sector proof](one-nome-torus-higher-mode-sector-56.md) establishes

\[
 \begin{aligned}
 |\arg(1-f_m)|
 &\le\arcsin(P^m)+\arcsin(Q^m)+3\arcsin(X^m)
 <\frac{303}{200},\\
 |1-f_m|&>\frac13,\qquad
 \operatorname{Re}(1-f_m)>\frac1{60}>\frac1{64},\qquad m\ge2.
 \end{aligned}
\tag{3}
\]

The angle bound decreases with \(m\) and with \(\vartheta\), so mode two at \(\vartheta=1\) controls the whole range. The elementary bounds \(P^2<89/100\), \(Q^2<3/1000\), and \(X^2<17/125\) give angle less than \(1.5126<303/200\); \(\cos(303/200)>1/20\) and the modulus lower bound give (3). The argument is the principal one: the sum of individual factor arguments already lies strictly between \(-\pi/2\) and \(\pi/2\). The same proof gives the common bounds

\[
 \boxed{
 \operatorname{Re}f_m\le b_*:=\frac{59}{60}<1,
 \qquad |f_m|\le15P^m\le15(19/20)^m,
 \qquad m\ge2.
 }
\tag{4}
\]

Every source mode, including the first, also obeys \(|f_m|\le150P^m\). At \(\vartheta=13/10\), the stronger endpoint estimates remain available: \(|\arg(1-f_m)|<63/50\), \(|1-f_m|>17/40\), \(\operatorname{Re}(1-f_m)>51/400\), and \(|f_m|\le10P^m\) for \(m\ge2\). These are analytic full-torus bounds; the phases of \(q\) and the chirals have not been varied independently of the original balancing relation in (2).

## Actual bath and a uniform positive bound

Write \(P_m(U)=\operatorname{Tr}U^m\), with probability Haar measure \(\mu_N\) on \(U(N)\), and define the complete bath

\[
 H_{N,\omega}(U)=\sum_{m\ge2}\frac{f_m(\omega)}m|P_m(U)|^2,
 \qquad
 B_\infty(\omega)=\prod_{m\ge2}(1-f_m(\omega))^{-1}.
\tag{5}
\]

The series and product retain every higher mode. The product is continuous and nonzero on the compact phase torus, so \(|B_\infty|\) has uniform positive lower and finite upper bounds. One explicit bound is obtained by putting

\[
 P_{\max}=e^{-1/17},\qquad
 D=\frac{15P_{\max}^2}{1-P_{\max}},\qquad
 K_B=\exp(60D).
\tag{6}
\]

Indeed \(\sum_{m\ge2}|f_m|\le D\), and the segment from \(1\) to \(1-f_m\) has real part at least \(1/60\). The convergent logarithm therefore gives
\(K_B^{-1}\le|B_\infty|\le K_B\).

Let \(b_m(\omega)=\max(\operatorname{Re}f_m(\omega),0)\). The actual Haar moment inequality

\[
 \mathbb E_{\mu_N}\prod_m
 \left(\frac{|P_m|^2}{m}\right)^{k_m}
 \le\prod_m k_m!
\tag{7}
\]

gives, by expanding a positive exponential and passing monotonically through the complete source,

\[
 \boxed{
 \mathbb E_{\mu_N}
 \exp\!\left(t|P_1|^2+\sum_{m\ge2}\frac{b_m}{m}|P_m|^2\right)
 \le\frac1{1-t}\prod_{m\ge2}(1-b_m)^{-1}
 \le\frac{K_B}{1-t},
 \quad0\le t<1.
 }
\tag{8}
\]

This holds at every rank. The last inequality uses
\(-\log(1-b_m)\le60b_m\), followed by (4). In particular the complex bath measure \(e^{H_{N,\omega}}d\mu_N\) has uniformly bounded total variation. Inequality (7) and its full-source use are the same actual Haar comparison used in [the earlier stable-source argument](one-nome-bethe-cancellation-30.md), equations (12)–(13).

## Uniform first-trace density

Let \(\nu_{N,\omega}\) be the complex measure obtained by pushing \(e^{H_{N,\omega}}d\mu_N\) forward under \(U\mapsto P_1(U)\). The [uniform stable-bath local-density theorem](one-nome-stable-bath-local-density-49.md) applies directly with the common constants

\[
 C_0=15,\qquad r_0=19/20,\qquad b_0=59/60.
\tag{9}
\]

Consequently there are \(A,c>0\) and \(N_0\), independent of the modulus scale and all four phases, such that \(\nu_{N,\omega}\) has a bounded continuous density \(q_{N,\omega}\) for \(N\ge N_0\), and

\[
 \boxed{
 \sup_{1\le\vartheta\le13/10}
 \sup_{\omega\in\mathbb T^4}\sup_{z\in\mathbb C}
 \left|q_{N,\omega}(z)
       -\frac{B_\infty(\omega)}\pi e^{-|z|^2}\right|
 \le Ae^{-cN}.
 }
\tag{10}
\]

This is a theorem for the actual finite-rank Haar pushforward. The density is generally complex. It is supported on \(|z|\le N\) and is radial by common phase rotation of \(U\). The notation
\(q_{N,\omega}(z)=\mathbb E[e^{H_{N,\omega}}\delta^{(2)}(P_1-z)]\)
means evaluation of the continuous density. Equivalently it is the Haar first-trace density multiplied by a version of the conditional bath expectation wherever that disintegration is defined.

The proof underlying (10) includes all Fourier frequencies and all bath modes; no frequency cutoff or finite-dimensional Gaussian replacement is introduced here. In particular the fixed-rank bath partition function satisfies uniformly

\[
 \mathbb E_{\mu_N}e^{H_{N,\omega}}
 =B_\infty(\omega)+O(e^{-c_1N}),\qquad c_1>0.
\tag{11}
\]

To obtain (11) directly from (10), integrate on \(|z|\le N\), costing at most \(\pi N^2Ae^{-cN}\), and add the Gaussian tail outside that disk. A smaller positive exponent absorbs the polynomial.

The weighted variation estimate (8) also gives

\[
 \int_{\mathbb C}e^{t|z|^2}|q_{N,\omega}(z)|\,d^2z
 \le\frac{K_B}{1-t},\qquad0\le t<1.
\tag{12}
\]

This follows from domination of the pushforward variation by the pushforward of \(e^{\operatorname{Re}H_{N,\omega}}d\mu_N\). For example, optimizing \(t=1-1/s\) gives the uniform tail bound

\[
 \int_{|z|^2\ge s}|q_{N,\omega}(z)|\,d^2z
 \le eK_Bs e^{-s},\qquad s\ge1.
\tag{13}
\]

## Exact conditional representation of the physical index

The physical traceless-adjoint normalization remains

\[
 \begin{aligned}
 \mathcal C(\omega)
 &=(p;p)_\infty(q;q)_\infty\prod_{j=1}^3\Gamma_e(x_j;p,q)
 =\exp\left(\sum_{m\ge1}\frac{f_m}{m}\right),\\
 Z_N(\omega)&=\mathbb E_{\mu_N}
        e^{f_1|P_1|^2+H_{N,\omega}},\qquad
 \mathcal I_N(\omega)=\mathcal C(\omega)^{-1}Z_N(\omega).
 \end{aligned}
\tag{14}
\]

All factors have the original phase dependence (2). The exact gamma products show that \(\mathcal C\) and \(\mathcal C^{-1}\) are bounded uniformly over the modulus interval and phase torus. More explicitly, \(|f_m|\le150P^m\) gives \(|\mathcal C|^{\pm1}\le(1-P_{\max})^{-150}\). Since the insertion is invariant under common scalar rotation, its probability Haar expectations on \(SU(N)\) and \(U(N)\) agree; the scalar \(\mathcal C^{-1}\) is the physical singlet removal.

For \(N\ge N_0\), set \(s=|P_1|^2\) and define \(h_{N,\omega}(s)=\pi q_{N,\omega}(\sqrt s)\). The complete first-mode representation is

\[
 \boxed{
 \mathcal I_N(\omega)
 =\mathcal C(\omega)^{-1}
   \int_0^{N^2}e^{f_1(\omega)s}h_{N,\omega}(s)\,ds,
 \qquad
 h_{N,\omega}(s)=B_\infty(\omega)e^{-s}+O(e^{-cN}).
 }
\tag{15}
\]

The error is uniform in \(\vartheta\), phases, and \(s\ge0\), but is an absolute unweighted error. The integral and its finite-rank support in (15) are exact. At every rank the corresponding identity holds with the actual pushforward measure \(\nu_{N,\omega}\) in place of its density. There is no restriction to equal flavor phases or a distinguished total chiral phase.

Writing

\[
 C_{\mathrm{st}}=(1-f_1)B_\infty^{-1},\qquad
 \mathcal I_{\mathrm{conf}}
 =\mathcal C^{-1}\frac{B_\infty}{1-f_1}
 =\prod_{j=1}^3
   [\Gamma_e(x_j;p,q)(x_j;x_j)_\infty]^{-1},
\tag{16}
\]

also gives the exact normalized representation

\[
 \frac{\mathcal I_N}{\mathcal I_{\mathrm{conf}}}
 =(1-f_1)\int_0^{N^2}
 e^{f_1s}\frac{h_{N,\omega}(s)}{B_\infty}\,ds.
\tag{17}
\]

The products and \(1-f_1\) never vanish on the phase torus. For the latter,
\(|1-f_1|\ge(1-X)^3/[(1+P)(1+Q)]>0\).
The nonzero confined product is a normalization in (17); its identification as the actual large-rank limit requires control of the first-mode integral.

## Uniform constrained bath at the center

The same constants supply the actual centered coarea input. Let

\[
 d\sigma_N=(N^2-|P_2|^2)\delta^{(2)}(P_1)\,d\mu_N.
\tag{18}
\]

Then, uniformly over \(1\le\vartheta\le13/10\) and all four phases,

\[
 \boxed{
 \frac1{N^2}\int e^{H_{N,\omega}}\,d\sigma_N
 =\frac{B_\infty(\omega)}\pi
   +O(N^{-2}+e^{-cN}).
 }
\tag{19}
\]

To retain the exact coarea correction, inflate the positive bath \(b_m\) by \(P^m/120\). It obeys common exponential decay and has upper coefficient
\(59/60+1/120=119/120<1\).
The positive moment-insertion consequence of the local-density theorem therefore bounds
\(\mathbb E[|P_2|^2e^{\operatorname{Re}H_{N,\omega}}\delta^{(2)}(P_1)]\)
uniformly. Combine this bound with (10) at zero to obtain (19). The scalar \(N^2-|P_2|^2\) and the two-dimensional delta normalization have both been retained.

## The first-mode stable set

For \(0<\varepsilon\le1\), let

\[
 \mathcal S_\varepsilon
 =\{(\vartheta,\omega):1\le\vartheta\le13/10,
        \ \operatorname{Re}f_1(\vartheta,\omega)\le1-\varepsilon\}.
\tag{20}
\]

The actual index has uniform confined convergence on this closed strict-gap set:

\[
 \boxed{
 \sup_{(\vartheta,\omega)\in\mathcal S_\varepsilon}
 \left|\frac{\mathcal I_N(\omega)}
 {\mathcal I_{\mathrm{conf}}(\omega)}-1\right|
 \le A_\varepsilon e^{-c_\varepsilon N},
 \qquad c_\varepsilon>0.
 }
\tag{21}
\]

Here is a proof using the actual density. Split (15) at \(s=aN\), where \(a>0\) is a fixed number smaller than one quarter of the density exponent \(c\). The error from (10) on the first interval is at most \(C aN e^{aN-cN}\). For the remaining actual integral, use (12) with \(t=1-\varepsilon/2\): its modulus is bounded by
\((2K_B/\varepsilon)e^{-\varepsilon aN/2}\).
The corresponding Gaussian tail is bounded by
\((|B_\infty|/\varepsilon)e^{-\varepsilon aN}\).
The full Gaussian integral is \(B_\infty/(1-f_1)\), and all normalization factors in (16) are uniformly bounded above and away from zero. This proves (21) with a smaller exponent. No fixed-radius Gaussian approximation of the conformal-center integral is used.

On the full closed stable set
\(\mathcal S_0=\{(\vartheta,\omega):\operatorname{Re}f_1\le1\}\) in the same parameter range, including its critical boundary, one still has the rank-uniform polynomial bound

\[
 \boxed{
 \sup_{(\vartheta,\omega)\in\mathcal S_0}|\mathcal I_N(\omega)|
 \le C N^2.
 }
\tag{22}
\]

Indeed \(|P_1|^2\le N^2\), so

\[
 \begin{aligned}
 |Z_N|
 &\le\mathbb E e^{|P_1|^2+\sum_{m\ge2}b_m|P_m|^2/m}\\
 &\le e\,\mathbb E
 e^{(1-N^{-2})|P_1|^2+\sum_{m\ge2}b_m|P_m|^2/m}
 \le e K_B N^2.
 \end{aligned}
\tag{23}
\]

Multiplication by the uniformly bounded physical \(|\mathcal C|^{-1}\) proves (22), with the explicit choice \(C=eK_B(1-P_{\max})^{-150}\). Thus this closed region has nonpositive upper \(N^2\)-scaled logarithmic growth, without assuming a uniform positive first-mode gap on its boundary. Equation (22) does not assert a signed limit at the critical boundary.

## Remaining first-mode obstruction

The [exact first-mode phase geometry](physical-first-mode-phase-geometry-56.md) identifies the exceptional first-mode arc in the original four phases. Equations (4), (15), and (22) show that any possible positive quadratic upper growth is confined to \(\operatorname{Re}f_1>1\). The remaining bath is uniformly stable everywhere on that set as well.

The density error in (10) is not small after arbitrary unstable Laplace weighting. A direct absolute bound for its contribution to (15) can contain \(e^{\operatorname{Re}f_1 N^2-cN}\). Accordingly, the complete uniform bath theorem does not control the actual first-mode integral in the exceptional region. A further signed estimate or an admissible complete-contour bound there remains necessary for a full-torus conclusion. The already closed batch-55 neighborhood is preserved, and no coefficient-window statement is inferred from the present reduction.
