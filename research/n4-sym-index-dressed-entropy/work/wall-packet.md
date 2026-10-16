# A growing captured packet

Date: 2026-10-17. This note extends the analytic completed-packet estimate of [wall-action.md](wall-action.md) from fixed \(k\) to \(2\le k\le\kappa N\), for any fixed \(\kappa<1/2\), while keeping a fixed positive distance from the chiral wall. Every constant below is uniform in \(N,k\), and all ladder heights. The exact polynomial gap grows with the packet size. The Vandermonde capacity rule supplies an additional suppression of order \(Nk^2/\beta\), which controls the height and label entropy.

The result concerns one physical far outlier and the packet captured from its pole ladder, followed by an analytic completion of the untouched core. It does not identify those completed packets with the full original contour, treat several interacting far outliers, or reach the wall limit. Those restrictions are distinct from packet size.

## Uniform statement

Fix

\[
0<\rho<1/12,\qquad 0<\kappa<1/2,\qquad 0<c_1<1/4.
\tag{1}
\]

Use the real trace-free chart and parameters

\[
\tau=b(-1/\sqrt3+i),\quad b=\beta/(2\pi),\quad
\Delta=(1+2\tau)/3,\quad
t=1/3+s,\quad \rho\le s\le1/6-\rho.
\tag{2}
\]

Capture \(k\) particles at

\[
c_i=s-(m_i+2/3)\tau+h_i,
\qquad m_i\in\mathbb Z_{\ge0},\qquad |h_i|=c_1|\tau|.
\tag{3}
\]

Write

\[
n=N-1-k,\quad K=N-3,\quad D=\sum_i m_i,
\quad
d_k=\max\left(0,\left\lceil\frac{k^2}{3}-k\right\rceil\right).
\tag{4}
\]

All estimates below hold for \(N\ge N_0\), \(0<\beta\le\beta_0\), and \(2\le k\le\lfloor\kappa N\rfloor\). The thresholds and constants depend only on (1). In particular, \(\beta_0\) is independent of \(k,N\).

Normalize by the exact all-clumped scalar in [clump-contour.md](clump-contour.md), equation (37), including its \(N^{-1/2}\) measure factor. Use a marked external label and marked captured labels, and the conditional core normalization \(1/n!\). Retain the remaining Weyl ratio, or bound it by one. Define \(R_{\boldsymbol m}\) to be the product coefficient residue after the untouched core is analytically completed. Then there are positive constants \(a_\rho,\gamma_\rho,C\) such that

\[
\boxed{
|R_{\boldsymbol m}|
\le \frac{C\sqrt N}{\beta}
\exp\left[-\frac{a_\rho N(k+1)}{\beta^2}
-\frac{\gamma_\rho N D}{\beta}\right],
\qquad
R_{\boldsymbol m}=0\quad(D<d_k).
}
\tag{5}
\]

One possible choice, after reducing \(\beta_0\), is

\[
a_\rho=\frac{3\sqrt3\pi^3\rho^2}{16},
\qquad \gamma_\rho=\frac{3\pi^2\rho}{2}.
\tag{6}
\]

The sum over all heights therefore obeys

\[
\boxed{
\sum_{\boldsymbol m\ge0}|R_{\boldsymbol m}|
\le\frac{C\sqrt N}{\beta}
\exp\left[-\frac{a_\rho N(k+1)}{\beta^2}
-\frac{\gamma_\rho N d_k}{2\beta}\right].
}
\tag{7}
\]

For \(k\ge4\), \(d_k\ge k^2/12\), so the second exponent is at most \(-\gamma_\rho Nk^2/(24\beta)\). Bounds (5)–(7) cover \(k=o(N)\) and a fixed fraction of \(N\) in the same statement. There is no unspecified constant \(C_k\).

## Cell and exact action

At zero local displacement, the capture–core bracket is

\[
r_0=\frac{Ns+1/3}{n}.
\tag{8}
\]

For the range (1)–(4), it lies in a fixed compact subinterval of \((0,1/3)\). Indeed its limiting upper endpoint is at most \((1/6-\rho)/(1-\kappa)<1/3\). The external–core bracket is \(1/3+r_0\). The local displacements change these brackets by at most

\[
C|\tau|\left(1+\frac{k}{n}\right)=O_{\kappa,c_1}(\beta).
\tag{9}
\]

