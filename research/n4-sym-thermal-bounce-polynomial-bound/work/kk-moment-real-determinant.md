# Real determinant representation of the KK moment

## Result and scope

The signed moment $M_1$ admits a real-axis integral involving only a canonically normalized quartic-oscillator connection and two regular parameter derivatives. The derivation fixes the phase multiplying the index-dependent determinant and retains the normalization needed when its quadratic potential varies. These details matter for evaluating $M_1$: using the opposite index phase, or normalizing each determinant separately at zero energy without restoring the ratios, changes the derivatives.

The formula below is an analytic representation of the already convergent moment. It does not prove its sign or nonvanishing. Its intended immediate use is a controlled numerical diagnostic or a further spectral identity.

## Canonical quartic Wronskian

Use the regular core family from [kk-core-projective-reduction.md](kk-core-projective-reduction.md),

\[
\chi''+\left[\frac q4+c+\frac\sigma{4q}
+\frac{1-9\eta^2}{4q^2}\right]\chi=0.
\tag{1}
\]

The rotation and Liouville map used in [kk-core-decay-sector.md](kk-core-decay-sector.md) give

\[
-u''+\left[t^4+b t^2+\frac{\ell^2-1/4}{t^2}\right]u=Eu,
\qquad
E=e^{-i\pi/3}\sigma,
\quad b=-4ce^{-2i\pi/3},
\quad \ell=3\eta.
\tag{2}
\]

Let $F(E,b,\ell;t)$ be the analytic Frobenius solution normalized by $F\sim t^{1/2+\ell}$ at zero. Let $G(E,b,\ell;t)$ be the positive-ray recessive solution normalized by

\[
G\sim t^{-1}\exp(-t^3/3-bt/2)
\tag{3}
\]

with unit leading coefficient and no additive constant in the phase primitive. Define the unnormalized Wronskian

\[
W(E;b,\ell)=\operatorname{Wr}(F,G).
\tag{4}
\]

The Frobenius exponent is an analytic parameter through $\ell=0$. The canonical connection is even in $\eta$, but the individual $W$ generally is not. No derivative of a singular Friedrichs operator with respect to $\ell^2$ is used.

## Exact phase in the rotated relation

Put $\omega_6=e^{i\pi/3}$. The adjacent canonical recessive solutions can be written

\[
G_j(t;E,b,\ell)
=\omega_6^{j/2}
G(\omega_6^{-j}t;\omega_6^{2j}E,
\omega_6^{4j}b,\ell),\qquad j=\pm1.
\tag{5}
\]

The prefactor fixes their Wronskians. On the common positive-ray asymptotic chart, the dominant pieces are $G_1\sim i t^{-1}e^{t^3/3+bt/2}$ and $G_{-1}\sim-i t^{-1}e^{t^3/3+bt/2}$. Their sum is therefore recessive and obeys $G_{-1}+G_1=C G_0$. In the inherited core convention the multiplier is $\mathfrak R=-C$.

The Frobenius scaling is

\[
F(t;E,b,\ell)
=\omega_6^{j(1/2+\ell)}
F(\omega_6^{-j}t;\omega_6^{2j}E,
\omega_6^{4j}b,\ell).
\]

Combining this with (5) and its derivative gives

\[
\operatorname{Wr}(F,G_j)
=\omega_6^{j\ell}
W(\omega_6^{2j}E;\omega_6^{4j}b,\ell).
\tag{6}
\]

Applying $\operatorname{Wr}(F,\cdot)$ to the exact connection proves

\[
\boxed{
\mathfrak R(c,\sigma,\eta)
=-\frac{
e^{-i\pi\eta}W(\omega_6^{-2}E;\omega_6^{-4}b,3\eta)
+e^{i\pi\eta}W(\omega_6^2E;\omega_6^4b,3\eta)}
{W(E;b,3\eta)}.
}
\tag{7}
\]

At $c=\sigma=0$ the ratio gives $-2\cos(\pi\eta)$, matching the canonical Bessel connection. For general parameters, evenness in $\eta$ is inherited from (1); it is not a symmetry of each separate determinant.

