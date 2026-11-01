# Massive exchange remainder for a Euclidean current model

The scalar model in [massive resolvent scale](massive-resolvent-scale.md) admits a current-dependent extension with a controlled derivative remainder on a logarithmic frequency window. A static massive field sourced by \(f(x)=x^2\), and coupled to the Maxwell invariant \(\phi F^2\), contributes a mixed radial resolvent. Transferring its derivatives onto the fixed curvature source avoids derivatives of the frequency-dependent current source. At positive Matsubara frequency the source norm grows at most as \(n^4\). On any fixed complex line \(\operatorname{Re}n=\sigma>1/2\), a source lift and a Schrödinger resolvent estimate give the nonoptimal polynomial bound \((1+|n|)^{14}\). Both estimates yield fixed-order remainders uniformly for \(|n|\leq A\log m\).

This is a theorem for the specified scalar–Maxwell exchange model on the classical Euclidean black brane. The actual massive IIB coupling, mixing, and cancellation questions remain as stated in the preceding note.

## Frequency and exchange channel

Use the metric and radial Hilbert space from the preceding calculation, and put

\[
x=(r_h/r)^4=u^2,\qquad b(u)=1-u^2,
\qquad H_r=L^2((0,1),dx/x^2),
\qquad m=ML/4.
\]

For a homogeneous massive scalar at Matsubara frequency \(\omega_n=2\pi nT=2nr_h/L^2\), its dimensionless radial operator is indeed

\[
P_n=P+\frac{n^2\sqrt x}{4(1-x)},
\qquad P=-x^2\partial_x[(1-x)\partial_x].
\tag{1}
\]

The multiplication term follows from \(L^2\omega_n^2/(16F(r))\). For real \(n\), its Friedrichs realization is positive. A derivative expansion involving \(P_n^Nf\) would nevertheless require a separate endpoint-domain check when \(n\ne0\), since the nonvanishing horizon value of \(f\) is incompatible with the singular nonzero-frequency form term.

The exchange considered here has zero internal frequency. One scalar source is the static profile \(f=x^2\); the other comes from a pair of Maxwell modes at opposite external frequencies. A coupling \(\phi F_{\mu\nu}F^{\mu\nu}\) therefore uses the static resolvent \((m^2+P)^{-1}\), even though its quadratic current source depends on \(n\). The fixed scalar and Maxwell coupling constants and the overall geometric factors can be restored after the radial estimate.

## Maxwell source and its real-frequency bound

Let \(A_n(u)\) have boundary value one and the regular horizon branch. At positive integer \(n\), the Euclidean Maxwell equation is

