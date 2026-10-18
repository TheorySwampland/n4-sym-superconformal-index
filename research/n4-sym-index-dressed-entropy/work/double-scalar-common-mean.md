# Double scalar common mean

Date: 2026-10-18. The deficit-two broad identity can be integrated on one common chart of the original roots. Its mean is taken before exposing any marked root or complex attached box. The resulting real affine trace has coefficient $\kappa=1$, with an explicit coarea factor. Combining this chart with the broad-current estimates and the boundary-light estimate gives suppression of the complete deficit-two compact contribution for $B_N=1$. The sparse and diffuse complement is not closed here. This new synthesis awaits review.

The pointwise current identity is [double-scalar-deficit-two-cycle.md, equation (11)](double-scalar-deficit-two-cycle.md). The distinct marked retained-mean construction in [double-scalar-retained-mean.md](double-scalar-retained-mean.md) is unchanged; its chart and its $\sqrt n$ measure must not be substituted for the chart below.

## Common original-root chart

Put $r=N-2$, choose $I=[-L,L]$ with $0<L<1/4$, and define

$$
T_0^{(r)}=\left\{\xi\in I^r:\sum_{i=1}^r\xi_i=0\right\},
\qquad
c\in\mathbb R/\mathbb Z,\quad \xi\in T_0^{(r)},\quad
v_i=e^{2\pi i(c+\xi_i)}.
\tag{1}
$$

This is a chart of the $r$ original roots. Its indicator $\chi_{\mathrm{com}}(V)$ is symmetric in those roots and independent of scalar color, auxiliary labels, and scalar regulators. It multiplies the entire pointwise identity

$$
\mathscr A_{2\mid r}
=c_{\mathrm{sc}}^2\left(\frac12B_{11}+B_{12}-J_-+E_{--}\right),
\qquad
c_{\mathrm{sc}}=\frac{1-tu}{(1-t)(1-u)},
\tag{2}
$$

before its four terms are estimated. It is not promoted to a symmetric insertion in the full root-and-auxiliary alphabet. Each side of (2) has the same original-root chart and the same inherited pole prescription. The complementary term with $1-\chi_{\mathrm{com}}$ remains in the full torus integral.

The map (1) is injective. For two representations, equality of the roots gives integers $k_i=c'-c+\xi_i'-\xi_i$. Their pairwise differences have absolute value at most $4L<1$, so all $k_i$ coincide. The two trace-zero conditions give $c'-c\in\mathbb Z$ and then $\xi'=\xi$. Thus there is no rank-dependent covering multiplicity.

All broad auxiliary fibers rotate with the same mean: $\Gamma_\alpha(c)=e^{2\pi ic}\Gamma_\alpha(0)$. The full ratio-dependent source and the auxiliary logarithmic measures are then independent of $c$, so its integral is exactly one. The possibly complex offsets of attached boxes occur only in that source and in its exact scalar kernel. They are not included in the real mean or trace in (1).

## Coarea and mark

With Euclidean Hausdorff measure on the real trace hyperplane, the original-root measure is

$$
d^ry=\sqrt r\,dc\,dH_{r-1}(\xi)
=r\,dc\,\delta\!\left(\sum_i\xi_i\right)d^r\xi.
\tag{3}
$$

Here $d\mu(v_i)=dv_i/(2\pi iv_i)=dy_i$, so no additional $2\pi$ factor occurs. The first Jacobian follows by separating the common direction $(1,\ldots,1)$, of length $\sqrt r$, from its orthogonal trace hyperplane. The second equality uses $\delta(\sum_i\xi_i)d^r\xi=dH_{r-1}/\sqrt r$.

Expose $q$ distinct original-root marks $a_1,\ldots,a_q$ and let $n=r-q\ge1$ roots remain in the analytic core. Their exact domain and measure are

$$
\xi_i,a_\ell\in I,\qquad
\sum_{i=1}^n\xi_i+\sum_{\ell=1}^qa_\ell=0,
\qquad
d^ry=\frac r{\sqrt n}\,dc\,d^qa\,dH_{n-1}(\xi).
\tag{4}
$$

