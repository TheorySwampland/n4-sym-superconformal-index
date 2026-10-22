# Complete horizontal thermal packet

Date: 2026-10-22. A complete one-row Macdonald source has a joint coefficient-norm bound uniform in its degree, apart from the number of possible horizontal-strip endpoints. The bound retains the finite Gram factor, sums every endpoint and every bath partition, and charges the hook products once per native row. Its rank background is exponential in \(N\), with no radius-dependent exponential cost in the source degree. This does not estimate the full physical thermal coefficient. The derivation below awaits independent review.

## Finite pairing and source

Use ordinary Macdonald parameters \((h,u)\), and write \(P_\lambda\), \(Q_\lambda=b_\lambda P_\lambda\). Let \(\mathcal T_{N;h,u}\) be the normalized finite constant-term pairing from [the finite thermal-source note](ward-hall-thermal-source.md). Thus

\[
\mathcal T_{N;h,u}\bigl(P_\lambda(Z)Q_\kappa(Z^{-1})\bigr)
=\delta_{\lambda\kappa}D_{N,\lambda},
\qquad
D_{N,\lambda}
=\prod_{i=1}^N
\frac{(u^{N-i+1};h)_{\lambda_i}}
{(hu^{N-i};h)_{\lambda_i}}.
\tag{1}
\]

Partitions are padded with zero parts. Set

\[
W_N=\frac1{(u;u)_N(u^Nh;h)_\infty},
\qquad
\mathcal H_N(Z)
=\operatorname{Exp}\!\left[\frac{q(1-u)}{1-h}ZZ^{-1}\right].
\tag{2}
\]

The bath activity \(q\) is independent of the native parameters. For \(r\ge0\), take the complete horizontal source

\[
g_r(Z)=Q_{(r)}(Z;h,u),
\qquad
\sum_{r\ge0}x^rg_r(Z)
=\operatorname{Exp}\!\left[\frac{1-u}{1-h}xZ\right].
\tag{3}
\]

In particular, \(g_0=1\). The power-sum expansion of (3) already contains the complete source centralizers:

\[
g_r
=\sum_{\nu\vdash r}\frac{p_\nu}{z_\nu}
\prod_{m\in\nu}\frac{1-u^m}{1-h^m}.
\tag{4}
\]

They will not be replaced by separate estimates of the power-sum terms. Define the full finite thermal pairing

\[
\mathfrak G_{N,r}(q,h,u)
=W_N\mathcal T_{N;h,u}
\bigl(\mathcal H_N(Z)g_r(Z)g_r(Z^{-1})\bigr),
\qquad N\ge1.
\tag{5}
\]

This is a bilinear pairing, continued rationally from positive real parameters. The coefficients in the second source are not complex conjugated.

For strict radii \(0\le Q,H,U<1\), let \(\|\cdot\|_{Q,H,U}\) be the joint Taylor coefficient norm. Put

\[
\begin{aligned}
\mathcal Z(a)&=(a;a)_\infty^{-1},\\
K_+(H,U)&=\frac{(-U;H)_\infty}{(H;H)_\infty},\\
K_-(H,U)&=\frac{(-H;H)_\infty}{(U;H)_\infty},\\
K(H,U)&=K_+(H,U)K_-(H,U).
\end{aligned}
\tag{6}
\]

All these constants are finite. The resulting bound is

\[
\boxed{
\|\mathfrak G_{N,r}\|_{Q,H,U}
\le
\frac{\mathcal Z(Q)\mathcal Z(H)}{(U;U)_\infty}
K(H,U)^{2N}
\binom{N+r-1}{r},
\qquad N\ge1,\ r\ge0.
}
\tag{7}
\]

The degree \(r\) occurs only in the binomial. The same prefactor works for every \(r\).

## Hook product bound

For a cell \(s\in\lambda\), write \(a_\lambda(s)\), \(l_\lambda(s)\) for its arm and leg, and set

