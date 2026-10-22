# Uniform filtered bound for the closed root correction

Date: 2026-10-22. The bare closed root-only correction admits a full-\(N\) clump decomposition on four fixed gauge circles. Its compact estimate uses one common conditional mean and a fixed finite-color Fourier cutoff. The resulting filtered bound is uniform in the number of original roots, including a vanishing root fraction, at one fixed temperature and one fixed exterior scalar radius.

The closed pairing is essential. A selected original hard-root chart is not replaced by a full root torus, and its surviving characteristic function is not discarded. The present result therefore gives a new uniform theorem for the closed bare family; it does not prove an overlap of the old restricted-chart estimates by changing their temperature after choosing a root threshold. It also does not estimate a coupled Abel spectator tail.

The exact root pairing and full-\(N\) cover are [closed color root current](double-scalar-closed-color-root-current.md). The signed norm, including its true endpoint matrices, is [finite-color compact core](double-scalar-finite-color-compact-core.md). The scalar action and filter normalization are those of [common-radius filtered assembly](double-scalar-common-radius-filtered-assembly.md). The combined deduction awaits independent review.

## Exact closed object

Let \(r+D=N\), let \(C_h\) denote the positively oriented gauge circle of logarithmic radius \(h\), and put

$$
b=C_{-\delta/2},\qquad
p_{\rm g}=C_{7\delta/8},\qquad
B=C_{9\delta/8}.
\tag{1}
$$

The subscript distinguishes the gauge circle \(p_{\rm g}\) from the physical nome \(p\). Write \(\Omega_N\) for the full symmetric physical density, with all physical pair factors, the regular source \(e^{R_N}\), and the original collective insertion \(B_N\). Keep the original scalar Cartan factor \(c_{\rm sc}^N\) and the single SU abelian division.

The closed root-only correction is

$$
\boxed{
\mathscr R_{N,r}
=
\frac{c_{\rm sc}^{N}}{r!\,D!}
\int_{C_0^r}
\left\langle B^D-(b+B-p_{\rm g})^D,\Omega_N\right\rangle.
}
\tag{2}
$$

The overall abelian division is understood in (2). This is the result of pairing the pointwise root-only identity with the original undeformed root torus. No physical source slot has been removed, and no auxiliary slot has been assigned an original-root Fourier mark.

For a surviving root-chart insertion \(\chi\), the exact statement is instead

$$
\mathscr R_{N,r}[1]
=\mathscr R_{N,r}[\chi]
+\mathscr R_{N,r}[1-\chi].
\tag{3}
$$

A signed chart cover gives its corresponding complete sum, with every flag and face. Equation (3) does not identify either summand with (2). This distinction is preserved throughout the estimate.

Every term of the expansion of (2) is an ordinary product of four possible circles,

$$
\{C_0,b,p_{\rm g},B\}.
\tag{4}
$$

Their total radial span is \(13\delta/8\). Each pairwise radial difference is separated from either scalar log \(\delta\) by at least \(\delta/8\), and equal-level pairs have radial difference zero. Thus every product has the actual scalar guard \(c\delta\), independently of \(r,D,N\).

Relative to the canonical \(1/N!\) normalization, the total absolute coefficient mass at fixed \(r\) is at most

$$
\binom Nr(1+3^D).
\tag{5}
$$

Consequently

$$
\sum_{r=1}^{N-1}\binom Nr(1+3^{N-r})
\le 2^N+4^N.
\tag{6}
$$

The color expansion therefore costs \(O(N)\) in the logarithm. There is no quadratic-rank combinatorial loss.

## One physical mean

Apply the same phase-only full-\(N\) clump cover to every product in (4), while retaining its color labels and factorials. If \(f\) physical slots are external, the remaining \(m=N-f\) angles are conditioned on their actual common mean. Its zero-sum deviations are a coordinate change on this full physical clump.

For a fixed core color occupation \((m_c)\), subtract the weighted mean of the actual radial heights. The resulting color offsets \(a_c\) obey

$$
\sum_c m_c a_c=0.
\tag{7}
$$

