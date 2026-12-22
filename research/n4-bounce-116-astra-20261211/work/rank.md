# Transfer estimates at large rank

Two ways of relaxing the local boundedness hypothesis in [the spatial integral theorem](cross.md) are useful. The first uses averaged, signed Euclidean OPE data at one radius. The second allows polynomial growth in rank given enough terms of a strip expansion. A third statement identifies the rank scale at which to seek a spectral obstruction. The additional rank estimates in these implications are open.

## One real radius and averaged dimension cutoffs

Fix a coupling and use the local hypotheses of [the finite-rank argument](local.md). Write the Euclidean trace at real radial separation \(\rho\) as
\[
 \rho^6g_N(\rho,e)=\sum_{\Delta\ge0}\rho^\Delta T_{N,\Delta}(e),\qquad e\in S^3.
\]
Group equal dimensions including all spins before estimating. Each \(T\) has spherical degrees at most \(\Delta\). This follows from the rotation content of the radial state and contraction of the two current indices. Use the normalized zonal basis \(U_J(\cos\varphi)\) in four dimensions, with \(e\cdot e_{\rm time}=\cos\varphi\), and invariant probability measure. Its elements have unit \(L^2\) norm.

Put \(R=5/6\). Assume there is a sequence of ranks tending to infinity, an integer \(d\ge0\), and some \(0\le a<\log(R/(0.83))\) for which
\[
 \sup_N\int_0^\infty e^{-\sigma L}
 \|A_N(L,\cdot)\|_{H^{-d}(S^3)}\,dL<\infty
 \quad\text{for each }\sigma>a,\qquad
 A_N(L,e)=\sum_{\Delta\le L}R^\Delta T_{N,\Delta}(e).
 \tag{1}
\]
Here and in this section the supremum is along that sequence. The integer \(d\), bounds and sequence may depend on the coupling. This is an estimate on real Euclidean partial sums. It allows unbounded pointwise suprema in the cutoff and cancellations between nearby distinct dimensions. In particular two opposite steps of size \(M\) separated by \(\eta\) cost at most \(M\eta e^{-\sigma L}\) for the interval starting at \(L\).

Then the [original continuation](../input/problem.md) follows if (1) holds on a coupling tail. To prove this, test \(A_N\) against the \(J\)-th harmonic. The absolute pairing costs at most \((1+J)^d\|A_N\|_{H^{-d}}\), and it is zero for \(J>L\). For \(Z,W\) on the logarithmic cover, \(\rho=\sqrt{ZW}\), \(\varphi=(\log Z-\log W)/(2i)\). Since
\[
 |U_J(\cos\varphi)|\le (J+1)e^{J|\Im\varphi|},
\]
the angular continuation of the sum at \(L\) is bounded by
\((1+L)^{d+2}e^{L|\Im\varphi|}\|A_N(L,\cdot)\|_{H^{-d}}\), up to a fixed constant. Abel summation with \(w=\log(R/\rho)\) now gives
\[
 \rho^6 g_N=w\int_0^\infty e^{-wL} A_N(L,\varphi)\,dL.
 \tag{2}
\]
For the identity term the step begins at zero. The formula first follows on the real Euclidean slice by radial convergence and then by holomorphic uniqueness. Its absolute bound uses
\(\Re w-|\Im\varphi|=\log(R/\max(|Z|,|W|))\).
On compact subsets of the logarithmic bidisc of radius \(0.83\), choose \(\sigma\) strictly between \(a\) and the infimum of this last quantity. The exponential margin absorbs the polynomial. Thus (1) gives local boundedness on this smaller bidisc, also after differentiation.

To check the geometry, rescale \(Z,W,2\tau\) by \(1/0.83\) in [the cross construction](cross.md). The same transfer arms are available. On the central segment \(q=|2\tau|/0.83\le\sqrt2/0.83<1.705\) and \(\pi/4\le\alpha\le3\pi/4\). Hence \(b=\sin\alpha/\alpha\ge 2\sqrt2/(3\pi)>0.30\). For \(x=32b/25\), the lower bound on \(24/25+x(1-\log x)\) between \(x=0.384\) and \(x=1.28\) exceeds \(1.71\), by concavity and evaluation at the two ends. The connecting seed path also fits. A common positive width follows by strictness and compactness. This choice of width is independent even of \(a,d\), because the smaller radius was fixed for all couplings.

