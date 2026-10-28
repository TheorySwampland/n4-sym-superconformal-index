# Complete pressure beyond the stable fifth-root domain

Date: 2026-10-28. Twelfth analytic batch. Status: a complete selected-root error below gravity on an explicit transverse neighborhood with \(\operatorname{Re}f_1>5/2\), together with an improved complete regular-factor cap at the excluded maximizing phase. **The maximizing-phase cap remains above gravity; no original-index equality region or counterexample is established.** New derivations await independent review.

The [eleventh result](root-regular-pressure.md) controlled the complete fifth-root regular factor and all of its scalar normal jets only where the first two real activities were below one. The new [canonical companion](../tmp/unstable-root-regular-canonical.md) keeps the second activity's damping and uses the constraint between the first two moments of one gauge configuration. This controls an actual strongly unstable phase region of the same complete current. The complementary phase current, all other scalar roots, and the polynomial contribution remain signed and unevaluated.

The full [entry](../ENTRY.md) was reread after resumption. This batch uses the [joint root-normal theorem](root-normal-resummation.md), the [eleventh continuation](../output/eleventh-continuation.md), and its preserved source boundary. The old-unit pin remains `fa83ee2114784bf15feb4deebdc192b9a7d71d37`; no additional old-unit result or cache result is promoted to a proof input. The Markdown style skill is applied. The two authorized companions perform new analytic work, without parameter scans, unchanged-proof reruns, independent review, shared-report edits, or commits.

## Actual complete object

Retain the original four independent fugacities, their balance, and every physical mode:

\[
q=xuv/p,\qquad f_m=x^m+g_m,\qquad
g_m=(1-x^m)h_m,\qquad
h_m=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)}.
\tag{1}
\]

Put \(\zeta=e^{2\pi i/5}\), \(h=x^5-1\), and \(G=\sum_mg_m/m\). At the original marker endpoint \(\lambda=1\), the complete canonical factorization is

\[
\sum_{n=0}^N a^nJ_n(x)
=\exp\!\left[\frac{A_1(a)}h\right]
\mathscr R_{N,1}(a,h)\pmod{a^{N+1}},
\qquad A_1(a)=\frac15\operatorname{Li}_2(-a^5).
\tag{2}
\]

The factor \(\mathscr R_{N,1}\) is the actual source-averaged regular factor. Its definition retains all string lengths, every physical Gaussian source, and both crossings of the Hardy projection. Canonical extraction precedes Gaussian averaging. The original SU normalization is

\[
P_n=D_nI_n=(x;x)_n e^{-G}x^{-n(n-1)/2}J_n,
\qquad D_n=\prod_{j=2}^n(1-x^j),
\tag{3}
\]

with the established conventions \(P_0=e^{-G}\), \(P_1=1\).

The bound below is for (2) itself. It does not identify an orbital bulk, an ordinary dual index, or a selected field region with this complete signed factor.

## General unstable bound

Work on any compact strict transverse set satisfying

\[
|u|,|v|,|p|,|\zeta uv/p|\le t\le9/20,
\qquad |p|\ge p_{\min}>0.
\tag{4}
\]

Suppose that at the frozen root

\[
\operatorname{Re}f_1(\zeta)\le1+A,\qquad
\operatorname{Re}f_2(\zeta)\le1-2B,
\qquad 0<A\le4B.
\tag{5}
\]

Define

\[
\boxed{\mathcal C(A,B)=\frac A2+\frac{A^2}{16B}.}
\tag{6}
\]

For every fixed \(T>0\), through all integer ranks, the canonical companion proves

\[
\boxed{
\sup_{\substack{n\le N\\|\log(x/\zeta)|\le T/N^2}}
\left[\log(1+|P_n|)-\mathcal C(A,B)n^2\right]
=O_{t,A,B,T}(N\log N),
}
\tag{7}
\]

and

\[
\boxed{
\sup_{\substack{n\le N\\|h|\le T/N^2}}
\log\left(1+|[a^n]\mathscr R_{N,1}(a,h)|\right)
\le\mathcal C(A,B)N^2+O_{t,A,B,T}(N\log N).
}
\tag{8}
\]

