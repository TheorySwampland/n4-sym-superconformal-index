# Imaginary interface displacement for the bare filling period

Date: 2026-10-25. A small purely imaginary displacement of the color interfaces solves every bare filling-reality equation for an explicit fast pure-color pattern. The exact derivative of cumulative imaginary mass with respect to imaginary interface height is the identity at every real interface configuration. Signed logarithmic interaction coefficients do not change that derivative.

For block width \(h=1/M\), the constructed interface displacement has discrete Lipschitz norm \(O(h\log M)\), including across the shortest bands of width \(O(h^2)\). Every resulting band mass is real, positive, and equal to its original width times \(1+O(h\log^2M)\). The proof uses the exact logarithmic period map and cancellation between neighboring positive and negative interface charges. It does not invert a complex logarithmic matrix with indefinite weights.

This note supplies a bare filling-period theorem and the period estimates needed for the complete-source continuation. Converting each positive band period into an actual positive-mass arc, and controlling that collection of arcs, uses the separate local contour construction. No particle inverse or original-cycle conclusion is inferred from the interface theorem alone. The [preceding mixture note](finite-beta-fast-mixture-coarse-equation-44.md) supplies the complex-density formulation; its results are taken as inputs here.

## Endpoint-adjusted pure pattern

Let \(h=1/M\), with \(M\) sufficiently large, and put

\[
 a_p=ph,\qquad \theta_p=(p+1/2)h,
 \qquad b_p=a_p+h\theta_p.
\tag{1}
\]

Use the pure-color function

\[
 q_h(x)=
 \begin{cases}
 0,&0<x<h,\\
 \mathbf1_{(a_p,b_p)}(x),&a_p<x<a_{p+1},\quad1\le p\le M-2,\\
 1,&1-h<x<1.
 \end{cases}
\tag{2}
\]

The middle blocks have exactly their midpoint color means. Relative to the fully mean-matched left-filled pattern, only a color-one interval of length \(h^2/2\) is removed from the first block and an interval of the same length is added to the last. Thus

\[
 q_h(1-x)=1-q_h(x),\qquad
 \int_0^1q_h=\frac12,
 \qquad d_h=x-q_h,\quad \int_0^1d_h=0.
\tag{3}
\]

The primitive of \(d_h\) remains bounded by \(Ch\), and all weak-approximation estimates of the preceding note retain their orders. The first and last block mean defects are \(h^2/2\) and \(-h^2/2\); every middle block has zero mean defect.

The effective interface charges are

\[
 +1\text{ at }a_p\ (1\le p\le M-1),
 \qquad -1\text{ at }b_p\ (1\le p\le M-2).
\tag{4}
\]

They are neighboring \((+1,-1)\) pairs, one per middle block, plus one unpaired positive charge at \(1-h\). Their sum is one. The wrapped seam has zero charge because \(q_h(0+)=0\) and \(q_h(1-)=1\). All consecutive band widths lie between \(c h^2\) and \(h\), and the first and last widths are \(h\).

The endpoint adjustment is necessary for a small-strain argument. In the unadjusted pattern the wrapped charge is two. After scaling by the first band width \(\ell=h^2/2\), the two adjacent bands have leading conditional coordinates \(+1\) on \((-\ell,0)\) and \(-1\) on \((0,\ell)\). The first band's leading imaginary mass is

\[
 \frac1\pi\int_0^\ell\log\frac{x+\ell}{x}\,dx
 =\frac{2\ell\log2}{\pi}.
\tag{5}
\]

The remaining blocks and the affine background contribute \(o(\ell)\) to this local scaling. Thus the unadjusted first band's relative filling defect does not tend to zero. Formula (2) removes this central opposite-spike pair rather than treating it as a small perturbation.

## Exact bare period map

List the ordered real interfaces and the two pinned endpoints as

\[
 0=x_0<x_1<\cdots<x_J<x_{J+1}=1.
\tag{6}
\]

Let \(c_k\in\{+1,-1\}\) be the charge at actual interface \(x_k\); assign charge zero to \(x_0\). In general the wrapped charge is \(1+q(0+)-q(1-)\), so the total charge is one. In (2) the wrapped charge is zero and (4) lists all nonzero charges.

Define the real periodic functions

\[
 L(t)=\log|2\sin\pi t|,
 \qquad G(t)=\int_0^tL(s)ds.
\tag{7}
\]

The function \(G\) is continuous, odd, and one-periodic. At noninteger arguments use its holomorphic germ that is real on the corresponding real interval. At zero, \(G(0)=0\); self arguments below remain identically zero and are never differentiated as independent variables.

For complex interfaces \(z_k=x_k+i y_k\), with pinned \(z_0=0\), \(z_{J+1}=1\), define

