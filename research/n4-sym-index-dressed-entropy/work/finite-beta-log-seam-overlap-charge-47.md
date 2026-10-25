# Logarithmic seam overlap and total charge

Date: 2026-10-25. The explicit logarithmic junction model has a phase-independent inverse-label force tail and an exactly computable phase-dependent total charge. Its large-label expansion contains no logarithm divided by the square of the label. Balanced seam-mass truncation is essential: an unequal ratio of the two cutoffs adds a logarithmic boundary term.

The input is the [universal correction](finite-beta-log-seam-particle-model-46.md). This note concerns its analytic overlap and charge, with the original complete-source seam coefficient. It does not supply a global inverse or a global period perturbation.

## Definition

Use

\[
 f(x)=x\log|x|,
 \qquad a=n+\nu,
 \qquad 0<\nu<1,
 \qquad \delta=\nu-\frac12.
 \tag{1}
\]

The discrete operator and explicit profile from the universal model satisfy

\[
 (\mathcal Lu)_n
 =\sum_{m\ge1}\frac{2u_n-u_{n-m}-u_{n+m}}{m^2},
 \qquad
 \mathcal L U_n=-\frac{\pi^2}{2}\operatorname{sgn}(n+1/2).
 \tag{2}
\]

Set

\[
 H_\nu(n)=f(n+\nu)-U_n,
 \qquad D(a)=(\mathcal L H_\nu)_n.
 \tag{3}
\]

The right side depends only on the real number \(a\), since the translated lattice differences are integers. Equivalently,

\[
 D(x)=\sum_{m\ge1}
 \frac{2f(x)-f(x-m)-f(x+m)}{m^2}
 +\frac{\pi^2}{2}\operatorname{sgn}x,
 \qquad x\ne0.
 \tag{4}
\]

All sums involving the growth \(x\log|x|\) use the symmetric form displayed in (2) and (4). The full normalized particle force in the universal microscopic limit is \(2C D(a)\), where \(C\ne0\) is the actual complete-source logarithmic coefficient.

## An exact multiplier representation

The Fourier symbol of \(\mathcal L\) is the \(2\pi\)-periodic function

\[
 \lambda_{\rm per}(\xi)=\frac{\xi(2\pi-\xi)}2
 \quad(0\le\xi\le2\pi).
 \tag{5}
\]

The continuous Cauchy operator has symbol \(\pi|\xi|\), and its action on \(f\) is \(-\pi^2\operatorname{sgn}x/2\). In the convention \(\widehat f(\xi)=\int f(x)e^{-i\xi x}\,dx\), the nonzero-frequency part of the transform of \(f\) is

\[
 \widehat f(\xi)=\frac{i\pi\operatorname{sgn}\xi}{\xi^2}.
 \tag{6}
\]

Any affine-distribution ambiguity at zero is annihilated by \(\lambda_{\rm per}-\pi|\xi|\), which equals \(-\xi^2/2\) near zero. Thus (4) has the exact sine-integral representation

\[
 \boxed{
 D(x)=-\int_0^\infty F(\xi)\sin(x\xi)\,d\xi,
 \qquad
 F(\xi)=\frac{\lambda_{\rm per}(\xi)-\pi\xi}{\xi^2}.
 }
 \tag{7}
\]

The integral is an ordinary oscillatory improper integral for \(x\ne0\), or equivalently its Abel limit. A tempered-distribution derivation of (6) follows by differentiating \(\widehat{\log|x|}=-\pi/|\xi|\) away from zero; alternatively one may introduce exponential damping before taking the multiplier difference. The multiplier cancellation at zero makes (7) independent of the damping convention.

On \(2\pi k<\xi<2\pi(k+1)\), \(k\ge0\),

\[
 F(\xi)=-\frac12+\frac{2\pi k}{\xi}
          -\frac{2\pi^2k(k+1)}{\xi^2}.
 \tag{8}
\]

It is continuous across every positive lattice frequency, equals \(-1/2\) on the first interval, and decays at infinity. At \(\xi_k=2\pi k\), its derivative jumps are