The normal domain includes the inward and outward sides of the scalar root. It is not restricted to a radial sequence.

The changed estimate is elementary but uses the same gauge configuration in both modes. For its normalized moments \(\mu_m=n^{-1}\operatorname{Tr}U^m\),

\[
|\mu_2|\ge(2|\mu_1|^2-1)_+.
\tag{9}
\]

Indeed, rotate \(\mu_1\) to be real and use \(\mathbb E\cos^2\theta\ge(\mathbb E\cos\theta)^2\). Consequently

\[
A|\mu_1|^2-B|\mu_2|^2
\le\max_{0\le y\le1}\{Ay-B(2y-1)_+^2\}
=\mathcal C(A,B).
\tag{10}
\]

The maximum is at \(y=1/2+A/(8B)\). Thus the first unstable excess and the negative second activity cannot simultaneously attain their separate worst cases.

Every higher mode is retained. The complete physical estimate

\[
|h_m|\le\frac{4t^m+2t^{2m}}{(1-t^m)^2}
\tag{11}
\]

gives \(\operatorname{Re}f_m(\zeta)\le3/4\) for \(m\ge3\), \(5\nmid m\), while \(|h_m|<1/10\) for the resonant modes. On the physical strip

\[
x=\zeta e^{-\delta+i\eta},\qquad
N^{-3}\le\delta\le c/N,\qquad |\eta|\le c/N,
\qquad \rho=e^{-\delta/2},
\tag{12}
\]

the exact positive-scalar reference dominates the complete higher bath with only \(O(n^2/N)\) cost. Equation (10), followed by full Haar integration and the original singlet correction, therefore gives

\[
|I_n|
\le e^{\mathcal C(A,B)n^2+O(n^2/N+\log N)}
\prod_{j=1}^n(1-\rho^j)^{-1}
\le e^{\mathcal C(A,B)n^2+O(N\log N)}.
\tag{13}
\]

The resonant radial factors remain in this comparison, and the whole geometric tail is absorbed without a discarded source cutoff. The scalar product in (13) is integrated exactly.

The earlier pole-cleared disk of radius \(c_0/N\) has a rough \(O(N^2)\) logarithmic bound. Harmonic propagation from the inward line at distance \(N^{-3}\) multiplies that rough allowance by \(O(N^{-1})\) at normal distance \(O(N^{-2})\), proving (7). Restoring (3) and using the finite inverse canonical convolution in (2) costs \(O(N\log N)\), proving (8). Neither operation requires a small auxiliary marker disk or a separate dual reference analytic across the root.

## Explicit strongly unstable region

At the benchmark let

\[
\beta=\frac\pi{\sqrt{15}},\qquad t_*=e^{-\beta},\qquad
p_0=t_*e^{-i\pi/3},\qquad u_0=v_0=\zeta^2p_0.
\tag{14}
\]

Then \(q_0=p_0\). Keep the original radii \(|u|=|v|=|p|=t_*\), and vary the three independent phases in the cube

\[
\boxed{
|\arg(u/u_0)|_{\mathbb T},\quad
|\arg(v/v_0)|_{\mathbb T},\quad
|\arg(p/p_0)|_{\mathbb T}\le1/5000.
}
\tag{15}
\]

Direct complete-letter formulas and exact rational bounds in the companion give, uniformly on this cube,

\[
\frac32<\operatorname{Re}f_1-1<\frac85,
\qquad \operatorname{Re}f_2<-\frac23.
\tag{16}
\]

The first activity is therefore greater than \(5/2\) everywhere. The old sufficient stable-domain condition fails with a fixed margin. Nevertheless, (5) holds with \(A=8/5\), \(B=5/6\), giving

\[
\boxed{\mathcal C(8/5,5/6)=\frac{124}{125}<\frac{3\beta}{2}.}
\tag{17}
\]

Strictness gives a small open neighborhood of the compact phase cube with the same admissible cap. No equality of the transverse charge labels is imposed. This is an upper bound for a complete signed object; eventual nonvanishing or equality to the cap is not claimed.

## Entire principal part and complete coefficient error

For scalar degree \(L\), retain the whole selected-root functional

