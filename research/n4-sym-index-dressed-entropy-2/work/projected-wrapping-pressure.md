# Local pressure of the projected wrapping edge

Date: 2026-10-28. Status: actual signed coefficient and Gaussian upper bound, using the pinned rank-uniform facet theorem at its recorded evidence status. The new derivation awaits independent review. The interior dressed-entropy equality remains unresolved.

The complete projected wrapping sum has a controlled macroscopic edge. At an interior target \(\alpha\), define its distance in the selected scalar direction from the two adjacent support facets by

\[
 d_1(\alpha)=\min\{\alpha_1,\alpha_1+\alpha_4\}>0.
\]

For every sufficiently small fixed \(\eta>0\), the entire projected band

\[
 k\ge N\sqrt{2(d_1(\alpha)-\eta)}
\]

has original coefficient-window upper rate \(O_\alpha(\sqrt\eta)\). This bound retains the sum of the band, every physical source, and the full \(SU(N)\) factor. Its full four-charge Gaussian upper pressure is \(O_\alpha(\sqrt\eta+\kappa^{-1/3})\), for sufficiently large fixed localization strength \(\kappa\). Thus a nonzero macroscopic edge can be omitted with a controlled error below the benchmark gravitational entropy. Sending \(\eta\) to zero after the stated rank and window limits preserves both original local rates.

The mechanism is an exact scalar convolution of complete physical indices. The kernel coupling wrapping number \(k\) to physical rank deficit \(d\) starts at

\[
 E(d,k)=\frac{d^2+k^2+|d-k|}{2}.
\]

It therefore transports the wrapping edge into a thin original coefficient strip next to a support facet, where the inherited full-index bound is uniform in gauge rank. This is an upper estimate on already-signed physical coefficients; no positive gauge replica or isolated partition amplitude is substituted.

## Input

The [entry](../ENTRY.md) was reread in full for this batch. The source and physical convention remain those of [the authoritative problem](../input/81-n4-sym-index-dressed-entropy.md) and the previous [assembly note](giant-graviton-assembly.md).