All colors use one conditional Fourier variable. The radial compensation factors cancel by (7). There is no separate Fourier variable conjugate to a sparse original-root subset and no residual Gaussian width proportional to \(1/r\).

The finite-color compact theorem keeps the actual first-layer exposure, the common cleared signed core, and all endpoint curtains. In the low-Fourier range, color defects have a common \(O(f)\)-dimensional row support. The endpoint matrices remain in the determinant even though their norms are exponentially small in the retained rank. In the high-Fourier range, the original colored intervals are shifted relative to their own radial heights. The endpoint zero count depends on the fixed number \(S\le4\) of colors, not on their smallest occupation.

This produces a cutoff depending on \(S\) and the fixed geometry. It is independent of \(r/N\). In particular, an empty or sparsely occupied color does not require a new temperature threshold.

Under the parameter conditions below, the sparse-clump estimate has the form

$$
\log\frac{\|\mathcal K_f\|}{|\mathcal M_N|}
\le
-\frac{cNf b_0^2}{\beta^2}
+C f^2\left[\beta^{-2}+\log(C/\delta)\right]
+C f\log(N/\beta\delta)
+C_{\beta,\delta}N+O(\log N),
\tag{8}
$$

where \(\mathcal M_N=\exp[(N^2-1)\mathcal F]\), and \(b_0>0\) is the fixed mean-margin scale. The smaller cover width is denoted by \(a_0\). The source in (8) is still the full-\(N\) physical source, rather than a rank-reduced source inserted after taking absolute values.

After summing the actual sparse-clump coefficient mass and the color coefficients, (8) gives

$$
\left|\sum_{r=1}^{N-1}\mathscr R_{N,r}\right|_{\rm local}
\le
|\mathcal M_N|\exp[o_{\beta,\delta}(N^2)].
\tag{9}
$$

No exact cancellation of the \(f=0\) term is needed for (9). Its signed compact norm is enough for the subsequent scalar-filter gain.

The complement of the full-\(N\) clump cover has actual pair variance at least \(c\kappa a_0^2N^2\). This estimate involves all physical slots. It does not use a lower bound on the original-root fraction.

## Parameter condition without a root threshold

Let \(\gamma_{\rm chem}>0\) be the fixed chemical-complement gap, and let

$$
\mathcal L_\beta(\delta)
=C_1\beta+C_2\frac{\delta}{\beta}
+C_3(1+\Lambda_{\rm cen})\delta
+C_4\beta^2\log(C_5/\delta).
\tag{10}
$$

This is the fixed-regulator absolute allowance for the full physical source, the four-color rational kernel, and the unchanged collective insertion. The balanced nome is \(q=tuw/p\), so the \(\delta/\beta\) term is retained.

A sufficient hierarchy is as follows.

| Condition | Role |
| --- | --- |
| Fix \(S\le4\), the geometric widths, and the finite-color Fourier cutoff. | These choices precede any root population. |
| Choose \(\kappa>0\) small enough for the compact rank reserve and collective plateau. | This is an optional sparse-clump decomposition threshold. |
| Choose \(\beta<\beta_{\rm comp}\) within the fixed analytic and physical light-core reserve. | This is a genuine temperature threshold, independent of \(r/N\). |
| Require \(0<\delta<c_{\rm src}\beta\). | Every colored contour and the balanced nomes retain their source margin. |
| Require \(C\kappa[1+\beta^2\log(C/\delta)]<cb_0^2\). | The \(f^2\) term of (8) is absorbed for \(f\le\kappa N\). |
| Require \(\mathcal L_\beta(\delta)<c\min(\kappa a_0^2,\gamma_{\rm chem})\). | The actual diffuse and chemical complements remain suppressed. |
| Require \(0<\delta<A/(2B_{\beta,\omega})\), where \(A=A_1+A_2>0\). | The original scalar filters give a positive outward gain. |

The compact temperature threshold includes the physical condition \(\beta<cb_0^2\), the endpoint reserve \(b_0/\beta\gg r_0+\Lambda_S\), the unused modular-width condition \(h_{\rm an}-CR_{\max}\gg1+\Lambda_S+\Lambda_S^2+r_0^2\), and the original small Gaussian-source norm. Here \(r_0,\Lambda_S\) are fixed local-box and Fourier-cutoff constants. These are genuine temperature conditions; choosing a smaller \(\kappa\) does not replace them.

