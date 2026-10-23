# Complete force residual at the continued one-cut reference

Date: 2026-10-23. This note certifies an infinite-dimensional analytic residual at the moderate complex source used in [the continuation calculation](finite-beta-one-cut-continuation-33.md). The reference is an exact finite polynomial with decimal-rational coefficients. The certificate retains the complete pair kernel, including its nearby Cauchy poles and every product tail.

The result is

\[
 \boxed{\quad \sum_{j\ge0}|r_j|(6/5)^{2j}<1.318\times10^{-6}.\quad}
 \tag{1}
\]

Here \(r_j\) are the odd Chebyshev coefficients of the force residual multiplied by \(b/2\), as defined below. This is a residual certificate, not a proof that an exact equilibrium lies nearby. In particular, a small fixed residual cannot be used in the exact imaginary Euler–Lagrange identity required by [the quadratic Gaussian theorem](finite-beta-quadratic-gaussian-continuation-34.md): its linear-statistic contribution grows with rank.

## Exact reference

Set

\[
 \beta=\pi/\sqrt{15},\quad \gamma=\pi/5,\quad
 \alpha=2\gamma,\quad p=e^{-\beta-i\gamma},\quad
 q=e^{2i\gamma},\quad v=pq^2,
\]
\[
 c_1=\frac{(1-q)(v-p)(2-v-p)}{(1-p)^2},\qquad
 g=c_1-\frac14,\qquad b_v=\gamma-i\beta.
 \tag{2}
\]

Thus this certificate concerns the \(\delta=0\) limiting kernel and the exact physical value of \(g\), rather than a rounded source. The endpoint is the exact decimal-rational number

\[
 b=0.8732287215143614-0.6160069996394419i.
 \tag{3}
\]

Take the 48 coefficient pairs in the `target_refinement` entry with `basis_size == 48` in [the saved continuation data](finite-beta-one-cut-continuation-33.json), interpreting each decimal as exact. Define

\[
 A(y)=\sum_{j=0}^{47}a_jU_{2j}(y),\qquad a_0=2,
 \qquad d\mu(y)=\frac{\sqrt{1-y^2}}\pi A(y)\,dy.
 \tag{4}
\]

The normalization is exact: \(\int d\mu=1\). No error bar from the earlier floating-point solver is attached to (3)–(4); these equations define the reference being tested.

## Pole subtraction

Let \(F(d)\) be the logarithmic derivative of the complete physical pair weight after removing the first Gaussian mode. It contains the diagonal \(2/d\). Let

\[
 r_0(z)=\cot(z/2)-2/z.
\]

The following decomposition retains all six nearest non-diagonal poles exactly:

\[
 F(d)=\frac2d-\frac1{d-\alpha}-\frac1{d+\alpha}
 +2\sum_{n\in\{-2,-1,1,2\}}\frac1{d-nb_v}+R(d).
 \tag{5}
\]

Write \(\mathcal L_a(d)=-i\{ae^{id}/(1-ae^{id})-ae^{-id}/(1-ae^{-id})\}\). The analytic remainder is

\[
\begin{aligned}
R(d)={}&r_0(d)-\tfrac12r_0(d+\alpha)-\tfrac12r_0(d-\alpha)
 +\sum_{n=1}^2\{r_0(d-nb_v)+r_0(d+nb_v)\}
 +2c_1\sin d\\
&+2\sum_{n\ge3}\mathcal L_{p^n}(d)
 +\sum_{k\ge0}(k+1)\bigl\{
 \mathcal L_{v^2p^k}(d)+2\mathcal L_{qvp^k}(d)
 +\mathcal L_{qp^{k+2}}(d)
 -2\mathcal L_{vp^k}(d)-2\mathcal L_{qp^{k+1}}(d)\bigr\}.
\end{aligned}
 \tag{6}
\]

The two pure-\(p\) product ladders telescope to exponent two before (6) is formed. Thus the vector divisors are subtracted from their net multiplicity, rather than from individual cancelling factors. The analytic product is evaluated beyond the original Fourier strip; no physical Fourier truncation is made.

