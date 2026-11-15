# Local bounce coefficient from the completed KK insertion

## Result and status

The dimension-three boundary resonance, spatial measure, and frequency transform fix the leading local coefficient of the completed first eight-derivative insertion. Put $r_0=\pi/\beta$, $\Omega=\omega/r_0$, and

\[
F(\kappa)=\left.\partial_\Gamma\mathfrak R_0^{\rm tr}(\Gamma,\kappa)\right|_0,
\qquad \Gamma=\gamma\Omega^4,
\qquad
M_1=\int_{0}^{e^{-i\pi/3}\infty}\kappa^2F(\kappa)\,d\kappa.
\tag{1}
\]

The inherited connection and deformation are those of [kk-core-first-variation.md](kk-core-first-variation.md) and [kk-core-projective-reduction.md](kk-core-projective-reduction.md). The parameter-derivative estimate in [kk-core-decay-sector.md](kk-core-decay-sector.md), together with the projective quotient, proves that (1) is absolutely convergent. It is an exact, finite contour quantity for this formal effective-order core problem.

Conditional on the uniform exterior matching and Fourier-contour estimates specified below, its leading contribution to the normalized Euclidean local correlator is

\[
\boxed{
\beta^6\delta_\gamma G^\gamma(\beta z)
=-\frac{315\gamma}{\pi^2}\frac{M_1}{(z-z_b)^8}
+o\!\left(\gamma|z-z_b|^{-8}\right),
\qquad z_b=\frac{-1+i}{2}.
}
\tag{2}
\]

Here $\delta_\gamma$ denotes the contribution linear in the protected effective coefficient, and the superscript on $G$ denotes the specified continuation path. The moment $M_1$ is real by the canonical reflection proved below. Its coefficient in (2) is allowed to vanish: neither its sign nor $M_1\ne0$ has been established. The known positive value $F(0)=5905\pi^2/3456$ does not exclude cancellation of the integral. In particular, the result is a finite coefficient formula, not an assertion of a nonzero eighth-order pole in the full observable.

At tree level $\gamma=\zeta(3)/(8\lambda^{3/2})$; the complete protected modular coefficient is the one in [kk-lower-kernel.md](kk-lower-kernel.md). Equation (2) is a first-order, high-frequency statement. It neither evaluates the finite-$\gamma$ endpoint nor controls the exact finite-rank sequence.

## Resonance and the physical momentum measure

Use the retarded convention

\[
G_R(t,\mathbf x)=-i\theta(t)\langle[O(t,\mathbf x),O(0)]\rangle,
\quad
G_R(\omega,\mathbf k)=\int dt\,d^3x\,e^{i\omega t-i\mathbf k\cdot\mathbf x}G_R(t,\mathbf x).
\tag{3}
\]

The explicit integer-order boundary calculation in [kk-boundary-resonance.md](kk-boundary-resonance.md) gives the one-bounce sector

\[
G_{R,b}^{(1)}(\omega,k)
=\frac{i\pi^3}{4}(\omega^2-k^2)e^{i\omega t_b}\,
\mathcal R_0(\omega,k),
\qquad t_b=\frac\beta2(1+i).
\tag{4}
\]

Its residue uses the unit-vacuum normalization $\langle O(x)O(0)\rangle=|x|^{-6}$. Specifically, the noninteger boundary ratio is $(1-e^{i\pi\nu}Z)/(1-e^{-i\pi\nu}Z)$ with $Z=e^{i\omega t_b}\mathcal R_0$, while the vacuum factor has residue $\pi^2(\omega^2-k^2)/8$ at $\nu=1$. Taking the finite part after multiplication gives $(i\pi^3/4)(\omega^2-k^2)Z/(1+Z)$. Equation (4) is its term linear in $Z$. Setting the ratio equal to one at $\nu=1$ before taking the finite part would miss it. The multiplier is $\mathfrak R_0$, not its reciprocal.

The physical scaled momentum is

