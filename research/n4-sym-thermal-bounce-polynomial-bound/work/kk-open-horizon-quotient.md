# Exact open horizon quotient and its suppression

## Result

The actual classical incoming column can be obtained from a single physical-horizon monodromy and two origin-regular central solutions. This closes an exact open-connection numerator representation without taking a root of origin monodromy or dividing by a unit-modulus compact-cycle factor.

Use horizon units and the canonical wall

\[
\Omega=e^{i\pi/4}W,\qquad k=e^{-i\pi/4}K,
\qquad Q=\sqrt{W^2+K^2},\qquad L=1+Q.
\]

Let $(a,b)$ be the source and response of the positive central regular solution, and $(a_-,b_-)$ those of the same regular solution with $(W,K)\mapsto(iW,iK)$. All four are real for real $W,K$. Put

\[
q_h=e^{-\pi\Omega/2},\qquad
m_+=b/a,\qquad
a_g=ia_-,\qquad b_g=-ib_--\frac{\pi Q^2}{4}a_-.
\tag{1}
\]

Then the full physical incoming boundary ratio in the central real basis is exactly

\[
\boxed{
m_{\rm in}=\frac{b-q_hb_g}{a-q_ha_g},
\qquad
m_{\rm in}-m_+
=\frac{q_h\left[i(b_-+a_-m_+)+\frac{\pi Q^2}{4}a_-\right]}
{a-iq_ha_-}.
}
\tag{2}
\]

For $W\geq1$ and every $K\geq0$, the proved central estimates imply

\[
\boxed{
|m_{\rm in}-m_+|
\leq C L^6(1+\log L)
\exp\!\left[-\frac{\pi W}{\sqrt2}
-\frac{W\mathcal D(K/W)}{\sqrt2}\right].
}
\tag{3}
\]

Here $\mathcal D$ is the positive action gap of [kk-canonical-action-gap.md](kk-canonical-action-gap.md). The same estimate bounds the exact reflection-odd response, up to its fixed factor $\pi^2/2$. Every fixed frequency/momentum derivative of the analytic remainder in (2) obeys the same exponential envelope with a conservative polynomial factor $L^{10}(1+\log L)$, in the fixed-radius complex neighborhoods specified below.

These are bounds for the actual full classical connection remainder relative to an exact central comparison. They are stronger than a formal-series cancellation statement. They still do not identify the leading term with a single future-bounce exponential or establish the first effective-order or finite-rank remainder.

## Two central regular solutions

The central equation and its positive source are those of [kk-central-ray-source.md](kk-central-ray-source.md). Write $r=e^{-i\pi/4}x$, and normalize the regular solution $f_+(0)=1$. At the boundary,

\[
f_+(x)=a x^{-1}
+\left[b-\frac{Q^2a}{2}\log x\right]x^{-3}+\cdots.
\tag{4}
\]

The continued regular solution $f_-(x)=f_+(x;iW,iK)$ satisfies the negative central pencil and has

\[
f_-(x)=a_-x^{-1}
+\left[b_-+\frac{Q^2a_-}{2}\log x\right]x^{-3}+\cdots.
\tag{5}
\]

The source normalization at the origin is the same. The logarithmic boundary constants in (4)–(5) are the zero-finite-source convention used in [kk-central-ray-connection.md](kk-central-ray-connection.md).

The central differential equation has the exact rotation covariance

\[
f_+(ix;W,K)=f_+(x;iW,iK)
\tag{6}
\]

near the origin. Both sides solve the corresponding transformed equation and have the same analytic regular series there. The two parameter signs are essential; (6) does not rotate the coordinate while silently holding its equation fixed.

## The actual clockwise physical-horizon loop

Continue $f_+$ from its regular origin along the positive imaginary $x$ ray to large radius, then return clockwise through the outer quadrant to the positive real boundary. Denote the resulting solution on the positive ray by $g$.

Relative to the direct origin-to-positive-ray path, this path makes one clockwise loop around the single horizon $x=e^{i\pi/4}$, which is the physical horizon $r=1$. A small connecting arc near the regular origin contributes no monodromy. No other horizon lies in that quadrant. Thus

\[
g=M_h^{-1}f_+,
\tag{7}
\]

where $M_h$ is the positive physical-horizon monodromy. This identifies an actual contour, rather than choosing a matrix root of a known monodromy.

Equation (6) identifies the radial part of this continuation with $f_-$. At its outer endpoint the argument is $-ix$, with the inherited logarithm $\log(-ix)=\log x-i\pi/2$. Substitution in (5) gives

\[
g=a_gS+b_gN,
\qquad
a_g=ia_-,\qquad
b_g=-ib_--\frac{\pi Q^2}{4}a_-.
\tag{8}
\]

The finite term in $b_g$ comes from the boundary logarithm. It cannot be dropped before forming the full quotient.

