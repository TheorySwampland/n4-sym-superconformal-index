# Finite-density scalar contour

Date: 2026-10-28. Status: a new bound for an actual part of the complete exterior contour, with exact finite-density source identities and obstruction estimates; **no new original-index equality density is established**. The new derivations await independent review.

At the dressed benchmark

\[
\alpha_*=(5,3,3,0),\qquad
\beta=\frac{\pi}{\sqrt{15}},\qquad
P_* = \frac{3\beta}{2},\qquad
S_* = \frac{15\beta}{2}=\frac{\pi\sqrt{15}}2,
\tag{1}
\]

the complete scalar continuation has a controlled macroscopic family of string terms. If a string composition has residual slot count

\[
B(\boldsymbol\ell)=\sum_a (\ell_a\bmod 5),
\tag{2}
\]

the entire sum with \(B\le N/5\), restricted to the stated fifth-root arc of the actual exterior contour, has raw upper pressure at most \(21/25\). Its contribution to the original four-charge polynomial filter has rate at most

\[
6\beta+\frac{21}{25}<S_*-\frac9{25}.
\tag{3}
\]

Every source mode, string composition in that family, and the complete SU normalization is retained. In particular, the family contains every string term with deficit \(D\ge19N/20\). The surviving terms with larger residual slot count, the complementary scalar arc, the full selected-root amplitude, and all other scalar roots remain in the exact contour. Equation (3) does not estimate their sum.

The [packet companion](../tmp/moderate-density-root-packet.md) gives the full algebraic and source derivation. The [exterior companion](../tmp/moderate-density-complement.md) gives a new exact singleton reflection identity and proves that the old diffuse modulus obstruction survives the nearby exterior contours. At one explicit larger outer radius, a different physical phase has a genuinely positive singleton integral above the desired coefficient-weighted rate. These are limitations on particular completion estimates, not counterexamples to the index conjecture.

## Input and scope

The repository instruction, complete [entry](../ENTRY.md), [problem](../input/81-n4-sym-index-dressed-entropy.md), [input authority](../input/README.md), current [report](../output/report.md), and relevant part of the [seventh source map](seventh-source.md) were read. The entry was reread after the continuation message. Every old-unit source used below was accessed at commit `fa83ee2114784bf15feb4deebdc192b9a7d71d37`, with the inherited evidence status retained. No unpinned old-unit content or cache content is used as a new proof input.

The original index charges remain \((a_1,a_2,a_3,a_4)\), with independent variables \((x,u,v,p)\) and \(q=xuv/p\). No equality of the three transverse extraction labels is imposed by the contour estimate. The benchmark specifies their limiting values only. All rank estimates are through all sufficiently large integers; an empty selected family at an individual rank causes no difficulty.

The old [scalar-dressed theorem](../../n4-sym-index-dressed-entropy/work/scalar-dressed-region.md) establishes equality only at sufficiently large fixed onset parameter \(s\). The seventh-batch character refinement does not enlarge that original-index region. Here \(s=2\) is used in actual complete-source estimates, but the resulting bound is for a precisely assigned contour contribution rather than the full coefficient array.

## Actual exterior current

Write

\[
f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
\qquad G=\sum_{m\ge1}\frac{g_m}{m}.
\tag{4}
\]

For a composition \(\boldsymbol\ell=(\ell_1,\ldots,\ell_k)\) of \(N\), let

\[
\mathcal O_{\boldsymbol\ell}(x,z)
=\bigcup_{a=1}^k\{z_a,xz_a,\ldots,x^{\ell_a-1}z_a\},
\qquad
K^{\boldsymbol\ell}_{ab}=\frac1{1-x^{\ell_a}z_a/z_b}.
\tag{5}
\]

The pinned [global string identity](../../n4-sym-index-dressed-entropy/work/scalar-chain-continuation.md), equation (4), gives the meromorphic continuation of the complete index as

\[
\begin{split}
I_N^{\mathrm{ac}}(x,u,v,p)
={}&(1-x)e^{-G}x^{-N(N-1)/2}
\sum_{k=1}^N\frac{(-1)^{N-k}}{k!}
\sum_{\ell_1+\cdots+\ell_k=N}
\oint_{\mathbb T^k}\det K^{\boldsymbol\ell}\,
e^{R_N(x;\mathcal O_{\boldsymbol\ell})}
\prod_a\frac{dz_a}{2\pi iz_a},\\
R_N(x;U)&=\sum_{m\ge1}\frac{g_m(x)}m p_m(U)p_{-m}(U).
\end{split}
\tag{6}
\]