The Hausdorff measure in (4) is on the displayed affine trace section. Equivalently the measure is $r\,dc\,d^qa\,d^n\xi\,\delta(\sum\xi+\sum a)$. Thus one mark has the real Fourier trace $\sum\xi+a=0$, with $\kappa=1$; two marks have coefficients $(1,1)$. All product intervals remain $I$. No unmarked-mean recentering, moving endpoint, or complex attached-box contribution is introduced into the trace.

For $\xi=-is_{\mathrm{phys}}x$ and $a_\ell=-is_{\mathrm{phys}}a_{h,\ell}$, the transported holomorphic measure gains $(-is_{\mathrm{phys}})^{r-1}$. The trace becomes $\sum x+\sum a_h=0$. This is a transport of the signed volume form and chain, not a replacement of its factor by $|s_{\mathrm{phys}}|^{r-1}$ or an identification with a different real contour.

An ordered sum over $q$ distinct marked labels cancels the original Weyl factor as

$$
\frac{(r)_q}{r!}=\frac1{(r-q)!}=\frac1{n!}.
\tag{5}
$$

An unordered set of $q$ indistinguishable marks instead gives $1/(q!n!)$. Existing auxiliary factors, such as $1/2$ in $B_{11}$, are retained separately. A repeated mark is one marked root, not two distinct labels. For the inverse triple, $q=1$, $N=n+3$, and

$$
c_{\mathrm{sc}}^N C_{3,s}
=c_{\mathrm{sc}}^n A_{3,s},\qquad
A_{3,s}=c_{\mathrm{sc}}^3C_{3,s}.
\tag{6}
$$

Its affine-core coefficient therefore contains $r/(\sqrt n\,n!)$, rather than $\sqrt n/n!$. The physical $SU(N)$ expression divides the complete $U$ functional by the same exact abelian factor $c_{\mathrm{sc}}e^{S_0}$ used in [double-scalar-one-current.md](double-scalar-one-current.md). No separate light contact is appended.

## Boundary-light interface

Use $F=e^{R_N}$ and $B_N=1$. Fix a finite-temperature phase neighborhood with

$$
\operatorname{Re}\Delta_s=\frac13+O(\beta),\qquad
|1-s^3|\ge c_0\beta,\qquad s=t,u,
\tag{7}
$$

and the positive angular-period and nome-layer margins of [squashed-boundary-light.md](squashed-boundary-light.md). The scalar radial regulators approach zero from the prescribed exterior side. Both colors are kept in their global divided difference; separate divergent color residues are not estimated.

On the diagonal physical geometry, the return displacement and its physical scale are

$$
c_{\mathrm{ret}}=1-3d=\frac{3-v}{2v},\qquad
\rho_{\mathrm{phys}}=|\sigma|=\frac{3-v}{2v\sqrt{v+1}},\qquad
\frac{c_{\mathrm{ret}}}{\rho_{\mathrm{phys}}}=\sqrt{v+1}\in(\sqrt2,2).
\tag{8}
$$

The raw core coordinate and the marked coordinate in the Fourier representation of (4) range independently over the same real interval before the trace is reconstructed. Explicitly, the real parameters $u_i=\xi_i/\rho_{\mathrm{phys}}$ and $b=a/\rho_{\mathrm{phys}}$ obey $\sum_i u_i+b=0$, so their Fourier phase is $e^{2\pi i\ell(\sum_i u_i+b)}$ with real $\ell$. Their common interval has length $2L/\rho_{\mathrm{phys}}$. Equation (8) keeps the return divisor a fixed scaled distance from the corner values $0,\pm2L/\rho_{\mathrm{phys}}$ for small temperature. The boundary-light rectangular theorem therefore applies with the real phase coefficient $\kappa=1$. Its pole normal $(1,-1)$ and trace normal $(1,1)$ are independent. It integrates the raw Cauchy moment jointly with the marked root and retains every endpoint curtain; it does not bound the outgoing pole by its absolute value.

The one-sided scalar regulator does not change the real chart or its Fourier trace. This avoids the invalid Fourier phase obtained by imposing a trace on the complex inverse-box alphabet. The phase neighborhood in (7) has width $O(\beta)$ in unscaled electric phases when a uniform scaled return margin is required.

## Affine scalar and compact estimate

For the inverse triple of color $s$, put $d_s=\operatorname{Re}\Delta_s$ and distinguish the real comparison representatives from the actual complex representatives:

$$
D^0=(a,\ a-d_s,\ a+1-2d_s),\qquad
\widehat D=(a,\ a-\Delta_s,\ a+1-2\Delta_s).
\tag{9}
$$

If $L<1/12$ and the temperature is small, two real representatives remain near $\pm1/3$, so $Q^0=\sum_e(D_e^0)^2\ge q_0>0$. Set $\widehat Q=\sum_e\widehat D_e^2$, $\widehat U=\sum_e\widehat D_e$, and $r_e=\varepsilon_e\widehat D_e$, where $\varepsilon_e=\operatorname{sign}D_e^0$ and the heavy labels are fixed on each real chamber. Let $P=\sigma\tau=s_{\mathrm{phys}}^2$, $x=i\xi/s_{\mathrm{phys}}$, and $T=-ia/s_{\mathrm{phys}}$. Then $\sum x=T$ and $is_{\mathrm{phys}}T=a$. With the heavy set $\mathscr H$ and branch polynomial $j_i$ of [squashed-light-interface.md](squashed-light-interface.md), its exact affine identity (27) becomes

$$
E_{\mathrm{aff}}
=\frac{\pi i}{P}\bigl[N\widehat Q-(\widehat U-a)^2\bigr]
+n\sum_{(e,i)\in\mathscr H}j_i(r_e)
-\frac{2\pi ia}{P}
\sum_{(e,i)\in\mathscr H}\varepsilon_e
\left(r_e+\frac{\sigma+\tau}{2}-\Delta_i\right).
\tag{10}
$$

All terms added to its centered counterpart have size $O(\beta^{-2})$: there are three external representatives, $a$ and their heavy branch data are bounded, and $|P|\asymp\beta^2$. At zero scalar regulator, $\widehat D=D^0$ and the heavy coercivity in squashed-light-interface.md (28)–(29) applies, using [squashed-global.md](squashed-global.md) (13)–(14). Continuation by scalar radial logs of size $\delta\ll\beta$ changes the real polynomial action by $O(N\delta/\beta^2)$, within $CN/\beta$. Consequently

$$
\operatorname{Re}E_{\mathrm{aff}}
\le-\frac{cN}{\beta^2}+\frac{CN}{\beta}+\frac C{\beta^2}.
\tag{11}
$$

The modular light conversion on this affine section is exactly $\mathcal L_n e^{\pi iS_\varepsilon T}$ times the bare-gamma integral; conversion back supplies its inverse. Both contacts cancel, including the affine factor, by squashed-light-interface.md (26). They are not charged again in (11).

The analytic light and vector numerator costs are $CNL_1^2/\beta^2+CN/\beta+CN$, with a fixed number of light factors and $L<L_1$ the fixed broad phase halfwidth. The boundary-light theorem supplies the same cost for the outgoing factor through the joint raw moment, uniformly at color confluence. The fixed external activity, external pair, affine pure-core scalar, and finite derivatives cost at most $C/\beta^2+C\log(N/\beta)$. These are the scalar and source estimates proved for the physical block in double-scalar-retained-mean.md (18)–(21), with the centered scalar replaced by (10), and with the real trace coefficient changed from zero to one as justified above. The exact signed rank-$n$ core remains inside the finite-matrix estimate.

The other three terms of (2) use the same original-root chart. The broad $B_{11}$ and $B_{12}$ products have separated auxiliary boundaries and at most six light flavors; the fixed-margin argument of double-scalar-one-current.md applies to these two external labels with their pair interaction retained. Their source and scalar margins are those of [double-scalar-broad-contour.md](double-scalar-broad-contour.md) and double-scalar-deficit-two-cycle.md. For $J_-$, the exact strict-inner-contour identity and compact estimate are [double-scalar-inverse-current.md, equations (8) and (13)](double-scalar-inverse-current.md). No rank-$r$ total variation is used for any of these terms.

Consequently, with $\mathcal M_N=\exp[(N^2-1)\mathcal F]$ and $\mathcal F=-\pi i\Delta_1\Delta_2\Delta_3/(\sigma\tau)$, the complete common-chart deficit-two contribution satisfies

