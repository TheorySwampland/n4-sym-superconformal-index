# Projected complex Hall–Littlewood norm at rectangular weight

Date: 2026-10-25. Batch 39, based on commit 87fecb8. The exploration entry was reread in full. This note identifies the transformed rectangular Hall–Littlewood polynomial with an ordinary character projection of one explicit unitary function. Its exact norm bound retains the complex nome phases. At the physical rational nome it gives an area coefficient below one and a bound valid at every rank. As a consequence, the minimal Fredholm monomial is suppressed throughout \(m\le N\), and slightly beyond. This is an auxiliary signed-projection result; it does not bound the complete sector or prove the entropy proposition.

## Character projection

Let \(0<|p|<1\), \(m,N\ge1\), \(R=(N^m)\), and use the normalization

$$
\phi_m(p)=(p;p)_m,\qquad
Q'_R[X;p]=Q_R[X/(1-p);p]
=\sum_{\mu\vdash mN}K_{\mu R}(p)s_\mu(X).
\tag{1}
$$

Only partitions \(\mu\) of length at most \(m\) contribute, since \(K_{\mu R}=0\) unless \(\mu\) dominates \(R\). Thus the ordinary Hermitian Hall norm equals the ordinary \(U(m)\) Haar norm of its finite-variable specialization.

On \(U(m)\), define the continuous central function

$$
\mathcal H_m(U;p)=\phi_m(p)W_{m,p}(U),\qquad
W_{m,p}(U)=\prod_{i,j=1}^m(1-pu_i/u_j)^{-1}.
\tag{2}
$$

Irreducible \(U(m)\) characters are indexed by dominant integer signatures \(\alpha_1\ge\cdots\ge\alpha_m\). Let \(\Pi_{m,N}\) be ordinary orthogonal projection onto the finite set

$$
\sum_i\alpha_i=0,\qquad \alpha_m\ge-N.
\tag{3}
$$

Then the following is an exact projection identity:

$$
\boxed{
\Pi_{m,N}\mathcal H_m(U;p)
=\det(U)^{-N}Q'_R[U;p].
}
\tag{4}
$$

To prove it, write \(\mu=\alpha+(N^m)\). The character is \(\chi_\alpha(U)=\det(U)^{-N}s_\mu(U)\), so its coefficient in (2) is

$$
\begin{aligned}
\int\mathcal H_m(U;p)\overline{\chi_\alpha(U)}\,dU
&=\phi_m(p)\int W_{m,p}(U)\det(U)^N s_\mu(U^{-1})\,dU\\
&=K_{\mu,(N^m)}(p).
\end{aligned}
\tag{5}
$$

The last equality expands \(s_\mu=\sum_\lambda K_{\mu\lambda}(p)P_\lambda\) and uses the [finite Hall–Littlewood norm](global-fredholm-hl-trace-36.md), with \(P_R=\det^N\) and full-length norm \(1/\phi_m\). Characters with nonzero total weight have zero coefficient because (2) is invariant under the central \(U(1)\). This proves (4) directly from the finite scalar product; no asymptotic representation formula is required.

Ordinary Parseval and the fact that an orthogonal projection contracts its Hilbert norm now give

$$
\boxed{
\|Q'_{(N^m)}[p]\|_0^2
\le|\phi_m(p)|^2 Z_m^{\mathrm{ph}}(p),
}
\tag{6}
$$

where

$$
Z_m^{\mathrm{ph}}(p)
=\int_{U(m)}
\exp\sum_{k\ge1}\frac{2\Re(p^k)}{k}
|\operatorname{Tr}U^k|^2\,dU.
\tag{7}
$$

All mode series converge absolutely and uniformly on the compact group. The superscript only labels the retained phase dependence; the Haar integral in (7) is positive.

There is also an exact spectral interpretation:

$$
\|Q'_{(N^m)}[p]\|_0^2
=\sum_{\substack{\alpha_1\ge\cdots\ge\alpha_m\\
\sum\alpha_i=0,\ \alpha_m\ge-N}}
|\widehat{\mathcal H_m}(\alpha;p)|^2.
\tag{8}
$$