This is a finite exact decomposition before any gauge-region restriction. Its scalar Cauchy determinant retains the analytic cycle remainder and every open-string contraction. The factor \((1-x)e^{-G}\) is the full abelian inverse, so (6) has the original SU normalization.

Fix a small constant \(c>0\), for example \(c=1/100\), and use

\[
x=\zeta e^{c/N+i\eta},\quad
\zeta=e^{2\pi i/5},\quad |\eta|\le N^{-2},
\qquad |u|=|v|=|p|=r=e^{-\beta}.
\tag{7}
\]

The dependent \(q\) is retained. The source converges on every string in (6), with a common fixed analytic margin, since the largest radial span is at most \(e^c\) and the transverse radii remain strictly below one. Thus (7) is an actual part of the exterior continuation used by the polynomial-extraction identity; it is not being described as an original physical fugacity torus.

Define \(I_N^{\mathrm{res}}\) by selecting in (6) every composition satisfying \(B(\boldsymbol\ell)\le N/5\), with its exact sign and coefficient. This selection is made in one common exact current. The omitted compositions and the complementary scalar arc are left untouched.

## Complete-source estimate

At the frozen root \(x=\zeta\), a string of length \(5j+r_a\) has the same nonresonant power sums as its remaining \(r_a\) slots. For a resonant mode \(5\mid m\), the complete regular source has \(g_m=0\). Hence, on every center torus,

\[
|R_N(\zeta;\mathcal O_{\boldsymbol\ell}(\zeta,z))|
\le C_r B(\boldsymbol\ell)^2,
\qquad
C_r=12\sum_{m\ge1}\frac{r^m}{m(1-r^m)^2}.
\tag{8}
\]

This is a bound for the complete physical source. It uses the exact vanishing of the resonant factors before estimating anything, and does not replace the source by a finite-mode model.

The radial change theorem in the pinned string identity, equations (18)–(23), gives an \(O(N)\) error uniformly in all compositions. Its proof extends to the angular displacement in (7): the finite string differences use \(|c/N+i\eta|\), while their radial growth remains bounded by \(e^{cm}\). The scalar denominator estimate stays uniform because

\[
\frac{e^{-cm/N}m|\eta|}{1-e^{-cm/N}}
\le\frac{N|\eta|}{c}=O(N^{-1}).
\tag{9}
\]

Consequently,

\[
\sup_{(7),z}\left|
R_N(x;\mathcal O_{\boldsymbol\ell}(x,z))
-R_N(\zeta;\mathcal O_{\boldsymbol\ell}(\zeta,z))
\right|=O_c(N),
\tag{10}
\]

uniformly in the three independent transverse phases. No pointwise error is pulled through a signed integral here: (8) and (10) directly upper-bound the modulus of each complete selected integrand.

The remaining operations cost only \(o(N^2)\). In fact,

\[
|K^{\boldsymbol\ell}_{ab}|
\le\frac1{e^{c\ell_a/N}-1}\le\frac N{c\ell_a},
\tag{11}
\]

so Hadamard's determinant bound costs \(O(N\log N)\). There are at most \(2^{N-1}\) ordered compositions, their factorial coefficients do not increase the bound, and the factors outside the sum in (6) have logarithmic cost \(O_c(N)+O(1)\). All source modes in \(G\) remain present.

At the benchmark \(r<9/20\). The elementary full-series bound in the companion gives

\[
C_r<21.
\tag{12}
\]

One convenient derivation bounds the first term exactly and the remaining denominators by \((1-r^2)^2\); using \(-\log(11/20)<3/5\) gives

\[
\sum_{m\ge1}\frac{r^m}{m(1-r^m)^2}
<\frac{180}{121}+\frac{24000}{101761},
\]

whose product with 12 is less than 21. Thus

\[
\boxed{
\limsup_{N\to\infty}N^{-2}
\log\sup_{(7)}|I_N^{\mathrm{res}}|
\le\frac{21}{25}.
}
\tag{13}
\]

The same argument gives cap \(C_r\rho^2\) for the full family \(B\le\rho N\), and raw cap zero when \(B=o(N)\). In particular, the entire family whose string lengths are divisible by five has raw cap zero. With \(D=N-k\), the inequality \(B\le4k=4(N-D)\) proves that every composition with \(D\ge19N/20\) is included in (13).

## Original four-charge filter

At fixed transverse label \(\mathbf q=(a_2,a_3,a_4)\), the exact scalar coefficient function is rational with scalar poles on the unit circle. Its polynomial part is evaluated by the complete outer-contour filter

