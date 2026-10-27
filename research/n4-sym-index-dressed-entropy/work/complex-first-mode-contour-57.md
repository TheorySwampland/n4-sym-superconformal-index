# Complex first-mode contour and saddle

Date: 2026-10-27. Batch 57. The full exploration entry and current batch-56 report summary were read. This note studies the pure model \(Z_N(f)=\mathbb E_{\mathrm{Haar}}\exp(f|\operatorname{Tr}U|^2)\). It gives an exact Toeplitz integral, an exponentially small explicit truncation error at every rank, the formal complex saddle action, and a rigorous obstruction to improving the real-part bound with an absolute Toeplitz envelope. A local complex Toeplitz estimate is also available. No global zero-pressure region with \(\operatorname{Re}f>1\) is proved here, and no numerical worker or old certificate was run.

## Exact Hubbard–Stratonovich transform

Let \(T=\operatorname{Tr}U\), with probability Haar measure on \(U(N)\), and define

\[
 D_N(g)=\mathbb E\exp\!\left[\frac{Ng}{2}(T+\bar T)\right]
       =\det[I_{j-k}(Ng)]_{j,k=0}^{N-1}.
 \tag{1}
\]

The determinant identity follows from the Weyl formula and Andréief's identity, since the symbol is \(\exp[(Ng/2)(z+z^{-1})]\). Both \(D_N\) and \(Z_N\) are entire, and \(D_N\) is even. Common phase invariance gives \(D_N(g)=\mathbb E I_0(Ng|T|)\). Thus, for every \(f\ne0\),

\[
 \boxed{\displaystyle
 Z_N(f)=\frac{N^2}{2f}\int_{\Gamma_\phi}
       g\,e^{-N^2g^2/(4f)}D_N(g)\,dg,
 \qquad
 \Gamma_\phi=e^{i\phi}[0,\infty),\quad
 \operatorname{Re}\frac{e^{2i\phi}}f>0.
 }
 \tag{2}
\]

For \(\operatorname{Re}f>0\), this is the radial form of

\[
 e^{f|T|^2}=\frac1{\pi f}\int_{\mathbb C}
 e^{-|z|^2/f+zT+\bar z\bar T}\,d^2z.
 \tag{3}
\]

For all allowed rays, expanding the Bessel function in (2) and integrating its powers proves the same identity directly. Absolute convergence follows from \(|D_N(g)|\le e^{N^2|\operatorname{Re}g|}\). Consequently a permitted contour deformation concerns an entire integrand; zeros of \(D_N\) are not poles that forbid deformation. They become relevant when a logarithmic large-rank action is used.

The Haar expectations on \(SU(N)\) and \(U(N)\) agree for \(Z_N\), because its insertion is invariant under common phase rotation. No physical singlet-removal scalar is included in this pure-model definition.

## Exact finite-rank truncation

For \(f=a+ib\) with \(a>0\), choose \(g=fx\) in (2):

\[
 \boxed{\displaystyle
 Z_N(f)=\frac{N^2f}{2}\int_0^\infty
 x\,e^{-N^2fx^2/4}D_N(fx)\,dx.
 }
 \tag{4}
\]

This choice is valid even for \(a>1\). On \(x\ge0\),

\[
 |D_N(fx)|\le D_N(ax)\le e^{N^2ax}.
 \tag{5}
\]

For every \(L>4\), the omitted tail has the complete explicit bound

\[
 \boxed{\displaystyle
 \left|Z_N(f)-\frac{N^2f}{2}\int_0^L
 x\,e^{-N^2fx^2/4}D_N(fx)\,dx\right|
 \le
 \frac{|f|}{a}\frac{L}{L-2}
 e^{-N^2aL(L-4)/4}.
 }
 \tag{6}
\]

Indeed, \(x\le[L/(L-2)](x-2)\) for \(x\ge L\), and

\[
 \int_L^\infty (x-2)e^{-N^2a(x^2/4-x)}\,dx
 =\frac2{N^2a}e^{-N^2aL(L-4)/4}.
 \tag{7}
\]

Equations (4)--(6) give a rigorous finite-rank route: enclose a compact signed determinant integral and add one explicit tail. The determinant and the compact integral must retain their complex phases. A finite-rank enclosure does not by itself prove a large-rank pressure.

## Formal complex saddle

The real Gross–Witten pressure, already used in [the solved first-moment problem](gauge-projected-majorant-34.md), is