\[
 \boxed{
 \mathcal F_j(z)=z_j-\frac i\pi\sum_k c_k
 \bigl[G(z_j-z_k)-G(-z_k)\bigr],
 \qquad 0\le j\le J+1.
 }
\tag{8}
\]

On real interfaces this is precisely the cumulative mass of the bare stationary density

\[
 \rho_x(w)=1-\frac i\pi\sum_k c_k L(w-x_k)
           =1+iH(w-q(w)).
\tag{9}
\]

Formula (8) is its holomorphic continuation when the distinct interfaces move without collision. The chosen logarithmic germs define the continuation on each intervening arc. Integrable endpoint logarithms make every band integral finite. Normalization follows directly from periodicity:
\(\mathcal F_0=0\), \(\mathcal F_{J+1}=1\). The band mass is

\[
 m_j(z)=\mathcal F_{j+1}(z)-\mathcal F_j(z).
\tag{10}
\]

One can use the piecewise-linear graph through the \(z_j\) as the reference contour. For the small-slope motions below it is simple and disjoint from all nontrivial integer translates. The continued density solves the bare averaged equation there by the native Cauchy deformation identity. Formula (8) specifies its periods without requiring the reference graph itself to have positive density.

## Exact interface derivative

At real interfaces, for an arbitrary complex displacement \(U\), put

\[
 A_j(U)=U_j-\frac i\pi\sum_{k\ne j}c_k
 L(x_j-x_k)(U_j-U_k).
\tag{11}
\]

The same formula applies at the pinned endpoint with \(U_0=0\). Differentiating (8) gives

\[
 \boxed{D\mathcal F_j[U]=A_j(U)-A_0(U),
 \qquad Dm_j[U]=A_{j+1}(U)-A_j(U).}
\tag{12}
\]

The apparent divergent endpoint terms cancel exactly: the derivative of a self difference \(z_j-z_j\) is zero, so its primitive term is constant. This is the finite expression left after moving both the integration endpoint and its logarithmic singularity.

Every coefficient in the logarithmic sum in (11) is real. Hence for purely imaginary motion \(U=iV\), with \(V\) real and \(V_0=0\),

\[
 \boxed{
 D_y\operatorname{Im}\mathcal F_j(x+i y)\big|_{y=0}[V]=V_j,
 \qquad
 D_y\operatorname{Im}m_j\big|_{y=0}[V]=V_{j+1}-V_j.
 }
\tag{13}
\]

Thus the pinned cumulative reality Jacobian is exactly the identity. The band version is the ordinary incidence matrix. Possible poor conditioning of the full complex matrix \(I-iB\) in (11) is irrelevant to this real filling-reality problem.

## Small bare band defect

For a periodic interface vector set

\[
 \|y\|_{\rm Lip}
 =\max_j\frac{|y_{j+1}-y_j|}{x_{j+1}-x_j},
 \qquad y_0=y_{J+1}=0.
\tag{14}
\]

Use its piecewise-linear interpolation when comparing nonneighboring nodes. For the endpoint-adjusted pattern (2),

\[
 \boxed{
 \max_j\frac{|\operatorname{Im}m_j(x)|}{x_{j+1}-x_j}
 \le C h\log M.
 }
\tag{15}
\]

Here is a local comparison proving (15), including the shortest bands. On a middle block \(p\), freeze the duty \(\theta_p\), and repeat

\[
 d^{(p)}(x)=\theta_p-
 \mathbf1_{(0,\theta_p)}(\{x/h\})
\tag{16}
\]

around the circle. The integral of \(Hd^{(p)}\) over either band of block \(p\) is zero, by reflection within the corresponding band. Therefore only \(e=d_h-d^{(p)}\) contributes to its filling defect.

On a block at circular distance \(R\ge3h\) from the target block,

\[
 \|e\|_{L^1(I_r)}\le Ch(R+h).
\tag{17}
\]

This follows from the exact elementary bound
\(\|D_\theta-D_\psi\|_{L^1(0,1)}
=2|\theta-\psi|(1-|\theta-\psi|)\), where
\(D_\theta=\theta-\mathbf1_{(0,\theta)}\), together with the affine error \(x-x_r\). Every middle block has zero mean error. Subtract the cotangent kernel at its center; its derivative is \(O(R^{-2})\). That block then contributes at most \(Ch^2/R\) to \(He\), uniformly on the target block. Summing gives \(Ch\log M\). The two endpoint blocks have mean errors \(O(h^2)\); their unsubtracted constant contributions are \(O(h^2/R)\), which have the same bound.

On the target and adjacent blocks, the difference consists of a piecewise affine term of size \(O(h)\) and a bounded number of indicator strips of length \(O(h^2)\). The affine term's Hilbert integral, averaged over a target band of width \(\ell\), is bounded by
\(Ch[1+\log(h/\ell)]\). Since \(\ell\ge ch^2\), this is \(O(h\log M)\).

