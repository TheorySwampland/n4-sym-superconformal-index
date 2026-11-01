# Negative thermal-OPE mass bound

Research date: 2026-11-01 UTC. Status: exact sufficient criterion; its quantitative hypotheses are not established for the specified SYM sequence.

## Criterion

Use the exact dimension-grouped coefficients and branch prescribed in [problem 117](../input/117-finite-n-thermal-bounce-polynomial-bound.md). At $r_b=1/\sqrt2$, define

$$
V_N^-(r_b)=\sum_{\delta>0}(-a_{\delta,N})_+r_b^\delta,
\qquad (x)_+=\max(x,0).
$$

Suppose $V_N^-(r_b)<\infty$. Convergence of the real dimension-ordered OPE then implies finiteness of its positive mass $P_N(r_b)=\sum_{\delta>0}(a_{\delta,N})_+r_b^\delta$, since the finite partial sums satisfy $P_N(L)-V_N^-(L)\to H_N(r_b)-1$. Thus the OPE is absolutely convergent at this radius, and

$$
1+P_N(r_b)-V_N^-(r_b)=H_N(r_b).
$$

The prescribed continuation multiplies each term by $e^{3\pi i\delta/4}$. Taking absolute values gives the exact estimate

$$
\boxed{\left|H_N^\gamma(z_b)\right|\le H_N(r_b)+2V_N^-(r_b).}
$$

This estimate uses the bounce radius itself. It incurs neither an auxiliary-radius loss nor the additional exponent $1/2$ in the original moving-radius Abel criterion. Polynomial bounds on both terms on the right would prove the proposition.

Spectral positivity makes $H_N(r_b)>0$, but does not bound its rank dependence. Physical-sheet KMS reflection gives only

$$
H_N(r_b)=\left(\frac{r_b}{1-r_b}\right)^6H_N(1-r_b)
=(1+\sqrt2)^6H_N(1-r_b),
$$

where $(1+\sqrt2)^6=99+70\sqrt2$. This relates two real physical points; it does not replace the prescribed off-strip endpoint by a KMS image.

## Quantitative hypothesis

One sufficient package, with all constants and exponents independent of $N$, is:

* $H_N(r_b)\le A c_N^{p_{\rm phys}}$.
* Negative grouped coefficients occur only at dimensions $\delta\le D_N$, with $D_N\le Bc_N^\alpha$.
* Their cumulative weighted mass obeys

    $$
    \sum_{\substack{0<\delta\le L\\a_{\delta,N}<0}}|a_{\delta,N}|r_b^\delta
    \le A'c_N^q(1+L)^s,
    \qquad 0\le L\le D_N.
    $$

Then $V_N^-(r_b)\le A'c_N^q(1+D_N)^s$, and the target holds with $p=\max\{p_{\rm phys},q+\alpha s\}$. The physical input in the problem does not include any of these uniform estimates.

An eventual-sign theorem at each fixed rank supplies no uniform bound on $D_N$ or on the negative mass below it. Even a polynomial $D_N$ does not control that mass: the [spectral obstruction](spectral-obstruction.md) exhibits exponential intermediate weights despite a polynomial positivity threshold. Likewise, a polynomial estimate for each individual operator combined with a polynomial cutoff is insufficient unless the number of contributing operators or their grouped weighted mass is also controlled. Finitely many radial states below each fixed cutoff does not supply this uniform counting estimate.

## Relation to smoothing

The criterion takes absolute values and therefore loses cancellation between nearby dimensions. For coefficients $b_d=1/\eta$ and $b_{d+\eta}=-1/\eta$, the negative mass diverges as $\eta\to0$, whereas their analytically continued combination can remain finite. The [Riesz criterion](riesz-bound.md) can preserve this cancellation.

This issue is relevant to the external dimension three: planar stress dimensions $4n$ coincide with classical double-trace dimensions $6+2k$ when $k=2n-3$. A finite-rank splitting can resolve a logarithmic resonance into nearly coincident contributions. This motivates smoothing; it does not establish an estimate for the exact coefficients. Clusters involving higher-order divided differences can require higher smoothing order, so a fixed order uniform over the full spectrum is a separate quantitative requirement.

## Source boundary

* [Komargodski, arXiv:2609.31309v2](../input/arxiv-2609.31309v2/source/Mainv2.tex), source lines 300–370, supplies the dimension-ordered Abel estimate and a heuristic crossover discussion. Lines 470–527 give the Hilbert-space norm estimate; its thermal exterior norm has expected exponential rank dependence. Neither yields the negative-mass estimate above for SYM.
* [Marchetto–Miscioscia–Pomoni, arXiv:2312.13030v2](../input/arxiv-2312.13030v2/source/1db.tex), source lines 316–421, discusses fixed-theory Tauberian asymptotics and an eventual-sign threshold without uniform rank dependence. Appendix E, lines 1021–1076, explains why individual-coefficient extraction needs stronger remainder control than the integrated Tauberian asymptotic.
* [Guo–Li–Shen, *Thermal Polyakov bootstrap*, arXiv:2609.28627v1](https://arxiv.org/html/2609.28627v1), Appendix A.2, requires a summable majorant before exchanging spectral and image sums. Section 5 leaves convergence and stability of the regulated reconstruction open. This is a possible framework for organizing cancellations, not an available uniform bound.
* [Barrat et al., *Analytic thermal bootstrap in momentum space: From thermal OPE to QNMs*, arXiv:2607.24919v1](https://arxiv.org/html/2607.24919v1), Section 2.2 and the discussion near Eq. (2.37), treats heavy data as averaged coefficients near classical dimensions. Such averages need not equal exact finite-rank coefficients. The source also distinguishes zero spatial separation from zero spatial momentum.

The last two sources were consulted online on the research date. Their findings suggest that smoothed spectral data may be a useful object to estimate, but no rank-uniform bound for this SYM observable was obtained.