Hence the core can use a fixed-width relative \(\lambda\) strip with uniform chiral margins. This holds on the whole capture polydisk, not merely on its boundary. The only packet poles in that polydisk are the external-only self poles \(h_i=0\). Capture–capture collisions remain zeros.

The exact action calculation in [wall-action.md](wall-action.md), equations (8)–(10), gives

\[
\mathcal A_{N,k}(s)
=\frac{N^2(k-2)}n s^2
+\frac{2NK}{3n}s+\frac N9+\frac K{9n},
\tag{10}
\]

and a scalar real exponent

\[
-\frac{3\sqrt3\pi}{8b^2}\mathcal A_{N,k}(s)
-\frac{3\pi(Ns+1/3)}{2b}
\left(1+\frac K n\sum_i(m_i+2/3)\right).
\tag{11}
\]

The core has signed level \(K=N-3\). Both the trace constraint and the external action are retained in (11). In particular,

\[
\mathcal A_{N,k}(s)
\ge\frac N9+N(k-2)\rho^2
\ge\frac{\rho^2}{4}N(k+1),
\qquad k\ge2.
\tag{12}
\]

Thus the available polynomial gap grows linearly in \(k+1\), rather than remaining only \(O(N/\beta^2)\).

## Bounded base family

Reduce the moving core center exactly as in [wall-action.md](wall-action.md): write \(D=n\ell+q\), \(0\le q<n\), \(\alpha=q/n\), and put

\[
c_i^0=s-2\tau/3+h_i,
\quad
c_0(h)=-\frac{t+\sum_i c_i^0}{n},
\quad
v_a^\alpha=c_0(h)+\alpha\tau+\xi_a,
\quad \sum_a\xi_a=0.
\tag{13}
\]

The actual core coordinates are \(v_a^\alpha+\ell\tau\), and the actual captures are \(c_i^0-m_i\tau\). The auxiliary base pair product \(f_\alpha\) uses \(t,c_i^0,v_a^\alpha\). Its only phase parameter is \(0\le\alpha<1\). Since \(k/n\) is bounded, its relative external \(\lambda\) coordinates have modulus \(O_{\rho,\kappa,c_1}(\beta^{-1})\), uniformly in packet size.

Let \(w=(t,c_1^0,\ldots,c_k^0)\) and \(v=c_0(h)+\alpha\tau\). Its scalar polynomial is exactly

\[
\begin{aligned}
E_{\alpha,h}
={}&\frac{\pi i}{\tau^2}
\left[n\sum_e(w_e-v)^2
+\sum_{e<f}(w_e-w_f)^2-3n(s-v)^2\right]\\
&-\frac{2\pi in}{\tau}(s-v)+\frac{n\pi i}{6}.
\end{aligned}
\tag{14}
\]

All linear terms in the relative core variables vanish by \(\sum_a\xi_a=0\), leaving the exact level \(K\). Changing \(h,\alpha\) from zero moves each external coordinate and the core mean by \(O_{\kappa,c_1}(|\tau|)\). There are \(O(N(k+1))\) affected pairs, with uniformly bounded base separations. Consequently

\[
\operatorname{Re}E_{\alpha,h}
\le-\frac{3\sqrt3\pi^3}{2\beta^2}\mathcal A_{N,k}(s)
+\frac{C N(k+1)}{\beta}.
\tag{15}
\]

This also accounts for the auxiliary base's total trace \(n\alpha\tau\). No free integration of the common center is performed.

## Explicit base norm

Let \(\mathcal M_{N,k}\) be the quadrature norm defined in [wall-action.md](wall-action.md), equation (24), with the scalar and measure normalization specified above. The growing-packet estimate is

\[
\boxed{
\mathcal M_{N,k}
\le\sqrt N\,|\tau|^{-(k+1)}
\exp\left[-\frac{3\sqrt3\pi^3}{2\beta^2}\mathcal A_{N,k}(s)
+\frac{C N(k+1)}{\beta}\right].
}
\tag{16}
\]

The proof of the analytic representation is uniform in \(k\). On nested fixed-width relative strips, all differentiated modular Fourier sums are bounded by

\[
\varepsilon_\beta=C\beta^{-A}e^{-c_{\rho,\kappa}/\beta}.
\tag{17}
\]

The exponents \(A\) and constants do not grow with \(k,N\). The factors from the bounded external coordinates are included in (17). If \(B\) denotes the projected linear-eigenvalue vector field, the global estimates are

\[
\|B\|_\infty+\|DB\|\le CN\varepsilon_\beta,
\qquad K\asymp N.
\tag{18}
\]

