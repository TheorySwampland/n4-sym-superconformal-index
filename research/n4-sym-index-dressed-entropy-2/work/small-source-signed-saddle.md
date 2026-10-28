# Signed amplitude in the complex unit-root layer

Date: 2026-10-28. Sixth analytic batch. Status: a complete original-contour amplitude with a uniform first correction, and a larger growing complex tube. No fixed nonzero scalar-phase pressure theorem is established. The new derivation has not been independently reviewed.

The complete signed index has the evaluated asymptotic

\[
 \boxed{
 D_N(e^{-z/N^2})I_N(e^{-z/N^2},u,v,p)
 =1+\frac zN\,\mathcal H(u,v,p)+O(N^{-2}),}
 \tag{1}
\]

uniformly for \(z\) in every compact subset of \(\operatorname{Re}z>0\), for a fixed compact transverse-radius interval in \((0,1)\), and for all three transverse phases. Here

\[
 D_N(x)=\prod_{j=2}^N(1-x^j),\qquad
 \mathcal H(u,v,p)=\sum_{m\ge1}
 \left[1-\frac{(1-u^m)(1-v^m)}
 {(1-p^m)(1-(uv/p)^m)}\right].
 \tag{2}
\]

The sum is uniformly convergent. In particular, (1) covers \(t=2/9\) and \(t=1/4\) with every transverse phase retained. It gives eventual nonvanishing and the full complex leading original-index amplitude

\[
 \boxed{
 I_N(e^{-z/N^2},u,v,p)
 =\frac{e^{z/4}}{N!}\left(\frac{N^2}{z}\right)^{N-1}
 [1+O(N^{-1})].}
 \tag{3}
\]

This is stronger than a zero-pressure upper bound on a moving phase arc: it controls the signed value relatively, including its phase, the original gauge contour, the complete physical bath, and the \(SU(N)\) subtraction. The pure positive-scalar amplitude is an inherited result; the new content is uniform complex continuation with a controlled remainder and first correction.

A separate exact comparison proves convergence to one on growing scalar tubes with an explicit sufficient condition, given in (22) below. Neither result bounds the supremum over the full scalar phase circle. No positive signed pressure at a fixed nonzero scalar phase was proved in this batch, and the proposed small-transverse-radius confinement remains neither established nor refuted by this branch.

## Physical source

The root repository guide, the unit [entry](../ENTRY.md), current report, [sharp pressure tolerance](scalar-pressure-tolerance.md), [phase-uniformity theorem](scalar-phase-uniformity.md), and [complete scalar convergence target](global-scalar-convergence.md) were read. The exact finite-rank Gaussian–Cauchy identity and positive-real scalar estimates below are adopted from the pinned [Gaussian-Fredholm source](../../n4-sym-index-dressed-entropy/work/gaussian-fredholm.md) at \(\texttt{fa83ee2}\), without rerunning its proof. The new full complex calculation is in [the canonical specialist derivation](../tmp/small-source-complex-gww.md); [the angular comparison derivation](../tmp/small-source-scalar-amplitude.md) supplies the growing tube.

Fix

\[
 K\Subset\{z:\operatorname{Re}z>0\},\qquad
 0<t_-\le t\le t_+<1,
\]
\[
 x=x_N=e^{-z/N^2},\qquad
 |u|=|v|=|p|=t,\qquad q=xuv/p.
 \tag{4}
\]

Every transverse phase is arbitrary. The exact original letter is

\[
 f_m=x^m+g_m,\qquad
 g_m=(1-x^m)h_m(x),\qquad
 h_m(x)=1-\frac{(1-u^m)(1-v^m)}{(1-p^m)(1-q^m)},
 \qquad G_N=\sum_{m\ge1}\frac{g_m}{m}.
 \tag{5}
\]

All modes, including the first, remain in the new Gaussian calculation. If
\(Z_N[x,g]\) denotes the \(U(N)\) integral without the singlet subtraction, its exact scalar reference and normalization are

\[
 Z_N^{\mathrm{sc}}(x)=(x;x)_N^{-1},\qquad
 D_N(x)I_N=e^{-G_N}\frac{Z_N[x,g]}{Z_N^{\mathrm{sc}}(x)}.
 \tag{6}
\]

Thus the dependent fugacity and complete special-unitary factor are fixed before taking a limit.

For \(H_m=6t_+^m/(1-t_+^m)^2\), the complete physical source obeys

\[
 |h_m(x)|\le H_m,\qquad
 \frac{|g_m|}{m}\le\frac{Z H_m}{N^2},
 \qquad Z=\max_{z\in K}|z|.
 \tag{7}
\]