\[
-(bA_n')'+\frac{n^2}{ub}A_n=0,
\qquad A_n(0)=1,
\qquad A_n\sim a_n^{\rm hor}(1-u)^{n/2}\quad(u\to1).
\tag{2}
\]

For \(F_n\) and \(F_{-n}\), strip off the fixed factor \(8/r_h^2\) in their scalar contraction and define

\[
g_n(u)=\frac{n^2u^2}{b}A_n^2+u^3b(A_n')^2.
\tag{3}
\]

The radial measure is \(dx/x^2=2du/u^3\). Near the boundary the Frobenius expansion has \(A_n=1+n^2u\log u+O(u)\); hence \(g_n=O(u^2)+O(u^3\log^2u)\) at each fixed \(n\). At the horizon \(g_n=O((1-u)^{n-1})\), which is square-integrable for \(n\geq1\). The mode \(n=0\) has \(A_0=1\) and \(g_0=0\).

A uniform estimate follows without bounding Frobenius coefficients. Set \(y=\operatorname{artanh}u\). Equation (2) becomes

\[
\frac{d^2A_n}{dy^2}=n^2\coth y\,A_n.
\]

The maximum principle, using \(e^{-ny}\) as a positive supersolution, gives \(0<A_n\leq e^{-ny}\). The decaying horizon branch has vanishing derivative at infinity, so for \(n\geq1\),

\[
0\leq-\frac{dA_n}{dy}
=n^2\int_y^\infty\coth v\,A_n(v)\,dv
\leq n^2D(y),
\qquad
D(y)=2\operatorname{artanh}(e^{-y})-e^{-y}.
\tag{4}
\]

Here \(D(y)=O(1+|\log y|)\) at zero and \(D(y)=O(e^{-y})\) at infinity. In this coordinate,

\[
\|g_n\|_{H_r}^2
=2\int_0^\infty\frac{u}{1-u^2}
\left[n^2A_n^2+u(A_{n,y})^2\right]^2dy.
\]

Consequently

\[
\boxed{\|g_n\|_{H_r}\leq Cn^4,\qquad n\geq1,}
\tag{5}
\]

where an explicit finite constant is

\[
C^2=2\int_0^\infty\frac{\tanh y}{1-\tanh^2y}
\left[e^{-2y}+\tanh y\,D(y)^2\right]^2dy.
\]

The integrand is \(O(y)\) at zero and \(O(e^{-2y})\) at infinity. Thus neither the boundary logarithm nor the smooth horizon costs more than a polynomial in frequency. The proof also applies to real \(n\geq1\), although only integer values are ordinary Euclidean circle modes.

## Fixed-order mixed resolvent

Define the exchange contribution, with the fixed coupling and geometric factors removed, by

\[
\mathcal E_n(m)=\int_0^1g_n(x)\,[(m^2+P)^{-1}f](x)\,\frac{dx}{x^2}.
\tag{6}
\]

This expression uses a bilinear pairing, which is relevant when \(n\) is continued to complex values. For real \(n\) it agrees with the usual real Hilbert-space pairing. Since

\[
Px^k=-k(k-1)x^k+k^2x^{k+1},
\]

the fixed source belongs to \(D(P^N)\) for every \(N\). The resolvent identity acting on \(f\) yields

\[
\mathcal E_n(m)
=\sum_{k=0}^{N-1}\frac{(-1)^k b_k(n)}{m^{2k+2}}
+\mathcal R_{N,n}(m),
\qquad
b_k(n)=\int g_nP^kf\,\frac{dx}{x^2},
\]

\[
\mathcal R_{N,n}(m)
=\frac{(-1)^N}{m^{2N}}
\int g_n(m^2+P)^{-1}P^Nf\,\frac{dx}{x^2}.
\tag{7}
\]

Self-adjoint positivity gives \(\|(m^2+P)^{-1}\|\leq m^{-2}\). Hence

\[
\boxed{
|\mathcal R_{N,n}(m)|
\leq\frac{\|g_n\|_{H_r}\|P^Nf\|_{H_r}}{m^{2N+2}}.
}
\tag{8}
\]

The source norm is explicit: \(\|P^Nf\|^2=a_{2N}\), with the moments \(a_j\) calculated in [the spectral model](massive-resolvent-scale.md). For any fixed \(N,A\), (5) proves

\[
\sup_{1\leq n\leq A\log m}
|\mathcal R_{N,n}(m)|
\leq C_{N,A}m^{-2N-2}(\log m)^4.
\tag{9}
\]

No domain assumption or norm estimate for \(P^Ng_n\) is needed. The mixed remainder need not have a fixed sign, unlike the diagonal resolvent in the earlier note.

## Complex frequency line

The bound can be extended to a line suited to the Euclidean Bromwich representation. Fix \(\sigma>1/2\) and let \(n=\sigma+i\tau\). Define \(A_n\) by analytic continuation of the decaying horizon solution; in (3) use \(A_n^2\), not its absolute square.

Introduce the optical coordinate \(s\) and wavefunction \(\psi_n\):

\[
\frac{ds}{du}=\frac1{\sqrt u(1-u^2)},\qquad s(0)=0,
\qquad \psi_n=u^{-1/4}A_n.
\]

Then

\[
(\mathscr H+n^2)\psi_n=0,
\qquad
\mathscr H=-\partial_s^2+V(s),
\qquad
V=\frac{(1-u^2)(3+5u^2)}{16u}\geq0.
\tag{10}
\]

The self-adjoint Friedrichs operator \(\mathscr H\) has \(V=3/(4s^2)+O(s^2)\) at the boundary and \(V=O(e^{-2s})\) at the horizon. Its normalizable form domain is contained in \(H_0^1(0,\infty)\). Moreover,

\[
\| (\mathscr H+n^2)^{-1}\|
\leq\operatorname{dist}(-n^2,[0,\infty))^{-1}
\leq\sigma^{-2}.
\tag{11}
\]

The boundary source is not itself square-integrable in this wavefunction. To treat it, choose a smooth cutoff \(\chi\) equal to one near zero and vanishing beyond a fixed finite \(s\), and use the lift

\[
\ell_n(s)=\chi(s)u^{-1/4}[1+n^2u\log u],
\qquad r_n=(\mathscr H+n^2)\ell_n.
\tag{12}
\]

The logarithmic term cancels the non-square-integrable residual. Indeed, \(\mathscr H(u^{-1/4})=0\). In the preceding coordinate \(y\), if \(b_1=u\log u\), then \(b_{1,yy}=1/u+O(u\log u)\), and

\[
\mathscr H(u^{-1/4}b_1)+u^{-1/4}
=O(u^{7/4}\log u).
\]

Thus \(r_n=O((1+|n|)^4s^{3/2}(1+|\log s|))\) near zero and

\[
\|r_n\|_2\leq C(1+|n|)^4.
\]

Set \(v_n=-(\mathscr H+n^2)^{-1}r_n\), so that \(\psi_n=\ell_n+v_n\) is the boundary-source solution. With \(K=1+|n|\), (11) and the energy identity give

\[
\|v_n\|_2\leq C_\sigma K^4,
\qquad
\|v_n'\|_2\leq C_\sigma K^5.
\tag{13}
\]

These bounds also control the endpoint needed for the quadratic source. On fixed intervals bounded away from zero, the ODE gives \(\|v_n''\|_2\leq C_\sigma K^6\), hence polynomial pointwise bounds for \(v_n,v_n'\). Near zero, Hardy's elementary estimate \(|v_n(s)|\leq\sqrt s\|v_n'\|_2\), followed by \(v_n''=(V+n^2)v_n+r_n\), gives

\[
|v_n'(s)|\leq C_\sigma K^7(1+s^{-1/2}).
\]

Multiplying by \(u^{1/4}\asymp\sqrt s\) and including the lift shows that \(A_n\) and \(\partial_sA_n\) are bounded respectively by \(C_\sigma K^5\) and \(C_\sigma K^7\) near the boundary. These intentionally loose bounds are sufficient for integrability.

At the horizon a decaying Jost solution \(J_n\) obeys

\[
J_n(s)=e^{-ns}
+\int_s^\infty\frac{\sinh(n(t-s))}{n}V(t)J_n(t)\,dt.
\]

After multiplication by \(e^{ns}\), its Volterra kernel has absolute value at most \(V(t)/|n|\). Choose a fixed sufficiently large \(s_0\), depending on \(\sigma\), so that \(\int_{s_0}^\infty V/\sigma\) is small. The Volterra bound then gives \(|e^{ns_0}J_n(s_0)|\geq1/2\) and

\[
|J_n(s)|+\frac{|J_n'(s)|}{K}
\leq C_\sigma e^{-\sigma s},\qquad s\geq s_0.
\]

The square-integrable solution \(\psi_n\) is a multiple of this Jost solution. Its polynomial value at \(s_0\) bounds that multiple, so

\[
|A_n(s)|\leq C_\sigma K^5e^{-\sigma s},
\qquad |\partial_sA_n(s)|\leq C_\sigma K^6e^{-\sigma s}
\quad(s\geq s_0).
\tag{14}
\]

Finally, the complex-source norm has the estimate

\[
\|g_n\|_{H_r}^2
\leq2\int_0^\infty\frac{u^{3/2}}{1-u^2}
\left[|n|^2|A_n|^2+|\partial_sA_n|^2\right]^2ds.
\]

Its weight is \(O(s^3)\) at zero and \(O(e^{2s})\) at infinity. The endpoint estimates therefore prove

\[
\boxed{
\|g_{\sigma+i\tau}\|_{H_r}
\leq C_\sigma(1+|\sigma+i\tau|)^{14},
\qquad \sigma>\frac12.
}
\tag{15}
\]

The horizon integral converges precisely under the sufficient condition \(4\sigma-2>0\). Holomorphic dependence in \(\operatorname{Re}n>1/2\) follows from the source-lift resolvent construction and these locally uniform endpoint bounds.

## Consequence and scope

Combining (8) and (15), on any fixed line \(1/2<\operatorname{Re}n=\sigma<1\),

\[
\boxed{
|\mathcal R_{N,n}(m)|
\leq C_{N,\sigma}m^{-2N-2}(1+|n|)^{14}.
}
\tag{16}
\]

In particular, the logarithmic window gives \(O(m^{-2N-2}(\log m)^{14})\), with an extra inverse squared mass relative to the last retained term. Through \(m^{-6}\), for example, the remainder is \(O(m^{-8}(\log m)^{14})=o(m^{-6})\). Finite subtraction of the first two local terms does not change this estimate.

For dimensionless frequency \(Q=\beta\omega_E=2\pi n\), this line lies in \(\pi<\operatorname{Re}Q<2\pi\), inside the [exact thermal contour range](vertical-frequency-transfer.md). Unlike discrete Matsubara data alone, (16) supplies a continuous complex-frequency estimate for this model. Polynomial growth of the model coefficients and remainder is compatible with the exponentially damped contour kernel on every narrower physical strip. It can therefore be used with that contour representation when the model exchange is inserted with its fixed coupling normalization.

No analogous estimate for the complete IIB string field system is claimed. [The subsequent supermultiplet calculation](massive-supermultiplet-coupling.md) establishes nonzero physical vacuum cubic data for the current and stress tensor, closing the separate current-polarization gap. The model's complete static scalar source and nonlinear completion still have not been identified with a nonzero invariant thermal contribution. The calculation establishes a concrete uniform-remainder mechanism for a massive current exchange; it does not replace the missing full-string input or prove off-strip bounce continuation.
