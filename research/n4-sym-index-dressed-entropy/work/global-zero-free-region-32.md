# Actual zero-free region on the spin-wedge disk

Date: 2026-10-23. The entry was reread in full. This note obtains a growing-rank upper bound for zeros of the exact full-index disk from [batch 31](global-zero-pressure-31.md): every compact part of an explicit degree-six region is eventually zero-free, including the closed disk of radius \(0.59\). Outside that region, no zero-density asymptotic is established.

This result retains every Fourier mode and every gauge-integral cancellation. It does not use the first-mode GWW action, whose omitted bath was shown to be large in [the full-bath diagnostic](one-nome-gww-full-bath-31.md).

## Exact disk and confined limit

Use the same fixed constants as the preceding zero-count note:

\[
R=e^{-31/25},\quad r_*=e^{-5/4},\quad\epsilon=10^{-3},
\]
\[
k=\frac{2(1-3r_*^2-3r_*^4+r_*^6)}{3r_*(1-r_*^4)},
\qquad p=e^{-\epsilon(1+ik)},\qquad
g_N(w)=\mathcal I_N(Rw,Rw,Rw,p).
\tag{1}
\]

The physical second nome is \(q(w)=R^3w^3/p\). The complete disk \(|w|<1\) lies in the gravitational zero-pressure wedge, with the origin understood by analytic continuation.

Put \(z=Rw\). Its exact letter modes obey

\[
1-f_m(w)
=\frac{(1-z^m)^3}{(1-p^m)(1-z^{3m}/p^m)}.
\tag{2}
\]

The existing exact Haar-moment argument proves locally uniform convergence to the nonzero stable index whenever every \(\Re(1-f_m)\) is strictly positive, uniformly on compact parameter sets. In particular, Hurwitz's theorem then excludes zeros of \(g_N\) on every such compact set for all sufficiently large \(N\). This is an actual all-rank conclusion, rather than an inference from low-rank zero plots.

## Every mode above the first is confined

For \(t>0\),

\[
\left|\arg(1-e^{-t(1+ik)})\right|\leq\arctan k.
\tag{3}
\]

Indeed, after multiplication by \(e^t\), the ratio of the absolute imaginary part to the real part is

\[
\frac{|\sin kt|}{e^t-\cos kt}
\leq\frac{kt}{e^t-1}\leq k.
\]

The rational certificate below proves

\[
0<k<43/25<\sqrt3,\qquad R<29/100,\qquad |p|>999/1000.
\tag{4}
\]

Thus the argument in (3) is strictly smaller than \(\pi/3\), uniformly in all Adams degrees. For \(m\geq2\) and \(|w|\leq1\), equation (2) gives

\[
|\arg(1-f_m(w))|
\leq 3\arcsin(R^2)+\arctan k+
\arcsin(R^6/|p|^2).
\tag{5}
\]

The certificate proves that the first and third terms together are less than \(1/2<\pi/6\). Consequently

\[
\boxed{\Re(1-f_m(w))>0
\quad\text{for every }m\geq2\text{ and every }|w|\leq1.}
\tag{6}
\]

The margin is uniform. The magnitude of (2) is bounded below uniformly as well; large \(m\) approach one. Therefore only \(m=1\) can obstruct the standard exact confined-limit theorem on this entire disk.

This is not permission to discard higher modes in a deconfined saddle. Their real Fourier coefficients meet the confined criterion on the original unitary gauge contour; their continuation to a complex eigenvalue cut can still make an order-one change in the leading action.

## Explicit possible support of a zero density

Define

\[
\Omega_+=\left\{w:|w|<1,\quad
\Re\frac{(1-Rw)^3}{(1-p)(1-R^3w^3/p)}>0\right\}.
\tag{7}
\]

By (6), the exact full index converges locally uniformly to its nonzero stable expression throughout \(\Omega_+\). Hence

\[
\boxed{
K\Subset\Omega_+\quad\Longrightarrow\quad
\#\{g_N=0\text{ in }K\}=0
\text{ for every sufficiently large }N.
}
\tag{8}
\]

Zeros are counted with multiplicity. No connectedness assumption on \(\Omega_+\) is required, since the moment argument applies at each of its points.

The boundary in (7) is explicit. Since its denominator never vanishes on \(|w|<1\), its sign is the sign of the real polynomial

\[
\mathcal P(w,\overline w)
=\Re\left[(1-Rw)^3(1-\overline p)
\left(1-\frac{R^3\overline w^3}{\overline p}\right)\right].
\tag{9}
\]

This has total degree six in \(\Re w,\Im w\), and its restriction to any centered circle is a trigonometric polynomial of degree at most three. Every subsequential weak limit of the locally bounded normalized zero measures

\[
N^{-2}\sum_{g_N(a)=0}\operatorname{ord}_a(g_N)\,\delta_a
\]

is supported in \(\{|w|<1,\mathcal P(w,\overline w)\leq0\}\). Local boundedness follows from the Jensen bound and the rank-uniform growth estimate in the batch-31 note. Thus the previously unrestricted zero search is reduced to a concrete outer region.

The polynomial curve (9) is the boundary of a sufficient confinement criterion. It is not proved to be the large-rank Lee–Yang support, a phase boundary, or a Stokes curve.

## Certified inner disk

For \(|w|\leq59/100\), put

\[
t=\frac{29}{100}\frac{59}{100},\qquad
u=\frac{t^3}{999/1000}.
\]

For \(0\leq x<1\), the elementary binomial estimate gives

\[
\arcsin x\leq x+\frac{x^3}{6(1-x^2)}.
\tag{10}
\]

The exact rational certificate proves

\[
3\left(t+\frac{t^3}{6(1-t^2)}\right)
+u+\frac{u^3}{6(1-u^2)}
<\frac{157}{300}<\frac\pi6.
\tag{11}
\]

Together with (3)–(4), this makes the first-mode argument in (2) strictly smaller than \(\pi/2\). All modes therefore have a uniform confinement margin on the closed disk. The resulting growing-rank statement is

\[
\boxed{\exists N_0\ \forall N\geq N_0:\quad
g_N(w)\ne0\text{ for every }|w|\leq0.59.}
\tag{12}
\]

The proof establishes existence of \(N_0\), without an effective numerical value. It gives an exact eventual zero count, stronger than merely a vanishing quadratic density on this inner disk.

Numerical minimization of the first-mode expression suggests the nearest point of (9) has radius \(0.5993643923\ldots\) and argument \(1.4102963587\ldots\). These numbers are diagnostic and are not used in (12). At radius \(0.6\), the minimum first-mode real part is already negative, approximately \(-0.2769\), so extending the same circular confinement argument substantially beyond (12) is impossible.

## Certificate and remaining target

Run [the exact rational certificate](global_zero_free_certificate_32.py) with

```sh
uv run python research/n4-sym-index-dressed-entropy/work/global_zero_free_certificate_32.py
```

It encloses the exponentials by rational Taylor bounds, proves (4), bounds \(\pi\) through Machin's formula, and verifies both all-mode argument margins. It does not evaluate a finite-rank index or extrapolate zero counts.

No positive-pressure conclusion follows from \(\mathcal P\leq0\). In particular, the first unstable complex Fourier mode and the stable higher-mode bath have not been shown to generate two noncanceling full-index branches. A growing-rank zero density in that remaining region is still needed for the batch-31 falsification mechanism. The failure of a first-mode GWW truncation remains relevant there.