The compact threshold may depend on the chosen geometry and rank reserve. There is no condition of the form \(\beta<c\eta\), no cutoff of order \(N/\eta\), and no requirement to choose \(\eta\) from an already temperature-dependent migration estimate.

The hierarchy is nonempty for each fixed positive dressing \(A\). On the same compact high-density face family as the original filtered assembly,

$$
B_{\beta,\omega}=O(\beta^{-4}).
\tag{11}
$$

Choose the geometry and a sufficiently small fixed \(\kappa\), and set

$$
\delta=c_0\beta^5\min(1,A)
\tag{12}
$$

with fixed sufficiently small \(c_0>0\). As \(\beta\downarrow0\), the source ratio \(\delta/\beta\), the allowance (10), and \(\beta^2\log(C/\delta)\) all tend to zero. The scalar action condition follows from (11). Thus one sufficiently small temperature satisfies all conditions simultaneously, with no root-fraction input.

At an already fixed temperature, the logarithmic complement term still restricts sufficiently small dressing. The present argument does not remove that separate fixed-temperature limitation.

## Global scalar filter

The four-circle expression is holomorphic on the same narrow exterior scalar cone as the bounded-base current. The whole closed scalar pairing can therefore be transported to the single radius \(\delta\) before any chemical or clump decomposition. The source width in that homotopy remains \(O(\delta)\), independently of \(D\).

Keep the original scalar filters with midpoint charges
\(\Lambda_i=N^2(\alpha_{0,i}+A_i)+O(1)\), and the original transverse extraction weight

$$
W_{\perp,N}=\exp[(a+b)n_3+a n_4],\qquad
\mathcal E_N=(N^2-1)P_0+\log W_{\perp,N}.
\tag{13}
$$

The physical reference slope is \(\alpha_{0,i}\), including the balanced-nome variation. Combining the exact exterior filter modulus with (9) yields on the dominant chemical boxes

$$
\left|
\sum_r\mathfrak F_N(\mathscr R_{N,r})
\right|_{\rm local}
\le
\exp\!\left[
\mathcal E_N
-N^2\{A\delta-B_{\beta,\omega}\delta^2\}
+o(N^2)
\right].
\tag{14}
$$

On the actual diffuse and chemical complements, the scalar filter moduli are at most one. The corresponding quadratic gaps therefore survive the original transverse extraction.

It follows that

$$
\boxed{
\left|
\sum_{r=1}^{N-1}\mathfrak F_N(\mathscr R_{N,r})
\right|
\le
\exp[\mathcal E_N-c_*N^2+o(N^2)],
\qquad c_*>0.
}
\tag{15}
$$

For example, after fixing the allowances in the table, \(c_*\) may be chosen as the minimum of \(A\delta/2\), the surviving full-\(N\) diffuse gap, and the surviving chemical gap. The estimate is uniform over every \(r\) at the same chosen \(\beta,\delta\).

## Scope of the advance

The old migrated estimate gives a threshold of size \(A\delta\beta^2\), while the old fixed-marked-fraction proof has temperature and Fourier conditions depending on that fraction. Selecting a new fraction after fixing the temperature did not establish an overlap. Equations (2) and (15) avoid that comparison for the closed bare family by using a different conditional coordinate system and a finite-color compact theorem.

For an individual hard root chart, the predicate and its transported faces remain part of the problem. A uniform estimate for (2) cannot be distributed among the terms of (3) by taking absolute values. The earlier chartwise estimates retain their stated scope.

Likewise, inserting the root-only correction into a current convolution with \(P_{D-k}(C)\) does not turn that spectator current into a scalar multiplier. The complete central-frontier tail retains its source couplings, new forward providers, and outer levels. Its new boundary-state renewal is a separate operator construction, not an application of (15).

The conclusion here is therefore the uniform filtered estimate for the explicitly closed root-only current, with its fixed-temperature conditions made simultaneous and independent of the root fraction. It does not close the full Abel restoration or the complete joint-polar endpoint.