\[
\frac1{2\pi i}\oint_{|x|=e^{c/N}}
[u^{a_2}v^{a_3}p^{a_4}]I_N^{\mathrm{ac}}\,
\zeta^{K_N}x^{-K_N-1}
\left(\frac{1+\zeta/x}{2}\right)^{M_N}dx.
\tag{14}
\]

The proper rational part has zero outer integral in this identity; no individual scalar residue is identified with a coefficient. This is the pinned [filter-contour identity](../../n4-sym-index-dressed-entropy/work/scalar-filter-contour.md), applied before any selected contribution is estimated.

Restrict (14) to the arc (7) and the full selected current \(I_N^{\mathrm{res}}\). For \(K_N\ge0\) its scalar kernel has modulus at most one, apart from the contour differential. The transverse Cauchy cost is exactly \(\beta(a_2+a_3+a_4)\). If the four charges lie in a fixed \(\epsilon\)-window about \(\alpha_*\), this is at most \((6+3\epsilon)\beta N^2\). Therefore the selected contribution has upper rate

\[
6\beta+\frac{21}{25}+O(\epsilon).
\tag{15}
\]

Since \(\beta>4/5\), its limiting gap below (1) is strictly greater than \(9/25\), proving (3). The estimate applies before taking the rank limit, with no divisibility restriction. It remains valid for the rounded transverse labels and every compact binomial filter used by the inherited endpoint argument.

This removes one actual signed contribution from the benchmark completion problem at a strict exponential margin. It supplies neither the amplitude of the retained root packet nor a bound for the entire polynomial integral. In particular, the singleton composition has \(B=N\) and is not removed.

## Why the high-density proof does not reach this benchmark

The exact root convolution and binomial filter are not the source of the temperature restriction. Their finite-root algebra still applies at order five. The missing estimates occur before and after them.

* The old whole-torus upper bound uses a diffuse action gap to absorb an \(O(N^2/\beta)\) remainder, and uses a limiting Cardy phase classification to obtain a phase-exterior gap. Its sparse bound and exterior deficit bound use the same fixed small-temperature hierarchy.
* The old nonzero central amplitude uses a completed compact moment matrix and a small modular-source error. At \(s=2\), the pinned [finite-temperature source calculation](../../n4-sym-index-dressed-entropy/work/finite-beta-source.md) proves that moment-tail decay requires \(D>4/15\), whereas the first scalar wall requires \(D<1/10\). The mechanism is impossible there even before source insertion. For general \(s\), these two necessary conditions become compatible only for \(s>2+\sqrt5\); this is not a sufficient threshold for the full theorem.
* Small modular nomes do not repair that geometric conflict. The same pinned calculation already bounds the complete modular source, including its infinite tail, and proves exponential suppression of a genuinely small sourced chart relative to the desired normalization.

The finite-dimensional transverse Gaussian itself is regular. In the positive fifth-root convention, direct differentiation of the formal cubic gives

\[
\operatorname{Re}H_3=\frac{15\sqrt{15}}{32\pi}
\begin{pmatrix}8&7&-4\\7&8&-4\\-4&-4&8\end{pmatrix},
\qquad
\operatorname{Im}H_3=\frac{15}{32\pi}
\begin{pmatrix}-24&-25&4\\-25&-24&4\\4&4&-8\end{pmatrix}.
\tag{16}
\]

Its real part is positive definite and

\[
\left(\frac{\det\operatorname{Re}H_3}{|\det H_3|}\right)^{1/2}
=\frac{\sqrt{165}}{16}>0.
\tag{17}
\]

Thus a genuine completed endpoint amplitude with an error smaller than this phase margin would survive transverse Gaussian extraction. Equation (17) is a formal local calculation, not the missing signed amplitude.

## Exact exterior obstruction

The deficit-zero term of (6) has the exact full-SU identity

\[
\mathcal T_{N,0}(x)
=(-x)^{-(N^2-1)}
\int_{SU(N)}dU\,
\exp\!\left[
\sum_{m\ge1}\frac{x^{-m}+g_m(x)}m
(|\operatorname{Tr}U^m|^2-1)
\right].
\tag{18}
\]

The companion proves (18) by inverting every scalar Cauchy denominator before restoring the abelian inverse. In the equal transverse-radius chamber its displayed all-mode Fourier representation is valid for \(0<\log|x|<\beta/2\).

At the conjugate benchmark root, the existing full-source diffuse witness retains the same real energy under scalar reflection. Its absolute diffuse rate remains greater than \(P_*+209/1000\) on \(|x|=e^{c/N}\). The companion also shows that any fixed outward move \(0<\log|x|\le1/10000\), followed by modulus on that diffuse gauge region, leaves a four-phase coefficient estimator above \(S_*+19/100\).