Thus the periodic normal form \(\mu=\lambda-B/(2\pi iK)\) has a holomorphic inverse on common nested strips, with smallness independent of packet size. Its Gaussian contour deformation stays pole-free. Absolute convergence and the exact fixed-center quadrature are justified as in the fixed-packet proof.

At a quadrature node, the hole number is now \(d=K-n=k-2\). Nonalias power sums have modulus at most \(d\), while the multiples of \(K\) cancel internally in \(B\). The \(k+1\) external sources add a term linear in their number. Therefore

\[
\|B(\mathrm{node})\|_\infty\le C(k+1)\varepsilon_\beta,
\qquad
\|\Phi^{-1}(\mathrm{node})-\mathrm{node}\|_\infty
\le C\frac{k+1}{N}\varepsilon_\beta.
\tag{19}
\]

For \(k\le\kappa N\) the latter is still uniformly small. The power sums at the inverse nodes remain \(O(k+1)\), with Fourier-degree factors absorbed by the differentiated version of (17). Equivariance removes the apparent collision denominators in the Vandermonde ratio. The per-pair ratio is \(1+O((k+1)\varepsilon_\beta/N)\), including neighboring roots. This avoids an additional loss from their \(1/N\) separation.

The relevant logarithmic costs can now be displayed explicitly:

| Factor | Uniform upper bound on its logarithmic magnitude |
| --- | --- |
| Inverse normal-form Jacobian | \(CN\varepsilon_\beta\) |
| Transformed core Vandermonde ratio | \(CN(k+1)\varepsilon_\beta\) |
| Internal scalar remainder and aliases | \(C((k+1)^2+N)\varepsilon_\beta\) |
| Completed-square correction | \(C(k+1)^2\varepsilon_\beta^2\) |
| Core–external modular remainder | \(CN(k+1)\varepsilon_\beta\) |
| Core–external hyperbolic vector factor | \(CN(k+1)/\beta\) |
| External-only normalized pair factor | \(Ck^2+Ck/\beta\) |

The final line follows from the exact local gamma estimate in [wall-action.md](wall-action.md), equations (35)–(39): each self pair costs at most \(C_{c_1}e^{\pi/(2b)}\), and each capture–capture pair costs at most \(C_{c_1}\). There are \(k\) self pairs and \(k(k-1)/2\) capture pairs. Their zeros are preserved. Cartan and transformed Pochhammer remainders contribute only \(O(N\varepsilon_\beta)\), already included.

All displayed costs are bounded by \(CN(k+1)/\beta\) for sufficiently small \(\beta\), since \(k^2\le N(k+1)\). The quadrature total absolute weight is \(\sqrt n\). The measure conversion contributes \(\sqrt{N/n}|\tau|^{-(k+1)}\); the marked Weyl ratio \(n!/N!\) can only decrease it. Combining these bounds with (15) proves (16). The exact defect, inverse determinant, Vandermonde ratio, and measure are all retained.

## Uniform ladder contraction

The exact elliptic identity is

\[
f_{\boldsymbol m}=f_\alpha\prod_iH_i^{m_i}\,C_{\mathrm{com}}^{\ell},
\tag{20}
\]

where \(H_i\) and the common-center multiplier are those in [wall-action.md](wall-action.md), equation (19). They are holomorphic periodic insertions on the core domain. This identity removes all unbounded heights before constructing the base normal form.

There is a useful exact cancellation in their modular prefactors. Write \(h_i=\tau\zeta_i\). The self factor, all capture–core factors, and all capture–capture factors in \(H_i\) have combined prefactor modulus

\[
\exp\left[-\frac{3\pi Ns}{2b}
+2\pi N\operatorname{Im}\zeta_i\right].
\tag{21}
\]

The terms involving \(\sum_j\zeta_j/n\) cancel, and the terms involving inverse-node displacements sum to zero by the core trace constraint. The remaining theta products give

\[
\log|H_i|
\le-\frac{3\pi Ns}{2b}+2\pi c_1N+C_{c_1}+CN\varepsilon_\beta.
\tag{22}
\]

For the common-center factor the corresponding bound is

\[
\log|C_{\mathrm{com}}|
\le-\frac{3\pi n}{2b}\bigl[(k-2)r_0+1/3\bigr]
+2\pi c_1Kk+Cn(k+1)\varepsilon_\beta.
\tag{23}
\]