\[
\kappa=\frac{k}{r_0\Omega^{1/3}},
\qquad
\frac{d^3k}{(2\pi)^3}=\frac{k^2dk}{2\pi^2}
=\frac{r_0^2\omega}{2\pi^2}\kappa^2d\kappa,
\qquad
\omega^2-k^2=\omega^2(1-\Omega^{-4/3}\kappa^2).
\tag{5}
\]

These are analytic Jacobians with a fixed transported cube root; replacing $\omega$ by $|\omega|$ in the measure is incorrect. For physical real $k\geq0$ and

\[
\frac\pi2<\arg\omega<\frac{3\pi}4,
\tag{6}
\]

the inherited $\kappa$ ray has angle $-\arg\omega/3\in(-\pi/4,-\pi/6)$. It lies inside the proved decay sector $-\pi/2<\arg\kappa<-\pi/6$. Thus the convergent core moment is reached from real physical momentum in a valid reconstruction frequency sector; no finite-frequency spatial rotation is needed to identify that starting ray.

For either the classical multiplier or its first variation, entire dependence on $\kappa^2$ and exponential decay on closed subsectors allow the core ray to be deformed to $-\pi/3$. Explicitly,

\[
\kappa=e^{-i\pi/3}u
\quad\Longrightarrow\quad
\kappa^2d\kappa=-u^2du,
\qquad
M_1=-\int_0^\infty u^2F(e^{-i\pi/3}u)\,du.
\tag{7}
\]

The minus sign is part of the coefficient. The positive real $\kappa$ moment is not an alternative representation: even the classical $\mathfrak R_0$ grows exponentially on that ray.

Define also the finite classical moment $M_0=\int\kappa^2\mathfrak R_0(\kappa)d\kappa$ on the same ray. If the core limit can be passed through the physical momentum integral, (4)–(5) give

\[
\boxed{
G_{R,b,\mathrm{loc}}^{(1)}(\omega)
\sim\frac{i\pi}{8}r_0^2\omega^3e^{i\omega t_b}
\left[M_0+\gamma\left(\frac\omega{r_0}\right)^4M_1\right].
}
\tag{8}
\]

The frequency power is $\omega^7$ at first order. The $-k^2$ part of the boundary prefactor contributes only at relative order $\Omega^{-4/3}$, provided the corresponding higher moment is retained. The core decay estimate supplies all such polynomial moments; it does not supply the needed uniform full-radial approximation.

The distinction between $r_0$ and the corrected horizon radius is harmless for the displayed highest frequency power. At fixed temperature, $r_h=r_0(1-15\gamma)+O(\gamma^2)$. Its dilation of the classical answer produces lower powers of frequency; the coefficient of $\gamma\omega^7$ in (8) is unchanged.

## Reality of the inherited moment

This property follows directly from the same normalized first-variation contour, without assuming positivity of a spectral derivative. Write $\widehat F(\sigma)=F(\kappa)$, $\sigma=\kappa^2$, and $a=e^{-2\pi i/3}$. The undeformed potential and its actual insertion obey

\[
a^2Q_0(aq,\sigma)=Q_0(q,a\sigma),
\qquad a^2B(aq,\sigma)=B(q,a\sigma).
\tag{7a}
\]

Set $\sigma'=a^{-1}\overline\sigma$ and define the antilinear transform $\mathcal S\psi(q)=\overline{\psi(a\overline q)}$. It takes a solution at $\sigma$ to a solution at $\sigma'$, and exchanges the two infinity rays. The canonical asymptotic coefficient is $\sqrt2q^{-1/4}$ multiplying $e^{iq^{3/2}/3}$ on each transported ray. Its fourth-root phase therefore fixes

