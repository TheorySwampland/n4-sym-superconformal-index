# From a local thermal current to the spatial integral

**Result.** A holomorphic local thermal OPE on the logarithmic unit bidisc, together with ordinary causal spatial transfer, suffices for the full width \(1/8\) in [#116](../input/problem.md) at each fixed rank. There is no extra exponential spin weight in this implication. The same proof transfers to the required planar order of limits if the local trace on that bidisc is locally bounded along an unbounded sequence of ranks at each coupling. The latter hypothesis is not established here.

The proof uses only a finite portion of the logarithmic cover. It first continues the local function in two independent variables, then bends the spatial contour. This controls the whole correlator, including lightcone terms. It avoids interchanging an infinite partial wave expansion with a discontinuity at its endpoint.

## Setup and hypotheses

Set \(\beta=1\) and use Euclidean time \(\tau=1/2+iz\). Write \(P_N(\tau)=C_{N,\lambda}(z)\) with \(\lambda\) fixed and finite. The physical strip is \(0<\Re\tau<1\). The upper attachment is the open \(1/8\)-neighborhood \(K^\circ\) of \([-1/2,1/2]+i/2\). Denote the closed neighborhood by \(K\). For a noncompact spatial separation \(r\) on an axis, put
\[
 Z=\tau+ir,\qquad W=\tau-ir,\qquad
 g_N(\tau,r)=\sum_{\mu=0}^3\langle j_\mu^E(\tau,r)j_\mu^E(0)\rangle_N,\qquad
 f_N=-\partial_\tau^2g_N .
\]
The Euclidean component normal to a reflection hyperplane carries the odd reflection sign. The spatial components agree with the spatial currents of the question. Use the separated functions throughout.

Here are the local finite-rank inputs, given explicitly to separate the complex analysis from any construction of SYM.

1. The trace is holomorphic in the independent logarithms of \(Z,W\) for \(0<|Z|,|W|<1\) on the lift from positive real \(\tau\) and \(r=0\). It gives the Euclidean correlation on the corresponding real slice. The same holds for \(f_N=-(\partial_Z+\partial_W)^2g_N\).
2. In the transfer domain \(\Im Z>0,\ \Im W<0\), \(f_N\) has a holomorphic representation
\[
 f_N(\tau,r)=\sum_{n\ne0}\int_{E\ge|\omega_n|}
 e^{-Er+i\omega_n\tau}\,d\mu_{N,n}(E),\qquad
 \omega_n=2\pi n,\quad \mu_{N,n}\ge0,\quad f_N(0,s)<\infty\quad(s>0).
 \tag{1}
\]
It agrees on the overlap with the first representation for \(0<\arg Z<\pi,\ -\pi<\arg W<0\). Agreement on a Euclidean open slice with \(\tau,r>0\) suffices by uniqueness on a totally real open set and connectedness.
3. Current conservation away from contact, spatial rotation invariance and the corresponding gapped transfer for time derivatives of individual components give
\[
 -P_N''(\tau)=\frac{4\pi}{3}\int_0^\infty r^2 f_N(\tau,r)\,dr
 \quad(0<\tau<1).
 \tag{2}
\]
Only real \(\tau\) near \(1/8\) is needed. The integral near zero is of the complete separated correlator.

The implications of radial quantization, reflection positivity and microcausality for these hypotheses are detailed in [the local input](local.md). For the analytic proof one can take (1), (2) and local bidisc holomorphy directly as hypotheses.

## A two-variable continuation

Suppress \(N\). Use independent variables \(Z,v=\log W\) and take
\[
 D=\{\Im Z>0\},\quad A=D\cap\{|Z|<1\},\qquad
 G=\{\Re v<0\},\quad B=G\cap\{-\pi<\Im v<0\}.
\]
The local lift with \(0<\arg Z<\pi\) gives \(A\times G\), and (1) gives \(D\times B\). The two functions glue on \(A\times B\). The classical cross theorem, in [Jarnicki and Pflug, Theorem 1.1](https://arxiv.org/pdf/0910.1176v2#page=1), gives a unique holomorphic extension to
\[
 \mathcal E=\{(Z,v)\in D\times G:\ h^*_{A,D}(Z)+h^*_{B,G}(v)<1\}.
 \tag{3}
\]
Both arms are open. Here \(h^*\) is the upper regularization of the supremum of subharmonic functions bounded by one in the larger domain and by zero on the smaller set.

For \(|Z|\ge1\) and \(v=\log s+i\phi\), \(s<1,\ \phi\ge0\), the respective functions are
\[
 \frac2\pi\arctan\frac{|Z|^2-1}{2\Im Z},
 \qquad
 \frac2\pi\arctan\frac{\phi}{\log(1/s)} .
 \tag{4}
\]
Indeed \((Z-1)/(Z+1)\) maps the exterior half-disc part to a quadrant, with the semicircle mapping to the positive imaginary axis. For \(v\) use the upper left quadrant itself. The normalized angle is harmonic, with boundary values zero on the interior interface and one on the outer edge. The maximum principle for bounded-above subharmonic functions gives the upper bound, first displacing the interior edge slightly into \(A\) or \(B\) and then taking its limit. One can use semicircles of radius \(1-\eta\) and the line \(\Im v=-\eta\). The exceptional ends have harmonic measure zero. Extending the harmonic function by zero across the interface gives a subharmonic competitor, with nonnegative jump of the normal derivative. For the second formula set it to zero throughout \(\Im v\le0\) for this competitor. This proves (4). The functions vanish on the respective open arms.

In particular, with \(Z\in D,\ 0<s<1\) and \(0\le\phi<\pi\), a sufficient and, in this sector, exact condition for (3) is
\[
 \phi (|Z|^2-1)_+ < 2\Im Z\,\log(1/s).
 \tag{5}
\]
It uses the actual argument of \(W\) in the continuation. No \(2\pi\) reset occurs.

**Normal families.** Extension in (3) preserves local boundedness of a family on the cross. In fact restriction from \(\operatorname{Hol}(\mathcal E)\) to the holomorphic functions on the open cross is a continuous linear bijection of Fréchet spaces with the compact-open topology. The open mapping theorem makes the inverse continuous. Each compact seminorm on \(\mathcal E\) is controlled by a constant times a compact seminorm on the cross. This argument needs no global boundedness near the axes.

## Geometry of the corridor

Write \(2\tau=q e^{i\alpha}\) with \(0<\alpha<\pi\). For the segment
\[
 W=s e^{i\alpha},\qquad Z=(q-s)e^{i\alpha},\qquad 0<s\le q/2
 \tag{6}
\]
we have \(s<1\) if \(q<2\). When \(a=q-s>1\), condition (5) becomes
\[
 \log(1/s)>\frac{a-1/a}{2b},\qquad b=\frac{\sin\alpha}{\alpha}.
 \tag{7}
\]
A convenient strict sufficient inequality for every \(s\) is
\[
 q<\frac{24}{25}+x(1-\log x),\qquad x=\frac{32b}{25}.
 \tag{8}
\]
Indeed concavity gives \(a-1/a\le25a/16-3/2\) by the tangent at \(4/3\), and the minimum of \(\log(1/s)+s/x\) for \(s>0\) is \(1-\log x\).

The whole closed \(K\) satisfies (8). Here and below terminating decimals in estimates denote rationals. The doubled capsule has radius \(1/4\) about \([-1,1]+i\), with \(q\le\sqrt2+1/4<1.665\). For \(\alpha\ge2.425\), if \(-\Re(2\tau)\le1\) then \(q\le1/|\cos\alpha|<1.33\). Otherwise use the left end disk, which gives
\[
 q\le \sin\alpha-\cos\alpha+
 \sqrt{1/16-(\sin\alpha+\cos\alpha)^2}.
 \tag{9}
\]
Both terms decrease for \(3\pi/4<\alpha<\pi\) where defined. All the points satisfy \(\alpha<2.54\), since the extreme ray is at \(3\pi/4+\arcsin(1/(4\sqrt2))\). For the rectangular part this follows also from \(\alpha\le\pi-\arctan(3/4)\).

| Range of \(\alpha\) | Upper bound on \(q\) | Lower bound on \(b\) | Lower bound on the right of (8) |
| --- | ---: | ---: | ---: |
| \((0,2.425]\) | 1.665 | 0.270 | 1.672 |
| \([2.425,2.47]\) | 1.643 | 0.251 | 1.645 |
| \([2.47,2.54]\) | 1.598 | 0.222 | 1.601 |

For the last column minimize the concave function on the interval with the given left endpoint for \(b\) and right endpoint \(1\). These are elementary strict bounds, for example by bounding sine and cosine through degree 18 with Taylor remainder \(2.54^{19}/19!\) and using the first 20 terms of \(\log x=2\sum_{k\ge0}y^{2k+1}/(2k+1)\), \(y=(x-1)/(x+1)\), with error bounded by \(2|y|^{41}/(41(1-y^2))\).

## Transport and identification

Join the seed \(\tau_*=(1+i)/8\) radially to \(q=1\) at \(\alpha=\pi/4\) and then along that circle to \(\tau=i/2\). This path and \(K\) lie in the open set (8), \(0<q<2,\ 0<\alpha<\pi\). Take a connected relatively compact open neighborhood \(U\) of their union in this set. We may take it to be the union of a slightly enlarged capsule and a thin neighborhood of the path. Choose a single sufficiently small \(\delta>0\). With \(Z=2\tau-W,\ r=i(W-\tau)\), use the following path from \(r=0\) to infinity.

1. Traverse (6) from \(s=q/2\) to \(s=\delta\).
2. Keep \(|W|=\delta\) and decrease its argument from \(\alpha\) to \(-\pi/2\).
3. Take \(W=-is,\ \delta\le s<\infty\), so \(r=s-i\tau\).

On the second piece, \(Z\) remains in a compact part of \(D\) since \(\Im(2\tau)\) is bounded away from zero on \(\overline U\). For positive argument (5) holds uniformly for small \(\delta\), since its right side tends to infinity. Negative argument lies directly in the transfer arm. The first two pieces therefore stay in a compact part of the extension domain, and enter (1) without any sheet change. On the third piece,
\[
 \Im Z=2\Im\tau+s,\quad -\Im W=s,\qquad
 |f_N(\tau,s-i\tau)|\le f_N(0,\delta)\,e^{-2\pi(s-\delta)} .
 \tag{10}
\]
This follows from (1), \(E\ge|\omega_n|\) and \(E\ge 2\pi\).

Define \(D_N(\tau)\) by the right side of (2) along this contour. It is holomorphic on \(U\). For the finite pieces, the contour for a nearby \(\tau\) can locally be held fixed in the \(r\)-plane up to a short segment at its moving endpoint \(\delta-i\tau\). This follows from compactness, continuous lifted paths and homotopy invariance in the open domain of the integrand. The initial endpoint \(r=0\) is regular since \(Z=W=\tau\ne0\) on the local lift. The moving endpoint is holomorphic. On the infinite piece use (10) and normal convergence.

Here is the matching to the prescribed germ. For positive real \(\tau\) near \(1/8\), the straight contour in (2) defines a holomorphic function continuing to a neighborhood of the vertical interval up to \(\tau_*\). For the compact initial part use the local bidisc with both arguments in the right half-plane. For instance split at \(r=1/3\), so \(|Z|,|W|<1\) before the split and \(\Im Z>0,\Im W<0\) afterwards with a fixed margin. The tail converges normally by the gap. This proves agreement with \(-P_N''\) near \(\tau_*\).

Near the seed, stop the real contour at \(r=\Im\tau+\delta\), where \(W=\Re\tau-i\delta\). Append the horizontal connector to \(W=-i\delta\). The initial part including this connector deforms to pieces 1 and 2 in the local bidisc. Indeed these small paths lie in the closed right half of the \(W\)-plane away from zero, with \(0\le\Re W\le|\tau|\) and \(-\delta\le\Im W\le\Im\tau\). The real part of \(Z=2\tau-W\) is positive near the seed, and both moduli are less than one. They are homotopic there, for example by linear interpolation of the paths with fixed endpoints, avoiding zero by strict positivity of \(\Re W\) before the common final point. The two infinite rays after the connector deformation agree by Cauchy's theorem on the transfer strip between them, since on the distant horizontal connector the exponential bound in (10) dominates the quadratic weight. Thus \(D_N=-P_N''\) near the seed.

Analytic uniqueness now gives this equality on the overlap needed to glue on \(K^\circ\). Indeed the path from the seed to \(i/2\) stays in the physical strip until its final point, and \(K^\circ\cap\{0<\Re\tau<1\}\) is connected. Under the original variable \(z\), the continued \(D_N(1/2+iz)\) equals \(C_{N,\lambda}''(z)\) on that overlap. Integrate twice on the star-shaped union with the value and derivative at \(1/2\) fixed by the original strip. This gives the claimed fixed-rank extension. No Fourier subtractions, boundary distributions or continuation of individual OPE terms through a lightcone are used.

## Planar implication

Suppose at a given finite coupling there is a sequence \(N_j\to\infty\) such that \(f_{N_j}\) is locally bounded on \(A\times G\). This is already enough. The points \(Z=is,\ W=-is\), \(0<s<1\), are interior points there. Thus \(f_{N_j}(0,s)\) is bounded for each such \(s\). By (1) and positivity this controls every compact subset of the transfer arm, using a smaller \(s\) than the minimum of the two imaginary separations. The Fréchet argument after (5) applies to the first two pieces, and (10) controls the last one. The resulting \(D_{N_j}\) are locally bounded on \(U\). Their strip restrictions converge to the prescribed derivative by the original strip hypothesis and Cauchy's formula. Montel and uniqueness give one limit throughout \(U\), agreeing with that derivative. Gluing and integration now extend the **strip limit** with no exchange of the physical limits in the question.

Local boundedness of \(g_{N_j}\) on the same open arm suffices by differentiation. The ranks, bounds and compactness subsequence can depend on \(\lambda\). If the hypothesis holds for each sufficiently large finite coupling the common width is \(1/8\). No growth condition in the coupling is involved.

This implication does not follow from fixed-rank extension alone. The missing normality concerns the actual localized current on a logarithmic cover. The problem postulates locally uniform convergence only after spatial integration on the physical strip. Even extremely fast convergence there need not bound an unconstrained family off that strip. The local hypothesis is sufficient and has not been shown necessary.