\[
\mathcal P_{N,\zeta}(L;u,v,p)
=-\operatorname{Res}_{x=\zeta}
\left[x^{-L-1}I_N(x,u,v,p)\,dx\right].
\tag{18}
\]

The single contour \(|h|=T/N^2\) encloses every Laurent term, including all required normal orders through \(\lfloor N/5\rfloor-1\). Equations (3) and (7) give

\[
\boxed{
|\mathcal P_{N,\zeta}(L;u,v,p)|
\le\exp\!\left[\mathcal C(A,B)N^2+O(N\log N)
+\frac{C_T|L|}{N^2}\right].
}
\tag{19}
\]

The same rate holds for every compact binomial filter on a quadratic scalar window. This is a complete principal-part estimate, not a statement only about the normalized value at the root.

After this scalar assembly, restrict the three original transverse Fourier integrals to (15). Use the scalar Taylor array for \(L\ge0\), and zero for \(L<0\), as in the established selected-root decomposition. The resulting exact four-charge contribution \(d_N\) obeys

\[
|d_N(a)|\le
\exp\!\left[\frac{124}{125}N^2+O(N\log N)
+\frac{C_Ta_1}{N^2}+\beta(a_2+a_3+a_4)\right],
\qquad a_1\ge0.
\tag{20}
\]

At \(\alpha_B=(5,3,3,0)\), with \(S_B=15\beta/2\), its local coefficient-window cap is

\[
\boxed{6\beta+\frac{124}{125}<S_B-\frac{26}{125}.}
\tag{21}
\]

The all-rank limit precedes the shrinking charge window. The inequality uses \(\beta>4/5\).

The same all-charge estimate gives the entire Gaussian cap

\[
6\beta+\frac{124}{125}+\frac{3\beta^2}{4\kappa}.
\tag{22}
\]

For \(\kappa\ge4\), its gap below \(S_B\) is greater than

\[
\frac{26}{125}-\frac{25}{192}
=\frac{1867}{24000}>\frac3{40}.
\tag{23}
\]

Every original charge tail is retained in (22). The scalar correction in (20) has vanishing quadratic rate. Thus the contribution of the entire selected-root principal part on this unstable phase cube is an actual complete error below gravity in both norms. Subtracting it preserves the benchmark equality test for the remaining original current.

## Quantitative bound at the maximizing phase

The original maximizing point has

\[
p_*=t_*e^{-i\pi/5},\qquad
u_*=v_*=\zeta^2p_*,\qquad q_*=p_*.
\tag{24}
\]

On the independent phase cube of width \(10^{-6}\) around (24), the companion proves (5) with

\[
A=\frac{2737}{1000},\qquad B=\frac{1229}{1000}.
\tag{25}
\]

Consequently (7), (8), and (19) hold there with

\[
\boxed{
\mathcal C(A,B)=\frac{34401353}{19664000}<\frac74.
}
\tag{26}
\]

This improves the complete source allowance at that phase: the first-mode excess by itself is approximately \(2.73515\), whereas the exact two-mode variational expression at the center is approximately \(1.74769\). Only the rational bound (26) is used. It remains larger than the required \(3\beta/2\), so it does not make this maximizing-phase current a subgravity error.

The known diffuse modulus lower bound is consistent with (26). A sharp signed estimate at the maximizing phase still requires cancellation that the present Haar modulus comparison does not evaluate. The new theorem removes the separate region (15) from the original completion problem; it does not remove the maximizing region.

## Exact native completion of the retained factor

The separate [completion companion](../tmp/unstable-root-regular-completion.md) provides an exact kernel map for the same whole current. It adds a concrete native representation of the remaining signed factor, without claiming a further pressure improvement.

Use a fixed geometric sequence \(\rho_m=2^{-m}\), independent circular Gaussians \(\xi_m\), and the asymmetric complete field

\[
w_\xi(z;x)=\exp\sum_{m\ge1}\left[
\frac{g_m(x)}{\sqrt{m\rho_m}}\xi_mz^m
+\sqrt{\frac{\rho_m}{m}}\overline\xi_mz^{-m}
\right].
\tag{27}
\]

