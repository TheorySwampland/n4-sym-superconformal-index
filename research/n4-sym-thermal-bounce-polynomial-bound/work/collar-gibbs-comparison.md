# A weighted comparison across a Gibbs collar

The two localized Gibbs preparations in [split-collar-renyi.md](split-collar-renyi.md) are related by an exact holomorphic strip. A positive real-time collar glues the upper and lower edges of that strip. Complex interpolation on the resulting rectangle transfers a local weighted $L^q$ bound from the preparation with heat on the outside to the exactly localized Buchholz–Junglas preparation, with an explicit loss in Rényi order. This uses the analytic family of functionals; it does not infer a weighted bound from ordinary state distance.

The comparison is at fixed localization projection. Its constants retain the partition traces. It therefore supplies a finite-collar preparation theorem, while leaving the expanding-region thermal limit and its identification with the prescribed SYM state open.

The weighted rectangle comparison is a new derivation in this unit and remains subject to independent mathematical review.

## Setup and normalization

Let $H\geq0$ be the vacuum Hamiltonian, let $E\ne0$ be an orthogonal projection, and suppose $e^{-tH}E$ is trace class for every $t>0$. Put

\[
Z_E(t)=\operatorname{Tr}(Ee^{-tH}E),\qquad
J_E(\beta)=\frac{\|e^{-\beta H}E\|_1}{Z_E(\beta)}.
\tag{1}
\]

For $\beta>0$, define two normalized states in the vacuum representation:

\[
\rho_E=\frac{Ee^{-\beta H}E}{Z_E(\beta)},
\qquad
\widehat\rho_E=
\frac{e^{-\beta H/2}Ee^{-\beta H/2}}{Z_E(\beta)}.
\tag{2}
\]

Both denominators equal the trace of their respective numerator, by positive trace-class cyclicity. Also $J_E(\beta)\geq1$ because $Z_E(\beta)=\operatorname{Tr}(Ee^{-\beta H}E)\leq\|e^{-\beta H}E\|_1$. The two numerators have the same nonzero spectrum: they are $X^*X$ and $XX^*$ for $X=e^{-\beta H/2}E$. This spectral fact does not identify their restrictions to a local algebra.

Let $M$ be an inner local algebra with faithful vacuum state $\omega$, and assume a time collar of width $\delta>0$:

\[
[E,\alpha_t(A)]=0,
\qquad A\in M,\quad |t|<\delta,
\qquad \alpha_t(A)=e^{itH}Ae^{-itH}.
\tag{3}
\]