The scalar statement of [Komargodski, Eq. (10)](https://arxiv.org/pdf/2609.31309v3#page=5) does not include (1). In particular knowing only the sum at one angular point neither bounds all spin projections nor gives a uniform estimate on cutoffs.

## Polynomial growth and a strip expansion

Suppose at a fixed coupling the extensions obtained from [the cross construction](cross.md) satisfy
\[
 \sup_K |F_N|=O_K(N^p)
 \tag{3}
\]
on one compact \(K\subset\Omega_{1/8}\) specified below, with \(p\ge0\). A polynomial bound on the local arm for the corresponding compact seminorms suffices, by continuity of extension, (10) there and the two integration constants on the strip. Assume also that on each strip compact \(B\)
\[
 C_{N,\lambda}=C_\lambda+\sum_{j=1}^{l} N^{-\gamma_j}C_{\lambda,j}
        +O_B(N^{-s}),\qquad 0<\gamma_1<\cdots<\gamma_l<s.
 \tag{4}
\]
An empty list is allowed. If \(s>2000p\) with \(s>0\), the planar response extends on a tube of width \(1/1000\). The inequality is a convenient sufficient constant. The exponents and order may vary with the coupling. Here all large ranks are used.

The argument adapts the [older coupling extrapolation](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/deff057db34e1879e423103848639d32b9135b94/research/n4-sym-current-bounce-holomorphy/work/polynomial-growth-obstruction.md) to rank and supplies an explicit retained width. Choose a polynomial \(P(X)=\sum_{i=0}^l w_i X^i\) equal to one at \(1\) and zero at every \(2^{-\gamma_j}\). Then
\[
 Y_k=\sum_{i=0}^l w_i F_{2^{k+i}}
\]
has strip error \(O_B(2^{-ks})\). The increments \(Y_{k+1}-Y_k\) are small to that order on \(B\), and \(O_K(2^{kp})\) on \(K\).

Use \(z=1/2+x+iy\). Take \(K\) to be the closed rectangle
\[
 |x|\le a_0=0.115,\qquad h_0=0.499\le y\le h_1=1.045 .
\]
It lies strictly in \(\Omega_{1/8}\) since \(0.115^2+0.045^2<1/64\). The bottom edge is a valid \(B\). Its harmonic measure in the rectangle is bounded below by
\[
 W(x,y)=\cos(k_0x)\,\frac{\sinh(k_0(h_1-y))}{\sinh(k_0(h_1-h_0))},
 \qquad k_0=\pi/(2a_0).
\]
This function vanishes on the other three edges and is at most one on the bottom. For \(|x|\le0.001,\ h_0\le y\le1.001\), it exceeds \(1/2000\). For instance \(13.65<k_0<13.66\), the numerator hyperbolic sine exceeds \(0.60\), the cosine exceeds \(0.99\), and the denominator is below \(e^{7.5}/2<910\). The two-constants theorem bounds each increment there by a constant times \(2^{k[p-(p+s)/2000]}\). The geometric sum converges. The limit agrees with \(C_\lambda\) on the open overlap. Gluing proves the assertion without presupposing convergence of \(F_N\) outside the strip.

In particular, under an all-orders expansion (4), failure of the original proposition requires arbitrarily large finite couplings at which no polynomial bound (3) is possible on this single compact. An estimate of a fixed power only at the old bounce point would not give (3).

## A direct rank scale for the real-time derivatives

At a fixed \(m\) let \(b^{(N)}_{m,n}\) be [the strip coefficient](window.md) computed before the planar limit. Suppose just \(\sup_B|C_{N,\lambda}-C_\lambda|=O_B(N^{-s})\), \(s>0\), on every strip compact. For any \(h<1/2,\ h>0\), the image of the circle \(|w|=r_m(h)\) is a strip compact, so
\[
 |b^{(N)}_{m,n}-b_{m,n}|\le C_{\lambda,m,h} N^{-s} e^{n k_m(h)}.
 \tag{5}
\]
Pick \(A>0\) with \(As>k_m(1/2)-k_m(1)\). Take \(h\) sufficiently close to \(1/2\). For \(N(n)=\lceil e^{An}\rceil\), the error exponent in (5) is strictly below the critical exponent \(k_m(1)\). Thus the strict test at this \(m\) can be carried out at derivative order \(n\) and ranks \(N(n)\). For the test over the full coupling tail the margin in \(As\) must be uniform, which one can arrange by letting \(A\) depend on \(\lambda\) and \(s\).

The same applies to the real-frequency window: the discard estimate there is uniform in rank at fixed coupling, since the cosh moments at \(1/2-\eta\) are bounded by strip convergence. This comparison uses the full coefficients first, so it does not assume total-variation convergence of spectral measures on moving windows. In particular the conclusion deals with frequencies comparable to \(\log N\), conditional only on a polynomial convergence rate in the strip. Without a rate, the iterated order in [the exact test](window.md) is retained.