At the other end of the Fourier annulus, choose

\[
\tau_* = \beta/2-10^{-8},\qquad
x=e^{\tau_*},\quad u=v=-e^{-\beta},\quad p=e^{-\beta}.
\tag{19}
\]

The reflected source in (18) is real, and its entire gauge integrand is positive. A complete-source Jensen estimate proves that the signed singleton multiplied by the scalar filter and transverse Cauchy weights has full-phase supremum rate greater than \(S_*+1/50\) for sufficiently small benchmark windows. This is an actual singleton lower estimate at that phase. It still is not a lower estimate for the full polynomial or an index coefficient, because the remaining deficit terms and final phase integration are present.

The two obstructions do not exclude an intermediate outer contour. They establish that neither an infinitesimal outward displacement nor a move near the outer Fourier boundary automatically closes the polynomial argument.

## Packet identity and contact

For the complete Haar-included pair kernel

\[
K(z)=\frac{\Gamma(xz)\Gamma(x/z)\Gamma(uz)\Gamma(u/z)
\Gamma(vz)\Gamma(v/z)}{\Gamma(z)\Gamma(1/z)},
\tag{20}
\]

all gamma functions having nomes \((p,q)\), the product over an exact fifth-root orbit is the same complete kernel at fifth-power fugacities. This retains every angular mode and arbitrary independent transverse fugacities. On the benchmark transverse slice its coarse kernel reduces further to a positive theta ratio. The companion gives its contact-inclusive bound and the exact packet self factor, including Cartan normalization.

An exact root orbit and an actual scalar residue string are different away from the root. For the latter, the full length-five cross kernel telescopes to

\[
T_x(z)=
\frac{\Gamma(x^5z)\Gamma(x^5uvz)\Gamma(uz)\Gamma(vz)}
{\Gamma(z)\Gamma(uvz)\Gamma(x^5uz)\Gamma(x^5vz)}.
\tag{21}
\]

On the inward path \(x=\zeta e^{-\delta}\), its unbalanced contact at \(z=\zeta e^{i\delta y}\) has the nontrivial limit

\[
T_x(z)\longrightarrow\frac{iy-4}{iy+1}.
\tag{22}
\]

In particular the limit at the contact center is \(-4\). A pointwise replacement of actual strings by exact root orbits with a uniformly vanishing logarithmic error would therefore be false on that center contour. Center balancing can change this local comparison and is compatible with the exterior scalar denominators; the new bound (13) avoids the issue entirely by using the actual global current and its complete regular source. Neither (20) nor (22) substitutes for an estimate of the unretained current.

## Different saddle and remaining target

A primary-source check of [Choi–Kim–Song, arXiv:2309.07614v3, Section 2.2](https://arxiv.org/html/2309.07614v3#S2.SS2) gives a distinct finite-temperature stationary configuration: the ordered parallelogram. Its flavor inequalities are strictly satisfied at the benchmark. With \(\omega=-1/10+i/(2\sqrt{15})\),

\[
\operatorname{Im}(1/\omega)=-5\sqrt{15}/4,
\quad \operatorname{Im}(\Delta_1/\omega)=-\sqrt{15}/4,
\quad \operatorname{Im}(\Delta_{2,3}/\omega)=-\sqrt{15}/2.
\]

These lie strictly inside the required collinear limiting strip. This checks stationarity-domain applicability; it does not assign that saddle the full original contour or bound all competing contributions. No lower bound is inferred from it.

[Kolanowski–Marolf–Wang–Zheng, arXiv:2608.07660v1](https://arxiv.org/html/2608.07660v1) discusses Stokes selection of gravitational saddles. Its Appendix A uses an equal-charge cold expansion at fixed rank and supplies no four-charge finite-density coefficient theorem. [Cabo-Bizet, arXiv:2512.19946v2, Section 3.3](https://arxiv.org/html/2512.19946v2#S3.SS3) likewise leaves the identification of its dressed transition with the gravitational dressed phases unverified. These papers are scope checks, not proof inputs to (13).

The newly controlled current gives a precise reduction of the benchmark polynomial-completion problem, while (16) removes local Gaussian degeneracy as a possible explanation of its difficulty. A full new density still requires a signed estimate for the remaining macroscopic residual strings and the singleton/core current, with all phase and root complements assembled. No such estimate, benchmark window lower bound, or new equality region has been obtained in this batch.