For the Buchholz–Junglas projection associated with an inner split region and a larger outer region, (3) holds whenever the stated time translates of $M$ remain in the inner split region. The trace-class assumption follows from their quantitative nuclearity hypothesis; see [Buchholz and Junglas, Proposition 2.4 and section 3](https://doi.org/10.1007/BF01217805). This note uses those hypotheses explicitly, rather than assuming that the split property alone gives their quantitative trace estimate.

For $q>1$ write $\gamma=(q-1)/q$ and $p=1/\gamma$. The local weighted state norm and its dual observable norm are denoted by

\[
\|\varphi\|_{q,\omega}
=e^{\gamma\widetilde D_q(\varphi\Vert\omega)},
\qquad
\|A\|_{p,\omega}^{\mathrm{obs}}
=\|D_\omega^{1/(2p)}A D_\omega^{1/(2p)}\|_p
\tag{4}
\]

for normalized $\varphi$. Set

\[
K_q(E,\beta,\delta)
=\sup_{|t|<\delta}
\|\widehat\rho_E\circ\alpha_t|_M\|_{q,\omega}.
\tag{5}
\]

The result below assumes this quantity is finite. A full heat-map bound supplies an explicit sufficient estimate in (20).

## The exact strip

For $A\in M$ define

\[
F_A(z)=\frac1{Z_E(\beta)}
\operatorname{Tr}
\left(e^{-(\beta/2+iz)H}E
e^{-(\beta/2-iz)H}A\right),
\qquad |\operatorname{Im}z|\leq\beta/2.
\tag{6}
\]

It is holomorphic in the open strip, continuous at its edges, and

\[
F_A(t)=\widehat\rho_E(\alpha_t(A)),\qquad
|F_A(z)|\leq J_E(\beta)\|A\|_\infty.
\tag{7}
\]

The uniform trace-norm estimate needed here is

\[
\boxed{
\|e^{-uH}Ee^{-(\beta-u)H}\|_1
\leq\|e^{-\beta H}E\|_1,
\qquad0\leq u\leq\beta.
}
\tag{8}
\]

For completeness, apply the trace-class three-lines theorem to $T(w)=e^{-wH}Ee^{-(\beta-w)H}$ on $0\leq\operatorname{Re}w\leq\beta$. At either edge its trace norm equals $\|e^{-\beta H}E\|_1$, by unitary invariance and adjunction. In the interior it is trace class, since at least one heat factor has positive time and $e^{-sH}E$ is trace class. The family is bounded on the closed strip: one of the two heat times is at least $\beta/2$, giving a bound by $\|e^{-\beta H/2}E\|_1$. Positive heat margins justify trace-norm holomorphy by spectral differentiation, and trace-norm continuity at the edges follows by factoring through $e^{-sH}E$ for any fixed $s<\beta$. The three-lines theorem then proves (8), including the boundary. Imaginary parts of $w$ only give unitary conjugations. These facts also justify (6) without applying imaginary time directly to an arbitrary bounded local operator.

The two strip edges are

\[
\begin{aligned}
F_A(t+i\beta/2)
&=Z_E(\beta)^{-1}\operatorname{Tr}
\bigl(Ee^{-\beta H}\alpha_t(A)\bigr),\\
F_A(t-i\beta/2)
&=Z_E(\beta)^{-1}\operatorname{Tr}
\bigl(e^{-\beta H}E\alpha_t(A)\bigr).
\end{aligned}
\tag{9}
\]

By (3), both equal $\rho_E(\alpha_t(A))$ for $|t|<\delta$. Thus the edges glue analytically over that interval. More explicitly, define $\mathcal F_A(z+i n\beta)=F_A(z)$ in each translated strip with $|\operatorname{Re}z|<\delta$. The matching continuous boundary values and Morera's theorem give a holomorphic, $i\beta$-periodic function on the vertical rectangle $|\operatorname{Re}z|<\delta$, extended through all imaginary times. It obeys the same bound (7), and

\[
\boxed{
\mathcal F_A(i\beta/2)=\rho_E(A),\qquad
\mathcal F_A(t)=\mathcal F_A(t+i\beta)
=\widehat\rho_E(\alpha_t(A)).
}
\tag{10}
\]

There is no equality between the middle value and the horizontal-edge values in (10). The finite collar is the domain on which interpolation is available.

## Weighted interpolation theorem

Let $\theta=\theta(\delta/\beta)$ be the harmonic measure, at the center $i\beta/2$ of the rectangle

\[
\mathcal R=\{z:|\operatorname{Re}z|<\delta,
\quad0<\operatorname{Im}z<\beta\},
\]

of its two horizontal sides. Then $0<\theta<1$. Put

\[
\gamma'=\theta\gamma,\qquad q'=(1-\gamma')^{-1}.
\tag{11}
\]

The exact weighted comparison is

\[
\boxed{
\|\rho_E|_M\|_{q',\omega}
\leq
K_q(E,\beta,\delta)^\theta
J_E(\beta)^{1-\theta}.
}
\tag{12}
\]

Equivalently,

\[
\boxed{
\widetilde D_{q'}^M(\rho_E\Vert\omega)
\leq\frac1\gamma\log K_q(E,\beta,\delta)
+\frac{1-\theta}{\theta\gamma}\log J_E(\beta).
}
\tag{13}
\]

To display the interpolation argument concretely, first use a faithful finite type-I reference density $\sigma$. It suffices by positive-cone duality to test $A\geq0$ with $\|A\|_{1/\gamma',\omega}^{\mathrm{obs}}=1$. Let $Y=\sigma^{\gamma'/2}A\sigma^{\gamma'/2}$, so $\operatorname{Tr}Y^{1/\gamma'}=1$. Let $h(z)$ be harmonic on $\mathcal R$, with boundary values $\gamma$ on the horizontal sides and zero on the vertical sides. Choose a holomorphic $H(z)$ with real part $h(z)$ and $H(i\beta/2)=\gamma'$. The analytic test family is

\[
A(z)=\sigma^{-H(z)/2}
Y^{H(z)/\gamma'}\sigma^{-H(z)/2}.
\tag{14}
\]

It equals $A$ at the center. On a horizontal side, multiplying by $\sigma^{\gamma/2}$ leaves only imaginary powers of $\sigma$ on the outside, so

\[
\|A(z)\|_{1/\gamma,\omega}^{\mathrm{obs}}
=\|Y^{H(z)/\gamma'}\|_{1/\gamma}=1.
\]

On a vertical side, all powers in (14) are imaginary and $\|A(z)\|_\infty\leq1$. Kernels of $Y$ may be handled by a positive regularization followed by a limit. The scalar function $G(z)=\mathcal F_{A(z)}(z)$ is holomorphic. Its horizontal boundary modulus is at most $K_q$ by (5) and (10), and its vertical boundary modulus is at most $J_E(\beta)$ by (7). The harmonic maximum principle applied to $\log|G|$ gives

\[
|\rho_E(A)|\leq K_q^\theta J_E(\beta)^{1-\theta},
\tag{15}
\]

which proves (12). Work first with width $\delta_0<\delta$ so that the vertical sides lie in the gluing domain, then let $\delta_0\uparrow\delta$.

This is the usual analytic-family interpolation argument for the symmetric Kosaki scale. It extends intrinsically to a faithful normal state on a von Neumann algebra: the common symmetric embedding identifies $[L^\infty(M),L^p(M,\omega)]_\theta$ with $L^{p/\theta}(M,\omega)$, and the same harmonic-boundary construction gives (15) on the analytic interpolation core, followed by completion and positive duality. The primary interpolation theorem is [Kosaki, *Applications of the complex interpolation method to a von Neumann algebra: non-commutative $L^p$-spaces*](https://doi.org/10.1016/0022-1236(84)90025-9). Thus a type-III application does not presume convergence of an uncontrolled lattice density matrix. The explicit finite-density calculation (14) records the weights and shows exactly which exponent changes.

The harmonic-measure cost is explicit:

\[
1-\theta
=\frac4\pi\sum_{n\geq0}
\frac{(-1)^n}{(2n+1)
\cosh((2n+1)\pi\delta/\beta)},
\qquad
1-\theta\leq\frac4\pi\operatorname{sech}(\pi\delta/\beta)
\leq\frac8\pi e^{-\pi\delta/\beta}.
\tag{16}
\]

The series follows by separation of variables for the harmonic function equal to one on the vertical sides and zero on the horizontal sides. The first bound is the alternating-series bound. In particular, the order loss and the coefficient of $\log J_E$ become exponentially small for a wide collar. This does not bound $J_E$ itself.

## Ordinary norm comparison

The same analytic gluing supplies an independent state-norm estimate. Expanding $\mathcal F_A$ in Laurent modes after $w=e^{2\pi z/\beta}$ gives

\[
\mathcal F_A(z)=\sum_{n\in\mathbb Z}c_n e^{2\pi n z/\beta},
\qquad
|c_n|\leq J_E(\beta)\|A\|_\infty
e^{-2\pi|n|\delta/\beta}.
\tag{17}
\]

Only odd modes contribute to the difference of (10) at $z=0$ and $z=i\beta/2$. Summation yields

\[
\boxed{
\|\rho_E|_M-\widehat\rho_E|_M\|_{M_*}
\leq\min\left\{2,
\frac{2J_E(\beta)}{\sinh(2\pi\delta/\beta)}\right\}.
}
\tag{18}
\]

This is ordinary predual norm, with no factor of one-half. Equation (12) does not follow from (18). It uses the weighted horizontal-edge bound and the full analytic family. [jaekel-collar-source.md](jaekel-collar-source.md) gives a continuum free-field example showing why ordinary state distance alone cannot control a fixed weighted $L^q$ norm.

## The heat-map input and its remaining cost

Suppose the full local heat map is available at $b>0$ and order $q$, uniformly under time translations of $M$:

\[
\|e^{-bH}Ae^{-bH}\|_\infty
\leq C_q(b,M)\|A\|_{1/\gamma,\omega}^{\mathrm{obs}},
\qquad A\geq0.
\tag{19}
\]

If $2b<\beta$, the exact positive-energy moment identity for $\widehat\rho_E$ and positive weighted duality give

\[
\boxed{
K_q(E,\beta,\delta)
\leq C_q(b,M)\frac{Z_E(\beta-2b)}{Z_E(\beta)}.
}
\tag{20}
\]

Indeed, $e^{bH}\widehat\rho_Ee^{bH}$ is positive trace class with trace $Z_E(\beta-2b)/Z_E(\beta)$. Decomposing it into vector functionals and applying the heat map proves (20). The trace is unchanged by real-time translation, and the vacuum reference translates with the local algebra, giving the uniformity needed in (5).

For the free scalar ball, [bosonic-ou-transfer.md](bosonic-ou-transfer.md) supplies (19) with $C_q=1$ on a species-independent interval above one. Equations (12) and (20) therefore give an actual finite-collar Rényi bound for the exactly localized Buchholz–Junglas state in that theory, even though every positive exponential moment of its global energy is infinite. The heat moment belongs to $\widehat\rho_E$; the analytic collar transfers the local weighted bound to $\rho_E$ at the lower order $q'$. There is no conflict with the exact-localization obstruction in the earlier note.

For interacting SYM, (12) remains a valid comparison theorem under the stated finite $K_q$ hypothesis, but the full heat map is not supplied by the free Gaussian proof. Even if (19) were available, the main cost $\log[Z_E(\beta-2b)/Z_E(\beta)]$ in (20) is not multiplied by $1-\theta$ in the divergence bound (13). Enlarging the collar only suppresses the second cost involving $J_E$. It does not remove an extensive local partition ratio.

The abstract proof applies to continuum local algebras at a fixed $E$ whenever the Buchholz–Junglas nuclearity traces are finite. Passing to an expanding sequence $E_\Lambda$ requires uniform bounds at a positive order $q'>1$. It also requires identifying the resulting KMS limit with the particular canonical thermal phase in problem 117. Jäkel's local-KMS construction supplies existence under additional clustering assumptions, as recorded in [jaekel-collar-source.md](jaekel-collar-source.md); it does not supply those uniform weighted bounds or that phase identification. The ultraviolet limit, localization-region limit, and fixed-rank flat limit must retain their prescribed order.

There is now a separate regulator-level route that cancels the exterior before the thermal limit: [boundary-gibbs-comparison.md](boundary-gibbs-comparison.md) controls a boundary expansional in interacting bounded spin systems, and [relative-partition-collar.md](relative-partition-collar.md) gives the exact normalized conditional-expectation formulation. [weighted-collar-response.md](weighted-collar-response.md) states a weaker finite-order criterion in terms of connected boundary response. These results isolate local comparison costs; their ultraviolet-uniform implementation for the SYM state remains open.