\[
b_\lambda(s)
=\frac{1-h^{a_\lambda(s)}u^{l_\lambda(s)+1}}
{1-h^{a_\lambda(s)+1}u^{l_\lambda(s)}},
\qquad
b_\lambda=\prod_{s\in\lambda}b_\lambda(s).
\tag{8}
\]

Outside the diagram, set \(b_\lambda(s)=1\). For any subset \(S\subseteq\lambda\), one has

\[
\boxed{
\left\|\prod_{s\in S}b_\lambda(s)\right\|_{H,U}
\le K_+(H,U)^{\ell(\lambda)},
\qquad
\left\|\prod_{s\in S}b_\lambda(s)^{-1}\right\|_{H,U}
\le K_-(H,U)^{\ell(\lambda)}.
}
\tag{9}
\]

Indeed, a factor with arm \(a\ge0\) satisfies

\[
\|b_\lambda(s)\|_{H,U}
\le\frac{1+H^aU}{1-H^{a+1}},
\qquad
\|b_\lambda(s)^{-1}\|_{H,U}
\le\frac{1+H^{a+1}}{1-H^aU}.
\tag{10}
\]

Every arm length occurs at most once in a fixed row. Extending its subset of arm lengths to all \(a\ge0\) gives exactly the two products in (6). Multiplication over the rows proves (9). This estimate is independent of the lengths of the rows and of the number of selected cells.

More generally, if disjoint subsets of a diagram carry \(b_\lambda(s)\) and \(b_\lambda(s)^{-1}\), their combined product has norm at most \(K(H,U)^{\ell(\lambda)}\). This follows by applying the two estimates in (9) to their respective subsets. No bound on an individual row-to-row Pieri interaction is needed.

## Complete horizontal Pieri coefficient

Let \(\lambda/\rho\) be a horizontal strip of size \(r\), and let \(C=C_{\lambda/\rho}\) be the set of columns meeting that strip. Define \(a^P_{\lambda\rho}\), \(a^Q_{\lambda\rho}\) by multiplication by the same polynomial \(g_r\):

\[
g_rP_\rho
=\sum_{\lambda/\rho\text{ horizontal }r\text{-strip}}
a^P_{\lambda\rho}P_\lambda,
\qquad
g_rQ_\rho
=\sum_{\lambda/\rho\text{ horizontal }r\text{-strip}}
a^Q_{\lambda\rho}Q_\lambda.
\tag{11}
\]

The Macdonald Pieri formula gives

\[
a^P_{\lambda\rho}
=\prod_{s\in C}\frac{b_\lambda(s)}{b_\rho(s)}.
\tag{12}
\]