\[
 [F']_{\xi_k}=\frac1{2\pi k^2},
 \qquad
 [F'']_{\xi_k}=-\frac1{\pi^2 k^3},
 \qquad
 [F''']_{\xi_k}=\frac9{4\pi^3 k^4}.
 \tag{9}
\]

More generally \([F^{(r)}]_{\xi_k}=2\pi(-1)^{r+1}r\,r!\,\xi_k^{-r-1}\). The piecewise derivatives of positive order are integrable, and the derivative jump series needed below are absolutely summable.

## Large-label force

Define the bounded periodic functions

\[
 \operatorname{Cl}_2(\theta)
 =\sum_{k\ge1}\frac{\sin(k\theta)}{k^2},
 \qquad
 \operatorname{Re}\operatorname{Li}_3(e^{i\theta})
 =\sum_{k\ge1}\frac{\cos(k\theta)}{k^3}.
 \tag{10}
\]

Repeated integration by parts in (7), retaining the jumps (9), gives

\[
 \boxed{
 D(a)=\frac1{2a}
 +\frac{\operatorname{Cl}_2(2\pi\nu)}{2\pi a^2}
 -\frac{\operatorname{Re}\operatorname{Li}_3(e^{2\pi i\nu})}
        {\pi^2a^3}
 +O(|a|^{-4}),
 \qquad a=n+\nu.
 }
 \tag{11}
\]

The remainder constant is independent of the phase. Indeed the first integration produces \(-F(0)/a=1/(2a)\). The next two integrations produce \(a^{-2}\sum_k[F']_{\xi_k}\sin(a\xi_k)\) and \(a^{-3}\sum_k[F'']_{\xi_k}\cos(a\xi_k)\). The remaining integral is \(O(|a|^{-4})\), since the next jump series and next piecewise derivative are integrable. This also proves the formula for negative labels. No \(\log|a|/a^2\) term occurs.

For example, at half phase,

\[
 D(n+1/2)=\frac1{2(n+1/2)}
 +\frac{3\zeta(3)}{4\pi^2(n+1/2)^3}
 +O(|n+1/2|^{-4}).
 \tag{12}
\]

The full microscopic force therefore has the overlap

\[
 2C D(a)=\frac Ca
 +\frac{C\operatorname{Cl}_2(2\pi\nu)}{\pi a^2}
 +O(|a|^{-3}).
 \tag{13}
\]

Its leading term is independent of the lattice phase. The phase-dependent logarithmic displacement tail in \(H_\nu\) does not create a logarithmic force tail.

## Balanced total charge

Let \(S_n=\operatorname{sgn}(n+1/2)\), and recall the even sequence

\[
 v_0=1-\gamma-\log(2\pi),
 \qquad v_n=1+\log|n|-\operatorname{Ci}(2\pi|n|)
 \quad(n\ne0).
 \tag{14}
\]

The universal construction proves \(\mathcal Lv=-\pi^2\mathbf1_{n=0}\). Its exact quarter-tail asymptotic also gives

\[
 H_\nu(n)=\delta v_n+\frac14S_n+r_{\nu,n},
 \qquad |r_{\nu,n}|\le\frac{C_{\nu_0}}{1+|n|}
 \tag{15}
\]

for phases in a fixed compact interval \([\nu_0,1-\nu_0]\).

For \(I_R=\{-R,\ldots,R-1\}\), the finite sum of \(\mathcal Lr\) is its exterior boundary flux:

\[
 \sum_{n\in I_R}(\mathcal Lr)_n
 =\sum_{\substack{n\in I_R\\k\notin I_R}}
 \frac{r_n-r_k}{(n-k)^2}.
 \tag{16}
\]

The right side is \(O(\log(2R)/R)\). For \(|n|\le R/2\), use the exterior kernel sum \(O(R^{-1})\) and \(\sum_{|n|\le R/2}|r_n|=O(\log R)\). In the remaining boundary layers both \(|r_n|\) and \(|r_k|\) are \(O(R^{-1})\), and the cross-boundary kernel sum is \(O(\log R)\). These estimates also justify (16) by absolute convergence of its exterior sum.

The sequence \(\mathcal LS\) is odd about \(-1/2\), so its sum on \(I_R\) is exactly zero. Equations (14)–(16) therefore prove

\[
 \boxed{
 \lim_{R\to\infty}
 \sum_{n=-R}^{R-1}(\mathcal L H_\nu)_n
 =-\pi^2\left(\nu-\frac12\right).
 }
 \tag{17}
\]

Writing \(b=1/2-\nu\), the microscopic full-force charge is

\[
 \boxed{\quad 2C\pi^2 b.\quad}
 \tag{18}
\]

This is a balanced principal-value charge, not an absolutely convergent sum. Any two positive and negative cutoff lengths whose ratio tends to one give the same value. More generally, if \(R_+/R_-\to\Lambda\in(0,\infty)\), then (11) gives

\[
 \boxed{
 \lim\sum_{n=-R_-}^{R_+-1}(\mathcal L H_\nu)_n
 =-\pi^2\delta+\frac12\log\Lambda.
 }
 \tag{19}
\]

The additional term is exactly the integrated \(1/(2a)\) tail. It must be transferred to the open-band boundary term when two adjacent band cutoffs have different mass lengths. Omitting it would make the apparent seam charge depend on the arbitrary matching convention.

## Connection with the density derivative

For a smooth quantile target on an open band, the removable diagonal in the parameter-pole subtraction is \(-\rho'/\rho\). Excluding that self term therefore produces the local full-force source

\[
 \frac1N\frac{\rho'(w)}{\rho(w)}.
 \tag{20}
\]

Other endpoint and regular-kernel quadrature terms remain part of the global matching problem. Equation (20) identifies the singular local term only.

Near a logarithmic seam, to leading local order,

\[
 \rho(w)=C\log_{\rm or}w+D,
 \qquad t=w[\rho(w)-C],
 \tag{21}
\]

so

\[
 \frac1N\frac{\rho'}\rho
 =\frac{C}{Nt}\left(1-\frac C\rho\right).
 \tag{22}
\]

Its leading term is \(C/a\), exactly (13). This is the precise local link between the quarter-tail correction and the omitted particle diagonal.

The corresponding local continuum inversion can be stated in mass-flux form. In a straight seam coordinate, let \(\mathcal H\) be the real-line Hilbert transform with kernel \(1/[\pi(x-y)]\), and set \(p=\rho\,\Delta w\). A displacement changes the density by \(-p'\). Cancelling (20) in the singular continuum force gives

\[
 p=-\frac1{2\pi N}\mathcal H(\log\rho)
 \tag{23}
\]

up to the local homogeneous and regular terms determined by the rest of the contour. Writing \(q=\rho/C\), the local Hilbert asymptotic is

\[
 \mathcal H\log\rho
 \sim-\operatorname{sgn}(t)
 \left[\frac\pi{2q}+\frac{\pi^3}{12q^3}+\cdots\right],
 \tag{24}
\]

and consequently

\[
 \Delta w\sim\operatorname{sgn}(t)
 \left[\frac{C}{4N\rho^2}
       +\frac{\pi^2C^3}{24N\rho^4}+\cdots\right].
 \tag{25}
\]

These are local singular asymptotics; an analytic or homogeneous contribution is not set to zero by (24). One direct proof is to pair the positive and negative integration variables, scale \(y=|x|u\), and expand \(\log(q+\log u)\). The even logarithmic moments vanish, while

\[
 \int_0^\infty\frac{\log u}{1-u^2}\,du=-\frac{\pi^2}{4},
 \qquad
 \int_0^\infty\frac{\log^3u}{1-u^2}\,du=-\frac{\pi^4}{8}.
 \tag{26}
\]

The regions where \(|\log u|\) is comparable to \(|q|\) contribute only exponentially small local remainders after the two-sided pairing. Analytic continuation gives the same expansion for the small complex rotation and finite part in the actual seam germ.

The leading coefficient in (25) agrees with the microscopic shift \(\kappa_N\epsilon_N\operatorname{sgn}(t)/4\), since \(\kappa_N\epsilon_N=C/(NQ_N^2)\), \(Q_N=1/(N\kappa_N)\), and \(\rho/Q_N\to1\) in the logarithmic overlap \(\log|a|=o(\log N)\).

## The phase tail as matching data

The phase-dependent term in the microscopic displacement is

\[
 \kappa_N\epsilon_N\delta[\log|a|+1].
 \tag{27}
\]

A local homogeneous expression with exactly this overlap is

\[
 \boxed{
 \Delta w_{\rm phase}
 =\delta\left[\kappa_N-\frac1{N\rho(w)}\right].
 }
 \tag{28}
\]

Indeed \(\rho(w)=Q_N+C[\log|a|+1]+o(Q_N)\) in that overlap, so expansion of (28) gives (27). Its first term is a spatial translation and its second is a mass relabeling; both are local homogeneous freedoms on an open band. At fixed nonzero small mass, \(\kappa_N\to0\), and the mass flux from (28) tends to \(-\delta/N\) at its first finite-rank order.

Equation (28) identifies the matching interpretation, not a globally chosen displacement. The constants on different bands must satisfy their actual filling and global translation conditions. The finite seam charge (17), together with the cutoff term (19), is the data that must be retained when this phase freedom is joined to the open-band equation.
