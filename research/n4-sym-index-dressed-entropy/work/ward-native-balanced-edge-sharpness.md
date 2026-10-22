# Mirrored block in the symmetric native gauge

The analytic symmetric Gram gauge does not reduce the sharp leading constant of a uniform individual-edge bound. A reflected pair of the long blocks in [the one-chain sharpness calculation](ward-native-block-constant-sharpness.md) gives a finite paired Pieri loop that is exactly the square of that chain. Its two directed coefficients are already equal, so the symmetric gauge leaves the selected edge unchanged. This is an obstruction to an edgewise estimate; it gives no lower bound for a complete normally ordered packet or its physical thermal trace. The deduction awaits independent review.

## Exact reflected partition

Use the normalized finite Macdonald Gram coefficients

\[
g_{N,\lambda}=D_{N,\lambda}/b_\lambda,
\qquad M=M_{p_1},\qquad A=G_N^{-1}M^{\mathsf T}G_N,
\qquad G_N=\operatorname{diag}(g_{N,\lambda}).
\]

For an allowed addition \(\kappa=\nu+\mathbf1_i\), the two directed coefficients are, by [the paired Pieri formula, equation (5)](ward-node-paired-pieri-amplification.md),

\[
M_{\kappa\nu}
=\prod_{j<i}F(\nu_j-\nu_i,i-j),
\qquad
A_{\nu\kappa}
=\prod_{j>i}F(\nu_i-\nu_j+1,j-i),
\tag{1}
\]

where

\[
F(a,d)=
\frac{(1-h^au^{d-1})(1-h^{a-1}u^{d+1})}
     {(1-h^au^d)(1-h^{a-1}u^d)}.
\tag{2}
\]

The reverse coefficient in (1) includes the finite norm ratio: the one-body factor in the stable adjoint cancels against \(D_{N,\kappa}/D_{N,\nu}\).

Let \(K,L\ge1\), and put

\[
m=KL,\qquad N=2m+1,\qquad i=m+1,
\qquad a_d=\lceil d/L\rceil\quad(1\le d\le m).
\]

Define the partition by

\[
\nu_i=K,\qquad
\nu_{i-d}=K+a_d,\qquad
\nu_{i+d}=K-a_d+1.
\tag{3}
\]

Its rows are nonincreasing and its last part is one. The middle addition is legal because
\(\nu_{i-1}=K+1>\nu_i=K=\nu_{i+1}\). For every \(d\), the upper gap and the lower gap plus one are both \(a_d\). Hence, with

\[
c_{K,L}(h,u)=\prod_{d=1}^{KL}F(a_d,d),
\]

equation (1) gives the exact identities

\[
\boxed{
M_{\kappa\nu}=A_{\nu\kappa}=c_{K,L},
\qquad
\frac{g_{N,\kappa}}{g_{N,\nu}}=1,
\qquad
w_{N,i}(\nu)=c_{K,L}^{\,2}.
}
\tag{4}
\]

The Gram ratio follows from bilinear adjunction and the nonzero rational function \(c_{K,L}\). Thus this construction has no endpoint normalization cost to be redistributed between the two directions.

## Analytic square root

Each finite Gram coefficient is nonvanishing on the strict bidisk and has constant term one. Its analytic square root with that constant term defines

\[
\widetilde M=G_N^{1/2}MG_N^{-1/2},
\qquad
\widetilde A=\widetilde M^{\mathsf T}.
\]

For the edge (3), equation (4) immediately implies

\[
\boxed{
\widetilde M_{\kappa\nu}=c_{K,L},
\qquad
\bigl(w_{N,i}(\nu)\bigr)^{1/2}=c_{K,L}.
}
\tag{5}
\]

The second equality is the analytic root with constant term one. It is an identity of formal series and analytic functions, so there is no loss from estimating square-root coefficients separately.

The exact evaluation and parameter sequence are those of the one-chain calculation. Namely, for

\[
h=-H,\qquad u=Ue^{i\pi/L},\qquad x=HU^L,
\]

one has

\[
c_{K,L}
=\frac{(-H;x)_K(-uU^L;x)_K}{(x;x)_K(u;x)_K}.
\tag{6}
\]

Take \(H=e^{-\beta}\), \(U=e^{-\delta}\),
\(\beta=c/\theta\), \(\delta=\theta^{-\kappa}/2\), with fixed \(c>0\), \(\kappa>1\), and choose

\[
L=\left\lfloor\sqrt{\beta/\delta}\right\rfloor,
\qquad s=\beta+L\delta,
\qquad K=\left\lceil2s^{-1}\log(1/s)\right\rceil.
\tag{7}
\]

The already established four-product asymptotic gives

\[
\boxed{
\beta\log|\widetilde M_{\kappa\nu}|
\longrightarrow\frac{\pi^2}{2},
\qquad
\beta\log|w_{N,i}(\nu)|\longrightarrow\pi^2.
}
\tag{8}
\]

Evaluation is bounded above by the corresponding joint coefficient norm. Together with the existing one-chain upper bound, (5) also yields
\(\beta\log\|\widetilde M_{\kappa\nu}\|_{H,U}\to\pi^2/2\).
The evaluation lies on the same admissible physical torus as the one-chain example; reflection only changes the partition and replaces its rank by \(2KL+1\).

## Scope of the remaining packet estimate

Equation (8) excludes a strict improvement of the uniform single balanced-edge constant below \(\pi^2/2\), and of the selected paired-loop constant below \(\pi^2\). In particular, analytic symmetrization followed by an independent majorant for every edge cannot by itself supply the missing strict source constant.

It does not show that this amplification can persist through successive additions. The normally ordered packet first performs all creations and then all annihilations, while the actual trace also retains \(D_N\) and sums the initial bath. A common rank-dependent prefactor may absorb exceptional configurations. The complete multi-step correlation, the whole skew Plancherel pairing, and the physical thermal cancellations therefore remain viable targets. No pressure lower bound or counterexample to the research proposition follows from this construction.