$$
\boxed{
\begin{aligned}
\log\left|\frac{I^{SU}_{N,D=2,\mathrm{com}}}{\mathcal M_N}\right|
\le{}&-\frac{cN}{\beta^2}+\frac{CNL_1^2}{\beta^2}
+\frac{CN}{\beta}+CN\left(1+\log\frac1\beta\right)\\
&+\frac C{\beta^2}+C\log\frac N\beta.
\end{aligned}}
\tag{12}
$$

First choose the fixed width $L_1$ small, next choose the fixed temperature small, and finally take $N$ large. The right side is then at most $-c'N/\beta^2$. The conclusion is for $B_N=1$ on the common compact chart. It is not a bound for its torus complement or for an arbitrary analytic cutoff.

One may retain a one-sided polynomial regulator $\delta_N=\delta_*N^{-2}$, with $\delta_*\ll\beta$ at the fixed temperature. All four terms are formed with that same prescription. Fixed-degree activity and color-derivative factors contribute only rank polynomials; the joint Cauchy estimate is uniform in its pole regulator. For a scalar logarithmic derivative, the regular coefficients obey $\sum_m|\partial g_m|/m\le C/\beta^2$, by the exponential bound and $|1-p^m|,|1-q^m|\gtrsim\min(\beta m,1)$. Changing the full regular source by $O(\delta_N)$ therefore costs $O(N^2\delta_N/\beta^2)=O(\beta^{-2})$, consistent with (12). This does not authorize estimating a product of $N$ outgoing denominators by $\delta_N^{-N}$.

## Sparse cover interface

An exact complement decomposition can start with the all-$r$ mean-conditioned cover of [clump-decomposition.md](clump-decomposition.md), before any marks are selected. A cover term has $h$ external original roots $Y$, $m=r-h$ original roots in the common interval $J$, and their original cover-core mean $\widetilde c$. Its occupancy and mean predicates depend only on $(\widetilde c,Y)$; an intermediate arc has mean $(m\widetilde c+T_j)/(m+b_j)$, where $b_j,T_j$ are its external count and sum.

Expose $q$ core marks and $p$ external marks, with distinct ordered labels, and put $n=m-q\ge1$. Without recentering, the exact measure and coefficient are

$$
\frac{m}{\sqrt n}\,d\widetilde c\,d^qa\,dH_{n-1}(\xi)\,d^hY,
\qquad
\xi_i,a_\ell\in J-\widetilde c,\quad \sum\xi+\sum a=0,
\qquad
\frac{\binom rh(m)_q(h)_p}{r!}
=\frac1{n!(h-p)!}.
\tag{13}
$$

External marks are already among $Y$ and do not enter this core trace. Ordered assignments of two distinct mark roles to the core and exterior remain separate unless their integrands agree. In particular, the same cover flags and original-root geometry are kept across $B$, $J$, and $E$.

For the cover widths $\delta_2,\kappa$ chosen so that $2\delta_2+\kappa/2<L$, use nearest-to-$\widetilde c$ representatives of all external roots and set

$$
c_{\mathrm{all}}=\widetilde c+\frac1r\sum_{e=1}^h(Y_e-\widetilde c).
\tag{14}
$$

Since $|c_{\mathrm{all}}-\widetilde c|\le\kappa/2$ and every cover-core root lies within $2\delta_2$ of $\widetilde c$, the common-chart indicator is exactly the external-only condition

$$
\chi_{\mathrm{com}}
=\prod_{e=1}^h\mathbf1_{\{|Y_e-c_{\mathrm{all}}|\le L\}}.
\tag{15}
$$

For the reverse implication, if the common chart holds, align its short lift with the $J$-core lift. Every external chart representative is then within $2L<1/2$ of $\widetilde c$, hence is its nearest representative, and (14) is its actual original-root mean. Thus no additional predicate or clipping is introduced on the remaining core.

The fixed-grid outer $\widetilde c$ integral is retained; it cannot be replaced termwise by one. The diffuse set is an actual subset of the original real torus. These facts provide an exact geometric interface, not a new estimate of its complex attached-box densities. Its sparse and diffuse analysis remains separate. Any further contour movement must retain its endpoint currents and every outgoing merger; merging the three-box axis block with a singleton creates deficit three and is not absorbed into the compact deficit-two statement (12).
