# Square trace asymptotic

Date: 2026-10-20. At every fixed number \(k\) of squares, integrating their complete inter-square kernel over the original real center-trace section has a nonzero collision asymptotic proportional to \(\eta^{-(k-1)^2}\). This retains the exact physical exponential source and, when present, the actual central binomial filter. The proof uses a positive rescaled kernel and an integrable spanning-tree majorant. Including the distinct-color internal square residues gives \(\eta^{-(k^2+1)}\). The current is complete with respect to bulk, single, and double captures at the selected product walls, but it is not the completion over every color-merger wall or every stratum of the physical closed-mean current. Consequently this is not a noncancellation theorem for that global current or for the index. The deduction awaits independent review.

The complete square period and its real trace coarea are [double-scalar-square-family.md](double-scalar-square-family.md). Its full inter-square factor is [double-scalar-square-center-kernel.md](double-scalar-square-center-kernel.md). The actual source and filter are specified in [double-scalar-broad-contour.md](double-scalar-broad-contour.md#physical-source-margin) and [double-scalar-analytic-localization.md](double-scalar-analytic-localization.md#polynomial-partition).

## Parameter and trace

Fix \(k\ge1\), \(\beta>0\), and angular fugacities \(p,q_{\rm a}\) with \(|p|=|q_{\rm a}|=e^{-\beta}\). Fix
\[
\zeta=e^{i\psi},\qquad \zeta^j\ne1\quad(1\le j\le4),
\qquad
t_\eta=e^{\eta}\zeta,\quad u_\eta=e^{2\eta}\zeta,\quad
r_\eta=t_\eta/u_\eta=e^{-\eta}.
\tag{1}
\]
The phase \(\psi\) can be arbitrarily close to \(2\pi/3\), but it is fixed and does not equal that value. The limit below is \(\eta\downarrow0\) at fixed \(k,\beta,\psi\).

Choose \(L>0\) so small that all the nonidentity phase factors in (5) below are nonzero for \(|\theta|\le2L\), uniformly for sufficiently small \(\eta\). For example, it suffices to take
\[
4L<\min_{1\le j\le4}\operatorname{dist}(j\psi,2\pi\mathbb Z),
\qquad 2L<\pi.
\tag{2}
\]
Put
\[
\Omega_{k,L}
=\{\mu\in[-L,L]^k:\ \mu_1+\cdots+\mu_k=0\},
\qquad \mu_k=-\sum_{\alpha<k}\mu_\alpha.
\tag{3}
\]
Use the coordinate measure \(d\lambda_k=\prod_{\alpha<k}d\mu_\alpha\), with \(d\lambda_1=1\). These \(\mu_\alpha\) are angles in radians.

The full physical alphabet, retaining every captured slot, is
\[
Z_\eta(\mu)
=\bigcup_{\alpha=1}^k
e^{i\mu_\alpha}(t_\eta u_\eta)^{-1/2}
\{1,t_\eta,u_\eta,t_\eta u_\eta\}.
\tag{4}
\]
Choose the square root continuously so that \((t_\eta u_\eta)^{1/2}=e^{3\eta/2}\zeta\). The two captured core slots in each block are \(e^{i\mu_\alpha-\eta/2}\) and \(e^{i\mu_\alpha+\eta/2}\). Their additive angular coordinates sum exactly to \(2\mu_\alpha\). Thus (3) is the original real zero-trace constraint for the \(2k\) captured core slots, despite their opposite complex normal displacements. The trace-preserving normal parametrization of the square-family note applies before the residues as well.

## Exact positive factor

Write the complete inter-square factor as
\[
\mathcal B_\eta(z)
=\prod_{a,b=-1}^{2}
\left[(1-zt_\eta^a u_\eta^b)
      (1-z^{-1}t_\eta^a u_\eta^b)\right]^{\sigma_a\sigma_b},
\quad
\sigma_{-1}=\sigma_0=1,\quad \sigma_1=\sigma_2=-1.
\tag{5}
\]
The three terms with \(a+b=0\) give exactly
\[
\boxed{
\mathcal B_\eta(z)=P_\eta(z)G_\eta(z),\qquad
P_\eta(z)=
\frac{r_\eta^2(1-z)(1-z^{-1})}
     {(1-r_\eta z)^2(1-r_\eta/z)^2}.
}
\tag{6}
\]
Here \(G_\eta\) is the product of the terms of (5) with \(a+b\ne0\). To obtain (6), use
\[
(1-r_\eta^{-1}z)(1-r_\eta^{-1}/z)
=r_\eta^{-2}(1-r_\eta z)(1-r_\eta/z).
\]
No source factor, scalar constant, or monomial was removed.

On the unit circle,
\[
P_\eta(e^{i\theta})
=\frac{4\sin^2(\theta/2)}
       {[4\sinh^2(\eta/2)+4\sin^2(\theta/2)]^2}
\ge0.
\tag{7}
\]
The function \(G_\eta(e^{i\theta})\) is uniformly analytic and nonzero on a neighborhood of \(|\theta|\le2L\). Its diagonal limit is
\[
\begin{aligned}
G_*:=G_0(1)
&=\frac{(1-\zeta^3)^4(1-\zeta^4)^2}
        {\zeta^8(1-\zeta)^4}\\
&=-4\,
\frac{\sin^4(3\psi/2)\sin^2(2\psi)}
     {\sin^4(\psi/2)}
\ne0.
\end{aligned}
\tag{8}
\]
In particular \(G_*\) is a negative real number. This agrees with the coefficient \(-\mathcal L(\zeta)\) in the square-center-kernel note: \((z-1)^2P_0(z)\to-1\).

For every fixed real \(d\),
\[
\eta^2P_\eta(e^{i\eta d})
\longrightarrow f(d):=\frac{d^2}{(1+d^2)^2}.
\tag{9}
\]
Moreover, whenever \(|\eta d|\le2L\),
\[
0\le\eta^2P_\eta(e^{i\eta d})
\le\frac{C_L}{1+d^2},
\qquad
\eta^2P_\eta(e^{i\eta d})\le\frac14.
\tag{10}
\]
Indeed, put \(A=4\sinh^2(\eta/2)\ge\eta^2\) and \(s^2=4\sin^2(\eta d/2)\). Then \(s^2/(A+s^2)^2\le(A+s^2)^{-1}\), \(s^2\ge c_L\eta^2d^2\), and the maximum of \(s^2/(A+s^2)^2\) is \(1/(4A)\).

## Integrable limiting kernel

Define
\[
J_k=
\int_{\mathbb R^{k-1}}
\prod_{1\le\alpha<\gamma\le k}
f(x_\alpha-x_\gamma)\,
dx_1\cdots dx_{k-1},
\qquad x_k=-\sum_{\alpha<k}x_\alpha,
\tag{11}
\]
and set \(J_1=1\). Then
\[
\boxed{0<J_k\le\frac{\pi^{k-1}}k.}
\tag{12}
\]
For the upper bound, retain only the star-tree factors joining \(x_k\) to the other coordinates. Every discarded factor is at most one, and \(f(d)\le(1+d^2)^{-1}\), so the full integrand is bounded by
\[
\prod_{\alpha<k}\frac1{1+(x_\alpha-x_k)^2}.
\]
The change of variables \(y_\alpha=x_\alpha-x_k\) has determinant \(k\). Its integral is therefore \(\pi^{k-1}/k\). Positivity follows by integrating over any open set of pairwise distinct \(x_\alpha\). For example, \(J_2=\pi/4\).

The same argument applied to (10), dropping the remaining scaled factors using their bound \(1/4\), supplies an integrable majorant for the rescaled finite-\(\eta\) product. This controls all partial-cluster tails, including configurations in which several centers stay close while other centers separate on the rescaled line. A separate cluster decomposition is unnecessary.

## Actual source and filter

Let \(N=4k\). Retain the exact physical regular source
\[
\begin{aligned}
F_{N,\eta}(Z)&=e^{R_{N,\eta}(Z)}B_N(Z),\\
R_{N,\eta}(Z)
&=\sum_{m\ge1}\frac{g_m(\eta)}m p_m(Z)p_{-m}(Z),\\
g_m(\eta)
&=(1-t_\eta^m)(1-u_\eta^m)
\frac{w_\eta^m-p^m-q_{\rm a}^m+(pq_{\rm a})^m}
     {(1-p^m)(1-q_{\rm a}^m)},\qquad
w_\eta=\frac{pq_{\rm a}}{t_\eta u_\eta}.
\end{aligned}
\tag{13}
\]
The source is never replaced by an independent source at another rank. For instance, \(\eta<\beta/16\) leaves a strict margin in the sufficient source ratio-annulus of the broad-contour note: the alphabet (4) has logarithmic radial spread \(3\eta\), while the source decay margin is at least \(\beta-4\eta\). The series therefore converges normally on a common neighborhood of all the configurations in this note. The source and its \(\eta\)-limit are uniformly bounded there at fixed \(N,\beta\).

The choices needed here are \(B_N=1\), or the actual central filter
\[
B_N(Z)=C_K(Q_N(Z)),\qquad
Q_N(Z)=1-\frac{p_1(Z)p_{-1}(Z)}{N^2},
\tag{14}
\]
\[
C_K(s)=\sum_{j=0}^{\lceil K\tau\rceil-1}
\binom Kj s^j(1-s)^{K-j},\qquad 0<\tau<1.
\tag{15}
\]
The physical choice \(K=\lceil\Lambda N^2/\beta^2\rceil\) is allowed; at the fixed parameters of this limit it is a fixed integer.

At the coalesced center,
\[
Z_*=Z_0(0)=
\{\zeta^{-1},1,1,\zeta\}^{\sqcup k},
\qquad
p_m(Z_*)=N\cos^2(m\psi/2).
\tag{16}
\]
Consequently
\[
R_{N,0}(Z_*)
=N^2\sum_{m\ge1}\frac{g_m(0)}m\cos^4(m\psi/2),
\qquad
Q_N(Z_*)=1-\cos^4(\psi/2)\in(0,1).
\tag{17}
\]
Every summand of (15) is positive at this last argument, so both permitted choices give
\[
\boxed{F_*:=F_{N,0}(Z_*)\ne0.}
\tag{18}
\]
This proves nonvanishing for the actual filter; it is not an assumption about an arbitrary holomorphic insertion. Near the cubic phase the central filter can be very small, and (18) supplies no useful lower bound uniform in rank or temperature.

## Center integral

With labeled square blocks, define the complete center pairing
\[
\mathcal A_{k,\eta}
=\int_{\Omega_{k,L}}
F_{N,\eta}(Z_\eta(\mu))
\prod_{\alpha<\gamma}
\mathcal B_\eta(e^{i(\mu_\alpha-\mu_\gamma)})
\frac{d\lambda_k(\mu)}{(2\pi)^{k-1}}.
\tag{19}
\]
It includes all sixteen physical pair factors between each pair of squares. In particular, captured slots are not removed from the exceptional kernel.

Then
\[
\boxed{
\mathcal A_{k,\eta}
=\eta^{-(k-1)^2}
\frac{J_k}{(2\pi)^{k-1}}\,
G_*^{\,k(k-1)/2}F_*
\,[1+o(1)].
}
\tag{20}
\]
The leading coefficient is nonzero.

To prove (20), substitute \(\mu_\alpha=\eta x_\alpha\). The measure supplies \(\eta^{k-1}\), and the \(k(k-1)/2\) factors \(P_\eta\) supply \(\eta^{-k(k-1)}\). The dilated domain exhausts the trace hyperplane. At every fixed \(x\), the remaining factors tend to \(G_*^{k(k-1)/2}F_*\). Uniform boundedness of \(G_\eta\) and the exact source, together with the spanning-tree majorant, gives dominated convergence. The fact that \(F_*\) may be complex causes no cancellation of this leading term: it is one common limiting scalar multiplying the positive number \(J_k\).

Thus the asymptotic is for an actual signed center integral with the physical source retained. It is stronger than a pointwise pole estimate or the absolute value of an individual product weight. The argument does not replace the signed integral by its total variation.

## Normal period and completeness

For separated centers and every \(\eta>0\), take the trace-preserving positive square normal loops of the square-family note. Their \(3k\) normal periods give the exact coefficient
\[
C_\square(t_\eta,u_\eta)^k
F_{N,\eta}(Z_\eta(\mu))
\prod_{\alpha<\gamma}
\mathcal B_\eta(e^{i(\mu_\alpha-\mu_\gamma)}),
\tag{21}
\]
where
\[
C_\square(t,u)=
\frac{(t-1)^3(u-1)^3(tu+1)(tu^2-1)(t^2u-1)}
{(t+1)(u+1)(t-u)^2(t-u^2)(t^2-u)(tu-1)}.
\tag{22}
\]
All core label assignments and their original \(1/(2k)!\) normalization are already included. There is no further \(k!\) for labeled external pairs.

Bulk and incomplete capture terms have no joint residue in every selected external product variable. Thus (21) is the joint normal period of the complete local bulk/single/double continuation. The trace coarea is \(\sqrt{2k}/2\) in the unit-speed angular convention after eliminating one center. With normalized logarithmic loop integrals and normalized surviving angular measures, the corresponding traced period is
\[
\mathcal T_{k,\eta}
=\frac{\sqrt{2k}}2\,C_\square(t_\eta,u_\eta)^k
\mathcal A_{k,\eta},
\tag{23}
\]
up to the single fixed common orientation convention transported from the square-family construction. Restoring unnormalized normal differentials restores their common loop-normalization factors, without altering any power of \(\eta\).

Along (1),
\[
\eta^2 C_\square(t_\eta,u_\eta)\longrightarrow
c_*=
-\frac{(\zeta-1)^3(\zeta^2+1)(\zeta^3-1)^2}
       {\zeta^4(\zeta+1)^3}
\ne0.
\tag{24}
\]
Combining (20), (23), and (24) gives
\[
\boxed{
\mathcal T_{k,\eta}
=\eta^{-(k^2+1)}
\frac{\sqrt{2k}}2
c_*^k G_*^{\,k(k-1)/2}F_*
\frac{J_k}{(2\pi)^{k-1}}
[1+o(1)].
}
\tag{25}
\]
Any original diagonal scalar factor or exact abelian divisor which is holomorphic and nonzero at these fixed generic parameters multiplies this coefficient and does not change the exponent.

There are three necessary qualifications to “complete” in this statement.

* The loop in each external separation selects the product wall \(tu\). The neighboring walls \(t^2,tu,u^2\) have separation \(O(\eta)\). The selected loops must shrink as \(\eta\downarrow0\). Equation (25) does not sum their three periods. In particular, the factor \(C_\square\sim c_*\eta^{-2}\) is a distinct-color residue and cannot be interpreted as the coefficient of a color-grouped current with a fixed enclosing contour.
* On coinciding real centers the separated-square normal chart degenerates. For each fixed \(\eta>0\), the residue density (21) extends regularly through those center diagonals: \(P_\eta(1)=0\). Equation (19) is the integral of this extended density, equivalently the limit after excluding arbitrarily small neighborhoods of the diagonals. This defines the iterated normal-period pairing. It does not construct a single uniformly separated normal-cycle bundle across all inter-square collision strata.
* The real base \(\Omega_{k,L}\) is the actual compact trace section in this local construction. Its boundary and its inclusion in the complete physical integration chain remain governed by that chain. Closedness of every normal fiber does not make a local base restriction an independently closed global physical cycle.

The result therefore qualifies as a completed local square-period calculation, rather than an isolated scalar weight, but it does not qualify as the completion over all strata of the closed-mean current. A norm obstruction for that latter current would require its actual intersection coefficient with these periods and control of compensating color, collision, and boundary currents. None is asserted here.

## Fixed spectator extension

The same dominated-convergence proof allows finitely many fixed real spectator coordinates, provided their complete scalar interactions with one another and with the limiting square alphabet stay holomorphic and nonzero on the chosen center chart. If their original core-coordinate sum is \(S\), the center constraint is
\[
2\sum_{\alpha=1}^k\mu_\alpha+S=0.
\tag{26}
\]
The coalesced center is then \(\mu_*=-S/(2k)\). Translate the center variables by \(\mu_*\), retain every spectator and every one of its interactions in the smooth multiplier, and use the original rank \(N=4k+m\) in (13)–(15). The center exponent in (20) is unchanged.

At \(\eta=0\), the full alphabet including the spectators lies on the unit circle. The actual filter is strictly positive whenever its actual statistic lies in \(0<Q_N<1\); \(Q_N=0\) also gives \(C_K=1\). Thus generic spectator data with \(p_1\ne0\) keep the coefficient nonzero. The condition of avoiding additional scalar divisors is essential. Spectators colliding with the square centers require another grouped current.

This is a statement at fixed spectator values. Subsequent integration against a signed spectator-core measure can annihilate the coefficient and is not controlled by (20). There is likewise no uniform estimate as \(k\) grows, as \(\psi\) approaches the exact cubic root jointly with \(\eta\), or as \(\beta\) tends to zero.
