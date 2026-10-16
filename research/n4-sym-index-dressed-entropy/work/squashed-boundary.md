# Squashed compact boundary

Date: 2026-10-17. This note proves the actual endpoint and high-frequency estimates for the physical chiral core at complex squashing near one. The electric completion is the full physical Gaussian decay line. It stays between the two pole families even when a light mass lies beyond a compact endpoint. Consequently no moving cutoff, pole detour, or new flavor is needed for the boundary recursion.

The source-free estimates are unconditional. They also hold for finite Laurent cutoffs of the one-body source. A final conditional statement specifies the remaining signed completed-minor norm and shows how to remove the cutoff on the actual compact contour. It never completes an infinite analytic one-body source. The completed flavor estimate used as its source-free starting point is [squashed-wall.md, equation (33)](squashed-wall.md); that scalar identity alone does not estimate the Laurent cross-vector insertion created by a release.

## Physical line

Use the periods, hyperbolic gamma, and squashed Vandermonde of squashed-wall.md. Write
\[
v=1-i\kappa,\qquad \kappa\in[\kappa_-,\kappa_+]\Subset(0,\infty),
\qquad h_v(z)=\Im z+\kappa\Re z.
\tag{1}
\]
The angle interval is a fixed neighborhood of \(\kappa=1/\sqrt3\). Shrink the period neighborhood so that
\[
h_v(\omega_1),\ h_v(\omega_2),\ h_v(2\omega/3)\ge c_0>0.
\tag{2}
\]
The original physical light masses have the form
\[
m_e=2\omega/3-\sigma_ev x_e,\qquad
\sigma_e\in\{+1,-1\},\qquad x_e\in\mathbb R,
\qquad Q_x=\sum_{e=1}^f(1+x_e^2).
\tag{3}
\]
Fixed sufficiently small complex perturbations of these masses are allowed. Put \(Q_x=0\) when \(f=0\). Let
\[
n_0=N-h,\qquad M=N-v_{\rm wall},\qquad
K=M-f/2\asymp N,\qquad f\le C_fh,
\tag{4}
\]
with \(h/N\) and \(f/N\) sufficiently small. The symbol \(v_{\rm wall}\) is the integer count of crossed heavy flavor walls and is unrelated to the complex direction \(v\).

The fixed actual core segment and its completion are
\[
\mathcal S=v[-B_-,B_+],\qquad
\mathcal C=v\mathbb R,\qquad
\mathcal E=\mathcal C-\mathcal S.
\tag{5}
\]
Assume
\[
B_\pm\ge A_0\ge1,\qquad
B_\pm,\ \max_e|x_e|\le C_AA_0,
\qquad A=1+\max(B_-,B_+,\max_e|x_e|)\asymp A_0.
\tag{6}
\]
In the physical chart, \(A_0\asymp D/\beta\). Both components of \(\mathcal E\) have \(|u|\ge A_0\) when \(x=vu\).

For a fundamental flavor, the poles in the electric variable are
\(x=vx_e-2\omega/3-r\omega_1-t\omega_2\); for an antifundamental flavor they are the reflected family. Their transverse coordinates are strictly negative and strictly positive, respectively, by (2). Thus the whole line \(v\mathbb R\) is pole-free, regardless of the size or sign of \(x_e\). The homotopy \(x_e\mapsto sx_e\), \(0\le s\le1\), preserves this separation. At zero displacement the line is an admissible electric Gaussian ray for the BCC identity. Uniform sectorial gamma asymptotics give total quadratic decay when \(K>f/2\), so connectors at infinity vanish throughout the homotopy. Hence (5) is the same pole-continued electric cycle as in squashed-wall.md. A finite Laurent insertion changes only the linear growth at infinity and preserves this conclusion.

This observation avoids the interior-mass condition attached to the oblique endpoint construction in that note. It does not continue an arbitrary annular analytic source to infinity.

## Uniform gamma and density bound