Here products over \(C\) mean cells in those columns, with the convention following (8). A primary research source stating this product is [Matveev–Wei, Section 1.1.4, equation (1.2)](https://arxiv.org/html/2301.06500v1#S1.SS1.SSS4). Their formula uses \(P_{(r)}\); multiplying by \(b_{(r)}=(u;h)_r/(h;h)_r\) gives precisely the \(g_r=Q_{(r)}\) normalization in (12).

Since \(Q_\lambda=b_\lambda P_\lambda\), the second coefficient in (11) is

\[
a^Q_{\lambda\rho}
=\frac{b_\rho}{b_\lambda}a^P_{\lambda\rho}
=\prod_{s\notin C}\frac{b_\rho(s)}{b_\lambda(s)}.
\tag{13}
\]

Only cells in \(\lambda\cup\rho\) matter in the last expression. Equations (12)–(13) keep the complete strip coefficient; they do not select an order of one-box additions. Their product assigns one of the two orientations \(b\), \(b^{-1}\) to each participating cell of each endpoint diagram. Applying the mixed-subset version of (9) to \(\lambda\) and \(\rho\) proves

\[
\boxed{
\|a^P_{\lambda\rho}a^Q_{\lambda\rho}\|_{H,U}
\le K(H,U)^{\ell(\lambda)+\ell(\rho)}
\le K(H,U)^{2N}.
}
\tag{14}
\]

This bound is uniform in the strip size, the base partition and the endpoint partition. Individual one-box factors may still have the large amplification exhibited in [the local paired-Pieri note](ward-node-paired-pieri-amplification.md); (14) charges the complete strip to its endpoint diagrams once.

## Finite Gram and thermal sum

The exact native Cauchy expansion of the bath is

\[
\mathcal H_N(Z)
=\sum_{\ell(\rho)\le N}q^{|\rho|}
P_\rho(Z)Q_\rho(Z^{-1}).
\tag{15}
\]

Using (11) in both legs and then applying the finite pairing (1) yields

\[
\boxed{
\mathfrak G_{N,r}
=
\sum_{\ell(\rho)\le N}q^{|\rho|}
\sum_{\substack{\lambda/\rho\text{ horizontal }r\text{-strip}\\
\ell(\lambda)\le N}}
W_ND_{N,\lambda}
a^P_{\lambda\rho}a^Q_{\lambda\rho}.
}
\tag{16}
\]

There is one finite Gram factor \(D_{N,\lambda}\). There is no uncanceled stable norm quotient. Equivalently, normalizing a summand by the old bath weight \(W_ND_{N,\rho}\) gives the finite adjoint product

\[
\frac{D_{N,\lambda}}{D_{N,\rho}}
a^P_{\lambda\rho}a^Q_{\lambda\rho}.
\tag{17}
\]

Thus (16) is a complete multiplication-then-adjoint packet, with all additions before the reverse operation.

The [complete bath boundary-product estimate](ward-hall-bath-boundary-product.md#boundary-product) gives

\[
\|W_ND_{N,\lambda}\|_{H,U}
\le\frac{\mathcal Z(H)}{(U;U)_\infty}
\tag{18}
\]

uniformly in \(N\) and \(\lambda\). For each fixed \(\rho\), an endpoint is determined by the nonnegative increments \(\lambda_i-\rho_i\), \(1\le i\le N\), whose sum is \(r\). The horizontal-strip and partition conditions only reduce their number. Therefore

\[
\#\{\lambda:\lambda/\rho\text{ horizontal }r\text{-strip},\ \ell(\lambda)\le N\}
\le\binom{N+r-1}{r}.
\tag{19}
\]

Finally,

\[
\sum_{\ell(\rho)\le N}Q^{|\rho|}
=\frac1{(Q;Q)_N}\le\mathcal Z(Q).
\tag{20}
\]

Applying (14), (18), (19) and (20) to the already paired expression (16) proves (7). This also proves absolute convergence of the complete bath sum at the stated strict radii.

## A uniform finite-norm ratio

There is a separate bound useful for normalized packets. For any \(\lambda\supseteq\rho\), not necessarily a horizontal strip, with \(\ell(\lambda)\le N\), define

\[
\mathcal A_D(H,U)
=\prod_{k\ge0}
\frac{(-U^{k+1};H)_\infty}{(HU^k;H)_\infty}.
\tag{21}
\]

This is finite at strict radii, and

\[
\boxed{
\left\|\frac{D_{N,\lambda}}{D_{N,\rho}}\right\|_{H,U}
\le\mathcal A_D(H,U).
}
\tag{22}
\]

Indeed, with \(d_i=\lambda_i-\rho_i\), the exact ratio is

\[
\frac{D_{N,\lambda}}{D_{N,\rho}}
=\prod_{i=1}^N
\frac{(h^{\rho_i}u^{N-i+1};h)_{d_i}}
{(h^{\rho_i+1}u^{N-i};h)_{d_i}}.
\tag{23}
\]

For row \(i\), extend the numerator and reciprocal denominator to their full \(h\)-products after dropping \(\rho_i\ge0\). Then extend the distinct charges \(k=N-i\) to all \(k\ge0\). This gives (21)–(22), with no cost per added cell. For example, the numerator logarithm is at most \(U/((1-H)(1-U))\); the denominator logarithm is a convergent double-product sum. The bound (7) uses the sharper combined factor (18), so it does not incur the additional constant (21).

## Degree sum and physical scale

For every \(0\le x<1\), equation (7) implies

\[
\boxed{
\sum_{r\ge0}x^r\|\mathfrak G_{N,r}\|_{Q,H,U}
\le
\frac{\mathcal Z(Q)\mathcal Z(H)}{(U;U)_\infty}
K(H,U)^{2N}(1-x)^{-N}.
}
\tag{24}
\]

At fixed strict \(Q,H,U,x\), the logarithm of the right side is \(O(N)\), so this entire horizontal-source generating function has zero quadratic rank pressure.

The physical native substitution in [the positive-pressure criterion](corner-positive-pressure-criterion.md) is

\[
(h,u,q)=(t_{\mathrm{orig}}u_{\mathrm{orig}}w,\ t_{\mathrm{orig}},\ u_{\mathrm{orig}}).
\tag{25}
\]

Joint coefficient norms decrease under this monomial substitution when the independent native radii are taken as \(H=Q_{\mathrm{orig}}U_{\mathrm{orig}}W\), \(U=Q_{\mathrm{orig}}\), \(Q=U_{\mathrm{orig}}\). In particular, along the criterion's radii,

\[
H=e^{-c/\theta},\qquad Q=U=e^{-\eta/2},\qquad
\eta=\theta^{-\kappa},\quad\kappa>1.
\tag{26}
\]

The normalization in (5) uses \(W_N\). Returning to the original Haar normalization multiplies the pairing by the finite scalar \((h;h)_\infty\), whose coefficient norm is at most \((-H;H)_\infty\). This factor is independent of source degree and native rank.

The constant \(K\) may grow rapidly with these radii, but it remains a rank background rather than a source-degree base. For \(0<H<1\), put \(\beta=-\log H\). Monotone integral comparison gives the explicit estimate

\[
\log K(H,U)
\le\frac{\pi^2}{2\beta}+\log\frac{2}{1-U}.
\tag{27a}
\]

For example, the four logarithms in (6) are bounded respectively by \(\log2+\pi^2/(12\beta)\), \(\pi^2/(6\beta)\), \(\pi^2/(12\beta)\), and \(-\log(1-U)+\pi^2/(6\beta)\). Along (26), this gives

\[
\log K(H,U)=O(\theta+\log\theta),\qquad
\log\frac{\mathcal Z(Q)\mathcal Z(H)}{(U;U)_\infty}
=O(\theta^\kappa+\theta).
\tag{27}
\]

For the remaining scalar estimate in (27), one may use, with \(H=e^{-b}\),

\[
-\log(U;H)_\infty
\le-\log(1-U)+\frac{\operatorname{Li}_2(U)}b,
\qquad
\log\mathcal Z(e^{-b})\le\frac{\pi^2}{6b}.
\]

Thus the prefactor in (7) has logarithm

\[
O\!\left(\theta^\kappa+\theta+N(\theta+\log\theta)\right),
\tag{28}
\]

which is subquadratic in rank for every fixed \(\theta\). The source-degree base in (7) remains \(1\).

## Actual first thermal coefficient

The horizontal degree-one source gives a consequence for the actual physical expansion. Keep the native convention (25), and put

\[
\kappa=\frac{1-u}{1-h},
\qquad g_1=\kappa p_1,
\qquad
a=\kappa(1-q)(1-w).
\tag{29}
\]

In the physical \(v\)-expansion, the exact single-letter function obeys

\[
f(t_{\mathrm{orig}},u_{\mathrm{orig}},vw,v)
=f_0-a\,v+O(v^2).
\tag{30}
\]

The terms with Adams index \(m>1\) begin in \(v^m\), so only \(m=1\) contributes to the first thermal coefficient. Let \(H^U_{N,r}\) denote the coefficient of \(v^r\) in the \(U(N)\) index, whose adjoint character in the Haar integral is \(ZZ^{-1}\). If \(I_{N,p_1}\) is the unperturbed Haar bath with insertion \(p_1(Z)p_1(Z^{-1})\), then

\[
H^U_{N,1}=-a\,I_{N,p_1}.
\]

Equation (5), with its finite Haar scalar restored, gives

\[
I_{N,p_1}
=(h;h)_\infty\kappa^{-2}\mathfrak G_{N,1}.
\]

Consequently,

\[
\boxed{
H^U_{N,1}
=-(h;h)_\infty(1-q)(1-w)\kappa^{-1}
\mathfrak G_{N,1}.
}
\tag{31}
\]

This is the actual first coefficient; it is not a replacement of the general physical thermal source by \(g_r\). Using (7) at \(r=1\) proves

\[
\boxed{
\begin{aligned}
\|H^U_{N,1}\|
\le{}&
(-H;H)_\infty
\frac{(1+Q)(1+W)(1+H)}{1-U}\\
&{}\times
\frac{\mathcal Z(Q)\mathcal Z(H)}{(U;U)_\infty}
K(H,U)^{2N}N.
\end{aligned}
}
\tag{32}
\]

The norm on the left is pulled back to the original independent physical variables, with \(H=Q_{\mathrm{orig}}U_{\mathrm{orig}}W\), \(U=Q_{\mathrm{orig}}\), \(Q=U_{\mathrm{orig}}\). Before that pullback the same bound holds in the independent native variables and \(w\).

For \(SU(N)\), retain the rank-independent abelian factor rather than identifying its adjoint character with \(ZZ^{-1}\). Writing

\[
\mathcal I_N^U(v)=\mathcal I_1^U(v)\mathcal I_N^{SU}(v),
\qquad
\alpha_0=\mathcal I_1^U(0)
=\frac{(qu;h)_\infty(h;h)_\infty}
{(q;h)_\infty(u;h)_\infty},
\]

one has \(\mathcal I_1^U(v)=\alpha_0(1-av+O(v^2))\), and hence

\[
\boxed{
H^{SU}_{N,1}
=\alpha_0^{-1}
\left(H^U_{N,1}+aH^U_{N,0}\right).
}
\tag{33}
\]

All added factors have rank-independent coefficient norms at the strict radii. Explicitly,

\[
\|\alpha_0^{-1}\|
\le
\frac{(-Q;H)_\infty(-U;H)_\infty}
{(QU;H)_\infty(H;H)_\infty},
\qquad
\|a\|\le
\frac{(1+U)(1+Q)(1+W)}{1-H},
\]

and the unmarked instance of (16)–(20) gives

\[
\|H^U_{N,0}\|
\le
(-H;H)_\infty
\frac{\mathcal Z(Q)\mathcal Z(H)}{(U;U)_\infty}.
\tag{34}
\]

Thus the first signed \(SU(N)\) thermal coefficient also has a bound with logarithm \(O_{\mathrm{rad}}(N+\log(N+1))\), and therefore zero quadratic rank pressure. Equations (31)–(34) do not control higher thermal coefficients.

## Scope

The result includes every horizontal endpoint and every native bath partition, retains \(D_{N,\lambda}\), and keeps the source normalization in \(g_r\) before taking norms. It is stronger than a bound on one monotone one-box path.

For general \(r\), the physical coefficient \(H_{N,r}\) in the positive-pressure criterion contains the full plethystic adjoint source, with arbitrary cycle types and their coupled source factors. That source is not the single parameter-dependent normalized \(g_r=Q_{(r)}\)-packet in (5), nor is \(g_r\) the monomial \(p_1^r\). Iterating (14) separately would charge the rank background again at each multiplication; this is not a proof of the required all-cycle estimate. The first-order consequence (31)–(34) does not establish equation (30) of the criterion for all \(r\), and no entropy counterexample follows.