For fixed \(m,p\), this norm is nondecreasing in \(N\), and

$$
\lim_{N\to\infty}\|Q'_{(N^m)}[p]\|_0^2
=|\phi_m(p)|^2 Z_m^{\mathrm{ph}}(p).
\tag{9}
$$

Indeed, the finite projection spaces increase and exhaust all central-weight-zero characters. This gives a finite-width cutoff interpretation of the rectangular norm, rather than replacing \(p\) by \(|p|\) in every Kostka–Foulkes polynomial.

## Complex pressure bound

Now fix

$$
p=\frac9{10}-\frac i4,\qquad s=|p|<\frac{187}{200}.
\tag{10}
$$

For a probability measure \(\mu\) on the unit circle with Fourier moments \(u_k\), define its pressure relative to Haar logarithmic energy by

$$
\mathcal F_p(\mu)
=\sum_{k\ge1}\frac{2\Re(p^k)-1}{k}|u_k|^2.
\tag{11}
$$

Equivalently, (11) is the continuous bounded source \(\sum 2\Re(p^k)|u_k|^2/k\) minus the Haar rate \(\sum|u_k|^2/k\); it is \(-\infty\) when that rate is infinite. The following uniform variational bound is elementary:

$$
\boxed{\mathcal F_p(\mu)<\frac{241}{250}=0.964.}
\tag{12}
$$

Here is a proof retaining every mode. The only positive coefficients in (11) are

$$
a_1=\frac45,\qquad a_2=\frac{99}{400},\qquad a_3=\frac{241}{6000}.
\tag{13}
$$

The next three coefficients are \(-b_4,-b_5,-b_6\), where

$$
b_4=\frac{22999}{320000},\qquad
b_5=\frac{556091}{4000000},\qquad
b_6=\frac{11443967}{64000000}.
\tag{14}
$$

Modes 7–10 have negative coefficients by exact rational arithmetic. Every mode \(k\ge11\) is negative because \(2(187/200)^{11}<1\). Thus the discarded remainder of (11) is nonpositive, not an uncontrolled truncation.

For every circle measure and every positive integer \(k\),

$$
|u_{2k}|\ge\left(2|u_k|^2-1\right)_+.
\tag{15}
$$

To see this, rotate the unit-modulus variable \(z^k\) so that its expectation is real and nonnegative. The real part of its square has expectation \(2\mathbb E(\Re z^k)^2-1\ge2|u_k|^2-1\).

For \(a,b>0\), completing the square gives

$$
a v-b(2v-1)_+^2\le\frac a2+\frac{a^2}{16b},
\qquad 0\le v\le1.
\tag{16}
$$

Apply (15)–(16) to the mode pairs \((2,4)\) and \((3,6)\). With

$$
C=\frac{a_2}{2}+\frac{a_2^2}{16b_4}
+\frac{a_3}{2}+\frac{a_3^2}{16b_6}
=0.1976658704377457\ldots,
\tag{17}
$$

equation (11) is at most

$$
a_1|u_1|^2+C-b_5|u_5|^2.
\tag{18}
$$

Put \(a=|u_1|\) and \(t=489/500\). If \(a\le t\), the bound is at most

$$
a_1t^2+C=0.9628530704377457\ldots<241/250.
\tag{19}
$$

For \(a\ge t\), use the Chebyshev polynomial \(T_5(a)=16a^5-20a^3+5a\). One has

$$
|u_5|\ge T_5(a)\ge T_5(t)>0.
\tag{20}
$$