For an indicator strip of length \(s=O(h^2)\), its Hilbert transform is a difference of logarithms. Its absolute integral over a neighboring interval of length \(O(h)\) is at most
\(Cs[1+\log(h/s)]\). If the target band has width at least \(h/2\), dividing by that width gives \(O(h\log M)\). If the target band is shorter than \(h/2\), the adjacent-block strips are separated from it by \(ch\): a short color-one band is at the beginning of its block, while a short color-zero band is at its end. Their contributions are then bounded pointwise by \(Cs/h=O(h)\). The altered first and last blocks obey the same estimate; their only nearby strips have length \(O(h^2)\), and their own widths are \(h\).

This proves (15) for every band. The argument controls band averages, not a uniform pointwise density error near neighboring short bands.

## Paired logarithmic period estimate

Write \(\kappa=\|y\|_{\rm Lip}\), and assume \(\kappa\) is smaller than a fixed constant. For real circular distance \(d\) and real \(\delta\) satisfying \(|\delta|\le\kappa|d|\), put

\[
 R(d,\delta)=\operatorname{Re}[G(d+i\delta)-G(d)].
\tag{18}
\]

The reality of \(G\) on the real interval removes its linear term. The logarithm and cotangent derivatives give

\[
 |R|\le C\kappa^2|d|,\qquad
 |\partial_dR|\le C\kappa^2,\qquad
 |\partial_\delta R|\le C\kappa,
\tag{19}
\]

and

\[
 |\partial_d^2R|\le C\kappa^2/|d|,\qquad
 |\partial_d\partial_\delta R|\le C\kappa/|d|,\qquad
 |\partial_\delta^2R|\le C/|d|.
\tag{20}
\]

Use the periodic distance to the nearest integer in these estimates. They follow, for example, by integrating \(G''(z)=\pi\cot\pi z\) twice along the imaginary segment. At a self point, \(R(0,0)=0\); its composition with a Lipschitz graph is Lipschitz through that point.

Define the pinned nonlinear remainder

\[
 \mathcal R_j(y)=\frac1\pi\sum_kc_k
 \bigl[R(x_j-x_k,y_j-y_k)-R(-x_k,-y_k)\bigr].
\tag{21}
\]

Then the exact reality equation from (8) is

\[
 \boxed{y=P+\mathcal R(y),
 \qquad P_j=-\operatorname{Im}\mathcal F_j(x).}
\tag{22}
\]

The signs in (22) follow directly from
\(\operatorname{Im}\mathcal F_j(x+i y)=y_j-P_j-\mathcal R_j(y)\).

Pair each positive charge at \(a_p\) with the negative one at \(b_p\). A target derivative of one term in (21) is \(O(\kappa^2)\) by (19). For a pair of width \(\ell\le h\) at distance \(r\ge3h\), the difference of the two target derivatives is \(O(\kappa^2\ell/r)\), by (20) and
\(|y(a_p)-y(b_p)|\le\kappa\ell\). There are only boundedly many nearby pairs; the remaining sum of \(\ell/r\) is \(O(\log M)\). The one unpaired charge contributes \(O(\kappa^2)\). Consequently

\[
 \boxed{\|\mathcal R(y)\|_{\rm Lip}
 \le C\kappa^2\log M.}
\tag{23}
\]

The same differentiated bounds, applied on the segment between two real height vectors, give

\[
 \boxed{
 \|\mathcal R(y)-\mathcal R(\widetilde y)\|_{\rm Lip}
 \le C(\kappa+\widetilde\kappa)\log M
       \|y-\widetilde y\|_{\rm Lip}.
 }
\tag{24}
\]

No second difference of the interface height is used. Pairing changes only the source endpoint, while the target's piecewise-linear slope stays fixed.

For later use, the full complex logarithmic period map obeys the corresponding first-order bound

\[
 \left\|D_z\left(\frac1\pi\sum_kc_k
 [G(z_j-z_k)-G(-z_k)]\right)[V]\right\|_{\rm Lip}
 \le C\log M\,\|V\|_{\rm Lip}.
\tag{25}
\]

For remote paired endpoints, differentiating the target gives a bound \(C\|V\|_{\rm Lip}\ell/r\). For nearby endpoints, the only additional term is a logarithm multiplied by the target slope. Its average over a band is bounded by
\(C\|V\|_{\rm Lip}[1+\log(1/\ell_{\rm band})]\), which is \(O(\log M)\) because \(\ell_{\rm band}\ge ch^2\). This proves (25), including the shortest bands.

## Filling-reality theorem

By (15), \(\|P\|_{\rm Lip}\le C_0h\log M\). On the ball

\[
 \|y\|_{\rm Lip}\le2C_0h\log M,
\tag{26}
\]