Its Gaussian coefficients have product \(g_m/m\), so their full average restores every physical source mode exactly. This realization is holomorphic in \(x\) through zeros of \(g_m\). A complete weighted-annulus bound justifies its infinite-mode limit at each fixed canonical rank. The usual symmetric square-root field has the same angle-averaged integral under every bounded radial Gaussian mask; equality before angle integration, or under arbitrary nonradial masks, is not asserted.

Put \(A=M_{w_\xi}D_x\), \(D_xz^k=x^kz^k\), and split Laurent modes into \(H_-\) and \(H_+\). Canonically through degree \(N\), define

\[
\boxed{
S_N(s)=I_-+sA_{--}
-s^2\sum_{j=0}^{N-2}(-s)^jA_{-+}A_{++}^{\,j}A_{+-}.
}
\tag{28}
\]

Summing the entire exterior global-string formula gives the exact identity

\[
\boxed{
I_N^{\rm ac}
=(1-x)e^{-G}x^{-N(N-1)/2}
\mathbb E_\xi\bigl([s^N]\det_{H_-}S_N(s)^{-1}\bigr).
}
\tag{29}
\]

Every scalar string, contact, and Hardy-boundary excursion remains in (28). In particular, (29) is the whole exterior continuation, not the reflected singleton. The exterior block \(A_{++}\) is generally unbounded; its displayed powers are completed finite canonical words, obtained first in finite Fourier sections. Each crossing word has a trace-class limit on the common annulus when \(N|\log|x||\) is sufficiently small. No bounded positive-block inverse or Gaussian-averaged infinite grand determinant is assumed.

Fourier reflection sends \(A_{--}\) to \(rUD_r\), where \(r=x^{-1}\) and \(U=T(w_\xi(z^{-1}))\). The bounded Toeplitz similarity by \(U\) changes the entire Schur complement to

\[
\boxed{
\widehat S_N(s)=I+srD_rU-s^2U^{-1}\mathcal B_N(s)U,
\qquad \det\widehat S_N=\det S_N,
}
\tag{30}
\]

where \(\mathcal B_N\) is the reflected complete sum of crossing words in (28). Thus the damping can be placed in the native order only together with the transformed return. The physical source inside that return stays fixed by (1), including \(q=xuv/p\).

The source-free inverse determinant is \(\prod_{n\ge1}(1+sx^{-n})^{-1}\), whose connected fifth-root pole is \(\operatorname{Li}_2(-s^5)/(5h)\). Removing precisely that pole gives

\[
\boxed{
\mathscr R_{N,1}(s,h)
=e^{-\operatorname{Li}_2(-s^5)/(5h)}
\mathbb E_\xi\bigl[\det\widehat S_N(s)^{-1}\bigr]
\pmod{s^{N+1}}.
}
\tag{31}
\]

The expectation in (31) is coefficientwise through degree \(N\). Its completed coefficients continue to the common normal disk after canonical extraction and pole clearing; an exterior operator inverse is not evaluated directly inside \(|x|<1\). Equation (31) identifies the actual regular factor bounded in (8), with its whole native return retained. At the maximizing phase, that macroscopic-field average remains uncomputed at the required pressure.

This native reflection is distinct from the ordinary Baxter duality. The latter still has its complete infinite-product prefactor, with

\[
\frac1{N^2}\log|F_N^{\rm d}|
\longrightarrow-\frac{\pi^2}{150\tau},
\qquad x=\zeta e^{-\tau/N^2},\quad\tau>0.
\tag{32}
\]

Neither (30) nor (31) removes this cost from the earlier dual comparison. Its clipped wall-pressure identity remains unchanged.

## Remaining signed target

The actual regular factor at \(\lambda=1\) and its whole fifth-root principal part now have an evaluated upper rate on a strongly unstable open transverse region. The corresponding complete coefficient contribution lies strictly below gravity. At the maximizing region, a finite improved cap is available but remains insufficient.

The remaining task is a signed amplitude or sufficiently sharp upper estimate for the maximizing-phase complete regular current, now also represented by the native inverse kernel (31), with every return and contact kept. The complementary transverse domain, other scalar roots, and polynomial completion still remain. No full benchmark upper cap, coefficient lower rate, original-index equality region, or counterexample is obtained in this batch.