\[
\mathcal S\psi_0^+(q,\sigma)=e^{-i\pi/6}\psi_1^+(q,\sigma'),
\qquad
\mathcal S\psi_1^+(q,\sigma)=e^{-i\pi/6}\psi_0^+(q,\sigma').
\tag{7b}
\]

Conjugate $\widehat F=-\tfrac12\int_{\mathscr C}B\psi_0^+\psi_1^+dq$ and change the conjugate contour coordinate by $q=a\overline q_{\rm old}$. The reflected contour has the reverse orientation. Covariance (7a), the differential, and the product phase in (7b) multiply the integrand by $a e^{-i\pi/3}=-1$. This cancels that orientation reversal, proving

\[
\boxed{\overline{\widehat F(\sigma)}
=\widehat F(e^{2\pi i/3}\overline\sigma).}
\tag{7c}
\]

On $\kappa=e^{-i\pi/3}u$, $\sigma=e^{-2\pi i/3}u^2$ is fixed by the argument map in (7c). Hence $F(e^{-i\pi/3}u)$ and the convergent integral (7) are real. The same canonical reflection gives reality of the classical multiplier on this ray, agreeing with its explicit determinant representation. There is no positivity implication: the real integrand may change sign.

## A finite parameter-moment representation

The convergent coefficient can also be written using the analytic regular family

\[
\chi''+\left[\frac q4+c+\frac{\sigma}{4q}
+\frac{1-9\eta^2}{4q^2}\right]\chi=0,
\qquad \sigma=\kappa^2,
\tag{9}
\]

with its canonical connection $\mathfrak R(c,\sigma,\eta)$. Define

\[
\mathcal J_n(c,\eta)
=\int_{0}^{e^{-i\pi/3}\infty}\kappa^{2+2n}
\mathfrak R(c,\kappa^2,\eta)\,d\kappa.
\tag{10}
\]

The uniform complex-parameter decay theorem permits parameter differentiation under these integrals. The connection is even in $\eta$, so $\partial_{\eta^2}$ means its analytic even Taylor coefficient. It does not mean a naive derivative of one Friedrichs spectral family.

The projective quotient gives

\[
F=c_0\partial_c\mathfrak R+4c_1\partial_\sigma\mathfrak R
-\frac{4c_2}{9}\partial_{\eta^2}\mathfrak R,
\tag{11}
\]

at $c=\eta=0$, where

\[
\begin{aligned}
c_0&=\frac{8057}{62914560}\sigma^5
-\frac{2451437}{9830400}\sigma^2,\\
c_1&=\frac{\sigma(40285\sigma^3-80103424)}{471859200},\\
c_2&=-\frac{8057}{62914560}\sigma^6
+\frac{40723}{163840}\sigma^3-\frac{5905}{1536}.
\end{aligned}
\tag{12}
\]

The momentum derivative in (11) can be integrated by parts; the boundary term $2\kappa c_1\mathfrak R$ vanishes both at zero and at infinity. Consequently

\[
\boxed{\begin{aligned}
M_1={}&\left.\partial_c\left[
\frac{8057}{62914560}\mathcal J_5
-\frac{2451437}{9830400}\mathcal J_2\right]\right|_0\\
&+\frac{39113}{38400}\mathcal J_0(0,0)
-\frac{8057}{5242880}\mathcal J_3(0,0)\\
&-\left.\frac49\partial_{\eta^2}\left[
-\frac{8057}{62914560}\mathcal J_6
+\frac{40723}{163840}\mathcal J_3
-\frac{5905}{1536}\mathcal J_0\right]\right|_0.
\end{aligned}}
\tag{13}
\]

This identifies the local coefficient as a finite combination of spectral-connection moments and regular parameter derivatives. No singular raw $q^{-8}$ matrix element at a Friedrichs origin appears. It remains a signed contour quantity, so (13) alone proves neither positivity nor nonvanishing.

## Frequency-to-time coefficient and its required remainder

Let $s_\tau=\tau-\tau_b$, where $\tau_b=it_b=\beta z_b$. The inverse Fourier factor is $e^{-i\omega t}=e^{-\omega\tau}$ on $\tau=it$. On a ray $\arg\omega=\alpha$ with $\operatorname{Re}(e^{i\alpha}s_\tau)>0$,

\[
\int_0^{e^{i\alpha}\infty}\omega^m e^{-\omega s_\tau}d\omega
=\frac{\Gamma(m+1)}{s_\tau^{m+1}}.
\tag{14}
\]

The inverse transform contributes $1/(2\pi)$. Thus (8) yields the retarded singular coefficients $i(3/8)r_0^2M_0/s_\tau^4$ and $i315\gamma r_0^{-2}M_1/s_\tau^8$. On the selected branch, $G(-it_b)$ is regular in the physical strip. Since $G_R^{\rm cont}(t)=-i[G^{\rm cont}(it)-G(-it)]$, its singular part satisfies $G^{\rm cont}_{\rm sing}=iG_{R,\rm sing}$. Therefore

\[
\boxed{
\beta^6G_{b,\mathrm{loc}}^{(0)}(\beta z)
\sim-\frac{3\pi^2M_0}{8(z-z_b)^4},
\qquad
\beta^6\delta_\gamma G_{b,\mathrm{loc}}(\beta z)
\sim-\frac{315\gamma M_1}{\pi^2(z-z_b)^8}.
}
\tag{15}
\]

The coefficient $315$ is $7!/16$, including both Fourier measures. The normalized observable multiplies (15) by $z^6$; its leading first-order coefficient is $-315\gamma z_b^6M_1/\pi^2$, with $z_b^6=i/8$. The reverse-order correlator and contact polynomials cannot change these singular coefficients. Other transseries sectors must still be controlled to identify the selected one-bounce term in the full continued answer.

A sufficient sectorial transfer hypothesis is the following. Let $\mathcal A_1(\omega)=e^{-i\omega t_b}\partial_\gamma G_{R,b,\mathrm{loc}}^{(1)}(\omega)|_0$. Suppose it is the actual exterior-matched first-order coefficient on the inherited contour and

\[
\mathcal A_1(\omega)
=\frac{i\pi}{8}r_0^{-2}M_1\omega^7+E(\omega),
\qquad
|E(\omega)|\leq C|\omega|^{7-\epsilon},
\quad 0<\epsilon<8,
\tag{16}
\]

uniformly on a closed frequency subsector, with the analytic and large-arc control needed to deform the inverse transform. In the dual time sector with a fixed positive Laplace angular margin, the error is $O(|s_\tau|^{-8+\epsilon})$. Hence (16) proves (15) there, even if $M_1=0$.

The target arc requires more than a fixed closed subsector. Along $z=2^{-1/2}e^{3\pi iu/4}$,

\[
\arg s_\tau=\frac{3\pi u}{8}-\frac\pi8,
\qquad u\uparrow1,
\tag{17}
\]

so the approach direction is $\arg s_\tau\to\pi/4$. Keeping the frequency contour in the published reconstruction wedge forces it toward the wall $\arg\omega=\pi/4$. The positive Laplace angular margin then tends to zero. A bound (16) only on fixed closed subsectors does not imply a uniform target-arc asymptotic.

One concrete sufficient strengthening is the uniform symbol estimate

\[
\boxed{
|\partial_\omega^jE(\omega)|
\leq C_j|\omega|^{7-\epsilon-j},
\qquad 0\leq j\leq m,
\quad m>8-\epsilon,
}
\tag{18}
\]

up to the relevant lateral wall, together with the same inherited contour and control of its noncompact deformation. To see why this removes the shrinking-margin loss, split the frequency integral at $|\omega|=|s_\tau|^{-1}$. Bound the finite piece directly. In the tail, integrate by parts $m$ times, using the complex $s_\tau$ rather than its real part in each denominator. The integrable bound on the $m$th derivative and the splitting boundary terms are all $O(|s_\tau|^{-8+\epsilon})$, uniformly whenever $\operatorname{Re}(\omega s_\tau)\geq0$. Abel limits handle the zero-margin boundary. A smooth frequency cutoff changes only terms regular at $s_\tau=0$.

[local-momentum-cycle.md](local-momentum-cycle.md) supplies a finite-pole-free coupled momentum/frequency homotopy along the actual arc. For example, $\arg\omega=\pi/4+(3\pi/10)(1-u)$ stays inside the reconstruction wedge for $u<1$, while $\arg\kappa=-\pi/3$. Its damping margin is positive but shrinking. The pole exclusion does not prove (18), eliminate a Stokes jump at the endpoint, or bound the noncompact arcs. These remain separate transfer requirements.

## Exact finite-frequency overlap coefficient

There is a computable local improvement beyond a generic matching requirement. Starting from the complete radial operator, put

\[
\varepsilon=\Omega^{-4/3},\qquad q=\Omega^{2/3}r^2,
\qquad \sigma=\kappa^2,
\]

in dimensionless horizon coordinates and perform the full first-derivative removal before expanding. On every fixed contour avoiding $q=0$,

\[
\boxed{\begin{aligned}
\mathcal Q_{\varepsilon,\Gamma}
={}&Q_0(q,\sigma)+\Gamma B(q,\sigma)\\
&+\varepsilon\left[C(q,\sigma)+\Gamma B_1(q,\sigma)\right]
+O(\varepsilon^2)+O(\Gamma^2),\\
C={}&\frac{q^3}{2}+\frac{\sigma q}{4}+\frac54,\\
B_1={}&-\frac{327}{2q^3}-\frac{12\sigma^2}{q^4}
-\frac{521\sigma}{2q^5}-\frac{5565}{16q^6}.
\end{aligned}}
\tag{19}
\]

Here $Q_0$ and $B$ are the already completed core potential and insertion. Formula (19) is derived by [kk-core-overlap.py](kk-core-overlap.py), which retains the full radial metric/field normalization from [kk-radial-normal-form.md](kk-radial-normal-form.md). It does not repeat the ten-dimensional kernel calculation.

For reproducibility, write $D=1-\varepsilon q^2$ and the unremoved first-derivative coefficient as $p=p_0+\Gamma p_1$:

\[
p_0=\frac1q-\frac{2\varepsilon q}{D},
\qquad
p_1=\partial_q\left(-\frac{75\varepsilon^2}{q^2}
-\frac{165\varepsilon}{q^4}+\frac{501}{q^6}\right).
\tag{20}
\]

If the scalar potential before that removal is $s_0+\Gamma s_1$, then

\[
\begin{aligned}
s_0&=\frac{q}{4D^2}+\frac{\sigma}{4qD}-\frac{3\varepsilon}{4D},\\
s_1&=\frac{q}{4D^2}\left(\frac{150\varepsilon^2}{q^2}
+\frac{294\varepsilon}{q^4}-\frac{474}{q^6}\right)\\
&\quad+\frac{\sigma}{4qD}\left(\frac{75\varepsilon^2}{q^2}
+\frac{1179\varepsilon}{q^4}-\frac{2221}{q^6}\right)\\
&\quad+\frac1{4D}\left(-\frac{225\varepsilon^3}{q^2}
-\frac{4545\varepsilon^2}{q^4}+\frac{5319\varepsilon}{q^6}
+\frac{135}{4q^8}\right)-\frac{12\sigma^2}{q^6D}.
\end{aligned}
\tag{21}
\]

Thus $\mathcal Q_0=s_0-p_0'/2-p_0^2/4$ and $\mathcal Q_1=s_1-p_1'/2-p_0p_1/2$ directly imply (19). The coefficient functions are analytic in $\varepsilon$ wherever $|\varepsilon q^2|<1$.

A finite-contour estimate follows without an exterior assumption. On the circular inherited detour $|q|=R\geq2(1+|\kappa|)$, $|\varepsilon|R^2\leq1/2$, use the scaled vector $(R^{1/4}\chi,R^{-1/4}\chi')$. The undeformed angular evolution matrix is $O(R^{3/2})$, its classical finite-frequency difference is $O(|\varepsilon|R^{7/2})$, and the difference of its $\Gamma$ derivatives is $O(|\varepsilon|R^{1/2})$. Duhamel's formula bounds the corresponding transfer-matrix differences by

\[
\|T_{\varepsilon,0}-T_{0,0}\|
\leq C|\varepsilon|R^{7/2}e^{CR^{3/2}},
\]

\[
\boxed{
\|\partial_\Gamma T_{\varepsilon,\Gamma}|_0
-\partial_\Gamma T_{0,\Gamma}|_0\|
\leq C|\varepsilon|R^2e^{CR^{3/2}}.
}
\tag{22}
\]

The second estimate uses $B=O(R^{-2})$ on that detour, so the mixed Duhamel term contributes $O(|\varepsilon|R^2)$ before the common exponential bound. The estimates apply to transfer between finite endpoints with the same specified data; they do not identify those data with the normalized infalling and boundary solutions.

In particular, a slowly increasing momentum aperture $|\kappa|\lesssim(a\log|\Omega|)^{2/3}$ can keep these finite-contour errors algebraically small for sufficiently small fixed $a>0$. This shows that compact differential-equation convergence need not be the large-momentum obstruction. It does not justify truncating the observable to that aperture.

The classical $C$ in (19) grows as $q^3$. Extending a naive first-variation integral of it to $q=\infty$ would therefore fail: the outer WKB phase and matching subtraction must accompany it. The actual first correction to the response also includes the change of the unperturbed solutions caused by $C$, not just a new insertion of $B_1$. Thus (19) is an exact coefficient and (22) a finite-contour estimate, not a completed exterior asymptotic theorem.

## Remaining uniform transfer

For clarity, one sufficient route from the core result to (16) is an $L^1$ estimate after the physical momentum change of variable. Define the extracted first-order momentum coefficient by

\[
\mathcal F_\Omega(\kappa)=
\frac{4r_0^4}{i\pi^3\omega^6}
 e^{-i\omega t_b}\left.\partial_\gamma
 G_{R,b}^{(1)}(\omega,r_0\Omega^{1/3}\kappa)\right|_0.
\tag{23}
\]

The desired fixed-core limit is $\mathcal F_\Omega\to F$. A sufficient quantitative statement is

\[
\int_{\mathscr R_\kappa}|\kappa|^2
|\mathcal F_\Omega(\kappa)-F(\kappa)|\,|d\kappa|
\leq C|\Omega|^{-\epsilon},
\tag{24}
\]

with compatible frequency derivative estimates for (18), uniformly along the inherited coupled contours. One may instead use a growing aperture and prove both errors: the approximation inside it and the full-radial tail outside it. Exponential decay of $F$ proves only the core tail. The physical region $k/\omega=O(1)$ occurs at $|\kappa|=O(|\Omega|^{2/3})$, far outside a fixed core region, and is part of the still-uncontrolled full tail.

No proof of (24), the wall-uniform symbol estimate, or the noncompact Fourier homotopy is claimed here. The new exact pieces are the resonant prefactor, finite moment and its regular parameter representation, local coefficient including its phase and Fourier constants, explicit finite-frequency overlap potential, and the finite-contour error estimate. Their combination specifies the actual missing exterior problem rather than replacing the local observable by a zero-momentum slice.

Even if those first-order transfer estimates are established, an inference about finite $\gamma$ additionally needs a uniform higher-order remainder. A sufficient schematic bound would make the next local term $O(\gamma^2r_0^{-6}|s_\tau|^{-12})$, leaving a controlled window $|\gamma|^{1/4}\ll|r_0s_\tau|\ll1$. Such a bound has not been derived from the protected insertion. It cannot be assumed at the bounce endpoint or along the joint finite-rank sequence.

Run `uv run research/n4-sym-thermal-bounce-polynomial-bound/work/kk-core-overlap.py` for the new coefficient algebra and the integration-by-parts weights. The script does not test the unresolved matching hypotheses.