For completeness, rotate \(u_1\) to the positive real axis and write \(X=\cos\theta\), so \(\mathbb E X=a\) and \(\Re u_5=\mathbb E T_5(X)\). Let \(c=\cos(\pi/5)\). The function equal to \(-1\) on \([-1,c]\) and \(T_5\) on \([c,1]\) is a convex minorant of \(T_5\): at \(c\), \(T_5=-1\), \(T'_5=0\), and \(T''_5(x)=40x(8x^2-3)>0\) for \(x\ge c>4/5\). Jensen gives (20), since \(a\ge t>c\). Consequently the high-\(a\) case of (18) is at most

$$
a_1+C-b_5T_5(t)^2
=0.9633359574059018\ldots<241/250.
\tag{21}
$$

The inequalities in (19) and (21) are checked exactly in the author certificate. This proves (12).

## Bound at every rank

The pressure estimate can be converted into an explicit finite-\(m\) bound without invoking a large-deviation limit:

$$
\boxed{
Z_m^{\mathrm{ph}}(p)
\le\exp\left[\frac{241}{250}m^2+\frac{787}{26}m\right],
\qquad m\ge1.
}
\tag{22}
$$

For \(m\ge2\), choose \(0<\tau<1\). The elementary identity

$$
|1-\tau z|^2=(1-\tau)^2+\tau|1-z|^2
\qquad(|z|=1)
$$

bounds the Weyl density by

$$
\prod_{i<j}|u_i-u_j|^2
\le
\tau^{-m(m-1)/2}(1-\tau)^{-m}
\exp\left[-\sum_{k\ge1}\frac{\tau^k}{k}|\operatorname{Tr}U^k|^2\right].
\tag{23}
$$

The exponential follows by summing the convergent logarithmic Fourier series and separating its \(m\) diagonal terms. The empirical measure convolved with the Poisson kernel of radius \(\sqrt{\tau}\) has moments \(\tau^{k/2}u_k\). It has finite logarithmic energy, so (12) applies. For \(f_k=2\Re(p^k)\),

$$
\begin{aligned}
\sum_{k\ge1}\frac{f_k-\tau^k}{k}|u_k|^2
&=\mathcal F_p(\mu_{\sqrt\tau})
+\sum_{k\ge1}\frac{f_k(1-\tau^k)}{k}|u_k|^2\\
&\le\frac{241}{250}
+2\log\frac{1-s\tau}{1-s}.
\end{aligned}
\tag{24}
$$

Using (23) in the normalized Weyl integral and then (24) gives

$$
Z_m^{\mathrm{ph}}
\le\frac{\tau^{-m(m-1)/2}(1-\tau)^{-m}}{m!}
\exp\left[
\frac{241}{250}m^2
+2m^2\log\frac{1-s\tau}{1-s}
\right].
\tag{25}
$$

Set \(\tau=1-1/m\). The elementary bounds \(-\log(1-1/m)\le1/(m-1)\) and \(\log(m!)\ge m\log m-m\) bound the prefactor by \(e^{3m/2}\). Also,

$$
2m^2\log\frac{1-s\tau}{1-s}
=2m^2\log\left(1+\frac{s}{m(1-s)}\right)
\le\frac{2s}{1-s}m<\frac{374}{13}m.
$$

Since \(3/2+374/13=787/26\), this proves (22) for \(m\ge2\). For \(m=1\), the left side is \(400/29<e^3\), while \(241/250+787/26>3\), so the same bound holds.

Combining (6) and (22) gives a uniform rectangular estimate valid for every \(N\):

$$
\boxed{
\|Q'_{(N^m)}[p]\|_0^2
\le|\phi_m(p)|^2
\exp\left[\frac{241}{250}m^2+\frac{787}{26}m\right].
}
\tag{26}
$$

In particular,

$$
\limsup_{m\to\infty}\ \sup_{N\ge1}
\frac1{m^2}\log\|Q'_{(N^m)}[p]\|_0^2
\le\frac{241}{250}<1.
\tag{27}
$$

The product estimate \(|\phi_m(p)|^2\le\exp[2s/(1-s)]<e^{374/13}\) gives an optional form with a fixed prefactor:

$$
\boxed{
\|Q'_{(N^m)}[p]\|_0^2
\le\exp\left[230000+\frac{193}{200}m^2\right]
\qquad(m,N\ge1).
}
\tag{28}
$$

Indeed, absorb \((787/26)m\) into \(m^2/1000+250(787/26)^2\); the remaining constant plus \(374/13\) is \(77430849/338<230000\). The large constant is explicit but deliberately unoptimized. Equation (26) is usually more informative.

At \(m/N\to1\), equation (27) improves the previous contingency-table upper rate \(2\log2\) and the metric-comparison rate \(-\log(1-s)\). This does not establish a perimeter-order bound or determine the exact area rate. It specifically uses the given complex phase and does not extend by substituting a real nome of the same modulus.

## Consequence for the minimal monomial

Let \(C_{m,N}(p)=[x^{mN}]G_N^{(m)}(x)\). The exact signed projection and transformed coefficient estimate from [batch 37](global-fredholm-complex-rectangle-37.md) state

$$
|C_{m,N}(p)|
\le\frac{s^{m^2}\mathcal L(p)^{mN}}{|\phi_m(p)|^2}
\|Q'_{(N^m)}[p]\|_0^2,
\qquad
\mathcal L(p)=\sup_{k\ge1}(3|1-p^k|)^{1/k}<\frac43.
\tag{29}
$$

The factor \(|\phi_m|^2\) in the new bound (26) cancels its denominator exactly. For \(r=2/7\), the unchanged nome bound \(\log s\le-51/800\), together with \(\log(21/8)>24/25\), therefore gives

$$
\boxed{
\sup_{|x|\le2/7}|x|^{mN}|C_{m,N}(p)|
\le
\exp\left[
\frac{787}{26}m+
\left(\frac{241}{250}-\frac{51}{800}\right)m^2
-\frac{24}{25}mN
\right].
}
\tag{30}
$$

For \(m\le N\), this is at most

$$
\exp\left[\frac{787}{26}m-\frac{239}{4000}mN\right].
$$

If \(N\ge1024\), then \((239/8000)N>787/26\). Summing the geometric bound gives

$$
\boxed{
\sup_{|x|\le2/7}
\sum_{m=1}^{N}|x|^{mN}|C_{m,N}(p)|
\le
\frac{e^{-239N/8000}}{1-e^{-239N/8000}}
\longrightarrow0.
}
\tag{31}
$$

This improves the low-aspect range for the minimal monomial from \(m\le N/2\) to \(m\le N\). The same argument reaches \(m\le17N/16\): the exponent in (30) is then at most \((787/26)m-(223/64000)mN\), which gives geometric decay for all sufficiently large \(N\), explicitly for \(N\ge32768\) after halving that negative coefficient. The separate batch-37 far-sector estimate for \(m\ge32N\) remains valid.

## Author certificate

Run

~~~sh
uv run python research/n4-sym-index-dressed-entropy/work/global_fredholm_projected_norm_39.py
~~~

The [script](global_fredholm_projected_norm_39.py) checks every scalar pressure margin, the complete infinite-mode sign reduction, the finite-rank constants, and the leading-monomial exponents with exact rational arithmetic. Its [output](global-fredholm-projected-norm-39.json) records the certified values. No finite-rank numerical trend is used to infer an asymptotic result. The character projection, moment inequality, convex minorant, and smoothed Weyl bound are proved above.

## Scope

The new positive Haar integral appears only after the transformed polynomial has been projected exactly, and it retains \(2\Re(p^k)\) instead of replacing it by \(2|p|^k\). Thus it is compatible with the obstruction to taking the modulus of the original complete double-unitary sector integrand. It improves the actual transformed norm at the actual complex nome and provides a quantitative building block for keeping additional source factors inside a Hilbert-space contraction.

Equations (26)–(31) concern the rectangular norm and its minimal physical coefficient. They do not bound the self-multiplier and reverse-kernel assembly at positive surplus, the entire finite reconstruction polynomial, or any signed microcanonical coefficient window. The universal entropy proposition remains open.