The second inequality follows from
\(|1-e^{-zm/N^2}|\le |z|m/N^2\), valid for every mode because \(\operatorname{Re}z>0\). It is not a fixed-mode truncation.

## Exact canonical contour

For independent standard circular complex Gaussians \(\xi_m\), define

\[
 V_\xi(w)=\sum_{m\ge1}\sqrt{g_m/m}
              (\xi_mw^m+\overline{\xi_m}w^{-m}),
 \qquad
 Y=2\sqrt Z\sum_{m\ge1}\sqrt{H_m}|\xi_m|.
 \tag{8}
\]

The same square root multiplies both fields. Its contraction gives the actual complex \(g_m\), and

\[
 (V_\xi)_0=0,\qquad \|V_\xi\|_\infty\le Y/N,
 \qquad \mathbb E e^{bY^2}<\infty
 \tag{9}
\]

for one fixed \(b>0\). An elementary proof of the last statement uses
\((\sum b_m|\xi_m|)^2\le(\sum b_m)\sum b_m|\xi_m|^2\) and the convergent product of Gaussian quadratic moments. Every coefficient in the majorant is independent of rank and of the physical phases.

On the nonnegative Hardy modes let \(D_xe_j=x^je_j\) and write

\[
 \mathcal V_N(s)=\det(I+sD_x)=(-s;x)_\infty,\qquad
 \tau_\xi(s)=\det[I+sD_xT(e^{V_\xi})],
\]
\[
 a_N^0=[s^N]\mathcal V_N(s)
 =\frac{x^{N(N-1)/2}}{(x;x)_N},\qquad
 a_N^\xi=[s^N]\tau_\xi(s).
 \tag{10}
\]

The original scalar Cauchy identity gives, at every finite rank,

\[
 \frac{Z_N[x,g]}{Z_N^{\mathrm{sc}}(x)}
 =\mathbb E\frac{a_N^\xi}{a_N^0}.
 \tag{11}
\]

Only canonical coefficients are averaged in (11). An unbounded Gaussian expectation of an entire grand determinant is not used.

Take the exact Cauchy circle \(s=(z/N)e^{i\phi}\). On the whole circle,

\[
 \log\mathcal V_N(s)
 =\sum_{k\ge1}\frac{(-1)^{k+1}s^k}{k(1-x^k)}
 =Ne^{i\phi}+O_K(1).
 \tag{12}
\]

For the complete remainder use
\(|1-x^k|^{-1}\le1+N^2/(k\min_K\operatorname{Re}z)\).
The scalar coefficient in (10), independently, satisfies

\[
 (|z|/N)^N|a_N^0|\asymp_K e^N/\sqrt N.
\]

Since \(\int_{-\pi}^{\pi}e^{N\cos\phi}\,d\phi\le C e^N/\sqrt N\), the full normalized absolute coefficient cost is bounded:

\[
 \frac{\int_{-\pi}^{\pi}
          |\mathcal V_N((z/N)e^{i\phi})|\,d\phi}
 {2\pi(|z|/N)^N|a_N^0|}\le C_K.
 \tag{13}
\]

This is the controlled canonical saddle scale. The circle is an ordinary coefficient contour of an exact determinant, so no unproved gauge-thimble incidence is substituted for the original integral.

## Full Gaussian remainder

On \(Y\le N\), put

\[
 R_s=s(I+sD_x)^{-1}D_x,
 \qquad T_s=\operatorname{Tr}R_s=s\partial_s\log\mathcal V_N(s),
 \qquad A_2(\xi)=\frac12(V_\xi^2)_0
                  =\sum_m\frac{g_m}{m}|\xi_m|^2.
\]

Uniformly on the coefficient circle,
\(\|R_s\|=O_K(N^{-1})\), \(\|R_s\|_1=O_K(N)\), and \(|T_s|=O_K(N)\).
The exact ratio is

\[
 \frac{\tau_\xi(s)}{\mathcal V_N(s)}
 =\det[I+R_sT(e^{V_\xi}-1)].
\]

The zero Fourier mean in (9) removes its entire first source variation. The trace of the quadratic term is exactly \(T_sA_2\). The convergent logarithmic determinant series then gives

\[
 \frac{\tau_\xi(s)}{\mathcal V_N(s)}
 =1+T_sA_2+\mathcal E_N(s,\xi),
\]
\[
 |\mathcal E_N(s,\xi)|
 \le\frac{C_K}{N^2}(Y^2+Y^3+Y^4)e^{C_KY^2/N}
 \qquad(Y\le N).
 \tag{14}
\]

