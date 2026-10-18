# Full physical-density saddle diagnostic

Date: 2026-10-18. A six-start search at $N=8$ finds two numerical critical points of the full symmetric physical density. This is a distinct diagnostic from the frozen ordered Hall–Littlewood search. The search stops at these six starts: no larger rank, pressure extrapolation, or contour-participation claim is made. The [script](finite-beta-physical-saddle.py) and [data](finite-beta-physical-saddle.json) preserve the calculation.

## Density

Retain $\beta=\pi/\sqrt{15}$, $\delta=\beta/64$, $p=e^{-\beta-i\pi/5}$, $t=e^{-\delta+2\pi i/5}$, and $b=p e^{4\pi i/5+\delta/2}$. With $R_N$ and $A$ exactly as in [finite-beta-oriented-contour.md](finite-beta-oriented-contour.md), use

$$
W_N(w)=\prod_{i<j}
\frac{(1-e^{w_i-w_j})(1-e^{w_j-w_i})}
{(1-te^{w_i-w_j})(1-te^{w_j-w_i})}
\exp(R_N-A).
\tag{1}
$$

The original-cycle index is $[N!(1-t)^{N-1}]^{-1}\oint W_N$. For each pair, the scalar force is $h(d)-h(-d)$, where $h(d)=-e^d/(1-e^d)+te^d/(1-te^d)$. Its Hessian weight is $h'(d)+h'(-d)$. Every regular-source Fourier mode and the diagonal trace contribution are retained through the exact product evaluator of [finite-beta-hl-saddle.md](finite-beta-hl-saddle.md).

## Critical point

Four starts converge to the primary point. Its positive-half coordinates are

$$
\begin{aligned}
w_5&=0.0392716071091375+0.0491136452582552i,\\
w_6&=0.1208830725620024+0.1476305122525889i,\\
w_7&=0.2140425501821129+0.2465890010112187i,\\
w_8&=0.3426912727150088+0.3415109459420756i,
\end{aligned}
\qquad w_{9-j}=-w_j.
\tag{2}
$$

Two rotated starts converge to a second reflection-symmetric point, whose endpoint is $w_8=0.3989404643865764+0.3945753688681691i$.

| Quantity | Primary point | Second point |
| --- | --- | --- |
| Maximum force residual | $3.6\times10^{-14}$ | $2.7\times10^{-14}$ |
| Radial span | $0.685382545$ | $0.797880929$ |
| Regular-source margin | $0.119436036$ | $0.006937652$ |
| Minimum collision-factor modulus | $0.120907274$ | $0.123282723$ |
| Minimum scalar-denominator modulus | $0.641659027$ | $0.635505226$ |
| $\Re\log W_8/64$ | $1.619420891$ | $1.621590673$ |
| Including the physical normalization | $1.436718944$ | $1.438888726$ |
| Reduced complex-Hessian condition number | $3.438$ | $4.491$ |

The normalization in the table adds $[-\log(8!)-7\log|1-t|]/64$. These are density actions, not evaluated saddle contributions or index pressures.

Both angular Hessians have four negative and three positive eigenvalues. For the primary point their range is $[-120.052,181.165]$. The local plane $w=w_*+e^{i\pi/4}Q\xi$, with $Q$ an orthonormal sum-zero basis, is descending at both points: the eigenvalues of its decay matrix $\Im(Q^THQ)$ lie in $[31.589,576.712]$ and $[100.257,552.326]$, respectively. This is a floating-point Hessian diagnosis, not an interval-certified saddle theorem.

The product cutoff $k=64$ has analytic force and Hessian tail bounds below $6\times10^{-19}$. For the primary point, a direct $402$-mode check differs by $2.1\times10^{-14}$ in force and $1.4\times10^{-13}$ in Hessian entries. For the narrow-margin second point, $6919$ modes give differences $2.7\times10^{-13}$ and $3.6\times10^{-11}$, with the latter dominated by floating-point error rather than the analytic tail bound.

## Contour limitation

The symmetric scalar poles are

$$
w_i-w_j=\pm(\delta-2\pi i/5)+2\pi i k,
\qquad k\in\mathbb Z.
\tag{3}
$$

At both points every pair has $|\Re(w_i-w_j)|>\delta$. Thus a homotopy of independent full gauge circles from common radii to these radii encounters a scalar-pole family for each of the $28$ pairs. The finite pole distances at the critical point and the positive source margin do not remove these crossings. A sufficiently small local descending patch is pole-free, but its inclusion in the physical cycle requires residue accounting or a separate correlated deformation.

No signed contour identity or amplitude estimate follows from this search. In particular, the two actions neither select the formal geometric pressure nor resolve cancellations in the physical integral.

## Reproduction

```sh
uv run --with numpy --with scipy python \
    research/n4-sym-index-dressed-entropy/work/finite-beta-physical-saddle.py \
    --output research/n4-sym-index-dressed-entropy/work/finite-beta-physical-saddle.json
```

The script imports the frozen ordered evaluator for its regular source and changes only the scalar pair factor. Its fixed six starts are scaled or rotated versions of the saved regulated $N=8$ ordered point.