For \(z\notin[-1,1]\), let \(Q(z)=z-\sqrt{z^2-1}\) denote the branch with \(|Q(z)|<1\). The normalized Cauchy transform identity is

\[
 \frac1\pi\int_{-1}^1\frac{\sqrt{1-y^2}\,U_{2j}(y)}{z-y}\,dy
 =Q(z)^{2j+1}.
 \tag{7}
\]

The analytic continuation of the diagonal principal-value force is \((2/b)\sum_j a_jT_{2j+1}(x)\). Consequently the preconditioned residual is the odd analytic function

\[
\begin{aligned}
\mathcal R(x)={}&\sum_j a_jT_{2j+1}(x)
 +\frac12\sum_{(z_*,s_*)}s_*\sum_j a_jQ(x-z_*/b)^{2j+1}\\
&+\frac b2\int_{-1}^1R\bigl(b(x-y)\bigr)\,d\mu(y)
 -bg\sin(bx)
 =\sum_{j\ge0}r_jT_{2j+1}(x),
\end{aligned}
 \tag{8}
\]

where \((z_*,s_*)=(\pm\alpha,-1),(\pm b_v,2),(\pm2b_v,2)\). This is \(b/2\) times the complete force equation, with the exact source in (2).

## Analytic bound

Let \(E_s\) denote the filled Bernstein ellipse, with semiaxes \(A_s=(s+s^{-1})/2\) and \(B_s=(s-s^{-1})/2\). The certificate uses

\[
 \rho=6/5,\qquad R_o=13/10,\qquad R_y=3/2,
 \qquad R_s=31/20.
 \tag{9}
\]

If \(x\in E_{R_o}\) and \(y\in E_{R_y}\), then \(b(x-y)\in2bE_{R_y}\subset2bE_{R_s}\). The elementary partial-fraction bound

\[
 |r_0(z)|\le\frac{r}{6\{1-(r/(2\pi))^2\}}
 \qquad(|z|\le r<2\pi)
 \tag{10}
\]

bounds all cotangent remainders in (6). For a product factor whose modulus is not uniformly below one, its logarithmic divisors are enclosed explicitly. On any branch,

\[
 |1-e^{iw}|\ge\frac2\pi e^{-\Im w/2}
 \operatorname{dist}(w,2\pi\mathbb Z).
 \tag{11}
\]

The distance is bounded by separating each normalized divisor \(z_*/(2b)\) from the enclosing rectangle of \(E_{R_s}\). The script checks the five nearest period translates; a Euclidean disk bound covers every remaining translate. When \(|a|e^{Y}<1\), the simpler geometric bound \(|a|e^Y/(1-|a|e^Y)\) is used, where

\[
 Y=2\sqrt{(\Im b)^2A_{R_s}^2+(\Re b)^2B_{R_s}^2}.
 \tag{12}
\]

The omitted product sums use exact geometric tails. For example, for \(r=|p|\),

\[
 \sum_{k>K}(k+1)r^k
 =\frac{r^{K+1}\{K+2-(K+1)r\}}{(1-r)^2}.
 \tag{13}
\]

These bounds give

\[
 \sup_{d\in2bE_{R_s}}|R(d)|<791.
 \tag{14}
\]

For each subtracted pole, the interval calculation also proves
\(|\Im(z_*/b)|>B_{R_o}\). Hence its shifted Cauchy cut is disjoint from \(E_{R_o}\), and the branch \(|Q|<1\) used in (8) is analytic there. Combining the polynomial, Cauchy, smooth-kernel and source terms gives

\[
 \sup_{x\in E_{R_o}}|\mathcal R(x)|<879.
 \tag{15}
\]

The deliberately coarse bounds (14)–(15) are used only for exponentially small quadrature, aliasing and coefficient tails. The small residual comes from interval evaluation of (8), rather than from subtracting these majorants.

## Finite enclosure and infinite tail

The integral in (8) uses 96-node Gauss–Chebyshev quadrature of the second kind, with nodes and normalized weights

\[
 y_k=\cos\frac{k\pi}{97},\qquad
 w_k=\frac1{97}\sin^2\frac{k\pi}{97}.
 \tag{16}
\]