Choose a fixed sufficiently small \(\eta_0>0\). For \(x=v(u+it)\), \(|t|\le\eta_0\),
\[
h_v(m_e+\sigma_ex)
=h_v(2\omega/3)+\sigma_e(1+\kappa^2)t.
\tag{7}
\]
This lies in a compact subinterval of \((0,h_v(2\omega))\), independently of the displacement \(x_e\). The strip is pole-free. Uniform sectorial asymptotics, together with boundedness on its bounded part, imply
\[
\log|\Gamma_b(m_e+\sigma_ev(u+it))|
\le C\bigl(1+(u-x_e)^2\bigr)
\le C(1+u^2+x_e^2).
\tag{8}
\]
The constants are uniform on a fixed small period neighborhood. The sectorial asymptotic used here is the one cited in squashed-wall.md from [van de Bult, Theorem 5.2.6](https://pure.uva.nl/ws/files/4364984/53985_vdbult_tekst.pdf).

At real \(u\), the Gaussian and physical FI parameter \(L=\ell/v\), \(\ell\in\mathbb R\), satisfy
\[
\Re(-\pi iKv^2u^2)=-2\pi\kappa Ku^2,
\qquad |e^{-\pi iLvu}|=1.
\tag{9}
\]
Consequently, for \(f/N\) small,
\[
\left|e^{-\pi iKx^2-\pi iLx}
\prod_e\Gamma_b(m_e+\sigma_ex)\right|
\le \exp(CQ_x-cNu^2),\qquad x=vu.
\tag{10}
\]
In particular, on either tail \(u=\pm(B_\pm+t)\), \(t\ge0\), this retains all three losses \(-cNB_\pm^2\), \(-cNB_\pm t\), and \(-cNt^2\).

Let \(\mathcal V_{\rm phys}\) be the exact vector interaction with the original \(h\) physical external coordinates, whose transformed size is \(O(\beta^{-1})\). The elementary bound on \(\sinh\) gives
\[
\begin{aligned}
\log|\mathcal D_{n_0,b}(x)|&\le CN^2+CN\sum_i|u_i|,\\
\log|\mathcal V_{\rm phys}(x)|&\le CNh/\beta+Ch\sum_i|u_i|.
\end{aligned}
\tag{11}
\]
The same bounds hold on the fixed-width rectangles in (7), with another \(CN^2\) constant. Include the original light scalar \(\mathcal L_{n_0}\) at most once. Its modulus is at most \(e^{CNQ_x}\). Absorbing the linear terms in (11) into the Gaussian proves the full original-density bound
\[
|\mathcal L_{n_0}\mathcal F_\ell(x)|
\le \exp\left[CNQ_x+CN^2+CNh/\beta-cN\sum_{i=1}^{n_0}u_i^2\right]
\tag{12}
\]
on every product of actual compact segments and physical exterior tails. No remaining minor has been given a new trace constraint or a new light extraction.

## Finite one-body cutoff

Write \(z=e^{2\pi bx}\), \(w=e^{2\pi x/b}\). Preserve separate alphabet factors,
\[
g_N(z)=\sum_{|m|\le dN}g_mz^m,
\qquad k_N(w)=\sum_{|m|\le dN}k_mw^m,
\tag{13}
\]
where floors at the endpoints are understood and \(d>0\) is fixed. Suppose
\[
\sum_m|g_m|e^{\mathfrak h|m|}\le e^F,
\qquad \sum_m|k_m|e^{\mathfrak h|m|}\le e^G.
\tag{14}
\]
The weight \(\mathfrak h\) is an annular Fourier width, not a holonomy displacement. There is a fixed \(C_0\) such that the mode growth on the physical line is at most \(C_0|m||u|\). For every fixed \(\varepsilon>0\), if \(\mathfrak h\ge C_\varepsilon d+1\),
\[
C_0|m||u|-\mathfrak h|m|
\le \varepsilon Nu^2
\quad (|m|\le dN).
\tag{15}
\]
Indeed the maximum of the left side minus \(\varepsilon Nu^2\) over \(u\) is at most \(C_0^2m^2/(4\varepsilon N)-\mathfrak h|m|\le0\). Applying (14) and choosing \(\varepsilon\) small proves (12) with the insertion \(\prod_i g_N(z_i)k_N(w_i)\), the added constant \(n_0(F+G)\), and a smaller Gaussian rate.

On the finite rectangles \(|u|\le\max B_\pm\), \(|t|\le\eta_0\), the stronger condition
\[
\mathfrak h\ge C_1(A+1)+1
\tag{16}
\]
gives \(|g_Nk_N|\le e^{F+G}\). These estimates are uniform in rank and cutoff degree. In particular, the object completed on \(\mathcal C\) is the Laurent polynomial \(g_Nk_N\), not the exponential of a truncated logarithm.

The distinction between the two alphabets matters for algebraic vanishing. A product of separately symmetric Laurent functions of \((z_i)\) and \((w_i)\) is the insertion class supplied by the finite loop identity. A general simultaneous symmetric function of the pairs \((z_i,w_i)\) need not belong to it. Separate cutoffs in (13) preserve the required class.

## Fixed-flavor recursion

At a node with already fixed coordinates \(X\), let \(T_m(X;\ell)\) be the integral of the original density over \(\mathcal S^m/m!\), and let \(A_m(X;\ell)\) be its integral over \(\mathcal C^m/m!\). Since \(\mathcal C=\mathcal S+\mathcal E\), the exact identity is
\[
T_m(X;\ell)=A_m(X;\ell)
-\sum_{r=1}^m\frac1{r!}
\int_{\mathcal E^r}T_{m-r}(X,Y;\ell)\,d^rY.
\tag{17}
\]
Every integral is absolutely convergent for the finite cutoffs by (12)–(15). The same completion works at every node: evaluating the cross Vandermonde at a released point creates an entire finite Laurent insertion and no new gamma poles. Thus the original \(f\), masses, \(M\), and \(K\) stay fixed. Only
\[
m=n_0-j,\qquad H_j=M-m=H_0+j
\tag{18}
\]
changes after \(j\) releases. The original scalar \(\mathcal L_{n_0}\) is not replaced by \(\mathcal L_m\). If a completed theorem is normalized with \(\mathcal L_m\), its ratio to the original scalar must explicitly be retained; its logarithm is \(O(jQ_x)\).

A history of nonempty release batches has coefficient \(\prod_\nu1/r_\nu!\). At total release count \(j\), their sum is
\[
\sum_{r_1+\cdots+r_s=j}\frac1{r_1!\cdots r_s!}
=[z^j]\frac1{2-e^z}\le C^j.
\tag{19}
\]
Both exterior components are included. Half of the Gaussian has one-coordinate integrals at most \(C/\sqrt N\) on \(\mathcal S\) and \(C(NA_0)^{-1}e^{-cNA_0^2}\) on \(\mathcal E\). The other half retains \(-cNjA_0^2\). Stop (17) when \(j\ge\kappa_{\rm tail}N\). Summing all terminal histories with total \(j\), and any FI window of length \(O(NA_0)\), gives
\[
|\mathfrak D_j|
\le\exp\left[CNQ_x+CN^2+CNh/\beta+n_0(F+G)-cNjA_0^2\right].
\tag{20}
\]
The term \(CN^2\) absorbs the Weyl factors, history count, finite FI length, and normalization by the pure completed partition function. It is harmless at dense stopping for sufficiently large \(A_0\). The mass allowance is still proportional to the original \(f\), since \(Q_x\le CfA^2\).

For \(H_j<0\), the uninserted completed functional vanishes by squashed-wall.md. A released minor is inserted by its cross Vandermonde, so this scalar fact cannot be applied to it. One must use the finite separately symmetric Laurent overfilled identity or retain the completed-minor estimate as an assumption in that range. In neither case does vanishing of a completion imply vanishing of the actual compact minor: its exterior terms in (17) remain.

## Affine trace

Let the physical trace target be \(T=vt\), \(t\in\mathbb R\). With induced holomorphic hyperplane measure, Fourier projection on the original actual compact domain is
\[
\mathcal J_T=\frac{\sqrt{n_0}}{2v}
\int_{\mathbb R}e^{\pi i\ell t}
Z_{\mathcal S}(\ell/v)\,d\ell.
\tag{21}
\]
This follows from \(d_{H}u=\sqrt{n_0}\,\delta(\sum u_i-t)d^{n_0}u\) and \(\frac12\int e^{\pi i\ell s}d\ell=\delta(s)\). The complex scaling contributes the factor \(1/v\). In particular the global affine Fourier factor has modulus one.

The light extraction before imposing trace includes the linear factor \(e^{\pi i d_m\sum_i x_i}\), where
\[
d_m=D_m-\chi\omega
=-\chi\omega/3-v\sum_ex_e.
\tag{22}
\]
Choose the single trace-equivalent extension \(\mathcal L_{n_0}e^{\pi i d_mT}\) times the gamma density in (21). This agrees with the physical density on the target hyperplane. Keep this entire scalar outside every recursion history. Equivalently one can keep the linear factor in every original one-body weight and shift its FI parameter; the two conventions must not be mixed.

The exact extra modulus is \(e^{-\pi\Im(d_mT)}\), with
\[
-\pi\Im(d_mT)\le C|t|\sqrt{fQ_x}.
\tag{23}
\]
After fixing exterior coordinates, the residual target \(t-\sum X_i/v\) is not assigned a new Fourier projection. The original phase and the original released one-body factors remain in (17). This rule also covers more general complex release contours, on which that residual target would cease to be real.

## Actual high-frequency curtain

The preceding completion is used only at low FI. High FI is estimated on the actual finite interval, before any completion. On the pole-free rectangle (7),
\[
\begin{aligned}
\Re[-\pi iKv^2(u+it)^2]
&=-2\pi\kappa K(u^2-t^2)
+2\pi K(1-\kappa^2)ut\\
&\le-cNu^2+CN.
\end{aligned}
\tag{24}
\]
Small \(f/N\) absorbs the quadratic gamma cost from (8). Shift each actual \(u\)-interval by \(-i\eta_0\operatorname{sgn}\ell\), retaining both endpoint curtains. For a prescribed term with \(j\) curtains, write their heights as \(s_i\in[0,\eta_0]\). The exact FI modulus is
\[
\exp\{-\pi|\ell|[\eta_0(n_0-j)+\sum_i s_i]\}.
\tag{25}
\]
There are \(\binom{n_0}j2^j\) prescribed terms, all retaining the original \(1/n_0!\). The density and cutoff bounds above give each term the bound
\[
e^{\mathcal B-cN\sum_{i\in\mathrm{curtain}}B_{\delta_i}^2}
e^{-\pi\eta_0(n_0-j)|\ell|}
\min\{\eta_0,(\pi|\ell|)^{-1}\}^{j},
\tag{26}
\]
where
\[
\mathcal B=CNQ_x+CN^2+CNh/\beta+n_0(F+G)-\pi\Im(d_mT).
\tag{27}
\]
For \(j\le n_0/2\), the shifted intervals supply the integrable FI exponential. For \(j>n_0/2\), use
\(\int_\Lambda^\infty\ell^{-j}d\ell=\Lambda^{1-j}/(j-1)\), including the all-curtain term. With \(\Lambda=qNA_0\), summing all terms proves
\[
\boxed{
\frac{\sqrt{n_0}}{2|v|}
\int_{|\ell|\ge\Lambda}
|\mathcal L_{n_0}e^{\pi i d_mT}Z_{\mathcal S}(\ell/v)|\,d\ell
\le e^{\mathcal B}
\left(e^{-cN^2A_0}+e^{-cN^2A_0^2}\right).
}
\tag{28}
\]
The bound is uniform in the real affine target apart from its explicitly retained light scalar. Both endpoint curtains are indispensable. The finite rectangles lie in the spare physical bracket strip when \(\beta\ll D\).

## Conditional signed norm

For clarity, here is one sufficient remaining analytic input. It is stronger than the scalar uninserted theorem. Let \(j\) fixed coordinates lie on \(\mathcal E\), let \(r\) additional marked coordinates lie on \(\mathcal S\), and complete the other \(m=n_0-j-r\) variables with the finite one-body factors (13). Keep the original density, all physical and released cross vectors, and the original light scalar. A sufficient completed-minor estimate, at \(|\ell|\le\Lambda\), is
\[
\begin{aligned}
\log\frac{|\mathcal A_m(X;\ell)|}{|Z_{\rm pure}(M)|}
\le{}&\mathcal B_0+CN(j+r)A
+C\bigl[2h(j+r)+(j+r)^2\bigr]A^2\\
&+\Psi_{h+j+r}(F,G)
-cN\sum_{i\in\mathrm{tail}}u_i^2-c\ell^2,
\end{aligned}
\tag{29}
\]
where the scalar values of the one-body factors at marked coordinates may be kept outside, and
\[
\begin{aligned}
\mathcal B_0&=CNf\max_e|x_e|^2+CNh/\beta+Ch^2/\beta^2,
\\
\Psi_s(F,G)&=C(F^2+G^2)+Cs(F+G).
\end{aligned}
\tag{30}
\]
The affine scalar in (23) can either remain exact outside (29) or be added once to its right side. Equation (29) is required throughout the negative-
\(H=M-m\) range as well, unless the applicable finite inserted overfilled identity sets that completed term to zero. No inverse moment minor or positive majorant of an oscillatory completed core is implicit in this hypothesis.

For \(j=r=0\), \(F=G=0\), and no physical cross-vector insertion, the flavor-count part of (29) follows from squashed-wall.md. The statement with cross vectors and finite one-body fields remains a distinct signed norm problem. Thus the boundary estimates do not claim to solve that problem.

At \(r=0\), (17), (20), (28), and (29) give the actual compact bound after absorbing the \(j\)-dependent costs into \(-cNjA_0^2\). It is enough that \(h/N\) and \(\kappa_{\rm tail}\) are small fixed constants, and that \(A_0\) is large. The original flavor cost is paid once per terminal term, never once per recursion step.

## Compact removal of the cutoff

Suppose the desired separate one-body factors \(g=e^f\), \(k=e^q\) satisfy (14) before truncation. If \(\mathfrak h-C_1A=s>0\), their omitted parts on the actual compact rectangle obey
\[
|g-g_N|\le e^{F-sdN},\qquad
|k-k_N|\le e^{G-sdN}.
\tag{31}
\]
Minor changes in the rate absorb the floor in (13). Expand the original compact product into retained and omitted factors. Every coordinate bearing at least one omitted factor is marked and kept on \(\mathcal S\); only unmarked low-mode coordinates are completed. A marked coordinate therefore gains \(e^{-sdN}\), increases the remaining rank deficit by one, and never asks for an analytic continuation of its omitted factor to infinity. The exact assignment count is bounded by the usual binomial factors and \(3^r\), with the original Weyl normalization retained.

Use a separate stopping fraction for these marked coordinates:
\[
\kappa_{\rm mark}=c_{\rm mark}\beta/D^2,
\qquad r\le\kappa_{\rm mark}N,
\qquad s\asymp\beta^{-1},\quad A\asymp D/\beta.
\tag{32}
\]
It is not the physical external fraction or the tail-release fraction. For \(r\) below this threshold,
\[
hrA^2\le Cc_{\rm mark}Nh/\beta,
\qquad
r^2A^2\le Cc_{\rm mark}Nr/\beta,
\qquad
NrA\le CDNr/\beta.
\tag{33}
\]
The first term fits the existing lower-order allowance. Choose \(D\) small and then \(c_{\rm mark}\) small so that the other two are absorbed by the omitted-mode loss \(sdNr\). Mixed \(jrA^2\) terms are absorbed by the physical tail loss, or by the corresponding \(Nj/\beta\) allowance. This imposes no upper bound of order \(\beta/D^2\) on the original external fraction.

For fields restricted to \(F+G\le\lambda N\), with fixed \(\lambda\), the extra \((j+r)(F+G)\) costs are absorbed for sufficiently small \(\beta\). At marked stopping, the direct compact bound (12) and (31) gives a loss of order
\[
-sdN\,\kappa_{\rm mark}N
\le-cd c_{\rm mark}N^2/D^2.
\tag{34}
\]
It dominates the \(CN^2+n_0(F+G)\) direct baseline when \(D\) is small, while the original \(CNfA^2\) allowance remains available. Dense tail stopping is still governed by (20). Thus the same signed fixed-coordinate estimate (29), together with the direct bounds proved here, controls all retained and omitted compact terms. An HS application can handle \(F+G>\lambda N\) with its separate Gaussian large-field bound; that step is not an assertion about an infinite completed analytic source.

The order of choices can therefore keep the diffuse external hierarchy intact: fix the angle and analytic constants, take \(D\) small, choose the physical external and tail fractions as required by the global action, take \(\beta\) sufficiently small, and finally set the independent marked fraction (32). All parameters are fixed before the large-rank limit.

## Period neighborhood and scope

The source-free bounds above hold on a fixed small period disk. The completed flavor bound may require the smaller disk \(|\log b|<r_A\asymp A^{-1}\) from squashed-wall.md. One may choose a working radius \(r\le r_A/8\); four-radius neighborhoods of centers with \(|\log b_0|\le r\) then stay strictly inside that disk. The quadratic-irrational period circle used in the wall proof remains an outer circle of radius comparable to \(A^{-1}\), and its constants do not depend on rank. Shrinking the final neighborhood at fixed \(\beta,D\) causes no conflict with that construction.

The actual compact pole geometry, both exterior tails, fixed-flavor recursion, dense stopping, affine trace, and all high-FI curtains are established here for the uninserted density and for the finite Laurent cutoff class. The only signed analytic input in the conditional extension is the completed fixed-coordinate norm (29), in the appropriate separate-alphabet insertion class. Its source-free scalar special case does not by itself supply it. No conclusion about the full elliptic compact core is drawn without that input or an alternative direct compact theorem.