Because \(r_0\ge\rho\) and \(\rho<1/12\),

\[
(k-2)r_0+1/3\ge\rho(k+1).
\tag{24}
\]

Equations (22)–(24) imply, after decreasing \(\beta_0\) independently of rank and packet size,

\[
|H_i|\le q_N:=e^{-\gamma_\rho N/\beta},
\qquad
|C_{\mathrm{com}}|
\le e^{-3\pi\rho n(k+1)/(4b)}\le1.
\tag{25}
\]

These estimates hold at the inverse quadrature nodes. Large powers are evaluated there only after the signed core has been integrated. No perturbative smallness condition is imposed on \(m_i\log H_i\), and no continuous absolute-value integral is substituted for the core.

## Residue and capacity

Cauchy extraction on \(|h_i|=c_1|\tau|\) and equations (16), (20), and (25) give

\[
|R_{\boldsymbol m}|
\le c_1^k\,|\tau|^{-1}\sqrt N
\exp\left[-\frac{3\sqrt3\pi^3}{2\beta^2}\mathcal A_{N,k}(s)
+\frac{CN(k+1)}\beta\right]q_N^D.
\tag{26}
\]

Thus all but one of the measure powers of \(|\tau|^{-1}\) cancel against the Cauchy radii, even for a growing packet. Higher pole orders create no additional \(\beta^{-D}\) or factorial loss. Using (12), reducing \(\beta_0\) to absorb the second exponent, and bounding \(c_1^k\le1\) proves (5) with (6). Multiplication by \((2\pi i)^k\), if actual contour residues rather than coefficient residues are used, costs only \(e^{O(k)}\) and can be absorbed by the same choice of \(\beta_0\).

The local factor contains \(\Delta(h)^2\), even when the captured particles occupy different ladder heights, while the self-pole orders are \(3(m_i+1)\). Therefore the product residue vanishes unless

\[
3D\ge k(k-3).
\tag{27}
\]

This statement survives analytic core integration: the double zeros are external-only factors, and the remaining core integral is holomorphic on the packet polydisk. It gives the threshold \(D\ge d_k\). The elementary generating-function estimate

\[
\sum_{\substack{m_i\ge0\\ \sum_i m_i\ge d_k}}q_N^{\sum_i m_i}
\le q_N^{d_k/2}(1-\sqrt{q_N})^{-k}
\tag{28}
\]

then bounds the height sum. Since \(k\le\kappa N\), the last factor is uniformly bounded: its logarithm is at most \(2k e^{-\gamma_\rho N/(2\beta)}\). This proves (7).

For \(k\ge4\), the capacity gain alone contributes at least

\[
\frac{\gamma_\rho Nk^2}{24\beta}
\tag{29}
\]

to the negative logarithm. It is stronger than any \(Ck^2\) pair cost and the \(O(k\log N)\) label entropy at large rank. The polynomial gap already controls the \(CN(k+1)/\beta\) base cost, so no packet-size threshold needs to be left implicit.

## Label sum

Even the conservative ordered-label bound is at most \(N^{k+1}\). Actual Weyl factors can reduce it, but are not needed for the conclusion. Uniformly for sufficiently large \(N\) and \(\beta\le\beta_0\),

\[
(k+1)\log N
\le\frac{a_\rho N(k+1)}{2\beta^2}.
\tag{30}
\]

Consequently, summing (7) over marked-label choices and over the entire range \(2\le k\le\kappa N\) gives

\[
\boxed{
\sum_{k=2}^{\lfloor\kappa N\rfloor}
\sum_{\mathrm{label}}\sum_{\boldsymbol m\ge0}|R_{\boldsymbol m}|
\le\frac{C\sqrt N}{\beta}e^{-c_\rho N/\beta^2}.
}
\tag{31}
\]

The physical outlier variable ranges over a compact interval of bounded length, so its subsequent integration preserves the estimate. Equation (31) includes every height of every allowed growing packet attached to that one outlier. It is an estimate of analytic completed packet integrals in a fixed far-wall cell, not an assertion that their sum reconstructs a specified piece of the compact index.

## Scope

The packet-size obstruction is removed for this separated one-outlier configuration: constants are explicit in their growth, the full \(\kappa N\) range is controlled, and both height and label entropy are summable. Combining this result with a compact-contour argument still requires that argument to produce the stated analytic packets, with all boundary chains and any additional exceptional particles retained. Interactions between several marked outliers and the regime in which their wall distance tends to zero remain outside this note.