The $b$-dependent Wronskian normalization in (4) is essential. Replacing $W(E;b,\ell)$ by $D(E;b,\ell)=W(E;b,\ell)/W(0;b,\ell)$ in (7) requires restoring the factors $W(0;\omega_6^{\pm4}b,\ell)/W(0;b,\ell)$. They contribute to the first $b$ derivative. At $b=0$ those factors cancel, which is why the zero-deformation determinant formula alone does not expose this issue.

## Real family on the canonical moment ray

Write $a=e^{-2i\pi/3}$, $\sigma=as$, $s\geq0$, and choose $c=-a^2b/4$ with $b$ real. Then $E=-s$. For real $b,\eta$, the numerator terms in (7) are conjugates and its denominator is real. Define

\[
\boxed{
T(s,b,\eta)
=-\frac{2\operatorname{Re}\!\left[
e^{-i\pi\eta}
W(e^{i\pi/3}s;e^{2i\pi/3}b,3\eta)
\right]}{W(-s;b,3\eta)}.
}
\tag{8}
\]

It is the real canonical connection $\mathfrak R(-a^2b/4,as,\eta)$ and is even in $\eta$. The upper-energy Wronskian carries the **minus** phase $e^{-i\pi\eta}$. The denominator remains nonzero for sufficiently small real parameters and all $s\geq0$: base positivity handles finite energy, continuity handles a compact perturbation, and the uniform large-energy Wronskian estimate handles the tail.

The index derivative below means the analytic coefficient $[\eta^2]T$. Symmetric finite differences of the complete $T$ can approximate it; differentiating one chosen spectral domain in $\eta^2$ would not implement this definition.

## Real integral for the first-order moment

Let $\widehat F(\sigma)$ denote the first variation, so that the function called $F(\kappa)$ in [kk-local-bounce-moment.md](kk-local-bounce-moment.md) is $\widehat F(\kappa^2)$. Define the real polynomials

\[
\begin{aligned}
P_0(s)&=\frac{8057}{62914560}s^5
-\frac{2451437}{9830400}s^2,\\
P_1(s)&=\frac{8057}{94371840}s^4
-\frac{39113}{230400}s,\\
P_2(s)&=-\frac{8057}{62914560}s^6
+\frac{40723}{163840}s^3-\frac{5905}{1536}.
\end{aligned}
\tag{9}
\]

The projective coefficients obey $c_0(as)=a^2P_0(s)$, $c_1(as)=aP_1(s)$ and $c_2(as)=P_2(s)$. Since $\partial_c=-4a\partial_b$ and $\partial_\sigma=a^{-1}\partial_s$ on this chart, the regular-parameter identity gives

\[
\boxed{
\widehat F(as)
=-4P_0(s)T_b(s,0,0)
+4P_1(s)T_s(s,0,0)
-\frac49P_2(s)[\eta^2]T(s,0,\eta).
}
\tag{10}
\]

All quantities on the right are real. The canonical momentum Jacobian is $\kappa^2d\kappa=-\tfrac12s^{1/2}ds$. Therefore

\[
M_1=2\int_0^\infty s^{1/2}
\left[P_0T_b-P_1T_s+\frac{P_2}{9}[\eta^2]T\right]ds.
\tag{11}
\]

The momentum derivative can be removed by integration by parts. The endpoint term vanishes because $P_1(s)=O(s)$ near zero and all relevant parameter derivatives have the proved exponential envelope at infinity. The resulting formula is

\[
\boxed{
M_1=2\int_0^\infty s^{1/2}\left[
P_0(s)T_b(s,0,0)
+\left(\frac{8057}{20971520}s^3-\frac{39113}{153600}\right)T(s,0,0)
+\frac{P_2(s)}9[\eta^2]T(s,0,\eta)
\right]ds.
}
\tag{12}
\]

This representation uses no numerical momentum derivative and no raw singular insertion at the origin. It can be evaluated by canonical Wronskians with real spectral energy in the denominator and one complex conjugate pair in the numerator. It remains a signed integral. No positivity or cancellation identity sufficient to settle $M_1\ne0$ has been derived here.