This rule has mass \(1/2\) and is exact through degree 191. Put
\(M_A(s)=\sum_j|a_j|(2j+1)s^{2j}\). Chebyshev approximation on \(E_{R_y}\) bounds its contribution to (8) by

\[
 \epsilon_{\rm quad}\le
 \frac{|b|}{2}\frac{2M_RM_A(R_y)R_y^{-192}}{1-R_y^{-1}}.
 \tag{17}
\]

The product in (6) is evaluated through \(K=48\), and its omitted tail \(T_K\), bounded uniformly on \(2bE_{R_s}\), contributes at most \(|b|M_A(1)T_K/4\). Together,

\[
 \epsilon_{\rm sample}<1.609\times10^{-14}.
 \tag{18}
\]

Evaluate (8) at 512 points \(x_k=(w_k+w_k^{-1})/2\), \(w_k=\rho e^{2\pi ik/512}\), with 160-bit Arb arithmetic. In this paragraph \(w_k\) denotes the ellipse parameter, independently of the quadrature weights in (16). The certified complex discrete Fourier transform gives the first 192 odd coefficients in their weighted normalization. Their finite sum is

\[
 \sum_{j<192}|\widetilde r_j|\rho^{2j}
 <1.317487579\times10^{-6}.
 \tag{19}
\]

To spell out the alias enclosure, put \(u=\rho/R_o\), \(v_*=1/(\rho R_o)\), \(L=512\), \(J=192\), and let \(M_F\) be the bound in (15) before rounding. The full finite sum of aliases is at most

\[
 \frac{2JM_F}{\rho}
 \left\{\frac{u^{L+1}}{1-u^L}
 +\frac{v_*^{L-(2J-1)}}{1-v_*^L}\right\}
 <4.129\times10^{-13}.
 \tag{20}
\]

The infinite coefficient tail and accumulated sample error satisfy

\[
 \sum_{j\ge J}|r_j|\rho^{2j}
 \le\frac{2M_F}{R_o}\frac{u^{2J}}{1-u^2}
 <4.093\times10^{-10},
 \qquad
 \frac{2J\epsilon_{\rm sample}}\rho<5.148\times10^{-12}.
 \tag{21}
\]

Adding the actual interval upper bounds yields

\[
 \sum_{j\ge0}|r_j|\rho^{2j}
 \le 1.317902366\times10^{-6},
 \tag{22}
\]

which proves (1). The DFT values, analytic majorants and tails are all computed with directed interval arithmetic. Ordinary floating-point values are used only to choose between already valid upper bounds; this does not affect enclosure validity.

## Remaining inverse problem

For the desired exact equilibrium, the unknowns are the endpoint \(b\) and the even coefficients \(a_j\), with \(a_0=2\). Equation (1) controls the residual in a specified analytic sequence space. It does not bound the inverse of the infinite derivative of (8), its nonlinear variation, or a Newton contraction radius.

For comparison with the separate transport certificate, a coefficient correction satisfies

\[
 \sup_{E_\rho}|\Delta A|
 \le\frac{1}{1-\rho^{-2}}
 \sum_{j\ge1}|\Delta a_j|\rho^{2j}.
 \tag{23}
\]

Thus an inverse estimate producing an appropriately small coefficient correction could enter the validated \(10^{-4}\) transport neighborhood. The residual itself cannot be substituted for that correction. Neither a true equilibrium at the target, a core pressure theorem at that target, nor participation of the original full cycle is concluded here.

The subsequent [bounded endpoint-and-density Newton test](finite-beta-one-cut-newton-enclosure-35.md) includes the complete analytic input and output tails. It does not close: on radius \(10^{-5}\), its endpoint-column defect bound dominates the estimated contraction constant \(Z\le13.450088\). The successful residual certificate above is independent of that failed inequality.

The reproducible implementation is [the enclosure script](finite-beta-one-cut-residual-enclosure-35.py), with [the certified result](finite-beta-one-cut-residual-enclosure-35.json). It uses one thread and ran once to completion. Execute it with `uv run research/n4-sym-index-dressed-entropy/work/finite-beta-one-cut-residual-enclosure-35.py` from the repository root.