The exact projected expansion used below was derived there from the finite Hall–Littlewood formula and the [single-sum theorem of Huang](https://arxiv.org/html/2610.18452v1#S2). It is equivalent to the pinned Newton assembly, after the identically zero lengths greater than the original rank have been summed completely.

The only imported entropy estimate is the rank-independent absolute coefficient tube and its facet consequence in [normalized-pieri.md at fa83ee2](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/normalized-pieri.md). Its proof bounds the complete index norm uniformly over every gauge rank before the large-charge limit is taken. This uniformity, rather than a fixed-rank facet value, is required below. The elementary support cone and spin-exchange symmetry are the original coefficient symmetries recorded in the pinned [coefficient note](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/coefficient.md).

The companion [transform note](projected-wrapping-transform.md) gives a distinct constructive bound: inversion of the complete projected length moments on a legal scalar torus costs \(\exp[O(N\log N)]\), and the rank vector and Newton vector have equivalent cumulative scalar Gaussian norms at cost \(\exp[O(N)]\). Its cumulative localization is broader than the local estimate established here.

## Rank convolution

Let \(B_\ell=(e^{-G})\sum_{\ell(\lambda)=\ell}a_\lambda\) be the complete Newton kernel, and put \(K_\ell=(1-x)B_\ell\). The exact original rank series obeys

\[
 I_N=\sum_{\ell=0}^{N}\frac{K_\ell}{(x;x)_{N-\ell}},
 \qquad
 K(z):=\sum_{\ell\ge0}K_\ell z^\ell
 =(z;x)_\infty\sum_{r\ge0}I_rz^r.
 \tag{1}
\]

Here \(I_r\) is the specified physical \(SU(r)\) index for \(r\ge2\); the harmless algebraic conventions are \(I_0=(1-x)e^{-G}\) and \(I_1=1\).

The \(k\)-th projected wrapping term is

\[
 \widetilde{\mathcal G}_{N,k}
 =\frac{(-1)^k x^{k(k+1)/2}}
        {(x;x)_\infty(x;x)_k}
   \sum_{\ell=0}^{N}x^{k(N-\ell)}K_\ell.
 \tag{2}
\]

All regular-source modes and their \(SU(N)\) singlet factor are contained in the \(K_\ell\). Taking the rank generating series in (2) and using (1) proves the exact identity

\[
 \boxed{
 \widetilde{\mathcal G}_{N,k}
 =\sum_{r=0}^{N}Q_{N-r,k}(x)I_r,}
 \tag{3}
\]
\[
 Q_{d,k}(x)
 =\frac{(-1)^{d+k}x^{k(k+1)/2}}
        {(x;x)_\infty(x;x)_k}
   e_d\bigl(\{1,x,x^2,\ldots\}\setminus\{x^k\}\bigr).
 \tag{4}
\]

The elementary symmetric function \(e_d\) here is an ordinary scalar series. To obtain (4), take the coefficient of \(z^d\) in

\[
 \frac{(z;x)_\infty}{1-zx^k}
 =\prod_{\substack{j\ge0\\j\ne k}}(1-zx^j).
\]

The manipulations are formal in rank and in the original transverse grading. Each requested scalar coefficient receives only finitely many terms. No rank limit, scalar boundary value, or continued brane contour is used in this derivation.

## Exact transport degree

Every coefficient of \((-1)^{d+k}Q_{d,k}\) is nonnegative. The smallest exponent in its elementary symmetric factor is the sum of the \(d\) smallest nonnegative integers excluding \(k\):

\[
 \operatorname{val}_x
 e_d\bigl(\{1,x,x^2,\ldots\}\setminus\{x^k\}\bigr)
 =
 \begin{cases}
 d(d-1)/2,&k\ge d,\\
 d(d+1)/2-k,&k<d.
 \end{cases}
\]

Adding the prefactor in (4) gives

\[
 \boxed{
 \operatorname{val}_x Q_{d,k}
 =E(d,k):=\frac{d^2+k^2+|d-k|}{2},
 \qquad
 [x^{E(d,k)}]Q_{d,k}=(-1)^{d+k}.}
 \tag{5}
\]

In particular, at an original lattice charge \(a=(a_1,a_2,a_3,a_4)\), the contribution of physical rank \(r=N-d\) to (3) vanishes unless

\[
 \boxed{\qquad
 E(d,k)\le d_1(a):=\min\{a_1,a_1+a_4\}.
 \qquad}
 \tag{6}
\]

Indeed, a nonnegative scalar shift \(s\) leaves the other three charges fixed, while the source coefficient requires both \(a_1-s\ge0\) and \(a_1-s+a_4\ge0\). These are equivalent to \(s\le d_1(a)\). This also proves that each complete projected term retains the original support cone.

The earlier cutoff \(k(k+1)/2\le a_1\) therefore sharpens to

\[
 \frac{k(k+1)}2\le\min\{a_1,a_1+a_4\}.
 \tag{7}
\]

Equation (6) is stronger still: a macroscopic wrapping number and a macroscopic physical rank deficit share one quadratic scalar budget. This conclusion concerns the complete projected terms; it is not true for the unprojected continued brane sectors before their forbidden-length cancellation.

## Uniform scalar kernel bound

Let

\[
 P_3(A)=\sum_{j=0}^{A}[x^j](x;x)_\infty^{-3}.
\]

Since omitting one letter only decreases the coefficients of an elementary symmetric function,

\[
 e_d\bigl(\{1,x,x^2,\ldots\}\setminus\{x^k\}\bigr)
 \preceq \frac{x^{d(d-1)/2}}{(x;x)_d}.
\]

Here \(\preceq\) means coefficientwise domination by a nonnegative scalar series. Consequently, uniformly in every \(d,k\ge0\),

\[
 \boxed{
 \sum_{j=0}^{A}|[x^j]Q_{d,k}|
 \le P_3(A)
 \le (A+1)^3\exp\bigl(9\sqrt{A+1}\bigr).}
 \tag{8}
\]

The last estimate follows from the elementary partition bound \(p(j)\le e^{3\sqrt{j+1}}\) and convolution of three partition series. The precise constant is unimportant; the cost is \(\exp[O(N)]\) on \(A=O(N^2)\).

For any finite transverse set \(\mathcal T\), define

\[
 \|F\|_{A,\mathcal T}
 =\sum_{\substack{0\le a_1\le A\\
                   (a_2,a_3,a_4)\in\mathcal T}}
       |[x^{a_1}u^{a_2}v^{a_3}p^{a_4}]F|.
\]

Equations (3), (5), and (8) give the whole-sum bound

\[
 \left\|\sum_{k\in\mathcal K_N}
           \widetilde{\mathcal G}_{N,k}\right\|_{A,\mathcal T}
 \le P_3(A)
 \sum_{\substack{0\le d\le N,\ k\in\mathcal K_N\\E(d,k)\le A}}
       \|I_{N-d}\|_{A-E(d,k),\mathcal T}.
 \tag{9}
\]

Only \(O(N^2)\) pairs can occur when \(A=O(N^2)\). This bounds the signed sum of any complete wrapping selection by complete physical-index coefficient norms at explicitly shifted scalar degrees. Its use for the edge below is noncircular: the sampled indices lie in a different, thin facet strip where a uniform bound is already available.

## Imported facet estimate in uniform rank form

For every fixed \(L<\infty\), the pinned normalized-Pieri tube supplies a function

\[
 \Phi_L(\delta)
 =2\pi\sqrt{L\delta}
   +O_L\bigl(\delta\log(e/\delta)\bigr),
 \qquad \Phi_L(\delta)\longrightarrow0
 \quad(\delta\downarrow0),
 \tag{10}
\]

such that the complete absolute coefficient mass in a bounded strip of width \(\delta N^2\) next to any support facet has upper rate at most \(\Phi_L(\delta)\), uniformly over every physical gauge rank.

For clarity about uniformity, the proof first fixes admissible fugacity radii and obtains \(\sup_{r\ge2}\|I_r\|_{\mathrm{radii}}<\infty\). Cauchy coefficient weights then bound a strip of external charge scale \(N^2\); the constant is independent of \(r\). Only afterward are the radii optimized as a function of the fixed strip width \(\delta\). Thus \(r\) may vary with \(N\), and no comparison between distinct gauge ranks is assumed.

The spin exchange

\[
 (a_1,a_2,a_3,a_4)
 \longmapsto
 (a_1+a_4,a_2+a_4,a_3+a_4,-a_4)
 \tag{11}
\]

and permutation of the three electric coordinates transfer the same estimate to the two faces entering \(d_1\). A bounded target neighborhood requires only a fixed finite \(L\). Splitting according to the sign of \(a_4\), if necessary, changes no exponential rate.

## Wrapping-edge theorem

Fix \(\alpha\in\mathscr D\), put \(D=d_1(\alpha)>0\), and choose

\[
 0<\eta<\min\{D/2,1/8\},\qquad
 K_N(\eta)=
 \left\lceil N\sqrt{2(D-\eta)}\right\rceil.
\]

Define the complete edge array and its complement by

\[
 \mathcal E_{N,\eta}
 =\sum_{k\ge K_N(\eta)}
       \widetilde{\mathcal G}_{N,k},
 \qquad
 \mathcal C_{N,\eta}=I_N-\mathcal E_{N,\eta}.
 \tag{12}
\]

The first sum is locally finite in every original coefficient. It is defined before any absolute value or rank limit.

Take an original window of radius \(\epsilon\) around \(\alpha\). For a term in that window, (5)–(6) give

\[
 \frac{d_1(a)-s}{N^2}
 \le\eta+2\epsilon,
 \qquad
 \frac{(N-r)^2}{2N^2}
 \le\eta+2\epsilon,
 \tag{13}
\]

where \(s\) is the scalar convolution shift and \(r\) the sampled physical rank. Thus every source coefficient belongs to a bounded strip of width \((\eta+2\epsilon)N^2\) next to one of the two support facets. Also \(r\ge(1-\sqrt{2\eta+4\epsilon})N\), so only physical ranks occur for large \(N\).

The scalar kernel costs \(\exp[O_\alpha(N)]\), the pairs \((r,k)\) are polynomially many, and the transverse support stays in a fixed bounded set. Applying (10) before taking either limit proves

\[
 \boxed{
 \lim_{\epsilon\downarrow0}\limsup_{N\to\infty}
 \frac1{N^2}
 \log\left(
 1+\sum_{a\in W_{N,\epsilon}(\alpha)}
 |[\mathbf x^a]\mathcal E_{N,\eta}|
 \right)
 \le\Phi_L(\eta)=O_\alpha(\sqrt\eta).}
 \tag{14}
\]

This is uniform through all integer \(N\). No favorable subsequence, phase of an individual coefficient, or positivity of the physical source is used.

Let \(s_\pm^{\mathcal C,\eta}(\alpha)\) be the original lower and upper window rates for \(\mathcal C_{N,\eta}\), with the same added one. The two triangle inequalities now imply

\[
 \boxed{
 |s_\pm^{\mathcal C,\eta}(\alpha)-s_\pm(\alpha)|
 \le\Phi_L(\eta),
 \qquad
 \lim_{\eta\downarrow0}s_\pm^{\mathcal C,\eta}(\alpha)
 =s_\pm(\alpha).}
 \tag{15}
\]

More sharply, either rate, clipped below \(\Phi_L(\eta)\), is unchanged by the edge deletion. At the benchmark \(\alpha_*=(5,3,3,0)\), choose any sufficiently small fixed \(\eta\) with \(\Phi_L(\eta)<\pi\sqrt{15}/2\). Then the original entropy assertion there is equivalent to the same assertion for the complementary projected sum with \(k<K_N(\eta)\). No numerical choice of \(\eta\) is required for this strict existence statement.

## Complete four-charge Gaussian bound

The edge array also has a global exponential coefficient bound, needed to control the entire Gaussian tail. At fixed strict physical radii, the original integral bounds every \(I_r\), \(r\le N\), by \(e^{C N^2}\). Cauchy extraction and (8), summed over at most \(O(N\sqrt{a_1+1})\) pairs, consequently give constants \(C_0,C_1\) independent of \(\eta,N,a\) such that

\[
 |[\mathbf x^a]\mathcal E_{N,\eta}|
 \le \exp\{C_0N^2+C_1(1+|a|_1)\}
 \tag{16}
\]

on the original support cone. The algebraic ranks zero and one satisfy the same estimate directly if they occur outside the local corridor. This is only a tail bound.

Therefore the finite-cover argument in [four-charge-localization.md](four-charge-localization.md) applies to this array as well. Its upper Gaussian pressure is the quadratic sup-convolution of its local upper rate:

\[
 g_{\kappa,\eta}^{\mathcal E,+}(\alpha)
 =
 \sup_{\beta\in\mathbb R^4}
 \{s_{\eta}^{\mathcal E,+}(\beta)
           -\kappa|\beta-\alpha|_2^2\}.
 \tag{17}
\]

Here the edge cutoff remains the one fixed by \(\alpha,\eta\) in (12); it is not redefined when \(\beta\) varies.

On a sufficiently small fixed neighborhood of \(\alpha\), the same transport proof gives

\[
 s_{\eta}^{\mathcal E,+}(\beta)
 \le C_\alpha
       \sqrt{\eta+\sqrt2|\beta-\alpha|_2}.
 \tag{18}
\]

The Lipschitz constant \(\sqrt2\) comes from \(d_1(\beta)=\min(\beta_1,\beta_1+\beta_4)\). Choose the neighborhood and \(\eta\) small enough for the uniform facet modulus in (10). Outside it, (16) and a sufficiently large \(\kappa\) make the right side of (17) negative.

For the remaining points, use

\[
 \sqrt{\eta+\sqrt2 z}
 \le\sqrt\eta+2^{1/4}\sqrt z,
 \qquad
 \sup_{z\ge0}\{az^{1/2}-\kappa z^2\}
 =\frac{3a^{4/3}}{4^{4/3}\kappa^{1/3}}.
\]

Equations (17)–(18) prove the complete norm estimate

\[
 \boxed{
 g_{\kappa,\eta}^{\mathcal E,+}(\alpha)
 \le
 C_\alpha\sqrt\eta+
 \frac{3(C_\alpha2^{1/4})^{4/3}}
      {4^{4/3}\kappa^{1/3}}}
 \tag{19}
\]

for all sufficiently large fixed \(\kappa\). This includes every charge in the Gaussian sum. Both the original rank limit and the source sum are completed before \(\eta\downarrow0\) or \(\kappa\to\infty\).

The Gaussian triangle inequality transfers (19) to a comparison between the full and complementary projected pressures. It does not supply the missing lower pressure of the complement.

## Relation to the fifth-root trace

The transport kernel (4) is an identity in the original scalar series, so (14) and (19) hold independently of any scalar root or flavor phase. They can be used to remove the complete wrapping edge before analyzing the surviving macroscopic Newton trace, including the fifth-root shape filtration in [fifth-root-trace.md](fifth-root-trace.md).

No termwise principal-part projection at the fifth root is used here. The individual kernel in (4) contains \((x;x)_\infty^{-1}\), whose root behavior is different from the finite scalar denominator of the fully assembled index. Nor does a small complete coefficient array imply a small phase-restricted contribution after a sharp angular cutoff. A future combination with a particular fifth-root contour must keep this exact subtraction inside that contour or separately control the restricted convolution.

The unresolved region is the interior of the projected wrapping interval, coupled to complete macroscopic Newton lengths and extensive source orders. Equations (14)–(19) provide a genuine error estimate for one part of that sum. They do not evaluate its remaining pressure, select a dominant shape, or prove a coefficient lower bound.

No numerical experiment, saddle fit, independent-review run, old certificate rerun, or commit was performed.