equations (23)–(24) make (22) a contraction once \(M\) is sufficiently large, since \(h\log^2M\to0\). Therefore there is a unique real height vector in that ball satisfying

\[
 \boxed{
 \operatorname{Im}\mathcal F_j(x+i y)=0\quad\text{for every interface},
 \qquad
 \|y\|_{\rm Lip}\le C h\log M.
 }
\tag{27}
\]

Pinning removes common imaginary translation. Reflection preserves the map and the pattern, so uniqueness gives \(y(1-x)=-y(x)\) on reflected nodes. Across a shortest band,

\[
 |y_{j+1}-y_j|\le C h^3\log M.
\tag{28}
\]

The absolute height is at most \(Ch\log M\), but it is the much smaller relative increment (28) that controls the local interface geometry.

At real interfaces the real part of every band mass is exactly its width. Equation (25) bounds the relative change under the constructed vertical displacement by \(C\kappa\log M\). Hence

\[
 \boxed{
 m_j(x+i y)\in\mathbb R_{>0},
 \qquad
 m_j(x+i y)=(x_{j+1}-x_j)
 [1+O(h\log^2M)].
 }
\tag{29}
\]

The masses sum to one. This proves all bare filling-reality equations with positive masses, without prescribing their real values separately.

The reference interface graph itself obeys

\[
 |z_j-z_k-n|\ge|x_j-x_k-n|,
 \qquad
 |z_j-z_k-n|\le(1+C\kappa)|x_j-x_k-n|
\tag{30}
\]

for the short periodic difference. It stays in a vanishing-height source tube and has no new translated-interface collision. Equation (30) concerns the reference interfaces and graph; all-pair protection after replacing its bands by positive inverse arcs is an additional geometric step.

## Input for complete-source continuation

The preceding estimates give two useful uniform identities on the whole small-Lipschitz interface ball, before imposing the reality equation. Let \(\Gamma_z\) be the reference graph, let \(d_z(w)=w-q(w)\), and use contour Fourier moments

\[
 d_n(z)=\int_{\Gamma_z}d_z(w)e^{-2\pi inw}\,dw.
\tag{31}
\]

For \(n\ne0\), integration by parts, including every color jump, gives

\[
 \boxed{
 d_n(z)=-\frac1{2\pi in}\sum_kc_ke^{-2\pi inz_k},
 \qquad
 Dd_n[V]=\sum_kc_ke^{-2\pi inz_k}V_k.
 }
\tag{32}
\]

Pair the charges as before and use \(V_0=V_{J+1}=0\). The total paired length is bounded, and there is one unpaired term. Thus

\[
 \boxed{
 |Dd_n[V]|\le(2+2\pi|n|)
 e^{2\pi|n|\|y\|_\infty}\|V\|_{\rm Lip}.
 }
\tag{33}
\]

In particular, together with the original block cancellation,
\(|d_n(z)|\le C\min(1,|n|h)+C(1+|n|)
 e^{2\pi|n|\|y\|_\infty}\kappa\). The exponential is harmless against the complete source's fixed geometric coefficient decay as \(M\to\infty\).

These are contour moments, not a claim that a pointwise Fourier series converges on the displaced polygon. Native Cauchy transpose against Laurent tests gives
\((H_{\Gamma_z}d_z)_n=-i\operatorname{sgn}(n)d_n\) exactly. The finite triangular product identity used in the preceding mixture note likewise transfers through the native Hardy decomposition. If the mean \(d_0\) is not fixed to zero, its additional \(d_0d_n\) term must be retained. The reflection-invariant subspace used in (27) has \(d_0=0\).

Finally, because the bare density is \(1+iH_{\Gamma_z}d_z\), equations (15) and (25) give

\[
 \boxed{
 \frac1{x_{j+1}-x_j}
 \left|\int_{z_j}^{z_{j+1}}H_{\Gamma_z}d_z(w)dw\right|
 \le C(h+\kappa)\log M.
 }
\tag{34}
\]

Its directional derivative is bounded by
\(C\log M\|V\|_{\rm Lip}\). These band-average estimates are the form required when an analytic complete-source coefficient multiplies the logarithmic Hilbert term. A pointwise small bound at every endpoint is neither true nor needed.

The bare conclusion is a solution of the finite set of filling-reality conditions with positive masses and controlled interface motion. The [complete-source continuation](finite-beta-fast-mixture-complete-source-filling-45.md) uses (32)–(34) to retain every physical source mode with a source-period contraction constant below \(0.189+o_M(1)\). The [positive-band contour construction](finite-beta-pure-band-positive-contour-45.md) supplies the separate geometric gluing step. This removes the fixed-real-interface obstruction identified in the preceding note for the endpoint-adjusted pattern, while keeping the subsequent particle and physical-cycle obligations explicit.
