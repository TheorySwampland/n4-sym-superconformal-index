# Uniform Gaussian accretivity at the original regulator

Date: 2026-10-23. Batch 30. This note certifies the uniform accretivity needed for the complete Gaussian bulk contraction at every original regulator \(\delta_N=\beta/N^2\), \(N\ge2\). It does not bound the remaining signed canonical remainder.

## Statement

Let

\[
\beta=\frac{\pi}{\sqrt{15}},\qquad \gamma=\frac{\pi}{5},\qquad
p=e^{-\beta-i\gamma},\qquad v=e^{-\beta+\delta/2+3i\gamma},
\qquad 0\le\delta\le\frac{\beta}{4},
\]

\[
a_m(\delta)=1-\frac{(1-v^m)^2}{(1-p^m)^2},\qquad m\ge1.
\]

Then

\[
\boxed{\operatorname{Re}a_m(\delta)<\frac{23}{25},
\qquad
\operatorname{Re}(1-a_m(\delta))>\frac2{25}}
\tag{1}
\]

uniformly in \(m,\delta\). The constants leave a fixed positive margin; the largest certified low-mode upper endpoint is below \(0.918954\).

## Certificate

The [reproducible Arb script](finite-beta-gaussian-accretivity-30.py), with [saved output](finite-beta-gaussian-accretivity-30.json), uses python-flint 0.9.0 at 192-bit precision. It covers \(d=\delta/\beta\in[0,1/4]\) by 1024 exact dyadic balls centered at \((2j+1)/8192\) with radius \(1/8192\). Each ball is evaluated by outward interval arithmetic; the script verifies the rational comparisons separately on every ball. Its enclosures imply

\[
\sup_{0\le\delta\le\beta/4}\operatorname{Re}a_1<0.919,\qquad
\sup_{0\le\delta\le\beta/4}\operatorname{Re}a_2<-0.45.
\tag{2}
\]

No monotonicity assumption is used for these two modes. The endpoint value \(\operatorname{Re}a_1(\beta/4)=0.918901857128\ldots\) is recorded only as a diagnostic.

For the entire remaining mode tail put \(R=e^{-\beta}\), \(V=e^{-7\beta/8}\). Then \(|p|=R\), \(|v|\le V<1\), and

\[
|a_m|
=\left|\frac{(v^m-p^m)(2-v^m-p^m)}{(1-p^m)^2}\right|
\le \frac{(V^m+R^m)(2+V^m+R^m)}{(1-R^m)^2}.
\tag{3}
\]

The last expression decreases with \(m\). Its value at \(m=3\) is enclosed by

\[
0.54794196527677706646\ldots<0.55.
\tag{4}
\]

Thus (2)--(4) cover every mode and prove (1). The same bound proves a summable majorant \(|a_m|\le C V^m\), uniform throughout the regulator interval. Reproduction command:

~~~sh
uv run research/n4-sym-index-dressed-entropy/work/finite-beta-gaussian-accretivity-30.py
~~~

The uniform gap and summable majorant justify absolute integrability of the full independent Gaussian bulk factor. The extraction of that factor and its exact Pochhammer product are supplied by the main source-gauge analysis.