The physical incoming and outgoing exponents at $r=1$ are $\mp i\Omega/4$. Their clockwise monodromy eigenvalues are respectively $q_h=e^{-\pi\Omega/2}$ and $q_h^{-1}$. If

\[
f_+=\alpha h_{\rm in}+\beta h_{\rm out},
\]

then (7) gives $g=q_h\alpha h_{\rm in}+q_h^{-1}\beta h_{\rm out}$. Therefore

\[
\boxed{f_+-q_hg=(1-q_h^2)\alpha h_{\rm in}.}
\tag{9}
\]

Taking its boundary ratio proves (2), whenever the displayed vector is nonzero. The denominator argument below proves that nonvanishing on the wall for $W>0$. The construction also continues analytically away from exceptional local Frobenius exponent differences.

As a phase check, at $W=K=0$ the limiting expression gives $m_{{\rm in},c}=ib_0/a_0$, hence $m_{{\rm in},r}=b_0/a_0=-2\Gamma(3/4)^2/\Gamma(1/4)^2$. Independently, the two static boundary solutions $r^{-1}{}_2F_1(1/4,1/4;1/2;r^{-4})$ and $r^{-3}{}_2F_1(3/4,3/4;3/2;r^{-4})$ have horizon logarithms canceled by exactly that ratio. This checks the horizon orientation and the boundary rotation in this new identity.

## Exact denominator bound

Let $T\geq0$ be the positive trace-class central pencil. The source determinant identities give

\[
\frac a{a_0}=\det(1+T),\qquad
\frac{a_-}{a_0}=\det(1-T).
\]

The second identity is analytic continuation of the same normalized source, including through its possible zeros. It is not a reciprocal determinant. Thus

\[
\left|\frac{a_-}{a}\right|
=\prod_j\frac{|1-t_j|}{1+t_j}\leq1.
\tag{10}
\]

Since $|q_h|=e^{-\pi W/(2\sqrt2)}<1$,

\[
\boxed{|a-iq_ha_-|\geq a(1-|q_h|)>0.}
\tag{11}
\]

This proves that (9) is nonzero and gives an actual zero-free incoming source representation at the wall. Zeros of $a_-$ do not produce poles in (2). The estimate uses the full Fredholm source, rather than bounding each intermediate WKB mutation factor separately.

## Actual numerator bound

The energy and boundary-flux estimates in [kk-negative-central-response.md](kk-negative-central-response.md), uniform also at $K=0$, give for $Q\geq1$

\[
|a_-|\leq e^{\pi/(4\sqrt2Q)},\qquad
|b_-|\leq3Q^2(1+\log Q),\qquad
|m_+|\leq2Q^2(1+\log Q).
\tag{12}
\]

Consequently the bracket in (2) is bounded by $CL^2(1+\log L)$. The positive central source satisfies the full-parameter bound from [kk-central-source-action-bound.md](kk-central-source-action-bound.md),

\[
a\geq\frac{e^{\mathcal S(W,K)-2}}{2\sqrt2L^4},
\qquad
\mathcal S(W,K)=\frac{W[\pi/2+\mathcal D(K/W)]}{\sqrt2}.
\tag{13}
\]

Combining (11)–(13) and $|q_h|=e^{-\pi W/(2\sqrt2)}$ proves (3). No exponentially small quantity has been inferred from an algebraic error estimate: the exponential comes from the explicit horizon eigenvalue and a lower bound for the exact positive central source, while the numerator has its own polynomial estimate.

The exact reflection-odd quantity in [kk-central-ray-connection.md](kk-central-ray-connection.md) is

\[
\mathcal G_{\rm odd}=-\frac{\pi^2}{2}\operatorname{Im}m_{\rm in}.
\]

Since $m_+$ is real, (3) gives

\[
|\mathcal G_{\rm odd}|
\leq C L^6(1+\log L)
e^{-\pi W/\sqrt2-W\mathcal D(K/W)/\sqrt2}.
\tag{14}
\]

After removing the absolute size of the future-bounce baseline $e^{i\Omega\mathcal A_0}$, the remaining gap is $e^{-W\mathcal D(K/W)/\sqrt2}$.

## Fixed complex neighborhood and derivative

The quotient (2), with all squared parameters and boundary coefficients analytically continued, is holomorphic near each real wall point. A fixed-radius Cartesian neighborhood is sufficient for symbol derivatives there; it is not a fixed-angle frequency wedge at arbitrarily large $W$.

Here is a uniform estimate on such neighborhoods. Take $|\delta W|,|\delta K|\leq\rho$ with fixed sufficiently small $\rho>0$, and retain $Q,L$ from the real center. For the negative pencil, use the real reference

\[
Z_0^2=K^2x^2+\frac{W^2x^6}{1+x^4},\qquad
\varepsilon=L^{-1}.
\]