\[
 G(g)=
 \begin{cases}
 g^2/4,&0\le g\le1,\\
 g-\tfrac12\log g-\tfrac34,&g\ge1.
 \end{cases}
 \tag{8}
\]

Continuing a selected one-cut branch gives the candidate action
\(\Phi_f(g)=-g^2/(4f)+G(g)\). The ungapped branch has only the endpoint saddle \(g=0\) for \(f\ne1\), with zero quadratic pressure and the local Gaussian contribution \(1/(1-f)\). This contribution requires an admissible local direction; it is not yet a decomposition of (2).

On the continued gapped branch the stationary equation and action simplify exactly:

\[
 g^2-2fg+f=0,\qquad
 g_\pm=f\pm\sqrt{f(f-1)},\qquad
 \boxed{\displaystyle S_\pm(f)=\Phi_f(g_\pm)
 =\frac{g_\pm-1-\log g_\pm}{2}.}
 \tag{9}
\]

The square root and logarithm for \(g_+\) are continued from real \(f>1\), where \(g_+>1\). On that real interval the original positive integral selects \(g_+\); \(g_-\in(1/2,1)\) does not belong to the real gapped branch. A global complex rejection of \(g_-\), or of other matrix saddles, does not follow from this real statement.

The saddle curvature is \(\Phi_f''(g_\pm)=(1-g_\pm)/g_\pm^2\), and
\(S_+'(f)=g_+^2/(4f^2)\). The candidate anti-Stokes equation is \(\operatorname{Re}S_+=0\). A useful exact parametrization of its continuation from \(f=1\) is

\[
 g=x+iy,\quad x\ge1,\quad
 y=\pm\sqrt{e^{2x-2}-x^2},\qquad
 f=\frac{g^2}{2g-1}.
 \tag{10}
\]

Near \(f=1\), on this branch,

\[
 S_+(f)=\frac{f-1}{4}+\frac{(f-1)^{3/2}}3
       +O((f-1)^2).
 \tag{11}
\]

Thus its candidate boundary satisfies
\(\operatorname{Re}f-1\sim[4/(3\sqrt2)]|\operatorname{Im}f|^{3/2}\), illustrating why the sign of \(\operatorname{Re}(f-1)\) alone need not locate a signed transition.

This truncated model and the same saddle action appear in [Copetti–Grassi–Komargodski–Tizzano, Delayed deconfinement and the Hawking–Page transition, §3](https://arxiv.org/abs/2008.04950). That analysis identifies a possible delayed transition but explicitly lacks a complete complex saddle and thimble enumeration. Its one-cut consistency diagnostic is

\[
 \operatorname{Re}A_{\rm s}(g)>0,\qquad
 A_{\rm s}(g)=2\sqrt{g(g-1)}-\operatorname{arcosh}(2g-1),
 \tag{12}
\]

with branches continued from \(g>1\). This diagnostic does not replace original-contour incidence.

To turn (9) into a theorem about (2), one needs a uniform complex asymptotic for the actual determinant on the deformed contour, the relevant matrix-phase selection, and the endpoint and saddle incidence of that contour. Positive real action only matters for a saddle with nonzero incidence. A claimed zero-pressure region must exclude every contributing saddle with positive real action and bound the remaining contour. A claimed lower pressure additionally needs a nonzero leading coefficient and control of cancellation between equal-rate contributions.

## Obstruction for every absolute-envelope path

For \(f=a+ib\), \(a>0\), and \(g=x+iy\), the real-source modulus bound in (5) gives the large-rank envelope

\[
 \begin{split}
 \mathcal E_f(x,y)
 &=G(|x|)-\operatorname{Re}\frac{(x+iy)^2}{4f}\\
 &=G(|x|)-\frac{x^2}{4a}
   +\frac{a}{4|f|^2}\left(y-\frac ba x\right)^2.
 \end{split}
 \tag{13}
\]

An admissible contour from zero to an infinite Gaussian decay sector must have unbounded positive or negative real part. It therefore crosses every \(x\ge0\), or every \(x\le0\). Equation (13) proves the minimax obstruction

\[
 \boxed{\displaystyle
 \inf_{\Gamma}\sup_{g\in\Gamma}\mathcal E_f(g)
 =\sup_{x\ge0}\left(G(x)-\frac{x^2}{4a}\right)
 =P_1(a).
 }
 \tag{14}
\]

The lower bound follows by crossing each real coordinate. The ray \(y=(b/a)x\), which is precisely \(g=fx\) up to real rescaling, attains equality and has an allowed decay direction. The known positive first-mode pressure is

\[
 P_1(a)=
 \begin{cases}
 0,&0<a\le1,\\
 \tfrac12(g_a-1-\log g_a),&
 a>1,\quad g_a=a+\sqrt{a(a-1)}.
 \end{cases}
 \tag{15}
\]

For \(a>1\) this is strictly positive. Thus even a curved Hubbard–Stratonovich path cannot improve the leading real-part bound if the only determinant input is \(|D_N(x+iy)|\le D_N(x)\). This obstruction includes the nonlinear Gross–Witten rate, not merely its Gaussian approximation. An improvement requires cancellation within the actual complex determinant.

## Two exact signed interfaces

Character orthogonality gives

\[
 Z_N(f)=\sum_{k\ge0} f^k p_{N,k},\qquad
 p_{N,k}=\frac1{k!}
 \sum_{\substack{\lambda\vdash k\\\ell(\lambda)\le N}}
 (\dim\lambda)^2.
 \tag{16}
\]

Under Plancherel growth, \(p_{N,k}\) is the probability that the first appearance time \(\tau_N\) of \(N+1\) rows exceeds \(k\). Therefore

\[
 \boxed{(1-f)Z_N(f)=1-\mathbb E f^{\tau_N}.}
 \tag{17}
\]

This identity is entire: \(p_{N,k}\le N^{2k}/k!\) controls the series and its boundary differences. In particular \(Z_N(1)=\mathbb E\tau_N\). The complex growth problem is equivalently a signed probability-generating-function problem; taking absolute values in (17) only introduces \(|f|\) and does not prove an enlarged zero-pressure region.

A local bound that does retain Toeplitz cancellation follows from the [Borodin–Okounkov Fredholm identity](https://arxiv.org/abs/math/9907165). In the normalization (1),

\[
 e^{-N^2g^2/4}D_N(g)=\det(I-K),\qquad
 K_{ij}=\sum_{\ell\ge1}J_{i+\ell}(Ng)J_{j+\ell}(Ng),
 \quad i,j\ge N.
 \tag{18}
\]

For \(r>1\), set

\[
 A_r(g)=\sqrt{(\operatorname{Re}g)^2(r-r^{-1})^2
                   +(\operatorname{Im}g)^2(r+r^{-1})^2}.
 \tag{19}
\]

Cauchy's bound on the generating function
\(\exp[(Ng/2)(z-z^{-1})]\) gives
\(|J_k(Ng)|\le r^{-k}e^{NA_r(g)/2}\). Factoring \(K=HH^{\mathsf T}\) then yields

\[
 \|K\|_1\le\sum_{k>N}(k-N)|J_k(Ng)|^2
 \le\frac{r^2}{(r^2-1)^2}e^{N(A_r(g)-2\log r)}.
 \tag{20}
\]

Consequently,

\[
 \boxed{\displaystyle
 \left|e^{-N^2g^2/4}D_N(g)-1\right|
 \le
 \exp\!\left[
 \frac{r^2}{(r^2-1)^2}e^{N(A_r(g)-2\log r)}
 \right]-1.
 }
 \tag{21}
\]

This certifies the weak-source asymptotic on every compact set with \(A_r(g)<2\log r\), including genuinely complex \(g\). It does not cover the full contour needed in (2). In particular \(r-r^{-1}>2\log r\) for \(r>1\), so this condition cannot include \(|\operatorname{Re}g|\ge1\).

## Physical scope

At the new scale, the physical first coefficient is

\[
 f_1=1-\frac{\prod_{j=1}^3(1-x_j)}{(1-p)(1-q)},\quad
 p=e^{-1/17+i\alpha},\quad x_j=e^{-1+i\beta_j},\quad
 q=x_1x_2x_3/p.
 \tag{22}
\]

Substitution of this image into (9) is a diagnostic for the pure model. The full physical index retains the higher-mode bath and its singlet-removal scalar. The [uniform stable-bath theorem](one-nome-phase-torus-stable-bath-56.md) controls that bath before unstable weighting; it does not identify the conditional bath with a constant on macroscopic first-trace configurations. Therefore even a future pure-model zero-pressure theorem would require a separate transfer estimate for the complete physical index.

The established new operational result is the exact finite-rank compact-integral bound (6), supplemented by the local signed determinant estimate (21). The global complex contour incidence and an enlarged zero-pressure region remain open.