For clarity, if \(E_s=R_sT(e^{V_\xi}-1)\), then
\(\|E_s\|=O(Y/N^2)\), \(\|E_s\|_1=O(Y)\), and
\(\operatorname{Tr}E_s=T_sA_2+O(Y^3/N^2)\).
The nonlinear logarithm costs \(O(Y^2/N^2)\). These estimates prove (14) with the whole Fourier source present.

The Gaussian expectation of the right-hand majorant in (14) is \(O(N^{-2})\), by (9). The bounded coefficient cost (13) preserves that error after extraction. The leading term is evaluated exactly:

\[
 [s^N](\mathcal V_NT_s)
 =[s^N](s\mathcal V_N')=Na_N^0,
 \qquad \mathbb E A_2=G_N.
 \tag{15}
\]

Rare fields are estimated only after this canonical extraction. The scalar Cauchy–Binet expansion gives

\[
 \left|\frac{a_N^\xi}{a_N^0}\right|
 \le\frac{|(x;x)_N|}{(|x|;|x|)_N}e^Y
 \le e^{C_KN+Y}.
\]

The sub-Gaussian bound therefore implies

\[
 \mathbb E\left[\mathbf1_{Y>N}
       \left(\left|a_N^\xi/a_N^0\right|+1\right)\right]
 \le C e^{-cN^2+C_KN}.
 \tag{16}
\]

Thus no omitted Gaussian tail can cancel the computed amplitude. Equations (11)–(16) prove the complete signed ratio

\[
 \frac{Z_N[x,g]}{Z_N^{\mathrm{sc}}(x)}
 =1+NG_N+O(N^{-2}).
 \tag{17}
\]

All steps were on the original gauge contour or an exact canonical coefficient contour. No modulus-estimator lower bound, positive orbit substitute, truncated physical bath, or formal stationary action enters (17).

## Physical amplitude

The physical dependence \(q=xuv/p\) gives the uniformly summable expansion

\[
 G_N=\frac z{N^2}\mathcal H(u,v,p)+O(N^{-4}).
 \tag{18}
\]

It follows by expanding \((1-x^m)/m\) and differentiating the dependent \(q^m\); both complete error sums have geometric transverse decay. Multiplying (17) by the exact \(e^{-G_N}\) in (6) proves

\[
 D_NI_N=1+(N-1)G_N+O(N^{-2}),
\]

and hence (1). The coefficient of this first correction agrees with the inherited exact scalar wall derivative. The new assertion is a uniform relative remainder along a complex rank-dependent approach, including every compact right-half-plane direction.

Finally, summing
\(\log[(1-e^{-w})/w]=-w/2+O(w^2)\) for \(w=zj/N^2\) gives

\[
 D_N(e^{-z/N^2})
 =\left(\frac z{N^2}\right)^{N-1}N!e^{-z/4}
 [1+O_K(N^{-1})].
 \tag{19}
\]

This proves (3), including its phase. The power is an integer, so the amplitude has no logarithmic branch ambiguity. The original raw logarithmic modulus is \(O(N\log(N+1))\) in both directions, and its quadratic rate is zero on this family.

## Growing complex tube

There is an additional finite-rank estimate beyond compact \(z\). Write
\(x=e^{-\delta+i\theta}\), \(0<\delta\le1\), and suppose
\(\cosh\delta\cos\theta>1\). Define \(d>0\) by
\(\cosh d=\cosh\delta\cos\theta\) and set \(r_0=e^{-d}\).
For a relative gauge angle \(\phi\), with \(D=1-\cos\phi\), the exact scalar pair is

\[
 S_x(e^{i\phi})
 =x^{-1}\frac{D}{D+\cosh(\delta-i\theta)-1}.
\]

Its modulus is bounded by \((r_0/|x|)S_{r_0}\). The normalized scalar measure contains the polynomial factor
\(\prod_{j=1}^N(1+x+\cdots+x^{j-1})/j\), whose modulus is at most its value at \(r_0\). Consequently the complete angle measures satisfy

\[
 |d\mu_{N,x}|
 \le\exp\left[\frac{N(N-1)}2(\delta-d)\right]
       d\mu_{N,r_0}
 \le e^{N^2\theta^2/\delta}\,d\mu_{N,r_0}.
 \tag{20}
\]

This avoids the larger variation of the complex occupation expansion. Define the full source majorants

\[
 H_t=\sum_{m\ge1}\frac{4t^m+2t^{2m}}{(1-t^m)^2},
 \qquad
 C_t=\left(\sum_{m\ge1}
   \sqrt{\frac{4t^m+2t^{2m}}{(1-t^m)^2}}\right)^2.
\]

They are finite for every fixed \(t<1\); for \(t\le1/4\),
\(H_t\le32/9\) and \(C_t\le32/3\).
Applying the inherited positive-scalar Gaussian estimate to (20), while retaining the complete singlet factor, yields

\[
 \begin{aligned}
 |D_N(x_N)I_N-1|
 \le{}&e^{H_t\sqrt{\tau_N^2+\sigma_N^2}/N^2}\\
 &\times\left[
 e^{\sigma_N^2/\tau_N}
 \frac{C_t\sqrt{\tau_N^2+\sigma_N^2}/N}
 {1-C_t\sqrt{\tau_N^2+\sigma_N^2}/N}
 +\frac{H_t\sqrt{\tau_N^2+\sigma_N^2}}{N^2}
 \right],
 \end{aligned}
 \tag{21}
\]

where \(x_N=e^{-(\tau_N-i\sigma_N)/N^2}\), provided the denominator is positive and the comparison condition above holds.

In particular, for any fixed \(\kappa<1\), the exact sufficient growing-tube condition is

\[
 \boxed{
 \tau_N\to\infty,\qquad \tau_N=o(N),\qquad
 |\sigma_N|\le\kappa\tau_N,\qquad
 \frac{\tau_N}{N}e^{\sigma_N^2/\tau_N}\longrightarrow0.}
 \tag{22}
\]

Under (22), \(D_NI_N\to1\) uniformly over the entire transverse phase torus. For \(|\sigma_N|\le C\sqrt{\tau_N}\), the error is \(O_{t,C}(\tau_N/N)\). Another valid choice is \(\tau_N=\log\log N\), \(|\sigma_N|\le\kappa\tau_N\), which has error
\(O_{t,\kappa}((\log\log N)(\log N)^{\kappa^2}/N)\).
The scalar normalization again has subquadratic logarithm in both directions.

The full-supremum regulator equivalence developed in the giant route does not turn this local amplitude into control of other scalar phases. Equation (22) specifies exactly the additional phase restriction used here.

## Fixed-phase challenge and its remaining step

The completed result is a signed convergence regime, not a proof of the proposed full-phase pressure bound. On the original fixed-radius torus, \(z=\tau-i\sigma\) corresponds to scalar phase \(\sigma/N^2\). A fixed nonzero scalar phase instead has \(z=\tau-iN^2\theta\), outside every compact set in (1). The canonical contour \(|s|=|z|/N\), the resolvent estimate \(\|R_s\|=O(N^{-1})\), and the rank-independent Gaussian majorant then cease to apply.

The attempted ordinary GWW shortcut has a separate obstruction. Near \(x=1\), the full coefficients are
\(f_m=x^m+(1-x^m)h_m\). Even at small transverse radius, the omitted \(m\ge2\) scalar activities \(x^m\) are order one; many modes are simultaneously near critical when the scalar phase is small. The small quantities are the regular coefficients \(g_m\), not the entire higher-mode letters. A first-mode Haar saddle therefore has no controlled full-source error from small transverse radius alone.

This also prevents importing a fixed-phase positive amplitude from the complex GWW analysis without an additional comparison. In its own unrefined physical application, [Copetti–Grassi–Komargodski–Tizzano, Sections 3.3 and 4](https://arxiv.org/html/2008.04950v2#S4) treat higher-coupling corrections perturbatively and explicitly do not have parametric suppression of the omitted corrections. That analysis supplies useful saddle methods, but not the required uniform relative theorem for the present scalar-boundary family. No claim about the sign of the full fixed-phase pressure is inferred from a one-mode stationary action.

What remains for the independent challenge is an evaluated original-contour amplitude at a fixed or sufficiently wider scalar phase, with the whole scalar Cauchy gas and physical regular source retained. Its competing contributions and Gaussian tail must be controlled relatively, as they were in (14)–(17). No such fixed-phase amplitude was completed here. The sharp tolerances \(\Delta(-\log t)\) in [scalar-pressure-tolerance.md](scalar-pressure-tolerance.md) remain tests for other teams' full-phase estimates; (1) and (22) do not satisfy those global hypotheses by themselves.

No numerical saddle search, finite-rank integral sampling, independent review, shared-report edit, or repository commit was performed in this branch.