Its complex ground-transformed energy obeys

\[
E'\leq\frac{u_0+|\delta V|}{Z_0}E,
\qquad E=|g|^2+|pg'/Z_0|^2.
\tag{15}
\]

On $[0,\varepsilon]$, absolute Volterra comparison with the positive pencil bounds $g$ and the endpoint energy by a constant depending only on $\rho$. The apparent $K=0$ division is harmless at this positive cutoff: the perturbing $\rho^2x$ term contributes at most $C\rho^2/(Q\varepsilon)\leq2C\rho^2$ to the scaled endpoint derivative.

On $[\varepsilon,\infty)$ the relevant integral bounds are

\[
\frac{u_0}{Z_0}\leq\frac1{Q(1+x^4)},\qquad
\frac{K v_K}{Z_0}\leq\frac1{\sqrt{1+x^4}},\qquad
\frac{W v_W}{Z_0}\leq\frac{x^2}{1+x^4},
\]

\[
\frac{v_K}{Z_0}\leq\frac1{Qx^2},\qquad
\frac{v_W}{Z_0}\leq\frac{x^2}{Q(1+x^4)},
\tag{16}
\]

where $v_K=x/\sqrt{1+x^4}$ and $v_W=x^5/(1+x^4)^{3/2}$. All their integrals are bounded uniformly, including $\int_\varepsilon^\infty dx/(Qx^2)\leq2$. Thus $|a_-|\leq C_\rho$ and $|b_-|\leq C_\rho L^2(1+\log L)$ throughout the polydisc. The boundary coefficient follows either from the renormalized flux argument or from the explicit complex-data map in [kk-boundary-frobenius-bound.md](kk-boundary-frobenius-bound.md).

For the positive pencil, absolute Volterra comparison bounds its regular solution by the one with absolute squared parameters. The action difference under a fixed perturbation is bounded: $\partial_W\mathcal S\leq\pi/(2\sqrt2)$ and $\partial_K\mathcal S\leq\sqrt2\ell$. Combining its upper source estimate with the fixed-polydisc lower determinant estimate therefore bounds the normalized ground function by $C_\rho L^4$. The integral equation also bounds its absolute flux by the positive comparison flux, which is at most the corresponding $Zg$. At $x=L$ this gives normalized flux $O_\rho(L^6)$. The same boundary map gives the conservative bound $|m_+|\leq C_\rho L^6(1+\log L)$.

Also $|q_h|\leq C_\rho e^{-\pi W/(2\sqrt2)}$ and $|a|^{-1}\leq C_\rho L^4e^{-\mathcal S(W,K)}$. Since $\mathcal S\geq cQ$, there is a fixed $W_0$ such that $|iq_ha_-/a|\leq1/2$ throughout these neighborhoods whenever $W\geq W_0$, uniformly in $K\geq0$. Hence

\[
|m_{\rm in}-m_+|
\leq C_\rho L^{10}(1+\log L)
e^{-\pi W/\sqrt2-W\mathcal D(K/W)/\sqrt2}
\tag{17}
\]

on the polydisc. Cauchy's formula on a smaller fixed radius now proves the same bound, with derivative-dependent constants, for every fixed $\partial_W^j\partial_K^m$ at the real center and within the smaller neighborhood. This is a quantitative analytic continuation of the numerator quotient through the wall, not an estimate for an unrestricted fixed angular wedge.

## Isolation that is still required

Equation (2) has an exact geometric expansion in $iq_ha_-/a$, whose modulus is below one. Its leading term is

\[
\frac{q_h}{a}\left[i(b_-+a_-m_+)+\frac{\pi Q^2}{4}a_-\right].
\]

The remaining terms are bounded by that term's absolute majorant times $|q_ha_-/a|/(1-|q_ha_-/a|)$. This isolates the first horizon-monodromy iteration algebraically. The negative-pencil coefficients still carry their full oscillatory content, including the paired turning contributions. Calling this first iteration a pure future-bounce exponential would require its asymptotic identification and matching to the core coefficient; that step is not supplied by the geometric series alone.

In particular, a locally uniform, exponentially normalized comparison of the actual reflection-odd quotient with its fixed-$\kappa$ core multiplier remains to be proved. A bound for the entire numerator or an algebraic error in a complete solution does not establish that comparison after division by the small bounce exponential. The exact expression (2) specifies the actual source/response quantities for such a matching calculation; it does not replace that calculation. Uniform tails can support dominated convergence only once the appropriate local comparison is established.

The result concerns the actual classical open response and its exact reflection-odd part. The first effective-order operator is singular at the origin, so its continuation is not obtained by silently imposing the same regular-origin condition at finite correction. Its formal insertion and higher-order completion remain separate. No statement here settles the prescribed finite-rank endpoint bound.
